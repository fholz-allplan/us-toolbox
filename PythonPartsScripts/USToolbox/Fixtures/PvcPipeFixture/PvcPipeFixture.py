"""
PvcPipeFixture.py
Allplan PythonPart — PVC Pipe Fixture
Minimum Allplan version: 2024 (API version 29)

Sections:
Section 1 — Parameters
Section 2 — 3D Geometry
Section 3 — 2D Symbol
Section 4 — Fixture Builder
Section 5 — Entry Points

Entry points:
check_allplan_version — version guard
create_element        — builds 3D hollow tube + 2D six-view symbol or fixture placement
move_handle           — drag handles for pipe length (L) and diameter (D)
"""

import sys
import hashlib
import math
import re
from dataclasses import dataclass

import NemAll_Python_Utility as Utility          # type: ignore
import NemAll_Python_Geometry as Geo             # type: ignore
import NemAll_Python_BasisElements as Base       # type: ignore
import NemAll_Python_BaseElements as BaseEle     # type: ignore
import NemAll_Python_AllplanSettings as Settings # type: ignore
import NemAll_Python_Precast as Precast          # type: ignore


# ===========================================================================
# Section 1 — Parameters
# ===========================================================================

"""
Parameters dataclass for PVC Pipe PythonPart.
All linear values are in millimetres internally (Allplan native).

Wall thickness T defaults to 0.06 × D (SDR-35 approximation) and
is always recalculated from D (T = 0.06 × D) whenever D changes.

Token substitution in fixture_name:
(D) → outer diameter (always outer, regardless of diameter_mode)
(L) → pipe length

Example: "PVC Pipe (D) x (L)" → 'PVC Pipe 4" x 10"'
"""

_FRACTIONS = [2, 4, 8, 16, 32, 64]


def _mm_to_frac_inch(mm: float) -> str:
    """Convert a millimetre value to a fractional-inch string."""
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


# Token keys map token string → attribute name on Parameters.
# (D) maps to the outer_radius * 2 value; (L) maps to the L field.
# Because outer_radius is a derived field, _expand_name uses a special
# lookup that computes the outer diameter at substitution time.
_TOKENS = {
    '(D)': '_outer_diameter',   # virtual key — handled specially in _expand_name
    '(L)': 'L',
}
_TOKEN_RE = re.compile(r'\(D\)|\(L\)')


def _expand_name(template: str, params: "Parameters") -> str:
    """Replace (D) and (L) tokens with fractional-inch values."""
    def _replace(m):
        tok = m.group(0)
        if tok == '(D)':
            return _mm_to_frac_inch(params.outer_radius * 2.0)
        if tok == '(L)':
            return _mm_to_frac_inch(params.L)
        return tok
    return _TOKEN_RE.sub(_replace, template)


@dataclass
class Parameters:
    D:               float   # mm — raw diameter input (inner or outer per diameter_mode)
    diameter_mode:   int     # 0 = outer, 1 = inner
    T:               float   # mm — wall thickness (user-entered or derived default)
    L:               float   # mm — total pipe length
    orientation:     int     # 0 = horizontal (+Y), 1 = vertical (+Z)
    material:        str
    line_color:      int
    output_mode:     int
    fixture_catalog: str
    fixture_name_raw: str
    fixture_name:    str
    create_void:     bool    # True = also output a solid OD cylinder in the model
    create_knockout: bool    # True = output a short solid ID cylinder at knockout_depth
    knockout_depth:  float   # mm — distance from insertion point along pipe axis
    show_knockout_2d: bool   # True = also draw the knockout in the 2D symbol

    # Derived — set after construction; defaults allow the dataclass constructor to work
    outer_radius:    float = 0.0
    inner_radius:    float = 0.0

    @classmethod
    def from_build_ele(cls, build_ele) -> "Parameters":
        D = build_ele.D.value
        T = build_ele.T.value

        # Recalculate T only when D has changed since the last call.
        # prev_D is a hidden parameter that tracks the last seen D value.
        prev_D = build_ele.prev_D.value
        if abs(D - prev_D) > 0.001:          # D has changed
            T = D * 0.06
            build_ele.T.value = T
        build_ele.prev_D.value = D            # always update prev_D

        raw = build_ele.fixture_name.value
        tmp = cls(
            D=D,
            diameter_mode=build_ele.diameter_mode.value,
            T=T,
            L=build_ele.L.value,
            orientation=build_ele.orientation.value,
            material=build_ele.material.value,
            line_color=build_ele.line_color.value,
            output_mode=build_ele.output_mode.value,
            fixture_catalog=build_ele.fixture_catalog.value,
            fixture_name_raw=raw,
            fixture_name=raw,
            create_void=build_ele.create_void.value,
            create_knockout=build_ele.create_knockout.value,
            knockout_depth=build_ele.knockout_depth.value,
            show_knockout_2d=build_ele.show_knockout_2d.value,
        )

        # Derive radii
        if tmp.diameter_mode == 0:   # outer diameter entered
            tmp.outer_radius = D / 2.0
            tmp.inner_radius = tmp.outer_radius - T
        else:                        # inner diameter entered
            tmp.inner_radius = D / 2.0
            tmp.outer_radius = tmp.inner_radius + T

        tmp.fixture_name = _expand_name(raw, tmp)
        return tmp

    def validate(self) -> list:
        errors = []
        if self.T <= 0:
            errors.append("Wall thickness (T) must be greater than zero.")
        if self.L <= 0:
            errors.append("Length (L) must be greater than zero.")
        if self.outer_radius <= 0:
            errors.append("Diameter (D) must be greater than zero.")
        if self.inner_radius <= 0:
            errors.append("Wall thickness (T) is too large — inner radius is zero or negative.")
        elif self.inner_radius >= self.outer_radius:
            errors.append("Wall thickness (T) must be less than the outer radius.")
        if self.create_knockout and self.knockout_depth < 0:
            errors.append("Knockout depth (K) must be zero or greater.")
        if self.create_knockout and self.knockout_depth + 2.0 > self.L:
            errors.append("Knockout depth (K) + 2 mm must not exceed pipe length (L).")
        return errors


# ===========================================================================
# Section 2 — 3D Geometry
# ===========================================================================

"""
Coordinate system — insertion point at centre of the near end face.

Vertical orientation (orientation == 1):
  Pipe runs from Z = 0 (insertion point) upward to Z = +L.
  Near end face is in the XY plane.

Horizontal orientation (orientation == 0):
  Pipe runs from Y = 0 (insertion point) in the +Y direction to Y = +L.
  Near end face is in the XZ plane.

3D construction:
  Hollow tube built by sweeping two coaxial Arc3D profiles (outer + inner
  full circles) along a straight Line3D path using Geo.CreateSweptBRep3D.
  If that API does not produce a capped hollow tube, fall back to building
  separate outer / inner cylinders and using Geo.MakeSubtraction.
"""

APPROX_DENSITY   = 0.3
APPROX_MAX_ANGLE = 0.0
APPROX_MIN_EDGE  = 0.0
APPROX_MAX_EDGE  = 0.0


def _perp_vector(v: "Geo.Vector3D") -> "Geo.Vector3D":
    """Return a unit vector perpendicular to v (cross-product based)."""
    x, y, z = v.X, v.Y, v.Z
    if abs(z) < 0.9:
        rx, ry, rz = y, -x, 0.0
    else:
        rx, ry, rz = 0.0, z, -y
    mag = math.sqrt(rx * rx + ry * ry + rz * rz)
    if mag < 1e-9:
        rx, ry, rz, mag = 1.0, 0.0, 0.0, 1.0
    return Geo.Vector3D(rx / mag, ry / mag, rz / mag)


def _to_polyhedron(brep):
    """Tessellate a BRep3D to a Polyhedron3D."""
    err, poly = Geo.Tesselate(brep, APPROX_DENSITY, APPROX_MAX_ANGLE,
                              APPROX_MIN_EDGE, APPROX_MAX_EDGE)
    if err != Geo.eOK:
        raise RuntimeError(f"Geo.Tesselate failed: {err}")
    return poly


def _make_axis_and_path(orientation, L):
    """
    Return (z_axis, x_axis, placement, path) for the given orientation.
    orientation == 0 → horizontal (+Y)
    orientation == 1 → vertical (+Z)
    """
    if orientation == 1:
        z_axis   = Geo.Vector3D(0, 0, 1)
        path_end = Geo.Point3D(0, 0, L)
    else:
        z_axis   = Geo.Vector3D(0, 1, 0)
        path_end = Geo.Point3D(0, L, 0)

    x_axis    = _perp_vector(z_axis)
    origin    = Geo.Point3D(0, 0, 0)
    placement = Geo.AxisPlacement3D(origin, x_axis, z_axis)
    path      = Geo.Line3D(origin, path_end)
    return z_axis, x_axis, placement, path


def build_3d(params) -> list:
    """
    Build the hollow pipe as a swept BRep3D with two coaxial Arc3D profiles.
    Falls back to MakeSubtraction if the dual-profile sweep does not produce
    a capped hollow tube.
    """
    OR = params.outer_radius
    IR = params.inner_radius
    L  = params.L

    _, _, placement, path = _make_axis_and_path(params.orientation, L)

    outer_profile = Geo.Arc3D(placement, OR, OR, 0.0, 2.0 * math.pi)
    inner_profile = Geo.Arc3D(placement, IR, IR, 0.0, 2.0 * math.pi)

    err, brep = Geo.CreateSweptBRep3D(
        [outer_profile, inner_profile],
        path,
        True,
        Geo.SweepRotationType.Unlocked
    )

    if err == Geo.eOK:
        pipe_poly = _to_polyhedron(brep)
    else:
        # Fallback: build outer cylinder, subtract inner cylinder
        _, _, placement2, _ = _make_axis_and_path(params.orientation, L)
        outer_brep = Geo.BRep3D.CreateCylinder(placement2, OR, L)
        outer_poly = _to_polyhedron(outer_brep)

        _, _, placement3, _ = _make_axis_and_path(params.orientation, L)
        inner_brep = Geo.BRep3D.CreateCylinder(placement3, IR, L)
        inner_poly = _to_polyhedron(inner_brep)

        sub_err, pipe_poly = Geo.MakeSubtraction(outer_poly, inner_poly)
        if sub_err != Geo.eOK:
            raise RuntimeError(f"MakeSubtraction failed: {sub_err}")

    com_prop = Settings.AllplanGlobalSettings.GetCurrentCommonProperties()
    com_prop.Color = params.line_color

    return [Base.ModelElement3D(com_prop, pipe_poly)]


def build_void(params) -> list:
    """
    Returns a list containing a single ModelElement3D — a solid cylinder
    matching the pipe's outer diameter and length, used as a precast void element.
    Not included in any fixture slide.
    """
    OR = params.outer_radius
    L  = params.L

    _, _, placement, _ = _make_axis_and_path(params.orientation, L)

    void_brep = Geo.BRep3D.CreateCylinder(placement, OR, L)
    void_poly = _to_polyhedron(void_brep)

    com_prop = Settings.AllplanGlobalSettings.GetCurrentCommonProperties()
    com_prop.Color = params.line_color

    return [Base.ModelElement3D(com_prop, void_poly)]


KNOCKOUT_HEIGHT = 2.0   # mm — thickness of the knockout disc


def build_knockout(params) -> list:
    """
    Returns a list containing a single ModelElement3D — a short solid cylinder
    coaxial with the pipe, with radius equal to the pipe's inner radius (ID)
    and height KNOCKOUT_HEIGHT (2 mm). Positioned so that its near face is at
    knockout_depth along the pipe axis from the insertion point.
    """
    IR = params.inner_radius
    depth = params.knockout_depth

    # Place the disc's near face at `depth` along the pipe axis.
    if params.orientation == 1:                    # vertical (+Z)
        origin = Geo.Point3D(0, 0, depth)
        z_axis = Geo.Vector3D(0, 0, 1)
    else:                                          # horizontal (+Y)
        origin = Geo.Point3D(0, depth, 0)
        z_axis = Geo.Vector3D(0, 1, 0)

    x_axis    = _perp_vector(z_axis)
    placement = Geo.AxisPlacement3D(origin, x_axis, z_axis)

    ko_brep = Geo.BRep3D.CreateCylinder(placement, IR, KNOCKOUT_HEIGHT)
    ko_poly = _to_polyhedron(ko_brep)

    com_prop = Settings.AllplanGlobalSettings.GetCurrentCommonProperties()
    com_prop.Color = params.line_color

    return [Base.ModelElement3D(com_prop, ko_poly)]


# ===========================================================================
# Section 3 — 2D Symbol
# ===========================================================================

"""
Six orthographic views of a PVC pipe.

Insertion / crosshair point = centre of near end face = (ox, oy).

Horizontal pipe (orientation == 0), pipe runs along +Y:
  Front / Back views  : two concentric circles (end-on looking down +Y axis)
  Top / Bottom / Left / Right : two pairs of parallel lines (profile)

Vertical pipe (orientation == 1), pipe runs along +Z:
  Top / Bottom views  : two concentric circles (looking down/up along +Z axis)
  Front / Back / Left / Right : two vertical rectangle outlines (elevation)

Line style conventions:
  Outer wall edges        : STROKE_SOLID (1)
  Inner bore near cap     : STROKE_SOLID (1)
  Inner bore far cap      : STROKE_CHAIN (3)  — hidden/dashed
  Crosshair lines         : STROKE_SOLID, PEN_YELLOW (sentinel colour)
"""

STROKE_SOLID = 1
STROKE_CHAIN = 3
PEN_NORMAL   = 1
PEN_YELLOW   = 2


def _com(stroke=STROKE_SOLID, pen=PEN_NORMAL):
    com = Settings.AllplanGlobalSettings.GetCurrentCommonProperties()
    com.Stroke = stroke
    try:
        com.Color = pen
    except AttributeError:
        pass
    try:
        com.Pen = pen
    except AttributeError:
        pass
    return com


def _line(x1, y1, x2, y2, stroke=STROKE_SOLID, pen=PEN_NORMAL):
    return Base.ModelElement2D(
        _com(stroke, pen),
        Geo.Line2D(Geo.Point2D(x1, y1), Geo.Point2D(x2, y2))
    )


def _circle(cx, cy, radius):
    return Base.ModelElement2D(
        _com(STROKE_SOLID, PEN_NORMAL),
        Geo.Arc2D(Geo.Point2D(cx, cy), radius, True)
    )


def _cross(cx, cy, size):
    h = size * 0.7
    return [
        _line(cx - h, cy,     cx + h, cy,     STROKE_SOLID, PEN_YELLOW),
        _line(cx,     cy - h, cx,     cy + h, STROKE_SOLID, PEN_YELLOW),
    ]


def _derived(params):
    return dict(
        OR          = params.outer_radius,
        IR          = params.inner_radius,
        L           = params.L,
        orientation = params.orientation,
        show_ko     = bool(params.create_knockout) and bool(params.show_knockout_2d),
        ko_depth    = params.knockout_depth,
        ko_height   = KNOCKOUT_HEIGHT,
    )


def _knockout_lines_profile(ox, oy, g, extend_dir=1):
    """
    Draw the knockout in a profile view where the pipe axis is horizontal
    (runs along +X from ox) — used by _profile_view_horiz.

    Renders the 2 mm knockout disc as a thin rectangle inside the bore:
      near face at ox + K, far face at ox + K + 2 mm.
    Spans the full bore height (± IR).

    extend_dir = +1 : pipe extends in +X (right)
    extend_dir = -1 : pipe extends in -X (left, mirrored for _left variant)
    """
    if not g['show_ko']:
        return []
    IR = g['IR']
    K  = g['ko_depth'] * extend_dir
    H  = g['ko_height'] * extend_dir
    x_near = ox + K
    x_far  = ox + K + H
    return [
        _line(x_near, oy - IR, x_near, oy + IR),   # near face
        _line(x_far,  oy - IR, x_far,  oy + IR),   # far face
        _line(x_near, oy + IR, x_far,  oy + IR),   # top (bore-side)
        _line(x_near, oy - IR, x_far,  oy - IR),   # bottom (bore-side)
    ]


def _knockout_lines_profile_up(ox, oy, g):
    """
    Draw the knockout in a profile view where the pipe axis is vertical
    (runs along +Y from oy) — used by _profile_view_horiz_top and
    _elevation_view_vert.
    """
    if not g['show_ko']:
        return []
    IR = g['IR']
    K  = g['ko_depth']
    H  = g['ko_height']
    y_near = oy + K
    y_far  = oy + K + H
    return [
        _line(ox - IR, y_near, ox + IR, y_near),   # near face
        _line(ox - IR, y_far,  ox + IR, y_far),    # far face
        _line(ox - IR, y_near, ox - IR, y_far),    # left (bore-side)
        _line(ox + IR, y_near, ox + IR, y_far),    # right (bore-side)
    ]


# ---------------------------------------------------------------------------
# Horizontal pipe (orientation == 0) view helpers
# ---------------------------------------------------------------------------

def _end_view_horiz(ox, oy, g):
    """
    Front / Back view — end-on cross-section (two concentric circles).
    Looking straight along the pipe axis (+Y), so the view shows the
    circular cross-section.
    """
    OR, IR = g['OR'], g['IR']
    elems = [
        _circle(ox, oy, OR),   # outer wall circle
        _circle(ox, oy, IR),   # inner bore circle
    ]
    elems += _cross(ox, oy, OR * 1.5)
    return elems


def _profile_view_horiz(ox, oy, g):
    """
    Top / Bottom / Left / Right view — pipe side profile.
    Pipe runs from ox (near end) to ox + L (far end).
    Outer wall drawn solid; inner bore near cap solid, far cap dashed.
    """
    OR, IR, L = g['OR'], g['IR'], g['L']
    elems = [
        # Outer wall rectangle
        _line(ox,     oy - OR, ox + L, oy - OR),                  # outer bottom
        _line(ox,     oy + OR, ox + L, oy + OR),                  # outer top
        _line(ox,     oy - OR, ox,     oy + OR),                  # near-end outer cap
        _line(ox + L, oy - OR, ox + L, oy + OR),                  # far-end outer cap
        # Inner bore rectangle
        _line(ox,     oy - IR, ox + L, oy - IR),                  # inner bottom
        _line(ox,     oy + IR, ox + L, oy + IR),                  # inner top
        _line(ox,     oy - IR, ox,     oy + IR),                  # near bore cap (solid)
        _line(ox + L, oy - IR, ox + L, oy + IR, STROKE_CHAIN),    # far bore cap (dashed)
    ]
    elems += _knockout_lines_profile(ox, oy, g, extend_dir=+1)
    elems += _cross(ox, oy, OR * 1.5)
    return elems




def _profile_view_horiz_left(ox, oy, g):
    """
    Left view (horizontal pipe) — pipe runs to the LEFT of the insertion point.
    Objects appear to the left: far end at ox - L, near end at ox.
    """
    OR, IR, L = g['OR'], g['IR'], g['L']
    elems = [
        # Outer wall rectangle (pipe extends left)
        _line(ox - L, oy - OR, ox,     oy - OR),                  # outer bottom
        _line(ox - L, oy + OR, ox,     oy + OR),                  # outer top
        _line(ox,     oy - OR, ox,     oy + OR),                  # near-end outer cap (right)
        _line(ox - L, oy - OR, ox - L, oy + OR),                  # far-end outer cap (left)
        # Inner bore rectangle
        _line(ox - L, oy - IR, ox,     oy - IR),                  # inner bottom
        _line(ox - L, oy + IR, ox,     oy + IR),                  # inner top
        _line(ox,     oy - IR, ox,     oy + IR),                  # near bore cap (solid)
        _line(ox - L, oy - IR, ox - L, oy + IR, STROKE_CHAIN),    # far bore cap (dashed)
    ]
    elems += _knockout_lines_profile(ox, oy, g, extend_dir=-1)
    elems += _cross(ox, oy, OR * 1.5)
    return elems


def _profile_view_horiz_top(ox, oy, g):
    """
    Top / Bottom view (horizontal pipe) — rotated 90 degrees so objects appear
    ABOVE the insertion point.  Pipe runs upward: near end at oy, far end at oy + L.
    """
    OR, IR, L = g['OR'], g['IR'], g['L']
    elems = [
        # Outer wall rectangle (pipe extends upward)
        _line(ox - OR, oy,     ox - OR, oy + L),                  # outer left
        _line(ox + OR, oy,     ox + OR, oy + L),                  # outer right
        _line(ox - OR, oy,     ox + OR, oy),                      # near-end outer cap (bottom)
        _line(ox - OR, oy + L, ox + OR, oy + L),                  # far-end outer cap (top)
        # Inner bore rectangle
        _line(ox - IR, oy,     ox - IR, oy + L),                  # inner left
        _line(ox + IR, oy,     ox + IR, oy + L),                  # inner right
        _line(ox - IR, oy,     ox + IR, oy),                      # near bore cap (solid)
        _line(ox - IR, oy + L, ox + IR, oy + L, STROKE_CHAIN),    # far bore cap (dashed)
    ]
    elems += _knockout_lines_profile_up(ox, oy, g)
    elems += _cross(ox, oy, OR * 1.5)
    return elems

# ---------------------------------------------------------------------------
# Vertical pipe (orientation == 1) view helpers
# ---------------------------------------------------------------------------

def _end_view_vert(ox, oy, g):
    """
    Top / Bottom view for vertical pipe — end-on cross-section (concentric circles).
    """
    OR, IR = g['OR'], g['IR']
    elems = [
        _circle(ox, oy, OR),
        _circle(ox, oy, IR),
    ]
    elems += _cross(ox, oy, OR * 1.5)
    return elems


def _elevation_view_vert(ox, oy, g):
    """
    Front / Back / Left / Right view for vertical pipe — elevation.
    Pipe runs from oy (near end, insertion point) upward to oy + L.
    """
    OR, IR, L = g['OR'], g['IR'], g['L']
    elems = [
        # Outer wall rectangle
        _line(ox - OR, oy,     ox - OR, oy + L),                  # outer left
        _line(ox + OR, oy,     ox + OR, oy + L),                  # outer right
        _line(ox - OR, oy,     ox + OR, oy),                      # near-end outer cap (bottom)
        _line(ox - OR, oy + L, ox + OR, oy + L),                  # far-end outer cap (top)
        # Inner bore rectangle
        _line(ox - IR, oy,     ox - IR, oy + L),                  # inner left
        _line(ox + IR, oy,     ox + IR, oy + L),                  # inner right
        _line(ox - IR, oy,     ox + IR, oy),                      # near bore cap (solid)
        _line(ox - IR, oy + L, ox + IR, oy + L, STROKE_CHAIN),    # far bore cap (dashed)
    ]
    elems += _knockout_lines_profile_up(ox, oy, g)
    elems += _cross(ox, oy, OR * 1.5)
    return elems


# ---------------------------------------------------------------------------
# Raw element helper (used by fixture builder to filter crosshairs)
# ---------------------------------------------------------------------------

def _view_raw(view_fn, ox, oy, g):
    """
    Return list of (is_crosshair, elem) tuples for every element in a view.
    Crosshair elements are those drawn with PEN_YELLOW (2).
    The fixture builder uses this to exclude crosshairs before slide assembly.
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


# ---------------------------------------------------------------------------
# build_2d — flat list of all six views for Elements mode
# ---------------------------------------------------------------------------

def build_2d(params, offset_x=0.0, offset_y=0.0) -> list:
    """
    Returns a flat list of ModelElement2D elements for all six orthographic views.
    Layout (left to right): view0 | view1 | view2 | view3 | view4 | view5
    """
    g   = _derived(params)
    OR  = g['OR']
    L   = g['L']
    gap = OR * 3.0

    if params.orientation == 0:   # horizontal pipe
        # End views (circles): width = 2*OR; profile views: width = L + 2*OR
        end_w     = OR * 2.0
        profile_w = L + OR * 2.0
        # Order: Front | Back | Top | Bottom | Left | Right
        view_fns = [
            _end_view_horiz,          # Front
            _end_view_horiz,          # Back
            _profile_view_horiz_top,  # Top    — rotated: objects above
            _profile_view_horiz_top,  # Bottom — rotated: objects above
            _profile_view_horiz_left, # Left   — flipped: objects to the left
            _profile_view_horiz,      # Right  — unchanged
        ]
        widths = [end_w, end_w, OR * 2.0, OR * 2.0, profile_w, profile_w]
    else:                         # vertical pipe
        # End views (circles): width = 2*OR; elevation views: width = 2*OR
        end_w  = OR * 2.0
        elev_w = OR * 2.0
        # Order: Top | Bottom | Front | Back | Left | Right
        view_fns = [
            _end_view_vert,
            _end_view_vert,
            _elevation_view_vert,
            _elevation_view_vert,
            _elevation_view_vert,
            _elevation_view_vert,
        ]
        widths = [end_w, end_w, elev_w, elev_w, elev_w, elev_w]

    ox_list = [offset_x]
    for w in widths[:-1]:
        ox_list.append(ox_list[-1] + w + gap)

    oy = offset_y
    elements = []
    for i, view_fn in enumerate(view_fns):
        elements += view_fn(ox_list[i], oy, g)
    return elements


# ===========================================================================
# Section 4 — Fixture Builder
# ===========================================================================

"""
Converts 3D geometry and 2D symbol views into an Allplan fixture point placement.

Pattern follows the canonical FixturePointPlacement.py example and the
JBoltFixture / HexBoltFixture implementations.

Material attribute is set with attribute ID 508 unconditionally.
The void cylinder (if any) is NOT included in any fixture slide — it is
returned separately by create_element.
"""


def _make_3d_slide(elements_3d):
    """Wrap 3D model elements into a FixtureSlideElement (3D view)."""
    slide_prop = Precast.FixtureSlideProperties()
    slide_prop.ViewType        = Precast.FixtureSlideViewType.e3D_VIEW
    slide_prop.VisibilityGeo3D = True
    slide_prop.VisibilityGeo2D = False
    return Precast.FixtureSlideElement(slide_prop, elements_3d)


def _make_2d_slide(view_fn, ox, oy, g, crosshair_ox, crosshair_oy, view_type):
    """
    Build a FixtureSlideElement for one orthographic view.
    Crosshair elements (PEN_YELLOW) are excluded.
    All remaining elements are translated so the crosshair maps to (0, 0).
    """
    dx = -crosshair_ox
    dy = -crosshair_oy

    matrix = Geo.Matrix3D()
    matrix.SetTranslation(Geo.Vector3D(dx, dy, 0))

    tagged = _view_raw(view_fn, ox, oy, g)

    translated = []
    for is_cross, elem in tagged:
        if is_cross:
            continue
        elem.TransformationList = [matrix]
        translated.append(elem)

    slide_prop = Precast.FixtureSlideProperties()
    slide_prop.ViewType        = view_type
    slide_prop.VisibilityGeo3D = False
    slide_prop.VisibilityGeo2D = True

    return Precast.FixtureSlideElement(slide_prop, translated)


def build_fixture(params, elements_3d) -> list:
    """Returns a list containing a single FixturePlacementElement."""
    g   = _derived(params)
    OR  = g['OR']
    L   = g['L']
    gap = OR * 3.0

    if params.orientation == 0:   # horizontal pipe
        end_w     = OR * 2.0
        profile_w = L + OR * 2.0
        view_fns   = [
            _end_view_horiz,          # Front
            _end_view_horiz,          # Back
            _profile_view_horiz_top,  # Top    — rotated: objects above
            _profile_view_horiz_top,  # Bottom — rotated: objects above
            _profile_view_horiz_left, # Left   — flipped: objects to the left
            _profile_view_horiz,      # Right  — unchanged
        ]
        widths = [end_w, end_w, OR * 2.0, OR * 2.0, profile_w, profile_w]
        view_types = [
            Precast.FixtureSlideViewType.e2D_FRONT_VIEW,
            Precast.FixtureSlideViewType.e2D_BACK_VIEW,
            Precast.FixtureSlideViewType.e2D_TOP_VIEW,
            Precast.FixtureSlideViewType.eBOTTOM_VIEW,
            Precast.FixtureSlideViewType.e2D_LEFT_VIEW,
            Precast.FixtureSlideViewType.e2D_RIGHT_VIEW,
        ]
    else:                         # vertical pipe
        end_w  = OR * 2.0
        elev_w = OR * 2.0
        view_fns   = [
            _end_view_vert,
            _end_view_vert,
            _elevation_view_vert,
            _elevation_view_vert,
            _elevation_view_vert,
            _elevation_view_vert,
        ]
        widths = [end_w, end_w, elev_w, elev_w, elev_w, elev_w]
        view_types = [
            Precast.FixtureSlideViewType.e2D_TOP_VIEW,
            Precast.FixtureSlideViewType.eBOTTOM_VIEW,
            Precast.FixtureSlideViewType.e2D_FRONT_VIEW,
            Precast.FixtureSlideViewType.e2D_BACK_VIEW,
            Precast.FixtureSlideViewType.e2D_LEFT_VIEW,
            Precast.FixtureSlideViewType.e2D_RIGHT_VIEW,
        ]

    ox_list = [0.0]
    for w in widths[:-1]:
        ox_list.append(ox_list[-1] + w + gap)
    oy = 0.0

    # Crosshair is always at the insertion point = (ox_list[i], oy)
    slides = [_make_3d_slide(elements_3d)]
    for i, (view_fn, view_type) in enumerate(zip(view_fns, view_types)):
        slides.append(
            _make_2d_slide(view_fn, ox_list[i], oy, g,
                           ox_list[i], oy, view_type)
        )

    fix_props          = Precast.FixtureProperties()
    fix_props.Type     = Precast.MacroType.ePoint_Fixture
    fix_props.SubType  = Precast.MacroSubType.eUseNoSpecialSubType
    fix_props.Name     = params.fixture_name

    fixture_element = Precast.FixtureElement(fix_props, slides)
    fixture_element.SetHash(
        hashlib.sha224(str(fixture_element).encode('utf-8')).hexdigest()
    )

    place_props             = Precast.FixturePlacementProperties()
    place_props.Name        = params.fixture_name
    place_props.OutlineType = Precast.OutlineType.eBUILTIN_OUTLINE_TYPE_NO_AFFECT

    com_prop = BaseEle.CommonProperties()
    com_prop.GetGlobalProperties()
    com_prop.Color = params.line_color

    fixture_placement = Precast.FixturePlacementElement(
        com_prop,
        place_props,
        fixture_element
    )

    # Set material attribute (ID 508) unconditionally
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

    output_mode == 0 : plain 3D hollow tube + 2D six-view symbol
    output_mode == 1 : fixture point placement with 3D geometry and 2D slides
                       (+ optional void solid cylinder if create_void is True)
    """
    params = Parameters.from_build_ele(build_ele)

    errors = params.validate()
    if errors:
        msg = "PVC Pipe Fixture — invalid parameters:\n\n" + \
              "\n".join(f"  \u2022 {e}" for e in errors)
        Utility.ShowMessageBox(msg, Utility.MB_OK)
        return [], []

    elements_3d = build_3d(params)
    if params.create_knockout:
        elements_3d = elements_3d + build_knockout(params)

    if params.output_mode == 1:
        result = build_fixture(params, elements_3d)    # [FixturePlacementElement]
        if params.create_void:
            result = result + build_void(params)       # append solid void cylinder
        return result, []

    # Elements mode — plain 3D + 2D views offset to the side
    elements_2d = build_2d(params, offset_x=params.L * 0.1, offset_y=0)
    return elements_3d + elements_2d, []


def move_handle(build_ele, handle_prop, input_pnt, doc):
    """
    Drag-handle callback.

    handle_L  — drag pipe length along the pipe axis
    handle_D  — drag outer/inner diameter radially (X axis)
    """
    hid = handle_prop.Id
    if hid == "handle_L":
        if build_ele.orientation.value == 1:   # vertical
            build_ele.L.value = max(abs(input_pnt.Z), 10.0)
        else:                                   # horizontal +Y
            build_ele.L.value = max(abs(input_pnt.Y), 10.0)
    elif hid == "handle_D":
        new_D = max(abs(input_pnt.X) * 2, 10.0)
        build_ele.D.value = new_D
        # Reset T to the derived default when dragging diameter
        build_ele.T.value = new_D * 0.06
    return create_element(build_ele, doc)
