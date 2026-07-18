"""
DowelBarCoupler.py
Allplan PythonPart — Dowel Bar Coupler Fixture
Minimum Allplan version: 2024 (API version 29)

Sections:
    Section 1 — Parameters
    Section 2 — 3D Geometry
    Section 3 — 2D Symbol
    Section 4 — Fixture Builder
    Section 5 — Entry Points

Entry points:
check_allplan_version — version guard
create_element — builds 3D solid + 2D symbol or fixture placement
"""

import sys
import hashlib
import math
import re
from dataclasses import dataclass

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
Coordinate system (all values in millimetres, Allplan native):
    Insertion point = (0, 0, 0), free end of leg 1.
    Leg 1 (length L)     — along -Y
    Leg 2 (hook H)       — along +X (or -X if H < 0), 0 = omit
    Leg 3 (return R)     — along +Y (or -Y if R < 0), 0 = omit, requires H != 0
Bend radius (centre-line): R_bend = 2 * bar_diameter, replaces every corner.

Coupler dimensions (functions of bar diameter d):
    Female:  OD = 1.7 * d,  L = 4.0 * d,  square end plate 2d x 2d x 0.25"
    Male:    OD = 0.85 * d (= female/2),   L = 2.0 * d (= female/2), no stud
    Coupler replaces the outer portion of its leg — bar and coupler
    share a flush inner face.

Name tokens (never carry a sign — always abs()):
    (S) -> bar_size string
    (L) -> abs(length)
    (H) -> abs(hook)     — dropped with preceding ' x ' when hook == 0
    (R) -> abs(return_)  — dropped with preceding ' x ' when return_ == 0
name_format controls (L)/(H)/(R):   in | ft_in | mm
"""

# ---------------------------------------------------------------------------
# Bar / coupler dimension tables
# ---------------------------------------------------------------------------

_BAR_DIAM_IN = {
    "#3": 0.375, "#4": 0.500, "#5": 0.625, "#6": 0.750,
    "#7": 0.875, "#8": 1.000, "#9": 1.128, "#10": 1.270, "#11": 1.410,
}

def _bar_diameter_mm(size: str) -> float:
    return _BAR_DIAM_IN[size] * 25.4

def _coupler_dims_mm(size: str):
    d = _bar_diameter_mm(size)
    return dict(
        female_od   = 1.7 * d,
        female_len  = 4.0 * d,
        male_od     = 0.85 * d,       # 1.7 * d / 2
        male_len    = 2.0 * d,        # 4.0 * d / 2
        plate_thick = 6.35,           # 0.25"
        plate_width = 2.0 * d,
        bend_radius = 2.0 * d,
    )

# ---------------------------------------------------------------------------
# Imperial / mm formatters
# ---------------------------------------------------------------------------

_FRACTIONS = [2, 4, 8, 16, 32, 64]

def _frac_inch_str(inches: float) -> str:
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

def _mm_to_frac_inch(mm: float, name_format: str = "in") -> str:
    mm = abs(mm)
    if name_format == "mm":
        return f'{int(round(mm))} mm'
    inches = mm / 25.4
    if name_format == "ft_in":
        feet = int(inches // 12)
        rem = inches - feet * 12.0
        return f"{feet}'-{_frac_inch_str(rem)}"
    return _frac_inch_str(inches)

# ---------------------------------------------------------------------------
# Name expansion
# ---------------------------------------------------------------------------

# Match either " x (X)" or "(X)" so we can drop the ' x ' separator when
# the corresponding value is zero.
_TOKEN_RE_DROPPABLE = re.compile(r'(\s*[xX]\s*)?\((H|R)\)')
_TOKEN_RE_LR = re.compile(r'\((L|S)\)')

def _expand_name(template: str, params: "Parameters") -> str:
    fmt = params.name_format

    def _lr_replace(m):
        tok = m.group(1)
        if tok == 'S':
            return params.bar_size
        if tok == 'L':
            return _mm_to_frac_inch(params.length, fmt)
        return m.group(0)

    def _drop_replace(m):
        tok = m.group(2)
        val = params.hook if tok == 'H' else params.return_
        if val == 0:
            return ''  # drop token and the preceding ' x ' separator
        return (m.group(1) or '') + _mm_to_frac_inch(val, fmt)

    out = _TOKEN_RE_DROPPABLE.sub(_drop_replace, template)
    out = _TOKEN_RE_LR.sub(_lr_replace, out)
    return out.strip()

# ---------------------------------------------------------------------------
# Dataclass
# ---------------------------------------------------------------------------

_ALLOWED_COUPLERS = ('none', 'male', 'female')
_ALLOWED_FORMATS  = ('in', 'ft_in', 'mm')

@dataclass
class Parameters:
    bar_size:         str
    length:           float
    hook:             float
    return_:          float
    coupler_start:    str
    coupler_end:      str
    line_color:       int
    output_mode:      int
    fixture_catalog:  str
    fixture_name_raw: str
    fixture_name:     str
    name_format:      str
    material:         str
    # Derived — set after cls() construction
    bar_diameter:     float = 0.0
    coupler_od:       float = 0.0    # female OD
    coupler_len:      float = 0.0    # female length
    coupler_od_male:  float = 0.0
    coupler_len_male: float = 0.0
    coupler_plate_t:  float = 6.35
    coupler_plate_w:  float = 0.0
    bend_radius:      float = 0.0

    @classmethod
    def from_build_ele(cls, build_ele) -> "Parameters":
        raw = build_ele.fixture_name.value
        tmp = cls(
            bar_size         = build_ele.bar_size.value,
            length           = build_ele.length.value,
            hook             = build_ele.hook.value,
            return_          = build_ele.return_length.value,
            coupler_start    = build_ele.coupler_start.value,
            coupler_end      = build_ele.coupler_end.value,
            line_color       = build_ele.line_color.value,
            output_mode      = build_ele.output_mode.value,
            fixture_catalog  = build_ele.fixture_catalog.value,
            fixture_name_raw = raw,
            fixture_name     = raw,
            name_format      = build_ele.name_format.value,
            material         = build_ele.material.value,
        )
        # Derived
        if tmp.bar_size in _BAR_DIAM_IN:
            tmp.bar_diameter = _bar_diameter_mm(tmp.bar_size)
            cd = _coupler_dims_mm(tmp.bar_size)
            tmp.coupler_od       = cd['female_od']
            tmp.coupler_len      = cd['female_len']
            tmp.coupler_od_male  = cd['male_od']
            tmp.coupler_len_male = cd['male_len']
            tmp.coupler_plate_t  = cd['plate_thick']
            tmp.coupler_plate_w  = cd['plate_width']
            tmp.bend_radius      = cd['bend_radius']
        tmp.fixture_name = _expand_name(raw, tmp)
        return tmp

    def coupler_body_len(self, kind: str) -> float:
        if kind == 'female': return self.coupler_len
        if kind == 'male':   return self.coupler_len_male
        return 0.0

    def coupler_bar_short(self, kind: str) -> float:
        """Amount by which the bar's leg is shortened by this coupler.
        Female couplers replace the outer end of the bar; male couplers
        project outward from the bar's end (no shortening)."""
        if kind == 'female': return self.coupler_len
        return 0.0

    def coupler_body_od(self, kind: str) -> float:
        if kind == 'female': return self.coupler_od
        if kind == 'male':   return self.coupler_od_male
        return 0.0

    def end_leg(self) -> int:
        """Which leg (1, 2, or 3) carries the End coupler."""
        if self.return_ != 0: return 3
        if self.hook != 0:    return 2
        return 1

    def validate(self) -> list:
        errors = []
        if self.bar_size not in _BAR_DIAM_IN:
            errors.append(f"Unknown bar size '{self.bar_size}'.")
            return errors
        if self.name_format not in _ALLOWED_FORMATS:
            errors.append(f"Unknown name format '{self.name_format}'.")
        if self.coupler_start not in _ALLOWED_COUPLERS:
            errors.append(f"Unknown start coupler '{self.coupler_start}'.")
        if self.coupler_end not in _ALLOWED_COUPLERS:
            errors.append(f"Unknown end coupler '{self.coupler_end}'.")
        if self.length <= 0:
            errors.append("Length (L) must be greater than zero.")
        if self.return_ != 0 and self.hook == 0:
            errors.append("Return leg (R) requires a hook leg (H).")

        # Bend / coupler length checks. Entered dimensions are out-to-out —
        # convert to centre-line before comparing against bend/coupler
        # consumption.
        r  = self.bar_diameter / 2.0
        Rb = self.bend_radius
        c_start = self.coupler_bar_short(self.coupler_start)
        c_end   = self.coupler_bar_short(self.coupler_end)
        el      = self.end_leg()
        has_hook = self.hook != 0
        has_ret  = self.return_ != 0

        L_cl  = abs(self.length)  - (r if has_hook else 0.0)
        H_cl  = abs(self.hook)    - ((2.0 * r) if has_ret else (r if has_hook else 0.0))
        R_cl  = abs(self.return_) - (r if has_ret else 0.0)

        # Leg 1 straight portion
        leg1_consume = c_start + (Rb if has_hook else (c_end if el == 1 else 0.0))
        if L_cl - leg1_consume <= 0:
            errors.append("Leg 1 (L) too short for its bend or coupler.")

        # Leg 2
        if has_hook:
            leg2_consume = Rb + (Rb if has_ret else (c_end if el == 2 else 0.0))
            if H_cl - leg2_consume <= 0:
                errors.append("Leg 2 (H) too short for its bend or coupler.")

        # Leg 3
        if has_ret:
            leg3_consume = Rb + (c_end if el == 3 else 0.0)
            if R_cl - leg3_consume <= 0:
                errors.append("Leg 3 (R) too short for its bend or coupler.")

        return errors


# ===========================================================================
# Section 2 — 3D Geometry
# ===========================================================================

APPROX_DENSITY   = 0.3
APPROX_MAX_ANGLE = 0.0
APPROX_MIN_EDGE  = 0.0
APPROX_MAX_EDGE  = 0.0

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

def _cross(a: "Geo.Vector3D", b: "Geo.Vector3D") -> "Geo.Vector3D":
    return Geo.Vector3D(
        a.Y * b.Z - a.Z * b.Y,
        a.Z * b.X - a.X * b.Z,
        a.X * b.Y - a.Y * b.X,
    )

def _to_polyhedron(brep):
    err, poly = Geo.Tesselate(
        brep, APPROX_DENSITY, APPROX_MAX_ANGLE,
        APPROX_MIN_EDGE, APPROX_MAX_EDGE,
    )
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

def _brep_cylinder(origin, radius, height, z_axis):
    x_axis = _perp_vector(z_axis)
    placement = Geo.AxisPlacement3D(origin, x_axis, z_axis)
    return Geo.BRep3D.CreateCylinder(placement, radius, height)

def _brep_bend(centre, R, r, path_x_axis, delta_sign,
               start_point, start_tangent):
    """Sweep a circle of radius r along a 90° arc of radius R (in XY plane)."""
    path_z = Geo.Vector3D(0, 0, 1) if delta_sign > 0 else Geo.Vector3D(0, 0, -1)
    path_placement = Geo.AxisPlacement3D(centre, path_x_axis, path_z)
    path_arc = Geo.Arc3D(path_placement, R, R, 0.0, math.pi / 2.0)

    prof_x = _perp_vector(start_tangent)
    prof_placement = Geo.AxisPlacement3D(start_point, prof_x, start_tangent)
    profile = Geo.Arc3D(prof_placement, r, r, 0.0, 2.0 * math.pi)

    err, brep = Geo.CreateSweptBRep3D(
        [profile], path_arc, True, Geo.SweepRotationType.Unlocked,
    )
    if err != Geo.eOK:
        raise RuntimeError(f"CreateSweptBRep3D (bend) failed: {err}")
    return brep

def _brep_plate(exposed_face_centre, outward_dir, plate_width, plate_thickness):
    """Square plate perpendicular to outward_dir.
    Exposed (outer) face at exposed_face_centre; extends INWARD
    (opposite outward_dir) by plate_thickness — so the insertion point
    lands on the exposed face of the plate."""
    hd = plate_width / 2.0
    u = _perp_vector(outward_dir)
    v = _cross(outward_dir, u)
    # Inner face centre = exposed face - thickness * outward
    c = Geo.Point3D(
        exposed_face_centre.X - plate_thickness * outward_dir.X,
        exposed_face_centre.Y - plate_thickness * outward_dir.Y,
        exposed_face_centre.Z - plate_thickness * outward_dir.Z,
    )
    def p(su, sv):
        return Geo.Point3D(
            c.X + su * hd * u.X + sv * hd * v.X,
            c.Y + su * hd * u.Y + sv * hd * v.Y,
            c.Z + su * hd * u.Z + sv * hd * v.Z,
        )
    pts = [p(-1, -1), p(+1, -1), p(+1, +1), p(-1, +1), p(-1, -1)]
    profile = Geo.Polygon3D(pts)
    path = Geo.Line3D(
        c,
        Geo.Point3D(
            c.X + plate_thickness * outward_dir.X,
            c.Y + plate_thickness * outward_dir.Y,
            c.Z + plate_thickness * outward_dir.Z,
        ),
    )
    err, brep = Geo.CreateSweptBRep3D(
        [profile], path, True, Geo.SweepRotationType.Unlocked,
    )
    if err != Geo.eOK:
        raise RuntimeError(f"CreateSweptBRep3D (plate) failed: {err}")
    return brep

# ---------------------------------------------------------------------------
# Bar centre-line layout
# ---------------------------------------------------------------------------

def _layout(params):
    """
    Compute centre-line endpoints and bend/coupler geometry.
    Returns a dict with:
        r, Rb, sx, sy, has_hook, has_ret, end_leg,
        c_start, c_end (axial lengths consumed by couplers on leg 1 outer / final leg outer),
        leg1, leg2, leg3 as tuples ((x0,y0),(x1,y1)) — the *straight* centre-line
        bend1, bend2 as dicts (centre, delta_sign, path_x_axis vec, start_pt, tangent)
        or None when absent.
        Also: outer-face centres and outward directions for each coupler end.
    """
    L  = abs(params.length)
    H  = params.hook
    R  = params.return_
    Ha = abs(H)
    Ra = abs(R)
    r  = params.bar_diameter / 2.0
    Rb = params.bend_radius
    sx = 1.0 if H >= 0 else -1.0
    sy = 1.0 if R >= 0 else -1.0
    has_hook = (H != 0)
    has_ret  = (R != 0)
    # Entered dimensions are out-to-out; convert to centre-line lengths.
    if has_hook:
        L  -= r
        Ha -= (2.0 * r) if has_ret else r
    if has_ret:
        Ra -= r
    c_start  = params.coupler_bar_short(params.coupler_start)
    c_end    = params.coupler_bar_short(params.coupler_end)
    cb_start = params.coupler_body_len(params.coupler_start)
    cb_end   = params.coupler_body_len(params.coupler_end)
    el       = params.end_leg()

    # Leg 1 straight endpoints (start = inner face of start coupler; end = start of bend1 or inner face of end coupler)
    y0_leg1 = -c_start
    if has_hook:
        y1_leg1 = -(L - Rb)
    else:
        y1_leg1 = -(L - (c_end if el == 1 else 0.0))

    layout = dict(
        r=r, Rb=Rb, sx=sx, sy=sy,
        has_hook=has_hook, has_ret=has_ret, end_leg=el,
        c_start=c_start, c_end=c_end,
        L=L, Ha=Ha, Ra=Ra,
        H=H, R=R,
        coupler_start_kind=params.coupler_start,
        coupler_end_kind=params.coupler_end,
        plate_w=params.coupler_plate_w,
        plate_t=params.coupler_plate_t,
        female_od=params.coupler_od,
        male_od=params.coupler_od_male,
        leg1=((0.0, y0_leg1), (0.0, y1_leg1)),
        leg2=None, leg3=None,
        bend1=None, bend2=None,
    )

    if has_hook:
        # Bend 1
        b1c = (sx * Rb, -(L - Rb))
        layout['bend1'] = dict(
            centre=b1c,
            path_x_axis=(-sx, 0.0, 0.0),
            delta_sign=sx,
            start_pt=(0.0, -(L - Rb)),
            tangent=(0.0, -1.0, 0.0),
            # 2D concentric arc info:
            arc_start_angle=(math.pi if sx > 0 else 0.0),
            arc_delta=sx * (math.pi / 2.0),
        )
        # Leg 2 straight
        x0_leg2 = sx * Rb
        if has_ret:
            x1_leg2 = sx * (Ha - Rb)
        else:
            x1_leg2 = sx * (Ha - (c_end if el == 2 else 0.0))
        layout['leg2'] = ((x0_leg2, -L), (x1_leg2, -L))

    if has_ret:
        # Bend 2
        b2c = (sx * (Ha - Rb), -(L - sy * Rb))
        layout['bend2'] = dict(
            centre=b2c,
            path_x_axis=(0.0, -sy, 0.0),
            delta_sign=sx * sy,
            start_pt=(sx * (Ha - Rb), -L),
            tangent=(sx, 0.0, 0.0),
            arc_start_angle=(-sy * math.pi / 2.0),
            arc_delta=sx * sy * (math.pi / 2.0),
        )
        # Leg 3 straight
        y0_leg3 = -(L - sy * Rb)
        y1_leg3 = -(L - sy * (Ra - (c_end if el == 3 else 0.0)))
        layout['leg3'] = ((sx * Ha, y0_leg3), (sx * Ha, y1_leg3))

    # Coupler outer-face centres & outward directions (2D).
    # Female: outer face flush with the leg's original outer endpoint
    #         (leg shortened by c_female, so outer = leg_end + outward*c_female).
    # Male:   outer face projects beyond the leg endpoint by c_male
    #         (leg NOT shortened, so outer = leg_end + outward*c_male).
    layout['start_outer']   = (0.0, cb_start - c_start)
    layout['start_outward'] = (0.0, 1.0)

    if el == 1:
        layout['end_outer']   = (0.0, -(L - c_end) - cb_end)
        layout['end_outward'] = (0.0, -1.0)
    elif el == 2:
        layout['end_outer']   = (sx * (Ha - c_end + cb_end), -L)
        layout['end_outward'] = (sx, 0.0)
    else:
        layout['end_outer']   = (sx * Ha, -(L - sy * (Ra - c_end + cb_end)))
        layout['end_outward'] = (0.0, sy)

    return layout

# ---------------------------------------------------------------------------
# 3D build
# ---------------------------------------------------------------------------

def _leg_cylinder_from_endpoints(p0, p1, radius):
    """Cylinder along a line from p0=(x0,y0) to p1=(x1,y1) in the Z=0 plane."""
    dx = p1[0] - p0[0]
    dy = p1[1] - p0[1]
    length = math.hypot(dx, dy)
    if length < 1e-9:
        return None
    z_axis = Geo.Vector3D(dx / length, dy / length, 0.0)
    origin = Geo.Point3D(p0[0], p0[1], 0.0)
    return _brep_cylinder(origin, radius, length, z_axis)

def build_3d(params):
    lay = _layout(params)
    r  = lay['r']

    com_prop = Settings.AllplanGlobalSettings.GetCurrentCommonProperties()
    com_prop.Color = params.line_color

    breps = []

    # Bar cylinders — one per non-degenerate straight leg
    for key in ('leg1', 'leg2', 'leg3'):
        seg = lay[key]
        if seg is None:
            continue
        cyl = _leg_cylinder_from_endpoints(seg[0], seg[1], r)
        if cyl is not None:
            breps.append(cyl)

    # Bar bends
    for key in ('bend1', 'bend2'):
        b = lay[key]
        if b is None:
            continue
        centre = Geo.Point3D(b['centre'][0], b['centre'][1], 0.0)
        path_x = Geo.Vector3D(*b['path_x_axis'])
        start_pt = Geo.Point3D(b['start_pt'][0], b['start_pt'][1], 0.0)
        tangent  = Geo.Vector3D(*b['tangent'])
        breps.append(_brep_bend(centre, lay['Rb'], r, path_x,
                                b['delta_sign'], start_pt, tangent))

    # Couplers
    for kind, outer_xy, outward_xy in (
        (params.coupler_start, lay['start_outer'], lay['start_outward']),
        (params.coupler_end,   lay['end_outer'],   lay['end_outward']),
    ):
        if kind == 'none':
            continue
        c_len = params.coupler_body_len(kind)
        c_od  = params.coupler_body_od(kind)
        outward = Geo.Vector3D(outward_xy[0], outward_xy[1], 0.0)
        # Cylinder extends from outer face inward: origin at outer face,
        # z_axis = -outward, length = c_len.
        origin = Geo.Point3D(outer_xy[0], outer_xy[1], 0.0)
        inward = Geo.Vector3D(-outward.X, -outward.Y, 0.0)
        breps.append(_brep_cylinder(origin, c_od / 2.0, c_len, inward))
        # Female plate on outer face
        if kind == 'female':
            plate_centre = Geo.Point3D(outer_xy[0], outer_xy[1], 0.0)
            breps.append(_brep_plate(
                plate_centre, outward,
                params.coupler_plate_w, params.coupler_plate_t,
            ))

    # Tessellate + union
    polys = [_to_polyhedron(b) for b in breps]
    combined = _union_all(polys)
    return [Base.ModelElement3D(com_prop, combined)]


# ===========================================================================
# Section 3 — 2D Symbol
# ===========================================================================

"""
Front elevation (the primary view) shows the XY layout of the bar with
rounded bends and coupler symbols. All other views reuse this layout —
the bar is a flat 2D shape, and this matches the convention used in
`examples.png`.
"""

STROKE_SOLID = 1
PEN_NORMAL   = 1
PEN_YELLOW   = 2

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
        Geo.Line2D(Geo.Point2D(x1, y1), Geo.Point2D(x2, y2)),
    )

def _arc2d(cx, cy, radius, start_angle, delta_angle):
    """Arc2D — Allplan uses start & end angles (not a delta)."""
    ccw = delta_angle > 0
    return Base.ModelElement2D(
        _com(),
        Geo.Arc2D(
            Geo.Point2D(cx, cy),
            radius, radius,
            0.0,
            start_angle,
            start_angle + abs(delta_angle),
            ccw,
        ),
    )

def _crosshair(cx, cy, size):
    h = size * 0.7
    return [
        _line(cx - h, cy, cx + h, cy, STROKE_SOLID, PEN_YELLOW),
        _line(cx, cy - h, cx, cy + h, STROKE_SOLID, PEN_YELLOW),
    ]

# ---------------------------------------------------------------------------
# Coupler symbol (2D) — rectangle centred on the leg centre-line
# ---------------------------------------------------------------------------

def _coupler_symbol_2d(outer_xy, outward, c_od, c_len,
                       plate_w=0.0, plate_t=0.0, with_plate=False):
    """
    Draw a coupler body rectangle whose outer face sits at outer_xy and
    whose axis is `outward`. Length = c_len (inward). Width = c_od.
    Optionally add a square end plate on the outer face.
    """
    # Perpendicular in-plane axis (2D)
    ox, oy = outer_xy
    dx, dy = outward
    # inward = -outward
    ix, iy = -dx, -dy
    # perpendicular: rotate 90°
    px, py = -dy, dx
    hw = c_od / 2.0
    # Four corners of coupler body rectangle
    A = (ox + px * hw,               oy + py * hw)               # outer left
    B = (ox - px * hw,               oy - py * hw)               # outer right
    C = (ox - px * hw + ix * c_len,  oy - py * hw + iy * c_len)  # inner right
    D = (ox + px * hw + ix * c_len,  oy + py * hw + iy * c_len)  # inner left

    elems = [
        _line(A[0], A[1], B[0], B[1]),  # outer face
        _line(B[0], B[1], C[0], C[1]),  # side
        _line(C[0], C[1], D[0], D[1]),  # inner face
        _line(D[0], D[1], A[0], A[1]),  # side
    ]

    if with_plate and plate_w > 0 and plate_t > 0:
        hpw = plate_w / 2.0
        # Plate exposed (outer) face at outer_xy; extends INWARD by plate_t
        # so the insertion point lands on the exposed face.
        P1 = (ox + px * hpw,               oy + py * hpw)                 # outer-left
        P2 = (ox - px * hpw,               oy - py * hpw)                 # outer-right
        P3 = (ox - px * hpw + ix * plate_t, oy - py * hpw + iy * plate_t) # inner-right
        P4 = (ox + px * hpw + ix * plate_t, oy + py * hpw + iy * plate_t) # inner-left
        elems += [
            _line(P1[0], P1[1], P2[0], P2[1]),
            _line(P2[0], P2[1], P3[0], P3[1]),
            _line(P3[0], P3[1], P4[0], P4[1]),
            _line(P4[0], P4[1], P1[0], P1[1]),
        ]

    return elems

# ---------------------------------------------------------------------------
# Leg outline (two parallel lines offset ±r from centre-line)
# ---------------------------------------------------------------------------

def _leg_outline(p0, p1, r):
    dx = p1[0] - p0[0]
    dy = p1[1] - p0[1]
    L = math.hypot(dx, dy)
    if L < 1e-9:
        return []
    ux, uy = dx / L, dy / L
    # perpendicular
    px, py = -uy, ux
    a0 = (p0[0] + px * r, p0[1] + py * r)
    a1 = (p1[0] + px * r, p1[1] + py * r)
    b0 = (p0[0] - px * r, p0[1] - py * r)
    b1 = (p1[0] - px * r, p1[1] - py * r)
    return [
        _line(a0[0], a0[1], a1[0], a1[1]),
        _line(b0[0], b0[1], b1[0], b1[1]),
    ]

# ---------------------------------------------------------------------------
# End caps (used only when a leg has no coupler on that end)
# ---------------------------------------------------------------------------

def _end_cap(outer_xy, outward, r):
    """Straight line perpendicular to `outward` at outer_xy, length 2r."""
    ox, oy = outer_xy
    dx, dy = outward
    px, py = -dy, dx
    return [_line(ox + px * r, oy + py * r, ox - px * r, oy - py * r)]

# ---------------------------------------------------------------------------
# Top view — XY plan of the flat bar (the primary view)
# ---------------------------------------------------------------------------

def _top_view(base_x, base_y, params):
    """Build the 2D bar outline + coupler symbols, translated by (base_x, base_y)."""
    lay = _layout(params)
    r = lay['r']
    Rb = lay['Rb']
    elems = []

    def _T(pt):
        return (pt[0] + base_x, pt[1] + base_y)

    # Straight leg outlines
    for key in ('leg1', 'leg2', 'leg3'):
        seg = lay[key]
        if seg is None:
            continue
        elems += _leg_outline(_T(seg[0]), _T(seg[1]), r)

    # Bend arcs (two concentric quarter-arcs per bend)
    for key in ('bend1', 'bend2'):
        b = lay[key]
        if b is None:
            continue
        cx = b['centre'][0] + base_x
        cy = b['centre'][1] + base_y
        sa = b['arc_start_angle']
        da = b['arc_delta']
        elems.append(_arc2d(cx, cy, Rb + r, sa, da))  # outside
        elems.append(_arc2d(cx, cy, Rb - r, sa, da))  # inside

    # Couplers / end caps
    for kind, outer_xy, outward in (
        (params.coupler_start, lay['start_outer'], lay['start_outward']),
        (params.coupler_end,   lay['end_outer'],   lay['end_outward']),
    ):
        outer = _T(outer_xy)
        if kind == 'none':
            elems += _end_cap(outer, outward, r)
        else:
            c_len = params.coupler_body_len(kind)
            c_od  = params.coupler_body_od(kind)
            elems += _coupler_symbol_2d(
                outer, outward, c_od, c_len,
                plate_w=params.coupler_plate_w,
                plate_t=params.coupler_plate_t,
                with_plate=(kind == 'female'),
            )

    return elems

# ---------------------------------------------------------------------------
# Orthographic auxiliary views (front / back / left / right / bottom)
#
# The bar is a rod of diameter d that lies in the XY plane, so:
#   Top   : world (X, Y) → screen (X, Y)       — full layout
#   Bottom: world (X, Y) → screen (X, -Y)      — top mirrored in Y
#   Front : world (X, Z) → screen (X, Z)       — collapses Y
#   Back  : front mirrored in X
#   Left  : world (Y, Z) → screen (Y, Z)       — collapses X
#   Right : left mirrored in X (screen)
#
# For each of these projected views we draw:
#   • the bar silhouette rectangle (one bar-diameter thick perpendicular
#     to the view direction, spanning the appropriate world axis)
#   • each coupler as either a circle (axis parallel to view direction)
#     or a rectangle (axis perpendicular to view direction)
#   • the female end plate as its own rectangle
# The crosshair sits at world (0, 0, 0), which projects to screen (0, 0)
# in every view.
# ---------------------------------------------------------------------------

def _bar_extent_xy(lay):
    """Return (x_min, x_max, y_min, y_max) of the bar centre-line."""
    xs, ys = [0.0], [0.0]
    for key in ('leg1', 'leg2', 'leg3'):
        seg = lay[key]
        if seg is None:
            continue
        (x0, y0), (x1, y1) = seg
        xs += [x0, x1]
        ys += [y0, y1]
    # Bend centres slightly extend beyond leg endpoints; include their
    # tangent-touching arc extremes conservatively via ±Rb.
    Rb = lay['Rb']
    for key in ('bend1', 'bend2'):
        b = lay[key]
        if b is None:
            continue
        cx, cy = b['centre']
        xs += [cx - Rb, cx + Rb]
        ys += [cy - Rb, cy + Rb]
    return min(xs), max(xs), min(ys), max(ys)

def _rect_closed(x0, y0, x1, y1):
    return [
        _line(x0, y0, x1, y0),
        _line(x1, y0, x1, y1),
        _line(x1, y1, x0, y1),
        _line(x0, y1, x0, y0),
    ]

def _circle2d(cx, cy, radius):
    return Base.ModelElement2D(
        _com(),
        Geo.Arc2D(Geo.Point2D(cx, cy), radius, True),
    )

def _mk_xform(base_x, base_y, mirror_u=False, mirror_v=False):
    """Return a function that maps (u, v) → (screen_x, screen_y)."""
    su = -1.0 if mirror_u else 1.0
    sv = -1.0 if mirror_v else 1.0
    def _xform(u, v):
        return (base_x + su * u, base_y + sv * v)
    return _xform

def _rect_closed_x(xf, u0, v0, u1, v1):
    """Rectangle with corners at (u0,v0)-(u1,v1) mapped through xf."""
    a = xf(u0, v0); b = xf(u1, v0); c = xf(u1, v1); d = xf(u0, v1)
    return [
        _line(a[0], a[1], b[0], b[1]),
        _line(b[0], b[1], c[0], c[1]),
        _line(c[0], c[1], d[0], d[1]),
        _line(d[0], d[1], a[0], a[1]),
    ]

def _circle_x(xf, cu, cv, radius):
    sc = xf(cu, cv)
    return Base.ModelElement2D(
        _com(),
        Geo.Arc2D(Geo.Point2D(sc[0], sc[1]), radius, True),
    )

def _seg_x(xf, u0, v0, u1, v1):
    a = xf(u0, v0); b = xf(u1, v1)
    return _line(a[0], a[1], b[0], b[1])

def _subtract_interval(intervals, cut_lo, cut_hi):
    """Given [(a, b), ...] sorted or not, remove [cut_lo, cut_hi]."""
    out = []
    for a, b in intervals:
        if cut_hi <= a or cut_lo >= b:
            out.append((a, b))
            continue
        if cut_lo > a:
            out.append((a, cut_lo))
        if cut_hi < b:
            out.append((cut_hi, b))
    return out

def _projection_view(base_x, base_y, params, view_axis,
                     mirror_u=False, mirror_v=False):
    """Build a projection view collapsing `view_axis`.

    Front / back views (view_axis='Y'):
        In-plane (X-facing) couplers omit their outer vertical cap; a circle
        of bar diameter replaces it at the coupler's outer face midpoint.
        Bar top/bottom lines are cut through the coupler region.
    Left / right views (view_axis='X'):
        In-plane (Y-facing) couplers: bar top/bottom lines terminate at
        coupler start; female coupler top/bottom lines terminate at plate
        boundary; plate rectangle drawn separately.
        Collapsed (X-facing) end: bar vertical cap deleted, a circle of bar
        diameter is added at the end position.
    """
    lay = _layout(params)
    r = lay['r']
    x_min, x_max, y_min, y_max = _bar_extent_xy(lay)

    if view_axis == 'Y':
        u_lo, u_hi = x_min, x_max
        u_idx = 0
    elif view_axis == 'X':
        u_lo, u_hi = y_min, y_max
        u_idx = 1
    else:
        return []

    xf = _mk_xform(base_x, base_y, mirror_u, mirror_v)
    ends = [
        (lay['start_outer'], lay['start_outward'], params.coupler_start),
        (lay['end_outer'],   lay['end_outward'],   params.coupler_end),
    ]

    elems = []
    bar_top_bot = [(u_lo, u_hi)]  # intervals for bar top/bottom lines
    skip_cap_lo = False
    skip_cap_hi = False

    mid_u = (u_lo + u_hi) / 2.0

    for outer_xy, outward, kind in ends:
        u_outer = outer_xy[u_idx]
        du = outward[u_idx]
        in_plane = abs(du) > 0.5
        at_lo = (u_outer <= mid_u)

        if in_plane:
            if kind == 'none':
                # Bar end cap remains at u_outer; nothing else to draw here.
                continue

            c_len = params.coupler_body_len(kind)
            c_od  = params.coupler_body_od(kind)
            su = 1.0 if du > 0 else -1.0
            u_inner = u_outer - su * c_len
            u_lo2, u_hi2 = min(u_outer, u_inner), max(u_outer, u_inner)

            is_fem = (kind == 'female')

            if view_axis == 'Y':
                # ----- Front / back: full coupler rectangle over bar rect.
                elems += _rect_closed_x(xf, u_lo2, -c_od/2.0,
                                             u_hi2, +c_od/2.0)
                if is_fem:
                    pt = params.coupler_plate_t
                    pw = params.coupler_plate_w
                    pu_inner = u_outer - su * pt
                    pu_lo = min(u_outer, pu_inner)
                    pu_hi = max(u_outer, pu_inner)
                    elems += _rect_closed_x(xf, pu_lo, -pw/2.0,
                                                 pu_hi, +pw/2.0)

            else:
                # ----- Left / right view.
                # Cut bar top/bottom through the coupler region.
                bar_top_bot = _subtract_interval(bar_top_bot, u_lo2, u_hi2)
                # Bar's own vertical cap at this end sits inside the coupler.
                if at_lo: skip_cap_lo = True
                else:     skip_cap_hi = True

                if is_fem:
                    pt = params.coupler_plate_t
                    pw = params.coupler_plate_w
                    pu_inner = u_outer - su * pt
                    # Coupler top/bottom from inner cap to plate boundary.
                    ct_lo = min(u_inner, pu_inner)
                    ct_hi = max(u_inner, pu_inner)
                    elems.append(_seg_x(xf, ct_lo, -c_od/2.0,
                                            ct_hi, -c_od/2.0))
                    elems.append(_seg_x(xf, ct_lo, +c_od/2.0,
                                            ct_hi, +c_od/2.0))
                    # Inner cap (bar-side vertical of coupler body).
                    elems.append(_seg_x(xf, u_inner, -c_od/2.0,
                                            u_inner, +c_od/2.0))
                    # Plate rectangle (owns its own outer cap).
                    p_lo = min(u_outer, pu_inner)
                    p_hi = max(u_outer, pu_inner)
                    elems += _rect_closed_x(xf, p_lo, -pw/2.0,
                                                 p_hi, +pw/2.0)
                else:
                    # Male: coupler drawn as full closed rectangle.
                    elems += _rect_closed_x(xf, u_lo2, -c_od/2.0,
                                                 u_hi2, +c_od/2.0)
        else:
            # Collapsed end.
            if view_axis == 'Y':
                # Front/back: Y-facing end. Circle of coupler OD (existing).
                if kind != 'none':
                    c_od = params.coupler_body_od(kind)
                    elems.append(_circle_x(xf, u_outer, 0.0, c_od/2.0))
                    if kind == 'female':
                        pw = params.coupler_plate_w
                        elems += _rect_closed_x(xf,
                            u_outer - pw/2.0, -pw/2.0,
                            u_outer + pw/2.0, +pw/2.0)
                # Delete bar's vertical cap here and add a bar-diameter circle.
                if at_lo: skip_cap_lo = True
                else:     skip_cap_hi = True
                elems.append(_circle_x(xf, u_outer, 0.0, r))
            else:
                # Left/right: X-facing end. Delete bar vertical cap and
                # add a bar-diameter circle.
                if at_lo: skip_cap_lo = True
                else:     skip_cap_hi = True
                if kind != 'none':
                    c_od = params.coupler_body_od(kind)
                    elems.append(_circle_x(xf, u_outer, 0.0, c_od/2.0))
                    if kind == 'female':
                        pw = params.coupler_plate_w
                        elems += _rect_closed_x(xf,
                            u_outer - pw/2.0, -pw/2.0,
                            u_outer + pw/2.0, +pw/2.0)
                elems.append(_circle_x(xf, u_outer, 0.0, r))

    # Left/right view + return-leg configuration: the leg-2 termination at
    # y = -L is a bare projection line (no coupler there). Replace its bar
    # vertical cap with a bar-diameter circle.
    if view_axis == 'X' and lay['end_leg'] == 3:
        y_leg2 = -lay['L']
        if y_leg2 <= mid_u: skip_cap_lo = True
        else:               skip_cap_hi = True
        elems.append(_circle_x(xf, y_leg2, 0.0, r))

    # Bar top / bottom segments.
    for a, b in bar_top_bot:
        if b - a > 1e-9:
            elems.append(_seg_x(xf, a, -r, b, -r))
            elems.append(_seg_x(xf, a, +r, b, +r))

    # Bar end caps.
    if not skip_cap_lo:
        elems.append(_seg_x(xf, u_lo, -r, u_lo, +r))
    if not skip_cap_hi:
        elems.append(_seg_x(xf, u_hi, -r, u_hi, +r))

    return elems

def _front_view(base_x, base_y, params):
    """View from +Y toward the object (XZ projection)."""
    return _projection_view(base_x, base_y, params, 'Y')

def _back_view(base_x, base_y, params):
    """View from -Y (front mirrored in X)."""
    return _projection_view(base_x, base_y, params, 'Y', mirror_u=True)

def _left_view(base_x, base_y, params):
    """View from -X (YZ projection), mirrored in screen X."""
    return _projection_view(base_x, base_y, params, 'X', mirror_u=True)

def _right_view(base_x, base_y, params):
    """View from +X (YZ projection)."""
    return _projection_view(base_x, base_y, params, 'X')

def _bottom_view(base_x, base_y, params):
    """Top view mirrored across the Y axis (flips X, keeps Y)."""
    lay = _layout(params)
    r = lay['r']
    Rb = lay['Rb']
    elems = []

    def _T(pt):
        return (-pt[0] + base_x, pt[1] + base_y)

    for key in ('leg1', 'leg2', 'leg3'):
        seg = lay[key]
        if seg is None:
            continue
        elems += _leg_outline(_T(seg[0]), _T(seg[1]), r)

    for key in ('bend1', 'bend2'):
        b = lay[key]
        if b is None:
            continue
        cx = -b['centre'][0] + base_x
        cy =  b['centre'][1] + base_y
        # Mirror across Y axis: angle θ maps to (π - θ), CCW ↔ CW.
        sa_new = math.pi - b['arc_start_angle']
        da_new = -b['arc_delta']
        # After the sign flip the arc starts at (old start + old delta)
        # mirror image, so keep the same "start = new end" convention:
        elems.append(_arc2d(cx, cy, Rb + r, sa_new + da_new, -da_new))
        elems.append(_arc2d(cx, cy, Rb - r, sa_new + da_new, -da_new))

    for kind, outer_xy, outward in (
        (params.coupler_start, lay['start_outer'], lay['start_outward']),
        (params.coupler_end,   lay['end_outer'],   lay['end_outward']),
    ):
        outer = _T(outer_xy)
        outward_m = (-outward[0], outward[1])
        if kind == 'none':
            elems += _end_cap(outer, outward_m, r)
        else:
            c_len = params.coupler_body_len(kind)
            c_od  = params.coupler_body_od(kind)
            elems += _coupler_symbol_2d(
                outer, outward_m, c_od, c_len,
                plate_w=params.coupler_plate_w,
                plate_t=params.coupler_plate_t,
                with_plate=(kind == 'female'),
            )

    return elems

# ---------------------------------------------------------------------------
# View bundler (crosshair marker + content)
# ---------------------------------------------------------------------------

def _view_with_crosshair(view_fn, ox, oy, params):
    """Add crosshair at (ox, oy) — insertion point of the bar (leg 1 free end)."""
    elems = view_fn(ox, oy, params)
    elems += _crosshair(ox, oy, max(2.0 * params.bar_diameter, 20.0))
    return elems

def build_2d(params, offset_x=0.0, offset_y=0.0):
    """Loose-elements mode: lay out all six 2D views side-by-side to the
    right of the 3D solid. Left-to-right order:
        Top | Bottom | Front | Back | Left | Right
    A crosshair is drawn at each view's insertion point (world origin
    for that view)."""
    lay = _layout(params)
    r = lay['r']
    x_min, x_max, y_min, y_max = _bar_extent_xy(lay)
    # Ranges must include ±r for silhouette thickness.
    plan_w = (x_max - x_min) + 4 * r
    side_w = (y_max - y_min) + 4 * r
    end_w  = max(2 * params.coupler_plate_w, 6 * r)  # generous end-view width
    gap    = 2.5 * max(abs(params.length), abs(params.hook), abs(params.return_))

    # (width, view function)
    views = [
        (plan_w, _top_view),
        (plan_w, _bottom_view),
        (plan_w, _front_view),   # front collapses Y — width driven by X extent
        (plan_w, _back_view),
        (side_w, _left_view),
        (side_w, _right_view),
    ]

    elems = []
    cursor_x = offset_x
    # Shift each view's origin so its silhouette sits to the right of the
    # previous view, with the insertion crosshair at (cursor_x, offset_y).
    for w, fn in views:
        # Position: shift right so the leftmost visible feature lies at cursor_x.
        # For simplicity, place the insertion crosshair at the left edge of
        # the reserved slot for that view.
        elems += _view_with_crosshair(fn, cursor_x, offset_y, params)
        cursor_x += w + gap
    return elems

def _view_raw(view_fn, ox, oy, params):
    elems = _view_with_crosshair(view_fn, ox, oy, params)
    tagged = []
    for elem in elems:
        is_cross = False
        try:
            cp = elem.CommonProperties
            is_cross = (cp.Pen == PEN_YELLOW or cp.Color == PEN_YELLOW)
        except AttributeError:
            pass
        tagged.append((is_cross, elem))
    return tagged


# ===========================================================================
# Section 4 — Fixture Builder
# ===========================================================================

def _make_3d_slide(elements_3d):
    slide_prop = Precast.FixtureSlideProperties()
    slide_prop.ViewType        = Precast.FixtureSlideViewType.e3D_VIEW
    slide_prop.VisibilityGeo3D = True
    slide_prop.VisibilityGeo2D = False
    return Precast.FixtureSlideElement(slide_prop, elements_3d)

def _make_2d_slide(view_fn, ox, oy, params,
                   crosshair_ox, crosshair_oy, view_type):
    dx = -crosshair_ox
    dy = -crosshair_oy

    matrix = Geo.Matrix3D()
    matrix.SetTranslation(Geo.Vector3D(dx, dy, 0))

    tagged = _view_raw(view_fn, ox, oy, params)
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
    ox = 0.0
    oy = 0.0
    chx, chy = 0.0, 0.0   # crosshair sits at the insertion point (leg 1 free end)

    view_builders = [
        _top_view,
        _left_view,
        _right_view,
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
    for builder, vt in zip(view_builders, view_types):
        slides.append(_make_2d_slide(builder, ox, oy, params, chx, chy, vt))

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

    fixture_placement = Precast.FixturePlacementElement(
        com_prop, place_props, fixture_element,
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
    return float(version) >= 29.0

def create_preview(build_ele, doc):
    return create_element(build_ele, doc)

def create_element(build_ele, doc):
    params = Parameters.from_build_ele(build_ele)

    errors = params.validate()
    if errors:
        msg = "Dowel Bar Coupler — invalid parameters:\n\n" + \
              "\n".join(f"  \u2022 {e}" for e in errors)
        Utility.ShowMessageBox(msg, Utility.MB_OK)
        return [], []

    elements_3d = build_3d(params)

    if params.output_mode == 1:
        return build_fixture(params, elements_3d), []

    elements_2d = build_2d(params,
                           offset_x=abs(params.length) * 2.5,
                           offset_y=0)
    return elements_3d + elements_2d, []
