"""
HexBoltFixture.py
Allplan PythonPart — Hex Bolt Fixture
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
move_handle — drag handles for shaft length
"""

import sys
import hashlib
import math
import re
from dataclasses import dataclass

import NemAll_Python_Utility as Utility # type: ignore
import NemAll_Python_Geometry as Geo # type: ignore
import NemAll_Python_BasisElements as Base # type: ignore
import NemAll_Python_BaseElements as BaseEle # type: ignore
import NemAll_Python_AllplanSettings as Settings # type: ignore
import NemAll_Python_Precast as Precast # type: ignore

# ===========================================================================
# Section 1 — Parameters
# ===========================================================================

"""
Parameters dataclass for Hex Bolt PythonPart.
All linear values are in millimetres internally (Allplan native).

Scaling ratios derived from standard hex bolt proportions (ISO/ANSI):
head_width_AF = 1.5 * A (across-flats — e.g. M10 → 17 mm AF)
head_thickness = 0.65 * A (hex head height)

Token substitution in fixture_name:
(A) → shaft diameter
(B) → shaft length
"""

_FRACTIONS = [2, 4, 8, 16, 32, 64]

def _mm_to_frac_inch(mm: float) -> str:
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

_TOKENS = {'(A)': 'A', '(B)': 'B'}
_TOKEN_RE = re.compile(r'\(A\)|\(B\)')

def _expand_name(template: str, params: "Parameters") -> str:
    def _replace(m):
        field = _TOKENS.get(m.group(0))
        if field is None:
            return m.group(0)
        return _mm_to_frac_inch(getattr(params, field))
    return _TOKEN_RE.sub(_replace, template)

@dataclass
class Parameters:
    A: float            # Shaft (shank) diameter (mm)
    B: float            # Shaft length — underside of head to tip (mm)
    material: str       # Material attribute (attr 508) — may be empty  ← ADDED
    line_color: int
    output_mode: int
    fixture_catalog: str
    fixture_name_raw: str
    fixture_name: str

    # Derived, set after construction
    head_af: float = 0.0  # across-flats width
    head_t:  float = 0.0  # head thickness

    @classmethod
    def from_build_ele(cls, build_ele) -> "Parameters":
        raw = build_ele.fixture_name.value
        A = build_ele.A.value
        tmp = cls(
            A=A,
            B=build_ele.B.value,
            material=build_ele.material.value,   # ← ADDED
            line_color=build_ele.line_color.value,
            output_mode=build_ele.output_mode.value,
            fixture_catalog=build_ele.fixture_catalog.value,
            fixture_name_raw=raw,
            fixture_name=raw,
        )
        tmp.head_af = A * 1.5
        tmp.head_t = A * 0.65
        tmp.fixture_name = _expand_name(raw, tmp)
        return tmp

    def validate(self) -> list:
        errors = []
        if self.B <= 0:
            errors.append("Shaft length B must be greater than zero.")
        if self.A <= 0:
            errors.append("Shaft diameter A must be greater than zero.")
        return errors

# ===========================================================================
# Section 2 — 3D Geometry
# ===========================================================================

"""
Coordinate system — insertion point at the tip of the bolt (thread end):
+Z = upward (toward head)
Z=0 → shaft tip
Z=B → underside of hex head
Z=B+head_t → top of hex head

3D construction:
1. Shaft — cylinder, radius=A/2, height=B along +Z
2. Hex head — hexagonal prism, extruded from Z=B to Z=B+head_t

Hex prism is built as a Polyhedron3D (12 vertices, 8 faces).
Shaft is a tessellated BRep3D cylinder.
Both are unioned into one combined Polyhedron3D.
"""

APPROX_DENSITY = 0.1
APPROX_MAX_ANGLE = 0.0
APPROX_MIN_EDGE = 0.0
APPROX_MAX_EDGE = 0.0

def _perp_vector(v: "Geo.Vector3D") -> "Geo.Vector3D":
    x, y, z = v.X, v.Y, v.Z
    if abs(z) < 0.9:
        rx, ry, rz = y, -x, 0.0
    else:
        rx, ry, rz = 0.0, z, -y
    mag = math.sqrt(rx*rx + ry*ry + rz*rz)
    if mag < 1e-9:
        rx, ry, rz, mag = 1.0, 0.0, 0.0, 1.0
    return Geo.Vector3D(rx / mag, ry / mag, rz / mag)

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

def _brep_hex_prism(cx, cy, z_bot, z_top, af):
    """
    Build a hexagonal prism BRep3D via Geo.CreateSweptBRep3D.

    Profile: closed Polygon3D (7 points, first == last) in the plane at z_bot.
    Path: straight Line3D from z_bot to z_top.

    Polygon3D API (Allplan 2026):
    - No .Append() method — use the += operator or pass a list[Point3D]
      to the constructor.
    - Constructor: Geo.Polygon3D(list[Point3D])
    - First and last point must coincide (polygon is NOT auto-closed).
    """
    height = z_top - z_bot
    cr = af / math.sqrt(3)  # circumscribed radius (vertex to centre)

    pts = []
    for i in range(6):
        angle = math.radians(30 + 60 * i)  # flat-top orientation
        pts.append(Geo.Point3D(
            cx + cr * math.cos(angle),
            cy + cr * math.sin(angle),
            z_bot
        ))
    pts.append(pts[0])  # close the loop

    profile = Geo.Polygon3D(pts)

    path = Geo.Line3D(
        Geo.Point3D(cx, cy, z_bot),
        Geo.Point3D(cx, cy, z_top)
    )

    err, brep = Geo.CreateSweptBRep3D(
        [profile],
        path,
        True,
        Geo.SweepRotationType.Unlocked
    )

    if err != Geo.eOK:
        raise RuntimeError(
            f"CreateSweptBRep3D (hex prism) failed with error code {err}. "
            f"Check that head_af ({af:.2f}) and head_t ({height:.2f}) are positive."
        )

    return brep

def build_3d(params):
    """
    Insertion point = head/shaft interface = Z=0.
    Shaft runs from Z=0 down to Z=-B.
    Hex head runs from Z=0 up to Z=+head_t.
    """
    A = params.A
    B = params.B
    r = A / 2.0

    com_prop = Settings.AllplanGlobalSettings.GetCurrentCommonProperties()
    com_prop.Color = params.line_color

    # 1. Shaft — cylinder from Z=0 down to Z=-B (extrude in -Z direction)
    z_axis = Geo.Vector3D(0, 0, -1)
    x_axis = _perp_vector(z_axis)
    origin = Geo.Point3D(0, 0, 0)
    placement = Geo.AxisPlacement3D(origin, x_axis, z_axis)
    shaft_brep = Geo.BRep3D.CreateCylinder(placement, r, B)
    shaft_poly = _to_polyhedron(shaft_brep)

    # 2. Hex head — prism from Z=0 up to Z=+head_t
    head_brep = _brep_hex_prism(0, 0, 0, params.head_t, params.head_af)
    head_poly = _to_polyhedron(head_brep)

    combined = _union_all([shaft_poly, head_poly])
    return [Base.ModelElement3D(com_prop, combined)]

# ===========================================================================
# Section 3 — 2D Symbol
# ===========================================================================

"""
Six orthographic views of a hex bolt.
Insertion / crosshair point = head-to-shaft interface (underside of hex head).

Coordinate convention in elevation views:
oy = head/shaft interface ← insertion point / crosshair
oy - B = shaft tip (bottom)
oy + ht = top of hex head

Front / side views: shaft rectangle downward + hex head upward from oy.
Back view: mirror of front (hex head drawn from 30° rotation = different flat presentation).
Top view: hex outline only (looking down at head).
Bottom view: hex outline (looking up from shaft tip — same silhouette as top).
End view: shaft circle cross-section.
"""

STROKE_SOLID = 1
STROKE_CHAIN = 3
PEN_NORMAL = 1
PEN_YELLOW = 2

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

def _hex_elevation(ox, oy_base, af, ht):
    """
    Hex head elevation outline (flat-top).
    oy_base = bottom of head (= insertion point in our new convention).
    Projects as: two outer verticals + chamfer lines + top flat + bottom flat.
    """
    hw = af / 2.0
    cr = af / math.sqrt(3)
    ch = ht * 0.15
    return [
        _line(ox - hw, oy_base,           ox - hw, oy_base + ht - ch),
        _line(ox + hw, oy_base,           ox + hw, oy_base + ht - ch),
        _line(ox - hw, oy_base + ht - ch, ox - cr * 0.5, oy_base + ht),
        _line(ox + hw, oy_base + ht - ch, ox + cr * 0.5, oy_base + ht),
        _line(ox - cr * 0.5, oy_base + ht, ox + cr * 0.5, oy_base + ht),
        _line(ox - hw, oy_base,           ox + hw, oy_base),
    ]

def _hex_elevation_rotated(ox, oy_base, af, ht):
    """
    Hex head elevation from 30° rotated view (back/side).
    At 30° rotation the across-corners width (=2*cr) is visible instead of
    across-flats, and the silhouette shows two angled outer edges.
    cr = circumscribed radius = af / sqrt(3)
    half-width at 30° = cr (vertex-to-vertex half)
    The visible "flat" portions: at 30° the two outermost features are
    two angled faces meeting at vertices, so outer width = 2*cr.
    """
    cr = af / math.sqrt(3)
    hw = cr       # half of across-corners width
    iw = af / 2.0 # inner step: visible face width at this rotation = af/2
    ch = ht * 0.15
    return [
        # outer angled sides (from vertex down)
        _line(ox - hw, oy_base + ch, ox - iw, oy_base),
        _line(ox + hw, oy_base + ch, ox + iw, oy_base),
        # vertical outer portions
        _line(ox - hw, oy_base + ch, ox - hw, oy_base + ht - ch),
        _line(ox + hw, oy_base + ch, ox + hw, oy_base + ht - ch),
        # top chamfer
        _line(ox - hw, oy_base + ht - ch, ox - iw, oy_base + ht),
        _line(ox + hw, oy_base + ht - ch, ox + iw, oy_base + ht),
        # top flat
        _line(ox - iw, oy_base + ht, ox + iw, oy_base + ht),
        # bottom flat
        _line(ox - iw, oy_base, ox + iw, oy_base),
    ]

def _derived(params):
    return dict(
        r  = params.A / 2.0,
        af = params.head_af,
        ht = params.head_t,
        B  = params.B,
        A  = params.A,
    )

def _hex_outline_pts(ox, oy, cr):
    """Return list of 6 (x,y) vertex tuples for a flat-top hex centred at ox,oy."""
    pts = []
    for i in range(6):
        angle = math.radians(30 + 60 * i)
        pts.append((ox + cr * math.cos(angle), oy + cr * math.sin(angle)))
    return pts

def _hex_outline_lines(ox, oy, cr):
    pts = _hex_outline_pts(ox, oy, cr)
    return [_line(pts[i][0], pts[i][1], pts[(i+1)%6][0], pts[(i+1)%6][1])
            for i in range(6)]

def _front_view(ox, oy, g):
    """
    Front elevation.
    oy = insertion point = head/shaft interface.
    Shaft goes DOWN (oy to oy-B), head goes UP (oy to oy+ht).
    """
    r, B, af, ht = g['r'], g['B'], g['af'], g['ht']
    elems = [
        _line(ox - r, oy - B, ox + r, oy - B),  # shaft tip cap
        _line(ox - r, oy - B, ox - r, oy),       # shaft left side
        _line(ox + r, oy - B, ox + r, oy),       # shaft right side
    ]
    elems += _hex_elevation(ox, oy, af, ht)
    elems += _cross(ox, oy, g['af'] * 0.8)
    return elems

def _back_view(ox, oy, g):
    """
    Back elevation — 30° rotated hex silhouette showing across-corners width.
    Shaft identical to front.
    """
    r, B, af, ht = g['r'], g['B'], g['af'], g['ht']
    elems = [
        _line(ox - r, oy - B, ox + r, oy - B),
        _line(ox - r, oy - B, ox - r, oy),
        _line(ox + r, oy - B, ox + r, oy),
    ]
    elems += _hex_elevation_rotated(ox, oy, af, ht)
    elems += _cross(ox, oy, g['af'] * 0.8)
    return elems

def _side_view(ox, oy, g):
    """Side elevation — same silhouette as front for a flat-top hex."""
    return _front_view(ox, oy, g)

def _top_view(ox, oy, g):
    """
    Looking down at the head — hex outline only, no shaft circle.
    """
    cr = g['af'] / math.sqrt(3)
    elems = _hex_outline_lines(ox, oy, cr)
    elems += _cross(ox, oy, cr * 1.8)
    return elems

def _bottom_view(ox, oy, g):
    """
    Looking up from shaft tip toward the head.
    Shows hex outline (head silhouette) + shaft circle.
    """
    r = g['r']
    cr = g['af'] / math.sqrt(3)
    elems = _hex_outline_lines(ox, oy, cr)
    elems.append(_circle(ox, oy, r))
    elems += _cross(ox, oy, cr * 1.8)
    return elems

def _end_view(ox, oy, g):
    """End-on cross-section — shaft circle."""
    r = g['r']
    return [_circle(ox, oy, r)] + _cross(ox, oy, r * 4)

def build_2d(params, offset_x=0.0, offset_y=0.0):
    g = _derived(params)
    r, af = g['r'], g['af']
    cr = af / math.sqrt(3)
    gap = af * 0.8

    elev_w = af + r * 2
    plan_w = cr * 2 + r * 2
    end_w  = r * 2 + r * 2

    widths = [plan_w, elev_w, elev_w, elev_w, end_w, plan_w]
    ox_list = [offset_x]
    for w in widths[:-1]:
        ox_list.append(ox_list[-1] + w + gap)

    oy = offset_y
    elements  = _top_view(   ox_list[0], oy, g)
    elements += _side_view(  ox_list[1], oy, g)
    elements += _side_view(  ox_list[2], oy, g)
    elements += _front_view( ox_list[3], oy, g)
    elements += _back_view(  ox_list[4], oy, g)
    elements += _bottom_view(ox_list[5], oy, g)
    return elements

def _view_raw(view_fn, ox, oy, g):
    result = []
    for elem in view_fn(ox, oy, g):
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

def _make_3d_slide(elements_3d):
    slide_prop = Precast.FixtureSlideProperties()
    slide_prop.ViewType        = Precast.FixtureSlideViewType.e3D_VIEW
    slide_prop.VisibilityGeo3D = True
    slide_prop.VisibilityGeo2D = False
    return Precast.FixtureSlideElement(slide_prop, elements_3d)

def _make_2d_slide(view_fn, ox, oy, g, crosshair_ox, crosshair_oy, view_type):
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

def build_fixture(params, elements_3d):
    g = _derived(params)
    r, af = g['r'], g['af']
    gap = r * 6

    elev_w = af + r * 4
    plan_w = af / math.sqrt(3) * 2 + r * 4
    end_w  = r * 2 + r * 4

    widths = [plan_w, elev_w, elev_w, end_w, end_w, plan_w]
    ox_list = [0.0]
    for w in widths[:-1]:
        ox_list.append(ox_list[-1] + w + gap)
    oy = 0.0

    crosshairs = [
        (ox_list[0], oy),  # top plan
        (ox_list[1], oy),  # left side elevation
        (ox_list[2], oy),  # right side elevation
        (ox_list[3], oy),  # front elevation
        (ox_list[4], oy),  # end view
        (ox_list[5], oy),  # bottom plan
    ]

    view_builders = [
        _top_view,
        _side_view,
        _side_view,
        _front_view,
        _back_view,
        _bottom_view,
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
    for i, (builder, (chx, chy), vt) in enumerate(
            zip(view_builders, crosshairs, view_types)):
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

    # Always apply material attribute (508) — empty string is a valid value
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
        msg = "Hex Bolt Fixture — invalid parameters:\n\n" + \
              "\n".join(f" \u2022 {e}" for e in errors)
        Utility.ShowMessageBox(msg, Utility.MB_OK)
        return [], []

    elements_3d = build_3d(params)

    if params.output_mode == 1:
        return build_fixture(params, elements_3d), []

    elements_2d = build_2d(params, offset_x=params.B * 2.5, offset_y=0)
    return elements_3d + elements_2d, []

def move_handle(build_ele, handle_prop, input_pnt, doc):
    hid = handle_prop.Id
    if hid == "handle_B":
        build_ele.B.value = max(abs(input_pnt.Z), 1.0)
    elif hid == "handle_A":
        build_ele.A.value = max(abs(input_pnt.X) * 2, 1.0)
    return create_element(build_ele, doc)
