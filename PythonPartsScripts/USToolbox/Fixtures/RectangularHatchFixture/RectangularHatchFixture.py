"""
RectangularHatchFixture.py
Allplan PythonPart — Rectangular Hatch Fixture
Minimum Allplan version: 2024 (API version 29)

Sections:
  Section 1 — Parameters
  Section 2 — 3D Geometry
  Section 3 — 2D Symbol
  Section 4 — Fixture Builder
  Section 5 — Entry Points

Change log v1.3:
- 3D corner arcs fully corrected (both corners now match the leg/bar geometry):
    Left  corner: start=π,   delta=-π/2  (CW: leg-top → bar-start)
    Right corner: start=π/2, delta=-π/2  (CW: bar-end  → leg-top)
- 2D top view: lower arc cap corrected to start=0, delta=-π (CW bottom half-circle)
- Elevation views: hatch vertical sides only span from lip1-bottom to body-bottom;
  lip1 vertical sides only span from lip2-bottom to lip1-bottom (change #3)
- Added name_format parameter: "ft_in" (e.g. 4'-0") or "in" (e.g. 48")
"""

import hashlib
import math
import re
from dataclasses import dataclass

import NemAll_Python_Utility as Utility           # type: ignore
import NemAll_Python_Geometry as Geo              # type: ignore
import NemAll_Python_BasisElements as Base        # type: ignore
import NemAll_Python_BaseElements as BaseEle      # type: ignore
import NemAll_Python_AllplanSettings as Settings  # type: ignore
import NemAll_Python_Precast as Precast           # type: ignore

# ===========================================================================
# Section 1 — Parameters
# ===========================================================================

_FRACTIONS = [2, 4, 8, 16, 32, 64]


def _mm_to_inches(mm: float) -> float:
    return mm / 25.4


def _frac_inch_str(inches: float) -> str:
    """Convert a decimal inch value to fractional inch string, e.g. 1.5 → '1-1/2"'."""
    whole = int(inches)
    frac  = inches - whole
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


def _mm_to_frac_inch(mm: float, name_format: str = "in") -> str:
    """
    Convert mm to formatted string.
    name_format="in"    → fractional inches, e.g. '18"', '1-1/2"'
    name_format="ft_in" → feet-inches, e.g. "4'-0\"", "1'-6\""
    """
    inches = _mm_to_inches(mm)
    if name_format == "ft_in":
        feet = int(inches // 12)
        rem  = inches - feet * 12.0
        rem_str = _frac_inch_str(rem)
        return f"{feet}'-{rem_str}"
    else:
        return _frac_inch_str(inches)


# Token map: (L)=A length, (W)=B width, (H)=C height
_TOKENS = {'(L)': 'A', '(W)': 'B', '(H)': 'C'}
_TOKEN_RE = re.compile(r'\(L\)|\(W\)|\(H\)')


def _expand_name(template: str, params: "Parameters") -> str:
    fmt = params.name_format
    def _replace(m):
        field_name = _TOKENS.get(m.group(0))
        if field_name is None:
            return m.group(0)
        return _mm_to_frac_inch(getattr(params, field_name), fmt)
    return _TOKEN_RE.sub(_replace, template)


@dataclass
class Parameters:
    A: float             # body length  (mm)  — labelled L
    B: float             # body width   (mm)  — labelled W
    C: float             # body height  (mm)  — labelled H
    lip_count: int       # 0, 1, or 2
    lip1_depth: float
    lip1_width: float
    lip2_depth: float
    lip2_width: float
    door_count: int      # 0, 1, or 2
    handle_diameter: float
    handle_length: float
    handle_height: float
    handle_offset: float
    name_format: str     # "in" or "ft_in"
    line_color: int
    output_mode: int
    fixture_catalog: str
    fixture_name_raw: str
    fixture_name: str
    material: str
    show_lip_edges: bool

    @classmethod
    def from_build_ele(cls, build_ele) -> "Parameters":
        raw = build_ele.fixture_name.value
        tmp = cls(
            A=build_ele.A.value,
            B=build_ele.B.value,
            C=build_ele.C.value,
            lip_count=build_ele.lip_count.value,
            lip1_depth=build_ele.lip1_depth.value,
            lip1_width=build_ele.lip1_width.value,
            lip2_depth=build_ele.lip2_depth.value,
            lip2_width=build_ele.lip2_width.value,
            door_count=build_ele.door_count.value,
            handle_diameter=build_ele.handle_diameter.value,
            handle_length=build_ele.handle_length.value,
            handle_height=build_ele.handle_height.value,
            handle_offset=build_ele.handle_offset.value,
            name_format=build_ele.name_format.value,
            line_color=build_ele.line_color.value,
            output_mode=build_ele.output_mode.value,
            fixture_catalog=build_ele.fixture_catalog.value,
            fixture_name_raw=raw,
            fixture_name=raw,
            material=build_ele.material.value,
            show_lip_edges=(int(build_ele.show_lip_edges.value) != 0),
        )
        tmp.fixture_name = _expand_name(raw, tmp)
        return tmp

    def validate(self) -> list:
        errors = []
        if self.A <= 0:
            errors.append("Length L must be greater than zero.")
        if self.B <= 0:
            errors.append("Width W must be greater than zero.")
        if self.C <= 0:
            errors.append("Height H must be greater than zero.")
        if self.lip_count >= 1:
            if self.lip1_depth <= 0 or self.lip1_depth >= self.C:
                errors.append("Lip 1 depth must be > 0 and < body height H.")
            if self.lip1_width <= 0:
                errors.append("Lip 1 width must be greater than zero.")
        if self.lip_count == 2:
            if self.lip2_depth <= 0 or self.lip2_depth >= self.C:
                errors.append("Lip 2 depth must be > 0 and < body height H.")
            if self.lip2_width <= 0:
                errors.append("Lip 2 width must be greater than zero.")
        if self.door_count >= 1:
            if self.handle_diameter <= 0:
                errors.append("Handle diameter must be greater than zero.")
            if self.handle_length <= 0:
                errors.append("Handle length must be greater than zero.")
            if self.handle_height <= self.handle_diameter:
                errors.append("Handle height must be greater than handle diameter.")
        return errors


# ===========================================================================
# Section 2 — 3D Geometry
# ===========================================================================

"""
Coordinate system:
  insertion = top centre = (0,0,0)
  +X = length (L), +Y = width (W), +Z = upward

Body: X in [-A/2,A/2], Y in [-B/2,B/2], Z in [-C,0]
Lips: both top at Z=0; Lip1 bottom = -lip1_depth; Lip2 bottom = -lip2_depth
Handle: bar along Y axis; legs at Y = ±handle_length/2; hx from handle_offset

Corner arc angles (placement x-axis=+Y, normal=+X → arc in Y-Z plane):
  angle=0   → +Y,   angle=π/2 → +Z,   angle=π → -Y,   angle=3π/2 → -Z

  Left  corner (centre at (hy_left+cr, handle_height-cr)):
    At angle=π:   point = (cy-cr, cz) = (hy_left, handle_height-cr) = leg top  ✓
    At angle=π/2: point = (cy,  cz+cr) = (hy_left+cr, handle_height) = bar start ✓
    Sweep: start=π, delta=-π/2 (CW from leg-top to bar-start)

  Right corner (centre at (hy_right-cr, handle_height-cr)):
    At angle=π/2: point = (cy,   cz+cr) = (hy_right-cr, handle_height) = bar end ✓
    At angle=0:   point = (cy+cr, cz)   = (hy_right, handle_height-cr) = leg top ✓
    Sweep: start=π/2, delta=-π/2 (CW from bar-end to leg-top)
"""

APPROX_DENSITY  = 0.1
APPROX_MAX_ANGLE = 0.0
APPROX_MIN_EDGE  = 0.0
APPROX_MAX_EDGE  = 0.0


def _to_polyhedron(brep):
    err, poly = Geo.Tesselate(brep, APPROX_DENSITY, APPROX_MAX_ANGLE,
                               APPROX_MIN_EDGE, APPROX_MAX_EDGE)
    if err != Geo.eOK:
        raise RuntimeError(f"Geo.Tesselate failed: {err}")
    return poly


def _union_all(polys):
    if not polys:
        raise ValueError("No polyhedrons to union.")
    result = polys[0]
    for p in polys[1:]:
        err, result = Geo.MakeUnion(result, p)
        if err != Geo.eOK:
            raise RuntimeError(f"MakeUnion failed: {err}")
    return result


def _perp_vector(v):
    x, y, z = v.X, v.Y, v.Z
    if abs(z) < 0.9:
        rx, ry, rz = y, -x, 0.0
    else:
        rx, ry, rz = 0.0, z, -y
    mag = math.sqrt(rx*rx + ry*ry + rz*rz)
    if mag < 1e-9:
        rx, ry, rz, mag = 1.0, 0.0, 0.0, 1.0
    return Geo.Vector3D(rx / mag, ry / mag, rz / mag)


def _brep_box(x_min, x_max, y_min, y_max, z_bot, z_top):
    pts = [
        Geo.Point3D(x_min, y_min, z_bot),
        Geo.Point3D(x_max, y_min, z_bot),
        Geo.Point3D(x_max, y_max, z_bot),
        Geo.Point3D(x_min, y_max, z_bot),
        Geo.Point3D(x_min, y_min, z_bot),
    ]
    profile = Geo.Polygon3D(pts)
    cx = (x_min + x_max) / 2.0
    cy = (y_min + y_max) / 2.0
    path = Geo.Line3D(Geo.Point3D(cx, cy, z_bot), Geo.Point3D(cx, cy, z_top))
    err, brep = Geo.CreateSweptBRep3D(
        [profile], path, True, Geo.SweepRotationType.Unlocked
    )
    if err != Geo.eOK:
        raise RuntimeError(f"CreateSweptBRep3D (box) failed: {err}")
    return brep


def _brep_cylinder_vertical(cx, cy, z_bot, z_top, radius):
    z_axis = Geo.Vector3D(0, 0, 1)
    x_axis = _perp_vector(z_axis)
    placement = Geo.AxisPlacement3D(Geo.Point3D(cx, cy, z_bot), x_axis, z_axis)
    return Geo.BRep3D.CreateCylinder(placement, radius, z_top - z_bot)


def _brep_cylinder_along_y(hx, y_start, y_end, z, radius):
    y_axis = Geo.Vector3D(0, 1, 0)
    x_axis = _perp_vector(y_axis)
    placement = Geo.AxisPlacement3D(Geo.Point3D(hx, y_start, z), x_axis, y_axis)
    return Geo.BRep3D.CreateCylinder(placement, radius, y_end - y_start)


def _lip_planks(A, B, lip_width, z_top, z_bot):
    hw_a = A / 2.0
    hw_b = B / 2.0
    ow_a = hw_a + lip_width
    ow_b = hw_b + lip_width
    breps = [
        _brep_box(-ow_a,  ow_a, -ow_b, -hw_b, z_bot, z_top),
        _brep_box(-ow_a,  ow_a,  hw_b,  ow_b, z_bot, z_top),
        _brep_box(-ow_a, -hw_a, -hw_b,  hw_b, z_bot, z_top),
        _brep_box( hw_a,  ow_a, -hw_b,  hw_b, z_bot, z_top),
    ]
    return [_to_polyhedron(b) for b in breps]


def _lip2_planks(A, B, lip1_width, lip2_width, z_top, z_bot):
    hw_a = A / 2.0
    hw_b = B / 2.0
    iw_a = hw_a + lip1_width
    iw_b = hw_b + lip1_width
    ow_a = hw_a + lip1_width + lip2_width
    ow_b = hw_b + lip1_width + lip2_width
    breps = [
        _brep_box(-ow_a,  ow_a, -ow_b, -iw_b, z_bot, z_top),
        _brep_box(-ow_a,  ow_a,  iw_b,  ow_b, z_bot, z_top),
        _brep_box(-ow_a, -iw_a, -iw_b,  iw_b, z_bot, z_top),
        _brep_box( iw_a,  ow_a, -iw_b,  iw_b, z_bot, z_top),
    ]
    return [_to_polyhedron(b) for b in breps]


def _swept_arc_corner(hx, cy, cz, arc_r, tube_r, start_angle, delta_angle):
    """
    Sweep a tube disk of radius tube_r along a quarter-arc of radius arc_r.
    Arc lies in the Y-Z plane at X=hx. Arc centre = (hx, cy, cz).

    Placement: x-axis=+Y, normal=+X  →  angle=0 → +Y, angle=π/2 → +Z
      point_Y = cy + arc_r * cos(angle)
      point_Z = cz + arc_r * sin(angle)
    """
    if abs(delta_angle) < 1e-9:
        return []

    arc_normal = Geo.Vector3D(1, 0, 0)
    arc_x_axis = Geo.Vector3D(0, 1, 0)
    placement  = Geo.AxisPlacement3D(
        Geo.Point3D(hx, cy, cz), arc_x_axis, arc_normal
    )
    arc_path = Geo.Arc3D(placement, arc_r, arc_r, start_angle, delta_angle)

    # Profile disk at the arc start point
    sp_y = cy + arc_r * math.cos(start_angle)
    sp_z = cz + arc_r * math.sin(start_angle)
    start_pt = Geo.Point3D(hx, sp_y, sp_z)

    # Tangent at start: for CW (delta<0) tangent = (sin(a), -cos(a)) in (Y,Z)
    sign   = 1.0 if delta_angle > 0 else -1.0
    tang_y = -math.sin(start_angle) * sign
    tang_z =  math.cos(start_angle) * sign
    prof_normal   = Geo.Vector3D(0, tang_y, tang_z)
    prof_x        = _perp_vector(prof_normal)
    prof_placement = Geo.AxisPlacement3D(start_pt, prof_x, prof_normal)

    disk = Geo.Arc3D(prof_placement, tube_r, tube_r, 0.0, 2.0 * math.pi)

    err, brep = Geo.CreateSweptBRep3D(
        [disk], arc_path, True, Geo.SweepRotationType.Unlocked
    )
    if err != Geo.eOK:
        return []
    return [_to_polyhedron(brep)]


def _handle_solid_3d(hx, hy_left, hy_right, handle_height, tube_r, corner_r):
    """
    U-handle swept in the Y-Z plane at X=hx.

    Path:
      left  leg:    Y=hy_left,          Z: 0 → handle_height-corner_r
      left  corner: arc centre (hy_left+corner_r, handle_height-corner_r)
                    start=π (→ leg top), delta=-π/2 CW (→ bar start at π/2)
      top   bar:    Z=handle_height, Y: hy_left+corner_r → hy_right-corner_r
      right corner: arc centre (hy_right-corner_r, handle_height-corner_r)
                    start=π/2 (→ bar end), delta=-π/2 CW (→ leg top at angle=0)
      right leg:    Y=hy_right,         Z: handle_height-corner_r → 0
    """
    polys    = []
    leg_top  = handle_height - corner_r
    bar_y_l  = hy_left  + corner_r
    bar_y_r  = hy_right - corner_r

    # Legs
    if leg_top > tube_r:
        polys.append(_to_polyhedron(
            _brep_cylinder_vertical(hx, hy_left,  0.0, leg_top, tube_r)))
        polys.append(_to_polyhedron(
            _brep_cylinder_vertical(hx, hy_right, 0.0, leg_top, tube_r)))

    # Top bar
    if bar_y_r > bar_y_l:
        polys.append(_to_polyhedron(
            _brep_cylinder_along_y(hx, bar_y_l, bar_y_r, handle_height, tube_r)))

    # Left corner: centre (hy_left+corner_r, handle_height-corner_r)
    #   start=π → leg top; delta=-π/2 CW → bar start (angle=π/2)
    polys += _swept_arc_corner(
        hx,
        hy_left + corner_r,
        handle_height - corner_r,
        corner_r, tube_r,
        start_angle=math.pi,
        delta_angle=-math.pi / 2.0
    )

    # Right corner: centre (hy_right-corner_r, handle_height-corner_r)
    #   start=π/2 → bar end; delta=-π/2 CW → leg top (angle=0)
    polys += _swept_arc_corner(
        hx,
        hy_right - corner_r,
        handle_height - corner_r,
        corner_r, tube_r,
        start_angle=math.pi / 2.0,
        delta_angle=-math.pi / 2.0
    )

    return polys


def _handle_3d_positions(params):
    A        = params.A
    half_len = params.handle_length / 2.0
    offset   = params.handle_offset
    if params.door_count == 1:
        return [(A / 2.0 - offset, -half_len, half_len)]
    else:
        return [
            (-offset, -half_len, half_len),
            ( offset, -half_len, half_len),
        ]


def build_3d(params) -> list:
    A, B, C = params.A, params.B, params.C
    polys   = []

    polys.append(_to_polyhedron(
        _brep_box(-A/2, A/2, -B/2, B/2, -C, 0.0)))

    if params.lip_count >= 1:
        polys += _lip_planks(A, B, params.lip1_width, 0.0, -params.lip1_depth)

    if params.lip_count == 2:
        polys += _lip2_planks(A, B, params.lip1_width, params.lip2_width,
                               0.0, -params.lip2_depth)

    if params.door_count >= 1:
        tube_r   = params.handle_diameter / 2.0
        corner_r = max(tube_r * 2.0, params.handle_diameter)
        for hx, hy_l, hy_r in _handle_3d_positions(params):
            polys += _handle_solid_3d(hx, hy_l, hy_r,
                                       params.handle_height, tube_r, corner_r)

    combined = _union_all(polys)
    com_prop = Settings.AllplanGlobalSettings.GetCurrentCommonProperties()
    com_prop.Color = params.line_color
    return [Base.ModelElement3D(com_prop, combined)]


# ===========================================================================
# Section 3 — 2D Symbol
# ===========================================================================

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


def _arc2d(cx, cy, r, start_angle, delta_angle):
    """
    Arc2D with explicit axis_angle=0.0.
    Allplan signature: Arc2D(centre, a, b, axisAngle, startAngle, deltaAngle, CCW)
    Angles are measured from the +X axis of the arc plane (standard math convention).
    delta_angle>0 = CCW,  delta_angle<0 = CW.
    """
    ccw = delta_angle > 0
    return Base.ModelElement2D(
        _com(STROKE_SOLID, PEN_NORMAL),
        Geo.Arc2D(
            Geo.Point2D(cx, cy),
            r,            # a
            r,            # b
            0.0,          # axisAngle
            start_angle,
            abs(delta_angle),
            ccw
        )
    )


def _rect_lines(ox, oy, half_x, half_y, stroke=STROKE_SOLID, pen=PEN_NORMAL):
    return [
        _line(ox - half_x, oy - half_y, ox + half_x, oy - half_y, stroke, pen),
        _line(ox + half_x, oy - half_y, ox + half_x, oy + half_y, stroke, pen),
        _line(ox + half_x, oy + half_y, ox - half_x, oy + half_y, stroke, pen),
        _line(ox - half_x, oy + half_y, ox - half_x, oy - half_y, stroke, pen),
    ]


def _cross(cx, cy, size):
    h = size * 0.7
    return [
        _line(cx - h, cy, cx + h, cy, STROKE_SOLID, PEN_YELLOW),
        _line(cx, cy - h, cx, cy + h, STROKE_SOLID, PEN_YELLOW),
    ]


def _derived(params):
    A, B, C = params.A, params.B, params.C
    lc = params.lip_count
    lip1_ow_a = A / 2.0 + params.lip1_width  if lc >= 1 else A / 2.0
    lip1_ow_b = B / 2.0 + params.lip1_width  if lc >= 1 else B / 2.0
    lip2_ow_a = (A / 2.0 + params.lip1_width + params.lip2_width) if lc == 2 else lip1_ow_a
    lip2_ow_b = (B / 2.0 + params.lip1_width + params.lip2_width) if lc == 2 else lip1_ow_b
    return dict(
        A=A, B=B, C=C,
        lc=lc,
        lip1_depth=params.lip1_depth,
        lip1_width=params.lip1_width,
        lip1_ow_a=lip1_ow_a,
        lip1_ow_b=lip1_ow_b,
        lip2_depth=params.lip2_depth if lc == 2 else 0.0,
        lip2_width=params.lip2_width if lc == 2 else 0.0,
        lip2_ow_a=lip2_ow_a,
        lip2_ow_b=lip2_ow_b,
        outer_a=lip2_ow_a,
        outer_b=lip2_ow_b,
        door_count=params.door_count,
        show_lip_edges=params.show_lip_edges,
        handle_diameter=params.handle_diameter,
        handle_length=params.handle_length,
        handle_height=params.handle_height,
        handle_offset=params.handle_offset,
    )


def _handle_2d_positions(g):
    A        = g['A']
    half_len = g['handle_length'] / 2.0
    offset   = g['handle_offset']
    if g['door_count'] == 1:
        return [(A / 2.0 - offset, -half_len, half_len)]
    else:
        return [
            (-offset, -half_len, half_len),
            ( offset, -half_len, half_len),
        ]


# ---------------------------------------------------------------------------
# Top view
# ---------------------------------------------------------------------------

def _top_view(ox, oy, g):
    A, B  = g['A'], g['B']
    lc    = g['lc']
    elems = []

    elems += _rect_lines(ox, oy, g['outer_a'], g['outer_b'])

    if lc == 2:
        elems += _rect_lines(ox, oy, g['lip1_ow_a'], g['lip1_ow_b'])

    if lc >= 1:
        elems += _rect_lines(ox, oy, A / 2.0, B / 2.0)

    if g['door_count'] == 2:
        elems.append(_line(ox, oy - B / 2.0, ox, oy + B / 2.0,
                           STROKE_SOLID, PEN_NORMAL))

    if g['door_count'] >= 1:
        tr = g['handle_diameter'] / 2.0
        for hx_rel, hy_l, hy_r in _handle_2d_positions(g):
            hx = ox + hx_rel

            # Bottom cap: closes toward hy_l (−Y side).
            # Half-circle centred at (hx, oy+hy_l), opening toward −Y:
            #   start=0, delta=−π  (CW: from +x through −y to −x)
            #   In 2D: start=0 → (hx+tr, oy+hy_l); CW half-circle closes at (hx−tr, oy+hy_l)
            #   The arc bulges toward −Y (downward in plan) ✓
            elems.append(_arc2d(hx, oy + hy_l, tr, 0.0, -math.pi))

            # Top cap: closes toward hy_r (+Y side).
            # Half-circle centred at (hx, oy+hy_r), opening toward +Y:
            #   start=0, delta=+π  (CCW: from +x through +y to −x)
            #   Arc bulges toward +Y (upward in plan) ✓
            elems.append(_arc2d(hx, oy + hy_r, tr, 0.0, math.pi))

            # Side straights connecting the two caps
            elems.append(_line(hx - tr, oy + hy_l, hx - tr, oy + hy_r))
            elems.append(_line(hx + tr, oy + hy_l, hx + tr, oy + hy_r))

    elems += _cross(ox, oy, A * 0.15)
    return elems


# ---------------------------------------------------------------------------
# Bottom view
# ---------------------------------------------------------------------------

def _bottom_view(ox, oy, g):
    A, B  = g['A'], g['B']
    lc    = g['lc']
    elems = []

    elems += _rect_lines(ox, oy, g['outer_a'], g['outer_b'])

    if lc == 2:
        elems += _rect_lines(ox, oy, g['lip1_ow_a'], g['lip1_ow_b'])

    if lc >= 1:
        elems += _rect_lines(ox, oy, A / 2.0, B / 2.0)

    elems += _cross(ox, oy, A * 0.15)
    return elems


# ---------------------------------------------------------------------------
# Elevation view
#
# Change #3 — vertical line lengths:
#   Body vertical sides: only from lip1_bottom to body_bottom
#     (if lip1 present; otherwise full height oy to oy-C)
#   Lip 1 vertical sides: only from lip2_bottom to lip1_bottom
#     (if lip2 present; otherwise from oy to lip1_bottom)
#   Lip 2 vertical sides: from oy to lip2_bottom (full depth, no further step)
#
# This means the visible steps in elevation are:
#   - Outermost (lip2 or lip1 if no lip2): outer vertical full depth from oy down
#   - Next step inward: vertical only spans the gap between the two lip bottoms
#   - Body: vertical only from oy (or lip1 bottom) down to body bottom
# ---------------------------------------------------------------------------

def _elevation_view(ox, oy, g, hw):
    lc    = g['lc']
    C     = g['C']
    elems = []

    show_lip_edges = g.get('show_lip_edges', False)

    # Determine where the body vertical sides begin (top of their span)
    if lc >= 1:
        body_top_z = oy - g['lip1_depth']   # body sides only below lip1 bottom
    else:
        body_top_z = oy                      # no lips: full height

    # Body outline
    elems.append(_line(ox - hw, oy,           ox + hw, oy))           # top
    elems.append(_line(ox - hw, oy - C,       ox + hw, oy - C))       # bottom
    elems.append(_line(ox - hw, body_top_z,   ox - hw, oy - C))       # left side
    elems.append(_line(ox + hw, body_top_z,   ox + hw, oy - C))       # right side

    # Lip edge horizontals
    if show_lip_edges and lc >= 1:
        _l1hw = hw + g['lip1_width']
        z1e   = oy - g['lip1_depth']
        elems.append(_line(ox - hw,    z1e, ox + hw, z1e))
    if show_lip_edges and lc == 2:
        _l1hw = hw + g['lip1_width']
        z2e   = oy - g['lip2_depth']
        elems.append(_line(ox - _l1hw, z2e, ox + _l1hw, z2e))

    # Lip 1
    if lc >= 1:
        l1hw  = hw + g['lip1_width']
        z1bot = oy - g['lip1_depth']

        # Top of lip1 verticals: if lip2 exists, start at lip2_bottom; else start at oy
        if lc == 2:
            l1_vert_top = oy - g['lip2_depth']
        else:
            l1_vert_top = oy

        # Left
        elems.append(_line(ox - l1hw, oy,         ox - hw,   oy))        # top horizontal
        elems.append(_line(ox - l1hw, l1_vert_top, ox - l1hw, z1bot))    # outer vertical
        elems.append(_line(ox - l1hw, z1bot,       ox - hw,   z1bot))    # bottom horizontal
        # Right
        elems.append(_line(ox + hw,   oy,         ox + l1hw, oy))
        elems.append(_line(ox + l1hw, l1_vert_top, ox + l1hw, z1bot))
        elems.append(_line(ox + hw,   z1bot,       ox + l1hw, z1bot))

    # Lip 2 — outer verticals span full depth from oy to lip2_bottom
    if lc == 2:
        l1hw  = hw + g['lip1_width']
        l2hw  = hw + g['lip1_width'] + g['lip2_width']
        z2bot = oy - g['lip2_depth']
        # Left
        elems.append(_line(ox - l2hw, oy,    ox - l1hw, oy))
        elems.append(_line(ox - l2hw, oy,    ox - l2hw, z2bot))
        elems.append(_line(ox - l2hw, z2bot, ox - l1hw, z2bot))
        # Right
        elems.append(_line(ox + l1hw, oy,    ox + l2hw, oy))
        elems.append(_line(ox + l2hw, oy,    ox + l2hw, z2bot))
        elems.append(_line(ox + l1hw, z2bot, ox + l2hw, z2bot))

    return elems


# ---------------------------------------------------------------------------
# Handle symbols in elevation views
# ---------------------------------------------------------------------------

def _handle_front_elevation(ox, oy, g):
    """Front/back: handles run along Y, seen end-on. Draw silhouette outline."""
    tr    = g['handle_diameter'] / 2.0
    bar_h = g['handle_height']
    elems = []
    for hx_rel, _hy_l, _hy_r in _handle_2d_positions(g):
        hx = ox + hx_rel
        elems.append(_line(hx - tr, oy,         hx - tr, oy + bar_h))
        elems.append(_line(hx + tr, oy,         hx + tr, oy + bar_h))
        elems.append(_line(hx - tr, oy + bar_h, hx + tr, oy + bar_h))
    return elems


def _handle_side_elevation(ox, oy, g):
    """Left/right: full ⊓ profile visible. Y→horizontal, Z→vertical."""
    tr       = g['handle_diameter'] / 2.0
    bar_h    = g['handle_height']
    half_len = g['handle_length'] / 2.0
    elems    = []

    yl = -half_len
    yr =  half_len

    # Left leg
    elems.append(_line(ox + yl - tr, oy,           ox + yl - tr, oy + bar_h - tr))
    elems.append(_line(ox + yl + tr, oy,           ox + yl + tr, oy + bar_h - tr))
    # Right leg
    elems.append(_line(ox + yr - tr, oy,           ox + yr - tr, oy + bar_h - tr))
    elems.append(_line(ox + yr + tr, oy,           ox + yr + tr, oy + bar_h - tr))
    # Top bar rectangle
    elems.append(_line(ox + yl - tr, oy + bar_h - tr, ox + yr + tr, oy + bar_h - tr))
    elems.append(_line(ox + yl - tr, oy + bar_h + tr, ox + yr + tr, oy + bar_h + tr))
    elems.append(_line(ox + yl - tr, oy + bar_h - tr, ox + yl - tr, oy + bar_h + tr))
    elems.append(_line(ox + yr + tr, oy + bar_h - tr, ox + yr + tr, oy + bar_h + tr))

    return elems


def _front_view(ox, oy, g):
    elems  = _elevation_view(ox, oy, g, g['A'] / 2.0)
    if g['door_count'] >= 1:
        elems += _handle_front_elevation(ox, oy, g)
    elems += _cross(ox, oy, g['A'] * 0.15)
    return elems


def _back_view(ox, oy, g):
    return _front_view(ox, oy, g)


def _left_view(ox, oy, g):
    elems  = _elevation_view(ox, oy, g, g['B'] / 2.0)
    if g['door_count'] >= 1:
        elems += _handle_side_elevation(ox, oy, g)
    elems += _cross(ox, oy, g['B'] * 0.15)
    return elems


def _right_view(ox, oy, g):
    return _left_view(ox, oy, g)


# ---------------------------------------------------------------------------
# _view_raw — tag crosshair elements for fixture builder
# ---------------------------------------------------------------------------

def _view_raw(view_fn, ox, oy, g):
    elems  = view_fn(ox, oy, g)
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
# build_2d — six views side by side
# ---------------------------------------------------------------------------

def build_2d(params, offset_x=0.0, offset_y=0.0):
    g       = _derived(params)
    outer_a = g['outer_a']
    outer_b = g['outer_b']
    gap     = g['A'] * 0.3

    widths  = [outer_a * 2, outer_a * 2, outer_a * 2,
               outer_b * 2, outer_b * 2, outer_a * 2]
    ox_list = [offset_x]
    for w in widths[:-1]:
        ox_list.append(ox_list[-1] + w + gap)

    oy = offset_y
    elements  = _top_view(   ox_list[0], oy, g)
    elements += _front_view( ox_list[1], oy, g)
    elements += _back_view(  ox_list[2], oy, g)
    elements += _left_view(  ox_list[3], oy, g)
    elements += _right_view( ox_list[4], oy, g)
    elements += _bottom_view(ox_list[5], oy, g)
    return elements


# ===========================================================================
# Section 4 — Fixture Builder
# ===========================================================================

def _make_3d_slide(elements_3d):
    slide_prop = Precast.FixtureSlideProperties()
    slide_prop.ViewType        = Precast.FixtureSlideViewType.e3D_VIEW
    slide_prop.VisibilityGeo3D = True
    slide_prop.VisibilityGeo2D = False
    return Precast.FixtureSlideElement(slide_prop, elements_3d)


def _make_2d_slide(view_fn, ox, oy, g, crosshair_ox, crosshair_oy, view_type):
    dx     = -crosshair_ox
    dy     = -crosshair_oy
    matrix = Geo.Matrix3D()
    matrix.SetTranslation(Geo.Vector3D(dx, dy, 0))

    tagged     = _view_raw(view_fn, ox, oy, g)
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
    g       = _derived(params)
    outer_a = g['outer_a']
    outer_b = g['outer_b']
    gap     = g['A'] * 0.3

    widths  = [outer_a * 2, outer_a * 2, outer_a * 2,
               outer_b * 2, outer_b * 2, outer_a * 2]
    ox_list = [0.0]
    for w in widths[:-1]:
        ox_list.append(ox_list[-1] + w + gap)
    oy = 0.0

    view_builders = [_top_view, _front_view, _back_view,
                     _left_view, _right_view, _bottom_view]
    view_types = [
        Precast.FixtureSlideViewType.e2D_TOP_VIEW,
        Precast.FixtureSlideViewType.e2D_FRONT_VIEW,
        Precast.FixtureSlideViewType.e2D_BACK_VIEW,
        Precast.FixtureSlideViewType.e2D_LEFT_VIEW,
        Precast.FixtureSlideViewType.e2D_RIGHT_VIEW,
        Precast.FixtureSlideViewType.eBOTTOM_VIEW,
    ]

    slides = [_make_3d_slide(elements_3d)]
    for i, (builder, vt) in enumerate(zip(view_builders, view_types)):
        chx, chy = ox_list[i], oy
        slides.append(_make_2d_slide(builder, ox_list[i], oy, g, chx, chy, vt))

    fix_props         = Precast.FixtureProperties()
    fix_props.Type    = Precast.MacroType.ePoint_Fixture
    fix_props.SubType = Precast.MacroSubType.eUseNoSpecialSubType
    fix_props.Name    = params.fixture_name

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

    fixture_placement = Precast.FixturePlacementElement(com_prop, place_props, fixture_element)

    attr     = BaseEle.AttributeString(508, params.material)
    attr_set = BaseEle.AttributeSet([attr])
    attrs    = BaseEle.Attributes([attr_set])
    fixture_placement.SetAttributes(attrs)
    return [fixture_placement]


# ===========================================================================
# Section 5 — Entry Points
# ===========================================================================

def check_allplan_version(build_ele, version) -> bool:
    return float(version) >= 29.0


def create_element(build_ele, doc):
    params = Parameters.from_build_ele(build_ele)
    errors = params.validate()
    if errors:
        msg = "Rectangular Hatch Fixture \u2014 invalid parameters:\n\n" + \
              "\n".join(f" \u2022 {e}" for e in errors)
        Utility.ShowMessageBox(msg, Utility.MB_OK)
        return [], []

    elements_3d = build_3d(params)

    if params.output_mode == 1:
        return build_fixture(params, elements_3d), []

    elements_2d = build_2d(params, offset_x=params.A * 1.5, offset_y=0)
    return elements_3d + elements_2d, []


def move_handle(build_ele, handle_prop, input_pnt, doc):
    hid = handle_prop.Id
    if hid == "handle_A":
        build_ele.A.value = max(abs(input_pnt.X) * 2, 1.0)
    elif hid == "handle_B":
        build_ele.B.value = max(abs(input_pnt.Y) * 2, 1.0)
    elif hid == "handle_C":
        build_ele.C.value = max(abs(input_pnt.Z), 1.0)
    return create_element(build_ele, doc)
