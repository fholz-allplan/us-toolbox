# Initial development – Allbau Software GmbH, http://www.allplan-tools.de
"""
Implementation of the beam rebars creation class
"""
import math
import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_Reinforcement as AllplanReinf

import GeometryValidate as GeometryValidate

import AllbauLibrary.StdReinfShapeBuilder.GeneralReinfShapeBuilder as GeneralShapeBuilder
import AllbauLibrary.StdReinfShapeBuilder.LinearBarPlacementBuilder as LinearBarBuilder
import AllbauLibrary.StdReinfShapeBuilder.WallCornerReinfShapeBuilder as WallCornerBuilder
import AllbauLibrary.StdReinfShapeBuilder.BeamReinfShapeBuilder as BeamRebarBuilder

from AllbauLibrary.StdReinfShapeBuilder.ConcreteCoverProperties import ConcreteCoverProperties
from AllbauLibrary.StdReinfShapeBuilder.ReinforcementShapeProperties import ReinforcementShapeProperties
from AllbauLibrary.StdReinfShapeBuilder.RotationAngles import RotationAngles
from AllbauLibrary.StdReinfShapeBuilder.BarShapePlacementUtil import BarShapePlacementUtil

class BeamBarPlacementHelper:
    """
    Definition of class BeamBarPlacementHelper
    """

    def __init__(self, data):
        self.settings = BeamBarPlacementSettings(data)
        segment_indent = self.settings.beam_height - self.settings.segment_height
        self.bottom_line1 = AllplanGeo.Line2D(AllplanGeo.Point2D(self.settings.beam_width, segment_indent), AllplanGeo.Point2D(self.settings.beam_width, self.settings.beam_height))
        self.bottom_line2 = AllplanGeo.Line2D(AllplanGeo.Point2D(0, segment_indent), AllplanGeo.Point2D(self.settings.beam_width, segment_indent))
        self.top_line1 = AllplanGeo.Line2D(AllplanGeo.Point2D(0, self.settings.beam_height), AllplanGeo.Point2D(0, segment_indent))
        self.top_line2 = AllplanGeo.Line2D(AllplanGeo.Point2D(self.settings.beam_width, self.settings.beam_height), AllplanGeo.Point2D(0, self.settings.beam_height))
        self.start_bar_pos = 1

    def create_reinforcement(self):
        """
        Creation of reinforcements for Beam

        Returns:
                List of reinforcement in local placement
        """
        reinforcement = []
        reinforcement.extend(self.__create_stirrups())
        # TODO: Uncheck after creating reinforcement
        reinforcement.extend(self.__create_reinforcement_longbar())

        return reinforcement

    def __create_stirrups(self):
        """
        Creation of stirrups

        Returns:
                list of created stirrup reinforcement.
        """
        stirrups = []
        print("Create stirrup")
        areas_data = list((area_setting for area_setting in self.settings.stirrup_areas_data if area_setting.is_placed))

        place_points = self.__get_stirrup_placement_points(areas_data)
        if len(place_points) != len(areas_data):
            new_l = []
            for data in areas_data:
                if data.length:
                    new_l.append(data)
            areas_data = new_l
        self.placement_util = None
        for i in range(len(place_points)):
            shapes = self.__get_stirrup_shape(areas_data[i].diameter)
            for shape in shapes:
                if shape is None:
                    continue
                if shape.IsValid():
                    if self.placement_util is None:
                        global_shape = AllplanReinf.BendingShape(shape)
                        self.placement_util = BarShapePlacementUtil()
                        self.placement_util.add_shape(0, global_shape)
                        if self.settings.stirrup_shape_type == "Open" and self.settings.stirrup_cap_shape:
                            global_shape = AllplanReinf.BendingShape(shapes[1])
                            self.placement_util.add_shape(1, global_shape)

                    stirrups.append(
                        LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(1, shape,
                                                                                     place_points[i][0],
                                                                                     place_points[i][1],
                                                                                     0, 0,
                                                                                     areas_data[i].spacing))

        return stirrups

    def __get_stirrup_placement_points(self, areas_data):
        """
        Get placement points for areas inside of beam

        Args:
            areas_data: list of StirrupAreaSettings - data of areas

        Returns:
               list of tuple(Point3D,Point3D) - list of placement points for areas
        """
        value_list = []
        place_points = []
        areas_data_list = areas_data
        beam_length = self.settings.beam_length
        concrete_cover_start = self.settings.stirrup_concrete_cover_start
        concrete_cover_end = self.settings.stirrup_concrete_cover_end

        # Calculate length_area_3
        total_areas_length = 0
        for data in areas_data_list:
            if data.length:
                total_areas_length += data.length

        free_length = (beam_length - total_areas_length - concrete_cover_start - concrete_cover_end 
                      - areas_data_list[0].diameter / 2 - areas_data_list[-1].diameter / 2)

        new_list = []
        rest_index = -1
        i = 0
        for data in areas_data_list:
            if data.length:
                new_list.append(StirrupAreaSettings(data.is_placed, data.length, data.spacing, data.diameter))
            else:
                if free_length > 0:
                    rest_index = i
                    new_list.append(StirrupAreaSettings(data.is_placed, free_length, data.spacing, data.diameter))
                    free_length = 0 # to prevent assigning free length to a lot of 0-length zones
            i += 1
        areas_data_list = new_list


        # Fill value_list and get place points
        for data in areas_data_list:
            value_list.append((data.length, data.spacing, data.diameter))

        place_points = calculate_areas_points(value_list, AllplanGeo.Point3D(0, 0, 0), AllplanGeo.Point3D(0, beam_length, 0), rest_index,
                                                                 concrete_cover_start, concrete_cover_end)
        return place_points

    def __get_stirrup_shape(self, bar_diameter):
        """
        Get stirrup shapes

        Returns:
               list of BendingShape
        """
        shapes = []
        
        # Get stirrup properties
        #if self.settings.stirrup_shape_type
        shape_props = ReinforcementShapeProperties.rebar(bar_diameter, self.settings.bending_roller, self.settings.steel_grade, self.settings.concrete_grade,
                                                         AllplanReinf.BendingShapeType.Stirrup)  

        # Get right BeamRebarBuilder method
        shape_call = None
        if self.settings.stirrup_shape_type == "Closed":
            shape_call = getattr(BeamRebarBuilder, "create_beam_shape_type_1_3_2_4")
        if self.settings.stirrup_shape_type == "Torsion":
            shape_call = getattr(BeamRebarBuilder, "create_beam_shape_type_4_1_3_2_4")
        if self.settings.stirrup_shape_type == "Open":
            shape_call = getattr(BeamRebarBuilder, "create_beam_shape_type_1_3_2")

        # Use BeamRebarBuilder for shape creation
        if shape_call:
            concrete_cover = self.settings.stirrup_concrete_cover
            if self.settings.stirrup_cap_shape and self.settings.stirrup_shape_type == "Open":
                concrete_cover = ConcreteCoverProperties(concrete_cover.left + bar_diameter, concrete_cover.right + bar_diameter,
                                                         concrete_cover.top + bar_diameter, concrete_cover.bottom)
            stirrup_hook_length_start = self.settings.stirrup_hook_length_start
            stirrup_hook_angle_start = self.settings.stirrup_hook_angle_start
            stirrup_hook_length_end = self.settings.stirrup_hook_length_end
            stirrup_hook_angle_end = self.settings.stirrup_hook_angle_end

            stir_typ = AllplanReinf.StirrupType.Normal
            if self.settings.stirrup_shape_type == "Torsion":
                stir_typ = AllplanReinf.StirrupType.Torsion

            shape = shape_call( bl1 = self.bottom_line1,
                                tl1 = self.top_line1,
                                bl2 = self.bottom_line2,
                                tl2 = self.top_line2,
                                sh_props = shape_props, 
                                coco_props = concrete_cover,
                                start_length = 0, 
                                end_length = 0,
                                hook_length_start = stirrup_hook_length_start, 
                                hook_angle_start = stirrup_hook_angle_start,
                                hook_length_end = stirrup_hook_length_end, 
                                hook_angle_end = stirrup_hook_angle_end,
                                stir_typ = stir_typ,
                                stir_width = 0
                                )
            shape.Rotate(RotationAngles(90, 0, 0))
            shapes.append(shape)

        # Cap Stirrup creation
        if self.settings.stirrup_cap_shape and self.settings.stirrup_shape_type == "Open":
            shape_call = getattr(BeamRebarBuilder, "create_beam_shape_type_2_4_1")
            concrete_cover = self.settings.stirrup_concrete_cover

            if shape_call:

                shape = shape_call( bl1 = self.bottom_line1,
                                    tl1 = self.top_line1,
                                    bl2 = self.bottom_line2,
                                    tl2 = self.top_line2,
                                    sh_props = shape_props, 
                                    coco_props = concrete_cover,
                                    start_length = self.settings.stirrup_cap_start_lateral_length, 
                                    end_length = self.settings.stirrup_cap_end_lateral_length,
                                    stir_typ = AllplanReinf.StirrupType.Normal,
                                    stir_width = 0
                                    )
                shape.Rotate(RotationAngles(90, 0, 0))
                shapes.append(shape)

        return shapes

    def get_placement_on_stirrup_side(self, side, bar_diameter):
        """
        Get reinforcement long reinforcement placement on specific side of stirrup shape

        Args:
            side: string either "Bottom" or "Top"
            bar_diameter: diameter of long rebar

        Returns:
               tuple of (3D placement line started by a reference point and left and right limited by
                         the next bending roller or side intersection,
                         cover at the start of the line,
                         cover at the end of the line)
        """
        global_angles = RotationAngles(90, 0, 180)
        iside = None

        shape_num = 0 

        if side == "Bottom":
            if self.settings.stirrup_shape_type == "Closed":
                iside = 3
            if self.settings.stirrup_shape_type == "Torsion":
                iside = 4
            if self.settings.stirrup_shape_type == "Open":
                if self.settings.stirrup_hook_length_start != 0:
                    iside = 3
                else:
                    iside = 2
        if side == "Top":
            if self.settings.stirrup_shape_type == "Closed":
                iside = 5
            if self.settings.stirrup_shape_type == "Torsion":
                iside = 2
            if self.settings.stirrup_shape_type == "Open":
                if self.settings.stirrup_cap_shape and self.placement_util.is_shape_created(1):
                    shape_num = 1
                    iside = 2

        if (self.settings.stirrup_hook_angle_start > 90 or self.settings.stirrup_hook_angle_start < -90) and self.settings.stirrup_hook_length_start != 0 and iside:
            iside += 1

        if iside:
            shape_cover_line_local, placement_cover_left, placement_cover_right = \
                self.placement_util.get_placement_at_shape_side(shape_num, iside, 0.1, False, bar_diameter, global_angles)
        else:
            return AllplanGeo.Line3D(), 0, 0

        shape_cover_line_global = AllplanGeo.Transform(AllplanGeo.Line3D(shape_cover_line_local), global_angles.get_rotation_matrix())

        return shape_cover_line_global, placement_cover_left, placement_cover_right

    def __create_reinforcement_longbar(self):
        """
        Get reinforcement elements_longitutional bars
        Local shape --> "true"

        Args:
            build_ele: the building element

        Returns:
               pass
        """
        # All the longbars are collected in this object
        placements = []
        # LongBar - Bottom - Level 1 - basics
        shapes = []
        
        concrete_cover_props = ConcreteCoverProperties.left_right(self.settings.long_bar_bot_1_con_cov_start, self.settings.long_bar_bot_2_con_cov_end)

        shape_props = ReinforcementShapeProperties.rebar(self.settings.long_bar_bot_1_diameter, self.settings.bending_roller, self.settings.steel_grade, -1, AllplanReinf.BendingShapeType.LongitudinalBar)

        shape = GeneralShapeBuilder.create_longitudinal_shape_with_hooks(self.settings.beam_length, RotationAngles(0, 0, 90), shape_props, concrete_cover_props, -1, -1)
        shapes.append(shape)

        shape_cover_line3d_bot_lev_I, placement_cover_left, placement_cover_right = self.get_placement_on_stirrup_side("Bottom", self.settings.long_bar_bot_1_diameter)
        placement = LinearBarBuilder.create_linear_bar_placement_from_to_by_count(self.start_bar_pos, shapes[0], shape_cover_line3d_bot_lev_I.StartPoint, shape_cover_line3d_bot_lev_I.EndPoint, placement_cover_left, placement_cover_right, self.settings.long_bar_bot_1_num)
        placements.append(placement)
        create_com_prop_layer_reinf(placements, self.settings.long_bar_bot_1_layer)

        # LongBar - Bottom - Level 2 - basics
        if(self.settings.long_bar_use_long_lev_bot_2 == True):
            concrete_cover_props = ConcreteCoverProperties.left_right(self.settings.start_coco_bar_2, self.settings.end_coco_bar_2)
    
            shape_props = ReinforcementShapeProperties.rebar(self.settings.long_bar_bot_2_diameter, self.settings.bending_roller, self.settings.steel_grade, -1, AllplanReinf.BendingShapeType.LongitudinalBar)

            shape = GeneralShapeBuilder.create_longitudinal_shape_with_hooks(self.settings.beam_length, RotationAngles(0, 0, 90), shape_props, concrete_cover_props, -1, -1)
            shape.Move(AllplanGeo.Vector3D(0, 0, self.settings.long_bar_bot_1_2_dist))
            shapes.append(shape)

            shape_cover_line3d_bot_lev_2, placement_cover_left, placement_cover_right = self.get_placement_on_stirrup_side("Bottom", self.settings.long_bar_bot_2_diameter)
            placement = LinearBarBuilder.create_linear_bar_placement_from_to_by_count(self.start_bar_pos, shapes[1], shape_cover_line3d_bot_lev_2.StartPoint, shape_cover_line3d_bot_lev_2.EndPoint, placement_cover_left, placement_cover_right, self.settings.long_bar_bot_2_num)
            placements.append(placement)
            create_com_prop_layer_reinf(placements, self.settings.long_bar_bot_1_layer)

        # LongBar - Top - Level 1 - basics
        shapes = []

        concrete_cover_props = ConcreteCoverProperties.left_right(self.settings.long_bar_top_1_con_cov_start, self.settings.long_bar_top_2_con_cov_end)

        shape_props = ReinforcementShapeProperties.rebar(self.settings.long_bar_top_1_diameter, self.settings.bending_roller, self.settings.steel_grade, -1, AllplanReinf.BendingShapeType.LongitudinalBar)

        shape = GeneralShapeBuilder.create_longitudinal_shape_with_hooks(self.settings.beam_length, RotationAngles(0, 0, 90), shape_props, concrete_cover_props, -1, -1)
        shapes.append(shape)

        shape_cover_line3d_top_lev_I, placement_cover_left, placement_cover_right = self.get_placement_on_stirrup_side("Top", self.settings.long_bar_top_1_diameter)
        placement = LinearBarBuilder.create_linear_bar_placement_from_to_by_count(self.start_bar_pos, shapes[0], shape_cover_line3d_top_lev_I.StartPoint, shape_cover_line3d_top_lev_I.EndPoint, placement_cover_left, placement_cover_right, self.settings.long_bar_top_1_num)
        placements.append(placement)
        create_com_prop_layer_reinf(placements, self.settings.long_bar_top_1_layer)
        
        # LongBar - Top - Level 2 - basics
        if(self.settings.long_bar_use_long_lev_top_2 == True):
            concrete_cover_props = ConcreteCoverProperties.left_right(self.settings.start_coco_bar_2, self.settings.end_coco_bar_2)

            shape_props = ReinforcementShapeProperties.rebar(self.settings.long_bar_top_2_diameter, self.settings.bending_roller, self.settings.steel_grade, -1, AllplanReinf.BendingShapeType.LongitudinalBar)

            shape = GeneralShapeBuilder.create_longitudinal_shape_with_hooks(self.settings.beam_length, RotationAngles(0, 0, 90), shape_props, concrete_cover_props, -1, -1)
            shape.Move(AllplanGeo.Vector3D(0, 0, -self.settings.long_bar_top_1_2_dist))
            shapes.append(shape)

            shape_cover_line3d_top_lev_2, placement_cover_left, placement_cover_right = self.get_placement_on_stirrup_side("Top", self.settings.long_bar_top_2_diameter)
            placement = LinearBarBuilder.create_linear_bar_placement_from_to_by_count(self.start_bar_pos, shapes[1], shape_cover_line3d_top_lev_2.StartPoint, shape_cover_line3d_top_lev_2.EndPoint, placement_cover_left, placement_cover_right, self.settings.long_bar_top_2_num)
            placements.append(placement)
            create_com_prop_layer_reinf(placements, self.settings.long_bar_top_1_layer)

        return placements

class BeamBarPlacementSettings:
    """
    Definition of class BeamBarPlacementSettings
    """
    def __init__(self, data):
        self.beam_length = data["beam_length"]
        self.beam_width = data["beam_width"]
        self.beam_height = data["beam_height"]
        self.segment_height = data["segment_height"]

        self.steel_grade = data["steel_grade"]
        self.concrete_grade = data["concrete_grade"]
        self.bending_roller = data["bending_roller"]

        self.stirrup_areas_data = data["stirrup_areas_data"]

        self.stirrup_shape_type = data["stirrup_shape_type"]
        self.stirrup_cap_shape = data["stirrup_cap_shape"]
        self.stirrup_concrete_cover_start = data["stirrup_concrete_cover_start"]
        self.stirrup_concrete_cover_end = data["stirrup_concrete_cover_end"]
        self.stirrup_concrete_cover = data["stirrup_concrete_cover"]

        self.stirrup_hook_length_start = data["stirrup_hook_length_start"]
        self.stirrup_hook_angle_start = data["stirrup_hook_angle_start"]
        self.stirrup_hook_length_end = data["stirrup_hook_length_end"]
        self.stirrup_hook_angle_end = data["stirrup_hook_angle_end"]

        self.stirrup_cap_start_lateral_length = data["stirrup_cap_start_lateral_length"]
        self.stirrup_cap_end_lateral_length = data["stirrup_cap_end_lateral_length"]
        
        self.long_bar_bot_1_layer = data["long_bar_bot_1_layer"]
        self.long_bar_bot_1_num = data["long_bar_bot_1_num"]
        self.long_bar_bot_1_diameter = data["long_bar_bot_1_diameter"]
        self.long_bar_use_long_lev_bot_2 = data["long_bar_use_long_lev_bot_2"]
        self.long_bar_bot_2_num = data["long_bar_bot_2_num"]
        self.long_bar_bot_2_diameter = data["long_bar_bot_2_diameter"]
        self.long_bar_bot_1_2_dist = data["long_bar_bot_1_2_dist"]
        self.long_bar_bot_1_con_cov_start = data["long_bar_bot_1_con_cov_start"]
        self.long_bar_bot_2_con_cov_end = data["long_bar_bot_2_con_cov_end"]

        self.long_bar_top_1_layer = data["long_bar_top_1_layer"]
        self.long_bar_top_1_num = data["long_bar_top_1_num"]
        self.long_bar_top_1_diameter = data["long_bar_top_1_diameter"]
        self.long_bar_use_long_lev_top_2 = data["long_bar_use_long_lev_top_2"]
        self.long_bar_top_2_num = data["long_bar_top_2_num"]
        self.long_bar_top_2_diameter = data["long_bar_top_2_diameter"]
        self.long_bar_top_1_2_dist = data["long_bar_top_1_2_dist"]
        self.long_bar_top_1_con_cov_start = data["long_bar_top_1_con_cov_start"]
        self.long_bar_top_2_con_cov_end = data["long_bar_top_2_con_cov_end"]

        self.variable_values = data["variable_values"]
        self.start_coco_bar_2 = self.variable_values[0]
        self.end_coco_bar_2 = self.variable_values[1]

    
class StirrupAreaSettings:
    """
    Definition of class StirrupAreaSettings
    """
    def __init__(self, is_placed, length, spacing, diameter):
        self.is_placed = is_placed
        self.length = length
        self.spacing = spacing
        self.diameter = diameter


def check_placement_length_by_distance(length, distance):
    """
    Helper function for the length checking of a placement

    Return: adapted length of the placement

    Parameter:  length      length of the placement
                distance    distance of the placement
    """

    count = int(length / distance)

    if length - float(count * distance) > 10.:
        count += 1

    return float(count * distance)


def calculate_areas_points(value_list,
                           from_point,
                           to_point,
                           rest_index,
                           concrete_cover_left,
                           concrete_cover_right):
    """
    Calculation of bar placement points defined by line and list of lengthes.
    (modified version of LinearBarBuilder.calculate_length_of_regions(...))
    Has issues if length in value list exceeds vector(from_point,to_point)

    Parameter:  
        value_list              list with the tuple (length, distance, diameter)
        from_point              Placement from point
        to_point                Placement to point
        concrete_cover_left     Concrete cover at the left placement side
        concrete_cover_right    Concrete cover at the right placement side

    Return:
        Bar placement points as list of tuples (start point, end point)
    """
    value_count = len(value_list)

    dist_vec = AllplanGeo.Vector3D(from_point, to_point)

    max_length = dist_vec.GetLength() - concrete_cover_left - concrete_cover_right

    real_length = []

    for i in range(value_count):
        value = value_list[i]

        if value[0]:

            length = check_placement_length_by_distance(value[0], value[1])

            real_length.append(length)

    #------------------ create place points

    x_start = concrete_cover_left
    used_length = x_start
    additional_offset = 0

    place_line = AllplanGeo.Line3D(from_point, to_point)

    place_points = []

    length_is_cutted = False

    for i in range(value_count):
        value = value_list[i]

        # Calculating x_start, x_end
        if i:
            x_start = used_length + additional_offset
            additional_offset = 0

        x_end = x_start + real_length[i] + value[2]

        # Recalculate x_start, x_end for zone w/ calculated length
        
        if i == rest_index:
            dist     = value[0]
            dist_new = real_length[i]
            diff = dist_new - dist

            if diff > 0:
                if i == 0:
                    pass
                elif i == value_count - 1:
                    x_start -= diff
                    x_end -= diff
                else:
                    x_start -= diff

        # Cutting x_end if exceeds max length
        x_end, length_is_cutted = cut_length_by_max_value(x_start, x_end, value[1], max_length + concrete_cover_left)

        if x_end == -1:
            break

        # Placing points
        if rest_index == -1:
            if i == value_count - 1:
                place_points.append((AllplanGeo.TransformCoord.PointGlobal(place_line, x_start),
                                    AllplanGeo.TransformCoord.PointGlobal(place_line, x_end)))
            else:
                place_points.append((AllplanGeo.TransformCoord.PointGlobal(place_line, x_start),
                                    AllplanGeo.TransformCoord.PointGlobal(place_line, x_end - value[1])))
        else:
            if i == rest_index or value_count == 1:
                if i == 0 and i == value_count - 1:
                    place_points.append((AllplanGeo.TransformCoord.PointGlobal(place_line, x_start),
                                        AllplanGeo.TransformCoord.PointGlobal(place_line, x_end)))
                elif i == 0:
                    place_points.append((AllplanGeo.TransformCoord.PointGlobal(place_line, x_start),
                                        AllplanGeo.TransformCoord.PointGlobal(place_line, x_end - value[1])))
                elif i == value_count - 1:
                    place_points.append((AllplanGeo.TransformCoord.PointGlobal(place_line, x_start + value[1]),
                                        AllplanGeo.TransformCoord.PointGlobal(place_line, x_end)))
                else:
                    place_points.append((AllplanGeo.TransformCoord.PointGlobal(place_line, x_start + value[1]),
                                        AllplanGeo.TransformCoord.PointGlobal(place_line, x_end - value[1])))
            elif i < rest_index:
                if i == 0:
                    place_points.append((AllplanGeo.TransformCoord.PointGlobal(place_line, x_start),
                                        AllplanGeo.TransformCoord.PointGlobal(place_line, x_end)))
                else:
                    place_points.append((AllplanGeo.TransformCoord.PointGlobal(place_line, x_start + value[1]),
                                        AllplanGeo.TransformCoord.PointGlobal(place_line, x_end)))
            elif i > rest_index:
                if i == value_count - 1:
                    place_points.append((AllplanGeo.TransformCoord.PointGlobal(place_line, x_start),
                                        AllplanGeo.TransformCoord.PointGlobal(place_line, x_end)))
                else:
                    place_points.append((AllplanGeo.TransformCoord.PointGlobal(place_line, x_start),
                                        AllplanGeo.TransformCoord.PointGlobal(place_line, x_end - value[1])))

        if length_is_cutted:
            break

        used_length += value[0]

    return place_points


def cut_length_by_max_value(x_start, x_end, distance, max_length):

    if x_end > max_length:
        while x_end > max_length:
            x_end -= distance
        if x_end < x_start:
            x_end = -1
        return x_end, True
    return x_end, False


def create_com_prop_layer_reinf(reinf_ele_list, layer):
    """
    set CommonProperties (reinforcement layer) for last placement in reinf_ele_list

    Args:
        reinf_ele_list: list of reinforcements
        layer:  the reinforcement layer
        
    """ 
    com_prop = AllplanBaseElements.CommonProperties()
    com_prop.GetGlobalProperties()
    com_prop.Layer    = layer

    return reinf_ele_list[-1].SetCommonProperties(com_prop)
