"""Round Hatch PythonPart (Allplan 2027).

Precast circular hatch with optional stem and lip, any number of round /
square blockouts, top/bottom mat, radial and circumferential bars, opening
trimmer bars, 3 or 4 lifters centered on the center of gravity, per-opening
fixtures and an optional CoG fixture.

Contract: ordinary PythonPart (create_element + framework placement click).
Solid and reinforcement live in one PythonPartUtil view; all fixtures are
linked library elements added outside the view.

Units: lengths mm, palette angles degrees. Defaults are US sizes in mm.
Modeling aid only - not structural or lifting design approval.
"""

import math
from dataclasses import dataclass, field

try:  # Allplan runtime
    import NemAll_Python_Geometry as Geo                # type: ignore
    import NemAll_Python_BasisElements as Basis         # type: ignore
    import NemAll_Python_BaseElements as BaseEle        # type: ignore
    import NemAll_Python_Reinforcement as Reinf         # type: ignore
    import NemAll_Python_Utility as Utility             # type: ignore
    from PythonPartUtil import PythonPartUtil           # type: ignore
    from CreateElementResult import CreateElementResult # type: ignore
    from BuildingElementAttributeList import BuildingElementAttributeList  # type: ignore
    from FileNameService import FileNameService           # type: ignore
    # Same shape builders the US Toolbox Manhole uses for rings and wall mesh.
    import StdReinfShapeBuilder.ProfileReinfShapeBuilder as ProfileShapeBuilder  # type: ignore
    import StdReinfShapeBuilder.MeshPlacementBuilder as MeshPlacementBuilder    # type: ignore
    from StdReinfShapeBuilder.ReinforcementShapeProperties import ReinforcementShapeProperties  # type: ignore
    IN_ALLPLAN = True
except ImportError:  # pure-math tests outside Allplan
    IN_ALLPLAN = False

INCH = 25.4
MIN_BAR_LEN = 6 * INCH
RING_SEGMENTS = 36  # bar ring profile points per 360 deg (Manhole uses 36)
MESH_SEGMENTS = 18  # mesh ring profile points per 360 deg (Manhole uses 18)
CONCRETE_DENSITY = 2402.77  # kg/m3 (150 pcf)
STEEL_DENSITY = 7850.0      # kg/m3

# User attribute IDs for quantities; None = not written (IDs pending user)
ATTR_IDS = {"volume": None, "weight": None, "rebar_weight": None,
            "cog_x": None, "cog_y": None, "cog_z": None}


# ===========================================================================
# 1. Parameters
# ===========================================================================

def _v(build_ele, name, default=0.0):
    p = getattr(build_ele, name, None)
    return default if p is None else p.value


def _b(build_ele, name, default=0):
    return int(_v(build_ele, name, default)) != 0


def _lst(build_ele, name, n, default):
    val = _v(build_ele, name, None)
    if val is None:
        return [default] * n
    val = list(val) if isinstance(val, (list, tuple)) else [val]
    return (val + [default] * n)[:n]


@dataclass
class Blockout:
    shape: str = "Round"      # "Round" | "Square"
    x: float = 0.0
    y: float = 0.0
    dia: float = 12 * INCH
    width: float = 12 * INCH
    length: float = 12 * INCH
    rot: float = 0.0          # deg, about Z (square only)
    reinf_on: bool = False
    reinf_type: str = "Diagonal"   # "Diagonal" | "Aligned"
    reinf_dia: float = 12.7
    reinf_proj: float = 2 * INCH   # projection past the perpendicular bar
    reinf_count: int = 1
    reinf_layer: str = "Bottom"    # Top | Bottom | Both
    fix_on: bool = False
    fix_file: str = ""
    fix_face: str = "Top"
    fix_rot_z: float = 0.0
    fix_rot_y: float = 0.0


@dataclass
class Params:
    output_mode: int = 0  # 0 PythonPart, 1 independent 3D elements
    diameter: float = 48 * INCH
    thickness: float = 6 * INCH
    hatch_rot: float = 0.0
    stem_on: bool = False
    stem_height: float = 8 * INCH
    stem_thk: float = 4 * INCH
    stem_offset: float = 0.0
    lip_on: bool = False
    lip_pos: int = 0              # 0 flush with outer face of stem, 1 flush with inside face
    lip_depth: float = 2 * INCH
    lip_length: float = 2 * INCH
    lip_slope: float = 0.0        # horizontal distance of the sloped free face
    min_edge: float = 2 * INCH
    blockouts: list = field(default_factory=list)
    # reinforcement
    steel_grade: int = -1
    concrete_grade: int = -1
    edge_cover: float = 1.5 * INCH
    opening_cover: float = 1.5 * INCH
    top_on: bool = False
    bot_on: bool = False
    top_dia: float = 12.7
    bot_dia: float = 12.7
    top_spacing: float = 6 * INCH
    bot_spacing: float = 6 * INCH
    top_cover: float = 1.5 * INCH
    bot_cover: float = 1.5 * INCH
    mat_angle: float = 0.0
    radial_on: bool = False
    radial_count: int = 6
    radial_dia: float = 12.7
    radial_layer: str = "Bottom"
    radial_inner_r: float = 4 * INCH
    radial_rot: float = 0.0
    radial_hook: bool = False
    radial_hook_len: float = 6 * INCH
    radial_hook_cover: float = 1.5 * INCH
    circ_on: bool = False
    circ_slab_count: int = 2
    circ_slab_spacing: float = 4 * INCH
    circ_dia: float = 12.7
    circ_layer: str = "Bottom"
    circ_stem_on: bool = False
    circ_stem_count: int = 2
    circ_stem_cover: float = 1.5 * INCH
    stem_bar_dia: float = 12.7
    stem_bar_type: str = "Rings"
    stem_mesh_type: str = "-1"
    stem_mesh_group: int = -1
    stem_bar_lap: float = 24 * INCH
    circ_lap: float = 24 * INCH
    # lifters / fixtures
    lifter_on: bool = True
    lifter_count: int = 3
    lifter_radius: float = 16 * INCH  # legacy saved parameter
    lifter_face: str = "Top slab"
    lifter_edge_distance: float = 8 * INCH
    lifter_wall_distance: float = 4 * INCH
    lifter_pattern_rot: float = 0.0
    lifter_orient: float = 0.0
    lifter_radial: bool = True
    lifter_file: str = ""
    cog_fix_on: bool = False
    cog_fix_file: str = ""
    cog_include_steel: bool = False

    @classmethod
    def from_build_ele(cls, be) -> "Params":
        p = cls()
        for name, attr in [
            ("Diameter", "diameter"), ("Thickness", "thickness"),
            ("HatchRotation", "hatch_rot"), ("StemHeight", "stem_height"),
            ("StemThickness", "stem_thk"), ("StemOffset", "stem_offset"),
            ("LipDepth", "lip_depth"), ("LipLength", "lip_length"),
            ("LipSlope", "lip_slope"), ("MinEdge", "min_edge"),
            ("EdgeCover", "edge_cover"), ("OpeningCover", "opening_cover"),
            ("TopBarSize", "top_dia"), ("BotBarSize", "bot_dia"),
            ("TopSpacing", "top_spacing"), ("BotSpacing", "bot_spacing"),
            ("TopCover", "top_cover"), ("BotCover", "bot_cover"),
            ("MatAngle", "mat_angle"), ("RadialBarSize", "radial_dia"),
            ("RadialInnerRadius", "radial_inner_r"), ("RadialRotation", "radial_rot"),
            ("RadialHookLength", "radial_hook_len"),
            ("RadialHookEdgeCover", "radial_hook_cover"),
            ("CircSlabSpacing", "circ_slab_spacing"), ("CircBarSize", "circ_dia"),
            ("CircStemCover", "circ_stem_cover"), ("CircLap", "circ_lap"),
            ("StemBarSize", "stem_bar_dia"), ("StemBarLap", "stem_bar_lap"),
            ("LifterEdgeDistance", "lifter_edge_distance"),
            ("LifterWallDistance", "lifter_wall_distance"),
            ("LifterRadius", "lifter_radius"),
            ("LifterPatternRotation", "lifter_pattern_rot"),
            ("LifterOrientation", "lifter_orient"),
        ]:
            setattr(p, attr, float(_v(be, name, getattr(p, attr))))
        for name, attr in [
            ("StemOn", "stem_on"), ("LipOn", "lip_on"), ("TopMatOn", "top_on"),
            ("BotMatOn", "bot_on"), ("RadialOn", "radial_on"),
            ("RadialHookIntoStem", "radial_hook"), ("CircOn", "circ_on"),
            ("CircStemOn", "circ_stem_on"), ("LiftersOn", "lifter_on"),
            ("LifterOrientRadial", "lifter_radial"),
            ("CoGFixtureOn", "cog_fix_on"), ("CoGIncludeSteel", "cog_include_steel"),
        ]:
            setattr(p, attr, _b(be, name, int(getattr(p, attr))))
        for name, attr in [
            ("OutputMode", "output_mode"),
            ("LipPosition", "lip_pos"), ("RadialCount", "radial_count"),
            ("CircSlabCount", "circ_slab_count"), ("CircStemCount", "circ_stem_count"),
            ("LifterCount", "lifter_count"), ("SteelGrade", "steel_grade"),
            ("ConcreteGrade", "concrete_grade"), ("StemMeshGroup", "stem_mesh_group"),
        ]:
            setattr(p, attr, int(_v(be, name, getattr(p, attr))))
        for name, attr in [("RadialLayer", "radial_layer"), ("CircLayer", "circ_layer"),
                           ("LifterFile", "lifter_file"), ("CoGFixtureFile", "cog_fix_file"),
                           ("StemBarType", "stem_bar_type"), ("StemMeshType", "stem_mesh_type"),
                           ("LifterFace", "lifter_face")]:
            setattr(p, attr, str(_v(be, name, getattr(p, attr))))

        n = max(0, int(_v(be, "BlockoutCount", 0)))
        d = Blockout()
        cols = {
            "shape": _lst(be, "BoShape", n, d.shape), "x": _lst(be, "BoX", n, 0.0),
            "y": _lst(be, "BoY", n, 0.0), "dia": _lst(be, "BoDiameter", n, d.dia),
            "width": _lst(be, "BoWidth", n, d.width), "length": _lst(be, "BoLength", n, d.length),
            "rot": _lst(be, "BoRotation", n, 0.0),
            "reinf_on": _lst(be, "BoReinfOn", n, 0), "reinf_type": _lst(be, "BoReinfType", n, d.reinf_type),
            "reinf_dia": _lst(be, "BoReinfBarSize", n, d.reinf_dia),
            "reinf_proj": _lst(be, "BoReinfProjection", n, d.reinf_proj),
            "reinf_count": _lst(be, "BoReinfCount", n, 1),
            "reinf_layer": _lst(be, "BoReinfLayer", n, d.reinf_layer),
            "fix_on": _lst(be, "BoFixtureOn", n, 0), "fix_file": _lst(be, "BoFixtureFile", n, ""),
            "fix_face": _lst(be, "BoFixtureFace", n, "Top"),
            "fix_rot_z": _lst(be, "BoFixtureRotZ", n, 0.0), "fix_rot_y": _lst(be, "BoFixtureRotY", n, 0.0),
        }
        for i in range(n):
            b = Blockout(**{k: v[i] for k, v in cols.items()})
            b.reinf_on = int(b.reinf_on) != 0
            b.fix_on = int(b.fix_on) != 0
            b.reinf_count = int(b.reinf_count)
            p.blockouts.append(b)
        return p

    # derived radii -------------------------------------------------------
    @property
    def R(self):
        return self.diameter / 2.0

    @property
    def stem_ro(self):
        return self.R - self.stem_offset

    @property
    def stem_ri(self):
        return self.stem_ro - self.stem_thk

    @property
    def clear_r(self):
        """Radius of the zone where openings may sit (concrete face)."""
        if self.stem_on:
            return self.stem_ri
        if self.lip_on:
            return self.R - self.lip_length - self.lip_slope
        return self.R

    def validate(self):
        errors = []
        if self.diameter <= 0 or self.thickness <= 0:
            errors.append("Diameter and thickness must be greater than zero.")
        if self.stem_on:
            if self.stem_height <= 0 or self.stem_thk <= 0:
                errors.append("Stem height and thickness must be greater than zero.")
            if self.stem_offset < 0 or self.stem_ri <= 0:
                errors.append("Stem offset plus stem thickness must be less than the radius.")
        if self.lip_on:
            if self.lip_depth <= 0 or self.lip_length <= 0:
                errors.append("Lip depth and length must be greater than zero.")
            if self.lip_slope < 0:
                errors.append("Lip slope distance cannot be negative.")
            if not self.stem_on and self.lip_length + self.lip_slope >= self.R:
                errors.append("Lip length plus slope distance exceeds the slab radius.")
            if self.stem_on and self.lip_length + self.lip_slope > self.stem_thk:
                errors.append("Lip length plus slope distance exceeds the stem thickness.")
        if self.lifter_count not in (3, 4):
            errors.append("Lifter count must be 3 or 4.")
        if self.radial_on and self.radial_hook and self.stem_on:
            if self.radial_hook_cover < 0 or self.radial_hook_cover + self.radial_dia > self.stem_thk:
                errors.append("Hook edge cover plus bar diameter must fit within the wall thickness.")
        if self.circ_stem_on and self.stem_on:
            if self.circ_stem_cover < 0:
                errors.append("Wall reinforcement cover cannot be negative.")
            if self.stem_bar_type == "Rings":
                if 2 * self.circ_stem_cover + self.stem_bar_dia > min(self.stem_thk, self.stem_height):
                    errors.append("Wall dimensions must fit the ring size and its cover.")
        if self.lifter_on:
            if self.lifter_face in ("Inside wall", "Outside wall"):
                if not self.stem_on:
                    errors.append("Wall lifters require a wall.")
                elif not 0 <= self.lifter_wall_distance <= self.stem_height:
                    errors.append("Wall lifter distance must be within the wall height.")
            elif not 0 <= self.lifter_edge_distance < self.R:
                errors.append("Slab lifter distance must be nonnegative and less than the slab radius.")
        return errors


# ===========================================================================
# 2. Pure math (plan geometry, CoG, clipping) - callable without Allplan
# ===========================================================================

def rot2(x, y, deg):
    a = math.radians(deg)
    c, s = math.cos(a), math.sin(a)
    return x * c - y * s, x * s + y * c


def blockout_world(p: Params, b: Blockout):
    """Blockout center and rotation in the hatch frame (incl. hatch rotation)."""
    x, y = rot2(b.x, b.y, p.hatch_rot)
    return x, y, b.rot + p.hatch_rot


def blockout_area(b: Blockout):
    return math.pi * b.dia ** 2 / 4 if b.shape == "Round" else b.width * b.length


def blockout_bound_r(b: Blockout):
    return b.dia / 2 if b.shape == "Round" else math.hypot(b.width, b.length) / 2


def blockout_corners(p, b, grow=0.0):
    cx, cy, r = blockout_world(p, b)
    hw, hl = b.width / 2 + grow, b.length / 2 + grow
    out = []
    for u, v in [(-hw, -hl), (hw, -hl), (hw, hl), (-hw, hl)]:
        dx, dy = rot2(u, v, r)
        out.append((cx + dx, cy + dy))
    return out


def _polys_overlap(a, b):
    """Separating-axis test for two convex polygons."""
    for poly in (a, b):
        for i in range(len(poly)):
            x1, y1 = poly[i]
            x2, y2 = poly[(i + 1) % len(poly)]
            nx, ny = y1 - y2, x2 - x1
            pa = [nx * x + ny * y for x, y in a]
            pb = [nx * x + ny * y for x, y in b]
            if max(pa) < min(pb) or max(pb) < min(pa):
                return False
    return True


def _circle_poly(cx, cy, r, n=48):
    return [(cx + r * math.cos(2 * math.pi * i / n), cy + r * math.sin(2 * math.pi * i / n))
            for i in range(n)]


def blockout_poly(p, b, grow=0.0):
    if b.shape == "Round":
        cx, cy, _ = blockout_world(p, b)
        return _circle_poly(cx, cy, b.dia / 2 + grow)
    return blockout_corners(p, b, grow)


def in_allowed_zone(p: Params, pts):
    """Inside the clear zone, or fully in the slab overhang outside an offset stem."""
    radii = [math.hypot(x, y) for x, y in pts]
    if max(radii) <= p.clear_r - p.min_edge:
        return True
    return (p.stem_on and p.stem_offset > 0 and min(radii) >= p.stem_ro + p.min_edge
            and max(radii) <= p.R - p.min_edge)


def check_blockouts(p: Params):
    """Return (valid_list, warnings). Invalid openings are not cut."""
    valid, warns = [], []
    for i, b in enumerate(p.blockouts, 1):
        size_ok = b.dia > 0 if b.shape == "Round" else (b.width > 0 and b.length > 0)
        if not size_ok:
            warns.append(f"Opening {i}: size must be greater than zero - skipped.")
            continue
        if not in_allowed_zone(p, blockout_poly(p, b)):
            warns.append(f"Opening {i}: outside clear zone / min edge distance - placed anyway.")
        grown = blockout_poly(p, b, p.min_edge / 2)
        hit = next((j for j, o in valid if _polys_overlap(grown, blockout_poly(p, o, p.min_edge / 2))), None)
        if hit is not None:
            warns.append(f"Opening {i}: overlaps opening {hit} - placed anyway.")
        valid.append((i, b))
    return valid, warns


def _profile_moments(poly):
    """Revolve polygon (r, z) about Z. Returns (volume, z_centroid*volume)."""
    a_r = a_rz = 0.0
    n = len(poly)
    for i in range(n):
        r1, z1 = poly[i]
        r2, z2 = poly[(i + 1) % n]
        cr = r1 * z2 - r2 * z1
        a_r += (r1 + r2) * cr / 6.0
        a_rz += cr * (r1 * (2 * z1 + z2) + r2 * (z1 + 2 * z2)) / 24.0
    vol = 2 * math.pi * a_r
    return abs(vol), 2 * math.pi * a_rz * (1 if vol >= 0 else -1)


def profiles(p: Params):
    """Closed (r, z) polygons, top of slab at z = 0."""
    t = p.thickness
    out = [[(0, 0), (0, -t), (p.R, -t), (p.R, 0)]]
    if p.stem_on:
        zb = -t - p.stem_height
        out.append([(p.stem_ri, -t), (p.stem_ri, zb), (p.stem_ro, zb), (p.stem_ro, -t)])
    if p.lip_on and not p.stem_on:
        # No stem: lip hangs below the slab, flush with the outer slab edge.
        d, L, k = p.lip_depth, p.lip_length, p.lip_slope
        out.append([(p.R - L, -t - d), (p.R, -t - d), (p.R, -t), (p.R - L - k, -t)])
    if p.lip_on and p.stem_on:
        # Lip hangs below the bottom end of the stem, flush with the inside
        # (lip_pos 1) or outside (lip_pos 0) face. Its free face is sloped:
        # width at the stem = length + slope, width at the bottom = length.
        d, L, k = p.lip_depth, p.lip_length, p.lip_slope
        zb = -t - p.stem_height
        if p.lip_pos == 1:
            ri = p.stem_ri
            out.append([(ri, zb - d), (ri + L, zb - d), (ri + L + k, zb), (ri, zb)])
        else:
            ro = p.stem_ro
            out.append([(ro - L, zb - d), (ro, zb - d), (ro, zb), (ro - L - k, zb)])
    return out


def center_of_gravity(p: Params, valid_blockouts):
    """Returns (volume_mm3, (x, y, z)) of the concrete in the hatch frame."""
    vol = mz = mx = my = 0.0
    for poly in profiles(p):
        v, m = _profile_moments(poly)
        vol += v
        mz += m
    t = p.thickness
    for _, b in valid_blockouts:
        cx, cy, _ = blockout_world(p, b)
        v = blockout_area(b) * t
        vol -= v
        mx -= v * cx
        my -= v * cy
        mz -= v * (-t / 2)
    return vol, (mx / vol, my / vol, mz / vol)


def clip_line_circle(p1, p2, r):
    (x1, y1), (x2, y2) = p1, p2
    dx, dy = x2 - x1, y2 - y1
    a = dx * dx + dy * dy
    b = 2 * (x1 * dx + y1 * dy)
    c = x1 * x1 + y1 * y1 - r * r
    disc = b * b - 4 * a * c
    if a == 0 or disc <= 0:
        return None
    s = math.sqrt(disc)
    t0, t1 = max(0.0, (-b - s) / (2 * a)), min(1.0, (-b + s) / (2 * a))
    return (t0, t1) if t1 > t0 else None


def _interval_in_blockout(p, b, p1, p2, cover):
    """Parameter interval [t0, t1] of segment p1-p2 inside grown blockout."""
    cx, cy, rot = blockout_world(p, b)
    if b.shape == "Round":
        iv = clip_line_circle((p1[0] - cx, p1[1] - cy), (p2[0] - cx, p2[1] - cy), b.dia / 2 + cover)
        return iv
    # Liang-Barsky in rectangle frame
    u1, v1 = rot2(p1[0] - cx, p1[1] - cy, -rot)
    u2, v2 = rot2(p2[0] - cx, p2[1] - cy, -rot)
    hw, hl = b.width / 2 + cover, b.length / 2 + cover
    t0, t1 = 0.0, 1.0
    for pk, qk in [(-(u2 - u1), u1 + hw), (u2 - u1, hw - u1),
                   (-(v2 - v1), v1 + hl), (v2 - v1, hl - v1)]:
        if abs(pk) < 1e-12:
            if qk < 0:
                return None
        else:
            r = qk / pk
            if pk < 0:
                t0 = max(t0, r)
            else:
                t1 = min(t1, r)
    return (t0, t1) if t1 > t0 else None


def trim_segment(p, p1, p2, r_edge, valid_blockouts, cover):
    """Clip p1-p2 to the circle r_edge and cut out openings (straight cut)."""
    iv = clip_line_circle(p1, p2, r_edge)
    if iv is None:
        return []
    pieces = [iv]
    for _, b in valid_blockouts:
        cut = _interval_in_blockout(p, b, p1, p2, cover)
        if cut is None:
            continue
        nxt = []
        for a, c in pieces:
            if cut[1] <= a or cut[0] >= c:
                nxt.append((a, c))
                continue
            if cut[0] > a:
                nxt.append((a, cut[0]))
            if cut[1] < c:
                nxt.append((cut[1], c))
        pieces = nxt
    L = math.hypot(p2[0] - p1[0], p2[1] - p1[1])
    out = []
    for a, c in pieces:
        if (c - a) * L >= MIN_BAR_LEN:
            out.append(((p1[0] + a * (p2[0] - p1[0]), p1[1] + a * (p2[1] - p1[1])),
                        (p1[0] + c * (p2[0] - p1[0]), p1[1] + c * (p2[1] - p1[1]))))
    return out


def mat_segments(p, valid, spacing, angle_deg, r_edge):
    segs = []
    n = int(r_edge // spacing)
    for k in range(-n, n + 1):
        off = k * spacing
        a, b = rot2(-r_edge - 1, off, angle_deg), rot2(r_edge + 1, off, angle_deg)
        segs += trim_segment(p, a, b, r_edge, valid, p.opening_cover)
    return segs


def radial_segments(p, valid, r_out):
    """Radial bars from r_out inward; stop at the first opening."""
    out = []
    for i in range(p.radial_count):
        ang = p.hatch_rot + p.radial_rot + 360.0 * i / p.radial_count
        outer = rot2(r_out, 0, ang)
        inner = rot2(p.radial_inner_r, 0, ang)
        t_stop = 1.0
        for _, b in valid:
            iv = _interval_in_blockout(p, b, outer, inner, p.opening_cover)
            if iv:
                t_stop = min(t_stop, iv[0])
        L = (r_out - p.radial_inner_r) * t_stop
        if L >= MIN_BAR_LEN:
            out.append((outer, (outer[0] + t_stop * (inner[0] - outer[0]),
                                outer[1] + t_stop * (inner[1] - outer[1]))))
    return out


def opening_bar_lines(p, b):
    """Trimmer bar center lines (plan) for one opening.

    Bars form a closed square around the opening; each bar runs to the
    centerline of the perpendicular bar it crosses and projects past it by
    reinf_proj. Additional bars per side are spaced at 2 x bar diameter.
    """
    cx, cy, rot = blockout_world(p, b)
    c, proj, n, d = p.opening_cover, b.reinf_proj, max(1, b.reinf_count), b.reinf_dia
    lines = []
    if b.shape == "Round" or b.reinf_type == "Diagonal":
        r0 = (b.dia / 2 if b.shape == "Round" else math.hypot(b.width, b.length) / 2) + c + d / 2
        r_last = r0 + (n - 1) * 2 * d
        half = r_last + proj
        for q in range(4):
            a = rot + 45 + 90 * q
            for k in range(n):
                off = r0 + k * 2 * d
                mx, my = rot2(off, 0, a)
                ux, uy = rot2(0, half, a)
                lines.append(((cx + mx - ux, cy + my - uy), (cx + mx + ux, cy + my + uy)))
    else:  # aligned with the opening edges
        ox = b.width / 2 + c + d / 2 + (n - 1) * 2 * d    # outermost bar off the X faces
        oy = b.length / 2 + c + d / 2 + (n - 1) * 2 * d
        for off_base, half_dim, along in [(b.length / 2, ox, 0), (b.width / 2, oy, 90),
                                          (b.length / 2, ox, 180), (b.width / 2, oy, 270)]:
            half = half_dim + proj
            for k in range(n):
                off = off_base + c + d / 2 + k * 2 * d
                mx, my = rot2(0, -off, rot + along)
                ux, uy = rot2(half, 0, rot + along)
                lines.append(((cx + mx - ux, cy + my - uy), (cx + mx + ux, cy + my + uy)))
    return lines


def _ray_to_circle(cx, cy, angle, radius):
    """Intersect a CoG-origin ray with a concentric concrete face/offset circle."""
    ux, uy = rot2(1.0, 0.0, angle)
    dot = cx * ux + cy * uy
    disc = dot * dot + radius * radius - cx * cx - cy * cy
    if radius <= 0 or disc < 0:
        return None
    distance = -dot + math.sqrt(disc)
    if distance < 0:
        return None
    return cx + distance * ux, cy + distance * uy


def lifter_positions(p, cog):
    """XY points and pattern angles; exact distance to slab edge or wall face.

    Angular rays originate at CoG. On an eccentric hatch the distances along
    the rays vary so insertion points stay on the selected concrete face.
    """
    out = []
    wall = p.lifter_face in ("Inside wall", "Outside wall")
    if wall and not p.stem_on:
        return out
    radius = (p.stem_ri if p.lifter_face == "Inside wall" else p.stem_ro) if wall else p.R - p.lifter_edge_distance
    for i in range(p.lifter_count):
        a = p.hatch_rot + p.lifter_pattern_rot + 360.0 * i / p.lifter_count
        xy = _ray_to_circle(cog[0], cog[1], a, radius)
        if xy is not None:
            out.append((*xy, a))
    return out


def lifter_transform(p, x, y, a):
    """Insertion point and Z/Y/local-Z rotations; local +Z is the face normal."""
    if p.lifter_face in ("Inside wall", "Outside wall"):
        azimuth = math.degrees(math.atan2(y, x))
        tilt = -90.0 if p.lifter_face == "Inside wall" else 90.0
        twist = p.lifter_orient + (0.0 if p.lifter_radial else p.hatch_rot - azimuth)
        return x, y, -p.thickness - p.lifter_wall_distance, azimuth, tilt, twist
    rz = p.lifter_orient + (a if p.lifter_radial else p.hatch_rot)
    bottom = p.lifter_face == "Bottom slab"
    return x, y, -p.thickness if bottom else 0.0, rz, 180.0 if bottom else 0.0, 0.0


def lifter_warnings(p, valid, lifters):
    w = []
    if len(lifters) != p.lifter_count:
        w.append("Lifter pattern cannot reach every selected face from the center of gravity.")
    wall = p.lifter_face in ("Inside wall", "Outside wall")
    for i, (x, y, _) in enumerate(lifters, 1):
        if not wall and not in_allowed_zone(p, [(x, y)]):
            w.append(f"Lifter {i}: too close to the edge.")
        for j, b in ([] if wall else valid):
            bx, by, _ = blockout_world(p, b)
            if math.hypot(x - bx, y - by) < blockout_bound_r(b) + p.min_edge:
                w.append(f"Lifter {i}: conflicts with opening {j}.")
    return w


# ===========================================================================
# 3. Allplan geometry
# ===========================================================================

def _revolve(poly):
    pts = [Geo.Point3D(r, 0, z) for r, z in poly] + [Geo.Point3D(poly[0][0], 0, poly[0][1])]
    axis = Geo.Axis3D(Geo.Point3D(0, 0, 0), Geo.Vector3D(0, 0, 1))
    err, brep = Geo.CreateRevolvedBRep3D([Geo.Polyline3D(pts)], axis,
                                         Geo.Angle(2 * math.pi), True, 0)
    if err != Geo.eOK:
        raise RuntimeError(f"CreateRevolvedBRep3D failed: {err}")
    return brep


def _prism(poly2d, z_bot, z_top):
    pts = [Geo.Point3D(x, y, z_bot) for x, y in poly2d]
    pts.append(pts[0])
    cx = sum(x for x, _ in poly2d) / len(poly2d)
    cy = sum(y for _, y in poly2d) / len(poly2d)
    path = Geo.Line3D(Geo.Point3D(cx, cy, z_bot), Geo.Point3D(cx, cy, z_top))
    err, brep = Geo.CreateSweptBRep3D([Geo.Polygon3D(pts)], path, True,
                                      Geo.SweepRotationType.Unlocked)
    if err != Geo.eOK:
        raise RuntimeError(f"CreateSweptBRep3D failed: {err}")
    return brep


def _cylinder(cx, cy, r, z_bot, z_top):
    pl = Geo.AxisPlacement3D(Geo.Point3D(cx, cy, z_bot), Geo.Vector3D(1, 0, 0), Geo.Vector3D(0, 0, 1))
    return Geo.BRep3D.CreateCylinder(pl, r, z_top - z_bot)


def build_solid(p, valid):
    parts = [_revolve(poly) for poly in profiles(p)]
    solid = parts[0]
    for part in parts[1:]:
        err, solid = Geo.MakeUnion(solid, part)
        if err != Geo.eOK:
            raise RuntimeError(f"MakeUnion failed: {err}")
    t = p.thickness
    for _, b in valid:
        if b.shape == "Round":
            cx, cy, _ = blockout_world(p, b)
            cutter = _cylinder(cx, cy, b.dia / 2, -t - 1, 1)
        else:
            cutter = _prism(blockout_corners(p, b), -t - 1, 1)
        err, solid = Geo.MakeSubtraction(solid, cutter)
        if err != Geo.eOK:
            raise RuntimeError(f"MakeSubtraction failed: {err}")
    return Basis.ModelElement3D(BaseEle.CommonProperties(), solid)


# ===========================================================================
# 4. Reinforcement
# ===========================================================================

def bending_roller_factor(dia, steel_grade):
    try:
        return float(Reinf.BendingRollerService.GetBendingRollerFactor(dia, steel_grade, 0, False)) or 4.0
    except Exception:  # outside Allplan or norm lookup unavailable
        return 4.0


def bending_rollers(point_count, dia, steel_grade):
    """One roller factor per shape point (appended, as the Manhole does)."""
    factor = bending_roller_factor(dia, steel_grade)
    try:
        vec = Utility.VecDoubleList()
    except Exception:
        vec = []
    for _ in range(point_count):
        vec.append(factor)
    return vec


def clean_points(pts, tol=0.5):
    """Drop repeated and collinear interior points; Allplan rejects zero-length legs."""
    out = []
    for q in pts:
        if out and math.dist(out[-1], q) < tol:
            continue
        out.append(tuple(q))
    k = 1
    while k < len(out) - 1:
        a, b, c = out[k - 1], out[k], out[k + 1]
        u = [b[i] - a[i] for i in range(3)]
        v = [c[i] - b[i] for i in range(3)]
        cross = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
        dot = sum(u[i] * v[i] for i in range(3))
        if math.hypot(*cross) < 1e-6 * math.hypot(*u) * math.hypot(*v) and dot > 0:
            out.pop(k)
        else:
            k += 1
    return out


def next_position_number(doc):
    """Continue the drawing's position numbers instead of reusing 1, 2, 3..."""
    try:
        return int(Reinf.ReinforcementUtil.GetNextBarPositionNumber(doc)) or 1
    except Exception:
        return 1


def ring_profile_points(r, lap, segments=RING_SEGMENTS):
    """Ring centerline at z=0: full circle plus lap, like the Manhole ring profile."""
    step = 2 * math.pi / segments
    pts = [(r * math.cos(step * k), r * math.sin(step * k), 0.0) for k in range(segments)]
    pts.append(pts[0])  # exact closure, as the Manhole profile does
    extra = lap / r if r > 0 else 0.0
    k = 1
    while extra > 1e-9 and step * k < extra - 1e-9:
        pts.append((r * math.cos(step * k), r * math.sin(step * k), 0.0))
        k += 1
    if extra > 1e-9:
        pts.append((r * math.cos(extra), r * math.sin(extra), 0.0))
    return pts


def _polyline(pts):
    poly = Geo.Polyline3D()
    for q in pts:
        poly += Geo.Point3D(*q)
    return poly


class _Bars:
    def __init__(self, p, doc=None):
        self.p = p
        self.pos = next_position_number(doc)
        self.items = []
        self.mass = 0.0  # kg
        self.warnings = []

    def _place(self, shape, move_z=0.0):
        placement = Reinf.BarPlacement(self.pos, 1, Geo.Vector3D(), Geo.Point3D(),
                                       Geo.Point3D(), shape)
        if move_z:
            placement.Move(Geo.Vector3D(0, 0, move_z))
        self.items.append(placement)
        self.pos += 1

    def add(self, pts3d, dia):
        pts3d = clean_points(pts3d)
        if len(pts3d) < 2:
            return
        # Manhole form: one roller per point and Freeform type for every
        # straight or bent bar (it avoids LongitudinalBar for slab bars).
        shape = Reinf.BendingShape(_polyline(pts3d), bending_rollers(len(pts3d), dia, self.p.steel_grade),
                                   dia, self.p.steel_grade, self.p.concrete_grade,
                                   Reinf.BendingShapeType.Freeform)
        if not shape.IsValid():
            self.warnings.append(f"Bar {self.pos}: invalid bending shape - not placed.")
            return
        self._place(shape)
        length = sum(math.dist(pts3d[i], pts3d[i + 1]) for i in range(len(pts3d) - 1))
        self.mass += math.pi * dia ** 2 / 4 * length * 1e-9 * STEEL_DENSITY

    def ring(self, r, z, dia, lap):
        """Closed ring with lap: CircleStirrup profile shape, built at z=0 then moved."""
        if r <= 0:
            return
        props = ReinforcementShapeProperties.rebar(dia, bending_roller_factor(dia, self.p.steel_grade),
                                                   self.p.steel_grade, self.p.concrete_grade,
                                                   Reinf.BendingShapeType.CircleStirrup)
        shape = ProfileShapeBuilder.create_profile_stirrup(_polyline(ring_profile_points(r, lap)),
                                                           Geo.Matrix3D(), props, 0,
                                                           Reinf.StirrupType.FullCircle)
        if shape is None or not shape.IsValid():
            self.warnings.append(f"Ring {self.pos}: invalid bending shape - not placed.")
            return
        self._place(shape, z)
        self.mass += math.pi * dia ** 2 / 4 * (2 * math.pi * r + lap) * 1e-9 * STEEL_DENSITY


def _layer_z(p, layer, dia, level=0):
    """Center z of bar in layer; level 0 outer, 1 second layer."""
    if layer == "Top":
        return -p.top_cover - dia / 2 - level * dia
    return -p.thickness + p.bot_cover + dia / 2 + level * dia


def _layers(name):
    return ["Top", "Bottom"] if name == "Both" else [name]


def build_reinforcement(p, valid, doc=None):
    bars = _Bars(p, doc)
    r_edge = p.R - p.edge_cover
    for on, layer, dia, sp in [(p.top_on, "Top", p.top_dia, p.top_spacing),
                               (p.bot_on, "Bottom", p.bot_dia, p.bot_spacing)]:
        if not on:
            continue
        for lvl, ang in enumerate([p.mat_angle + p.hatch_rot, p.mat_angle + p.hatch_rot + 90]):
            z = _layer_z(p, layer, dia, lvl)
            for a, b in mat_segments(p, valid, sp, ang, r_edge - dia / 2):
                bars.add([(a[0], a[1], z), (b[0], b[1], z)], dia)

    if p.radial_on:
        for layer in _layers(p.radial_layer):
            z = _layer_z(p, layer, p.radial_dia, 2)
            hook = p.radial_hook and p.stem_on
            # hooked: end in the stem; otherwise run to the slab edge
            r_out = radial_outer_radius(p, hook)
            for outer, inner in radial_segments(p, valid, r_out):
                pts = [(inner[0], inner[1], z), (outer[0], outer[1], z)]
                if hook:
                    zb = max(z - p.radial_hook_len,
                             -p.thickness - p.stem_height + p.bot_cover + p.radial_dia / 2)
                    pts.append((outer[0], outer[1], zb))
                bars.add(pts, p.radial_dia)

    if p.circ_on:
        for layer in _layers(p.circ_layer):
            z = _layer_z(p, layer, p.circ_dia, 3)
            for k in range(p.circ_slab_count):
                r = r_edge - p.circ_dia / 2 - k * p.circ_slab_spacing
                if r > 0:
                    bars.ring(r, z, p.circ_dia, p.circ_lap)
    if p.circ_stem_on and p.stem_on:
        if p.stem_bar_type == "Mesh":
            build_stem_mesh(bars, p)
        else:
            for r, z, dia in stem_ring_levels(p):
                bars.ring(r, z, dia, p.stem_bar_lap)

    for _, b in valid:
        if not b.reinf_on:
            continue
        for layer in _layers(b.reinf_layer):
            z = _layer_z(p, layer, b.reinf_dia, 2)
            for a, c in opening_bar_lines(p, b):
                for s, e in trim_segment(p, a, c, r_edge - b.reinf_dia / 2, [], 0.0):
                    bars.add([(s[0], s[1], z), (e[0], e[1], z)], b.reinf_dia)
    return bars


def radial_outer_radius(p, hook):
    # Both covers measure to the steel surface, not its centerline.
    face = p.stem_ro if hook else p.R
    cover = p.radial_hook_cover if hook else p.edge_cover
    return face - cover - p.radial_dia / 2


def stem_ring_levels(p):
    """Independent wall rings as (radius, z, size); mesh uses no BarPlacement."""
    if p.stem_bar_type != "Rings":
        return []
    dia = p.stem_bar_dia
    r = p.stem_ro - p.circ_stem_cover - dia / 2
    z_top = -p.thickness - p.circ_stem_cover - dia / 2
    z_bot = -p.thickness - p.stem_height + p.circ_stem_cover + dia / 2
    if r <= 0 or z_bot > z_top:
        return []
    n = max(1, p.circ_stem_count)
    return [(r, (z_top + z_bot) / 2 if n == 1 else z_bot + (z_top - z_bot) * k / (n - 1), dia)
            for k in range(n)]


def stem_mesh_extent(p, data):
    """Mesh centerline radius and the wall faces it is placed between (with cover)."""
    dh, dv = data.DiameterLongitudinal, data.DiameterCross
    if min(data.Length, data.Width, dh, dv) <= 0:
        raise ValueError("Select a valid wall mesh type from the catalog.")
    if 2 * p.circ_stem_cover + dh + dv > p.stem_thk:
        raise ValueError("Wall thickness must fit the selected mesh and cover.")
    radius = p.stem_ro - p.circ_stem_cover - dh / 2
    z_bot = -p.thickness - p.stem_height
    z_top = -p.thickness
    if radius <= 0 or z_top - z_bot <= 2 * p.circ_stem_cover:
        raise ValueError("Wall height must fit the selected mesh and cover.")
    # Bent (longitudinal) wires run around the wall and are stacked up its
    # height; Allplan cannot create the placement unless at least two fit.
    clear = z_top - z_bot - 2 * p.circ_stem_cover
    spacing = data.DistanceLongitudinal
    if spacing > 0 and mesh_wire_rows(clear, spacing) < 2:
        need = (spacing + 2 * p.circ_stem_cover) / INCH
        raise ValueError(f"Wall too short for this mesh: needs at least {need:.2f}\" "
                         f"of height for two wires at {spacing / INCH:.2f}\" spacing")
    return radius, z_bot, z_top


def mesh_wire_rows(clear, spacing):
    """Number of mesh wires that fit in a clear height (both ends included)."""
    return int(math.floor(clear / spacing + 1e-6)) + 1


def build_stem_mesh(bars, p):
    """Manhole method: one closed mesh ring shape, placed up the wall height."""
    if p.stem_mesh_type in ("", "-1"):
        bars.warnings.append("Wall mesh: select a mesh type - mesh not placed.")
        return
    try:
        data = Reinf.ReinforcementShapeBuilder.GetMeshData(p.stem_mesh_type)
        radius, z_bot, z_top = stem_mesh_extent(p, data)
    except (ValueError, RuntimeError) as error:
        bars.warnings.append("Wall mesh: " + str(error) + " - mesh not placed.")
        return
    props = ReinforcementShapeProperties.mesh(p.stem_mesh_type,
                                              Reinf.MeshBendingDirection.LongitudinalBars,
                                              5, p.concrete_grade, Reinf.BendingShapeType.Freeform)
    shape = ProfileShapeBuilder.create_profile_stirrup(_polyline(ring_profile_points(radius, 0.0, MESH_SEGMENTS)),
                                                       Geo.Matrix3D(), props, 0,
                                                       Reinf.StirrupType.FullCircle)
    if shape is None or not shape.IsValid():
        bars.warnings.append("Wall mesh: invalid mesh shape - mesh not placed.")
        return
    placements = []
    MeshPlacementBuilder.create_mesh_placement_by_points([(shape, 0)],
                                                         Geo.Point3D(0, 0, z_bot),
                                                         Geo.Point3D(0, 0, z_top),
                                                         1, p.circ_stem_cover, p.circ_stem_cover,
                                                         placements)
    bars.items.extend(placements)
    dh, dv = data.DiameterLongitudinal, data.DiameterCross
    sh, sv = data.DistanceLongitudinal, data.DistanceCross
    if sh > 0 and sv > 0:
        steel_per_area = math.pi / 4 * (dh * dh * (2 if data.IsDoubleBarLongitudinal else 1) / sh +
                                       dv * dv * (2 if data.IsDoubleBarCross else 1) / sv)
        height = z_top - z_bot - 2 * p.circ_stem_cover
        bars.mass += steel_per_area * 2 * math.pi * radius * height * 1e-9 * STEEL_DENSITY


# ===========================================================================
# 5. Fixtures
# ===========================================================================

def _fixture(path, x, y, z, rot_z=0.0, rot_y=0.0, flip=False, local_rot_z=0.0):
    """path comes from FixtureDialog (may be relative: etc\\, std\\, usr\\, prj\\)."""
    if not path:
        return None
    path = FileNameService.get_global_standard_path(path)
    import os
    if not os.path.isfile(path):
        return None
    m = Geo.Matrix3D()
    o = Geo.Point3D(0, 0, 0)
    if local_rot_z:
        m.Rotation(Geo.Line3D(o, Geo.Point3D(0, 0, 1)), Geo.Angle(math.radians(local_rot_z)))
    if rot_y:
        m.Rotation(Geo.Line3D(o, Geo.Point3D(0, 1, 0)), Geo.Angle(math.radians(rot_y)))
    if rot_z:
        m.Rotation(Geo.Line3D(o, Geo.Point3D(0, 0, 1)), Geo.Angle(math.radians(rot_z)))
    if flip:
        m.Rotation(Geo.Line3D(o, Geo.Point3D(1, 0, 0)), Geo.Angle(math.pi))
    m.Translate(Geo.Vector3D(x, y, z))
    props = Basis.LibraryElementProperties("", "", "", path,
                                           Basis.LibraryElementType.eFixtureSingleFile, m)
    return Basis.LibraryElement(props)


def _missing_fixture_files(p, valid):
    import os
    req = []
    if p.lifter_on:
        req.append(("Lifter fixture", p.lifter_file))
    req += [(f"Opening {i} fixture", b.fix_file) for i, b in valid if b.fix_on]
    if p.cog_fix_on:
        req.append(("Center of gravity fixture", p.cog_fix_file))
    out = []
    for label, f in req:
        if not f:
            out.append(f"{label}: no fixture selected.")
        elif not os.path.isfile(FileNameService.get_global_standard_path(f)):
            out.append(f"{label}: file not found.")
    return out


def build_fixtures(p, valid, cog):
    out = []
    if p.lifter_on:
        for x, y, a in lifter_positions(p, cog):
            fx, fy, fz, rz, ry, twist = lifter_transform(p, x, y, a)
            out.append(_fixture(p.lifter_file, fx, fy, fz, rz, ry, local_rot_z=twist))
    for _, b in valid:
        if b.fix_on:
            cx, cy, rot = blockout_world(p, b)
            bottom = b.fix_face == "Bottom"
            z = -p.thickness if bottom else 0.0
            out.append(_fixture(b.fix_file, cx, cy, z, b.fix_rot_z + rot, b.fix_rot_y, bottom))
    if p.cog_fix_on:
        out.append(_fixture(p.cog_fix_file, *cog))
    return [f for f in out if f is not None]


# ===========================================================================
# 6. Entry points
# ===========================================================================

def check_allplan_version(build_ele, version) -> bool:
    return float(version) >= 27.0  # 2027 target; runtime check required


def _set_text(build_ele, name, text):
    prm = getattr(build_ele, name, None)
    if prm is not None:
        prm.value = text


def create_element(build_ele, doc):
    _ensure_opening_editor(build_ele)
    p = Params.from_build_ele(build_ele)
    errors = p.validate()
    if errors:
        _set_text(build_ele, "WarningText", " | ".join(errors))
        return CreateElementResult([])

    valid, warns = check_blockouts(p)
    vol, cog = center_of_gravity(p, valid)
    bars = build_reinforcement(p, valid, doc)
    if p.cog_include_steel:
        mc = vol * 1e-9 * CONCRETE_DENSITY
        cog = tuple(c * mc / (mc + bars.mass) for c in cog)  # steel at centroid approx.
    lifters = lifter_positions(p, cog) if p.lifter_on else []
    warns += bars.warnings
    warns += lifter_warnings(p, valid, lifters)

    weight = vol * 1e-9 * CONCRETE_DENSITY
    _set_text(build_ele, "WarningText", " | ".join(warns) if warns else "OK")
    _set_text(build_ele, "QtyVolume", f"{vol * 1e-9 * 35.3147:.2f} cf  ({vol * 1e-9:.3f} m3)")
    _set_text(build_ele, "QtyWeight", f"{weight * 2.20462:.0f} lb  ({weight:.0f} kg)")
    _set_text(build_ele, "QtyRebar", f"{bars.mass * 2.20462:.0f} lb  ({bars.mass:.1f} kg)")
    _set_text(build_ele, "QtyCoG", f"X {cog[0]/INCH:.2f}\"  Y {cog[1]/INCH:.2f}\"  Z {cog[2]/INCH:.2f}\"")

    solid = build_solid(p, valid)
    fixtures = build_fixtures(p, valid, cog)
    missing = _missing_fixture_files(p, valid)
    if missing:
        warns += missing
        _set_text(build_ele, "WarningText", " | ".join(warns))
    return assemble_output(build_ele, p, solid, bars.items, fixtures, vol, weight, bars.mass, cog)


def assemble_output(build_ele, p, solid, reinforcement, fixtures, vol, weight, rebar_mass, cog):
    """Same concrete, native reinforcement and inserts; optional editable wrapper."""
    if p.output_mode == 1:
        return CreateElementResult([solid] + list(reinforcement) + list(fixtures))
    ppu = PythonPartUtil()
    ppu.add_pythonpart_view_2d3d([solid])
    if reinforcement:
        ppu.add_reinforcement_elements(reinforcement)
    if fixtures:
        ppu.add_library_elements(fixtures)
    attrs = BuildingElementAttributeList()
    for key, val in [("volume", vol * 1e-9), ("weight", weight), ("rebar_weight", rebar_mass),
                     ("cog_x", cog[0]), ("cog_y", cog[1]), ("cog_z", cog[2])]:
        if ATTR_IDS[key] is not None:
            attrs.add_attribute(ATTR_IDS[key], val)
    ppu.add_attribute_list(attrs)

    return CreateElementResult(ppu.create_pythonpart(build_ele))


def create_preview(build_ele, doc):
    return create_element(build_ele, doc)


BLOCKOUT_LISTS = {
    "BoShape": "Round", "BoX": 0.0, "BoY": 0.0, "BoDiameter": 12 * INCH,
    "BoWidth": 12 * INCH, "BoLength": 12 * INCH, "BoRotation": 0.0,
    "BoReinfOn": 0, "BoReinfType": "Diagonal", "BoReinfBarSize": 12.7,
    "BoReinfProjection": 2 * INCH, "BoReinfCount": 1, "BoReinfLayer": "Bottom",
    "BoFixtureOn": 0, "BoFixtureFile": "", "BoFixtureFace": "Top",
    "BoFixtureRotZ": 0.0, "BoFixtureRotY": 0.0,
}


def _resize_blockout_lists(build_ele, n):
    """Grow backing lists only: hiding openings must not destroy their data."""
    capacity = max(n, int(_v(build_ele, "OpeningStorageCount", 1)))
    for name in BLOCKOUT_LISTS:
        values = _v(build_ele, name, [])
        if isinstance(values, (list, tuple)):
            capacity = max(capacity, len(values))
    _set_text(build_ele, "OpeningStorageCount", max(1, capacity))
    for name, default in BLOCKOUT_LISTS.items():
        prm = getattr(build_ele, name, None)
        if prm is None:
            continue
        val = prm.value
        val = list(val) if isinstance(val, (list, tuple)) else ([] if val in (None, "") else [val])
        prm.value = val + [default] * max(0, capacity - len(val))


def _save_opening_editor(build_ele):
    index = int(_v(build_ele, "OpeningEditorIndex", 0))
    if index < 1:
        return
    _resize_blockout_lists(build_ele, index)
    for name in BLOCKOUT_LISTS:
        editor = getattr(build_ele, name + "Edit", None)
        backing = getattr(build_ele, name, None)
        if editor is not None and backing is not None:
            values = list(backing.value)
            values[index - 1] = editor.value
            backing.value = values


def _load_opening_editor(build_ele, index):
    if index > 0:
        _resize_blockout_lists(build_ele, index)
        for name, default in BLOCKOUT_LISTS.items():
            editor = getattr(build_ele, name + "Edit", None)
            if editor is not None:
                editor.value = _lst(build_ele, name, index, default)[index - 1]
    _set_text(build_ele, "OpeningEditorIndex", index)
    _set_text(build_ele, "OpeningNumber", index)


def _ensure_opening_editor(build_ele):
    count = max(0, int(_v(build_ele, "BlockoutCount", 0)))
    _resize_blockout_lists(build_ele, count)
    selected = min(count, max(1, int(_v(build_ele, "OpeningNumber", 1)))) if count else 0
    if int(_v(build_ele, "OpeningEditorIndex", 0)) != selected:
        _load_opening_editor(build_ele, selected)


def modify_element_property(build_ele, name, value):
    """Commit scalar fields explicitly, then refresh dependent palette controls.

    The vault uses individually named scalar opening fields, avoiding parallel
    list-row controls. Here one scalar editor selects any numbered opening;
    the original hidden lists preserve unlimited openings and old saved data.
    """
    if name in ("BlockoutCount", "OpeningNumber"):
        # Framework versions may apply the new selector before this callback.
        # OpeningEditorIndex identifies the OLD row independently of selectors.
        _save_opening_editor(build_ele)
        _set_text(build_ele, name, int(value))
        count = max(0, int(_v(build_ele, "BlockoutCount", 0)))
        _set_text(build_ele, "BlockoutCount", count)
        _resize_blockout_lists(build_ele, count)
        selected = min(count, max(1, int(_v(build_ele, "OpeningNumber", 1)))) if count else 0
        _load_opening_editor(build_ele, selected)
        return True
    if name.endswith("Edit") and name[:-4] in BLOCKOUT_LISTS:
        _ensure_opening_editor(build_ele)
        _set_text(build_ele, name, value)
        _save_opening_editor(build_ele)
        return True
    if name == "StemOn" and int(value) == 0 and int(build_ele.LipPosition.value) == 1:
        build_ele.LipPosition.value = 0
        Utility.ShowMessageBox("Inside lip needs a stem - lip moved to the outer edge.",
                               Utility.MB_OK)
    return True
