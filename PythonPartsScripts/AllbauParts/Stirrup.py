# Initial development – Allbau Software GmbH, http://www.allplan-tools.de
"""
Example Script for Stirrup
"""

import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_Reinforcement as AllplanReinf
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements

import AllbauLibrary.StdReinfShapeBuilder.GeneralReinfShapeBuilder as GeneralShapeBuilder
import AllbauLibrary.StdReinfShapeBuilder.LinearBarPlacementBuilder as LinearBarBuilder

from AllbauLibrary.StdReinfShapeBuilder.ConcreteCoverProperties import ConcreteCoverProperties
from AllbauLibrary.StdReinfShapeBuilder.ReinforcementShapeProperties import ReinforcementShapeProperties
from AllbauLibrary.StdReinfShapeBuilder.RotationAngles import RotationAngles


from .StirrupSettings import StirrupSettings

print('Loading script: Stirrup.py')

class Stirrup():

    def __init__(self):
        self.com_prop = AllplanBaseElements.CommonProperties()
        self.com_prop.GetGlobalProperties()

    def create_reinforcement_from_to_by_dist(self, settings, mode = LinearBarBuilder.StartEndPlacementRule.AdditionalCoverRight):
        """
        Create the stirrup placement
        Returns: created stirrup reinforcement
        """
        shape = self.create_shape(settings)
        if shape == None:
            return []
        reinforcement = []
        if shape.IsValid():
            reinforcement.append(LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                1, shape,
                settings.placement_start_point,
                settings.placement_end_point,
                settings.concrete_cover_start,
                0,
                settings.distance,
                mode))
        return reinforcement

    def create_double_placement_reinforcement_from_to_by_dist(self, settings, 
                                                               left_width, left_height, left_bottom_level, right_width, right_height, right_bottom_level,
                                                               mode = LinearBarBuilder.StartEndPlacementRule.AdditionalCoverRight):
        """
        Create the stirrup placement
        Returns: created stirrup reinforcement
        """
        shape = self.create_double_ledge_shape_stirrup(settings, left_width, left_height, left_bottom_level, right_width, right_height, right_bottom_level)
        if shape == None:
            return []
        reinforcement = []
        if shape.IsValid():
            reinforcement.append(LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                1, shape,
                settings.placement_start_point,
                settings.placement_end_point,
                settings.concrete_cover_start,
                0,
                settings.distance,
                mode))
        return reinforcement

    def create_reinforcement_from_by_dist_count(self, settings):
        """
        Create the stirrup placement
        Returns: created stirrup reinforcement
        """
        shape = self.create_shape(settings)
        if shape == None:
            return []
        reinforcement = []
        if shape.IsValid():
            reinforcement.append(LinearBarBuilder.create_linear_bar_placement_from_by_dist_count(
                1, shape, 
                settings.placement_start_point, 
                settings.placement_end_point,
                settings.concrete_cover_start, 
                settings.distance, 
                settings.count))
        return reinforcement

    def create_shape(self, settings):
        if settings.stirrup_type == 3 or settings.stirrup_type == 4:
            shape = self.create_shape_open_stirrup(settings)
        else:
            shape = self.create_shape_stirrup(settings)
        return shape

    def create_shape_stirrup(self, settings):
        if settings.width - settings.concrete_cover[0] - settings.concrete_cover[1] <= 0:
            return None

        concrete_cover_props = ConcreteCoverProperties(settings.concrete_cover[0], settings.concrete_cover[1],
                                                       settings.concrete_cover[2], settings.concrete_cover[3])

        shape_props = ReinforcementShapeProperties.rebar(settings.diameter, settings.bending_roller, settings.steel_grade,
                                                         settings.concrete_grade, AllplanReinf.BendingShapeType.Stirrup)

        stirrup_type = AllplanReinf.StirrupType.Normal
        if settings.stirrup_type == 1:
            stirrup_type = AllplanReinf.StirrupType.Column
        elif settings.stirrup_type == 2:
            stirrup_type = AllplanReinf.StirrupType.Torsion

        rotation_angles = RotationAngles(90, 0, 0)
        shape = GeneralShapeBuilder.create_stirrup(settings.width, settings.height,
                                                   rotation_angles,
                                                   shape_props,
                                                   concrete_cover_props,
                                                   stirrup_type,
                                                   settings.hook_length)

        shape.Move(AllplanGeo.Vector3D(-settings.total_width / 2 + settings.offset, 0, 0))
        return shape

    def create_shape_open_stirrup(self, settings):
        if settings.width - settings.concrete_cover[0] - settings.concrete_cover[1] <= 0:
            return None

        if settings.stirrup_type == 3:
            concrete_cover_props = ConcreteCoverProperties(settings.concrete_cover[0], settings.concrete_cover[1],
                                                           settings.concrete_cover[2], settings.concrete_cover[3])

        if settings.stirrup_type == 4:
            concrete_cover_props = ConcreteCoverProperties(settings.concrete_cover[1], settings.concrete_cover[0],
                                                           settings.concrete_cover[3], settings.concrete_cover[2])

        shape_props = ReinforcementShapeProperties.rebar(settings.diameter, settings.bending_roller, settings.steel_grade,
                                                         settings.concrete_grade, AllplanReinf.BendingShapeType.OpenStirrup)


        if settings.stirrup_type == 3:
            rotation_angles = RotationAngles(90, 0, 0)

        if settings.stirrup_type == 4:
            rotation_angles = RotationAngles(90, 180, 0)

        shape = GeneralShapeBuilder.create_open_stirrup(settings.width, settings.height,
                                                        rotation_angles,
                                                        shape_props,
                                                        concrete_cover_props,
                                                        -1,
                                                        -1,
                                                        90,
                                                        90)

        if settings.stirrup_type == 3:
            shape.Move(AllplanGeo.Vector3D(-settings.total_width / 2 + settings.offset, 0, 0))
        
        if settings.stirrup_type == 4:
            shape.Move(AllplanGeo.Vector3D(settings.width - settings.total_width / 2 + settings.offset, 0, settings.height))
        return shape

    def create_double_ledge_shape_stirrup(self, settings, left_width, left_height, left_bottom_level, right_width, right_height, right_bottom_level):
        concrete_cover_props = ConcreteCoverProperties(settings.concrete_cover[0], settings.concrete_cover[1],
                                                       settings.concrete_cover[2], settings.concrete_cover[3])

        shape_props = ReinforcementShapeProperties.rebar(settings.diameter, settings.bending_roller, settings.steel_grade,
                                                         settings.concrete_grade, AllplanReinf.BendingShapeType.Stirrup)

        stirrup_type = AllplanReinf.StirrupType.Normal
        if settings.stirrup_type == 1:
            stirrup_type = AllplanReinf.StirrupType.Column
        elif settings.stirrup_type == 2:
            stirrup_type = AllplanReinf.StirrupType.Torsion

        rotation_angles = RotationAngles(90, 0, 0)
        
        sett = settings
        left_top = left_height + left_bottom_level
        right_top = right_height + right_bottom_level

        #left ledge points
        point1 = AllplanGeo.Point2D(left_width, left_bottom_level)
        point2 = AllplanGeo.Point2D(0, left_bottom_level)
        point3 = AllplanGeo.Point2D(0, left_top)

        #top connection point
        if left_top < right_top:
            point4 = (AllplanGeo.Point2D(left_width, left_top), concrete_cover_props.left)
            point5 = (AllplanGeo.Point2D(left_width, right_top), concrete_cover_props.top)
        else:
            point4 = (AllplanGeo.Point2D(left_width, left_top), concrete_cover_props.top)
            point5 = (AllplanGeo.Point2D(sett.total_width - right_width, left_top), concrete_cover_props.right)
        
        #right ledge points
        point6 = AllplanGeo.Point2D(sett.total_width - right_width, right_top)
        point7 = AllplanGeo.Point2D(sett.total_width, right_top)
        point8 = AllplanGeo.Point2D(sett.total_width, right_bottom_level)

        #bottom connection point
        if left_bottom_level < right_bottom_level:
            point9 = (AllplanGeo.Point2D(sett.total_width - right_width, right_bottom_level), concrete_cover_props.right)
            point10 = (AllplanGeo.Point2D(sett.total_width - right_width, left_bottom_level), concrete_cover_props.bottom)
        else:
            point9 = (AllplanGeo.Point2D(sett.total_width - right_width, right_bottom_level), concrete_cover_props.bottom)
            point10 = (AllplanGeo.Point2D(left_width, right_bottom_level), concrete_cover_props.left)

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()
        
        shape_builder.AddPoints([
                                    (point3, concrete_cover_props.left),
                                    (point2, concrete_cover_props.left),
                                    (point1, concrete_cover_props.bottom),
                                    point10,
                                    point9, concrete_cover_props.bottom,
                                    (point8, concrete_cover_props.bottom),
                                    (point7, concrete_cover_props.right),
                                    (point6, concrete_cover_props.top),
                                    point5,
                                    point4,
                                    (point3, concrete_cover_props.top),
                                    (concrete_cover_props.top)
                                    ])
        shape_builder.SetHookStart(settings.hook_length, 0, AllplanReinf.HookType.eStirrup)
        shape_builder.SetHookEnd(settings.hook_length, 0, AllplanReinf.HookType.eStirrup)

        shape = shape_builder.CreateStirrup(shape_props, stirrup_type)

        shape.Rotate(rotation_angles)
        shape.Move(AllplanGeo.Vector3D(-settings.total_width / 2 + settings.offset, 0, 0))
        return shape