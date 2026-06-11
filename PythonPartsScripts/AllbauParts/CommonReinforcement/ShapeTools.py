# Initial development – Allbau Software GmbH, http://www.allplan-tools.de
import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_Reinforcement as AllplanReinf
import NemAll_Python_Utility as AllplanUtil

from AllbauLibrary.StdReinfShapeBuilder.RotationAngles import RotationAngles
from AllbauLibrary.StdReinfShapeBuilder.ConcreteCoverProperties import ConcreteCoverProperties
from AllbauLibrary.StdReinfShapeBuilder.ReinforcementShapeProperties import ReinforcementShapeProperties

import AllbauLibrary.StdReinfShapeBuilder.GeneralReinfShapeBuilder as GeneralShapeBuilder

from ..CommonGeometry.GeometryConversionTools import bspline3D_to_polyline3D


def get_shapes_from_brep(brep, d, steel_grade, concrete_grade, brf=None):
    """
    Function returns bar shapes from given brep
    """

    for poly in extract_shape_lines(brep):
        yield get_shape_from_polyline(poly, d, steel_grade, concrete_grade, brf)


def get_shape_from_polyline(poly, d, steel_grade, concrete_grade, brf=None):

    if not brf:
        brf = get_bending_roller(steel_grade, d)

    bendling_roller_list = AllplanUtil.VecDoubleList()

    for _ in poly.Points:
        bendling_roller_list.append(brf)
    if poly.LineCount() == 1:
        shape_type = AllplanReinf.BendingShapeType.LongitudinalBar
    else:
        shape_type = AllplanReinf.BendingShapeType.Freeform
    return AllplanReinf.BendingShape(poly,
                                     bendling_roller_list,
                                     d,
                                     steel_grade,
                                     concrete_grade,
                                     shape_type)


def extract_shape_lines(brep):
    """
    Extracts all polylines from given BRep
    :param brep:    NemAll_Python_Geometry.Brep3D - flat BRep
    :yield:         list of NemAll_Python_Geometry.Polyline3D
    """

    err, parts = brep.GetParts()
    for part in parts:

        err, edge_curves = part.GetEdgeCurves()
        joined_geo = AllplanGeo.BSpline3D.CreateBSplineJoined(edge_curves)
        poly = bspline3D_to_polyline3D(joined_geo)

        yield poly


def intersect_bar_poly_with_surf(bar_base, surf):
    """
    TODO
    :param bar_base:
    :param surf:
    :return:
    """
    assert isinstance(bar_base, AllplanGeo.Polyline3D)
    bar_brep = AllplanGeo.Polyline3D(bar_base)
    bar_brep += bar_brep.StartPoint
    err, bar_brep = AllplanGeo.CreatePlanarBRep3D(bar_brep)
    err, cut_result = AllplanGeo.MakeIntersection(surf, bar_brep)

    if not err:
        return cut_result


def check_poly_segment_length(shape_poly, min_segment=100):
    """
    Check shape polyline for minimal segment length
    :param shape_poly:       NemAll_Python_Geometry.Polyline3D - checked polyline
    :param min_segment:      minimum segment length
    :return:
    """
    assert isinstance(shape_poly, AllplanGeo.Polyline3D)

    if not shape_poly.IsValid():
        return None

    # Check bar end segment
    if shape_poly.GetLine(shape_poly.LineCount()-1).GetVector().GetLength() < min_segment:
        shape_poly.RemoveLastPoint()
        # begin recursion call
        shape_poly = check_poly_segment_length(shape_poly, min_segment)

    # Check bar start
    if shape_poly and shape_poly.IsValid():
        if shape_poly.LineCount()>1:
            if shape_poly.GetLine(0).GetVector().GetLength() < min_segment:
                shape_poly.Remove(0)
                # begin recursion call
                shape_poly = check_poly_segment_length(shape_poly, min_segment)
    else:
        return None

    return shape_poly


def check_rebar_segment_length(shape, segment_length):
    checked_shape_poly = check_poly_segment_length(shape.GetShapePolyline(), segment_length)
    if checked_shape_poly:
        shape.SetShapePolyline(checked_shape_poly)
        return True
    else:
        return False


def shape_by_len_comp(lhs_shape, rhs_shape):
    if (lhs_shape.GetDiameter() == rhs_shape.GetDiameter() and
            lhs_shape.GetSteelGrade() == rhs_shape.GetSteelGrade()):
        return round(AllplanGeo.CalcLength(lhs_shape.GetShapePolyline()), 9) == \
               round(AllplanGeo.CalcLength(rhs_shape.GetShapePolyline()), 9)
    return False


def shape_by_segments_comp(lhs_shape, rhs_shape):
    if (lhs_shape.GetDiameter() == rhs_shape.GetDiameter() and
            lhs_shape.GetSteelGrade() == rhs_shape.GetSteelGrade()):

        # Если равны сортаменты и диаметры
        lhs_segments = [round(line.GetVector().GetLength(), 9) for line in lhs_shape.GetShapePolyline().GetLines()]
        rhs_segments = [round(line.GetVector().GetLength(), 9) for line in rhs_shape.GetShapePolyline().GetLines()]

        # Прямой или обратный порядок следования сегментов
        if lhs_segments == rhs_segments or list(reversed(lhs_segments)) == rhs_segments:
            return True

    return False


class ShapePosGenerator:
    def __init__(self, pos_manager, comp):
        self.pos_manager = pos_manager
        self.comp = comp

    def gen_next(self, shape):
        return self.pos_manager.next(shape, self.comp)


def get_bending_roller(steel_grade, d):
    """
    Funcion returns bending roller factor

    Args:
        steel_grade:    reinforcement steel grade
        d:              bar diameter
    Returns:
        int             Bending roller factor
    """
    return AllplanReinf.BendingRollerService.GetBendingRollerFactor(d,
                                                                    steel_grade,
                                                                    0,
                                                                    False)

if __name__ == '__main__':
    poly = AllplanGeo.Polyline3D()
    poly += AllplanGeo.Point3D(0, 99, 0)
    poly += AllplanGeo.Point3D(0, 0, 0)
    poly += AllplanGeo.Point3D(900, 0, 0)
    poly += AllplanGeo.Point3D(900, 999, 0)

    print(check_rebar_segment_length(poly, 1000))