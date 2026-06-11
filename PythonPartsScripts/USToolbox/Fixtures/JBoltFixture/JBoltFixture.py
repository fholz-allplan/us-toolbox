"""
JBoltFixture.py
Allplan PythonPart — J-Bolt Fixture
Minimum Allplan version: 2024 (API version 29)

Sections:
    Section 1 — Parameters
    Section 2 — 3D Geometry
    Section 3 — 2D Symbol
    Section 4 — Fixture Builder
    Section 5 — Entry Points

Entry points:
check_allplan_version — version guard
create_element — builds 3D solid + 2D six-view symbol or fixture placement
move_handle — drag handles for B, C, D
"""

import sys
import hashlib
import math
import re
from dataclasses import dataclass
from fractions import Fraction

import NemAll_Python_Utility as Utility  # type: ignore
import NemAll_Python_Geometry as Geo  # type: ignore
import NemAll_Python_BasisElements as Base  # type: ignore
import NemAll_Python_BaseElements as BaseEle  # type: ignore
import NemAll_Python_AllplanSettings as Settings  # type: ignore
import NemAll_Python_Precast as Precast  # type: ignore


# ===========================================================================
# Section 1 — Parameters
# ===========================================================================

"""
parameters.py
Dataclass for J-Bolt PythonPart parameters with validation.
All linear values are in millimetres internally (Allplan native).

fixture_name supports identifier tokens that are replaced with
fractional-inch values at read time:
(A) -> diameter
(B) -> total length
(C) -> hook length
(D) -> thread length
(Rb) -> bend radius

Example: "J-Bolt (A) x (B)" -> 'J-Bolt 1/2" x 8"'
"""

# ---------------------------------------------------------------------------
# Fractional-inch formatter
# ---------------------------------------------------------------------------

_FRACTIONS = [2, 4, 8, 16, 32, 64]

def _mm_to_frac_inch(mm: float) -> str:
    """
    Convert a millimetre value to a fractional-inch string.
    e.g. 15.875 -> '5/8"'  203.2 -> '8"'  9.525 -> '3/8"'
    """
    inches = mm / 25.4
    whole = int(inches)
    frac = inches - whole

    best_str = None
    best_err = 1e9

    for denom in _FRACTIONS:
        numer = round(frac * denom)
        approx = numer / denom
        err = abs(frac - approx)
        if err < best_err:
            best_err = err
            if numer == 0:
                best_str = f'{whole}"' if whole else '0"'
            elif numer == denom:
                best_str = f'{whole + 1}"'
            elif whole:
                best_str = f'{whole}-{numer}/{denom}"'
            else:
                best_str = f'{numer}/{denom}"'

    return best_str or f'{inches:.3f}"'

_TOKENS = {
    '(A)': 'A',
    '(B)': 'B',
    '(C)': 'C',
    '(D)': 'D',
    '(Rb)': 'bend_radius',
}

_TOKEN_RE = re.compile(r'\(A\)|\(B\)|\(C\)|\(D\)|\(Rb\)')

def _expand_name(template: str, params: "Parameters") -> str:
    """Replace identifier tokens in *template* with fractional-inch values."""
    def _replace(m):
        field = _TOKENS.get(m.group(0))
        if field is None:
            return m.group(0)
        return _mm_to_frac_inch(getattr(params, field))
    return _TOKEN_RE.sub(_replace, template)

# ---------------------------------------------------------------------------
# Dataclass
# ---------------------------------------------------------------------------

@dataclass
class Parameters:
    A: float                # Thread / shank diameter (mm)
    B: float                # Total length (mm)
    C: float                # Hook height (mm)
    D: float                # Thread length (mm)
    bend_radius: float      # Hook radius – inside bend (mm)
    show_thread: bool       # Stepped thread detail on/off
    line_color: int         # Line colour index for 3D elements
    output_mode: int        # 0 = elements, 1 = fixture
    fixture_catalog: str    # Fixture catalogue name
    fixture_name_raw: str   # Raw template string from the UI
    fixture_name: str       # Resolved name (tokens replaced)
    material: str           # Allplan attribute 508

    @classmethod
    def from_build_ele(cls, build_ele) -> "Parameters":
        raw = build_ele.fixture_name.value
        tmp = cls(
            A                = build_ele.A.value,
            B                = build_ele.B.value,
            C                = build_ele.C.value,
            D                = build_ele.D.value,
            bend_radius      = build_ele.bend_radius.value,
            show_thread      = build_ele.show_thread.value,
            line_color       = build_ele.line_color.value,
            output_mode      = build_ele.output_mode.value,
            fixture_catalog  = build_ele.fixture_catalog.value,
            fixture_name_raw = raw,
            fixture_name     = raw,  # placeholder – replaced below
            material         = build_ele.material.value,
        )
        tmp.fixture_name = _expand_name(raw, tmp)
        return tmp

    def validate(self) -> list:
        """Return list of error strings. Empty list = valid."""
        errors = []
        if self.D >= self.B:
            errors.append("Thread length D must be less than total length B.")
        if self.C <= self.bend_radius:
            errors.append("Hook height C must be greater than the bend radius.")
        if self.bend_radius < self.A:
            errors.append("Bend radius must be >= shank diameter A to avoid self-intersection.")
        return errors


# ===========================================================================
# Section 2 — 3D Geometry
# ===========================================================================

"""
geometry_builder.py
Builds the simplified 3D solid for the J-bolt fixture.

Coordinate system — insertion point at top of the thread end:
+Z = upward (thread tip)
-Z = downward (into concrete)
+X = hook-open direction (the J curves toward +X)

Bolt section Z/X positions:
Thread end  : X=0,           Z= 0 to Z=+D
Shank       : X=0,           Z= 0 to Z=-shank_h
shank_bottom: (0, 0, -shank_h)
Arc centre  : (cl_radius, 0, -shank_h)
Arc start   : (0, 0, -shank_h)
Arc end     : (2*cl_radius, 0, -shank_h)
Hook leg    : from arc_end going +Z for hook_len

Length relationships (diagram labels A, B, C, D):
B = D + shank_h  =>  shank_h = B - D
C = Rb + hook_len  =>  hook_len = C - Rb  (min = r)

Key Allplan 2026 API notes:
- Geo.Circle3D does NOT exist.
- BRep3D.CreateSweptBRep3D does NOT exist.
- Use Geo.CreateSweptBRep3D(profiles, path, closecaps, railrotation)
  ALL arguments POSITIONAL.
- Arc3D: Geo.Arc3D(AxisPlacement3D, minorR, majorR, startAngle, deltaAngle)

Polyhedron conversion:
Each BRep3D section is tessellated to Polyhedron3D via
Geo.Tesselate(brep, density, maxAngle, minEdge, maxEdge).
density=0.1, all other limits=0.0 (let density drive quality).
All parts are then combined into one solid via iterative Geo.MakeUnion,
and returned as a single ModelElement3D.
"""

APPROX_DENSITY = 0.1
APPROX_MAX_ANGLE = 0.0
APPROX_MIN_EDGE = 0.0
APPROX_MAX_EDGE = 0.0

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _perp_vector(v: Geo.Vector3D) -> Geo.Vector3D:
    """Perpendicular unit vector via manual cross product (no .Cross() in API)."""
    x, y, z = v.X, v.Y, v.Z
    if abs(z) < 0.9:
        rx, ry, rz = y, -x, 0.0
    else:
        rx, ry, rz = 0.0, z, -y
    mag = math.sqrt(rx*rx + ry*ry + rz*rz)
    if mag < 1e-9:
        rx, ry, rz, mag = 1.0, 0.0, 0.0, 1.0
    return Geo.Vector3D(rx / mag, ry / mag, rz / mag)

def _brep_cylinder(origin, radius, height, z_axis):
    """Return a raw BRep3D cylinder."""
    x_axis = _perp_vector(z_axis)
    placement = Geo.AxisPlacement3D(origin, x_axis, z_axis)
    return Geo.BRep3D.CreateCylinder(placement, radius, height)

def _brep_swept_bend(shank_bottom, sweep_radius, pipe_radius):
    """
    Sweep a circular pipe profile along a 180-deg arc.
    Returns BRep3D.
    """
    arc_centre = Geo.Point3D(
        shank_bottom.X + sweep_radius,
        shank_bottom.Y,
        shank_bottom.Z
    )

    path_x_axis = Geo.Vector3D(-1, 0, 0)
    path_z_axis = Geo.Vector3D(0, -1, 0)
    path_placement = Geo.AxisPlacement3D(arc_centre, path_x_axis, path_z_axis)
    path_arc = Geo.Arc3D(
        path_placement,
        sweep_radius, sweep_radius,
        0.0,
        math.pi
    )

    prof_z_axis = Geo.Vector3D(0, 0, -1)
    prof_x_axis = _perp_vector(prof_z_axis)
    prof_placement = Geo.AxisPlacement3D(shank_bottom, prof_x_axis, prof_z_axis)
    profile_arc = Geo.Arc3D(
        prof_placement,
        pipe_radius, pipe_radius,
        0.0, 2.0 * math.pi
    )

    err, brep = Geo.CreateSweptBRep3D(
        [profile_arc],
        path_arc,
        True,
        Geo.SweepRotationType.Unlocked
    )

    if err != Geo.eOK:
        raise RuntimeError(
            f"Geo.CreateSweptBRep3D error code {err}. "
            "Ensure bend_radius (Rb) >= shank radius (A/2)."
        )

    return brep

def _to_polyhedron(brep):
    """
    Tessellate a BRep3D to Polyhedron3D.
    Signature: Geo.Tesselate(brep, density, maxAngle, minEdge, maxEdge)
               -> (eGeometryErrorCode, Polyhedron3D)
    """
    err, poly = Geo.Tesselate(
        brep,
        APPROX_DENSITY,
        APPROX_MAX_ANGLE,
        APPROX_MIN_EDGE,
        APPROX_MAX_EDGE
    )
    if err != Geo.eOK:
        raise RuntimeError(f"Geo.Tesselate failed with error code {err}.")
    return poly

def _union_all(polyhedrons):
    """
    Iteratively MakeUnion a list of Polyhedron3D into one solid.
    Returns the combined Polyhedron3D.
    """
    if not polyhedrons:
        raise ValueError("No polyhedrons to union.")
    result = polyhedrons[0]
    for poly in polyhedrons[1:]:
        err, result = Geo.MakeUnion(result, poly)
        if err != Geo.eOK:
            raise RuntimeError(f"MakeUnion failed with error code {err}.")
    return result

# ---------------------------------------------------------------------------
# Public build function
# ---------------------------------------------------------------------------

def build_3d(params):
    """
    Returns a list containing a single ModelElement3D for the complete J-bolt.

    All BRep3D sections are tessellated to Polyhedron3D (density=0.1)
    via Geo.Tesselate, then combined into one solid via Geo.MakeUnion.

    Sections:
    1. Thread end — cylinder +Z, length D
    2. Shank      — cylinder -Z, length shank_h = B - D
    3. J-bend     — 180-deg swept arc, curves +X from shank bottom
    4. Hook leg   — cylinder +Z from arc end, length hook_len
    """
    A = params.A
    B = params.B
    C = params.C
    D = params.D
    Rb = params.bend_radius
    r = A / 2.0

    com_prop = Settings.AllplanGlobalSettings.GetCurrentCommonProperties()
    com_prop.Color = params.line_color

    cl_radius = Rb + r
    shank_h = max(B - D, r)
    hook_len = max(C - Rb, r)

    breps = []

    # 1. Thread end (Z = -D -> 0)
    if params.show_thread:
        num_steps = max(4, round(D / 1.5))
        seg_h = D / num_steps
        z_cur = -D
        for i in range(num_steps):
            seg_r = r if (i % 2 == 0) else r * 0.85
            breps.append(_brep_cylinder(
                Geo.Point3D(0, 0, z_cur), seg_r, seg_h,
                Geo.Vector3D(0, 0, 1)
            ))
            z_cur += seg_h
    else:
        breps.append(_brep_cylinder(
            Geo.Point3D(0, 0, -D), r, D,
            Geo.Vector3D(0, 0, 1)
        ))

    # 2. Shank (Z = -D -> -(D + shank_h))
    breps.append(_brep_cylinder(
        Geo.Point3D(0, 0, -D), r, shank_h,
        Geo.Vector3D(0, 0, -1)
    ))

    # 3. J-bend
    shank_bottom = Geo.Point3D(0, 0, -(D + shank_h))
    breps.append(_brep_swept_bend(shank_bottom, cl_radius, r))

    # 4. Hook return leg
    hook_origin = Geo.Point3D(2 * cl_radius, 0, -(D + shank_h))
    breps.append(_brep_cylinder(
        hook_origin, r, hook_len,
        Geo.Vector3D(0, 0, 1)
    ))

    # -- Tessellate each BRep to Polyhedron (density 0.1) ------------------
    polyhedrons = [_to_polyhedron(b) for b in breps]

    # -- Union all into one solid -------------------------------------------
    combined = _union_all(polyhedrons)

    return [Base.ModelElement3D(com_prop, combined)]


# ===========================================================================
# Section 3 — 2D Symbol
# ===========================================================================

"""
symbol_builder.py
Generates six orthogonal 2D views for the J-bolt fixture.

Coordinate system:
Insertion point = (ox, oy) = base of thread section (top of shank)
+Y = upward (thread tip direction)
-Y = downward (into concrete / hook direction)
+X = hook-open direction (front view)

Key geometry:
Thread section : oy -> oy + D  (upward)
Shank          : oy -> oy - shank_h  (downward)
Arc centre     : front = (ox + cl_r, oy - shank_h)
                 rear  = (ox - cl_r, oy - shank_h)
                 side  = (ox,        oy - shank_h)  radius = r (pipe radius only)
Hook leg       : rises from arc end for hook_len

Allplan Arc2D API (2026):
Arc2D(center, minor, major, axisangle, startangle, endangle, counterClockwise)
minor / major : equal for circular arc (= radius)
axisangle     : 0.0 for unrotated circle
startangle    : absolute start angle in radians (0=right, pi/2=up, pi=left, 3pi/2=down)
endangle      : absolute end angle in radians
counterClockwise: False = CW sweep (downward bends)

Circle shorthand: Arc2D(center, radius, counterClockwise)

Side view interpretation:
Looking along the hook axis, the J-bolt silhouette is simply a rectangle
(width = 2r = shank diameter) with a small semicircular cap at the bottom
(radius = r, centre at arc_cy). The walls run the full height from thread
tip (oy+D) down to arc_cy. The hook cross-section is a small circle at
(ox, arc_cy - r) i.e. at the bottom centre of the semicircle.
"""

STROKE_SOLID = 1
STROKE_CHAIN = 3
PEN_NORMAL = 1
PEN_YELLOW = 2

# ---------------------------------------------------------------------------
# Primitives
# ---------------------------------------------------------------------------

def _com(stroke=STROKE_SOLID, pen=PEN_NORMAL):
    com = Settings.AllplanGlobalSettings.GetCurrentCommonProperties()
    com.Stroke = stroke
    try: com.Color = pen
    except AttributeError: pass
    try: com.Pen = pen
    except AttributeError: pass
    return com

def _line(x1, y1, x2, y2, stroke=STROKE_SOLID, pen=PEN_NORMAL):
    return Base.ModelElement2D(
        _com(stroke, pen),
        Geo.Line2D(Geo.Point2D(x1, y1), Geo.Point2D(x2, y2))
    )

def _arc(cx, cy, radius, start_deg, end_deg, cw=True):
    return Base.ModelElement2D(
        _com(STROKE_SOLID, PEN_NORMAL),
        Geo.Arc2D(
            Geo.Point2D(cx, cy),
            radius,
            radius,
            0.0,
            math.radians(start_deg),
            math.radians(end_deg),
            not cw
        )
    )

def _circle(cx, cy, radius):
    return Base.ModelElement2D(
        _com(STROKE_SOLID, PEN_NORMAL),
        Geo.Arc2D(Geo.Point2D(cx, cy), radius, True)
    )

def _cross(cx, cy, size):
    """Yellow solid crosshair — PEN_YELLOW sentinel used by _view_raw()."""
    h = size * 0.7
    return [
        _line(cx - h, cy, cx + h, cy, STROKE_SOLID, PEN_YELLOW),
        _line(cx, cy - h, cx, cy + h, STROKE_SOLID, PEN_YELLOW),
    ]

def _thread_lines(ox, oy_bot, oy_top, r, num=4):
    elems = []
    seg_h = (oy_top - oy_bot) / num
    for i in range(num):
        y = oy_bot + i * seg_h
        w = r if (i % 2 == 0) else r * 0.85
        elems.append(_line(ox - w, y, ox + w, y))
    return elems

def _derived(params):
    r = params.A / 2.0
    cl_r = params.bend_radius + r
    shank_h = max(params.B - params.D, r)
    hook_len = max(params.C - params.bend_radius, r)
    return dict(
        r=r, cl_r=cl_r, shank_h=shank_h, hook_len=hook_len,
        D=params.D, B=params.B, C=params.C, A=params.A, Rb=params.bend_radius
    )

# ---------------------------------------------------------------------------
# View builders
# ---------------------------------------------------------------------------

def _front_view(ox, oy, g):
    r, D, shank_h, cl_r, hook_len = (
        g['r'], g['D'], g['shank_h'], g['cl_r'], g['hook_len'])
    arc_cx = ox + cl_r
    arc_cy = oy - shank_h
    hook_ox = ox + 2 * cl_r
    elems = []
    elems += [
        _line(ox - r, oy + D, ox + r, oy + D),
        _line(ox - r, oy, ox + r, oy),
        _line(ox - r, oy, ox - r, oy + D),
        _line(ox + r, oy, ox + r, oy + D),
    ]
    if g.get('show_thread', True):
        elems += _thread_lines(ox, oy, oy + D, r, max(4, round(D / 1.5)))
    elems += [
        _line(ox - r, oy, ox - r, arc_cy),
        _line(ox + r, oy, ox + r, arc_cy),
    ]
    elems += [
        _arc(arc_cx, arc_cy, cl_r + r, 180, 360, cw=False),
        _arc(arc_cx, arc_cy, cl_r - r, 180, 360, cw=False),
    ]
    elems += [
        _line(hook_ox - r, arc_cy, hook_ox - r, arc_cy + hook_len),
        _line(hook_ox + r, arc_cy, hook_ox + r, arc_cy + hook_len),
        _line(hook_ox - r, arc_cy + hook_len, hook_ox + r, arc_cy + hook_len),
    ]
    elems += _cross(ox, oy + D, r * 3)
    return elems

def _rear_view(ox, oy, g):
    r, D, shank_h, cl_r, hook_len = (
        g['r'], g['D'], g['shank_h'], g['cl_r'], g['hook_len'])
    arc_cx = ox - cl_r
    arc_cy = oy - shank_h
    hook_ox = ox - 2 * cl_r
    elems = []
    elems += [
        _line(ox - r, oy + D, ox + r, oy + D),
        _line(ox - r, oy, ox + r, oy),
        _line(ox - r, oy, ox - r, oy + D),
        _line(ox + r, oy, ox + r, oy + D),
    ]
    if g.get('show_thread', True):
        elems += _thread_lines(ox, oy, oy + D, r, max(4, round(D / 1.5)))
    elems += [
        _line(ox - r, oy, ox - r, arc_cy),
        _line(ox + r, oy, ox + r, arc_cy),
    ]
    elems += [
        _arc(arc_cx, arc_cy, cl_r + r, 0, 180, cw=True),
        _arc(arc_cx, arc_cy, cl_r - r, 0, 180, cw=True),
    ]
    elems += [
        _line(hook_ox - r, arc_cy, hook_ox - r, arc_cy + hook_len),
        _line(hook_ox + r, arc_cy, hook_ox + r, arc_cy + hook_len),
        _line(hook_ox - r, arc_cy + hook_len, hook_ox + r, arc_cy + hook_len),
    ]
    elems += _cross(ox, oy + D, r * 3)
    return elems

def _side_view(ox, oy, g):
    r, D, shank_h, cl_r = g['r'], g['D'], g['shank_h'], g['cl_r']
    arc_cy = oy - shank_h - cl_r
    elems = [
        _line(ox - r, oy + D, ox + r, oy + D),
        _line(ox - r, oy + D, ox - r, arc_cy),
        _line(ox + r, oy + D, ox + r, arc_cy),
    ]
    if g.get('show_thread', True):
        elems += _thread_lines(ox, oy, oy + D, r, max(4, round(D / 1.5)))
    elems.append(_arc(ox, arc_cy, r, 0, 180, cw=True))
    elems += _cross(ox, oy + D, r * 3)
    return elems

def _top_view(ox, oy, g):
    r, cl_r = g['r'], g['cl_r']
    hook_ox = ox + 2 * cl_r
    elems = [
        _circle(ox, oy, r),
        _circle(hook_ox, oy, r),
        _line(ox, oy - r, hook_ox, oy - r),
        _line(ox, oy + r, hook_ox, oy + r),
    ]
    elems += _cross(ox, oy, r * 3)
    return elems

def _bottom_view(ox, oy, g):
    return _top_view(ox, oy, g)

def _end_view(ox, oy, g):
    r = g['r']
    return [_circle(ox, oy, r)] + _cross(ox, oy, r * 4)

# ---------------------------------------------------------------------------
# Public entry point
# ---------------------------------------------------------------------------

def build_2d(params, offset_x=0.0, offset_y=0.0):
    """
    Returns flat list of ModelElement2D for all six orthogonal views.
    Layout (left to right): Top | Left Side | Right Side | Front | Back | Bottom
    """
    g = _derived(params)
    g['show_thread'] = getattr(params, 'show_thread', True)

    r, cl_r = g['r'], g['cl_r']
    elev_w = 2 * (cl_r + r) + r * 6
    side_w = 2 * r + r * 6
    plan_w = 2 * cl_r + 2 * r + r * 4
    gap = r * 4

    widths = [plan_w, side_w, side_w, elev_w, elev_w, plan_w]
    ox_list = [offset_x]
    for w in widths[:-1]:
        ox_list.append(ox_list[-1] + w + gap)

    oy = offset_y
    elements  = _top_view(   ox_list[0], oy, g)
    elements += _side_view(  ox_list[1], oy, g)
    elements += _side_view(  ox_list[2], oy, g)
    elements += _front_view( ox_list[3], oy, g)
    elements += _rear_view(  ox_list[4], oy, g)
    elements += _bottom_view(ox_list[5], oy, g)
    return elements

def _view_raw(view_fn, ox, oy, g):
    """
    Return (is_crosshair, elem) tuples for every element in a view.
    Crosshair elements are those built by _cross() which use PEN_YELLOW (2).
    This lets fixture_builder filter them before adding to a slide.
    """
    elems = view_fn(ox, oy, g)
    result = []
    for elem in elems:
        is_cross = False
        try:
            cp = elem.CommonProperties
            is_cross = (cp.Pen == PEN_YELLOW or cp.Color == PEN_YELLOW)
        except AttributeError:
            pass
        result.append((is_cross, elem))
    return result


# ===========================================================================
# Section 4 — Fixture Builder
# ===========================================================================

"""
fixture_builder.py
Converts 3D geometry and 2D symbol views into an Allplan fixture point placement.

Based on the official FixturePointPlacement.py example.

ModelElement2D has no GetGeometry() / GetCommonProperties() getters after
construction. Translation is applied via TransformationList (Matrix3D with
Z=0). Crosshairs are filtered via symbol_builder._view_raw() which tags
each element with an is_crosshair flag before ModelElement2D is constructed.
"""

def _make_3d_slide(elements_3d):
    """Wrap 3D model elements into a FixtureSlideElement (3D view)."""
    slide_prop = Precast.FixtureSlideProperties()
    slide_prop.ViewType = Precast.FixtureSlideViewType.e3D_VIEW
    slide_prop.VisibilityGeo3D = True
    slide_prop.VisibilityGeo2D = False
    return Precast.FixtureSlideElement(slide_prop, elements_3d)

def _make_2d_slide(view_fn, ox, oy, g, crosshair_ox, crosshair_oy,
                   view_type, symbol_builder_module):
    """
    Build a FixtureSlideElement for one orthographic view.
    - Calls symbol_builder_module._view_raw() to get (is_crosshair, elem)
      pairs so crosshairs can be excluded before slide assembly.
    - Translates every surviving element so its crosshair sits at (0, 0)
      using TransformationList with a Matrix3D encoding the 2D shift.
    """
    dx = -crosshair_ox
    dy = -crosshair_oy

    matrix = Geo.Matrix3D()
    matrix.SetTranslation(Geo.Vector3D(dx, dy, 0))

    tagged = symbol_builder_module._view_raw(view_fn, ox, oy, g)

    translated = []
    for is_cross, elem in tagged:
        if is_cross:
            continue
        elem.TransformationList = [matrix]
        translated.append(elem)

    slide_prop = Precast.FixtureSlideProperties()
    slide_prop.ViewType = view_type
    slide_prop.VisibilityGeo3D = False
    slide_prop.VisibilityGeo2D = True

    return Precast.FixtureSlideElement(slide_prop, translated)

def build_fixture(params, elements_3d, symbol_builder_module):
    """Returns a list containing a single FixturePlacementElement."""
    g = symbol_builder_module._derived(params)
    g['show_thread'] = getattr(params, 'show_thread', True)
    r, cl_r = g['r'], g['cl_r']
    D = params.D

    elev_w = 2 * (cl_r + r) + r * 6
    side_w = 2 * r + r * 6
    plan_w = 2 * cl_r + 2 * r + r * 4
    gap = r * 4

    widths = [plan_w, side_w, side_w, elev_w, elev_w, plan_w]
    ox_list = [0.0]
    for w in widths[:-1]:
        ox_list.append(ox_list[-1] + w + gap)
    oy = 0.0

    crosshairs = [
        (ox_list[0], oy),       # top view
        (ox_list[1], oy + D),   # left side
        (ox_list[2], oy + D),   # right side
        (ox_list[3], oy + D),   # front
        (ox_list[4], oy + D),   # rear
        (ox_list[5], oy),       # bottom view
    ]

    view_builders = [
        symbol_builder_module._top_view,
        symbol_builder_module._side_view,
        symbol_builder_module._side_view,
        symbol_builder_module._front_view,
        symbol_builder_module._rear_view,
        symbol_builder_module._bottom_view,
    ]

    view_types = [
        Precast.FixtureSlideViewType.e2D_TOP_VIEW,
        Precast.FixtureSlideViewType.e2D_LEFT_VIEW,
        Precast.FixtureSlideViewType.e2D_RIGHT_VIEW,
        Precast.FixtureSlideViewType.e2D_FRONT_VIEW,
        Precast.FixtureSlideViewType.e2D_BACK_VIEW,
        Precast.FixtureSlideViewType.eBOTTOM_VIEW,
    ]

    slides = [_make_3d_slide(elements_3d)]
    for i, (builder, (chx, chy), vt) in enumerate(zip(view_builders, crosshairs, view_types)):
        slides.append(
            _make_2d_slide(builder, ox_list[i], oy, g, chx, chy, vt, symbol_builder_module)
        )

    fix_props = Precast.FixtureProperties()
    fix_props.Type = Precast.MacroType.ePoint_Fixture
    fix_props.SubType = Precast.MacroSubType.eUseNoSpecialSubType
    fix_props.Name = params.fixture_name

    fixture_element = Precast.FixtureElement(fix_props, slides)
    fixture_element.SetHash(
        hashlib.sha224(str(fixture_element).encode('utf-8')).hexdigest()
    )

    place_props = Precast.FixturePlacementProperties()
    place_props.Name = params.fixture_name
    place_props.OutlineType = Precast.OutlineType.eBUILTIN_OUTLINE_TYPE_NO_AFFECT

    com_prop = BaseEle.CommonProperties()
    com_prop.GetGlobalProperties()
    com_prop.Color = params.line_color

    fixture_placement = Precast.FixturePlacementElement(
        com_prop,
        place_props,
        fixture_element
    )

    attr     = BaseEle.AttributeString(508, params.material)
    attr_set = BaseEle.AttributeSet([attr])
    attrs    = BaseEle.Attributes([attr_set])
    fixture_placement.SetAttributes(attrs)
    return [fixture_placement]


# ===========================================================================
# Section 5 — Entry Points
# ===========================================================================

def check_allplan_version(build_ele, version) -> bool:
    """Require Allplan 2024 (internal version 29) or later."""
    return float(version) >= 29.0

def create_element(build_ele, doc):
    """
    Main creation entry point.
    Returns (model_element_list, handles_list).

    output_mode == 0 : plain 3D elements + 2D views placed side by side
    output_mode == 1 : fixture point placement with 3D geometry and 2D slides
    """
    params = Parameters.from_build_ele(build_ele)

    errors = params.validate()
    if errors:
        msg = "J-Bolt Fixture — invalid parameters:\n\n" + \
              "\n".join(f"  • {e}" for e in errors)
        Utility.ShowMessageBox(msg, Utility.MB_OK)
        return [], []

    elements_3d = build_3d(params)

    if params.output_mode == 1:
        # Fixture mode — wrap 3D geometry and 2D slides into a fixture placement
        return build_fixture(params, elements_3d, sys.modules[__name__]), []

    # Elements mode — plain 3D + 2D views placed to the right of the 3D solid
    elements_2d = build_2d(params, offset_x=params.B * 2.5, offset_y=0)
    return elements_3d + elements_2d, []

def move_handle(build_ele, handle_prop, input_pnt, doc):
    """Drag-handle callback. handle_prop.Id identifies which parameter to update."""
    hid = handle_prop.Id
    if hid == "handle_B":
        build_ele.B.value = max(abs(input_pnt.Z), build_ele.D.value + 0.5)
    elif hid == "handle_C":
        build_ele.C.value = max(abs(input_pnt.X), build_ele.bend_radius.value + 0.1)
    elif hid == "handle_D":
        build_ele.D.value = max(abs(input_pnt.Z), 0.5)
    return create_element(build_ele, doc)
