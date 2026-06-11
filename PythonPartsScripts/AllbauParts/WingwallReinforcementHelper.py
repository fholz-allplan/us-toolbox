"""
Useful reinforcement methods for wingwall
"""
from enum import IntEnum
from .WingwallGeometryHelper import calculate_distance_between_points_2D, calculate_distance_between_points_3D, convert_to_vector3D, convert_to_point2D
import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_Reinforcement as AllplanReinf
from StdReinfShapeBuilder.RotationAngles import RotationAngles
from StdReinfShapeBuilder.LinearBarPlacementBuilder import StartEndPlacementRule
from StdReinfShapeBuilder.ReinforcementShapeProperties import ReinforcementShapeProperties
from StdReinfShapeBuilder.ConcreteCoverProperties import ConcreteCoverProperties

from .WingwallShapeBuilder import WingwallShapeBuilder
import StdReinfShapeBuilder.GeneralReinfShapeBuilder as GeneralShapeBuilder

def create_cutted_lshaped_linear_placements_align_from_start(position,
                                                             first_position,
                                                             bar_length,
                                                             bar_direction,
                                                             bar_l_length,
                                                             bar_l_direction,
                                                             bar_distance,
                                                             bar_diameter,
                                                             bar_angle,
                                                             concrete_cover_properties,
                                                             steel_grade,
                                                             concrete_grade,
                                                             is_hooks_included,
                                                             start_hook,
                                                             end_hook,
                                                             start_hook_angle,
                                                             end_hook_angle,
                                                             from_point,
                                                             to_point,
                                                             cutter_line):

    placements = []

    #Normalize input vectors
    bar_direction.Normalize()

    #Calculate placement length due to concreteCoverThickness + bar diameter
    placement_length = calculate_distance_between_points_3D(from_point, to_point) - (concrete_cover_properties.left + concrete_cover_properties.right) - bar_diameter

    #Calculate placement direction
    placement_direction = AllplanGeo.Vector3D(from_point, to_point)
    placement_direction.Normalize()

    #Calculate from_point and to_point due to concrete_cover_thickness + bar diameter
    from_point = from_point + placement_direction * (bar_diameter / 2 + concrete_cover_properties.left)
    to_point = to_point - placement_direction * (bar_diameter / 2 + concrete_cover_properties.right)

    #Recalculate placement_length and calculate bar_count
    placement_length = calculate_distance_between_points_3D(from_point, to_point)
    bar_count = int(placement_length / bar_distance) + 1

    #Calculate bar_distance_vec
    bar_distance_vec = AllplanGeo.Vector3D(from_point, to_point) / (bar_count - 1)
    bar_distance_vec.Normalize(bar_distance)

    #Prepare for iteration
    placement_index = 0
    placement_start_point = from_point

    while placement_index < bar_count:

        #Calculate shape points
        shape_start_pnt_1 = placement_start_point
        shape_end_pnt_2 = placement_start_point + bar_direction * (bar_length - bar_diameter / 2)
        calc_shape_end_pnt_2 = AllplanGeo.IntersectionCalculus(AllplanGeo.Line3D(shape_start_pnt_1, shape_end_pnt_2), cutter_line)[1]

        if calculate_distance_between_points_3D(shape_start_pnt_1, calc_shape_end_pnt_2) < bar_length:
                shape_end_pnt_2 = calc_shape_end_pnt_2

        #Generate shape
        b_roller = AllplanReinf.BendingRollerService.GetBendingRollerFactor(bar_diameter,
                                                                steel_grade,
                                                                concrete_grade,
                                                                False)

        shape = WingwallShapeBuilder.create_l_shape_with_hooks_mirror(calculate_distance_between_points_3D(shape_start_pnt_1, shape_end_pnt_2),
                                                                      bar_l_length,
                                                                      RotationAngles(90, -90, bar_angle),
                                                                      ReinforcementShapeProperties.rebar(bar_diameter,
                                                                      b_roller,
                                                                      steel_grade,
                                                                      concrete_grade,
                                                                      AllplanReinf.BendingShapeType.LShapedBar),
                                                                      ConcreteCoverProperties(concrete_cover_properties.bottom, 0, 0, concrete_cover_properties.top),
                                                                      is_hooks_included,
                                                                      start_hook,
                                                                      end_hook,
                                                                      start_hook_angle,
                                                                      end_hook_angle)

        shape.Move(AllplanGeo.Vector3D(shape_start_pnt_1))

        #Generate placement
        placements.append(AllplanReinf.BarPlacement(
                            first_position if placement_index == 0 else position,
                            1, #bar count
                            bar_distance_vec,
                            placement_start_point,
                            placement_start_point + bar_distance_vec,
                            shape))

        #Increment values
        placement_start_point = placement_start_point + bar_distance_vec
        placement_index += 1

    return placements

def create_cutted_longitudinal_linear_placements_align_center(position,
                                                              first_position,
                                                              bar_length,
                                                              bar_direction,
                                                              bar_distance,
                                                              bar_diameter,
                                                              concrete_cover_properties,
                                                              steel_grade,
                                                              concrete_grade,
                                                              is_hooks_included,
                                                              start_hook,
                                                              end_hook,
                                                              start_hook_angle,
                                                              end_hook_angle,
                                                              from_point,
                                                              to_point,
                                                              cutter_line,
                                                              cutter_cover_direction):

    placements = []

    #Normalize input vectors
    bar_direction.Normalize()

    #Calculate placement length due to concreteCoverThickness + bar diameter
    placement_length = calculate_distance_between_points_3D(from_point, to_point) - (concrete_cover_properties.top + concrete_cover_properties.bottom) - bar_diameter

    #Calculate mod value
    mod = placement_length % bar_distance

    #Calculate placement direction
    placement_direction = AllplanGeo.Vector3D(from_point, to_point)
    placement_direction.Normalize()

    #Calculate from_point and to_point due to concrete_cover_thickness + bar diameter
    from_point = from_point + placement_direction * (bar_diameter / 2 + concrete_cover_properties.bottom + mod / 2)
    to_point = to_point - placement_direction * (bar_diameter / 2 + concrete_cover_properties.top + mod / 2)

    #Recalculate placement_length and calculate bar_count
    placement_length = calculate_distance_between_points_3D(from_point, to_point)
    bar_count = int(placement_length / bar_distance) + 1

    #Calculate bar_distance_vec
    bar_distance_vec = AllplanGeo.Vector3D(from_point, to_point) / (bar_count - 1)
    bar_distance_vec.Normalize(bar_distance)

    #Prepare for iteration
    placement_index = 0
    placement_start_point = from_point

    while placement_index < bar_count:

        #Calculate shape points
        shape_pnt_1 = placement_start_point + bar_direction
        shape_pnt_2 = placement_start_point + bar_direction * bar_length
        calc_shape_pnt_2 = AllplanGeo.IntersectionCalculus(AllplanGeo.Line3D(shape_pnt_1, shape_pnt_2),
                                                           AllplanGeo.Line3D(cutter_line.GetStartPoint() - cutter_cover_direction * concrete_cover_properties.left,
                                                                             cutter_line.GetEndPoint() - cutter_cover_direction * concrete_cover_properties.left
                                                                             ))[1]

        if calculate_distance_between_points_3D(shape_pnt_1, calc_shape_pnt_2) < bar_length:
            shape_pnt_2 = calc_shape_pnt_2
        else:
            shape_pnt_2 = shape_pnt_2 - bar_direction * concrete_cover_properties.left

        #Generate shape
        b_roller = AllplanReinf.BendingRollerService.GetBendingRollerFactor(bar_diameter,
                                                                steel_grade,
                                                                concrete_grade,
                                                                False)

        shape = WingwallShapeBuilder.create_linear_shape(shape_pnt_1,
                                                         shape_pnt_2,
                                                         RotationAngles(0.0, 0.0, 0.0),
                                                         ReinforcementShapeProperties.rebar(bar_diameter,
                                                                                            b_roller,
                                                                                            steel_grade,
                                                                                            concrete_grade,
                                                                                            AllplanReinf.BendingShapeType.LongitudinalBar),
                                                         ConcreteCoverProperties(concrete_cover_properties.left, concrete_cover_properties.right,0,0),
                                                         is_hooks_included,
                                                         start_hook,
                                                         end_hook,
                                                         start_hook_angle,
                                                         end_hook_angle)

        #Generate placement
        placements.append(AllplanReinf.BarPlacement(
                        first_position if placement_index == 0 else position,
                        1, #bar count
                        bar_distance_vec,
                        placement_start_point,
                        placement_start_point + bar_distance_vec,
                        shape))

        #Increment values
        placement_start_point = placement_start_point + bar_distance_vec
        placement_index += 1

    return placements


def create_longitudinal_linear_placements_align_center_by_polygon(position,
                                                                  bar_direction,
                                                                  bar_distance,
                                                                  bar_diameter,
                                                                  bar_direction_angle,
                                                                  bar_axis_around_angle,
                                                                  steel_grade,
                                                                  concrete_grade,
                                                                  concrete_cover_side,
                                                                  concrete_cover_bottom,
                                                                  is_hooks_included,
                                                                  start_hook,
                                                                  end_hook,
                                                                  start_hook_angle,
                                                                  end_hook_angle,
                                                                  from_point,
                                                                  to_point,
                                                                  polygon):
    placements = []

    #Normalize input vectors
    bar_direction.Normalize()

    #Calculate placement length due to concreteCoverThickness + bar diameter
    placement_length = calculate_distance_between_points_3D(from_point, to_point) - bar_diameter

    #Calculate mod value
    mod = placement_length % bar_distance

    #Calculate placement direction
    placement_direction = AllplanGeo.Vector3D(from_point, to_point)
    placement_direction.Normalize()

    #Calculate from_point and to_point due to concrete_cover_thickness + bar diameter
    from_point = from_point + placement_direction * (bar_diameter / 2 + mod / 2)
    to_point = to_point - placement_direction * (bar_diameter / 2 + mod / 2)

    #Recalculate placement_length and calculate bar_count
    placement_length = calculate_distance_between_points_3D(from_point, to_point)
    bar_count = round(placement_length / bar_distance) + 1

    #Calculate bar_distance_vec
    bar_distance_vec = AllplanGeo.Vector3D(from_point, to_point) / (bar_count - 1)
    bar_distance_vec.Normalize(bar_distance)

    #Prepare for iteration
    placement_index = 0
    placement_start_point = from_point

    while placement_index < bar_count:

        intersection_result, intersection_points = AllplanGeo.IntersectionCalculus(
            AllplanGeo.Line3D(
                placement_start_point - bar_direction * 999999,
                placement_start_point + bar_direction * 999999),
           get_polygon_with_concrete_cover(polygon, concrete_cover_side))

        if intersection_result is True and len(intersection_points) == 2:

            shape_pnt_1 = intersection_points[0]
            shape_pnt_2 = intersection_points[1]

            #Generate shape
            b_roller = AllplanReinf.BendingRollerService.GetBendingRollerFactor(bar_diameter,
                                                                    steel_grade,
                                                                    concrete_grade,
                                                                    False)

            shape = WingwallShapeBuilder.create_longitudinal_shape_with_user_hooks(
                                                    calculate_distance_between_points_3D(shape_pnt_1, shape_pnt_2),
                                                    RotationAngles(bar_axis_around_angle, 0.0, bar_direction_angle),
                                                    ReinforcementShapeProperties.rebar(bar_diameter,
                                                                                    b_roller,
                                                                                    steel_grade,
                                                                                    concrete_grade,
                                                                                    AllplanReinf.BendingShapeType.LongitudinalBar),
                                                    ConcreteCoverProperties(0.0, 0.0, 0.0, concrete_cover_bottom),
                                                    is_hooks_included,
                                                    start_hook,
                                                    end_hook,
                                                    start_hook_angle,
                                                    end_hook_angle)


            shape.Move(AllplanGeo.Vector3D(shape_pnt_1))

            #Generate placement
            placements.append(AllplanReinf.BarPlacement(
                                position,
                                1, #bar count
                                bar_distance_vec,
                                placement_start_point,
                                placement_start_point + bar_distance_vec,
                                shape))

        #Increment values
        placement_start_point = placement_start_point + bar_distance_vec
        placement_index += 1

    return placements


def find_normal_with_inside_direction(line, polygon):
    normal = line.GetVector()
    normal.Orthogonal(False)
    if AllplanGeo.Vector2D.IsZero(normal) is False:
        #check inside direction
        test_vec = AllplanGeo.Vector2D(normal)
        test_vec.Normalize(1)
        test_point = AllplanGeo.Move(line.GetCenterPoint(), test_vec)
        if AllplanGeo.Colliding(polygon, AllplanGeo.Line2D(test_point, test_point)):
            return normal
        else:
            return normal * -1
    return normal


def get_polygon_with_concrete_cover(original_polygon, concrete_cover):
    sides = []
    for i in range(original_polygon.Count() - 1):
        sides.append(AllplanGeo.Line2D(original_polygon[i], original_polygon[i + 1]))

    moved_sides = []
    for side in sides:
        normal = find_normal_with_inside_direction(side, original_polygon)
        normal.Normalize(concrete_cover)
        moved_side = AllplanGeo.Move(side, normal)
        moved_sides.append(moved_side)

    new_polygon = AllplanGeo.Polygon2D()
    for i in range(len(moved_sides)):
        _, new_point = AllplanGeo.IntersectionCalculus(moved_sides[i - 1], moved_sides[i])
        new_polygon += new_point

    new_polygon += new_polygon[0]
    return new_polygon
