# Initial development – Allbau Software GmbH, http://www.allplan-tools.de
from .BeamBarPlacementHelper import StirrupAreaSettings, BeamBarPlacementHelper
from AllbauLibrary.StdReinfShapeBuilder.ConcreteCoverProperties import ConcreteCoverProperties

class BeamSettings:
    def __init__(self, width, height, segment_height, length, build_ele):
        self.width = width
        self.height = height
        self.segment_height = segment_height
        self.length = length
        self.reinf_data = self.get_reinf_data(build_ele, length)
    
    def get_reinf_data(self, build_ele, segment_length):
        """
        Get reinforcement data from build_ele

        Args:

        Returns:
            dictionary of settings for one beam reinforcement
        """
        # Reinforcement Fields
        area_4_same_as_area_2 = build_ele.Area4SameAs2.value
        area_5_same_as_area_1 = build_ele.Area5SameAs1.value

        areas_data = []
        area1 = StirrupAreaSettings(build_ele.PlaceArea1.value, build_ele.LengthArea1.value,
                                                           build_ele.SpacingArea1.value, build_ele.DiameterArea1.value)
        area2 = StirrupAreaSettings(build_ele.PlaceArea2.value, build_ele.LengthArea2.value,
                                                           build_ele.SpacingArea2.value, build_ele.DiameterArea2.value)
        area3 = StirrupAreaSettings(build_ele.PlaceArea3.value, 0,
                                                           build_ele.SpacingArea3.value, build_ele.DiameterArea3.value)
        if area_4_same_as_area_2:
            area4 = area2
        else:
            area4 = StirrupAreaSettings(build_ele.PlaceArea4.value, build_ele.LengthArea4.value,
                                                               build_ele.SpacingArea4.value, build_ele.DiameterArea4.value)
        if area_5_same_as_area_1:
            area5 = area1
        else:
            area5 = StirrupAreaSettings(build_ele.PlaceArea5.value, build_ele.LengthArea5.value,
                                                               build_ele.SpacingArea5.value, build_ele.DiameterArea5.value)

        areas_data.append(area1)
        areas_data.append(area2)
        areas_data.append(area3)
        areas_data.append(area4)
        areas_data.append(area5)


        variable_values = []
        for i in range(1, 7):
            factor_abs_radiobutton = getattr(build_ele, "FactorAbsRadioButton" + str(i), None).value
            factor = getattr(build_ele, "FactorValue" + str(i), None).value
            absolute_value = getattr(build_ele, "AbsValue" + str(i), None).value
            variable_values.append(get_variable_value(self.length, factor_abs_radiobutton, factor, absolute_value))

        reinf_data = {
            # Beam fields
            "beam_length": segment_length,
            "beam_width": self.width,
            "beam_height": self.height,
            "segment_height": self.segment_height,

            #Variable values (factor or abs)
            "variable_values" : variable_values,

            # General fields
            "steel_grade": build_ele.ReinfSteelGrade.value,
            "concrete_grade": build_ele.ReinfConcreteGrade.value,
            "bending_roller": build_ele.ReinfBendingRoller.value,

            # Stirrup fields
            "stirrup_shape_type": build_ele.StirrupShapeType.value, # Closed, Open, Torsion
            "stirrup_cap_shape": build_ele.StirrupCapShape.value,
            "stirrup_areas_data": areas_data,

            "stirrup_concrete_cover_start": build_ele.StirrupConcreteCoverStart.value,
            "stirrup_concrete_cover_end": build_ele.StirrupConcreteCoverEnd.value,
            "stirrup_concrete_cover": ConcreteCoverProperties(build_ele.ConcreteCoverLeft.value, build_ele.ConcreteCoverRight.value,
                                                              build_ele.ConcreteCoverTop.value, build_ele.ConcreteCoverBottom.value),

            "stirrup_hook_length_start": build_ele.StirrupStartHookLength.value,
            "stirrup_hook_angle_start": build_ele.StirrupStartHookAngle.value,
            "stirrup_hook_length_end": build_ele.StirrupEndHookLength.value,
            "stirrup_hook_angle_end": build_ele.StirrupEndHookAngle.value,
            
            # Cap fields
            "stirrup_cap_start_lateral_length": build_ele.CapStirrupStartLateralLength.value,
            "stirrup_cap_end_lateral_length": build_ele.CapStirrupEndLateralLength.value,

            # Longitudinal bars
            # Bottom bars
            "long_bar_bot_1_layer" : build_ele.Layer_Long_Bottom.value,
            "long_bar_bot_1_num" : build_ele.CountLevBot1.value,
            "long_bar_bot_1_diameter" : build_ele.DiaLongLevBot1.value,
            "long_bar_use_long_lev_bot_2" : build_ele.Use_LongLevBot2.value,
            "long_bar_bot_2_num" : build_ele.CountLevBot2.value,
            "long_bar_bot_2_diameter" : build_ele.DiaLongLevBot2.value,
            "long_bar_bot_1_2_dist" : build_ele.DistLevBot1_2.value,
            "long_bar_bot_1_con_cov_start" : build_ele.ConCovStart_LevBot11.value,
            "long_bar_bot_2_con_cov_end" : build_ele.ConCovEnd_LevBot11.value,
            
            
            # Top bars
            "long_bar_top_1_layer" : build_ele.Layer_Long_Top.value,
            "long_bar_top_1_num" : build_ele.CountLevTop1.value,
            "long_bar_top_1_diameter" : build_ele.DiaLongLevTop1.value,
            "long_bar_use_long_lev_top_2" : build_ele.Use_LongLevTop2.value,
            "long_bar_top_2_num" : build_ele.CountLevTop2.value,
            "long_bar_top_2_diameter" : build_ele.DiaLongLevTop2.value,
            "long_bar_top_1_2_dist" : build_ele.DistLevTop1_2.value,
            "long_bar_top_1_con_cov_start" : build_ele.ConCovStart_LevTop11.value,
            "long_bar_top_2_con_cov_end" : build_ele.ConCovEnd_LevTop11.value, 
        }

        return reinf_data


def get_variable_value(beam_length, factor_abs_radiobutton, factor, absolute_value):
    if(factor_abs_radiobutton == 0):
        return beam_length / factor
    else:
        return absolute_value