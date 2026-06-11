# Initial development – Allbau Software GmbH, http://www.allplan-tools.de
import math
import re

import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_Reinforcement as AllplanReinf
import NemAll_Python_Utility as AllplanUtil
import NemAll_Python_IFW_ElementAdapter as AllplanElementAdapter
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_AllplanSettings as AllplanSettings

import fractions

BAR_POS = None

def get_position_number(doc):
    """
    Function returns new unique bar position number

    Args:
        doc: DocumentAdapter - document adapter

    returns:   int - bar position
    """
    global BAR_POS
    if BAR_POS:
        BAR_POS += 1
        return BAR_POS
    else:
        BAR_POS = AllplanReinf.ReinforcementUtil.GetNextBarPositionNumber(doc)
        return BAR_POS


def create_cylinder(center, diameter, height):
    """
    Function creates cylinder

    Args:
        center:     NemAll_Python_Geometry.Point3D - Bottom center
        diameter:   double - cylinder diameter
        height:     double - cylinder height

    returns:   NemAll_Python_Geometry.BRep3D - cylynder
    """

    axis = AllplanGeo.AxisPlacement3D(center, AllplanGeo.Vector3D(1, 0, 0), AllplanGeo.Vector3D(0, 0, height))
    r = 0.5*diameter
    return AllplanGeo.BRep3D.CreateCylinder(axis, r, height, True, True)


def create_tube(center, diameter, height, thickness):
    """
    Function creates cylinder

    Args:
        center:     NemAll_Python_Geometry.Point3D - Bottom center
        diameter:   double - inner tube diameter
        height:     double - cylinder height
        thickness:  double - tube wall thickness

    returns:    NemAll_Python_Geometry.BRep3D - tube
    """

    inner_cyl = create_cylinder(center, diameter, height)
    outer_cyl = create_cylinder(center, diameter + 2*thickness, height)
    err, tube = AllplanGeo.MakeSubtraction(outer_cyl, inner_cyl)
    if err == AllplanGeo.eOK:
        return tube


def build_cone_equal_thickness(center, bot_diameter, top_diameter, height, thickness, lip_thickness, apex_pnt):
    """
    Create the 3D cone tube with equal wall thickness
    :param center:          NemAll_Python_Geometry.Point3D - Bottom center
    :param bot_diameter:    double - Bottom inner diameter
    :param top_diameter:    double - Top inner diameter
    :param height:          double - Total cone height
    :param thickness:       double - Wall Thickness
    :param lip_thickness:   double - Lip Thickness
    :param apex_pnt:        NemAll_Python_Geometry.Point3D - apex center

    :return:                NemAll_Python_Geometry.BRep3D - cone
    """
    breps = AllplanGeo.BRep3DList()
    outer_arcs, inner_arcs, side_len = calc_BRep_arcs2(center, bot_diameter, top_diameter,
                                                       height,
                                                       thickness,
                                                       lip_thickness,
                                                       apex_pnt)

    # Outer part
    err, outer_cone = AllplanGeo.CreateLoftedBRep3D(outer_arcs, [], True, True, False, False)

    outer_bot_cyl_height = outer_arcs[0].Center.Z - center.Z

    outer_bot_cyl = create_cylinder(center, bot_diameter + 2*thickness, outer_bot_cyl_height)
    outer_top_cyl = create_cylinder(outer_arcs[1].Center,
                                    top_diameter + 2*thickness,
                                    center.Z + height - outer_arcs[1].Center.Z)
    breps.extend([outer_bot_cyl, outer_top_cyl])

    err, outer_brep = AllplanGeo.MakeUnion(outer_cone, breps)
    if err != AllplanGeo.eOK:
        return

    # Inner part
    err, inner_cone = AllplanGeo.CreateLoftedBRep3D(inner_arcs, [], True, True, False, False)

    inner_bot_cyl = create_cylinder(center + AllplanGeo.Vector3D(0, 0, -5*thickness), bot_diameter, 5*thickness)
    breps[0] = inner_bot_cyl
    inner_top_cyl = create_cylinder(inner_arcs[1].Center,
                                    top_diameter,
                                    center.Z + height - inner_arcs[1].Center.Z)
    breps[1] = inner_top_cyl

    err, inner_brep = AllplanGeo.MakeUnion(inner_cone, breps)
    if err != AllplanGeo.eOK:
        return

    # Result BRep
    err, brep = AllplanGeo.MakeSubtraction(outer_brep, inner_brep)
    if err != AllplanGeo.eOK:
        return

    return brep, side_len


def calc_BRep_arcs(center, bot_diameter, top_diameter, height, thickness, apex_pnt):

    """
    Helper function calculating Arcs3D for cone with equal wall thickness

                   |  |
                   \  \
                    \  \
        inner_poly   \  \   outer_poly
                      \  \
                       \  |
                       |  |
                       |  |

    :param center:          NemAll_Python_Geometry.Point3D - Bottom center
    :param bot_diameter:    double - Bottom inner diameter
    :param top_diameter:    double - Top inner diameter
    :param height:          double - Total cone height
    :param thickness:       double - Wall Thickness
    :param apex_pnt:        NemAll_Python_Geometry.Point3D - apex center
    :return:                tuple - tuple of lists like ([o_bot_arc, o_top_arc], [i_bot_arc, i_top_arc])
    """
    apex_delta = center.X + apex_pnt.X

    inner_poly = AllplanGeo.Polyline2D()
    inner_poly += AllplanGeo.Point2D(0.5*bot_diameter, -5*thickness)
    inner_poly += AllplanGeo.Point2D(0.5*bot_diameter, 0)
    inner_poly += AllplanGeo.Point2D(apex_delta + 0.5*top_diameter, height - thickness)
    inner_poly += AllplanGeo.Point2D(apex_delta + 0.5*top_diameter, height)

    outer_arcs_list = []
    inner_arcs_list = []

    res, outer_poly = AllplanGeo.Offset(-thickness, inner_poly, True)
    if res == AllplanGeo.eOK:

        top_pnt = AllplanGeo.Point3D(apex_pnt.X, apex_pnt.Y, center.Z)

        inner_arcs_list.append(build_arc(center, inner_poly[1]))
        inner_arcs_list.append(build_arc(top_pnt, inner_poly[2]))

        outer_arcs_list.append(build_arc(center, outer_poly[1]))
        outer_arcs_list.append(build_arc(top_pnt, outer_poly[2]))

    return outer_arcs_list, inner_arcs_list


def calc_BRep_arcs2(center, bot_diameter, top_diameter, height, thickness, lip_thickness, apex_pnt):
    """
    Helper function calculating Arcs3D for cone with equal wall thickness with user defined lip thickness

                   |  |
                   \  \
                    \  \
        inner_poly   \  \   outer_poly
                      \  \
                       \  |
                       |  |
                       |  |

    :param center:          NemAll_Python_Geometry.Point3D - Bottom center
    :param bot_diameter:    double - Bottom inner diameter
    :param top_diameter:    double - Top inner diameter
    :param height:          double - Total cone height
    :param thickness:       double - Wall Thickness
    :param lip_thickness:   double - Lip Thickness
    :param apex_pnt:        NemAll_Python_Geometry.Point3D - apex center
    :return:                tuple - tuple of lists like ([o_bot_arc, o_top_arc], [i_bot_arc, i_top_arc])
    """

    apex_delta = apex_pnt.X - center.X

    d1 = bot_diameter
    d2 = top_diameter
    h = height
    wall_thickness = thickness
    lip_thickness = lip_thickness

    # Main line points
    top_pnt = AllplanGeo.Point2D(apex_delta + 0.5*d2 + wall_thickness, h - lip_thickness)
    bot_pnt = AllplanGeo.Point2D(center.X + 0.5*d1, 0)

    # Main line (line of centers)
    c_to_c = AllplanGeo.Line2D(bot_pnt, top_pnt)

    # Determining the angle to rotate the center line to get the inner face line
    hypo_len = c_to_c.GetVector().GetLength()
    sin_alpha = wall_thickness / hypo_len
    alpha = math.asin(sin_alpha)

    trans_mat = AllplanGeo.Matrix2D()
    trans_mat.Rotation(bot_pnt, AllplanGeo.Angle(alpha))

    # inner face line
    inner = AllplanGeo.Transform(c_to_c, trans_mat)

    # outer face line
    res, outer = AllplanGeo.Offset(-wall_thickness, inner)

    # The boundaries of the upper and lower diameters
    t_inn_d_ver = AllplanGeo.Line2D(apex_delta + 0.5*d2, h, apex_delta + 0.5*d2, 0)
    b_out_d_ver = AllplanGeo.Line2D(center.X + 0.5*d1 + wall_thickness, h,
                                    center.X + 0.5*d1 + wall_thickness, -h)

    # Determining key points
    res, key_pnt_outer = AllplanGeo.IntersectionCalculus(b_out_d_ver, outer)
    res, key_pnt_inner = AllplanGeo.IntersectionCalculus(t_inn_d_ver, inner)

    # Prepare result list
    outer_arcs_list = []
    inner_arcs_list = []

    top_pnt_basis = AllplanGeo.Point3D(apex_pnt.X, apex_pnt.Y, center.Z)

    inner_arcs_list.append(build_arc(center, bot_pnt))
    inner_arcs_list.append(build_arc(top_pnt_basis, key_pnt_inner))

    outer_arcs_list.append(build_arc(center, key_pnt_outer))
    outer_arcs_list.append(build_arc(top_pnt_basis, top_pnt))

    out_len = AllplanGeo.Vector2D(key_pnt_outer, top_pnt).GetLength()

    return outer_arcs_list, inner_arcs_list, out_len


def build_arc(center, key_pnt):
    """
    Function builds arc by two given points with radius as distance by X coordinate
    :param center:       NemAll_Python_Geometry.Point3D - Arc center
    :param key_pnt:      NemAll_Python_Geometry.Point3D - point for radius calculation
    :return:             NemAll_Python_Geometry.Arc3D - geometry object
    """
    arc_center = AllplanGeo.Point3D(center.X, center.Y, center.Z + key_pnt.Y)

    r = key_pnt.X - center.X
    arc = AllplanGeo.Arc3D(arc_center, r, r, 0., 2 * math.pi)
    return arc


def split_arc3d_by_count(arc, count, tolerance, overlap=None, overlap_div_cnt=5):
    """
    Function splits given arc3D to given count of points.
    :param arc:                 NemAll_Python_Geometry.Arc3D - Arc to split
    :param count:               int - count of points
    :param tolerance:           float - tolerance
    :param overlap:             float - if not None - length of overlapping arc
    :param overlap_div_cnt:     int - count of points for overlapping part division
    :return:                    NemAll_Python_Geometry.AllplanGeo.Point3DList - list of points,
                                NemAll_Python_Geometry.AllplanGeo.AngleList - list of angles
    """
    assert isinstance(arc, AllplanGeo.Arc3D)

    s_pnt = arc.GetStartPoint()
    e_pnt = arc.GetEndPoint()

    division = AllplanGeo.DivisionPoints(arc, count, tolerance)

    points = AllplanGeo.Point3DList()
    angles = AllplanGeo.AngleList()

    points.append(s_pnt)
    points.extend(division.GetPoints())

    angles.append(arc.GetStartAngle() + AllplanGeo.Angle(AllplanGeo.Angle.DegToRad(90)))
    angles.extend(division.GetPointAngles())

    if not arc.IsCircle():
        points.append(e_pnt)
        angles.append(arc.GetEndAngle() + AllplanGeo.Angle(AllplanGeo.Angle.DegToRad(90)))
    else:
        # add overlap
        if overlap:
            points.append(s_pnt)
            division_ov = AllplanGeo.DivisionPoints(overlap, overlap_div_cnt, tolerance)
            points.extend(division_ov.GetPoints()[1:])
            points.append(overlap.GetEndPoint())

            angles.extend(division_ov.GetPointAngles())

    return points, angles


def get_overlap_arc(arc, overlap_len):
    """
    Function builds overlapping arc part from given arc and length
    :param arc:             NemAll_Python_Geometry.Arc3D - source arc
    :param overlap_len:     float - length of overlapping arc
    :return:
    """
    assert isinstance(arc, AllplanGeo.Arc3D)
    overlap_angle = overlap_len / arc.GetMajorRadius()
    return AllplanGeo.Arc3D(
        arc.GetCenter(),  # center
        arc.GetMajorRadius(),  # minor
        arc.GetMajorRadius(),  # major
        0,  # start angle
        overlap_angle,  # delta angle
        True)  # counterclockwise


def BRep_by_base_and_height(base_line, height):
    """
    Function creates planar BRep from given base line and height offset
    :param base_line:    NemAll_Python_Geometry.Line3D - base line
    :param height:       float - offset height

    :return:             NemAll_Python_Geometry.BRep3D object - result BRep3D
    """
    assert isinstance(base_line, AllplanGeo.Line3D)
    s_pnt = base_line.GetStartPoint()
    e_pnt = base_line.GetEndPoint()

    poly = AllplanGeo.Polyline3D()
    poly += s_pnt
    poly += e_pnt
    poly += AllplanGeo.Point3D(e_pnt.X, e_pnt.Y, e_pnt.Z + height)
    poly += AllplanGeo.Point3D(s_pnt.X, s_pnt.Y, s_pnt.Z + height)
    poly += poly.GetStartPoint()

    err, brep = AllplanGeo.CreatePlanarBRep3D(poly)
    return err, brep


def extract_vert_lines_by_coords(brep, x_coord, y_coord):
    """
    Function extracts vertical lines from given BRep3D if line's X, Y coordinates is equal to given ones
    :param brep:        NemAll_Python_Geometry.BRep3D object - source BRep3D
    :param x_coord:     float - X coordinate
    :param y_coord:     float - Y coordinate
    :return:            list - list of NemAll_Python_Geometry.Line3D objects
    """
    lines = AllplanGeo.Line3DList()
    assert isinstance(brep, AllplanGeo.BRep3D)
    for face in range(brep.GetFaceCount()):
        err, face_boundary_curves = brep.GetFaceBoundaryCurves(face)

        if err == AllplanGeo.eOK:
            for i in range(len(face_boundary_curves)):
                path_obj = face_boundary_curves[i]
                lines.extend(get_vert_lines_from_path_by_coords(path_obj, x_coord, y_coord))

    return lines


def get_vert_lines_from_path_by_coords(path_obj, x_coord, y_coord):
    """
    Function extracts vertical lines from given Path3D if line's X, Y coordinates is equal to given ones
    :param path_obj:    NemAll_Python_Geometry.Path3D - source Path3D object
    :param x_coord:     float - X coordinate
    :param y_coord:     float - Y coordinate
    :return:            list - list of NemAll_Python_Geometry.Line3D objects
    """
    assert isinstance(path_obj, AllplanGeo.Path3D)
    lines = AllplanGeo.Line3DList()
    for i in range(path_obj.Count()):

        # If geo is not vertical 3D line then skip
        geo = path_obj.GetElement(i)
        if not is_vert_line(geo):
            continue

        # If geo is vertical line check it's start point X, Y coordinates
        s_pnt = geo.GetStartPoint()
        # If coordinates not equal to given then - skip
        if (round(s_pnt.X, 4), round(s_pnt.Y, 4)) != (round(x_coord, 4), round(y_coord, 4)):
            continue

        # if here then line found. Add it to result
        lines.append(geo)

    return lines


def is_vert_line(geo_obj):
    """
    Function checks if given geometry vertical Line3D object
    :param geo_obj:     object - object to check
    :return:            bool - True if given object is vertical NemAll_Python_Geometry.Line3D object
    """
    # If goe object is not Line3D
    if not isinstance(geo_obj, AllplanGeo.Line3D):
        return False

    # if X, Y coordinates of start and end points are not equal
    s_pnt = geo_obj.GetStartPoint()
    e_pnt = geo_obj.GetEndPoint()
    if (s_pnt.X, s_pnt.Y) != (e_pnt.X, e_pnt.Y):
        return False

    # If here - geo_obj is vertical Line3D
    return True


def create_reinf_ring_profile(arc, split_count, overlap=None):
    """
    Function creates ring profile for reinforcement shape
    :param arc:             NemAll_Python_Geometry.Arc3D - source arc
    :param split_count:     int - arc splitting points count
    :param overlap:         reinforcement overlap length
    :return:                NemAll_Python_Geometry.Polyline3D
    """
    points, angles = split_arc3d_by_count(arc, split_count, 0, overlap, 5)
    profile = AllplanGeo.Polyline3D()

    for point in points:
        profile += point

    if not overlap:
        profile += profile[0]

    return profile


def calc_angle(line):
    """
    Function calculates angle between given line in XZ plane and X axis
    :param line:    NemAll_Python_Geometry.Line3D - source line
    :return:        NemAll_Python_Geometry.Angle - angle object
    """
    matrix = AllplanGeo.Matrix3D()
    matrix.Rotation(AllplanGeo.Line3D(line.GetStartPoint(), AllplanGeo.Vector3D(1000, 0, 0)),
                    AllplanGeo.Angle(-0.5*math.pi))
    angle, err = AllplanGeo.CalcAngle(AllplanGeo.Line2D(AllplanGeo.Transform(line, matrix)))

    return angle


def timing_decorator(some_meth):
    """
    Decorator printing given function name and it's execution time
    :param some_meth:       method/function - function for measuring
    :return:
    """
    def wrapper(*args, **kwargs):
        print(f'Start timer for <{type(some_meth)}> <{some_meth.__name__}>')
        print("- " * 25)
        timer = AllplanUtil.Timer()
        t = 0
        some_meth(*args, **kwargs)
        print("- " * 25)
        print(f'Elapsed time:')
        timer.PrintTime(t)

    return wrapper


def get_current_model_file_num():
    """
    Function returns active Allplan file number.
    :return:    int - active Allplan document number
    """
    fm_name_full = AllplanElementAdapter.DocumentNameService.GetActiveDocumentName()
    return int(parse_model_file_num(fm_name_full))


def parse_model_file_num(full_name):
    """
    Function extracts file number from whole Allplan file name string.
    :param full_name:   str - Allplan file name string.
    :return:            str - Allplan file number part.
    """
    print('\nFileName string parsing')
    AllplanRegex = re.compile(r'\d{1,5}')
    result = AllplanRegex.search(full_name).group(0)
    return result


def get_bending_roller(steel_grade, d):
    """
    Funcion returns bending roller factor

    Args:
        steel_grade:    reinforcement steel grade
        d:              bar diameter
    Returns:
        int             Bending roller factor
    """
    brf = AllplanReinf.BendingRollerService.GetBendingRollerFactor(d,
                                                                   steel_grade,
                                                                   0,
                                                                   False)
    return brf


def parse_length_string(text, is_imperial=False):
    """
    Get height data from regular expression for height
    :return: tuple of tuples: ((count, len), [(count2, len2), ...] (count, len))
    """

    print('Allplan string parsing...')

    split_str = re.split(';', text)
    print(f'split_str {split_str}')
    len_list = []

    if not split_str:
        return len_list

    while len(split_str) > 0:
        item = split_str.pop()
        # assert isinstance(item, str)
        if item != '':
            len_list.append(get_part_data_from_str(item, is_imperial))

    return list(reversed(len_list))


def check_unique_part_result(part_data):
    """
    Helper method checks input for parts which should exist in single instance (like foundation and cone).
    :param part_data:   tuple(m, n)
    :return:            tuple(1, part_height)
    """
    result = max(part_data[0], part_data[1])
    return 1, result


def get_part_data_from_str(text, is_imperial=False):
    """
    Helper method to get tuple with part count and length from text string.
    :param text:  str string like 'm*n'
    :return:      tuple(m, n)
    """

    cnt = 1
    part_len = 0
    if '*' in text:
        temp = text.split('*')
        cnt = int(temp[0])

        if is_imperial:
            err, part_len = AllplanSettings.ImperialUnitService.ConvertToMM(temp[1])
            if err:
                part_len = 0
        else:
            part_len = float(temp[1])

        return cnt, part_len

    else:
        if is_imperial or text[-1] == "\"" or text[-1] == "\'":
            err, part_len = AllplanSettings.ImperialUnitService.ConvertToMM(text)
            if err:
                part_len = 0
        else:

            part_len = float(text)

        return cnt, part_len


def len_convert(text_value, is_imperial=AllplanSettings.ImperialUnitService.IsImperialUnit()):

    len_value = 0
    if is_imperial:
        err,  len_value = AllplanSettings.ImperialUnitService.ConvertToMM(text_value)
        if err:
            len_value = 0

    else:
        if text_value.isdigit():
            len_value = float(text_value)

    return len_value


def dec_to_frac_inch(dec_inch, precision=32.):

    """
    Decimal to fractional inches conversion
    :param dec_inch:    float - decimal inches
    :param precision:   precision denominator
    :return:            str - fractional inches representation
    """

    inches = round(float(dec_inch) * precision) / precision
    feets = int(inches // 12.)
    inches -= feets * 12.
    full = int(inches)
    inches -= full
    numerator = int(inches / (1. / precision))

    output = ''
    if (feets, full, numerator) == (0, 0, 0):
        output = '0\"'
    else:
        if feets != 0:
            output += str(feets) + '\'-'

        if (feets != 0) or (full != 0):
            output += str(full)

        if numerator != 0:
            output += ' ' + str(fractions.Fraction(numerator, int(precision)))

        # if numerator != 0 or full != 0:
        output += '\"'

    return output


def point3D_round(point, accuracy=9):
    point.X = round(point.X, accuracy)
    point.Y = round(point.Y, accuracy)
    point.Z = round(point.Z, accuracy)
    return point
