# ─────────────────────────────────────────────────────────────────────────────
# ArchPipeSegment.py
# Precast Concrete Arch Pipe Segment — Allplan 2026 PythonPart
#
# Coordinate system
#   XZ plane  : cross-section (X = horizontal, Z = vertical / up)
#   +Y        : extrusion / pipe-length direction
#   Z = 0     : arch floor (flat bottom of the opening / springline)
#
# Unit convention
#   CSV values : inches  →  multiplied by INCH_TO_MM at runtime
#   All geometry variables : millimetres
#
# Three-arc inner profile (all arcs CCW in XZ plane viewed from front)
#   • Two side arcs   radius R3, centres (±C, 0, R3)
#   • One crown arc   radius R2, centre  (0, 0, A′)
#   Where  C = Span/2 − R3,  A = Rise − R2,  B = A + √((R2−R3)²−C²)
#          α = atan2(B−A, C),  A′ = A − (B−R3)   [shift so floor = Z=0]
#
# Arc3D angle convention  (xDir=+X, normVector=-Y)
#   angle 0 = +X,  angle +π/2 = +Z (crown),  angle −π/2 = −Z (springline)
#   positive deltaAngle = CCW in XZ plane viewed from front (−Y side)
#
# Pipe body
#   Outer profile  (radii R3+Wall, R2+Wall)  swept in +Y → outer solid
#   Inner profile  (radii R3, R2)             swept in +Y → inner solid
#   pipe_body = outer_solid − inner_solid  (MakeSubtraction)
#
# Joint groove  (sizes with D/E/F data only)
#   Groove profile  (radii R3+D, R2+D)  swept by E → groove solid
#   groove_body = groove_solid − inner_solid_short
#   pipe_body = pipe_body − groove_body
# ─────────────────────────────────────────────────────────────────────────────

import math
import csv
import os

import NemAll_Python_AllplanSettings    as AllplanSettings
import NemAll_Python_Geometry           as AllplanGeo
import NemAll_Python_BasisElements      as AllplanBasisElements  # noqa: F401
import NemAll_Python_BaseElements       as AllplanBaseElements
import NemAll_Python_IFW_ElementAdapter as AllplanElementAdapter  # noqa: F401

from BuildingElement              import BuildingElement          # noqa: F401
from BuildingElementAttributeList import BuildingElementAttributeList
from CreateElementResult          import CreateElementResult
from PythonPartUtil               import PythonPartUtil

from TypeCollections.ModelEleList import ModelEleList

INCH_TO_MM = 25.4
_PI        = math.pi


# ─────────────────────────────────────────────────────────────────────────────
# Section 2 – Allplan entry points
# ─────────────────────────────────────────────────────────────────────────────

def check_allplan_version(_build_ele, _version):
    """Accept any Allplan version."""
    return True


def create_element(build_ele, doc):
    """
    Main PythonPart entry point.  Called every time a palette value changes.
    Returns a CreateElementResult containing the pipe-body solid.
    """
    try:
        script_dir = os.path.dirname(__file__)

        dim_table = load_dimension_table(
            os.path.join(script_dir, "arch_pipe_dimensions.csv"))
        jnt_table = load_joint_table(
            os.path.join(script_dir, "arch_pipe_joints.csv"))

        size          = int(build_ele.EquivRound.value)
        name_template = str(build_ele.Name.value)

        row = dim_table[size]
        jnt = _get_joint_row(jnt_table, size)

        rise = row["Rise"] * INCH_TO_MM
        span = row["Span"] * INCH_TO_MM
        R1   = row["R1"]   * INCH_TO_MM
        R2   = row["R2"]   * INCH_TO_MM
        R3   = row["R3"]   * INCH_TO_MM
        wall = jnt["Wall"] * INCH_TO_MM

        A, B, C        = derive_abc(rise, span, R1, R2, R3)
        alpha, A_prime = _compute_alpha_aprime(A, B, C, R3)

        inner_elems = _arch_elements(C, R3, A_prime, R3,        R2,        alpha, R_bottom=R1)
        outer_elems = _arch_elements(C, R3, A_prime, R3 + wall, R2 + wall, alpha, R_bottom=R1 + wall)
        length    = float(build_ele.Length.value)
        length_in = length / INCH_TO_MM
        length_str = f'{int(length_in)}"' if length_in == int(length_in) else f'{length_in:g}"'

        inner_solid = _sweep_elements_to_solid(inner_elems, length)
        outer_solid = _sweep_elements_to_solid(outer_elems, length)
        pipe_body   = _subtract_brep(outer_solid, inner_solid)

        com_prop       = AllplanSettings.AllplanGlobalSettings.GetCurrentCommonProperties()
        model_ele_list = ModelEleList(com_prop)

        D_in = jnt.get("D")
        E_in = jnt.get("E")
        F_in = jnt.get("F")
        G_in = jnt.get("G")
        if D_in and E_in and F_in:
            D_mm = float(D_in) * INCH_TO_MM
            E_mm = float(E_in) * INCH_TO_MM
            F_mm = float(F_in) * INCH_TO_MM
            G_mm = float(G_in) * INCH_TO_MM if G_in else 0.0

            # Narrow end profile (at Y=0, depth=D)
            groove_narrow_outer = _arch_elements(C, R3, A_prime, R3 + D_mm,        R2 + D_mm,        alpha, R_bottom=R1 + D_mm)
            # Wide end profile (at Y=E, depth=D+G)
            groove_wide_outer   = _arch_elements(C, R3, A_prime, R3 + D_mm + G_mm, R2 + D_mm + G_mm, alpha, R_bottom=R1 + D_mm + G_mm)

            # Wide end at Y=0 (mouth), narrow end at Y=E (bottom of groove)
            groove_outer_solid = _loft_elements_to_solid(groove_wide_outer, groove_narrow_outer, E_mm)
            groove_inner_solid = _sweep_elements_to_solid(inner_elems, E_mm)
            groove_solid       = _subtract_brep(groove_outer_solid, groove_inner_solid)
            pipe_body          = _subtract_brep(pipe_body, groove_solid)

            # ── Tongue (spigot) at Y=length end ──────────────────────────────
            # Protrudes outward from the pipe OD, starting at Y=length.
            # Wide base (Y=length): D+G-F; narrow tip (Y=length+E): D-F
            tongue_wide_outer   = _arch_elements(C, R3, A_prime, R3 + D_mm + G_mm - F_mm, R2 + D_mm + G_mm - F_mm, alpha, R_bottom=R1 + D_mm + G_mm - F_mm)
            tongue_narrow_outer = _arch_elements(C, R3, A_prime, R3 + D_mm - F_mm,        R2 + D_mm - F_mm,        alpha, R_bottom=R1 + D_mm - F_mm)
            tongue_inner_elems  = inner_elems  # inner bore (R3/R2) is the tongue's inner surface

            # Loft from wide base → narrow tip over length E
            tongue_outer_solid  = _loft_elements_to_solid(tongue_wide_outer, tongue_narrow_outer, E_mm)
            tongue_inner_solid  = _sweep_elements_to_solid(tongue_inner_elems, E_mm)
            tongue_solid        = _subtract_brep(tongue_outer_solid, tongue_inner_solid)

            # Translate tongue to start at Y=length
            trans = AllplanGeo.Matrix3D()
            trans.Translate(AllplanGeo.Vector3D(0.0, length, 0.0))
            tongue_solid = AllplanGeo.Transform(tongue_solid, trans)

            err, pipe_body = AllplanGeo.MakeUnion(pipe_body, tongue_solid)
            if err != AllplanGeo.eOK:
                print("ArchPipeSegment WARNING: MakeUnion (tongue) failed; appending tongue separately.")
                model_ele_list.append_geometry_3d(tongue_solid)

        model_ele_list.append_geometry_3d(pipe_body)

        pipe_name = name_template.replace("(S)", f'{size}"').replace("(L)", length_str)
        creation_mode = str(build_ele.CreationMode.value)

        if creation_mode == "PythonPart":
            attribute_list = BuildingElementAttributeList()
            attribute_list.add_attribute(507, pipe_name)
            pyp_util = PythonPartUtil()
            pyp_util.add_pythonpart_view_2d3d(model_ele_list)
            pyp_util.add_attribute_list(attribute_list)
            return CreateElementResult(pyp_util.create_pythonpart(build_ele))

        # 3D object — attach attribute 507 directly on the element
        model_elem = AllplanBasisElements.ModelElement3D(com_prop, pipe_body)
        try:
            attr_set = AllplanBaseElements.Attributes(
                [AllplanBaseElements.AttributeSet(
                    [AllplanBaseElements.AttributeString(507, pipe_name)])])
            model_elem.SetAttributes(attr_set)
        except Exception:
            pass
        return CreateElementResult([model_elem])

    except Exception as exc:
        import traceback
        print("ArchPipeSegment ERROR:", exc)
        print(traceback.format_exc())
        try:
            _com = AllplanSettings.AllplanGlobalSettings.GetCurrentCommonProperties()
            return CreateElementResult(ModelEleList(_com))
        except Exception:
            return CreateElementResult([])


def modify_element_property(build_ele, name, value):
    """
    Called when the user edits a palette field.
    Returning False lets all changes through; computed read-only fields are
    overwritten on the next create_element call.
    """
    return False


# ─────────────────────────────────────────────────────────────────────────────
# Section 3 – CSV loaders
# ─────────────────────────────────────────────────────────────────────────────

def load_dimension_table(csv_path):
    """Return {int_size: {Rise, Span, R1, R2, R3}} with values in inches."""
    table = {}
    with open(csv_path, newline="", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            k = int(row["EquivRound"])
            table[k] = {
                "Rise": float(row["Rise"]),
                "Span": float(row["Span"]),
                "R1":   float(row["R1"]),
                "R2":   float(row["R2"]),
                "R3":   float(row["R3"]),
            }
    return table


def load_joint_table(csv_path):
    """Return {int_size: {Wall, D, E, F}} with values in inches (D/E/F may be None)."""
    table = {}
    with open(csv_path, newline="", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            k = int(row["EquivRound"])

            def _opt(key):
                v = row.get(key, "").strip()
                return float(v) if v else None

            table[k] = {
                "Wall": float(row["Wall"]),
                "D":    _opt("D"),
                "E":    _opt("E"),
                "F":    _opt("F"),
                "G":    _opt("G"),
            }
    return table


def _get_joint_row(jnt_table, size):
    """
    Return the joint-table row for *size*.
    If the exact size is absent (e.g. size 21 has no joint entry),
    fall back to the nearest available size.
    """
    if size in jnt_table:
        return jnt_table[size]
    nearest = min(jnt_table.keys(), key=lambda s: abs(s - size))
    return jnt_table[nearest]


# ─────────────────────────────────────────────────────────────────────────────
# Section 4 – Geometry helpers
# ─────────────────────────────────────────────────────────────────────────────

def derive_abc(rise_mm, span_mm, R1_mm, R2_mm, R3_mm):
    """
    Compute A, B, C (mm) from the standard arch-pipe three-arc formulas.

        C  = Span/2 − R3
        A  = Rise  − R2
        B  = A + √((R2−R3)² − C²)

    R1 is accepted for API symmetry but is not used in the three-arc geometry.
    Raises ValueError if the discriminant is negative (malformed size record).
    """
    C            = span_mm / 2.0 - R3_mm
    A            = rise_mm - R2_mm
    discriminant = (R2_mm - R3_mm) ** 2 - C ** 2

    if discriminant < 0.0:
        raise ValueError(
            f"Negative discriminant ({discriminant:.4f} mm²) for the selected size.  "
            "Verify CSV values: requires R2 > R3 and (Span/2 − R3) ≤ (R2 − R3)."
        )

    B = A + math.sqrt(discriminant)
    return A, B, C


def _compute_alpha_aprime(A, B, C, R3_mm):
    """
    Return (alpha, A_prime) for the shifted coordinate system.

    alpha   : key tangency angle shared by all three arc junctions (radians).
              Satisfies  cos(α) = C/(R2−R3),  sin(α) = (B−A)/(R2−R3).
    A_prime : Z coordinate of the crown arc centre after shifting so the
              arch floor is at Z = 0.  In the shifted system the side arc
              centres are always at Z = R3_mm.
    """
    alpha   = math.atan2(B - A, C)   # = atan2(sqrt(disc), C)
    A_prime = A - (B - R3_mm)        # crown centre Z in shifted system
    return alpha, A_prime


# ─────────────────────────────────────────────────────────────────────────────
# Section 4a – Low-level Arc3D / element list construction
# ─────────────────────────────────────────────────────────────────────────────

def _arc3d(cx, cz, radius, start_angle, end_angle):
    """
    Create a circular Arc3D in the XZ plane (front face of the pipe).

    Angle convention  (xDir = +X, normVector = −Y):
        angle  0    →  +X  (right)
        angle +π/2  →  +Z  (up / crown direction)
        angle −π/2  →  −Z  (down / springline direction)
        positive deltaAngle = CCW in XZ plane viewed from front (−Y side)

    normVector = −Y because we want CCW when viewing the profile from the
    front of the pipe (viewer is on the −Y side looking toward +Y).
    Right-hand rule: thumb in −Y → fingers curl from +X toward +Z ✓
    """
    delta = end_angle - start_angle   # always positive for our CCW arcs
    return AllplanGeo.Arc3D(
        AllplanGeo.Point3D(cx, 0.0, cz),         # centre
        AllplanGeo.Vector3D(1.0, 0.0,  0.0),     # xDir  = +X  (angle-0 direction)
        AllplanGeo.Vector3D(0.0, -1.0, 0.0),     # normVector = −Y
        radius,       # minor  (circular → minor == major)
        radius,       # major
        start_angle,
        delta)


def _arch_elements(C, R3_z, A_prime, R_side, R_crown, alpha, R_bottom=None):
    """
    Return the curve elements forming the closed arch cross-section.

    If R_bottom is provided, the floor is a concave invert arc of that radius.
    The side arcs and the invert arc meet at their mutual internal-tangency point
    (angle gamma), giving G1-smooth junctions with no connector lines.
    Otherwise a flat Line3D bridging the two springline points is used.

    Traversal order (CCW viewed from −Y):
      bottom (line or invert arc)  left → right
      right arc    CCW: −gamma (or −π/2) → alpha
      crown arc    CCW: alpha → π−alpha
      left arc     CCW: π−alpha → π+gamma (or 3π/2)
    """
    PI       = _PI
    spring_z = R3_z - R_side

    bot_l = AllplanGeo.Point3D(-C, 0.0, spring_z)
    bot_r = AllplanGeo.Point3D( C, 0.0, spring_z)

    if R_bottom is not None and R_bottom > C:
        # Centre via internal-tangency: distance(side centre, invert centre) = R_bottom − R_side
        #   → cz = R3_z + √((R_bottom−R_side)²−C²)
        tangent_disc = (R_bottom - R_side) ** 2 - C ** 2
        cz    = R3_z + math.sqrt(tangent_disc)

        # gamma is the angle (on each side arc) at the exact tangent point with the invert arc.
        # Using gamma as the junction angle gives G1-smooth arcs with no connector lines.
        #   gamma = atan2(cz − R3_z, C)  =  atan2(√tangent_disc, C)
        gamma = math.atan2(math.sqrt(tangent_disc), C)

        # Invert arc: spans -(π−gamma) → -gamma  (CCW, dips below springline)
        bottom_arc = _arc3d(0.0, cz, R_bottom, -(PI - gamma), -gamma)
        # Side arcs: junction at ±gamma instead of ±π/2 (no springline stop)
        right_arc  = _arc3d( C,  R3_z,   R_side,  -gamma,      alpha)
        crown_arc  = _arc3d( 0,  A_prime, R_crown,  alpha,      PI - alpha)
        left_arc   = _arc3d(-C,  R3_z,   R_side,   PI - alpha, PI + gamma)
        return [bottom_arc, right_arc, crown_arc, left_arc]
    else:
        bottom_curve = AllplanGeo.Line3D(bot_l, bot_r)
        right_arc = _arc3d( C,  R3_z,   R_side,  -PI / 2,    alpha)
        crown_arc = _arc3d( 0,  A_prime, R_crown,  alpha,     PI - alpha)
        left_arc  = _arc3d(-C,  R3_z,   R_side,   PI - alpha, 3 * PI / 2)
        return [bottom_curve, right_arc, crown_arc, left_arc]


# ─────────────────────────────────────────────────────────────────────────────
# Section 5 – Extrusion and boolean helpers
# ─────────────────────────────────────────────────────────────────────────────

def _build_profile_path(elements):
    """
    Kept for reference / future use.
    Returns the element list unchanged — Path3D is not needed for CreateSweptBRep3D.
    """
    return elements


def _sweep_elements_to_solid(elements, length_mm):
    """
    Sweep a closed arch cross-section in +Y by *length_mm*.

    Passes the element list directly to CreateSweptBRep3D — matching the
    pattern in ExtrudeIncludedDrawingGeometry.py from the official examples.
    The sweep Polyline3D starts at the first element's StartPoint.
    """
    start_pt = elements[0].StartPoint
    end_pt   = AllplanGeo.Point3D(start_pt.X, start_pt.Y + length_mm, start_pt.Z)

    sweep_path = AllplanGeo.Polyline3D()
    sweep_path += start_pt
    sweep_path += end_pt

    err, solid = AllplanGeo.CreateSweptBRep3D(elements, sweep_path, True, False)
    if err == AllplanGeo.eOK and solid is not None and solid.IsValid():
        return solid

    raise RuntimeError(
        f"CreateSweptBRep3D failed (err={err}).  "
        "Verify arc geometry and that all elements are connected end-to-end.")


def _elements_to_path3d(elements):
    """Combine a list of Line3D/Arc3D segments into a single Path3D closed curve."""
    path = AllplanGeo.Path3D()
    for elem in elements:
        path += elem
    return path


def _loft_elements_to_solid(elements_start, elements_end, length_mm):
    """
    Loft between two arch profiles separated by *length_mm* in Y.

    *elements_start* sits at Y=0, *elements_end* is translated to Y=length_mm.
    Each profile is combined into a Path3D, then passed to CreateLoftedBRep3D.
    """
    from TypeCollections.Curve3DList import Curve3DList

    trans = AllplanGeo.Matrix3D()
    trans.Translate(AllplanGeo.Vector3D(0.0, length_mm, 0.0))

    profile_start = _elements_to_path3d(elements_start)
    profile_end   = AllplanGeo.Transform(_elements_to_path3d(elements_end), trans)

    profiles = Curve3DList()
    profiles.append(profile_start)
    profiles.append(profile_end)

    err, solid = AllplanGeo.CreateLoftedBRep3D(profiles, Curve3DList(), True, False, True, False)
    if err == AllplanGeo.eOK and solid is not None and solid.IsValid():
        return solid

    raise RuntimeError(
        f"CreateLoftedBRep3D failed (err={err}) for tapered groove profile.")


def _subtract_brep(base_solid, tool_solid):
    """
    Boolean-subtract *tool_solid* from *base_solid* using MakeSubtraction.
    Both operands are BRep3D (returned by CreateSweptBRep3D / CreateLoftedBRep3D).
    Returns the resulting BRep3D; falls back to *base_solid* on failure.
    """
    try:
        err, result = AllplanGeo.MakeSubtraction(base_solid, tool_solid)
        if err == AllplanGeo.eOK and result is not None and result.IsValid():
            return result
    except Exception as exc:
        print(f"ArchPipeSegment WARNING: MakeSubtraction raised {exc}")

    print("ArchPipeSegment WARNING: MakeSubtraction failed; "
          "returning base solid unchanged.")
    return base_solid


# ─────────────────────────────────────────────────────────────────────────────
# Section 6 – Pipe body assembly
# ─────────────────────────────────────────────────────────────────────────────

def _build_pipe_body(outer_elems, inner_elems, length_mm):
    """
    Create the annular pipe body:

        outer_solid = sweep(outer_elems, length_mm)
        inner_solid = sweep(inner_elems, length_mm)
        pipe_body   = outer_solid − inner_solid  (MakeSubtraction)
    """
    outer_solid = _sweep_elements_to_solid(outer_elems, length_mm)
    inner_solid = _sweep_elements_to_solid(inner_elems, length_mm)
    return _subtract_brep(outer_solid, inner_solid)


# ─────────────────────────────────────────────────────────────────────────────
# Section 7 – Joint groove
# ─────────────────────────────────────────────────────────────────────────────

def build_joint_profile(D_mm, E_mm, F_mm):
    """
    Build the joint groove cross-section as a list of Line3D elements.
    Provided for spec compatibility; not called in the main flow.
    """
    p0 = AllplanGeo.Point3D(0.0,   0.0, 0.0)
    p1 = AllplanGeo.Point3D(0.0,   0.0, D_mm)
    p2 = AllplanGeo.Point3D(E_mm,  0.0, D_mm)
    p3 = AllplanGeo.Point3D(E_mm,  0.0, F_mm)
    p4 = AllplanGeo.Point3D(F_mm,  0.0, 0.0)

    return [
        AllplanGeo.Line3D(p0, p1),
        AllplanGeo.Line3D(p1, p2),
        AllplanGeo.Line3D(p2, p3),
        AllplanGeo.Line3D(p3, p4),
        AllplanGeo.Line3D(p4, p0),
    ]


def _cut_joint_groove(pipe_body, C, R3_z, A_prime, R2, alpha,
                      D_mm, E_mm, F_mm):
    """
    Cut the spigot joint groove into *pipe_body* at the Y = 0 end face.

    groove_outer_elems = inner arch expanded by D_mm radially
    groove_inner_elems = inner arch at original radii
    groove_solid       = sweep(groove_outer, E_mm) − sweep(groove_inner, E_mm)
    pipe_body         ← pipe_body − groove_solid
    """
    R3 = R3_z

    groove_outer = _arch_elements(C, R3_z, A_prime, R3 + D_mm, R2 + D_mm, alpha)
    groove_inner = _arch_elements(C, R3_z, A_prime, R3,         R2,         alpha)

    groove_outer_solid = _sweep_elements_to_solid(groove_outer, E_mm)
    groove_inner_solid = _sweep_elements_to_solid(groove_inner, E_mm)

    groove_solid = _subtract_brep(groove_outer_solid, groove_inner_solid)
    return _subtract_brep(pipe_body, groove_solid)


def sweep_joint_along_inner(joint_profile, inner_path, pipe_body):
    """Spec-aligned stub. Use _cut_joint_groove() directly."""
    raise NotImplementedError(
        "Use _cut_joint_groove(pipe_body, C, R3_z, A_prime, R2, alpha, "
        "D_mm, E_mm, F_mm) directly.")


# ─────────────────────────────────────────────────────────────────────────────
# Section 8 – Validation
# ─────────────────────────────────────────────────────────────────────────────

def validate_brep(brep):
    """
    Assert that *brep* is a valid, non-degenerate solid.
    Raises RuntimeError with a descriptive message on failure.
    """
    if brep is None:
        raise RuntimeError("BRep3D is None after construction.")

    if not brep.IsValid():
        raise RuntimeError(
            "BRep3D.IsValid() returned False.  "
            "Verify CSV geometry values and that boolean operations succeeded.")

    try:
        mass = AllplanGeo.CalcMass(brep)
        volume = mass[0] if isinstance(mass, (tuple, list)) else float(mass)
        if volume is not None and volume <= 0.0:
            raise RuntimeError(
                f"BRep3D has non-positive volume ({volume:.1f} mm³).  "
                "Boolean subtraction may have removed the entire solid.")
    except (AttributeError, TypeError, IndexError, ValueError):
        pass   # CalcMass not available in all builds — omit volume check


# ─────────────────────────────────────────────────────────────────────────────
# Section 9 – Public spec-aligned wrappers
# ─────────────────────────────────────────────────────────────────────────────

def build_inner_profile(A, B, C, R1, R2, R3):
    """
    Build the inner three-arc arch profile as a list of curve elements.
    R1 is accepted for spec compatibility but is not used in the geometry.
    """
    alpha, A_prime = _compute_alpha_aprime(A, B, C, R3)
    return _arch_elements(C, R3, A_prime, R3, R2, alpha, R_bottom=R1)


def offset_profile_outward(inner_elems, wall_mm):
    """Stub for spec compatibility. Use _arch_elements() directly."""
    raise NotImplementedError(
        "Call _arch_elements(C, R3, A_prime, R3+wall, R2+wall, alpha) directly.")


def build_annular_section(outer_path, inner_path_cw):
    """
    Create a planar annular BRep face from an outer CCW and inner CW profile.
    Wraps AllplanGeo.CreatePlanarBRep3D for callers that already have both loops.
    """
    err, brep = AllplanGeo.CreatePlanarBRep3D([outer_path, inner_path_cw])
    if err == AllplanGeo.eOK:
        return brep
    return brep


def extrude_section(section_brep, length_mm):
    """
    Extrude a planar annular BRep face in +Y by *length_mm*.
    Wraps AllplanGeo.ExtrudedAreaSolid3D.
    """
    extrude_vec = AllplanGeo.Vector3D(0.0, length_mm, 0.0)
    err, result = AllplanGeo.ExtrudedAreaSolid3D(section_brep, extrude_vec)
    if err == AllplanGeo.eOK:
        return result
    raise RuntimeError(
        f"ExtrudedAreaSolid3D failed (err={err}).  "
        "Use _build_pipe_body() (sweep + subtraction path) instead.")

