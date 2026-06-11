# Initial development – Allbau Software GmbH, http://www.allplan-tools.de
"""
Implementation of the beam rebars creation class
"""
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

from .BeamBarPlacementHelper import BeamBarPlacementHelper


class InteriorSupportBarPlacementHelper:
    """
    Definition of class InteriorSupportBarPlacementHelper
    """

    def __init__(self, interior_support_bars_settings):
        self.settings = interior_support_bars_settings
        self.start_bar_pos = 1

    def create_reinforcement(self):
        """
        Creation of reinforcements for Beam

        Returns:
                List of reinforcement in local placement
        """
        reinforcement = []

        reinforcement.extend(self.__create_reinforcement_longbar())

        return reinforcement

    def __create_reinforcement_longbar(self):
        """
        Get reinforcement elements_longitutional bars
        Local shape --> "true"

        Args:
            build_ele: the building element

        Returns:
               pass
        """
        placements = []

        concrete_cover_props = ConcreteCoverProperties.all(0)

        shape_props = ReinforcementShapeProperties.rebar(self.settings.bar_diameter_level_1, self.settings.bending_roller, 
                                                         self.settings.steel_grade, self.settings.concrete_grade, AllplanReinf.BendingShapeType.LongitudinalBar)

        shape = GeneralShapeBuilder.create_longitudinal_shape_with_hooks(self.settings.bar_length_level_1, RotationAngles(0, 0, 90), shape_props, concrete_cover_props, -1, -1)
        
        placement = LinearBarBuilder.create_linear_bar_placement_from_to_by_count(self.start_bar_pos, shape, self.settings.placement_line.StartPoint, self.settings.placement_line.EndPoint, self.settings.cover_left, self.settings.cover_right, self.settings.bar_number_level_1)
        placement.Move(AllplanGeo.Vector3D(self.settings.x_offset, self.settings.bar_offset_level_1, self.settings.z_offset))
        placements.append(placement)
        create_com_prop_layer_reinf(placements, self.settings.layer)

        if self.settings.bar_use_level_2 == True:
            shape_props = ReinforcementShapeProperties.rebar(self.settings.bar_diameter_level_2, self.settings.bending_roller, 
                                                         self.settings.steel_grade, self.settings.concrete_grade, AllplanReinf.BendingShapeType.LongitudinalBar)

            shape = GeneralShapeBuilder.create_longitudinal_shape_with_hooks(self.settings.bar_length_level_2, RotationAngles(0, 0, 90), shape_props, concrete_cover_props, -1, -1)
            
            placement = LinearBarBuilder.create_linear_bar_placement_from_to_by_count(self.start_bar_pos, shape, self.settings.placement_line.StartPoint, self.settings.placement_line.EndPoint, self.settings.cover_left, self.settings.cover_right, self.settings.bar_number_level_2)
            placement.Move(AllplanGeo.Vector3D(self.settings.x_offset, self.settings.bar_offset_level_2, self.settings.z_offset - self.settings.bar_1_2_dist))
            placements.append(placement)
            create_com_prop_layer_reinf(placements, self.settings.layer)

        return placements
    

class InteriorSupportBarsSettings:
    """
    Definition of class InteriorSupportBarsSettings
    """
    def __init__(self, left_beam_settings, right_beam_settings, interior_build_ele, interior_part_length, placement_line_cover):
        self.left_beam = left_beam_settings
        self.right_beam = right_beam_settings
        self.interior_part_length = interior_part_length
        self.placement_line = placement_line_cover[0]
        self.cover_left = placement_line_cover[1]
        self.cover_right = placement_line_cover[2]
        
        self.layer = interior_build_ele.Layer.value
        self.bar_number_level_1 = interior_build_ele.BarNumberLevel1.value
        self.bar_diameter_level_1 = interior_build_ele.BarDiameterLevel1.value

        self.bar_use_level_2 = interior_build_ele.UseBarLevel2.value

        self.bar_number_level_2 = interior_build_ele.BarNumberLevel2.value
        self.bar_diameter_level_2 = interior_build_ele.BarDiameterLevel2.value
        self.bar_1_2_dist = interior_build_ele.DistanceLevel_1_2.value

        self.bending_roller = interior_build_ele.ReinfBendingRoller.value
        self.steel_grade = interior_build_ele.ReinfSteelGrade.value
        self.concrete_grade = interior_build_ele.ReinfConcreteGrade.value
        
        self.x_offset = interior_build_ele.OffsetX.value
        self.z_offset = interior_build_ele.OffsetZ.value

        left_variable_values = self.left_beam.reinf_data["variable_values"]
        right_variable_values = self.right_beam.reinf_data["variable_values"]


        self.bar_offset_level_1 = -left_variable_values[5]
        self.bar_length_level_1 = left_variable_values[5]
        self.bar_length_level_1 += right_variable_values[4]
        self.bar_length_level_1 += self.interior_part_length
        
        self.bar_offset_level_2 = -left_variable_values[3]
        self.bar_length_level_2 = left_variable_values[3]
        self.bar_length_level_2 += right_variable_values[2]
        self.bar_length_level_2 += self.interior_part_length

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
