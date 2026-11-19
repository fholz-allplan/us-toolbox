"""Cast stone: a 3D cast-stone element drawn on a wall surface. See SPEC-CastStone.md.

Input: pick a wall face → draw a closed outline (lines and 3-point arcs) → adjust the palette → Esc
creates the element. The outline is projected onto the wall plane and extruded away from the wall.
Optional V-groove reveals are cut into top/bottom faces; an optional lifter (.pfx) is placed at the
centre of the highest top face.
"""

from __future__ import annotations

import csv
import math
import os
from dataclasses import dataclass, field
from typing import Any

import NemAll_Python_AllplanSettings as AllplanSettings
import NemAll_Python_BaseElements as AllplanBaseEle
import NemAll_Python_BasisElements as AllplanBasisEle
import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_Utility as AllplanUtil

from BaseScriptObject import BaseScriptObject, BaseScriptObjectData
from BuildingElement import BuildingElement
from BuildingElementAttributeList import BuildingElementAttributeList
from CreateElementResult import CreateElementResult
from FileNameService import FileNameService
from PythonPartUtil import PythonPartUtil
from ScriptObjectInteractors.FaceSelectInteractor import FaceSelectInteractor, FaceSelectResult
from ScriptObjectInteractors.OnCancelFunctionResult import OnCancelFunctionResult
from ScriptObjectInteractors.PointInteractor import PointInteractor, PointInteractorResult
from TypeCollections.ModelEleList import ModelEleList


CAST_STONE_UUID = "3b8e5d27-41c6-4f0a-9e7d-c2a19f6b8d53"

INPUT_FACE    = 0
INPUT_OUTLINE = 1
INPUT_DONE    = 2

MODE_LINE     = 0
MODE_ARC      = 1
MODE_ARC_ONCE = 2

SHAPE_POLYGON = 0
SHAPE_RECT    = 1

EVENT_UNDO = 1001

PANEL_TYPE_ATTR     = 1088
LENGTH_ATTR         = 18271                     # NOMINAL_LENGTH
DEPTH_ATTR          = 18272                     # NOMINAL_DEPTH  (thickness)
WIDTH_ATTR          = 18277                     # NOMINAL_WIDTH
VOLUME_ATTR         = 1130                      # NOMINAL_VOLUME
PANEL_TYPES_FILE    = "panel_types.csv"
DEFAULT_PANEL_TYPES = ["PANEL", "SILL", "BAND", "HEADER", "KEYSTONE"]

CUT_EPS       = 1.0                           # cutter overshoot outside the face (mm)
MIN_PIECE     = 1.0                           # shortest reveal piece (mm)
CLOSE_TOL     = 1e-3                          # picked point == first vertex → outline closed
MIN_AREA      = 1.0                           # mm²
ARC_SAMPLES   = 16                            # arc discretisation for area / self-intersection
COLLINEAR_TOL = 1e-9


# ═══════════════════════════════════════════════════════════════════ (1) Parameters ══

@dataclass
class Parameters:
    """Palette values, all lengths in mm."""

    panel_type      : str
    thickness       : float
    reveal_top      : bool
    reveal_bottom   : bool
    holdback_start  : float
    holdback_end    : float
    fixture_path    : str
    fixture_holdback: float
    reveal_width    : float
    reveal_depth    : float
    lifting_insert  : bool = True
    flip_direction  : bool = False
    face_angle      : float = 15.0
    dowel_top       : bool  = False
    dowel_bottom    : bool  = False
    dowel_left      : bool  = False
    dowel_right     : bool  = False
    dowel_diameter  : float = 19.05
    dowel_depth     : float = 63.5
    dowel_offset    : float = 50.8               # from the back (wall-side) face
    # chamfers on top/bottom faces: (depth across the thickness, height down/up the face)
    chamfer_front_top    : tuple[float, float] = (0.0, 0.0)
    chamfer_back_top     : tuple[float, float] = (0.0, 0.0)
    chamfer_front_bottom : tuple[float, float] = (0.0, 0.0)
    chamfer_back_bottom  : tuple[float, float] = (0.0, 0.0)

    @classmethod
    def from_build_ele(cls, build_ele: BuildingElement) -> Parameters:
        return cls(panel_type       = str(build_ele.panel_type.value or "").strip(),
                   thickness        = float(build_ele.thickness.value),
                   reveal_top       = int(build_ele.reveal_top.value) != 0,
                   reveal_bottom    = int(build_ele.reveal_bottom.value) != 0,
                   holdback_start   = float(build_ele.reveal_holdback_start.value),
                   holdback_end     = float(build_ele.reveal_holdback_end.value),
                   fixture_path     = str(build_ele.fixture_path.value or "").strip(),
                   fixture_holdback = float(build_ele.fixture_holdback.value),
                   reveal_width     = float(build_ele.reveal_width.value),
                   reveal_depth     = float(build_ele.reveal_depth.value),
                   lifting_insert   = int(build_ele.lifting_insert.value) != 0,
                   flip_direction   = int(build_ele.flip_direction.value) != 0,
                   face_angle       = float(build_ele.face_angle.value),
                   dowel_top        = int(build_ele.dowel_top.value) != 0,
                   dowel_bottom     = int(build_ele.dowel_bottom.value) != 0,
                   dowel_left       = int(build_ele.dowel_left.value) != 0,
                   dowel_right      = int(build_ele.dowel_right.value) != 0,
                   dowel_diameter   = float(build_ele.dowel_diameter.value),
                   dowel_depth      = float(build_ele.dowel_depth.value),
                   dowel_offset     = float(build_ele.dowel_offset.value),
                   chamfer_front_top    = _chamfer(build_ele, "front_top"),
                   chamfer_back_top     = _chamfer(build_ele, "back_top"),
                   chamfer_front_bottom = _chamfer(build_ele, "front_bottom"),
                   chamfer_back_bottom  = _chamfer(build_ele, "back_bottom"))

    def chamfers(self, side: str) -> list[tuple[bool, float, float]]:
        """(front?, depth, height) for the non-zero chamfers of 'top' or 'bottom' faces."""
        pairs = [(True,  self.chamfer_front_top    if side == "top" else self.chamfer_front_bottom),
                 (False, self.chamfer_back_top     if side == "top" else self.chamfer_back_bottom)]
        return [(front, d, h) for front, (d, h) in pairs if d > 0 and h > 0]

    @property
    def dowel_sides(self) -> set[str]:
        return {s for s, on in (("top", self.dowel_top), ("bottom", self.dowel_bottom),
                                ("left", self.dowel_left), ("right", self.dowel_right)) if on}

    @property
    def any_reveal(self) -> bool:
        return self.reveal_top or self.reveal_bottom

    def validate(self) -> list[str]:
        errors = []
        if self.thickness <= 0:
            errors.append("Thickness (T) must be > 0.")
        if not 0 < self.face_angle < 90:
            errors.append("Top/bottom face angle must be between 0° and 90°.")
        if self.any_reveal:
            if self.reveal_width <= 0:
                errors.append("Reveal width (W) must be > 0.")
            if self.reveal_depth <= 0:
                errors.append("Reveal depth (D) must be > 0.")
            if self.reveal_width >= self.thickness:
                errors.append("Reveal width (W) must be smaller than the thickness (T).")
            if self.holdback_start < 0 or self.holdback_end < 0:
                errors.append("Hold backs (A), (B) must be >= 0.")
        if self.lifting_insert and self.reveal_top and self.fixture_holdback < 0:
            errors.append("Recess hold back (C) must be >= 0.")
        if self.dowel_sides:
            r = self.dowel_diameter / 2.0
            if self.dowel_diameter <= 0 or self.dowel_depth <= 0:
                errors.append("Dowel hole diameter and depth must be > 0.")
            elif not r <= self.dowel_offset <= self.thickness - r:
                errors.append("Dowel hole does not fit in the thickness: "
                              "distance from back must be between diameter/2 and thickness - diameter/2.")
        for side, front, back in (("top", self.chamfer_front_top, self.chamfer_back_top),
                                  ("bottom", self.chamfer_front_bottom, self.chamfer_back_bottom)):
            if min(front + back) < 0:
                errors.append(f"{side.capitalize()} chamfer sizes must be >= 0.")
            elif front[0] + back[0] >= self.thickness:
                errors.append(f"Front + back {side} chamfer depths must be smaller than the thickness (T).")
        return errors


def _chamfer(build_ele: BuildingElement, key: str) -> tuple[float, float]:
    return (float(getattr(build_ele, f"chamfer_{key}_depth").value),
            float(getattr(build_ele, f"chamfer_{key}_height").value))


def _resolve_fixture(path: str) -> tuple[str, str]:
    """Optional lifter fixture. Returns (absolute path, error); empty path → no lifter, no error."""

    if not path:
        return "", ""
    if not path.lower().endswith(".pfx"):
        return "", "The lifter fixture must be a .pfx file."
    abs_path = FileNameService.get_global_standard_path(path)
    if not os.path.isfile(abs_path):
        return "", f"Lifter fixture not found: {abs_path}"
    return abs_path, ""


def read_panel_types() -> list[str]:
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), PANEL_TYPES_FILE)
    try:
        with open(path, newline="", encoding="utf-8-sig") as f:
            rows = [r[0].strip() for r in csv.reader(f) if r and r[0].strip()]
    except OSError:
        return list(DEFAULT_PANEL_TYPES)
    types = rows[1:] if rows and rows[0].upper() == "PANEL_TYPE" else rows
    return types or list(DEFAULT_PANEL_TYPES)


# ═══════════════════════════════════════════════════════════ (2) Geometry (pure math) ══

Vec  = tuple[float, float, float]
Vec2 = tuple[float, float]

_Z: Vec = (0.0, 0.0, 1.0)


def _sub(a: Vec, b: Vec) -> Vec:
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def _add(a: Vec, b: Vec) -> Vec:
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def _mul(a: Vec, s: float) -> Vec:
    return (a[0] * s, a[1] * s, a[2] * s)


def _dot(a: Vec, b: Vec) -> float:
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def _cross(a: Vec, b: Vec) -> Vec:
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def _length(a: Vec) -> float:
    return math.sqrt(_dot(a, a))


def _unit(a: Vec) -> Vec:
    return _mul(a, 1.0 / _length(a))


def _dist2(a: Vec2, b: Vec2) -> float:
    return math.hypot(b[0] - a[0], b[1] - a[1])


def _cross2(a: Vec2, b: Vec2) -> float:
    return a[0] * b[1] - a[1] * b[0]


@dataclass
class WallFrame:
    """Wall plane: origin, in-plane u (horizontal) and v (up), outward normal n; u × v = n."""

    origin: Vec
    u     : Vec
    v     : Vec
    n     : Vec

    @classmethod
    def from_normal(cls, origin: Vec, normal: Vec) -> WallFrame:
        n = _unit(normal)
        u = _cross(_Z, n)
        if _length(u) < 1e-9:                       # horizontal face: fall back to global X
            u = _cross((0.0, 1.0, 0.0), n)
        u = _unit(u)
        return cls(origin, u, _cross(n, u), n)

    def to_local(self, p: Vec) -> Vec2:
        """Project onto the wall plane along n and return (s, t)."""
        d = _sub(p, self.origin)
        return (_dot(d, self.u), _dot(d, self.v))

    def to_world(self, s: float, t: float, w: float = 0.0) -> Vec:
        return _add(_add(_add(self.origin, _mul(self.u, s)), _mul(self.v, t)), _mul(self.n, w))

    def dir_world(self, ds: float, dt: float) -> Vec:
        return _add(_mul(self.u, ds), _mul(self.v, dt))

    def flipped(self) -> WallFrame:
        """Same wall plane and (s, t) axes, extrusion reversed."""
        return WallFrame(self.origin, self.u, self.v, _mul(self.n, -1.0))


@dataclass
class Edge:
    """Outline edge in wall-plane coordinates: a straight line or a circular arc a → b."""

    a      : Vec2
    b      : Vec2
    center : Vec2 | None = None
    radius : float = 0.0
    a0     : float = 0.0     # start angle
    sweep  : float = 0.0     # signed: > 0 counter-clockwise in (s, t)
    bad_arc: bool  = False   # arc requested, but the three points were collinear

    @property
    def is_arc(self) -> bool:
        return self.center is not None

    @property
    def length(self) -> float:
        return self.radius * abs(self.sweep) if self.is_arc else _dist2(self.a, self.b)

    def point_at(self, d: float) -> Vec2:
        L = self.length
        f = d / L if L > 0 else 0.0
        if self.is_arc:
            c = self.center
            assert c is not None
            ang = self.a0 + self.sweep * f
            return (c[0] + self.radius * math.cos(ang), c[1] + self.radius * math.sin(ang))
        return (self.a[0] + (self.b[0] - self.a[0]) * f, self.a[1] + (self.b[1] - self.a[1]) * f)

    def tangent_at(self, d: float) -> Vec2:
        if self.is_arc:
            ang = self.a0 + self.sweep * (d / self.length)
            sgn = 1.0 if self.sweep > 0 else -1.0
            return (-sgn * math.sin(ang), sgn * math.cos(ang))
        L = self.length
        return ((self.b[0] - self.a[0]) / L, (self.b[1] - self.a[1]) / L)

    def through(self) -> Vec2:
        return self.point_at(self.length / 2.0)

    def sub(self, d0: float, d1: float) -> Edge:
        if self.is_arc:
            L = self.length
            return Edge(self.point_at(d0), self.point_at(d1), self.center, self.radius,
                        self.a0 + self.sweep * d0 / L, self.sweep * (d1 - d0) / L)
        return Edge(self.point_at(d0), self.point_at(d1))

    def samples(self) -> list[Vec2]:
        """Points from a (inclusive) to b (exclusive)."""
        if not self.is_arc:
            return [self.a]
        L = self.length
        return [self.point_at(L * i / ARC_SAMPLES) for i in range(ARC_SAMPLES)]


def make_edge(a: Vec2, b: Vec2, through: Vec2 | None) -> Edge:
    if through is None:
        return Edge(a, b)

    m  = through
    d  = 2.0 * (a[0] * (m[1] - b[1]) + m[0] * (b[1] - a[1]) + b[0] * (a[1] - m[1]))
    sc = max(_dist2(a, m), _dist2(m, b), _dist2(a, b), 1.0)
    if abs(d) <= COLLINEAR_TOL * sc * sc:
        return Edge(a, b, bad_arc=True)

    a2, m2, b2 = a[0] ** 2 + a[1] ** 2, m[0] ** 2 + m[1] ** 2, b[0] ** 2 + b[1] ** 2
    cx = (a2 * (m[1] - b[1]) + m2 * (b[1] - a[1]) + b2 * (a[1] - m[1])) / d
    cy = (a2 * (b[0] - m[0]) + m2 * (a[0] - b[0]) + b2 * (m[0] - a[0])) / d
    r  = math.hypot(a[0] - cx, a[1] - cy)

    ang_a = math.atan2(a[1] - cy, a[0] - cx)
    ang_b = math.atan2(b[1] - cy, b[0] - cx)
    ccw   = _cross2((m[0] - a[0], m[1] - a[1]), (b[0] - m[0], b[1] - m[1])) > 0.0
    if ccw:
        sweep = (ang_b - ang_a) % (2.0 * math.pi)
    else:
        sweep = -((ang_a - ang_b) % (2.0 * math.pi))
    return Edge(a, b, (cx, cy), r, ang_a, sweep)


def arc_with_radius(e: Edge, r: float) -> Edge:
    """Same end points, bulge side and minor/major choice; new radius (clamped to a half circle)."""

    if not e.is_arc:
        return e
    a, b = e.a, e.b
    c    = _dist2(a, b)
    if c < 1e-9:
        return e
    h    = c / 2.0
    r    = max(r, h)
    dx, dy = (b[0] - a[0]) / c, (b[1] - a[1]) / c
    left   = (-dy, dx)
    side   = 1.0 if _cross2((dx, dy), (e.through()[0] - a[0], e.through()[1] - a[1])) > 0 else -1.0
    d      = math.sqrt(max(r * r - h * h, 0.0))
    off    = side * (r + d if abs(e.sweep) > math.pi else r - d)
    mid    = ((a[0] + b[0]) / 2.0, (a[1] + b[1]) / 2.0)
    return make_edge(a, b, (mid[0] + left[0] * off, mid[1] + left[1] * off))


def build_edges(vertices: list[Vec2], throughs: list[Vec2 | None]) -> list[Edge]:
    """Edges vertices[i] → vertices[i+1] (arc via throughs[i]), plus a straight closing edge."""

    edges = [make_edge(vertices[i], vertices[i + 1], t) for i, t in enumerate(throughs)]
    if len(vertices) >= 2 and _dist2(vertices[-1], vertices[0]) > CLOSE_TOL:
        edges.append(Edge(vertices[-1], vertices[0]))
    return edges


def rectangle_vertices(a: Vec2, b: Vec2) -> list[Vec2] | None:
    """Wall-aligned rectangle from two opposite corners; None if it has no width or height."""

    if abs(b[0] - a[0]) < 1e-6 or abs(b[1] - a[1]) < 1e-6:
        return None
    return [a, (b[0], a[1]), b, (a[0], b[1])]


def extent_along(edges: list[Edge], d: Vec2) -> float:
    """Overall size of the outline measured along the unit direction d (arcs exact)."""

    vals: list[float] = []
    for e in edges:
        vals += [e.a[0] * d[0] + e.a[1] * d[1], e.b[0] * d[0] + e.b[1] * d[1]]
        if e.is_arc:
            c = e.center
            assert c is not None
            for sgn in (1.0, -1.0):                 # arc points farthest along ±d, if inside the sweep
                ang = math.atan2(sgn * d[1], sgn * d[0])
                f   = ((ang - e.a0) * (1.0 if e.sweep > 0 else -1.0)) % (2.0 * math.pi)
                if f <= abs(e.sweep):
                    vals.append(c[0] * d[0] + c[1] * d[1] + sgn * e.radius)
    return max(vals) - min(vals) if vals else 0.0


def outline_dimensions(edges: list[Edge], rectangle: bool) -> tuple[float, float]:
    """(length, width): rectangle → wall horizontal/vertical; polygon → along/across the longest edge's chord."""

    d: Vec2 = (1.0, 0.0)
    if not rectangle and edges:
        e = max(edges, key=lambda x: x.length)
        c = _dist2(e.a, e.b)
        if c > 1e-9:
            d = ((e.b[0] - e.a[0]) / c, (e.b[1] - e.a[1]) / c)
    return extent_along(edges, d), extent_along(edges, (-d[1], d[0]))


def outline_samples(edges: list[Edge]) -> list[Vec2]:
    pts: list[Vec2] = []
    for e in edges:
        pts.extend(e.samples())
    return pts


def signed_area(edges: list[Edge]) -> float:
    pts = outline_samples(edges)
    return 0.5 * sum(_cross2(pts[i], pts[(i + 1) % len(pts)]) for i in range(len(pts)))


def _segments_cross(p1: Vec2, p2: Vec2, q1: Vec2, q2: Vec2) -> bool:
    def orient(a: Vec2, b: Vec2, c: Vec2) -> float:
        return _cross2((b[0] - a[0], b[1] - a[1]), (c[0] - a[0], c[1] - a[1]))

    d1, d2 = orient(q1, q2, p1), orient(q1, q2, p2)
    d3, d4 = orient(p1, p2, q1), orient(p1, p2, q2)
    return d1 * d2 < 0 and d3 * d4 < 0


def outline_errors(edges: list[Edge]) -> list[str]:
    errors = [f"Arc {i + 1} has collinear points." for i, e in enumerate(edges) if e.bad_arc]
    if len(edges) < 2:
        return errors + ["The outline needs at least 2 edges."]

    pts = outline_samples(edges)
    n   = len(pts)
    for i in range(n):
        for j in range(i + 2, n):
            if i == 0 and j == n - 1:
                continue
            if _segments_cross(pts[i], pts[(i + 1) % n], pts[j], pts[(j + 1) % n]):
                return errors + ["The outline intersects itself."]

    if abs(signed_area(edges)) < MIN_AREA:
        return errors + ["The outline has no area."]
    return errors


def outward_normal(tangent: Vec2, orient: float) -> Vec2:
    """In-plane normal pointing away from the outline interior (orient = +1 for CCW)."""
    return (orient * tangent[1], -orient * tangent[0])


def classify_edges(edges: list[Edge], orient: float, max_angle: float = 15.0) -> list[int]:
    """+1 top face, -1 bottom face, 0 neither (per edge, evaluated at the edge midpoint).

    A face is top/bottom when its outward normal is within max_angle degrees of vertical."""

    limit  = math.cos(math.radians(max_angle))
    result = []
    for e in edges:
        m = outward_normal(e.tangent_at(e.length / 2.0), orient)
        result.append(1 if m[1] > limit else -1 if m[1] < -limit else 0)
    return result


def side_of_edges(edges: list[Edge], orient: float, max_angle: float = 15.0) -> list[str]:
    """'top' / 'bottom' / 'left' / 'right' / '' per edge: outward normal within max_angle of ±v / ±u."""

    limit  = math.cos(math.radians(max_angle))
    result = []
    for e in edges:
        m = outward_normal(e.tangent_at(e.length / 2.0), orient)
        result.append("top" if m[1] > limit else "bottom" if m[1] < -limit else
                      "right" if m[0] > limit else "left" if m[0] < -limit else "")
    return result


def lifter_edge_index(edges: list[Edge], classes: list[int]) -> int | None:
    tops = [i for i, c in enumerate(classes) if c == 1]
    if not tops:
        return None
    return max(tops, key=lambda i: (round(edges[i].through()[1], 6), edges[i].length))


def reveal_intervals(length: float, p: Parameters, gap: bool) -> list[tuple[float, float]]:
    d0, d1 = p.holdback_start, length - p.holdback_end
    pieces = [(d0, d1)]
    if gap:
        mid = length / 2.0
        pieces = [(d0, min(d1, mid - p.fixture_holdback)), (max(d0, mid + p.fixture_holdback), d1)]
    return [(a, b) for a, b in pieces if b - a >= MIN_PIECE]


# ═══════════════════════════════════════════════════════════════ (3) Allplan geometry ══

def _pnt(v: Vec) -> AllplanGeo.Point3D:
    return AllplanGeo.Point3D(v[0], v[1], v[2])


def _gvec(v: Vec) -> AllplanGeo.Vector3D:
    return AllplanGeo.Vector3D(v[0], v[1], v[2])


def _vec3(p: Any) -> Vec:
    return (p.X, p.Y, p.Z)


def _ok(err: Any) -> bool:
    return err == AllplanGeo.eGeometryErrorCode.eOK


def edge_curve3d(frame: WallFrame, e: Edge, w: float = 0.0) -> AllplanGeo.Line3D | AllplanGeo.Arc3D:
    if e.is_arc and e.center is not None:
        x_dir  = frame.dir_world(math.cos(e.a0), math.sin(e.a0))
        plane_n = _cross(frame.u, frame.v)          # not frame.n: that one is reversed when flipped
        normal  = plane_n if e.sweep > 0 else _mul(plane_n, -1.0)
        return AllplanGeo.Arc3D(_pnt(frame.to_world(e.center[0], e.center[1], w)), _gvec(x_dir), _gvec(normal),
                                e.radius, e.radius, 0.0, abs(e.sweep))
    return AllplanGeo.Line3D(_pnt(frame.to_world(e.a[0], e.a[1], w)), _pnt(frame.to_world(e.b[0], e.b[1], w)))


def build_body(frame: WallFrame, edges: list[Edge], thickness: float) -> Any:
    path = AllplanGeo.Path3D()
    for e in edges:
        path += edge_curve3d(frame, e)
    err, brep = AllplanGeo.CreateSweptBRep3D(path, AllplanGeo.Line3D(_pnt(frame.origin),
                                                                     _pnt(frame.to_world(0.0, 0.0, thickness))),
                                             False)
    return brep if _ok(err) and brep.IsValid() else None


def reveal_cutter(frame: WallFrame, edge: Edge, orient: float, p: Parameters) -> Any:
    """Triangular prism along the (trimmed) edge, centred on the face depth, apex D into the stone."""

    w    = p.thickness / 2.0
    m3   = frame.dir_world(*outward_normal(edge.tangent_at(0.0), orient))
    base = frame.to_world(edge.a[0], edge.a[1], w)
    half = 0.5 * p.reveal_width * (p.reveal_depth + CUT_EPS) / p.reveal_depth

    def corner(across: float, along: float) -> AllplanGeo.Point3D:
        return _pnt(_add(_add(base, _mul(frame.n, across)), _mul(m3, along)))

    profile = AllplanGeo.Polygon3D([corner(-half, CUT_EPS), corner(half, CUT_EPS),
                                    corner(0.0, -p.reveal_depth), corner(-half, CUT_EPS)])
    err, brep = AllplanGeo.CreateSweptBRep3D(profile, edge_curve3d(frame, edge, w), edge.is_arc)
    return brep if _ok(err) and brep.IsValid() else None


def dowel_cutter(frame: WallFrame, edge: Edge, orient: float, p: Parameters) -> Any:
    """Cylinder drilled perpendicular into the face at the edge midpoint, dowel_offset from the back."""

    d   = edge.length / 2.0
    pt  = edge.point_at(d)
    tan = edge.tangent_at(d)
    m3  = frame.dir_world(*outward_normal(tan, orient))
    top = _add(frame.to_world(pt[0], pt[1], p.dowel_offset), _mul(m3, CUT_EPS))
    placement = AllplanGeo.AxisPlacement3D(_pnt(top), _gvec(frame.dir_world(*tan)), _gvec(_mul(m3, -1.0)))
    brep = AllplanGeo.BRep3D.CreateCylinder(placement, p.dowel_diameter / 2.0, p.dowel_depth + CUT_EPS)
    return brep if brep.IsValid() else None


def chamfer_cutter(frame: WallFrame, edge: Edge, orient: float, thickness: float,
                   front: bool, depth: float, height: float) -> Any:
    """Triangular prism along the edge removing the front (w = T) or back (w = 0) corner of the face."""

    w    = thickness if front else 0.0
    s_in = -1.0 if front else 1.0                   # +n points into the stone at the back corner
    m3   = frame.dir_world(*outward_normal(edge.tangent_at(0.0), orient))
    base = frame.to_world(edge.a[0], edge.a[1], w)

    def corner(across: float, along: float) -> AllplanGeo.Point3D:
        return _pnt(_add(_add(base, _mul(frame.n, s_in * across)), _mul(m3, along)))

    # chamfer line from (depth, 0) to (0, -height), extended CUT_EPS beyond both outer faces
    a = corner(-CUT_EPS, CUT_EPS)
    b = corner(depth * (1.0 + CUT_EPS / height), CUT_EPS)
    c = corner(-CUT_EPS, -height * (1.0 + CUT_EPS / depth))
    err, brep = AllplanGeo.CreateSweptBRep3D(AllplanGeo.Polygon3D([a, b, c, a]), edge_curve3d(frame, edge, w), edge.is_arc)
    return brep if _ok(err) and brep.IsValid() else None


def lifter_matrix(frame: WallFrame, edge: Edge, orient: float, thickness: float) -> AllplanGeo.Matrix3D:
    d   = edge.length / 2.0
    pt  = edge.point_at(d)
    tan = edge.tangent_at(d)
    return AllplanGeo.AxisPlacement3D(_pnt(frame.to_world(pt[0], pt[1], thickness / 2.0)),
                                      _gvec(frame.dir_world(*tan)),
                                      _gvec(frame.dir_world(*outward_normal(tan, orient)))).GetTransformationMatrix()


@dataclass
class StoneResult:
    body    : Any                        = None
    lifter  : AllplanGeo.Matrix3D | None = None
    reveals : int                        = 0
    dowels  : int                        = 0
    errors  : list[str]                  = field(default_factory=list)
    warnings: list[str]                  = field(default_factory=list)


def build_stone(frame: WallFrame, edges: list[Edge], p: Parameters, with_lifter: bool) -> StoneResult:
    res = StoneResult(errors=outline_errors(edges) + p.validate())
    if res.errors:
        return res
    if p.flip_direction:
        frame = frame.flipped()

    res.body = build_body(frame, edges, p.thickness)
    if res.body is None:
        res.errors.append("The extrusion failed.")
        return res

    orient  = 1.0 if signed_area(edges) > 0 else -1.0
    classes = classify_edges(edges, orient, p.face_angle)
    lifter  = lifter_edge_index(edges, classes) if with_lifter else None

    for i, (e, c) in enumerate(zip(edges, classes)):
        for front, depth, height in p.chamfers("top" if c == 1 else "bottom") if c else []:
            cutter = chamfer_cutter(frame, e, orient, p.thickness, front, depth, height)
            err, body = AllplanGeo.MakeSubtraction(res.body, cutter) if cutter is not None else (None, None)
            if _ok(err) and body is not None and body.IsValid():
                res.body = body
            else:
                res.warnings.append(f"Chamfer on edge {i + 1} failed")

    if with_lifter:
        if lifter is None:
            res.warnings.append("No top face for the lifter")
        else:
            res.lifter = lifter_matrix(frame, edges[lifter], orient, p.thickness)

    for i, (e, c) in enumerate(zip(edges, classes)):
        if not ((c == 1 and p.reveal_top) or (c == -1 and p.reveal_bottom)):
            continue
        pieces = reveal_intervals(e.length, p, gap=(i == lifter))
        if not pieces:
            res.warnings.append(f"Edge {i + 1} too short for a reveal")
        for d0, d1 in pieces:
            cutter = reveal_cutter(frame, e.sub(d0, d1), orient, p)
            err, body = AllplanGeo.MakeSubtraction(res.body, cutter) if cutter is not None else (None, None)
            if _ok(err) and body is not None and body.IsValid():
                res.body = body
                res.reveals += 1
            else:
                res.warnings.append(f"Reveal on edge {i + 1} failed")

    sides = side_of_edges(edges, orient, p.face_angle)
    for want in sorted(p.dowel_sides):
        hits = [i for i, s in enumerate(sides) if s == want]
        if not hits:
            res.warnings.append(f"No {want} face for a dowel hole")
        for i in hits:
            cutter = dowel_cutter(frame, edges[i], orient, p)
            err, body = AllplanGeo.MakeSubtraction(res.body, cutter) if cutter is not None else (None, None)
            if _ok(err) and body is not None and body.IsValid():
                res.body = body
                res.dowels += 1
            else:
                res.warnings.append(f"Dowel hole on edge {i + 1} failed")
    return res


# ═══════════════════════════════════════════════════ (4) Script object and entry points ══

def check_allplan_version(_build_ele: BuildingElement, version: float) -> bool:
    return float(version) >= 2026.0


def create_script_object(build_ele: BuildingElement, script_object_data: BaseScriptObjectData) -> BaseScriptObject:
    types = read_panel_types()
    if script_object_data.control_props_util:
        script_object_data.control_props_util.set_value_list("panel_type", "|".join(types))
    if str(build_ele.panel_type.value) not in types:
        build_ele.panel_type.value = types[0]
    return CastStoneScript(build_ele, script_object_data)


class SnappingPointInteractor(PointInteractor):
    """PointInteractor that registers already-entered geometry for Allplan's point snapping."""

    def __init__(self, *args, snap_geometry: list[Any] | None = None, **kwargs):
        super().__init__(*args, **kwargs)
        self.snap_geometry = snap_geometry or []

    def start_input(self, coord_input):
        super().start_input(coord_input)
        if self.snap_geometry:
            coord_input.AddGeometryFromPreviewElements(self.snap_geometry)


class CastStoneScript(BaseScriptObject):
    """Pick wall face → draw outline → create the extruded stone."""

    def __init__(self, build_ele: BuildingElement, script_object_data: BaseScriptObjectData):
        super().__init__(script_object_data)

        self.build_ele    = build_ele
        self.coord_input_ = script_object_data.coord_input
        self.face_result  = FaceSelectResult()
        self.pnt_result   = PointInteractorResult()
        self.common_prop  = AllplanSettings.AllplanGlobalSettings.GetCurrentCommonProperties()

        self.help_prop = AllplanSettings.AllplanGlobalSettings.GetCurrentCommonProperties()
        self.help_prop.HelpConstruction = True

        self.frame        : WallFrame | None  = None
        self.vertices     : list[Vec2]        = []
        self.throughs     : list[Vec2 | None] = []
        self.pending_thru : Vec2 | None       = None
        self.skip_next    = False
        self.finish_next  = False
        self.forget_wall_next = False
        self.keep_wall    = False

        self.fixture_abs  = ""
        self.fixture_err  = ""
        self.error_shown  = False
        self.cache_key    : Any                = None
        self.cache_result : StoneResult | None = None

    # ── hidden state ────────────────────────────────────────────────────────────────

    def _mode(self) -> int:
        return int(self.build_ele.segment_mode.value)

    def _shape(self) -> int:
        return int(self.build_ele.outline_shape.value)

    def _input_mode(self) -> int:
        return int(self.build_ele.input_mode.value)

    def _store_frame(self):
        f = self.frame
        if f is None:
            return
        self.build_ele.wall_frame.value = AllplanGeo.Polyline3D([_pnt(f.origin), _pnt(_add(f.origin, f.n))])

    def _load_frame(self) -> WallFrame | None:
        pts = self.build_ele.wall_frame.value.Points
        if len(pts) != 2:
            return None
        o, e = _vec3(pts[0]), _vec3(pts[1])
        return WallFrame.from_normal(o, _sub(e, o)) if _length(_sub(e, o)) > 1e-9 else None

    def _store_edges(self, edges: list[Edge]):
        f = self.frame
        if f is None:
            return
        self.build_ele.outline_vertices.value = AllplanGeo.Polyline3D([_pnt(f.to_world(*e.a)) for e in edges])
        self.build_ele.outline_throughs.value = AllplanGeo.Polyline3D([_pnt(f.to_world(*e.through())) for e in edges])
        self.build_ele.outline_is_arc.value   = ",".join("1" if e.is_arc else "0" for e in edges)

    def _load_edges(self) -> list[Edge]:
        if self.frame is None:
            return []
        verts = [self.frame.to_local(_vec3(p)) for p in self.build_ele.outline_vertices.value.Points]
        thrus = [self.frame.to_local(_vec3(p)) for p in self.build_ele.outline_throughs.value.Points]
        flags = str(self.build_ele.outline_is_arc.value or "").split(",")
        if len(verts) < 2 or len(thrus) != len(verts) or len(flags) != len(verts):
            return []
        return [make_edge(verts[i], verts[(i + 1) % len(verts)], thrus[i] if flags[i] == "1" else None)
                for i in range(len(verts))]

    # ── input steps ─────────────────────────────────────────────────────────────────

    def start_input(self):
        if self._mode() == MODE_ARC_ONCE:           # ReadLastInput may restore a one-shot arc
            self.build_ele.segment_mode.value = MODE_LINE

        kept_frame = self.frame if self.keep_wall else None
        self.keep_wall = False
        self.frame = self._load_frame()
        self.vertices, self.throughs, self.pending_thru = [], [], None
        self.skip_next = self.finish_next = self.forget_wall_next = self.error_shown = False
        self.cache_key = None
        if (self.modification_ele_list.is_modification_element() and self.frame is not None
                and self._load_edges()):
            self.build_ele.input_mode.value = INPUT_DONE
            self.script_object_interactor   = None
        elif kept_frame is not None:                # multi-placement restart: stay on the same wall
            self.frame = kept_frame
            self._begin_outline()
        else:
            self._begin_face_select()
        self._refresh_fixture()
        self._update_status()

    def _clear_outline_params(self):
        self.build_ele.outline_vertices.value = AllplanGeo.Polyline3D()
        self.build_ele.outline_throughs.value = AllplanGeo.Polyline3D()
        self.build_ele.outline_is_arc.value   = ""

    def _begin_face_select(self):
        self.build_ele.input_mode.value = INPUT_FACE
        self.build_ele.wall_frame.value = AllplanGeo.Polyline3D()
        self._clear_outline_params()
        self.frame = None
        self.vertices, self.throughs, self.pending_thru = [], [], None
        self.script_object_interactor = FaceSelectInteractor(self.face_result, prompt_msg="Select wall surface")

    def _begin_outline(self):
        self._store_frame()
        self._clear_outline_params()
        self.build_ele.input_mode.value = INPUT_OUTLINE
        self.vertices, self.throughs, self.pending_thru = [], [], None
        self.cache_key = None
        self._launch_point_input()

    def start_next_input(self):
        mode = self._input_mode()

        if mode == INPUT_FACE:
            self.frame = self._frame_from_face()
            self._begin_outline()

        elif mode == INPUT_OUTLINE:
            if self.forget_wall_next:               # second Esc: drop the wall, pick a new one
                self.forget_wall_next = False
                self._begin_face_select()
                self._update_palette()
                return
            if self.finish_next:
                self.finish_next = False
                self._finish_outline()
                return
            if self.skip_next:                      # Esc dropped a pending arc point; nothing was picked
                self.skip_next = False
            elif self.frame is not None:
                self._add_point(self.frame.to_local(_vec3(self.pnt_result.input_point)))
                if self._input_mode() == INPUT_DONE:
                    return
            self._launch_point_input()

        else:
            self.script_object_interactor = None

        self._update_palette()

    def _frame_from_face(self) -> WallFrame:
        origin = _vec3(self.face_result.face_plane.GetPoint())
        normal = _vec3(self.face_result.face_plane.GetVector())
        try:
            min_max, _ = AllplanGeo.CalcMinMax(self.face_result.sel_geo_ele)
            centre = _mul(_add(_vec3(min_max.Min), _vec3(min_max.Max)), 0.5)
            if _dot(normal, _sub(origin, centre)) < 0:
                normal = _mul(normal, -1.0)
        except Exception:                           # unsupported geometry type: trust the face normal
            pass
        return WallFrame.from_normal(origin, normal)

    def _add_point(self, p: Vec2):
        if self._shape() == SHAPE_RECT and self.vertices:
            rect = rectangle_vertices(self.vertices[0], p)
            if rect is not None:                    # a degenerate pick is ignored; keep waiting
                self.vertices, self.throughs = rect, [None, None, None]
                self._finish_outline()
            return
        if not self.vertices:
            self.vertices.append(p)
            return
        if self._mode() == MODE_LINE:
            self.vertices.append(p)
            self.throughs.append(None)
        elif self.pending_thru is None:
            self.pending_thru = p
            return
        else:
            self.vertices.append(p)
            self.throughs.append(self.pending_thru)
            self.pending_thru = None
            if self._mode() == MODE_ARC_ONCE:
                self.build_ele.segment_mode.value = MODE_LINE

        if len(self.vertices) >= 3 and _dist2(p, self.vertices[0]) <= CLOSE_TOL and self._can_close():
            self._finish_outline()

    def _can_close(self) -> bool:
        edges = build_edges(self.vertices, self.throughs)
        return len(edges) >= 2 and abs(signed_area(edges)) >= MIN_AREA

    def _finish_outline(self):
        self._store_edges(build_edges(self.vertices, self.throughs))
        self.build_ele.input_mode.value = INPUT_DONE
        self.script_object_interactor   = None
        self.cache_key = None
        self._update_palette()

    def _prompt(self) -> str:
        if self._shape() == SHAPE_RECT:
            return "Opposite corner" if self.vertices else "First corner"
        if not self.vertices:
            return "Start point"
        if self._mode() == MODE_LINE:
            return "Next point (line), Esc to close"
        once = " (this edge only)" if self._mode() == MODE_ARC_ONCE else ""
        return ("Arc end point" if self.pending_thru else "Point on arc") + once

    def _launch_point_input(self, restart: bool = False):
        frame = self.frame
        assert frame is not None
        start = self.pending_thru or (self.vertices[-1] if self.vertices else None)
        snap  = [edge_curve3d(frame, e) for e in build_edges(self.vertices, self.throughs)[:len(self.throughs)]]
        self.script_object_interactor = SnappingPointInteractor(
            self.pnt_result, not self.vertices, self._prompt(), self._draw_outline_preview,
            z_coord_input = True,
            start_point   = _pnt(frame.to_world(*start)) if start else AllplanGeo.Point3D(),
            snap_geometry = snap)
        self._update_status()
        if restart:
            self.script_object_interactor.start_input(self.coord_input_)

    def _undo(self) -> bool:
        if self._input_mode() != INPUT_OUTLINE:
            return False
        if self.pending_thru is not None:
            self.pending_thru = None
        elif self.throughs:
            self.vertices.pop()
            self.throughs.pop()
        elif self.vertices:
            self.vertices.pop()
        else:
            return False
        self._launch_point_input(restart=True)
        self._update_palette()
        return True

    def on_input_undo(self) -> bool:
        return self._undo()

    def on_control_event(self, event_id: int):
        if event_id == EVENT_UNDO:
            self._undo()

    def modify_element_property(self, name: str, value: Any) -> bool:
        self.error_shown = False
        if name == "outline_shape" and self._input_mode() == INPUT_OUTLINE:
            self.vertices, self.throughs, self.pending_thru = [], [], None
            self._launch_point_input(restart=True)
        if name == "segment_mode" and self._input_mode() == INPUT_OUTLINE:
            if self._mode() == MODE_LINE:
                self.pending_thru = None
            self._launch_point_input(restart=True)
        if name.startswith("arc_radii"):
            self._apply_radii()
        if name in ("fixture_path", "lifting_insert"):
            self._refresh_fixture()
        self._update_status()
        return True

    def on_cancel_function(self) -> OnCancelFunctionResult:
        mode = self._input_mode()

        if mode == INPUT_FACE:
            return OnCancelFunctionResult.CANCEL_INPUT

        if mode == INPUT_OUTLINE:
            if self._shape() == SHAPE_RECT and self.vertices:   # drop the first corner, pick again
                self.vertices = []
                self.skip_next = True
                return OnCancelFunctionResult.CONTINUE_INPUT
            if self.pending_thru is not None:
                self.pending_thru = None
                self.skip_next    = True
                return OnCancelFunctionResult.CONTINUE_INPUT
            if self._can_close():
                self.finish_next = True
                return OnCancelFunctionResult.CONTINUE_INPUT
            if self.vertices:                       # unclosable outline: clear it, keep the wall
                self.vertices, self.throughs = [], []
                self.skip_next = True
                return OnCancelFunctionResult.CONTINUE_INPUT
            self.forget_wall_next = True            # nothing drawn: forget the wall
            return OnCancelFunctionResult.CONTINUE_INPUT

        errors = self._build().errors + ([self.fixture_err] if self.fixture_err else [])
        if errors and not self.error_shown:
            self.error_shown = True
            AllplanUtil.ShowMessageBox("Cast stone cannot be created:\n\n" + "\n".join(errors) +
                                       "\n\nFix the palette values, or press Esc again to quit.",
                                       AllplanUtil.MB_OK)
            return OnCancelFunctionResult.CONTINUE_INPUT
        if errors:
            return OnCancelFunctionResult.CANCEL_INPUT
        self.keep_wall = not self.modification_ele_list.is_modification_element()
        return OnCancelFunctionResult.CREATE_ELEMENTS

    # ── state refresh (outside execute) ─────────────────────────────────────────────

    def _refresh_fixture(self):
        p = Parameters.from_build_ele(self.build_ele)
        self.fixture_abs, self.fixture_err = _resolve_fixture(p.fixture_path) if p.lifting_insert else ("", "")
        if p.lifting_insert and not p.fixture_path:
            self.fixture_err = "Select a lifting insert fixture (.pfx), or uncheck Lifting insert."
        self.cache_key = None

    def _update_status(self):
        mode = self._input_mode()
        if mode == INPUT_FACE:
            text = "Select the wall surface"
        elif mode == INPUT_OUTLINE:
            n_arc = sum(1 for t in self.throughs if t is not None)
            text  = f"{len(self.throughs)} edges ({n_arc} arcs)" + (" - arc point picked" if self.pending_thru else "")
        else:
            res      = self._build()
            problems = res.errors + ([self.fixture_err] if self.fixture_err else []) + res.warnings
            text     = "; ".join(problems) or \
                       f"{res.reveals} reveals, {res.dowels} dowel holes" + (", lifter placed" if res.lifter is not None else "")
        self.build_ele.status_info.value = text
        self._sync_radii()

    # ── arc radii list ───────────────────────────────────────────────────────────────

    def _active_edges(self) -> list[Edge]:
        """Edges whose arcs are listed: the drawn segments during input, else the stored outline."""
        if self._input_mode() == INPUT_OUTLINE:
            return build_edges(self.vertices, self.throughs)[:len(self.throughs)]
        if self._input_mode() == INPUT_DONE:
            return self._load_edges()
        return []

    def _sync_radii(self):
        radii = [round(e.radius, 3) for e in self._active_edges() if e.is_arc]
        self.build_ele.arc_count.value = len(radii)
        self.build_ele.arc_radii.value = radii

    def _apply_radii(self):
        new   = list(self.build_ele.arc_radii.value)
        edges = self._active_edges()
        arcs  = [i for i, e in enumerate(edges) if e.is_arc]
        changed = False
        for k, i in enumerate(arcs[:len(new)]):
            if abs(float(new[k]) - edges[i].radius) > 1e-3:
                edges[i] = arc_with_radius(edges[i], float(new[k]))
                changed  = True
        if not changed:
            return
        if self._input_mode() == INPUT_OUTLINE:
            for i in arcs:
                self.throughs[i] = edges[i].through()
            self._launch_point_input(restart=True)
        else:
            self._store_edges(edges)
            self.cache_key = None

    def _update_palette(self):
        self._update_status()
        if self.exec_palette_update:
            self.exec_palette_update()

    # ── preview and creation ─────────────────────────────────────────────────────────

    def _build(self) -> StoneResult:
        """Cached stone build; geometry only, no file or DB access."""

        if self.frame is None:
            self.frame = self._load_frame()
        p   = Parameters.from_build_ele(self.build_ele)
        key = (tuple(sorted(vars(p).items())), self.fixture_abs,
               str(self.build_ele.wall_frame.value), str(self.build_ele.outline_vertices.value),
               str(self.build_ele.outline_throughs.value), str(self.build_ele.outline_is_arc.value))
        if key != self.cache_key or self.cache_result is None:
            edges = self._load_edges()
            if self.frame is None:
                self.cache_result = StoneResult(errors=["No wall surface selected."])
            elif not edges:
                self.cache_result = StoneResult(errors=["No outline."])
            else:
                self.cache_result = build_stone(self.frame, edges, p, bool(self.fixture_abs))
            self.cache_key = key
        return self.cache_result

    def _draw_outline_preview(self):
        if not self.vertices or self.frame is None:
            return

        cursor   = self.frame.to_local(_vec3(self.pnt_result.input_point))
        vertices = list(self.vertices)
        throughs: list[Vec2 | None] = list(self.throughs)
        elements = ModelEleList()

        if self._shape() == SHAPE_RECT:
            rect = rectangle_vertices(self.vertices[0], cursor)
            if rect is None:
                return
            vertices = rect
            throughs = [None] * 3
        elif self._mode() == MODE_LINE:
            vertices.append(cursor)
            throughs.append(None)
        elif self.pending_thru is not None:
            vertices.append(cursor)
            throughs.append(self.pending_thru)
            elements.append(AllplanBasisEle.ModelElement3D(self.help_prop, AllplanGeo.Line3D(
                _pnt(self.frame.to_world(*self.vertices[-1])), _pnt(self.frame.to_world(*self.pending_thru)))))
        else:
            elements.append(AllplanBasisEle.ModelElement3D(self.help_prop, AllplanGeo.Line3D(
                _pnt(self.frame.to_world(*vertices[-1])), _pnt(self.frame.to_world(*cursor)))))

        edges = build_edges(vertices, throughs)
        for e in edges:
            elements.append(AllplanBasisEle.ModelElement3D(self.help_prop, edge_curve3d(self.frame, e)))

        if len(edges) >= 2 and abs(signed_area(edges)) >= MIN_AREA:
            frame = self.frame.flipped() if int(self.build_ele.flip_direction.value) else self.frame
            body  = build_body(frame, edges, max(float(self.build_ele.thickness.value), 1.0))
            if body is not None:
                elements.append(AllplanBasisEle.ModelElement3D(self.common_prop, body))

        AllplanBaseEle.DrawElementPreview(self.document, AllplanGeo.Matrix3D(), elements, False, None)

    def _outline_elements(self) -> ModelEleList:
        elements = ModelEleList()
        if self.frame is not None:
            for e in self._load_edges():
                elements.append(AllplanBasisEle.ModelElement3D(self.help_prop, edge_curve3d(self.frame, e)))
        return elements

    def execute(self) -> CreateElementResult:
        if self._input_mode() != INPUT_DONE:
            return CreateElementResult()

        res = self._build()
        if res.errors or res.body is None or self.fixture_err:
            return CreateElementResult(preview_elements=self._outline_elements(), placement_point=AllplanGeo.Point3D())

        return CreateElementResult(self._pythonpart(res), placement_point=AllplanGeo.Point3D(),
                                   multi_placement=True)         # framework re-runs start_input after creation

    def _pythonpart(self, res: StoneResult) -> ModelEleList:
        p = Parameters.from_build_ele(self.build_ele)

        pyp_util = PythonPartUtil(self.common_prop)
        pyp_util.add_pythonpart_view_2d3d([AllplanBasisEle.ModelElement3D(self.common_prop, res.body)])

        if res.lifter is not None and self.fixture_abs:
            pyp_util.add_library_elements([AllplanBasisEle.LibraryElement(AllplanBasisEle.LibraryElementProperties(
                "", "", "", self.fixture_abs, AllplanBasisEle.LibraryElementType.eFixtureSingleFile, res.lifter))])

        attributes = BuildingElementAttributeList()
        attributes.add_attribute(PANEL_TYPE_ATTR, p.panel_type)
        length, width = outline_dimensions(self._load_edges(),
                                           self._shape() == SHAPE_RECT or p.panel_type.upper() == "KEYSTONE")
        attributes.add_attribute_by_unit(LENGTH_ATTR, length)      # mm → attribute unit
        attributes.add_attribute_by_unit(DEPTH_ATTR, p.thickness)
        attributes.add_attribute_by_unit(WIDTH_ATTR, width)
        err, volume, *_ = AllplanGeo.CalcMass(res.body)            # mm³, after all cuts
        if _ok(err):
            attributes.add_attribute_by_unit(VOLUME_ATTR, volume)
        pyp_util.add_attribute_list(attributes)

        return pyp_util.create_pythonpart(self.build_ele, type_uuid=CAST_STONE_UUID, type_display_name="Cast stone")

    def create_library_preview(self) -> CreateElementResult:
        frame = WallFrame.from_normal((0.0, 0.0, 0.0), (0.0, -1.0, 0.0))
        edges = build_edges([(0.0, 0.0), (1219.2, 0.0), (1219.2, 304.8), (0.0, 304.8)], [None, None, None])
        res   = build_stone(frame, edges, Parameters.from_build_ele(self.build_ele), False)
        if res.body is None:
            return CreateElementResult()
        elements = ModelEleList()
        elements.append(AllplanBasisEle.ModelElement3D(self.common_prop, res.body))
        return CreateElementResult(elements)
