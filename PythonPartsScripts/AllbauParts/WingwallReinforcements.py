import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_Reinforcement as AllplanReinf
import StdReinfShapeBuilder.LinearBarPlacementBuilder as LinearBarBuilder
from StdReinfShapeBuilder.RotationAngles import RotationAngles
from StdReinfShapeBuilder.ReinforcementShapeProperties import ReinforcementShapeProperties
from StdReinfShapeBuilder.ConcreteCoverProperties import ConcreteCoverProperties

from .WingwallGeometryHelper import calculate_distance_between_points_2D, calculate_distance_between_points_3D
from .WingwallReinforcementHelper import create_cutted_longitudinal_linear_placements_align_center, create_cutted_lshaped_linear_placements_align_from_start, create_longitudinal_linear_placements_align_center_by_polygon, create_longitudinal_linear_placements_align_center_by_polygon


from .WingwallShapeBuilder import WingwallShapeBuilder


class WingwallReinforcement:
    """
    Definition of class for Wingwall reinforcement
    """
    def __init__(self, wingwall):
        """
        Constructor

        Args:
            wingwall : Wingwall - Ref to caller
        """
        self.reinf_ele_list = []
        self.wingwall = wingwall

        # ----------------- common settings
        self.reinforcement_steel_grade = self.wingwall.build_ele.ReinforcementSteelGrade.value

        # ----------------- stem wall footer reinforcement
        self.stem_wall_footer_longitudinal_bar_diameter = self.wingwall.build_ele.StemwallFooterLongitudinalBarDiameter.value
        self.stem_wall_footer_longitudinal_horizontal_bar_spacing = self.wingwall.build_ele.StemwallFooterLongitudinalHorizontalBarSpacing.value
        self.stem_wall_footer_longitudinal_vertical_bar_spacing = self.wingwall.build_ele.StemwallFooterLongitudinalVerticalBarSpacing.value
        self.is_stem_wall_footer_longitudinal_hooks_included = self.wingwall.build_ele.IsStemwallFooterLongitudinalHooksIncluded.value
        self.stem_wall_footer_longitudinal_start_hook_length = self.wingwall.build_ele.StemwallFooterLongitudinalStartHookLength.value
        self.stem_wall_footer_longitudinal_start_hook_angle  = self.wingwall.build_ele.StemwallFooterLongitudinalStartHookAngle.value
        self.stem_wall_footer_longitudinal_end_hook_length  = self.wingwall.build_ele.StemwallFooterLongitudinalEndHookLength.value
        self.stem_wall_footer_longitudinal_end_hook_angle  = self.wingwall.build_ele.StemwallFooterLongitudinalEndHookAngle.value
        self.stem_wall_footer_longitudinal_top_concrete_cover = self.wingwall.build_ele.StemwallFooterLongitudinalTopConcreteCover.value
        self.stem_wall_footer_longitudinal_bottom_concrete_cover = self.wingwall.build_ele.StemwallFooterLongitudinalBottomConcreteCover.value
        self.stem_wall_footer_longitudinal_side_concrete_cover = self.wingwall.build_ele.StemwallFooterLongitudinalSideConcreteCover.value

        # ----------------- wingwall footer reinforcement
        self.wingwall_footer_longitudinal_bar_diameter = self.wingwall.build_ele.WingwallFooterLongitudinalBarDiameter.value
        self.wingwall_footer_longitudinal_horizontal_bar_spacing = self.wingwall.build_ele.WingwallFooterLongitudinalHorizontalBarSpacing.value
        self.wingwall_footer_longitudinal_vertical_bar_spacing = self.wingwall.build_ele.WingwallFooterLongitudinalVerticalBarSpacing.value
        self.is_wingwall_footer_longitudinal_hooks_included = self.wingwall.build_ele.IsWingwallFooterLongitudinalHooksIncluded.value
        self.wingwall_footer_longitudinal_start_hook_length = self.wingwall.build_ele.WingwallFooterLongitudinalStartHookLength.value
        self.wingwall_footer_longitudinal_start_hook_angle  = self.wingwall.build_ele.WingwallFooterLongitudinalStartHookAngle.value
        self.wingwall_footer_longitudinal_end_hook_length  = self.wingwall.build_ele.WingwallFooterLongitudinalEndHookLength.value
        self.wingwall_footer_longitudinal_end_hook_angle  = self.wingwall.build_ele.WingwallFooterLongitudinalEndHookAngle.value
        self.wingwall_footer_longitudinal_top_concrete_cover = self.wingwall.build_ele.WingwallFooterLongitudinalTopConcreteCover.value
        self.wingwall_footer_longitudinal_bottom_concrete_cover = self.wingwall.build_ele.WingwallFooterLongitudinalBottomConcreteCover.value
        self.wingwall_footer_longitudinal_side_concrete_cover = self.wingwall.build_ele.WingwallFooterLongitudinalSideConcreteCover.value

        # ----------------- stem wall L-shaped front reinforcement
        self.stem_wall_L_shaped_front_bar_diameter = self.wingwall.build_ele.StemwallLShapedFrontBarDiameter.value
        self.stem_wall_L_shaped_front_bar_spacing = self.wingwall.build_ele.StemwallLShapedFrontBarSpacing.value
        self.stem_wall_L_shaped_front_hook_length = self.wingwall.build_ele.StemwallLShapedFrontHookLength.value
        self.is_stem_wall_L_shaped_front_hooks_included = self.wingwall.build_ele.IsStemwallLShapedFrontHooksIncluded.value
        self.stem_wall_L_shaped_front_start_hook_length = self.wingwall.build_ele.StemwallLShapedFrontStartHookLength.value
        self.stem_wall_L_shaped_front_start_hook_angle  = self.wingwall.build_ele.StemwallLShapedFrontStartHookAngle.value
        self.stem_wall_L_shaped_front_end_hook_length  = self.wingwall.build_ele.StemwallLShapedFrontEndHookLength.value
        self.stem_wall_L_shaped_front_end_hook_angle  = self.wingwall.build_ele.StemwallLShapedFrontEndHookAngle.value
        self.stem_wall_L_shaped_front_top_concrete_cover = self.wingwall.build_ele.StemwallLShapedFrontTopConcreteCover.value
        self.stem_wall_L_shaped_front_bottom_concrete_cover = self.wingwall.build_ele.StemwallLShapedFrontBottomConcreteCover.value
        self.stem_wall_L_shaped_front_side_concrete_cover = self.wingwall.build_ele.StemwallLShapedFrontSideConcreteCover.value

        # ----------------- stem wall L-shaped back reinforcement
        self.stem_wall_L_shaped_back_bar_diameter = self.wingwall.build_ele.StemwallLShapedBackBarDiameter.value                            if self.wingwall.is_stem_wall_L_shaped_front_back_bars_different else self.stem_wall_L_shaped_front_bar_diameter
        self.stem_wall_L_shaped_back_bar_spacing = self.wingwall.build_ele.StemwallLShapedBackBarSpacing.value                              if self.wingwall.is_stem_wall_L_shaped_front_back_bars_different else self.stem_wall_L_shaped_front_bar_spacing
        self.stem_wall_L_shaped_back_hook_length = self.wingwall.build_ele.StemwallLShapedBackHookLength.value                              if self.wingwall.is_stem_wall_L_shaped_front_back_bars_different else self.stem_wall_L_shaped_front_hook_length
        self.is_stem_wall_L_shaped_back_hooks_included = self.wingwall.build_ele.IsStemwallLShapedBackHooksIncluded.value                   if self.wingwall.is_stem_wall_L_shaped_front_back_bars_different else self.is_stem_wall_L_shaped_front_hooks_included
        self.stem_wall_L_shaped_back_start_hook_length = self.wingwall.build_ele.StemwallLShapedBackStartHookLength.value                   if self.wingwall.is_stem_wall_L_shaped_front_back_bars_different else self.stem_wall_L_shaped_front_start_hook_length
        self.stem_wall_L_shaped_back_start_hook_angle  = self.wingwall.build_ele.StemwallLShapedBackStartHookAngle.value                    if self.wingwall.is_stem_wall_L_shaped_front_back_bars_different else self.stem_wall_L_shaped_front_start_hook_angle
        self.stem_wall_L_shaped_back_end_hook_length  = self.wingwall.build_ele.StemwallLShapedBackEndHookLength.value                      if self.wingwall.is_stem_wall_L_shaped_front_back_bars_different else self.stem_wall_L_shaped_front_end_hook_length
        self.stem_wall_L_shaped_back_end_hook_angle  = self.wingwall.build_ele.StemwallLShapedBackEndHookAngle.value                        if self.wingwall.is_stem_wall_L_shaped_front_back_bars_different else self.stem_wall_L_shaped_front_end_hook_angle
        self.stem_wall_L_shaped_back_top_concrete_cover = self.wingwall.build_ele.StemwallLShapedBackTopConcreteCover.value                 if self.wingwall.is_stem_wall_L_shaped_front_back_bars_different else self.stem_wall_L_shaped_front_top_concrete_cover
        self.stem_wall_L_shaped_back_bottom_concrete_cover = self.wingwall.build_ele.StemwallLShapedBackBottomConcreteCover.value           if self.wingwall.is_stem_wall_L_shaped_front_back_bars_different else self.stem_wall_L_shaped_front_bottom_concrete_cover
        self.stem_wall_L_shaped_back_side_concrete_cover = self.wingwall.build_ele.StemwallLShapedBackSideConcreteCover.value               if self.wingwall.is_stem_wall_L_shaped_front_back_bars_different else self.stem_wall_L_shaped_front_side_concrete_cover

        # ----------------- wingwall L-shaped front reinforcement
        self.wingwall_L_shaped_front_bar_diameter = self.wingwall.build_ele.WingwallLShapedFrontBarDiameter.value
        self.wingwall_L_shaped_front_bar_spacing = self.wingwall.build_ele.WingwallLShapedFrontBarSpacing.value
        self.wingwall_L_shaped_front_hook_length = self.wingwall.build_ele.WingwallLShapedFrontHookLength.value
        self.is_wingwall_L_shaped_front_hooks_included = self.wingwall.build_ele.IsWingwallLShapedFrontHooksIncluded.value
        self.wingwall_L_shaped_front_start_hook_length = self.wingwall.build_ele.WingwallLShapedFrontStartHookLength.value
        self.wingwall_L_shaped_front_start_hook_angle  = self.wingwall.build_ele.WingwallLShapedFrontStartHookAngle.value
        self.wingwall_L_shaped_front_end_hook_length  = self.wingwall.build_ele.WingwallLShapedFrontEndHookLength.value
        self.wingwall_L_shaped_front_end_hook_angle  = self.wingwall.build_ele.WingwallLShapedFrontEndHookAngle.value
        self.wingwall_L_shaped_front_top_concrete_cover = self.wingwall.build_ele.WingwallLShapedFrontTopConcreteCover.value
        self.wingwall_L_shaped_front_bottom_concrete_cover = self.wingwall.build_ele.WingwallLShapedFrontBottomConcreteCover.value
        self.wingwall_L_shaped_front_side_concrete_cover = self.wingwall.build_ele.WingwallLShapedFrontSideConcreteCover.value

        # ----------------- wingwall L-shaped back reinforcement
        self.wingwall_L_shaped_back_bar_diameter = self.wingwall.build_ele.WingwallLShapedBackBarDiameter.value                             if self.wingwall.is_wingwall_L_shaped_front_back_bars_different else self.wingwall_L_shaped_front_bar_diameter
        self.wingwall_L_shaped_back_bar_spacing = self.wingwall.build_ele.WingwallLShapedBackBarSpacing.value                               if self.wingwall.is_wingwall_L_shaped_front_back_bars_different else self.wingwall_L_shaped_front_bar_spacing
        self.wingwall_L_shaped_back_hook_length = self.wingwall.build_ele.WingwallLShapedBackHookLength.value                               if self.wingwall.is_wingwall_L_shaped_front_back_bars_different else self.wingwall_L_shaped_front_hook_length
        self.is_wingwall_L_shaped_back_hooks_included = self.wingwall.build_ele.IsWingwallLShapedBackHooksIncluded.value                    if self.wingwall.is_wingwall_L_shaped_front_back_bars_different else self.is_wingwall_L_shaped_front_hooks_included
        self.wingwall_L_shaped_back_start_hook_length = self.wingwall.build_ele.WingwallLShapedBackStartHookLength.value                    if self.wingwall.is_wingwall_L_shaped_front_back_bars_different else self.wingwall_L_shaped_front_start_hook_length
        self.wingwall_L_shaped_back_start_hook_angle  = self.wingwall.build_ele.WingwallLShapedBackStartHookAngle.value                     if self.wingwall.is_wingwall_L_shaped_front_back_bars_different else self.wingwall_L_shaped_front_start_hook_angle
        self.wingwall_L_shaped_back_end_hook_length  = self.wingwall.build_ele.WingwallLShapedBackEndHookLength.value                       if self.wingwall.is_wingwall_L_shaped_front_back_bars_different else self.wingwall_L_shaped_front_end_hook_length
        self.wingwall_L_shaped_back_end_hook_angle  = self.wingwall.build_ele.WingwallLShapedBackEndHookAngle.value                         if self.wingwall.is_wingwall_L_shaped_front_back_bars_different else self.wingwall_L_shaped_front_end_hook_angle
        self.wingwall_L_shaped_back_top_concrete_cover = self.wingwall.build_ele.WingwallLShapedBackTopConcreteCover.value                  if self.wingwall.is_wingwall_L_shaped_front_back_bars_different else self.wingwall_L_shaped_front_top_concrete_cover
        self.wingwall_L_shaped_back_bottom_concrete_cover = self.wingwall.build_ele.WingwallLShapedBackBottomConcreteCover.value            if self.wingwall.is_wingwall_L_shaped_front_back_bars_different else self.wingwall_L_shaped_front_bottom_concrete_cover
        self.wingwall_L_shaped_back_side_concrete_cover = self.wingwall.build_ele.WingwallLShapedBackSideConcreteCover.value                if self.wingwall.is_wingwall_L_shaped_front_back_bars_different else self.wingwall_L_shaped_front_side_concrete_cover

        # ----------------- stem wall longitudinal front reinforcement
        self.stem_wall_longitudinal_front_bar_diameter = self.wingwall.build_ele.StemwallLongitudinalFrontBarDiameter.value
        self.stem_wall_longitudinal_front_bar_spacing = self.wingwall.build_ele.StemwallLongitudinalFrontBarSpacing.value
        self.is_stem_wall_longitudinal_front_hooks_included = self.wingwall.build_ele.IsStemwallLongitudinalFrontHooksIncluded.value
        self.stem_wall_longitudinal_front_start_hook_length = self.wingwall.build_ele.StemwallLongitudinalFrontStartHookLength.value
        self.stem_wall_longitudinal_front_start_hook_angle  = self.wingwall.build_ele.StemwallLongitudinalFrontStartHookAngle.value
        self.stem_wall_longitudinal_front_end_hook_length  = self.wingwall.build_ele.StemwallLongitudinalFrontEndHookLength.value
        self.stem_wall_longitudinal_front_end_hook_angle  = self.wingwall.build_ele.StemwallLongitudinalFrontEndHookAngle.value
        self.stem_wall_longitudinal_front_top_concrete_cover = self.wingwall.build_ele.StemwallLongitudinalFrontTopConcreteCover.value
        self.stem_wall_longitudinal_front_bottom_concrete_cover = self.wingwall.build_ele.StemwallLongitudinalFrontBottomConcreteCover.value
        self.stem_wall_longitudinal_front_side_concrete_cover = self.wingwall.build_ele.StemwallLongitudinalFrontSideConcreteCover.value

        # ----------------- stem wall longitudinal back reinforcement
        self.stem_wall_longitudinal_back_bar_diameter = self.wingwall.build_ele.StemwallLongitudinalBackBarDiameter.value                           if self.wingwall.is_stem_wall_longitudinal_front_back_bars_different else self.stem_wall_longitudinal_front_bar_diameter
        self.stem_wall_longitudinal_back_bar_spacing = self.wingwall.build_ele.StemwallLongitudinalBackBarSpacing.value                             if self.wingwall.is_stem_wall_longitudinal_front_back_bars_different else self.stem_wall_longitudinal_front_bar_spacing
        self.is_stem_wall_longitudinal_back_hooks_included = self.wingwall.build_ele.IsStemwallLongitudinalBackHooksIncluded.value                  if self.wingwall.is_stem_wall_longitudinal_front_back_bars_different else self.is_stem_wall_longitudinal_front_hooks_included
        self.stem_wall_longitudinal_back_start_hook_length = self.wingwall.build_ele.StemwallLongitudinalBackStartHookLength.value                  if self.wingwall.is_stem_wall_longitudinal_front_back_bars_different else self.stem_wall_longitudinal_front_start_hook_length
        self.stem_wall_longitudinal_back_start_hook_angle  = self.wingwall.build_ele.StemwallLongitudinalBackStartHookAngle.value                   if self.wingwall.is_stem_wall_longitudinal_front_back_bars_different else self.stem_wall_longitudinal_front_start_hook_angle
        self.stem_wall_longitudinal_back_end_hook_length  = self.wingwall.build_ele.StemwallLongitudinalBackEndHookLength.value                     if self.wingwall.is_stem_wall_longitudinal_front_back_bars_different else self.stem_wall_longitudinal_front_end_hook_length
        self.stem_wall_longitudinal_back_end_hook_angle  = self.wingwall.build_ele.StemwallLongitudinalBackEndHookAngle.value                       if self.wingwall.is_stem_wall_longitudinal_front_back_bars_different else self.stem_wall_longitudinal_front_end_hook_angle
        self.stem_wall_longitudinal_back_top_concrete_cover = self.wingwall.build_ele.StemwallLongitudinalBackTopConcreteCover.value                if self.wingwall.is_stem_wall_longitudinal_front_back_bars_different else self.stem_wall_longitudinal_front_top_concrete_cover
        self.stem_wall_longitudinal_back_bottom_concrete_cover = self.wingwall.build_ele.StemwallLongitudinalBackBottomConcreteCover.value          if self.wingwall.is_stem_wall_longitudinal_front_back_bars_different else self.stem_wall_longitudinal_front_bottom_concrete_cover
        self.stem_wall_longitudinal_back_side_concrete_cover = self.wingwall.build_ele.StemwallLongitudinalBackSideConcreteCover.value              if self.wingwall.is_stem_wall_longitudinal_front_back_bars_different else self.stem_wall_longitudinal_front_side_concrete_cover

        # ----------------- wingwall longitudinal front reinforcement
        self.wingwall_longitudinal_front_bar_diameter = self.wingwall.build_ele.WingwallLongitudinalFrontBarDiameter.value
        self.wingwall_longitudinal_front_bar_spacing = self.wingwall.build_ele.WingwallLongitudinalFrontBarSpacing.value
        self.is_wingwall_longitudinal_front_hooks_included = self.wingwall.build_ele.IsWingwallLongitudinalFrontHooksIncluded.value
        self.wingwall_longitudinal_front_start_hook_length = self.wingwall.build_ele.WingwallLongitudinalFrontStartHookLength.value
        self.wingwall_longitudinal_front_start_hook_angle  = self.wingwall.build_ele.WingwallLongitudinalFrontStartHookAngle.value
        self.wingwall_longitudinal_front_end_hook_length  = self.wingwall.build_ele.WingwallLongitudinalFrontEndHookLength.value
        self.wingwall_longitudinal_front_end_hook_angle  = self.wingwall.build_ele.WingwallLongitudinalFrontEndHookAngle.value
        self.wingwall_longitudinal_front_top_concrete_cover = self.wingwall.build_ele.WingwallLongitudinalFrontTopConcreteCover.value
        self.wingwall_longitudinal_front_bottom_concrete_cover = self.wingwall.build_ele.WingwallLongitudinalFrontBottomConcreteCover.value
        self.wingwall_longitudinal_front_side_concrete_cover = self.wingwall.build_ele.WingwallLongitudinalFrontSideConcreteCover.value

        # ----------------- wingwall longitudinal back reinforcement
        self.wingwall_longitudinal_back_bar_diameter = self.wingwall.build_ele.WingwallLongitudinalBackBarDiameter.value                            if self.wingwall.is_wingwall_longitudinal_front_back_bars_different else self.wingwall_longitudinal_front_bar_diameter
        self.wingwall_longitudinal_back_bar_spacing = self.wingwall.build_ele.WingwallLongitudinalBackBarSpacing.value                              if self.wingwall.is_wingwall_longitudinal_front_back_bars_different else self.wingwall_longitudinal_front_bar_spacing
        self.is_wingwall_longitudinal_back_hooks_included = self.wingwall.build_ele.IsWingwallLongitudinalBackHooksIncluded.value                   if self.wingwall.is_wingwall_longitudinal_front_back_bars_different else self.is_wingwall_longitudinal_front_hooks_included
        self.wingwall_longitudinal_back_start_hook_length = self.wingwall.build_ele.WingwallLongitudinalBackStartHookLength.value                   if self.wingwall.is_wingwall_longitudinal_front_back_bars_different else self.wingwall_longitudinal_front_start_hook_length
        self.wingwall_longitudinal_back_start_hook_angle  = self.wingwall.build_ele.WingwallLongitudinalBackStartHookAngle.value                    if self.wingwall.is_wingwall_longitudinal_front_back_bars_different else self.wingwall_longitudinal_front_start_hook_angle
        self.wingwall_longitudinal_back_end_hook_length  = self.wingwall.build_ele.WingwallLongitudinalBackEndHookLength.value                      if self.wingwall.is_wingwall_longitudinal_front_back_bars_different else self.wingwall_longitudinal_front_end_hook_length
        self.wingwall_longitudinal_back_end_hook_angle  = self.wingwall.build_ele.WingwallLongitudinalBackEndHookAngle.value                        if self.wingwall.is_wingwall_longitudinal_front_back_bars_different else self.wingwall_longitudinal_front_end_hook_angle
        self.wingwall_longitudinal_back_top_concrete_cover = self.wingwall.build_ele.WingwallLongitudinalBackTopConcreteCover.value                 if self.wingwall.is_wingwall_longitudinal_front_back_bars_different else self.wingwall_longitudinal_front_top_concrete_cover
        self.wingwall_longitudinal_back_bottom_concrete_cover = self.wingwall.build_ele.WingwallLongitudinalBackBottomConcreteCover.value           if self.wingwall.is_wingwall_longitudinal_front_back_bars_different else self.wingwall_longitudinal_front_bottom_concrete_cover
        self.wingwall_longitudinal_back_side_concrete_cover = self.wingwall.build_ele.WingwallLongitudinalBackSideConcreteCover.value               if self.wingwall.is_wingwall_longitudinal_front_back_bars_different else self.wingwall_longitudinal_front_side_concrete_cover

        # ----------------- stem wall coping stirrup reinforcement
        self.stem_wall_coping_stirrup_bar_diameter = self.wingwall.build_ele.StemwallCopingStirrupBarDiameter.value
        self.stem_wall_coping_stirrup_bar_spacing = self.wingwall.build_ele.StemwallCopingStirrupBarSpacing.value
        self.is_stem_wall_coping_stirrup_closed = self.wingwall.build_ele.IsStemwallCopingStirrupClosed.value
        self.is_stem_wall_coping_stirrup_hooks_included = self.wingwall.build_ele.IsStemwallCopingStirrupHooksIncluded.value
        self.stem_wall_coping_stirrup_start_hook_length = self.wingwall.build_ele.StemwallCopingStirrupStartHookLength.value
        self.stem_wall_coping_stirrup_start_hook_angle  = self.wingwall.build_ele.StemwallCopingStirrupStartHookAngle.value
        self.stem_wall_coping_stirrup_end_hook_length  = self.wingwall.build_ele.StemwallCopingStirrupEndHookLength.value
        self.stem_wall_coping_stirrup_end_hook_angle  = self.wingwall.build_ele.StemwallCopingStirrupEndHookAngle.value
        self.stem_wall_coping_stirrup_top_concrete_cover = self.wingwall.build_ele.StemwallCopingStirrupTopConcreteCover.value
        self.stem_wall_coping_stirrup_bottom_concrete_cover = self.wingwall.build_ele.StemwallCopingStirrupBottomConcreteCover.value
        self.stem_wall_coping_stirrup_side_concrete_cover = self.wingwall.build_ele.StemwallCopingStirrupSideConcreteCover.value

        # ----------------- wingwall coping stirrup reinforcement
        self.wingwall_coping_stirrup_bar_diameter = self.wingwall.build_ele.WingwallCopingStirrupBarDiameter.value
        self.wingwall_coping_stirrup_bar_spacing = self.wingwall.build_ele.WingwallCopingStirrupBarSpacing.value
        self.is_wingwall_coping_stirrup_closed = self.wingwall.build_ele.IsWingwallCopingStirrupClosed.value
        self.is_wingwall_coping_stirrup_hooks_included = self.wingwall.build_ele.IsWingwallCopingStirrupHooksIncluded.value
        self.wingwall_coping_stirrup_start_hook_length = self.wingwall.build_ele.WingwallCopingStirrupStartHookLength.value
        self.wingwall_coping_stirrup_start_hook_angle  = self.wingwall.build_ele.WingwallCopingStirrupStartHookAngle.value
        self.wingwall_coping_stirrup_end_hook_length  = self.wingwall.build_ele.WingwallCopingStirrupEndHookLength.value
        self.wingwall_coping_stirrup_end_hook_angle  = self.wingwall.build_ele.WingwallCopingStirrupEndHookAngle.value
        self.wingwall_coping_stirrup_top_concrete_cover = self.wingwall.build_ele.WingwallCopingStirrupTopConcreteCover.value
        self.wingwall_coping_stirrup_bottom_concrete_cover = self.wingwall.build_ele.WingwallCopingStirrupBottomConcreteCover.value
        self.wingwall_coping_stirrup_side_concrete_cover = self.wingwall.build_ele.WingwallCopingStirrupSideConcreteCover.value

        # ----------------- stem wall coping longitudinal reinforcement
        self.stem_wall_coping_longitudinal_bar_diameter = self.wingwall.build_ele.StemwallCopingLongitudinalBarDiameter.value
        self.is_stem_wall_coping_longitudinal_hooks_included = self.wingwall.build_ele.IsStemwallCopingLongitudinalHooksIncluded.value
        self.stem_wall_coping_longitudinal_start_hook_length = self.wingwall.build_ele.StemwallCopingLongitudinalStartHookLength.value
        self.stem_wall_coping_longitudinal_start_hook_angle  = self.wingwall.build_ele.StemwallCopingLongitudinalStartHookAngle.value
        self.stem_wall_coping_longitudinal_end_hook_length  = self.wingwall.build_ele.StemwallCopingLongitudinalEndHookLength.value
        self.stem_wall_coping_longitudinal_end_hook_angle  = self.wingwall.build_ele.StemwallCopingLongitudinalEndHookAngle.value
        self.stem_wall_coping_longitudinal_top_concrete_cover = self.wingwall.build_ele.StemwallCopingLongitudinalTopConcreteCover.value
        self.stem_wall_coping_longitudinal_bottom_concrete_cover = self.wingwall.build_ele.StemwallCopingLongitudinalBottomConcreteCover.value
        self.stem_wall_coping_longitudinal_side_concrete_cover = self.wingwall.build_ele.StemwallCopingLongitudinalSideConcreteCover.value

        # ----------------- wingwall coping longitudinal reinforcement
        self.wingwall_coping_longitudinal_bar_diameter = self.wingwall.build_ele.WingwallCopingLongitudinalBarDiameter.value
        self.is_wingwall_coping_longitudinal_hooks_included = self.wingwall.build_ele.IsWingwallCopingLongitudinalHooksIncluded.value
        self.wingwall_coping_longitudinal_start_hook_length = self.wingwall.build_ele.WingwallCopingLongitudinalStartHookLength.value
        self.wingwall_coping_longitudinal_start_hook_angle  = self.wingwall.build_ele.WingwallCopingLongitudinalStartHookAngle.value
        self.wingwall_coping_longitudinal_end_hook_length  = self.wingwall.build_ele.WingwallCopingLongitudinalEndHookLength.value
        self.wingwall_coping_longitudinal_end_hook_angle  = self.wingwall.build_ele.WingwallCopingLongitudinalEndHookAngle.value
        self.wingwall_coping_longitudinal_top_concrete_cover = self.wingwall.build_ele.WingwallCopingLongitudinalTopConcreteCover.value
        self.wingwall_coping_longitudinal_bottom_concrete_cover = self.wingwall.build_ele.WingwallCopingLongitudinalBottomConcreteCover.value
        self.wingwall_coping_longitudinal_side_concrete_cover = self.wingwall.build_ele.WingwallCopingLongitudinalSideConcreteCover.value

        self.bending_roller = 4.0
        self.concrete_grade = -1

    def create_reinforcement(self):
        """
        Returns:
            AllplanReinf.BarPlacement list - generate wingwall PP reinforcement
        """
        if self.wingwall.is_reinforcement_included:

            if self.wingwall.is_stem_wall_longitudinal_front_reinforcement_included:
                self.reinf_ele_list.extend(self.__create_stem_wall_front_longitudinal_reinforcement())

            if self.wingwall.is_stem_wall_longitudinal_back_reinforcement_included:
                self.reinf_ele_list.extend(self.__create_stem_wall_back_longitudinal_reinforcement())

            if self.wingwall.is_wingwall_longitudinal_front_reinforcement_included:
                self.reinf_ele_list.extend(self.__create_wingwall_front_longitudinal_reinforcement())

            if self.wingwall.is_wingwall_longitudinal_back_reinforcement_included:
                self.reinf_ele_list.extend(self.__create_wingwall_back_longitudinal_reinforcement())

            if self.wingwall.is_stem_wall_L_shaped_front_reinforcement_included:
                self.reinf_ele_list.extend(self.__create_stem_wall_front_L_shaped_reinforcement())

            if self.wingwall.is_stem_wall_L_shaped_back_reinforcement_included:
                self.reinf_ele_list.extend(self.__create_stem_wall_back_L_shaped_reinforcement())

            if self.wingwall.is_wingwall_L_shaped_front_reinforcement_included:
                self.reinf_ele_list.extend(self.__create_wingwall_front_L_shaped_reinforcement())

            if self.wingwall.is_wingwall_L_shaped_back_reinforcement_included:
                self.reinf_ele_list.extend(self.__create_wingwall_back_L_shaped_reinforcement())

            if self.wingwall.is_stem_wall_footer_longitudinal_reinforcement_included:
                self.reinf_ele_list.extend(self.__create_stem_wall_footer_longitudinal_reinforcement())

            if self.wingwall.is_wingwall_footer_longitudinal_reinforcement_included:
                self.reinf_ele_list.extend(self.__create_wingwall_footer_longitudinal_reinforcement())

            if self.wingwall.is_stem_wall_coping_stirrup_reinforcement_included:
                self.reinf_ele_list.extend(self.__create_stem_wall_coping_stirrup_reinforcement())

            if self.wingwall.is_wingwall_coping_stirrup_reinforcement_included:
                self.reinf_ele_list.extend(self.__create_wingwall_coping_stirrup_reinforcement())

            if self.wingwall.is_stem_wall_coping_longitudinal_reinforcement_included:
                self.reinf_ele_list.extend(self.__create_stem_wall_coping_longitudinal_reinforcement())

            if self.wingwall.is_wingwall_coping_longitudinal_reinforcement_included:
                self.reinf_ele_list.extend(self.__create_wingwall_coping_longitudinal_reinforcement())

    def __create_stem_wall_front_L_shaped_reinforcement(self):
        """
        Returns:
            AllplanReinf.BarPlacement list - stem wall L-shaped front reinforcement
        """
        reinforcement = []

        shape_props_front_lshaped = ReinforcementShapeProperties.rebar(self.stem_wall_L_shaped_front_bar_diameter,
                                                                       self.bending_roller,
                                                                       self.reinforcement_steel_grade,
                                                                       -1,
                                                                       AllplanReinf.BendingShapeType.LShapedBar)

        cover_props_front_lshaped = ConcreteCoverProperties(0,
                                                            0,
                                                            self.stem_wall_L_shaped_front_top_concrete_cover,
                                                            self.stem_wall_L_shaped_front_bottom_concrete_cover)

        shape_front_lshaped = WingwallShapeBuilder.create_l_shape_with_hooks(self.stem_wall_L_shaped_front_hook_length,
                                                                            self.wingwall.footer_depth + self.wingwall.wall_height,
                                                                            RotationAngles(90, 0, 0),
                                                                            shape_props_front_lshaped,
                                                                            cover_props_front_lshaped,
                                                                            self.is_stem_wall_L_shaped_front_hooks_included,
                                                                            self.stem_wall_L_shaped_front_start_hook_length,
                                                                            self.stem_wall_L_shaped_front_end_hook_length,
                                                                            self.stem_wall_L_shaped_front_start_hook_angle,
                                                                            self.stem_wall_L_shaped_front_end_hook_angle * -1.0)

        reinforcement.append(LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(self.wingwall.stem_wall_L_shaped_bars_position,
                                                                                    shape_front_lshaped,
                                                                                    AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_Start'].X, self.wingwall.wall_key_points['Left_Start'].Y, 0) - self.wingwall.stem_perpendicular_direction * (self.stem_wall_L_shaped_front_hook_length - self.stem_wall_L_shaped_front_bar_diameter / 2) + self.wingwall.stem_perpendicular_direction * self.stem_wall_L_shaped_front_side_concrete_cover + self.wingwall.stem_direction * self.stem_wall_L_shaped_front_side_concrete_cover,
                                                                                    AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_Stem_Start'].X, self.wingwall.wall_key_points['Left_Stem_Start'].Y, 0) - self.wingwall.stem_perpendicular_direction * (self.stem_wall_L_shaped_front_hook_length - self.stem_wall_L_shaped_front_bar_diameter / 2) + self.wingwall.stem_perpendicular_direction * self.stem_wall_L_shaped_front_side_concrete_cover - self.wingwall.stem_direction * self.stem_wall_L_shaped_front_side_concrete_cover,
                                                                                    0,
                                                                                    0,
                                                                                    self.stem_wall_L_shaped_front_bar_spacing,
                                                                                    LinearBarBuilder.StartEndPlacementRule.AdditionalCoverRight))

        return reinforcement

    def __create_stem_wall_back_L_shaped_reinforcement(self):
        """
        Returns:
            AllplanReinf.BarPlacement list - stem wall L-shaped back reinforcement
        """
        reinforcement = []

        shape_props_back_lshaped = ReinforcementShapeProperties.rebar(self.stem_wall_L_shaped_back_bar_diameter,
                                                                      self.bending_roller,
                                                                      self.reinforcement_steel_grade,
                                                                      -1,
                                                                      AllplanReinf.BendingShapeType.LShapedBar)

        cover_props_back_lshaped = ConcreteCoverProperties(0,
                                                           0,
                                                           self.stem_wall_L_shaped_back_top_concrete_cover,
                                                           self.stem_wall_L_shaped_back_bottom_concrete_cover)

        shape_back_lshaped = WingwallShapeBuilder.create_l_shape_with_hooks(self.stem_wall_L_shaped_back_hook_length,
                                                                            self.wingwall.footer_depth + self.wingwall.wall_height,
                                                                            RotationAngles(90, 0, 180),
                                                                            shape_props_back_lshaped,
                                                                            cover_props_back_lshaped,
                                                                            self.is_stem_wall_L_shaped_back_hooks_included,
                                                                            self.stem_wall_L_shaped_back_start_hook_length,
                                                                            self.stem_wall_L_shaped_back_end_hook_length,
                                                                            self.stem_wall_L_shaped_back_start_hook_angle,
                                                                            self.stem_wall_L_shaped_back_end_hook_angle * -1.0)

        reinforcement.append(LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(self.wingwall.stem_wall_L_shaped_bars_position,
                                                                                    shape_back_lshaped,
                                                                                    AllplanGeo.Point3D(self.wingwall.wall_key_points['Right_Start'].X, self.wingwall.wall_key_points['Right_Start'].Y, 0) + self.wingwall.stem_perpendicular_direction * (self.stem_wall_L_shaped_back_hook_length - self.stem_wall_L_shaped_back_bar_diameter / 2) - self.wingwall.stem_perpendicular_direction * self.stem_wall_L_shaped_back_side_concrete_cover + self.wingwall.stem_direction * self.stem_wall_L_shaped_back_side_concrete_cover,
                                                                                    AllplanGeo.Point3D(self.wingwall.wall_key_points['Right_Stem_Start'].X, self.wingwall.wall_key_points['Right_Stem_Start'].Y, 0) + self.wingwall.stem_perpendicular_direction * (self.stem_wall_L_shaped_back_hook_length - self.stem_wall_L_shaped_back_bar_diameter / 2) - self.wingwall.stem_perpendicular_direction * self.stem_wall_L_shaped_back_side_concrete_cover - self.wingwall.stem_direction * self.stem_wall_L_shaped_back_side_concrete_cover,
                                                                                    0,
                                                                                    0,
                                                                                    self.stem_wall_L_shaped_back_bar_spacing,
                                                                                    LinearBarBuilder.StartEndPlacementRule.AdditionalCoverRight))

        return reinforcement

    def __create_stem_wall_front_longitudinal_reinforcement(self):
        """
        Returns:
            AllplanReinf.BarPlacement list - stem wall longitudinal front reinforcement
        """
        reinforcement = []


        shape_props_front_longitudinal = ReinforcementShapeProperties.rebar(self.stem_wall_longitudinal_front_bar_diameter,
                                                                      self.bending_roller,
                                                                      self.reinforcement_steel_grade, -1,
                                                                      AllplanReinf.BendingShapeType.LongitudinalBar)

        cover_props_front_longitudinal = ConcreteCoverProperties.all(self.stem_wall_longitudinal_front_side_concrete_cover)

        shape_front_longitudinal = WingwallShapeBuilder.create_longitudinal_shape_with_user_hooks(calculate_distance_between_points_2D(self.wingwall.wall_key_points['Left_Start'], self.wingwall.wall_key_points['Left_Stem_Start']),
                                                                                                 RotationAngles(0, 0, -90),
                                                                                                 shape_props_front_longitudinal,
                                                                                                 cover_props_front_longitudinal,
                                                                                                 self.is_stem_wall_longitudinal_front_hooks_included,
                                                                                                 self.stem_wall_longitudinal_front_start_hook_length,
                                                                                                 self.stem_wall_longitudinal_front_end_hook_length,
                                                                                                 self.stem_wall_longitudinal_front_start_hook_angle,
                                                                                                 self.stem_wall_longitudinal_front_end_hook_angle)

        reinforcement.append(LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(self.wingwall.stem_wall_longitudinal_bars_position,
                                                                                            shape_front_longitudinal,
                                                                                            AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_Start'].X,0, self.wingwall.footer_depth),
                                                                                            AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_Stem_Start'].X,0, self.wingwall.footer_depth + self.wingwall.wall_height),
                                                                                            self.stem_wall_longitudinal_front_bottom_concrete_cover,
                                                                                            self.stem_wall_longitudinal_front_top_concrete_cover,
                                                                                            self.stem_wall_longitudinal_front_bar_spacing))

        return reinforcement

    def __create_stem_wall_back_longitudinal_reinforcement(self):
        """
        Returns:
            AllplanReinf.BarPlacement list - stem wall longitudinal back reinforcement
        """
        reinforcement = []


        shape_props_back_longitudinal = ReinforcementShapeProperties.rebar(self.stem_wall_longitudinal_back_bar_diameter,
                                                                           self.bending_roller,
                                                                           self.reinforcement_steel_grade, -1,
                                                                           AllplanReinf.BendingShapeType.LongitudinalBar)

        cover_props_back_longitudinal = ConcreteCoverProperties.all(self.stem_wall_longitudinal_back_side_concrete_cover)

        shape_back_longitudinal = WingwallShapeBuilder.create_longitudinal_shape_with_user_hooks(calculate_distance_between_points_2D(self.wingwall.wall_key_points['Left_Start'], self.wingwall.wall_key_points['Left_Stem_Start']),
                                                                                                RotationAngles(0, 180, 90),
                                                                                                shape_props_back_longitudinal,
                                                                                                cover_props_back_longitudinal,
                                                                                                self.is_stem_wall_longitudinal_back_hooks_included,
                                                                                                self.stem_wall_longitudinal_back_start_hook_length,
                                                                                                self.stem_wall_longitudinal_back_end_hook_length,
                                                                                                self.stem_wall_longitudinal_back_start_hook_angle,
                                                                                                self.stem_wall_longitudinal_back_end_hook_angle)

        reinforcement.append(LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(self.wingwall.stem_wall_longitudinal_bars_position,
                                                                                            shape_back_longitudinal,
                                                                                            AllplanGeo.Point3D(self.wingwall.wall_key_points['Right_Start'].X,0, self.wingwall.footer_depth),
                                                                                            AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_Stem_Start'].X,0, self.wingwall.footer_depth + self.wingwall.wall_height) + self.wingwall.stem_perpendicular_direction * self.wingwall.wall_thickness,
                                                                                            self.stem_wall_longitudinal_back_bottom_concrete_cover,
                                                                                            self.stem_wall_longitudinal_back_top_concrete_cover,
                                                                                            self.stem_wall_longitudinal_back_bar_spacing))

        return reinforcement

    def __create_stem_wall_coping_longitudinal_reinforcement(self):
        """
        Returns:
            AllplanReinf.BarPlacement list - stem wall coping longitudinal reinforcement
        """
        reinforcement = []

        shape_props_longitudinal = ReinforcementShapeProperties.rebar(self.stem_wall_coping_longitudinal_bar_diameter, self.bending_roller,
                                            self.reinforcement_steel_grade, -1,
                                            AllplanReinf.BendingShapeType.LongitudinalBar)

        #region Stem part

        #Left

        shape_longitudinal_stem_left = WingwallShapeBuilder.create_longitudinal_shape_with_user_hooks(calculate_distance_between_points_2D(self.wingwall.wall_key_points['Left_Coping_Start'], self.wingwall.wall_key_points['Left_Coping_Stem_Start']),
                                                                    RotationAngles(0, 0, -90),
                                                                    shape_props_longitudinal,
                                                                    ConcreteCoverProperties.all(self.stem_wall_coping_longitudinal_side_concrete_cover),
                                                                    self.is_stem_wall_coping_longitudinal_hooks_included,
                                                                    self.stem_wall_coping_longitudinal_start_hook_length,
                                                                    self.stem_wall_coping_longitudinal_end_hook_length,
                                                                    self.stem_wall_coping_longitudinal_start_hook_angle,
                                                                    self.stem_wall_coping_longitudinal_end_hook_angle)

        reinforcement.append(LinearBarBuilder.create_linear_bar_placement_from_to_by_count(self.wingwall.stem_wall_coping_longitudinal_bars_position,
                                                                                            shape_longitudinal_stem_left,
                                                                                            AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_Coping_Start'].X,0, self.wingwall.footer_depth + self.wingwall.wall_height - self.wingwall.wall_coping_height),
                                                                                            AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_Coping_Stem_Start'].X,0, self.wingwall.footer_depth + self.wingwall.wall_height),
                                                                                            self.stem_wall_coping_longitudinal_bottom_concrete_cover,
                                                                                            self.stem_wall_coping_longitudinal_top_concrete_cover,
                                                                                            2))

        #Right

        shape_longitudinal_stem_right = WingwallShapeBuilder.create_longitudinal_shape_with_user_hooks(calculate_distance_between_points_2D(self.wingwall.wall_key_points['Right_Start'], self.wingwall.wall_key_points['Right_Stem_Start']),
                                                                    RotationAngles(0, 0, -90),
                                                                    shape_props_longitudinal,
                                                                    ConcreteCoverProperties(self.stem_wall_coping_longitudinal_side_concrete_cover,
                                                                                            self.stem_wall_coping_longitudinal_side_concrete_cover,
                                                                                            self.stem_wall_coping_longitudinal_side_concrete_cover,
                                                                                            -self.stem_wall_coping_longitudinal_side_concrete_cover),
                                                                    self.is_stem_wall_coping_longitudinal_hooks_included,
                                                                    self.stem_wall_coping_longitudinal_start_hook_length,
                                                                    self.stem_wall_coping_longitudinal_end_hook_length,
                                                                    self.stem_wall_coping_longitudinal_start_hook_angle * -1.0,
                                                                    self.stem_wall_coping_longitudinal_end_hook_angle * -1.0)

        reinforcement.append(LinearBarBuilder.create_linear_bar_placement_from_to_by_count(self.wingwall.stem_wall_coping_longitudinal_bars_position,
                                                                                            shape_longitudinal_stem_right,
                                                                                            AllplanGeo.Point3D(self.wingwall.wall_key_points['Right_Start'].X,0, self.wingwall.footer_depth + self.wingwall.wall_height - self.wingwall.wall_coping_height),
                                                                                            AllplanGeo.Point3D(self.wingwall.wall_key_points['Right_Start'].X,0, self.wingwall.footer_depth + self.wingwall.wall_height),
                                                                                            self.stem_wall_coping_longitudinal_bottom_concrete_cover,
                                                                                            self.stem_wall_coping_longitudinal_top_concrete_cover,
                                                                                            2))

        #endregion

        return reinforcement

    def __create_wingwall_coping_longitudinal_reinforcement(self):
        """
        Returns:
            AllplanReinf.BarPlacement list - wingwall coping longitudinal reinforcement
        """
        reinforcement = []


        shape_props_longitudinal = ReinforcementShapeProperties.rebar(self.wingwall_coping_longitudinal_bar_diameter, self.bending_roller,
                                            self.reinforcement_steel_grade, -1,
                                            AllplanReinf.BendingShapeType.LongitudinalBar)

        #Wingwall Stem

        #Left
        shape_longitudinal_wstem_left = WingwallShapeBuilder.create_longitudinal_shape_with_user_hooks(calculate_distance_between_points_2D(self.wingwall.wall_key_points['Left_Coping_Stem_Start'], self.wingwall.wall_key_points['Left_Coping_Stem_End']),
                                                                    RotationAngles(0, 0, 360 - self.wingwall.skew_wingwall_angle),
                                                                    shape_props_longitudinal,
                                                                    ConcreteCoverProperties.all(self.wingwall_coping_longitudinal_side_concrete_cover),
                                                                    self.is_wingwall_coping_longitudinal_hooks_included,
                                                                    self.wingwall_coping_longitudinal_start_hook_length,
                                                                    self.wingwall_coping_longitudinal_end_hook_length,
                                                                    self.wingwall_coping_longitudinal_start_hook_angle,
                                                                    self.wingwall_coping_longitudinal_end_hook_angle)

        reinforcement.append(LinearBarBuilder.create_linear_bar_placement_from_to_by_count(self.wingwall.wingwall_coping_longitudinal_bars_position_last,
                                                                                            shape_longitudinal_wstem_left,
                                                                                            AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_Coping_Stem_Start'].X,self.wingwall.wall_key_points['Left_Coping_Stem_Start'].Y, self.wingwall.footer_depth + self.wingwall.wall_height - self.wingwall.wall_coping_height),
                                                                                            AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_Coping_Stem_Start'].X,self.wingwall.wall_key_points['Left_Coping_Stem_Start'].Y, self.wingwall.footer_depth + self.wingwall.wall_height),
                                                                                            self.wingwall_coping_longitudinal_bottom_concrete_cover,
                                                                                            self.wingwall_coping_longitudinal_top_concrete_cover,
                                                                                            2))
        #Right
        shape_longitudinal_wstem_right = WingwallShapeBuilder.create_longitudinal_shape_with_user_hooks(calculate_distance_between_points_2D(self.wingwall.wall_key_points['Right_Stem_Start'], self.wingwall.wall_key_points['Right_Stem_End']),
                                                                    RotationAngles(0, 0, 360 - self.wingwall.skew_wingwall_angle),
                                                                    shape_props_longitudinal,
                                                                    ConcreteCoverProperties(self.wingwall_coping_longitudinal_side_concrete_cover,
                                                                                            self.wingwall_coping_longitudinal_side_concrete_cover,
                                                                                            self.wingwall_coping_longitudinal_side_concrete_cover,
                                                                                            -self.wingwall_coping_longitudinal_side_concrete_cover),
                                                                    self.is_wingwall_coping_longitudinal_hooks_included,
                                                                    self.wingwall_coping_longitudinal_start_hook_length,
                                                                    self.wingwall_coping_longitudinal_end_hook_length,
                                                                    self.wingwall_coping_longitudinal_start_hook_angle * -1.0,
                                                                    self.wingwall_coping_longitudinal_end_hook_angle * -1.0)

        reinforcement.append(LinearBarBuilder.create_linear_bar_placement_from_to_by_count(self.wingwall.wingwall_coping_longitudinal_bars_position,
                                                                                            shape_longitudinal_wstem_right,
                                                                                            AllplanGeo.Point3D(self.wingwall.wall_key_points['Right_Stem_Start'].X,self.wingwall.wall_key_points['Right_Stem_Start'].Y, self.wingwall.footer_depth + self.wingwall.wall_height - self.wingwall.wall_coping_height),
                                                                                            AllplanGeo.Point3D(self.wingwall.wall_key_points['Right_Stem_Start'].X,self.wingwall.wall_key_points['Right_Stem_Start'].Y, self.wingwall.footer_depth + self.wingwall.wall_height),
                                                                                            self.wingwall_coping_longitudinal_bottom_concrete_cover,
                                                                                            self.wingwall_coping_longitudinal_top_concrete_cover,
                                                                                            2))


        #Wingwall

        #Bottom bar reinforcement



        #Left

        shape_longitudinal_w_bottom_left = WingwallShapeBuilder.create_longitudinal_shape_with_user_hooks(
                                                                                        calculate_distance_between_points_3D(
                                                                                        AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_Coping_Stem_End'].X,self.wingwall.wall_key_points['Left_Coping_Stem_End'].Y, self.wingwall.footer_depth + self.wingwall.wall_height - self.wingwall.wall_coping_height),
                                                                                        AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_Coping_End'].X,self.wingwall.wall_key_points['Left_Coping_End'].Y, self.wingwall.footer_depth + self.wingwall.wall_height_end - self.wingwall.wall_coping_height)),
                                                                                        RotationAngles(0, self.wingwall.wingwall_oz_angle, 360 - self.wingwall.skew_wingwall_angle),
                                                                                        shape_props_longitudinal,
                                                                                        ConcreteCoverProperties.all(self.wingwall_coping_longitudinal_side_concrete_cover),
                                                                                        self.is_wingwall_coping_longitudinal_hooks_included,
                                                                                        self.wingwall_coping_longitudinal_start_hook_length,
                                                                                        self.wingwall_coping_longitudinal_end_hook_length,
                                                                                        self.wingwall_coping_longitudinal_start_hook_angle,
                                                                                        self.wingwall_coping_longitudinal_end_hook_angle)

        reinforcement.append(LinearBarBuilder.create_linear_bar_placement_from_to_by_count(self.wingwall.wingwall_coping_longitudinal_bars_position,
                                                                                            shape_longitudinal_w_bottom_left,
                                                                                            AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_Coping_Stem_End'].X,self.wingwall.wall_key_points['Left_Coping_Stem_End'].Y, self.wingwall.footer_depth + self.wingwall.wall_height - self.wingwall.wall_coping_height),
                                                                                            AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_Coping_Stem_End'].X,self.wingwall.wall_key_points['Left_Coping_Stem_End'].Y, self.wingwall.footer_depth + self.wingwall.wall_height),
                                                                                            self.wingwall_coping_longitudinal_bottom_concrete_cover,
                                                                                            self.wingwall_coping_longitudinal_top_concrete_cover,
                                                                                            1))

        #Right

        shape_longitudinal_w_bottom_right = WingwallShapeBuilder.create_longitudinal_shape_with_user_hooks(
                                                                                        calculate_distance_between_points_3D(
                                                                                        AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_Coping_Stem_End'].X,self.wingwall.wall_key_points['Left_Coping_Stem_End'].Y, self.wingwall.footer_depth + self.wingwall.wall_height - self.wingwall.wall_coping_height),
                                                                                        AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_Coping_End'].X,self.wingwall.wall_key_points['Left_Coping_End'].Y, self.wingwall.footer_depth + self.wingwall.wall_height_end - self.wingwall.wall_coping_height)),
                                                                                        RotationAngles(0, self.wingwall.wingwall_oz_angle, 360 - self.wingwall.skew_wingwall_angle),
                                                                                        shape_props_longitudinal,
                                                                                        ConcreteCoverProperties(self.wingwall_coping_longitudinal_side_concrete_cover,
                                                                                                                self.wingwall_coping_longitudinal_side_concrete_cover,
                                                                                                                self.wingwall_coping_longitudinal_side_concrete_cover,
                                                                                                                -self.wingwall_coping_longitudinal_side_concrete_cover),
                                                                                        self.is_wingwall_coping_longitudinal_hooks_included,
                                                                                        self.wingwall_coping_longitudinal_start_hook_length,
                                                                                        self.wingwall_coping_longitudinal_end_hook_length,
                                                                                        self.wingwall_coping_longitudinal_start_hook_angle * -1.0,
                                                                                        self.wingwall_coping_longitudinal_end_hook_angle * -1.00)

        reinforcement.append(LinearBarBuilder.create_linear_bar_placement_from_to_by_count(self.wingwall.wingwall_coping_longitudinal_bars_position,
                                                                                            shape_longitudinal_w_bottom_right,
                                                                                            AllplanGeo.Point3D(self.wingwall.wall_key_points['Right_Stem_End'].X,self.wingwall.wall_key_points['Right_Stem_End'].Y, self.wingwall.footer_depth + self.wingwall.wall_height - self.wingwall.wall_coping_height),
                                                                                            AllplanGeo.Point3D(self.wingwall.wall_key_points['Right_Stem_End'].X,self.wingwall.wall_key_points['Right_Stem_End'].Y, self.wingwall.footer_depth + self.wingwall.wall_height),
                                                                                            self.wingwall_coping_longitudinal_bottom_concrete_cover,
                                                                                            self.wingwall_coping_longitudinal_top_concrete_cover,
                                                                                            1))

        #Top bar reinforcement

        #Left

        shape_longitudinal_w_top_left = WingwallShapeBuilder.create_longitudinal_shape_with_user_hooks(
                                                                                        calculate_distance_between_points_3D(
                                                                                        AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_Coping_Stem_End'].X,self.wingwall.wall_key_points['Left_Coping_Stem_End'].Y, self.wingwall.footer_depth + self.wingwall.wall_height - self.wingwall.wall_coping_height),
                                                                                        AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_Coping_End'].X,self.wingwall.wall_key_points['Left_Coping_End'].Y, self.wingwall.footer_depth + self.wingwall.wall_height_end - self.wingwall.wall_coping_height)) + self.wingwall.wall_coping_overhang,
                                                                                        RotationAngles(0, self.wingwall.wingwall_oz_angle, 360 - self.wingwall.skew_wingwall_angle),
                                                                                        shape_props_longitudinal,
                                                                                        ConcreteCoverProperties.all(self.wingwall_coping_longitudinal_side_concrete_cover),
                                                                                        self.is_wingwall_coping_longitudinal_hooks_included,
                                                                                        self.wingwall_coping_longitudinal_start_hook_length,
                                                                                        self.wingwall_coping_longitudinal_end_hook_length,
                                                                                        self.wingwall_coping_longitudinal_start_hook_angle,
                                                                                        self.wingwall_coping_longitudinal_end_hook_angle)

        reinforcement.append(LinearBarBuilder.create_linear_bar_placement_from_to_by_count(self.wingwall.wingwall_coping_longitudinal_bars_position,
                                                                                            shape_longitudinal_w_top_left,
                                                                                            AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_Coping_Stem_End'].X,self.wingwall.wall_key_points['Left_Coping_Stem_End'].Y, self.wingwall.footer_depth + self.wingwall.wall_height),
                                                                                            AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_Coping_Stem_End'].X,self.wingwall.wall_key_points['Left_Coping_Stem_End'].Y, self.wingwall.footer_depth + self.wingwall.wall_height - self.wingwall.wall_coping_height),
                                                                                            self.wingwall_coping_longitudinal_bottom_concrete_cover,
                                                                                            self.wingwall_coping_longitudinal_top_concrete_cover,
                                                                                            1))

        #Right

        shape_longitudinal_w_top_right = WingwallShapeBuilder.create_longitudinal_shape_with_user_hooks(
                                                                                        calculate_distance_between_points_3D(
                                                                                        AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_Coping_Stem_End'].X,self.wingwall.wall_key_points['Left_Coping_Stem_End'].Y, self.wingwall.footer_depth + self.wingwall.wall_height - self.wingwall.wall_coping_height),
                                                                                        AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_Coping_End'].X,self.wingwall.wall_key_points['Left_Coping_End'].Y, self.wingwall.footer_depth + self.wingwall.wall_height_end - self.wingwall.wall_coping_height)) + self.wingwall.wall_coping_overhang,
                                                                                        RotationAngles(0, self.wingwall.wingwall_oz_angle, 360 - self.wingwall.skew_wingwall_angle),
                                                                                        shape_props_longitudinal,
                                                                                        ConcreteCoverProperties(self.wingwall_coping_longitudinal_side_concrete_cover,
                                                                                                                self.wingwall_coping_longitudinal_side_concrete_cover,
                                                                                                                self.wingwall_coping_longitudinal_side_concrete_cover,
                                                                                                                -self.wingwall_coping_longitudinal_side_concrete_cover),
                                                                                        self.is_wingwall_coping_longitudinal_hooks_included,
                                                                                        self.wingwall_coping_longitudinal_start_hook_length,
                                                                                        self.wingwall_coping_longitudinal_end_hook_length,
                                                                                        self.wingwall_coping_longitudinal_start_hook_angle * -1.0,
                                                                                        self.wingwall_coping_longitudinal_end_hook_angle * -1.0)

        reinforcement.append(LinearBarBuilder.create_linear_bar_placement_from_to_by_count(self.wingwall.wingwall_coping_longitudinal_bars_position,
                                                                                            shape_longitudinal_w_top_right,
                                                                                            AllplanGeo.Point3D(self.wingwall.wall_key_points['Right_Stem_End'].X,self.wingwall.wall_key_points['Right_Stem_End'].Y, self.wingwall.footer_depth + self.wingwall.wall_height),
                                                                                            AllplanGeo.Point3D(self.wingwall.wall_key_points['Right_Stem_End'].X,self.wingwall.wall_key_points['Right_Stem_End'].Y, self.wingwall.footer_depth + self.wingwall.wall_height - self.wingwall.wall_coping_height),
                                                                                            self.wingwall_coping_longitudinal_bottom_concrete_cover,
                                                                                            self.wingwall_coping_longitudinal_top_concrete_cover,
                                                                                            1))



        return reinforcement

    def __create_stem_wall_coping_stirrup_reinforcement(self):
        """
        Returns:
            AllplanReinf.BarPlacement list - stem wall coping stirrup reinforcement
        """
        reinforcement = []

        #Don't create if wall_coping_height less than (stem_wall_coping_stirrup_top_concrete_cover + stem_wall_coping_stirrup_bottom_concrete_cover)
        if self.wingwall.wall_coping_height <= (self.stem_wall_coping_stirrup_top_concrete_cover + self.stem_wall_coping_stirrup_bottom_concrete_cover):
            return reinforcement

        if self.is_stem_wall_coping_stirrup_closed:
            shape_props_stirrup = ReinforcementShapeProperties.rebar(self.stem_wall_coping_stirrup_bar_diameter,
                                                                     self.bending_roller,
                                                                     self.reinforcement_steel_grade,
                                                                     -1,
                                                                     AllplanReinf.BendingShapeType.Stirrup)
        else:
            shape_props_stirrup = ReinforcementShapeProperties.rebar(self.stem_wall_coping_stirrup_bar_diameter,
                                                                     self.bending_roller,
                                                                     self.reinforcement_steel_grade,
                                                                     -1,
                                                                     AllplanReinf.BendingShapeType.OpenStirrup)

        cover_props_stirrup = ConcreteCoverProperties(self.stem_wall_coping_stirrup_top_concrete_cover,
                                                      self.stem_wall_coping_stirrup_bottom_concrete_cover,
                                                      self.stem_wall_coping_stirrup_side_concrete_cover,
                                                      self.stem_wall_coping_stirrup_side_concrete_cover)

        #region Stem part

        if self.is_stem_wall_coping_stirrup_closed:
            shape_stirrup_stem_part = WingwallShapeBuilder.create_stirrup_with_user_hooks(self.wingwall.wall_coping_height,
                                                                                         self.wingwall.wall_thickness + self.wingwall.wall_coping_overhang,
                                                                                         RotationAngles(90, 90 , 0),
                                                                                         shape_props_stirrup,
                                                                                         cover_props_stirrup,
                                                                                         AllplanReinf.StirrupType.Normal,
                                                                                         True,
                                                                                         self.stem_wall_coping_stirrup_start_hook_length,
                                                                                         self.stem_wall_coping_stirrup_start_hook_angle,
                                                                                         self.stem_wall_coping_stirrup_end_hook_length,
                                                                                         self.stem_wall_coping_stirrup_end_hook_angle)
        else:
            shape_stirrup_stem_part = WingwallShapeBuilder.create_open_stirrup_with_user_hooks(self.wingwall.wall_coping_height,
                                                                              self.wingwall.wall_thickness + self.wingwall.wall_coping_overhang,
                                                                              RotationAngles(90, 90, 0),
                                                                              shape_props_stirrup,
                                                                              cover_props_stirrup,
                                                                              self.is_stem_wall_coping_stirrup_hooks_included,
                                                                              self.stem_wall_coping_stirrup_start_hook_length,
                                                                              self.stem_wall_coping_stirrup_end_hook_length,
                                                                              self.stem_wall_coping_stirrup_start_hook_angle,
                                                                              self.stem_wall_coping_stirrup_end_hook_angle)

        reinforcement.append (LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                self.wingwall.stem_wall_coping_stirrup_bars_position,
                shape_stirrup_stem_part,
                AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_Coping_Start'].X, self.wingwall.wall_key_points['Left_Coping_Start'].Y, self.wingwall.footer_depth + self.wingwall.wall_height),
                AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_Coping_Start'].X, self.wingwall.wall_key_points['Left_Stem_Start'].Y, self.wingwall.footer_depth + self.wingwall.wall_height),
                self.stem_wall_coping_stirrup_side_concrete_cover,
                self.stem_wall_coping_stirrup_side_concrete_cover,
                self.stem_wall_coping_stirrup_bar_spacing, LinearBarBuilder.StartEndPlacementRule.AdditionalCoverRight))

        #endregion

        return reinforcement

    def __create_wingwall_coping_stirrup_reinforcement(self):
        """
        Returns:
            AllplanReinf.BarPlacement list - wingwall coping stirrup reinforcement
        """
        reinforcement = []

        #Don't create if wall_coping_height less than (wingwall_coping_stirrup_bottom_concrete_cover_coping_stirrup_top_concrete_cover + wingwall_coping_stirrup_bottom_concrete_cover_coping_stirrup_bottom_concrete_cover)
        if self.wingwall.wall_coping_height <= (self.wingwall_coping_stirrup_top_concrete_cover + self.wingwall_coping_stirrup_bottom_concrete_cover):
            return reinforcement

        if self.is_wingwall_coping_stirrup_closed:
            shape_props_stirrup = ReinforcementShapeProperties.rebar(self.wingwall_coping_stirrup_bar_diameter,
                                                                      self.bending_roller,
                                                                      self.reinforcement_steel_grade,
                                                                      -1,
                                                                      AllplanReinf.BendingShapeType.Stirrup)
        else:
            shape_props_stirrup = ReinforcementShapeProperties.rebar(self.wingwall_coping_stirrup_bar_diameter,
                                                                      self.bending_roller,
                                                                      self.reinforcement_steel_grade,
                                                                      -1,
                                                                      AllplanReinf.BendingShapeType.OpenStirrup)

        cover_props_stirrup = ConcreteCoverProperties(self.wingwall_coping_stirrup_top_concrete_cover,
                                                      self.wingwall_coping_stirrup_bottom_concrete_cover,
                                                      self.wingwall_coping_stirrup_side_concrete_cover,
                                                      self.wingwall_coping_stirrup_side_concrete_cover)

        #region Wingwall part

        if self.is_wingwall_coping_stirrup_closed:
            shape_stirrup_wingwall_part = WingwallShapeBuilder.create_stirrup_with_user_hooks(self.wingwall.wall_coping_height,
                                                                                         self.wingwall.wall_thickness + self.wingwall.wall_coping_overhang,
                                                                                         RotationAngles(90, 90 , 90 - self.wingwall.skew_wingwall_angle),
                                                                                         shape_props_stirrup,
                                                                                         cover_props_stirrup,
                                                                                         AllplanReinf.StirrupType.Normal,
                                                                                         True,
                                                                                         self.wingwall_coping_stirrup_start_hook_length,
                                                                                         self.wingwall_coping_stirrup_start_hook_angle,
                                                                                         self.wingwall_coping_stirrup_end_hook_length,
                                                                                         self.wingwall_coping_stirrup_end_hook_angle)
        else:
            shape_stirrup_wingwall_part = WingwallShapeBuilder.create_open_stirrup_with_user_hooks(self.wingwall.wall_coping_height,
                                                                                  self.wingwall.wall_thickness + self.wingwall.wall_coping_overhang,
                                                                                  RotationAngles(90, 90, 90 - self.wingwall.skew_wingwall_angle),
                                                                                  shape_props_stirrup,
                                                                                  cover_props_stirrup,
                                                                                  self.is_wingwall_coping_stirrup_hooks_included,
                                                                                  self.wingwall_coping_stirrup_start_hook_length,
                                                                                  self.wingwall_coping_stirrup_end_hook_length,
                                                                                  self.wingwall_coping_stirrup_start_hook_angle,
                                                                                  self.wingwall_coping_stirrup_end_hook_angle)

        #Wingwall Stem
        reinforcement.append (LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                self.wingwall.wingwall_coping_stirrup_bars_position_last,
                shape_stirrup_wingwall_part,
                AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_Coping_Stem_Start'].X, self.wingwall.wall_key_points['Left_Coping_Stem_Start'].Y, self.wingwall.footer_depth + self.wingwall.wall_height),
                AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_Coping_Stem_End'].X, self.wingwall.wall_key_points['Left_Coping_Stem_End'].Y, self.wingwall.footer_depth + self.wingwall.wall_height),
                self.wingwall_coping_stirrup_side_concrete_cover,
                self.wingwall_coping_stirrup_side_concrete_cover,
                self.wingwall_coping_stirrup_bar_spacing, LinearBarBuilder.StartEndPlacementRule.AdditionalCoverRight))

        #Wingwall
        reinforcement.append (LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                self.wingwall.wingwall_coping_stirrup_bars_position,
                shape_stirrup_wingwall_part,
                AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_Coping_End'].X, self.wingwall.wall_key_points['Left_Coping_End'].Y, self.wingwall.footer_depth + self.wingwall.wall_height_end),
                AllplanGeo.Point3D(self.wingwall.wall_key_points['Right_Stem_End'].X, self.wingwall.wall_key_points['Right_Stem_End'].Y, self.wingwall.footer_depth + self.wingwall.wall_height) - self.wingwall.wingwall_perpendicular_direction * (self.wingwall.wall_thickness + self.wingwall.wall_coping_overhang),
                self.wingwall_coping_stirrup_side_concrete_cover,
                self.wingwall_coping_stirrup_side_concrete_cover,
                self.wingwall_coping_stirrup_bar_spacing, LinearBarBuilder.StartEndPlacementRule.AdditionalCoverRight))

        #endregion

        return reinforcement

    def __create_stem_wall_footer_longitudinal_reinforcement(self):
        """
        Returns:
            AllplanReinf.BarPlacement list - stem wall footer longitudinal reinforcement
        """
        reinforcement = []

        if self.wingwall.footer_key_points['Left_Start'].Y - self.wingwall.footer_key_points['Left_Middle'].Y <= 0:
            return reinforcement

        shape_props = ReinforcementShapeProperties.rebar(self.stem_wall_footer_longitudinal_bar_diameter,
                                                         self.bending_roller,
                                                         self.reinforcement_steel_grade,
                                                         -1,
                                                         AllplanReinf.BendingShapeType.LongitudinalBar)

        #region Bottom

        #region Vertical

        cover_props_bottom_vertical = ConcreteCoverProperties.left_right_bottom(self.stem_wall_footer_longitudinal_side_concrete_cover,
                                                                                self.stem_wall_footer_longitudinal_side_concrete_cover,
                                                                                -self.stem_wall_footer_longitudinal_bottom_concrete_cover - self.stem_wall_footer_longitudinal_bar_diameter)

        shape_bottom_vertical = WingwallShapeBuilder.create_longitudinal_shape_with_user_hooks(calculate_distance_between_points_2D(self.wingwall.footer_key_points['Left_Start'], self.wingwall.footer_key_points['Left_Middle']),
                                                                                              RotationAngles(90, 180, 90),
                                                                                              shape_props,
                                                                                              cover_props_bottom_vertical,
                                                                                              self.is_stem_wall_footer_longitudinal_hooks_included,
                                                                                              self.stem_wall_footer_longitudinal_start_hook_length,
                                                                                              self.stem_wall_footer_longitudinal_end_hook_length,
                                                                                              self.stem_wall_footer_longitudinal_start_hook_angle * -1.0,
                                                                                              self.stem_wall_footer_longitudinal_end_hook_angle * -1.0)

        reinforcement.append(LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(self.wingwall.stem_wall_footer_longitudinal_bars_position,
                                                                                          shape_bottom_vertical,
                                                                                          AllplanGeo.Point3D(self.wingwall.footer_key_points['Left_Start'].X,self.wingwall.footer_key_points['Left_Start'].Y,0),
                                                                                          AllplanGeo.Point3D(self.wingwall.footer_key_points['Right_Start'].X,self.wingwall.footer_key_points['Right_Start'].Y,0),
                                                                                          self.stem_wall_footer_longitudinal_side_concrete_cover,
                                                                                          self.stem_wall_footer_longitudinal_side_concrete_cover,
                                                                                          self.stem_wall_footer_longitudinal_vertical_bar_spacing))

        #endregion

        #region Horizontal

        cover_props_bottom_horizontal = ConcreteCoverProperties.left_right_bottom(self.stem_wall_footer_longitudinal_side_concrete_cover,
                                                                                  self.stem_wall_footer_longitudinal_side_concrete_cover,
                                                                                  -self.stem_wall_footer_longitudinal_bottom_concrete_cover)

        shape_bottom_horizontal = WingwallShapeBuilder.create_longitudinal_shape_with_user_hooks(calculate_distance_between_points_2D(self.wingwall.footer_key_points['Left_Start'], self.wingwall.footer_key_points['Right_Start']),
                                                                                                RotationAngles(90, 180, 180),
                                                                                                shape_props,
                                                                                                cover_props_bottom_horizontal,
                                                                                                self.is_stem_wall_footer_longitudinal_hooks_included,
                                                                                                self.stem_wall_footer_longitudinal_start_hook_length,
                                                                                                self.stem_wall_footer_longitudinal_end_hook_length,
                                                                                                self.stem_wall_footer_longitudinal_start_hook_angle * -1.0,
                                                                                                self.stem_wall_footer_longitudinal_end_hook_angle * -1.0)

        reinforcement.append(LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(self.wingwall.stem_wall_footer_longitudinal_bars_position,
                                                                                          shape_bottom_horizontal,
                                                                                          AllplanGeo.Point3D(self.wingwall.footer_key_points['Left_Start'].X,self.wingwall.footer_key_points['Left_Start'].Y,0),
                                                                                          AllplanGeo.Point3D(self.wingwall.footer_key_points['Left_Middle'].X,self.wingwall.footer_key_points['Left_Middle'].Y,0),
                                                                                          self.stem_wall_footer_longitudinal_side_concrete_cover,
                                                                                          self.stem_wall_footer_longitudinal_side_concrete_cover,
                                                                                          self.stem_wall_footer_longitudinal_horizontal_bar_spacing))
        #endregion

        #endregion

        #region Top

        #region Vertical

        cover_props_top_vertical = ConcreteCoverProperties.left_right_bottom(self.stem_wall_footer_longitudinal_side_concrete_cover,
                                                                             self.stem_wall_footer_longitudinal_side_concrete_cover,
                                                                             -self.wingwall.footer_depth + self.stem_wall_footer_longitudinal_top_concrete_cover + self.stem_wall_footer_longitudinal_bar_diameter * 2)

        shape_top_vertical = WingwallShapeBuilder.create_longitudinal_shape_with_user_hooks(calculate_distance_between_points_2D(self.wingwall.footer_key_points['Left_Start'], self.wingwall.footer_key_points['Left_Middle']),
                                                                                      RotationAngles(90, 180, 90),
                                                                                      shape_props,
                                                                                      cover_props_top_vertical,
                                                                                      self.is_stem_wall_footer_longitudinal_hooks_included,
                                                                                      self.stem_wall_footer_longitudinal_start_hook_length,
                                                                                      self.stem_wall_footer_longitudinal_end_hook_length,
                                                                                      self.stem_wall_footer_longitudinal_start_hook_angle,
                                                                                      self.stem_wall_footer_longitudinal_end_hook_angle)

        reinforcement.append(LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(self.wingwall.stem_wall_footer_longitudinal_bars_position,
                                                                                          shape_top_vertical,
                                                                                          AllplanGeo.Point3D(self.wingwall.footer_key_points['Left_Start'].X,self.wingwall.footer_key_points['Left_Start'].Y,0),
                                                                                          AllplanGeo.Point3D(self.wingwall.footer_key_points['Right_Start'].X,self.wingwall.footer_key_points['Right_Start'].Y,0),
                                                                                          self.stem_wall_footer_longitudinal_side_concrete_cover,
                                                                                          self.stem_wall_footer_longitudinal_side_concrete_cover,
                                                                                          self.stem_wall_footer_longitudinal_vertical_bar_spacing))
        #endregion

        #region Horizontal

        cover_props_top_horizontal = ConcreteCoverProperties.left_right_bottom(self.stem_wall_footer_longitudinal_side_concrete_cover,
                                                                               self.stem_wall_footer_longitudinal_side_concrete_cover,
                                                                               -self.wingwall.footer_depth + self.stem_wall_footer_longitudinal_top_concrete_cover + self.stem_wall_footer_longitudinal_bar_diameter)

        shape_top_horizontal = WingwallShapeBuilder.create_longitudinal_shape_with_user_hooks(calculate_distance_between_points_2D(self.wingwall.footer_key_points['Left_Start'], self.wingwall.footer_key_points['Right_Start']),
                                                                                        RotationAngles(90, 180, 180),
                                                                                        shape_props,
                                                                                        cover_props_top_horizontal,
                                                                                        self.is_stem_wall_footer_longitudinal_hooks_included,
                                                                                        self.stem_wall_footer_longitudinal_start_hook_length,
                                                                                        self.stem_wall_footer_longitudinal_end_hook_length,
                                                                                        self.stem_wall_footer_longitudinal_start_hook_angle,
                                                                                        self.stem_wall_footer_longitudinal_end_hook_angle)

        reinforcement.append(LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(self.wingwall.stem_wall_footer_longitudinal_bars_position,
                                                                                          shape_top_horizontal,
                                                                                          AllplanGeo.Point3D(self.wingwall.footer_key_points['Left_Start'].X,self.wingwall.footer_key_points['Left_Start'].Y,0),
                                                                                          AllplanGeo.Point3D(self.wingwall.footer_key_points['Left_Middle'].X,self.wingwall.footer_key_points['Left_Middle'].Y,0),
                                                                                          self.stem_wall_footer_longitudinal_side_concrete_cover,
                                                                                          self.stem_wall_footer_longitudinal_side_concrete_cover,
                                                                                          self.stem_wall_footer_longitudinal_horizontal_bar_spacing))
        #endregion

        #endregion

        return reinforcement

    def __create_wingwall_front_longitudinal_reinforcement(self):
        """
        Returns:
            AllplanReinf.BarPlacement list - wingwall longitudinal front reinforcement
        """

        reinforcement  = []

        if self.wingwall.wall_height_end >= self.wingwall.wall_height:
            reinforcement = create_cutted_longitudinal_linear_placements_align_center(self.wingwall.wingwall_longitudinal_bars_position,
                                                                                      self.wingwall.wingwall_longitudinal_bars_position_first,
                                                                            self.wingwall.wingwall_length,
                                                                            AllplanGeo.Vector2D(self.wingwall.wall_key_points['Left_End'], self.wingwall.wall_key_points['Left_Stem_Start']),
                                                                            self.wingwall_longitudinal_front_bar_spacing,
                                                                            self.wingwall_longitudinal_front_bar_diameter,
                                                                            ConcreteCoverProperties(self.wingwall_longitudinal_front_side_concrete_cover,
                                                                                                    -self.wingwall_longitudinal_front_side_concrete_cover,
                                                                                                    self.wingwall_longitudinal_front_top_concrete_cover,
                                                                                                    self.wingwall_longitudinal_front_bottom_concrete_cover),
                                                                            self.reinforcement_steel_grade,
                                                                            self.concrete_grade,
                                                                            self.is_wingwall_longitudinal_front_hooks_included,
                                                                            self.wingwall_longitudinal_front_start_hook_length,
                                                                            self.wingwall_longitudinal_front_end_hook_length,
                                                                            self.wingwall_longitudinal_front_start_hook_angle * -1.0,
                                                                            self.wingwall_longitudinal_front_end_hook_angle * -1.0,
                                                                            AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_End'].X,self.wingwall.wall_key_points['Left_End'].Y, self.wingwall.footer_depth),
                                                                            AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_End'].X,self.wingwall.wall_key_points['Left_End'].Y, self.wingwall.footer_depth + self.wingwall.wall_height_end),
                                                                            AllplanGeo.Line3D(
                                                                                    AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_Stem_End'].X,self.wingwall.wall_key_points['Left_Stem_End'].Y, self.wingwall.footer_depth + self.wingwall.wall_height),
                                                                                    AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_End'].X,self.wingwall.wall_key_points['Left_End'].Y, self.wingwall.footer_depth + self.wingwall.wall_height_end)),
                                                                            self.wingwall.wingwall_coping_perpendicular_direction)
        else:
            reinforcement = create_cutted_longitudinal_linear_placements_align_center(self.wingwall.wingwall_longitudinal_bars_position,
                                                                                      self.wingwall.wingwall_longitudinal_bars_position_first,
                                                                            self.wingwall.wingwall_length,
                                                                            AllplanGeo.Vector2D(self.wingwall.wall_key_points['Left_Stem_Start'], self.wingwall.wall_key_points['Left_End']),
                                                                            self.wingwall_longitudinal_front_bar_spacing,
                                                                            self.wingwall_longitudinal_front_bar_diameter,
                                                                            ConcreteCoverProperties(self.wingwall_longitudinal_front_side_concrete_cover,
                                                                                                    self.wingwall_longitudinal_front_side_concrete_cover,
                                                                                                    self.wingwall_longitudinal_front_top_concrete_cover,
                                                                                                    self.wingwall_longitudinal_front_bottom_concrete_cover),
                                                                            self.reinforcement_steel_grade,
                                                                            self.concrete_grade,
                                                                            self.is_wingwall_longitudinal_front_hooks_included,
                                                                            self.wingwall_longitudinal_front_start_hook_length,
                                                                            self.wingwall_longitudinal_front_end_hook_length,
                                                                            self.wingwall_longitudinal_front_start_hook_angle,
                                                                            self.wingwall_longitudinal_front_end_hook_angle,
                                                                            AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_Stem_Start'].X,self.wingwall.wall_key_points['Left_Stem_Start'].Y, self.wingwall.footer_depth),
                                                                            AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_Stem_Start'].X,self.wingwall.wall_key_points['Left_Stem_Start'].Y, self.wingwall.footer_depth + self.wingwall.wall_height),
                                                                            AllplanGeo.Line3D(
                                                                                    AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_Stem_End'].X,self.wingwall.wall_key_points['Left_Stem_End'].Y, self.wingwall.footer_depth + self.wingwall.wall_height),
                                                                                    AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_End'].X,self.wingwall.wall_key_points['Left_End'].Y, self.wingwall.footer_depth + self.wingwall.wall_height_end)),
                                                                            self.wingwall.wingwall_coping_perpendicular_direction)

        return reinforcement

    def __create_wingwall_back_longitudinal_reinforcement(self):
        """
        Returns:
            AllplanReinf.BarPlacement list - wingwall longitudinal back reinforcement
        """

        reinforcement = []

        if self.wingwall.wall_height_end >= self.wingwall.wall_height:
            reinforcement = create_cutted_longitudinal_linear_placements_align_center(self.wingwall.wingwall_longitudinal_bars_position,
                                                                                      self.wingwall.wingwall_longitudinal_bars_position_first,
                                                                        self.wingwall.wingwall_length,
                                                                        AllplanGeo.Vector2D(self.wingwall.wall_key_points['Left_End'], self.wingwall.wall_key_points['Left_Stem_Start']),
                                                                        self.wingwall_longitudinal_back_bar_spacing,
                                                                        self.wingwall_longitudinal_back_bar_diameter,
                                                                        ConcreteCoverProperties(
                                                                            self.wingwall_longitudinal_back_side_concrete_cover,
                                                                            self.wingwall_longitudinal_back_side_concrete_cover,
                                                                            self.wingwall_longitudinal_back_top_concrete_cover,
                                                                            self.wingwall_longitudinal_back_bottom_concrete_cover),
                                                                        self.reinforcement_steel_grade,
                                                                        self.concrete_grade,
                                                                        self.is_wingwall_longitudinal_back_hooks_included,
                                                                        self.wingwall_longitudinal_back_start_hook_length,
                                                                        self.wingwall_longitudinal_back_end_hook_length,
                                                                        self.wingwall_longitudinal_back_start_hook_angle,
                                                                        self.wingwall_longitudinal_back_end_hook_angle,
                                                                        AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_End'].X,self.wingwall.wall_key_points['Left_End'].Y, self.wingwall.footer_depth) + self.wingwall.wingwall_perpendicular_direction * self.wingwall.wall_thickness,
                                                                        AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_End'].X,self.wingwall.wall_key_points['Left_End'].Y, self.wingwall.footer_depth + self.wingwall.wall_height_end) + self.wingwall.wingwall_perpendicular_direction * self.wingwall.wall_thickness,
                                                                        AllplanGeo.Line3D(
                                                                                AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_Stem_End'].X,self.wingwall.wall_key_points['Left_Stem_End'].Y, self.wingwall.footer_depth + self.wingwall.wall_height) + self.wingwall.wingwall_perpendicular_direction * self.wingwall.wall_thickness,
                                                                                AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_End'].X,self.wingwall.wall_key_points['Left_End'].Y, self.wingwall.footer_depth + self.wingwall.wall_height_end) + self.wingwall.wingwall_perpendicular_direction * self.wingwall.wall_thickness),
                                                                        self.wingwall.wingwall_coping_perpendicular_direction)
        else:
            reinforcement = create_cutted_longitudinal_linear_placements_align_center(self.wingwall.wingwall_longitudinal_bars_position,
                                                                                      self.wingwall.wingwall_longitudinal_bars_position_first,
                                                                        self.wingwall.wingwall_length,
                                                                        AllplanGeo.Vector2D(self.wingwall.wall_key_points['Left_Stem_Start'], self.wingwall.wall_key_points['Left_End']),
                                                                        self.wingwall_longitudinal_back_bar_spacing,
                                                                        self.wingwall_longitudinal_back_bar_diameter,
                                                                        ConcreteCoverProperties(
                                                                            self.wingwall_longitudinal_back_side_concrete_cover,
                                                                           -self.wingwall_longitudinal_back_side_concrete_cover,
                                                                            self.wingwall_longitudinal_back_top_concrete_cover,
                                                                            self.wingwall_longitudinal_back_bottom_concrete_cover),
                                                                        self.reinforcement_steel_grade,
                                                                        self.concrete_grade,
                                                                        self.is_wingwall_longitudinal_back_hooks_included,
                                                                        self.wingwall_longitudinal_back_start_hook_length,
                                                                        self.wingwall_longitudinal_back_end_hook_length,
                                                                        self.wingwall_longitudinal_back_start_hook_angle * -1.0,
                                                                        self.wingwall_longitudinal_back_end_hook_angle * -1.0,
                                                                        AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_Stem_Start'].X,self.wingwall.wall_key_points['Left_Stem_Start'].Y, self.wingwall.footer_depth) + self.wingwall.wingwall_perpendicular_direction * self.wingwall.wall_thickness,
                                                                        AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_Stem_Start'].X,self.wingwall.wall_key_points['Left_Stem_Start'].Y, self.wingwall.footer_depth + self.wingwall.wall_height) + self.wingwall.wingwall_perpendicular_direction * self.wingwall.wall_thickness,
                                                                        AllplanGeo.Line3D(
                                                                                AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_Stem_End'].X,self.wingwall.wall_key_points['Left_Stem_End'].Y, self.wingwall.footer_depth + self.wingwall.wall_height) + self.wingwall.wingwall_perpendicular_direction * self.wingwall.wall_thickness,
                                                                                AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_End'].X,self.wingwall.wall_key_points['Left_End'].Y, self.wingwall.footer_depth + self.wingwall.wall_height_end) + self.wingwall.wingwall_perpendicular_direction * self.wingwall.wall_thickness),
                                                                        self.wingwall.wingwall_coping_perpendicular_direction)


        return reinforcement

    def __create_wingwall_front_L_shaped_reinforcement(self):
        """
        Returns:
            AllplanReinf.BarPlacement list - wingwall L-shaped front reinforcement
        """

        reinforcement = []

        if self.wingwall.wall_height_end >= self.wingwall.wall_height:

            reinforcement = create_cutted_lshaped_linear_placements_align_from_start(self.wingwall.wingwall_L_shaped_bars_position,
                                                                self.wingwall.wingwall_L_shaped_bars_position_first,
                                                                self.wingwall.footer_depth + self.wingwall.wall_height_end,
                                                                AllplanGeo.Vector3D(0, 0, 1),
                                                                self.wingwall_L_shaped_front_hook_length - self.wingwall_L_shaped_front_bar_diameter / 2,
                                                                self.wingwall.wingwall_perpendicular_direction * -1,
                                                                self.wingwall_L_shaped_front_bar_spacing,
                                                                self.wingwall_L_shaped_front_bar_diameter,
                                                                90 - self.wingwall.skew_wingwall_angle,
                                                                ConcreteCoverProperties(
                                                                    self.wingwall_L_shaped_front_side_concrete_cover,
                                                                    self.wingwall_L_shaped_front_side_concrete_cover,
                                                                    self.wingwall_L_shaped_front_top_concrete_cover,
                                                                    self.wingwall_L_shaped_front_bottom_concrete_cover),
                                                                self.reinforcement_steel_grade,
                                                                self.concrete_grade,
                                                                self.is_wingwall_L_shaped_front_hooks_included,
                                                                self.wingwall_L_shaped_front_start_hook_length,
                                                                self.wingwall_L_shaped_front_end_hook_length,
                                                                self.wingwall_L_shaped_front_start_hook_angle,
                                                                self.wingwall_L_shaped_front_end_hook_angle * -1.0,
                                                                AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_End'].X,self.wingwall.wall_key_points['Left_End'].Y, 0) + self.wingwall.wingwall_perpendicular_direction * (self.wingwall_L_shaped_front_bar_diameter / 2 + self.wingwall_L_shaped_front_side_concrete_cover),
                                                                AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_Stem_Start'].X,self.wingwall.wall_key_points['Left_Stem_Start'].Y, 0) + self.wingwall.wingwall_perpendicular_direction * (self.wingwall_L_shaped_front_bar_diameter / 2 + self.wingwall_L_shaped_front_side_concrete_cover),
                                                                AllplanGeo.Line3D(
                                                                        AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_Stem_End'].X,self.wingwall.wall_key_points['Left_Stem_End'].Y, self.wingwall.footer_depth + self.wingwall.wall_height) + self.wingwall.wingwall_perpendicular_direction * (self.wingwall_L_shaped_front_bar_diameter / 2 + self.wingwall_L_shaped_front_side_concrete_cover),
                                                                        AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_End'].X,self.wingwall.wall_key_points['Left_End'].Y, self.wingwall.footer_depth + self.wingwall.wall_height_end) + self.wingwall.wingwall_perpendicular_direction * (self.wingwall_L_shaped_front_bar_diameter / 2 + self.wingwall_L_shaped_front_side_concrete_cover)))
        else:

            reinforcement = create_cutted_lshaped_linear_placements_align_from_start(self.wingwall.wingwall_L_shaped_bars_position,
                                                                self.wingwall.wingwall_L_shaped_bars_position_first,
                                                                self.wingwall.footer_depth + self.wingwall.wall_height,
                                                                AllplanGeo.Vector3D(0, 0, 1),
                                                                self.wingwall_L_shaped_front_hook_length - self.wingwall_L_shaped_front_bar_diameter / 2,
                                                                self.wingwall.wingwall_perpendicular_direction * -1,
                                                                self.wingwall_L_shaped_front_bar_spacing,
                                                                self.wingwall_L_shaped_front_bar_diameter,
                                                                90 - self.wingwall.skew_wingwall_angle,
                                                                ConcreteCoverProperties(
                                                                    self.wingwall_L_shaped_front_side_concrete_cover,
                                                                    self.wingwall_L_shaped_front_side_concrete_cover,
                                                                    self.wingwall_L_shaped_front_top_concrete_cover,
                                                                    self.wingwall_L_shaped_front_bottom_concrete_cover),
                                                                self.reinforcement_steel_grade,
                                                                self.concrete_grade,
                                                                self.is_wingwall_L_shaped_front_hooks_included,
                                                                self.wingwall_L_shaped_front_start_hook_length,
                                                                self.wingwall_L_shaped_front_end_hook_length,
                                                                self.wingwall_L_shaped_front_start_hook_angle,
                                                                self.wingwall_L_shaped_front_end_hook_angle * -1.0,
                                                                AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_End'].X,self.wingwall.wall_key_points['Left_End'].Y, 0) + self.wingwall.wingwall_perpendicular_direction * (self.wingwall_L_shaped_front_bar_diameter / 2 + self.wingwall_L_shaped_front_side_concrete_cover),
                                                                AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_Stem_Start'].X,self.wingwall.wall_key_points['Left_Stem_Start'].Y, 0) + self.wingwall.wingwall_perpendicular_direction * (self.wingwall_L_shaped_front_bar_diameter / 2 + self.wingwall_L_shaped_front_side_concrete_cover),
                                                                AllplanGeo.Line3D(
                                                                        AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_Stem_End'].X,self.wingwall.wall_key_points['Left_Stem_End'].Y, self.wingwall.footer_depth + self.wingwall.wall_height) + self.wingwall.wingwall_perpendicular_direction * (self.wingwall_L_shaped_front_bar_diameter / 2 + self.wingwall_L_shaped_front_side_concrete_cover),
                                                                        AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_End'].X,self.wingwall.wall_key_points['Left_End'].Y, self.wingwall.footer_depth + self.wingwall.wall_height_end) + self.wingwall.wingwall_perpendicular_direction * (self.wingwall_L_shaped_front_bar_diameter / 2 + self.wingwall_L_shaped_front_side_concrete_cover)))


        return reinforcement

    def __create_wingwall_back_L_shaped_reinforcement(self):
        """
        Returns:
            AllplanReinf.BarPlacement list - wingwall L-shaped back reinforcement
        """

        reinforcement = []

        if self.wingwall.wall_height_end >= self.wingwall.wall_height:
            reinforcement = create_cutted_lshaped_linear_placements_align_from_start(self.wingwall.wingwall_L_shaped_bars_position,
                                                                self.wingwall.wingwall_L_shaped_bars_position_first,
                                                                self.wingwall.footer_depth + self.wingwall.wall_height_end,
                                                                AllplanGeo.Vector3D(0, 0, 1),
                                                                self.wingwall_L_shaped_back_hook_length - self.wingwall_L_shaped_back_bar_diameter / 2,
                                                                self.wingwall.wingwall_perpendicular_direction * -1,
                                                                self.wingwall_L_shaped_back_bar_spacing,
                                                                self.wingwall_L_shaped_back_bar_diameter,
                                                                270 - self.wingwall.skew_wingwall_angle,
                                                                ConcreteCoverProperties(
                                                                    self.wingwall_L_shaped_back_side_concrete_cover,
                                                                    self.wingwall_L_shaped_back_side_concrete_cover,
                                                                    self.wingwall_L_shaped_back_top_concrete_cover,
                                                                    self.wingwall_L_shaped_back_bottom_concrete_cover),
                                                                self.reinforcement_steel_grade,
                                                                self.concrete_grade,
                                                                self.is_wingwall_L_shaped_back_hooks_included,
                                                                self.wingwall_L_shaped_back_start_hook_length,
                                                                self.wingwall_L_shaped_back_end_hook_length,
                                                                self.wingwall_L_shaped_back_start_hook_angle,
                                                                self.wingwall_L_shaped_back_end_hook_angle * -1.0,
                                                                AllplanGeo.Point3D(self.wingwall.wall_key_points['Right_End'].X,self.wingwall.wall_key_points['Right_End'].Y, 0) - self.wingwall.wingwall_perpendicular_direction * (self.wingwall_L_shaped_back_bar_diameter / 2 + self.wingwall_L_shaped_back_side_concrete_cover),
                                                                AllplanGeo.Point3D(self.wingwall.wall_key_points['Right_Stem_Start'].X,self.wingwall.wall_key_points['Right_Stem_Start'].Y, 0) - self.wingwall.wingwall_perpendicular_direction * (self.wingwall_L_shaped_back_bar_diameter / 2 + self.wingwall_L_shaped_back_side_concrete_cover),
                                                                AllplanGeo.Line3D(
                                                                        AllplanGeo.Point3D(self.wingwall.wall_key_points['Right_Stem_End'].X,self.wingwall.wall_key_points['Right_Stem_End'].Y, self.wingwall.footer_depth + self.wingwall.wall_height) - self.wingwall.wingwall_perpendicular_direction * (self.wingwall_L_shaped_back_bar_diameter / 2 + self.wingwall_L_shaped_back_side_concrete_cover),
                                                                        AllplanGeo.Point3D(self.wingwall.wall_key_points['Right_End'].X,self.wingwall.wall_key_points['Right_End'].Y, self.wingwall.footer_depth + self.wingwall.wall_height_end) - self.wingwall.wingwall_perpendicular_direction * (self.wingwall_L_shaped_back_bar_diameter / 2 + self.wingwall_L_shaped_back_side_concrete_cover)))
        else:

            reinforcement = create_cutted_lshaped_linear_placements_align_from_start(self.wingwall.wingwall_L_shaped_bars_position,
                                                                self.wingwall.wingwall_L_shaped_bars_position_first,
                                                                self.wingwall.footer_depth + self.wingwall.wall_height,
                                                                AllplanGeo.Vector3D(0, 0, 1),
                                                                self.wingwall_L_shaped_back_hook_length - self.wingwall_L_shaped_back_bar_diameter / 2,
                                                                self.wingwall.wingwall_perpendicular_direction * -1,
                                                                self.wingwall_L_shaped_back_bar_spacing,
                                                                self.wingwall_L_shaped_back_bar_diameter,
                                                                270.0 - self.wingwall.skew_wingwall_angle,
                                                                ConcreteCoverProperties(
                                                                    self.wingwall_L_shaped_back_side_concrete_cover,
                                                                    self.wingwall_L_shaped_back_side_concrete_cover,
                                                                    self.wingwall_L_shaped_back_top_concrete_cover,
                                                                    self.wingwall_L_shaped_back_bottom_concrete_cover),
                                                                self.reinforcement_steel_grade,
                                                                self.concrete_grade,
                                                                self.is_wingwall_L_shaped_back_hooks_included,
                                                                self.wingwall_L_shaped_back_start_hook_length,
                                                                self.wingwall_L_shaped_back_end_hook_length,
                                                                self.wingwall_L_shaped_back_start_hook_angle,
                                                                self.wingwall_L_shaped_back_end_hook_angle * -1.0,
                                                                AllplanGeo.Point3D(self.wingwall.wall_key_points['Right_End'].X,self.wingwall.wall_key_points['Right_End'].Y, 0) - self.wingwall.wingwall_perpendicular_direction * (self.wingwall_L_shaped_back_bar_diameter / 2 + self.wingwall_L_shaped_back_side_concrete_cover),
                                                                AllplanGeo.Point3D(self.wingwall.wall_key_points['Right_Stem_Start'].X,self.wingwall.wall_key_points['Right_Stem_Start'].Y, 0) - self.wingwall.wingwall_perpendicular_direction * (self.wingwall_L_shaped_back_bar_diameter / 2 + self.wingwall_L_shaped_back_side_concrete_cover),
                                                                AllplanGeo.Line3D(
                                                                        AllplanGeo.Point3D(self.wingwall.wall_key_points['Right_Stem_End'].X,self.wingwall.wall_key_points['Right_Stem_End'].Y, self.wingwall.footer_depth + self.wingwall.wall_height) - self.wingwall.wingwall_perpendicular_direction * (self.wingwall_L_shaped_back_bar_diameter / 2 + self.wingwall_L_shaped_back_side_concrete_cover),
                                                                        AllplanGeo.Point3D(self.wingwall.wall_key_points['Right_End'].X,self.wingwall.wall_key_points['Right_End'].Y, self.wingwall.footer_depth + self.wingwall.wall_height_end) - self.wingwall.wingwall_perpendicular_direction * (self.wingwall_L_shaped_back_bar_diameter / 2 + self.wingwall_L_shaped_back_side_concrete_cover)))



        return reinforcement

    def __create_wingwall_footer_longitudinal_reinforcement(self):
        """
        Returns:
            AllplanReinf.BarPlacement list - wingwall footer longitudinal reinforcement
        """
        reinforcement = []

        #Get footer polygon 2D with side concrete cover
        footer_polygon_2D = self.wingwall.get_wingwall_footer_polygon_2D()

        #Get wingwall right top point

        shape_props = ReinforcementShapeProperties.rebar(self.wingwall_footer_longitudinal_bar_diameter,
                                                         self.bending_roller,
                                                         self.reinforcement_steel_grade,
                                                         -1,
                                                         AllplanReinf.BendingShapeType.LongitudinalBar)

        #Bottom

        #Vertical

        cover_props_bottom_vertical = ConcreteCoverProperties.left_right_bottom(0.0,
                                                                                0.0,
                                                                                self.wingwall_footer_longitudinal_bottom_concrete_cover + self.wingwall_footer_longitudinal_bar_diameter)

        #Choosing of longer wingwall footer side (top|bottom)
        if self.wingwall.footer_wingwall_bottom_distance >= self.wingwall.footer_wingwall_top_distance:
            reinforcement += create_longitudinal_linear_placements_align_center_by_polygon(self.wingwall.wingwall_footer_longitudinal_bars_position,
                                                                                            self.wingwall.wingwall_direction * -1,
                                                                                            self.wingwall_footer_longitudinal_vertical_bar_spacing,
                                                                                            self.wingwall_footer_longitudinal_bar_diameter,
                                                                                            -self.wingwall.skew_wingwall_angle,
                                                                                            90.0,
                                                                                            self.reinforcement_steel_grade,
                                                                                            self.concrete_grade,
                                                                                            self.wingwall_footer_longitudinal_side_concrete_cover,
                                                                                            self.wingwall_footer_longitudinal_bottom_concrete_cover + self.wingwall_footer_longitudinal_bar_diameter,
                                                                                            self.is_wingwall_footer_longitudinal_hooks_included,
                                                                                            self.wingwall_footer_longitudinal_start_hook_length,
                                                                                            self.wingwall_footer_longitudinal_end_hook_length,
                                                                                            self.wingwall_footer_longitudinal_start_hook_angle,
                                                                                            self.wingwall_footer_longitudinal_end_hook_angle,
                                                                                            AllplanGeo.Point3D(self.wingwall.footer_key_points['Left_End'].X,self.wingwall.footer_key_points['Left_End'].Y,0),
                                                                                            AllplanGeo.Point3D(self.wingwall.footer_key_points['Right_End'].X,self.wingwall.footer_key_points['Right_End'].Y,0),
                                                                                            footer_polygon_2D)
        else:
            if self.wingwall.footer_key_points['Right_Stem_Wingwall_Intersection'].Y == 0 and self.wingwall.skew_wingwall_angle > 45.0:
                reinforcement += create_longitudinal_linear_placements_align_center_by_polygon(self.wingwall.wingwall_footer_longitudinal_bars_position,
                                                                                            self.wingwall.wingwall_direction * -1,
                                                                                            self.wingwall_footer_longitudinal_vertical_bar_spacing,
                                                                                            self.wingwall_footer_longitudinal_bar_diameter,
                                                                                            -self.wingwall.skew_wingwall_angle,
                                                                                            90.0,
                                                                                            self.reinforcement_steel_grade,
                                                                                            self.concrete_grade,
                                                                                            self.wingwall_footer_longitudinal_side_concrete_cover,
                                                                                            self.wingwall_footer_longitudinal_bottom_concrete_cover + self.wingwall_footer_longitudinal_bar_diameter,
                                                                                            self.is_wingwall_footer_longitudinal_hooks_included,
                                                                                            self.wingwall_footer_longitudinal_start_hook_length,
                                                                                            self.wingwall_footer_longitudinal_end_hook_length,
                                                                                            self.wingwall_footer_longitudinal_start_hook_angle,
                                                                                            self.wingwall_footer_longitudinal_end_hook_angle,
                                                                                            AllplanGeo.Point3D(self.wingwall.footer_key_points['Left_Middle'].X,self.wingwall.footer_key_points['Left_Middle'].Y,0),
                                                                                            AllplanGeo.Point3D(self.wingwall.footer_key_points['Right_Start'].X,self.wingwall.footer_key_points['Right_Start'].Y,0),
                                                                                            footer_polygon_2D)
            else:
                reinforcement += create_longitudinal_linear_placements_align_center_by_polygon(self.wingwall.wingwall_footer_longitudinal_bars_position,
                                                                                            self.wingwall.wingwall_direction * -1,
                                                                                            self.wingwall_footer_longitudinal_vertical_bar_spacing,
                                                                                            self.wingwall_footer_longitudinal_bar_diameter,
                                                                                            -self.wingwall.skew_wingwall_angle,
                                                                                            90.0,
                                                                                            self.reinforcement_steel_grade,
                                                                                            self.concrete_grade,
                                                                                            self.wingwall_footer_longitudinal_side_concrete_cover,
                                                                                            self.wingwall_footer_longitudinal_bottom_concrete_cover + self.wingwall_footer_longitudinal_bar_diameter,
                                                                                            self.is_wingwall_footer_longitudinal_hooks_included,
                                                                                            self.wingwall_footer_longitudinal_start_hook_length,
                                                                                            self.wingwall_footer_longitudinal_end_hook_length,
                                                                                            self.wingwall_footer_longitudinal_start_hook_angle,
                                                                                            self.wingwall_footer_longitudinal_end_hook_angle,
                                                                                            AllplanGeo.Point3D(self.wingwall.footer_key_points['Left_Middle'].X,self.wingwall.footer_key_points['Left_Middle'].Y,0),
                                                                                            AllplanGeo.Point3D(self.wingwall.footer_key_points['Right_Stem_Wingwall_Intersection'].X,self.wingwall.footer_key_points['Right_Stem_Wingwall_Intersection'].Y,0),
                                                                                            footer_polygon_2D)

        #Horizontal

        cover_props_bottom_horizontal = ConcreteCoverProperties.left_right_bottom(0.0,
                                                                                  0.0,
                                                                                  self.wingwall_footer_longitudinal_bottom_concrete_cover)

        #Choosing of longer wingwall footer side (left|right)
        if self.wingwall.footer_wingwall_left_distance > self.wingwall.footer_wingwall_right_distance:
            reinforcement += create_longitudinal_linear_placements_align_center_by_polygon(self.wingwall.wingwall_footer_longitudinal_bars_position,
                                                                                            self.wingwall.wingwall_perpendicular_direction,
                                                                                            self.wingwall_footer_longitudinal_horizontal_bar_spacing,
                                                                                            self.wingwall_footer_longitudinal_bar_diameter,
                                                                                            90 - self.wingwall.skew_wingwall_angle,
                                                                                            90.0,
                                                                                            self.reinforcement_steel_grade,
                                                                                            self.concrete_grade,
                                                                                            self.wingwall_footer_longitudinal_side_concrete_cover,
                                                                                            self.wingwall_footer_longitudinal_bottom_concrete_cover,
                                                                                            self.is_wingwall_footer_longitudinal_hooks_included,
                                                                                            self.wingwall_footer_longitudinal_start_hook_length,
                                                                                            self.wingwall_footer_longitudinal_end_hook_length,
                                                                                            self.wingwall_footer_longitudinal_start_hook_angle,
                                                                                            self.wingwall_footer_longitudinal_end_hook_angle,
                                                                                            AllplanGeo.Point3D(self.wingwall.footer_key_points['Left_End'].X,self.wingwall.footer_key_points['Left_End'].Y,0),
                                                                                            AllplanGeo.Point3D(self.wingwall.footer_key_points['Left_Middle'].X,self.wingwall.footer_key_points['Left_Middle'].Y,0),
                                                                                            footer_polygon_2D)
        else:
            reinforcement += create_longitudinal_linear_placements_align_center_by_polygon(self.wingwall.wingwall_footer_longitudinal_bars_position,
                                                                                            self.wingwall.wingwall_perpendicular_direction * -1,
                                                                                            self.wingwall_footer_longitudinal_horizontal_bar_spacing,
                                                                                            self.wingwall_footer_longitudinal_bar_diameter,
                                                                                            90 - self.wingwall.skew_wingwall_angle,
                                                                                            90.0,
                                                                                            self.reinforcement_steel_grade,
                                                                                            self.concrete_grade,
                                                                                            self.wingwall_footer_longitudinal_side_concrete_cover,
                                                                                            self.wingwall_footer_longitudinal_bottom_concrete_cover,
                                                                                            self.is_wingwall_footer_longitudinal_hooks_included,
                                                                                            self.wingwall_footer_longitudinal_start_hook_length,
                                                                                            self.wingwall_footer_longitudinal_end_hook_length,
                                                                                            self.wingwall_footer_longitudinal_start_hook_angle,
                                                                                            self.wingwall_footer_longitudinal_end_hook_angle,
                                                                                            AllplanGeo.Point3D(self.wingwall.footer_key_points['Right_End'].X,self.wingwall.footer_key_points['Right_End'].Y,0),
                                                                                            AllplanGeo.Point3D(self.wingwall.footer_key_points['Right_Middle'].X,self.wingwall.footer_key_points['Right_Middle'].Y,0),
                                                                                            footer_polygon_2D)

        #Top

        #Vertical

        cover_props_top_vertical = ConcreteCoverProperties.left_right_bottom(0.0,
                                                                             0.0,
                                                                             self.wingwall.footer_depth - self.wingwall_footer_longitudinal_top_concrete_cover - self.wingwall_footer_longitudinal_bar_diameter * 2)

        #Choosing of longer wingwall footer side (top|bottom)
        if self.wingwall.footer_wingwall_bottom_distance >= self.wingwall.footer_wingwall_top_distance:
            reinforcement += create_longitudinal_linear_placements_align_center_by_polygon(self.wingwall.wingwall_footer_longitudinal_bars_position,
                                                                                            self.wingwall.wingwall_direction,
                                                                                            self.wingwall_footer_longitudinal_vertical_bar_spacing,
                                                                                            self.wingwall_footer_longitudinal_bar_diameter,
                                                                                            -self.wingwall.skew_wingwall_angle,
                                                                                            -90.0,
                                                                                            self.reinforcement_steel_grade,
                                                                                            self.concrete_grade,
                                                                                            self.wingwall_footer_longitudinal_side_concrete_cover,
                                                                                            -(self.wingwall.footer_depth - self.wingwall_footer_longitudinal_top_concrete_cover - self.wingwall_footer_longitudinal_bar_diameter * 2),
                                                                                            self.is_wingwall_footer_longitudinal_hooks_included,
                                                                                            self.wingwall_footer_longitudinal_start_hook_length,
                                                                                            self.wingwall_footer_longitudinal_end_hook_length,
                                                                                            self.wingwall_footer_longitudinal_start_hook_angle,
                                                                                            self.wingwall_footer_longitudinal_end_hook_angle,
                                                                                            AllplanGeo.Point3D(self.wingwall.footer_key_points['Left_End'].X,self.wingwall.footer_key_points['Left_End'].Y,0),
                                                                                            AllplanGeo.Point3D(self.wingwall.footer_key_points['Right_End'].X,self.wingwall.footer_key_points['Right_End'].Y,0),
                                                                                            footer_polygon_2D)
        else:
            if self.wingwall.footer_key_points['Right_Stem_Wingwall_Intersection'].Y == 0 and self.wingwall.skew_wingwall_angle > 45.0:
                reinforcement += create_longitudinal_linear_placements_align_center_by_polygon(self.wingwall.wingwall_footer_longitudinal_bars_position,
                                                                                            self.wingwall.wingwall_direction * -1,
                                                                                            self.wingwall_footer_longitudinal_vertical_bar_spacing,
                                                                                            self.wingwall_footer_longitudinal_bar_diameter,
                                                                                            -self.wingwall.skew_wingwall_angle,
                                                                                            -90.0,
                                                                                            self.reinforcement_steel_grade,
                                                                                            self.concrete_grade,
                                                                                            self.wingwall_footer_longitudinal_side_concrete_cover,
                                                                                            -(self.wingwall.footer_depth - self.wingwall_footer_longitudinal_top_concrete_cover - self.wingwall_footer_longitudinal_bar_diameter * 2),
                                                                                            self.is_wingwall_footer_longitudinal_hooks_included,
                                                                                            self.wingwall_footer_longitudinal_start_hook_length,
                                                                                            self.wingwall_footer_longitudinal_end_hook_length,
                                                                                            self.wingwall_footer_longitudinal_start_hook_angle,
                                                                                            self.wingwall_footer_longitudinal_end_hook_angle,
                                                                                            AllplanGeo.Point3D(self.wingwall.footer_key_points['Left_Middle'].X,self.wingwall.footer_key_points['Left_Middle'].Y,0),
                                                                                            AllplanGeo.Point3D(self.wingwall.footer_key_points['Right_Start'].X,self.wingwall.footer_key_points['Right_Start'].Y,0),
                                                                                            footer_polygon_2D)
            else:
                reinforcement += create_longitudinal_linear_placements_align_center_by_polygon(self.wingwall.wingwall_footer_longitudinal_bars_position,
                                                                                            self.wingwall.wingwall_direction * -1,
                                                                                            self.wingwall_footer_longitudinal_vertical_bar_spacing,
                                                                                            self.wingwall_footer_longitudinal_bar_diameter,
                                                                                            -self.wingwall.skew_wingwall_angle,
                                                                                            -90.0,
                                                                                            self.reinforcement_steel_grade,
                                                                                            self.concrete_grade,
                                                                                            self.wingwall_footer_longitudinal_side_concrete_cover,
                                                                                            -(self.wingwall.footer_depth - self.wingwall_footer_longitudinal_top_concrete_cover - self.wingwall_footer_longitudinal_bar_diameter * 2),
                                                                                            self.is_wingwall_footer_longitudinal_hooks_included,
                                                                                            self.wingwall_footer_longitudinal_start_hook_length,
                                                                                            self.wingwall_footer_longitudinal_end_hook_length,
                                                                                            self.wingwall_footer_longitudinal_start_hook_angle,
                                                                                            self.wingwall_footer_longitudinal_end_hook_angle,
                                                                                            AllplanGeo.Point3D(self.wingwall.footer_key_points['Left_Middle'].X,self.wingwall.footer_key_points['Left_Middle'].Y,0),
                                                                                            AllplanGeo.Point3D(self.wingwall.footer_key_points['Right_Stem_Wingwall_Intersection'].X,self.wingwall.footer_key_points['Right_Stem_Wingwall_Intersection'].Y,0),
                                                                                            footer_polygon_2D)

        #Horizontal

        cover_props_top_horizontal = ConcreteCoverProperties.left_right_bottom(0.0,
                                                                               0.0,
                                                                               self.wingwall.footer_depth - self.wingwall_footer_longitudinal_top_concrete_cover - self.wingwall_footer_longitudinal_bar_diameter)

        #Choosing of longer wingwall footer side
        if self.wingwall.footer_wingwall_left_distance > self.wingwall.footer_wingwall_right_distance:
            reinforcement += create_longitudinal_linear_placements_align_center_by_polygon(self.wingwall.wingwall_footer_longitudinal_bars_position,
                                                                                            self.wingwall.wingwall_perpendicular_direction,
                                                                                            self.wingwall_footer_longitudinal_horizontal_bar_spacing,
                                                                                            self.wingwall_footer_longitudinal_bar_diameter,
                                                                                            90.0 - self.wingwall.skew_wingwall_angle,
                                                                                            -90.0,
                                                                                            self.reinforcement_steel_grade,
                                                                                            self.concrete_grade,
                                                                                            self.wingwall_footer_longitudinal_side_concrete_cover,
                                                                                            -(self.wingwall.footer_depth - self.wingwall_footer_longitudinal_top_concrete_cover - self.wingwall_footer_longitudinal_bar_diameter),
                                                                                            self.is_wingwall_footer_longitudinal_hooks_included,
                                                                                            self.wingwall_footer_longitudinal_start_hook_length,
                                                                                            self.wingwall_footer_longitudinal_end_hook_length,
                                                                                            self.wingwall_footer_longitudinal_start_hook_angle,
                                                                                            self.wingwall_footer_longitudinal_end_hook_angle,
                                                                                            AllplanGeo.Point3D(self.wingwall.footer_key_points['Left_End'].X,self.wingwall.footer_key_points['Left_End'].Y,0),
                                                                                            AllplanGeo.Point3D(self.wingwall.footer_key_points['Left_Middle'].X,self.wingwall.footer_key_points['Left_Middle'].Y,0),
                                                                                            footer_polygon_2D)
        else:
            reinforcement += create_longitudinal_linear_placements_align_center_by_polygon(self.wingwall.wingwall_footer_longitudinal_bars_position,
                                                                                            self.wingwall.wingwall_perpendicular_direction * -1,
                                                                                            self.wingwall_footer_longitudinal_horizontal_bar_spacing,
                                                                                            self.wingwall_footer_longitudinal_bar_diameter,
                                                                                            90.0 - self.wingwall.skew_wingwall_angle,
                                                                                            -90.0,
                                                                                            self.reinforcement_steel_grade,
                                                                                            self.concrete_grade,
                                                                                            self.wingwall_footer_longitudinal_side_concrete_cover,
                                                                                            -(self.wingwall.footer_depth - self.wingwall_footer_longitudinal_top_concrete_cover - self.wingwall_footer_longitudinal_bar_diameter),
                                                                                            self.is_wingwall_footer_longitudinal_hooks_included,
                                                                                            self.wingwall_footer_longitudinal_start_hook_length,
                                                                                            self.wingwall_footer_longitudinal_end_hook_length,
                                                                                            self.wingwall_footer_longitudinal_start_hook_angle,
                                                                                            self.wingwall_footer_longitudinal_end_hook_angle,
                                                                                            AllplanGeo.Point3D(self.wingwall.footer_key_points['Right_End'].X,self.wingwall.footer_key_points['Right_End'].Y,0),
                                                                                            AllplanGeo.Point3D(self.wingwall.footer_key_points['Right_Middle'].X,self.wingwall.footer_key_points['Right_Middle'].Y,0),
                                                                                            footer_polygon_2D)


        return reinforcement
