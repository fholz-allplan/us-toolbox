# Initial development – Allbau Software GmbH, http://www.allplan-tools.de
"""
Cross section example
"""

import csv
import json
import math
import os
import sys
import tkinter as tk

import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_Geometry as AllplanGeo
from HandleDirection import HandleDirection
from HandleProperties import HandleProperties
from PythonPart import PythonPart, View2D3D

from .CrossFrameTkinter import CrossSectionFrame
from .EndCrossFrameBeamBuilder import ConnectorBeam
from .EndCrossFrameBoltsBuilder import BoltBuilder
from .EndCrossFramePlatesBuilder import ConnectorPlate, SideStiffenerPlate
from .EndCrossFrameStudBuilder import StudBuilder
from .EndCrossFrameViewBuilder import EndCrossFrameViewBuilder, SpecialSizeSymbol

print("Load CrossEndFrame.py")


def check_allplan_version(build_ele, version):
    """
    Check the current Allplan version

    Args:
        build_ele: the building element.
        version:   the current Allplan version

    Returns:
        True/False if version is supported by this script
    """

    # Delete unused arguments
    del build_ele
    del version

    # Support all versions
    return True


def modify_element_property(build_ele, name, value):
    """
    Modify property of element

    Args:
        build_ele:  the building element.
        name:       the name of the property.
        value:      new value for property.

    Returns:
        True/False if palette refresh is necessary
    """
    return True


def create_element(build_ele, doc):
    """
    Creation of element

    Args:
        build_ele: the building element.
        doc:       input document
    """
    element = CrossEndFrame(build_ele, doc)

    return element.create()


def move_handle(build_ele, handle_prop, input_pnt, doc):
    """
    Modify the element geometry by handles

    Args:
        build_ele:  the building element.
        handle_prop handle properties
        input_pnt:  input point
        doc:        input document
    """

    build_ele.change_property(handle_prop, input_pnt)

    element = CrossEndFrame(build_ele, doc)

    return element.create()


def on_control_event(build_ele, event_id):  # noqa C901
    """
    On control event

    Args:
        build_ele:  the building element.
        event_id:   event id of control.

    Returns:
        True/False if palette refresh is necessary
    """

    if event_id in [1001, 1002, 1003, 1004]:
        if event_id == 1004:
            # C-shaped detail
            detail_type = 1
        else:
            # L-shaped detail
            detail_type = 0

        root = tk.Tk()
        app = None

        try:
            root.focus_force()
            if event_id == 1001:
                section_name = build_ele.SectionNameLeftAngledBar.value
                section_rb_number = build_ele.SectionRbNumberLeftAngledBar.value
                multiplier = build_ele.MultiplierLeftAngledBar.value
            if event_id == 1002:
                section_name = build_ele.SectionNameRightAngledBar.value
                section_rb_number = build_ele.SectionRbNumberRightAngledBar.value
                multiplier = build_ele.MultiplierRightAngledBar.value
            if event_id == 1003:
                section_name = build_ele.SectionNameBotBar.value
                section_rb_number = build_ele.SectionRbNumberBotBar.value
                multiplier = build_ele.MultiplierBotBar.value
            if event_id == 1004:
                section_name = build_ele.SectionNameChannelBeam.value
                section_rb_number = build_ele.SectionRbNumberChannelBeam.value
                multiplier = build_ele.MultiplierChannelBeam.value
            if not section_rb_number == "":
                section_rb_number = int(section_rb_number)
            app = CrossSectionFrame(
                section_name,
                section_rb_number,
                multiplier,
                master=root,
                is_rounded=build_ele.IsRounded.value,
                detail_type=detail_type,
            )
            root.resizable(False, False)
            root.mainloop()
        except ImportError:
            print("\nUnexpected error:", sys.exc_info()[0])
            raise Exception
        finally:
            try:
                root.destroy()
            except ImportError:
                raise Exception

        if app and len(app.data):
            if event_id == 1001:
                build_ele.SectionPolygonLeftAngledBar.value = app.data
                build_ele.SectionNameLeftAngledBar.value = app.chosen_item_name
                build_ele.MultiplierLeftAngledBar.value = app.multiplier
                build_ele.SectionRbNumberLeftAngledBar.value = app.chosen_rb_number
            if event_id == 1002:
                build_ele.SectionPolygonRightAngledBar.value = app.data
                build_ele.SectionNameRightAngledBar.value = app.chosen_item_name
                build_ele.MultiplierRightAngledBar.value = app.multiplier
                build_ele.SectionRbNumberRightAngledBar.value = app.chosen_rb_number
            if event_id == 1003:
                build_ele.SectionPolygonBotBar.value = app.data
                build_ele.SectionNameBotBar.value = app.chosen_item_name
                build_ele.MultiplierBotBar.value = app.multiplier
                build_ele.SectionRbNumberBotBar.value = app.chosen_rb_number
            if event_id == 1004:
                build_ele.SectionPolygonChannelBeam.value = app.data
                build_ele.SectionNameChannelBeam.value = app.chosen_item_name
                build_ele.MultiplierChannelBeam.value = app.multiplier
                build_ele.SectionRbNumberChannelBeam.value = app.chosen_rb_number

            return True
    else:
        print("unknown event id ", event_id)
        return False

    return True


class CrossEndFrame:
    def __init__(self, build_ele, doc):  # noqa C901
        self.build_ele = build_ele
        self.doc = doc
        self.model_ele_list = []
        self.debug_ele_list = []
        self.handles_list = []
        self.views_ele_list = []
        self.stiffener_plates = []
        self.bolts_list = []

        self.connection_type = build_ele.ConnectionTypeRadioGroup.value
        self.bolt_placement_type = build_ele.BoltPlacementTypeRadioGroup.value

        self.create_views_bool = build_ele.CreateViewsCheckbox.value

        self.x_offset = build_ele.XHandleOffset.value
        self.z_offset = build_ele.ZHandleOffset.value

        self.z_rotation = build_ele.ZRotationAngle.value

        self.left_beam_same_as_right = build_ele.LeftBeamSameAsRightCheckbox.value
        self.create_as_PP = build_ele.CreateAsPythonPartCheckbox.value
        if self.left_beam_same_as_right:
            self.right_beam_height = build_ele.LeftBeamHeight.value
            self.right_beam_flange_thickness = build_ele.LeftBeamFlangeThickness.value
            self.right_beam_web_thickness = build_ele.LeftBeamWebThickness.value
            self.right_beam_x_offset = build_ele.LeftBeamXOffset.value
            self.right_beam_z_offset = build_ele.LeftBeamZOffset.value
        else:
            self.right_beam_height = build_ele.RightBeamHeight.value
            self.right_beam_flange_thickness = build_ele.RightBeamFlangeThickness.value
            self.right_beam_web_thickness = build_ele.RightBeamWebThickness.value
            self.right_beam_x_offset = build_ele.RightBeamXOffset.value
            self.right_beam_z_offset = build_ele.RightBeamZOffset.value

        self.correct_right_outer_stiffner_plate = (
            build_ele.RightOuterStiffenerCheckbox.value
        )
        self.left_outer_stiffener_plate = build_ele.LeftOuterStiffenerCheckbox.value
        if build_ele.RightStiffenerSameAsLeft.value:
            self.right_beam_stiffener_plate_data = {
                "width": build_ele.LeftStiffenerPlateWidth.value,
                "height": self.right_beam_height - self.right_beam_flange_thickness * 2,
                "thickness": build_ele.LeftStiffenerPlateThickness.value,
                "inner_slope_width": build_ele.LeftStiffenerPlateInnerSlopeWidth.value,
                "inner_slope_height": build_ele.LeftStiffenerPlateInnerSlopeHeight.value,
                "top_outer_slope_width": build_ele.LeftStiffenerPlateTopOuterSlopeWidth.value,
                "top_outer_slope_height": build_ele.LeftStiffenerPlateTopOuterSlopeHeight.value,
                "bot_outer_slope_width": build_ele.LeftStiffenerPlateBottomOuterSlopeWidth.value,
                "bot_outer_slope_height": build_ele.LeftStiffenerPlateBottomOuterSlopeHeight.value,
                "density": 7900,
            }
            self.right_outer_stiffener_plate = self.left_outer_stiffener_plate
        else:
            self.right_beam_stiffener_plate_data = {
                "width": build_ele.RightStiffenerPlateWidth.value,
                "height": self.right_beam_height - self.right_beam_flange_thickness * 2,
                "thickness": build_ele.RightStiffenerPlateThickness.value,
                "inner_slope_width": build_ele.RightStiffenerPlateInnerSlopeWidth.value,
                "inner_slope_height": build_ele.RightStiffenerPlateInnerSlopeHeight.value,
                "top_outer_slope_width": build_ele.RightStiffenerPlateTopOuterSlopeWidth.value,
                "top_outer_slope_height": build_ele.RightStiffenerPlateTopOuterSlopeHeight.value,
                "bot_outer_slope_width": build_ele.RightStiffenerPlateBottomOuterSlopeWidth.value,
                "bot_outer_slope_height": build_ele.RightStiffenerPlateBottomOuterSlopeHeight.value,
                "density": 7900,
            }
            self.right_outer_stiffener_plate = self.correct_right_outer_stiffner_plate

        self.left_connector_plates = build_ele.LeftConnectorPlateCheckbox.value
        self.right_connector_plates = build_ele.RightConnectorPlateCheckbox.value

        self.left_beam_height = build_ele.LeftBeamHeight.value
        self.left_beam_flange_thickness = build_ele.LeftBeamFlangeThickness.value
        self.left_beam_web_thickness = build_ele.LeftBeamWebThickness.value
        self.left_beam_x_offset = build_ele.LeftBeamXOffset.value
        self.left_beam_z_offset = build_ele.LeftBeamZOffset.value

        # ----------------------Stiffener plates fields
        self.left_beam_stiffener_plate_data = {
            "width": build_ele.LeftStiffenerPlateWidth.value,
            "height": self.left_beam_height - self.left_beam_flange_thickness * 2,
            "thickness": build_ele.LeftStiffenerPlateThickness.value,
            "inner_slope_width": build_ele.LeftStiffenerPlateInnerSlopeWidth.value,
            "inner_slope_height": build_ele.LeftStiffenerPlateInnerSlopeHeight.value,
            "top_outer_slope_width": build_ele.LeftStiffenerPlateTopOuterSlopeWidth.value,
            "top_outer_slope_height": build_ele.LeftStiffenerPlateTopOuterSlopeHeight.value,
            "bot_outer_slope_width": build_ele.LeftStiffenerPlateBottomOuterSlopeWidth.value,
            "bot_outer_slope_height": build_ele.LeftStiffenerPlateBottomOuterSlopeHeight.value,
            "density": 7900,
        }

        if not self.left_connector_plates:
            build_ele.LeftBeamLeftOffsetRight.value = (
                self.left_beam_stiffener_plate_data["width"] - self.left_beam_x_offset
            )
        if not self.right_connector_plates:
            build_ele.RightBeamRightOffsetLeft.value = (
                self.right_beam_stiffener_plate_data["width"] - self.right_beam_x_offset
            )

        self.left_bot_connector_plate_data = {
            "width": build_ele.ConnectorPlateWidthLeftBot.value,
            "height": build_ele.ConnectorPlateHeightLeftBot.value,
            "thickness": build_ele.ConnectorPlateThicknessLeftBot.value,
            "density": 7900,
        }
        self.right_bot_connector_plate_data = {
            "width": build_ele.ConnectorPlateWidthRightBot.value,
            "height": build_ele.ConnectorPlateHeightRightBot.value,
            "thickness": build_ele.ConnectorPlateThicknessRightBot.value,
            "density": 7900,
        }
        if build_ele.LeftConnectorPlateSameAsRightCheckbox.value:
            self.right_bot_connector_plate_data = dict(self.left_bot_connector_plate_data)
        if not self.left_connector_plates:
            self.right_bot_connector_plate_data = {
                "width": build_ele.ConnectorPlateWidthRightBot.value,
                "height": build_ele.ConnectorPlateHeightRightBot.value,
                "thickness": build_ele.ConnectorPlateThicknessRightBot.value,
                "density": 7900,
            }
        # -------------------------Bolt fields
        self.bolts_builder = None
        self.left_top_channel_beam_bolt_data = {
            "diameter": build_ele.ChannelBeamBoltDiameterLeftTop.value,
            "number_x": build_ele.ChannelBeamBoltNumberXLeftTop.value,
            "number_y": build_ele.ChannelBeamBoltNumberYLeftTop.value,
            "edge_offset": build_ele.ChannelBeamBoltEdgeOffsetLeftTop.value,
        }
        if self.build_ele.ChannelBeamRightBoltsSameAsLeft.value:
            self.right_top_channel_beam_bolt_data = dict(
                self.left_top_channel_beam_bolt_data
            )
        else:
            self.right_top_channel_beam_bolt_data = {
                "diameter": build_ele.ChannelBeamBoltDiameterRightTop.value,
                "number_x": build_ele.ChannelBeamBoltNumberXRightTop.value,
                "number_y": build_ele.ChannelBeamBoltNumberYRightTop.value,
                "edge_offset": build_ele.ChannelBeamBoltEdgeOffsetRightTop.value,
            }

        self.left_bot_connector_plate_bolts_data = {
            "diameter": build_ele.ConnectorPlateBoltDiameterLeftBot.value,
            "number_x": build_ele.ConnectorPlateBoltNumberXLeftBot.value,
            "number_y": build_ele.ConnectorPlateBoltNumberYLeftBot.value,
            "edge_offset": build_ele.ConnectorPlateBoltEdgeOffsetLeftBot.value,
        }
        self.right_bot_connector_plate_bolts_data = {
            "diameter": build_ele.ConnectorPlateBoltDiameterRightBot.value,
            "number_x": build_ele.ConnectorPlateBoltNumberXRightBot.value,
            "number_y": build_ele.ConnectorPlateBoltNumberYRightBot.value,
            "edge_offset": build_ele.ConnectorPlateBoltEdgeOffsetRightBot.value,
        }
        if build_ele.LeftConnectorPlateSameAsRightCheckbox.value:
            self.right_bot_connector_plate_bolts_data = dict(
                self.left_bot_connector_plate_bolts_data
            )

        self.connection_beam_bolt_diameter = build_ele.ConnectionBarsBoltDiameter.value
        self.connection_beam_bolt_number = build_ele.ConnectionBarsBoltNumber.value
        self.connection_beam_bolt_step = build_ele.ConnectionBarsBoltStep.value
        self.connection_beam_bolt_start = build_ele.ConnectionBarsBoltStartDistance.value
        self.connection_beam_bolt_end = build_ele.ConnectionBarsBoltEndDistance.value

        self.connection_beam_fascia_bolt_diameter = (
            build_ele.ConnectionBarsFasciaBoltDiameter.value
        )
        self.connection_beam_fascia_bolt_number = (
            build_ele.ConnectionBarsFasciaBoltNumber.value
        )
        self.connection_beam_fascia_bolt_step = (
            build_ele.ConnectionBarsFasciaBoltStep.value
        )
        self.connection_beam_fascia_bolt_start = (
            build_ele.ConnectionBarsFasciaBoltStartDistance.value
        )
        self.connection_beam_fascia_bolt_end = (
            build_ele.ConnectionBarsFasciaBoltEndDistance.value
        )

        detail_type, value_type, detail_num = 0, 0, 109
        if build_ele.SectionNameLeftAngledBar.value == "":
            build_ele.SectionNameLeftAngledBar.value = self.__get_default_detail(
                detail_type, value_type, detail_num
            )
            build_ele.SectionRbNumberLeftAngledBar.value = str(value_type)
        if build_ele.SectionNameRightAngledBar.value == "":
            build_ele.SectionNameRightAngledBar.value = self.__get_default_detail(
                detail_type, value_type, detail_num
            )
            build_ele.SectionRbNumberRightAngledBar.value = str(value_type)
        detail_type, value_type, detail_num = 0, 0, 81
        if build_ele.SectionNameBotBar.value == "":
            build_ele.SectionNameBotBar.value = self.__get_default_detail(
                detail_type, value_type, detail_num
            )
            build_ele.SectionRbNumberBotBar.value = str(value_type)
        detail_type, value_type, detail_num = 1, 0, 10
        if build_ele.SectionNameChannelBeam.value == "":
            build_ele.SectionNameChannelBeam.value = self.__get_default_detail(
                detail_type, value_type, detail_num
            )
            build_ele.SectionRbNumberChannelBeam.value = str(value_type)

        # -------------------------Stud fields
        self.studs_data = {
            "body_diameter": build_ele.StudBodyDiameter.value,
            "head_diameter": build_ele.StudHeadDiameter.value,
            "head_height": build_ele.StudHeadHeight.value,
            "length": build_ele.StudLength.value,
            "number": build_ele.StudNumber.value,
            "placement_start_distance": build_ele.StudStartDistance.value,
            "placement_end_distance": build_ele.StudEndDistance.value,
            "density": 7900,
        }

        # -------------------------Beam fields
        self.bot_beam_element = None
        self.bot_beam_start_pnt = None
        self.bot_beam_end_pnt = None
        # self.bot_beam_section_poly       = build_ele.SectionPolygonBotBar.value
        self.bot_beam_start_entry_length = build_ele.SectionStartEntryLengthBotBar.value
        self.bot_beam_end_entry_length = build_ele.SectionEndEntryLengthBotBar.value
        self.bot_beam_start_entry_height = build_ele.SectionStartEntryHeightBotBar.value
        self.bot_beam_end_entry_height = build_ele.SectionEndEntryHeightBotBar.value
        self.section_name_left_angled_bar = build_ele.SectionNameLeftAngledBar.value
        self.section_name_bot_bar = build_ele.SectionNameBotBar.value
        self.section_name_channel_beam = build_ele.SectionNameChannelBeam.value

        self.channel_beam_entry_data = {
            "start_entry_length": build_ele.SectionStartEntryLengthChannelBeam.value,
            "end_entry_length": build_ele.SectionEndEntryLengthChannelBeam.value,
            "start_entry_height": build_ele.SectionStartEntryHeightChannelBeam.value,
            "end_entry_height": build_ele.SectionEndEntryHeightChannelBeam.value,
        }

        self.left_lean_beam_entry_data = {
            "top_offset": build_ele.LeftBeamLeftOffsetTop.value,
            "width_indent": build_ele.LeftBeamLeftOffsetRight.value,
            "tilt_angle": 45,
            "vertical_offset_to_center": build_ele.LeftBeamRightEndVerticalOffset.value,
            "horizontal_offset_to_center": build_ele.LeftBeamLeftEndHorizontalOffset.value,
        }

        if build_ele.RightLeanBeamSameAsLeft.value:
            self.right_lean_beam_entry_data = {
                "top_offset": build_ele.LeftBeamLeftOffsetTop.value,
                "width_indent": build_ele.LeftBeamLeftOffsetRight.value,
                "tilt_angle": 45,
                "vertical_offset_to_center": build_ele.LeftBeamRightEndVerticalOffset.value,
                "horizontal_offset_to_center": build_ele.LeftBeamLeftEndHorizontalOffset.value,
            }

            self.section_polygon_right_angled_bar = (
                build_ele.SectionPolygonLeftAngledBar.value
            )
            self.section_name_right_angled_bar = build_ele.SectionNameLeftAngledBar.value
            self.multiplier_right_angled_bar = build_ele.MultiplierLeftAngledBar.value
        else:
            self.right_lean_beam_entry_data = {
                "top_offset": build_ele.RightBeamRightOffsetTop.value,
                "width_indent": build_ele.RightBeamRightOffsetLeft.value,
                "tilt_angle": 45,
                "vertical_offset_to_center": build_ele.RightBeamRightEndVerticalOffset.value,
                "horizontal_offset_to_center": build_ele.RightBeamLeftEndHorizontalOffset.value,
            }
            self.section_polygon_right_angled_bar = (
                build_ele.SectionPolygonRightAngledBar.value
            )
            self.section_name_right_angled_bar = build_ele.SectionNameRightAngledBar.value
            self.multiplier_right_angled_bar = build_ele.MultiplierRightAngledBar.value

        self.multiplier = 25.4

        # default beam size
        self.default_data_L_shaped_1 = {
            "d": 4,
            "bw": 4,
            "t": 0.25,
            "xb": 1.08,
            "yb": 1.08,
            "k": 0.625,
            "A": 1.93,
            "W": 6.6,
        }
        self.default_data_L_shaped_2 = {
            "d": 3,
            "bw": 3,
            "t": 0.25,
            "xb": 0.836,
            "yb": 0.836,
            "k": 0.625,
            "A": 1.44,
            "W": 4.9,
        }

        self.default_data_C_shaped = {
            "d": 10,
            "bf": 2.6,
            "tf": 0.436,
            "tw": 0.24,
            "xb": 0.634,
            "k": 1,
            "A": 4.48,
            "W": 15.3,
        }

        # entry of lean beam into channel beam
        # const value 6" to mm
        self.lean_beam_entry_length = 6 * 25.4

        # ----------------------------Views fields

        self.same_weld_symbol_settings = (
            build_ele.SameWeldSymbolSettingsForAllCheckbox.value
        )
        self.show_dim_as_inches = build_ele.ShowDimensionInInchesCheckbox.value

        self.beam_spacing_add_text = build_ele.GirderSpacingTailingText.value
        self.left_beam_depth_add_text = build_ele.LeftBeamDepthTailingText.value
        self.right_beam_depth_add_text = build_ele.RightBeamDepthTailingText.value
        self.left_stiffener_plate_add_text = build_ele.LeftStiffenerPlateTailingText.value
        self.left_beam_fascia_add_text = build_ele.LeftBeamSpecialText.value
        self.right_beam_interior_add_text = build_ele.RightBeamSpecialText.value
        self.right_stiffener_plate_add_text = (
            build_ele.RightStiffenerPlateTailingText.value
        )
        self.left_min_edge_distance_add_text = (
            build_ele.LeftMinEdgeDistanceTailingText.value
        )
        self.right_min_edge_distance_add_text = (
            build_ele.RightMinEdgeDistanceTailingText.value
        )

        # ---------------------------- Weld symbol fields
        self.weld_symbol_data_all = {
            "weld_type": build_ele.WeldTypeAll.value,
            "location": build_ele.LocationAll.value,
            "groove_type": build_ele.GrooveTypeAll.value,
            "weld_around": build_ele.WeldAroundAll.value,
            "field_weld": build_ele.FieldWeldAll.value,
            "show_size": build_ele.ShowSizeAll.value,
            "weld_size": build_ele.WeldSizeAll.value,
            "weld_size0": build_ele.WeldSizeOAll.value,
            "groove_size": build_ele.GrooveSizeAAll.value,
            "groove_size0": build_ele.GrooveSizeOAll.value,
            "show_length": build_ele.ShowLengthAll.value,
            "weld_length": build_ele.WeldLengthAll.value,
            "weld_length0": build_ele.WeldLengthOAll.value,
            "show_pitch": build_ele.ShowPitchAll.value,
            "weld_pitch": build_ele.WeldPitchAll.value,
            "weld_pitch0": build_ele.WeldPitchOAll.value,
            "tail_note": build_ele.TailNoteAll.value,
        }

        if self.same_weld_symbol_settings:
            self.weld_symbol_data_left_angled_beam_channel_beam = (
                self.weld_symbol_data_all
            )
            self.weld_symbol_data_right_angled_beam_channel_beam = (
                self.weld_symbol_data_all
            )
            self.weld_symbol_data_bot_beam_left_girder = self.weld_symbol_data_all
            self.weld_symbol_data_bot_beam_right_girder = self.weld_symbol_data_all
            self.weld_symbol_data_left_angled_beam_left_girder = self.weld_symbol_data_all
            self.weld_symbol_data_right_angled_beam_right_girder = (
                self.weld_symbol_data_all
            )
        else:
            self.weld_symbol_data_left_angled_beam_channel_beam = {
                "weld_type": build_ele.WeldTypeLeftAngledBeamChannelBeam.value,
                "location": build_ele.LocationLeftAngledBeamChannelBeam.value,
                "groove_type": build_ele.GrooveTypeLeftAngledBeamChannelBeam.value,
                "weld_around": build_ele.WeldAroundLeftAngledBeamChannelBeam.value,
                "field_weld": build_ele.FieldWeldLeftAngledBeamChannelBeam.value,
                "show_size": build_ele.ShowSizeLeftAngledBeamChannelBeam.value,
                "weld_size": build_ele.WeldSizeLeftAngledBeamChannelBeam.value,
                "weld_size0": build_ele.WeldSizeOLeftAngledBeamChannelBeam.value,
                "groove_size": build_ele.GrooveSizeALeftAngledBeamChannelBeam.value,
                "groove_size0": build_ele.GrooveSizeOLeftAngledBeamChannelBeam.value,
                "show_length": build_ele.ShowLengthLeftAngledBeamChannelBeam.value,
                "weld_length": build_ele.WeldLengthLeftAngledBeamChannelBeam.value,
                "weld_length0": build_ele.WeldLengthOLeftAngledBeamChannelBeam.value,
                "show_pitch": build_ele.ShowPitchLeftAngledBeamChannelBeam.value,
                "weld_pitch": build_ele.WeldPitchLeftAngledBeamChannelBeam.value,
                "weld_pitch0": build_ele.WeldPitchOLeftAngledBeamChannelBeam.value,
                "tail_note": build_ele.TailNoteLeftAngledBeamChannelBeam.value,
            }
            self.weld_symbol_data_right_angled_beam_channel_beam = {
                "weld_type": build_ele.WeldTypeRightAngledBeamChannelBeam.value,
                "location": build_ele.LocationRightAngledBeamChannelBeam.value,
                "groove_type": build_ele.GrooveTypeRightAngledBeamChannelBeam.value,
                "weld_around": build_ele.WeldAroundRightAngledBeamChannelBeam.value,
                "field_weld": build_ele.FieldWeldRightAngledBeamChannelBeam.value,
                "show_size": build_ele.ShowSizeRightAngledBeamChannelBeam.value,
                "weld_size": build_ele.WeldSizeRightAngledBeamChannelBeam.value,
                "weld_size0": build_ele.WeldSizeORightAngledBeamChannelBeam.value,
                "groove_size": build_ele.GrooveSizeARightAngledBeamChannelBeam.value,
                "groove_size0": build_ele.GrooveSizeORightAngledBeamChannelBeam.value,
                "show_length": build_ele.ShowLengthRightAngledBeamChannelBeam.value,
                "weld_length": build_ele.WeldLengthRightAngledBeamChannelBeam.value,
                "weld_length0": build_ele.WeldLengthORightAngledBeamChannelBeam.value,
                "show_pitch": build_ele.ShowPitchRightAngledBeamChannelBeam.value,
                "weld_pitch": build_ele.WeldPitchRightAngledBeamChannelBeam.value,
                "weld_pitch0": build_ele.WeldPitchORightAngledBeamChannelBeam.value,
                "tail_note": build_ele.TailNoteRightAngledBeamChannelBeam.value,
            }
            self.weld_symbol_data_bot_beam_left_girder = {
                "weld_type": build_ele.WeldTypeBotBeamLeftGirder.value,
                "location": build_ele.LocationBotBeamLeftGirder.value,
                "groove_type": build_ele.GrooveTypeBotBeamLeftGirder.value,
                "weld_around": build_ele.WeldAroundBotBeamLeftGirder.value,
                "field_weld": build_ele.FieldWeldBotBeamLeftGirder.value,
                "show_size": build_ele.ShowSizeBotBeamLeftGirder.value,
                "weld_size": build_ele.WeldSizeBotBeamLeftGirder.value,
                "weld_size0": build_ele.WeldSizeOBotBeamLeftGirder.value,
                "groove_size": build_ele.GrooveSizeABotBeamLeftGirder.value,
                "groove_size0": build_ele.GrooveSizeOBotBeamLeftGirder.value,
                "show_length": build_ele.ShowLengthBotBeamLeftGirder.value,
                "weld_length": build_ele.WeldLengthBotBeamLeftGirder.value,
                "weld_length0": build_ele.WeldLengthOBotBeamLeftGirder.value,
                "show_pitch": build_ele.ShowPitchBotBeamLeftGirder.value,
                "weld_pitch": build_ele.WeldPitchBotBeamLeftGirder.value,
                "weld_pitch0": build_ele.WeldPitchOBotBeamLeftGirder.value,
                "tail_note": build_ele.TailNoteBotBeamLeftGirder.value,
            }
            self.weld_symbol_data_bot_beam_right_girder = {
                "weld_type": build_ele.WeldTypeBotBeamRightGirder.value,
                "location": build_ele.LocationBotBeamRightGirder.value,
                "groove_type": build_ele.GrooveTypeBotBeamRightGirder.value,
                "weld_around": build_ele.WeldAroundBotBeamRightGirder.value,
                "field_weld": build_ele.FieldWeldBotBeamRightGirder.value,
                "show_size": build_ele.ShowSizeBotBeamRightGirder.value,
                "weld_size": build_ele.WeldSizeBotBeamRightGirder.value,
                "weld_size0": build_ele.WeldSizeOBotBeamRightGirder.value,
                "groove_size": build_ele.GrooveSizeABotBeamRightGirder.value,
                "groove_size0": build_ele.GrooveSizeOBotBeamRightGirder.value,
                "show_length": build_ele.ShowLengthBotBeamRightGirder.value,
                "weld_length": build_ele.WeldLengthBotBeamRightGirder.value,
                "weld_length0": build_ele.WeldLengthOBotBeamRightGirder.value,
                "show_pitch": build_ele.ShowPitchBotBeamRightGirder.value,
                "weld_pitch": build_ele.WeldPitchBotBeamRightGirder.value,
                "weld_pitch0": build_ele.WeldPitchOBotBeamRightGirder.value,
                "tail_note": build_ele.TailNoteBotBeamRightGirder.value,
            }
            self.weld_symbol_data_left_angled_beam_left_girder = {
                "weld_type": build_ele.WeldTypeLeftAngledBeamLeftGirder.value,
                "location": build_ele.LocationLeftAngledBeamLeftGirder.value,
                "groove_type": build_ele.GrooveTypeLeftAngledBeamLeftGirder.value,
                "weld_around": build_ele.WeldAroundLeftAngledBeamLeftGirder.value,
                "field_weld": build_ele.FieldWeldLeftAngledBeamLeftGirder.value,
                "show_size": build_ele.ShowSizeLeftAngledBeamLeftGirder.value,
                "weld_size": build_ele.WeldSizeLeftAngledBeamLeftGirder.value,
                "weld_size0": build_ele.WeldSizeOLeftAngledBeamLeftGirder.value,
                "groove_size": build_ele.GrooveSizeALeftAngledBeamLeftGirder.value,
                "groove_size0": build_ele.GrooveSizeOLeftAngledBeamLeftGirder.value,
                "show_length": build_ele.ShowLengthLeftAngledBeamLeftGirder.value,
                "weld_length": build_ele.WeldLengthLeftAngledBeamLeftGirder.value,
                "weld_length0": build_ele.WeldLengthOLeftAngledBeamLeftGirder.value,
                "show_pitch": build_ele.ShowPitchLeftAngledBeamLeftGirder.value,
                "weld_pitch": build_ele.WeldPitchLeftAngledBeamLeftGirder.value,
                "weld_pitch0": build_ele.WeldPitchOLeftAngledBeamLeftGirder.value,
                "tail_note": build_ele.TailNoteLeftAngledBeamLeftGirder.value,
            }
            self.weld_symbol_data_right_angled_beam_right_girder = {
                "weld_type": build_ele.WeldTypeRightAngledBeamRightGirder.value,
                "location": build_ele.LocationRightAngledBeamRightGirder.value,
                "groove_type": build_ele.GrooveTypeRightAngledBeamRightGirder.value,
                "weld_around": build_ele.WeldAroundRightAngledBeamRightGirder.value,
                "field_weld": build_ele.FieldWeldRightAngledBeamRightGirder.value,
                "show_size": build_ele.ShowSizeRightAngledBeamRightGirder.value,
                "weld_size": build_ele.WeldSizeRightAngledBeamRightGirder.value,
                "weld_size0": build_ele.WeldSizeORightAngledBeamRightGirder.value,
                "groove_size": build_ele.GrooveSizeARightAngledBeamRightGirder.value,
                "groove_size0": build_ele.GrooveSizeORightAngledBeamRightGirder.value,
                "show_length": build_ele.ShowLengthRightAngledBeamRightGirder.value,
                "weld_length": build_ele.WeldLengthRightAngledBeamRightGirder.value,
                "weld_length0": build_ele.WeldLengthORightAngledBeamRightGirder.value,
                "show_pitch": build_ele.ShowPitchRightAngledBeamRightGirder.value,
                "weld_pitch": build_ele.WeldPitchRightAngledBeamRightGirder.value,
                "weld_pitch0": build_ele.WeldPitchORightAngledBeamRightGirder.value,
                "tail_note": build_ele.TailNoteRightAngledBeamRightGirder.value,
            }

        # ---------------------------- Attributes fields
        self.weight_measurement = build_ele.WeightAttributeCombobox.value
        self.weight = 0.0

    def create(self):
        # TODO replace with dynamic data later
        # values are in inches
        com_prop = AllplanBaseElements.CommonProperties()
        com_prop.GetGlobalProperties()

        self.model_ele_list.extend(self.create_stiffener_plates())
        self.model_ele_list.extend(self.create_connector_plates())

        self.model_ele_list.extend(self.create_connector_beams())
        self.model_ele_list.extend(self.create_channel_beam())
        # Will be modified further
        self.model_ele_list.extend(self.create_lean_connector_beams())
        self.model_ele_list.extend(self.create_studs())

        self.create_bolts()
        self.model_ele_list = self.subtract_bolts_from_list(self.model_ele_list)

        if self.create_views_bool:
            view_ele_list, symbol_ele_list = self.create_views()
            self.views_ele_list.extend(view_ele_list)

        if self.z_rotation:
            rot_mat = AllplanGeo.Matrix3D()
            rot_mat.Rotation(
                AllplanGeo.Line3D(AllplanGeo.Point3D(), AllplanGeo.Point3D(0, 0, 1000)),
                self.get_degree_angle(self.z_rotation),
            )
            self.model_ele_list = self.rotate_model_elements(self.model_ele_list, rot_mat)

        if self.create_views_bool:
            self.model_ele_list.extend(symbol_ele_list)

        if self.create_as_PP:
            self.create_python_part()

        if self.create_views_bool:
            self.model_ele_list.extend(self.views_ele_list)

        handles_list = self.create_handles()

        self.model_ele_list.extend(self.debug_ele_list)

        return self.model_ele_list, handles_list

    def create_connector_beams(self):
        """
        Create left angled, right angled, bottom and top beams.
        """
        # connector_beams = []
        com_prop = AllplanBaseElements.CommonProperties()
        com_prop.GetGlobalProperties()

        data_bot_bar = (
            json.loads(self.build_ele.SectionPolygonBotBar.value)
            if len(self.build_ele.SectionPolygonBotBar.value)
            else self.default_data_L_shaped_1
        )
        self.bottom_beam_data = data_bot_bar
        self.bottom_beam_data["multiplier"] = self.build_ele.MultiplierBotBar.value
        # print("data_bot_bar", data_bot_bar)
        start_pnt, end_vector, bot_bar = self.__create_bar(
            data_bot_bar,
            com_prop,
            self.left_bot_connector_plate_data["width"],
            self.left_beam_stiffener_plate_data["width"],
            self.left_beam_x_offset,
            self.right_bot_connector_plate_data["width"],
            self.right_beam_stiffener_plate_data["width"],
            self.right_beam_x_offset,
            self.left_beam_z_offset,
            self.right_beam_z_offset,
            self.left_connector_plates,
            self.right_connector_plates,
            self.x_offset,
            self.left_beam_web_thickness,
            self.right_beam_web_thickness,
            self.bot_beam_end_entry_length,
            self.bot_beam_start_entry_length,
            self.z_offset,
            self.left_beam_height,
            self.right_beam_height,
            self.build_ele.MultiplierBotBar.value,
            self.left_beam_flange_thickness,
            self.bot_beam_start_entry_height,
            self.bot_beam_end_entry_height,
            True,
            -self.__get_max_stiffener_plate_thickness(),
            self.build_ele.IsRounded.value,
        )
        self.bot_beam_start_pnt = start_pnt
        self.bot_beam_end_pnt = start_pnt + end_vector
        self.bot_beam_element = bot_bar
        self.bottom_beam_data["end_vector"] = end_vector

        self.weight += self.__calculate_beam_weight(
            end_vector.GetLength(),
            data_bot_bar["W"],
            True if self.bottom_beam_data["multiplier"] != 1 else False,
        )

        return [bot_bar]

    def create_lean_connector_beams(self):
        com_prop = AllplanBaseElements.CommonProperties()
        com_prop.GetGlobalProperties()
        detail_type = 0  # L-shaped

        data_left_beam = (
            json.loads(self.build_ele.SectionPolygonLeftAngledBar.value)
            if len(self.build_ele.SectionPolygonLeftAngledBar.value)
            else self.default_data_L_shaped_2
        )

        data_right_beam = (
            json.loads(self.section_polygon_right_angled_bar)
            if len(self.section_polygon_right_angled_bar)
            else self.default_data_L_shaped_2
        )

        data_left_beam["multiplier"] = self.build_ele.MultiplierLeftAngledBar.value
        data_right_beam["multiplier"] = self.multiplier_right_angled_bar

        sin_b, cos_b, tg_b = self.__calculate_angle_info(
            self.left_lean_beam_entry_data["tilt_angle"]
            + self.channel_beam_data["tilt_angle"]
        )
        # indent for insertion point in the center of inertia
        # left_beam_delta_x, left_beam_delta_z = self.__calculate_delta(
        #     data_left_beam, sin_b, cos_b
        # )
        left_beam_delta_x, left_beam_delta_z = 0, 0

        # print(
        #     "left_beam_delta_x, left_beam_delta_z: ", left_beam_delta_x, left_beam_delta_z
        # )

        if not self.left_connector_plates:
            left_lean_offset_x = (
                self.left_beam_web_thickness / 2 + self.left_beam_x_offset
            )
        else:
            left_lean_offset_x = (
                self.left_beam_web_thickness / 2
                + self.left_beam_x_offset
                + self.left_bot_connector_plate_data["width"]
                - self.left_lean_beam_entry_data["width_indent"]
                - left_beam_delta_x
            )

        left_lean_beam_offset_y = 0

        left_lean_beam_offset_z = (
            -self.left_beam_height
            + self.left_beam_z_offset
            + self.left_bot_connector_plate_data["height"]
            - self.left_lean_beam_entry_data["top_offset"]
            + self.left_beam_flange_thickness
            + left_beam_delta_z
        )

        start_point_left_beam = AllplanGeo.Point3D(
            left_lean_offset_x, left_lean_beam_offset_y, left_lean_beam_offset_z
        )

        left_beam_end_x, left_beam_end_z = self.__calculate_lean_beam_point(
            self.channel_beam_data["tilt_angle"],
            self.left_lean_beam_entry_data["vertical_offset_to_center"],
            self.left_lean_beam_entry_data["horizontal_offset_to_center"],
        )

        # shift insertion point from center of inertia to corner
        # delta_x, delta_z = self.__calculate_delta(data_left_beam, sin_b, cos_b, tg_b)

        # end_point_left_beam = start_point_left_beam + AllplanGeo.Point3D(
        #     left_beam_dist_x + delta_x, 0, left_beam_dist_z + delta_z
        # )
        end_point_left_beam = AllplanGeo.Point3D(left_beam_end_x, 0, left_beam_end_z)

        self.left_angled_beam_start_pnt = start_point_left_beam
        self.left_angled_beam_end_pnt = end_point_left_beam

        self.weight += self.__calculate_beam_weight(
            AllplanGeo.Vector3D(start_point_left_beam, end_point_left_beam).GetLength(),
            data_left_beam["W"],
            True if data_left_beam["multiplier"] != 1 else False,
        )

        left_beam = ConnectorBeam(
            data_left_beam,
            AllplanGeo.Vector3D(start_point_left_beam, end_point_left_beam),
            1,
            self.build_ele.MultiplierLeftAngledBar.value,
            self.build_ele.IsRounded.value,
            detail_type,
        )

        # =====================
        sin_b, cos_b, tg_b = self.__calculate_angle_info(
            self.right_lean_beam_entry_data["tilt_angle"]
            + self.channel_beam_data["tilt_angle"]
        )
        # indent for insertion point in the center of inertia
        # right_beam_delta_x, right_beam_delta_z = self.__calculate_delta(
        #     data_right_beam, sin_b, cos_b
        # )
        right_beam_delta_x, right_beam_delta_z = 0, 0

        # print(
        #     "right_beam_delta_x, right_beam_delta_z: ",
        #     right_beam_delta_x,
        #     right_beam_delta_z,
        # )

        if not self.right_connector_plates:
            right_lean_offset_x = (
                self.x_offset
                - self.right_beam_web_thickness
                - self.right_beam_x_offset / 2
            )
        else:
            right_lean_offset_x = (
                self.x_offset
                - self.right_beam_web_thickness / 2
                - self.right_beam_x_offset
                - self.right_bot_connector_plate_data["width"]
                + self.right_lean_beam_entry_data["width_indent"]
                + right_beam_delta_x
            )

        right_lean_beam_offset_y = 0

        right_lean_beam_offset_z = (
            -self.right_beam_height
            + self.right_beam_z_offset
            + self.right_bot_connector_plate_data["height"]
            - self.right_lean_beam_entry_data["top_offset"]
            + self.right_beam_flange_thickness
            + right_beam_delta_z
            + self.z_offset
        )

        end_point_right_beam = AllplanGeo.Point3D(
            right_lean_offset_x, right_lean_beam_offset_y, right_lean_beam_offset_z
        )

        right_beam_start_x, right_beam_start_z = self.__calculate_lean_beam_point(
            self.channel_beam_data["tilt_angle"],
            self.right_lean_beam_entry_data["vertical_offset_to_center"],
            self.right_lean_beam_entry_data["horizontal_offset_to_center"],
            -1,
        )

        # shift insertion point from center of inertia to corner
        # delta_x, delta_z = self.__calculate_delta(data_right_beam, sin_b, cos_b, tg_b)

        # start_point_right_beam = end_point_right_beam - AllplanGeo.Point3D(
        #     right_beam_dist_z + delta_z,
        #     0,
        #     -right_beam_dist_x - delta_x,
        # )
        start_point_right_beam = AllplanGeo.Point3D(
            right_beam_start_x, 0, right_beam_start_z
        )
        self.right_angled_beam_start_pnt = start_point_right_beam
        self.right_angled_beam_end_pnt = end_point_right_beam

        self.weight += self.__calculate_beam_weight(
            AllplanGeo.Vector3D(start_point_left_beam, end_point_left_beam).GetLength(),
            data_right_beam["W"],
            True if data_right_beam["multiplier"] != 1 else False,
        )

        right_beam = ConnectorBeam(
            data_right_beam,
            AllplanGeo.Vector3D(start_point_right_beam, end_point_right_beam),
            -1,
            self.multiplier_right_angled_bar,
            self.build_ele.IsRounded.value,
            detail_type,
        )
        # print("\n===============>>")

        return [
            left_beam.create_3D_model_element(com_prop, start_point_left_beam),
            right_beam.create_3D_model_element(com_prop, start_point_right_beam),
        ]

    def create_channel_beam(self):
        com_prop = AllplanBaseElements.CommonProperties()

        data_channel_beam = (
            json.loads(self.build_ele.SectionPolygonChannelBeam.value)
            if len(self.build_ele.SectionPolygonChannelBeam.value)
            else self.default_data_C_shaped
        )

        self.channel_beam_data = data_channel_beam
        self.channel_beam_data["multiplier"] = self.build_ele.MultiplierChannelBeam.value
        detail_type = 1
        # no connector plates for both sides
        left_connector_plates = False
        right_connector_plates = False

        start_point, end_vector, channel_beam = self.__create_bar(
            data_channel_beam,
            com_prop,
            0,
            self.left_beam_stiffener_plate_data["width"],
            self.left_beam_x_offset,
            0,
            self.right_beam_stiffener_plate_data["width"],
            self.right_beam_stiffener_plate_data["width"],
            self.left_beam_z_offset,
            self.right_beam_z_offset,
            left_connector_plates,
            right_connector_plates,
            self.x_offset,
            self.left_beam_web_thickness,
            self.right_beam_web_thickness,
            self.channel_beam_entry_data["end_entry_length"],
            self.channel_beam_entry_data["start_entry_length"],
            -self.z_offset,
            self.left_beam_height,
            self.right_beam_height,
            self.build_ele.MultiplierChannelBeam.value,
            self.left_beam_flange_thickness,
            self.channel_beam_entry_data["start_entry_height"]
            + data_channel_beam["d"] * self.channel_beam_data["multiplier"] / 2,
            self.channel_beam_entry_data["end_entry_height"]
            + data_channel_beam["d"] * self.channel_beam_data["multiplier"] / 2,
            False,
            -2 * self.channel_beam_data["xb"] * self.channel_beam_data["multiplier"]
            - self.__get_max_stiffener_plate_thickness(),
            self.build_ele.IsRoundedChannelBeam.value,
            is_channel_beam=True,
            detail_type=detail_type,
        )

        self.weight += self.__calculate_beam_weight(
            end_vector.GetLength(),
            data_channel_beam["W"],
            True if data_channel_beam["multiplier"] != 1 else False,
        )

        # TODO in separate function
        length = AllplanGeo.Vector3D.GetLength(end_vector)
        channel_beam_angle = math.degrees(math.acos(end_vector.X / length))
        shift_sign = math.copysign(1, end_vector.Z)
        self.channel_beam_data["tilt_angle"] = channel_beam_angle

        transform_profile = AllplanGeo.Matrix3D()
        transform_profile.Rotation(
            AllplanGeo.Line3D(0, 0, 0, 1, 0, 0), self.get_degree_angle(180)
        )

        channel_beam_geometry = channel_beam.get_geometry()
        channel_beam_geometry = AllplanGeo.Transform(
            channel_beam_geometry, transform_profile
        )
        channel_beam_geometry, shift_x = self.__cut_edges(
            channel_beam_geometry,
            channel_beam_angle,
            data_channel_beam,
            length,
            -shift_sign,
        )
        channel_beam.set_geometry(channel_beam_geometry)

        self.channel_beam_data["start_point"] = start_point - AllplanGeo.Point3D(
            shift_x, 0, 0
        )
        self.channel_beam_data["end_vector"] = end_vector

        self.channel_beam_element = channel_beam.create_3D_model_element(
            com_prop, self.channel_beam_data["start_point"]
        )

        return [self.channel_beam_element]

    def __cut_edges(self, beam_geometry, beam_angle, beam_data, beam_length, shift_sign):
        # cut edges of beam, so they are || axis Z

        if beam_angle == 0:
            return beam_geometry, 0

        sin_a, cos_a, _ = self.__calculate_angle_info(beam_angle)

        shift_x = sin_a * beam_data["d"] * beam_data["multiplier"]
        shift_y = 2 * beam_data["bf"] * beam_data["multiplier"]
        shift_z = 2 * cos_a * beam_data["d"] * beam_data["multiplier"]

        end_beam_z = sin_a * beam_length
        end_beam_x = cos_a * beam_length

        intersect_polyhedron = AllplanGeo.Polyhedron3D.CreateCuboid(
            shift_x, shift_y, shift_z
        )

        intersect_geometry_left = self.__define_intersection(
            -shift_x / 2, -shift_y / 2, -shift_z / 2, intersect_polyhedron, beam_geometry
        )

        intersect_geometry_right = self.__define_intersection(
            end_beam_x + shift_x / 2,
            -shift_y / 2,
            end_beam_z * shift_sign - shift_z / 2,
            intersect_polyhedron,
            beam_geometry,
        )

        err, subtract_geometry = AllplanGeo.MakeSubtraction(
            beam_geometry, intersect_geometry_left
        )
        err, subtract_geometry = AllplanGeo.MakeSubtraction(
            subtract_geometry, intersect_geometry_right
        )

        return subtract_geometry, shift_x / 2

    def __define_intersection(
        self, shift_x, shift_y, shift_z, intersect_polyhedron, main_geometry
    ):
        trans_to_ref_point = AllplanGeo.Matrix3D()
        trans_to_ref_point.Translate(AllplanGeo.Vector3D(shift_x, shift_y, shift_z))

        intersect_polyhedron = AllplanGeo.Transform(
            intersect_polyhedron, trans_to_ref_point
        )
        err, intersect_geometry = AllplanGeo.MakeIntersection(
            main_geometry, intersect_polyhedron
        )

        return intersect_geometry

    def subtract_bolts_from_list(self, ele_list):
        """
        Create left angled, right angled, bottom and top beams.
        """
        new_ele_list = []
        if len(ele_list) > 0:
            for ele in ele_list:
                geo_obj = ele.GetGeometryObject()
                for bolt in self.bolts_builder.get_subtraction_geo_list():
                    err, new_geo_obj = AllplanGeo.MakeSubtraction(geo_obj, bolt)
                    if err == AllplanGeo.eGeometryErrorCode.eOK:
                        geo_obj = new_geo_obj
                    else:
                        print("Error: cannot subtract bolts from geometry of object")
                ele.SetGeometryObject(geo_obj)
                new_ele_list.append(ele)

        return new_ele_list

    def create_bolts(self):  # noqa C901
        """
        Create bolts for connector plates and beams using BoltsBuilder module
        """
        # Generate data for connector plate bolts creation
        connector_plate_bolt_data = {
            "left_bot_connector_plate_bolt_data": None,
            "right_bot_connector_plate_bolt_data": None,
            "left_top_channel_beam_bolt_data": None,
            "right_top_channel_beam_bolt_data": None,
        }

        channel_beam_data = self.channel_beam_data
        start_pnt = channel_beam_data["start_point"]
        end_vector = channel_beam_data["end_vector"]

        end_vector = AllplanGeo.Rotate(
            end_vector,
            AllplanGeo.Axis3D(AllplanGeo.Point3D(0, 0, 0), AllplanGeo.Vector3D(1, 0, 0)),
            AllplanGeo.Angle(math.pi),
        )

        end_pnt = start_pnt + end_vector

        channel_beam_vec = AllplanGeo.Vector3D(start_pnt, end_pnt)
        move_vec = AllplanGeo.Vector3D(channel_beam_vec.Z, 0, -channel_beam_vec.X)
        move_vec.Normalize(
            (channel_beam_data["d"] / 2.0) * channel_beam_data["multiplier"]
        )
        start_pnt1 = AllplanGeo.Move(start_pnt, move_vec)
        end_pnt1 = AllplanGeo.Move(end_pnt, move_vec)
        move_vec = AllplanGeo.Vector3D(-channel_beam_vec.Z, 0, channel_beam_vec.X)
        move_vec.Normalize(
            (channel_beam_data["d"] / 2.0) * channel_beam_data["multiplier"]
        )
        start_pnt2 = AllplanGeo.Move(start_pnt, move_vec)
        end_pnt2 = AllplanGeo.Move(end_pnt, move_vec)

        left_stiffener_intersection_axis2d_1 = AllplanGeo.Axis2D(
            AllplanGeo.Point2D(
                self.left_beam_web_thickness / 2
                + self.left_beam_stiffener_plate_data["width"],
                0,
            ),
            AllplanGeo.Vector2D(0, 1),
        )
        _, intersect_pnt_left_1 = AllplanGeo.IntersectionCalculus(
            left_stiffener_intersection_axis2d_1,
            AllplanGeo.Line2D(start_pnt1.X, start_pnt1.Z, end_pnt1.X, end_pnt1.Z),
        )
        _, intersect_pnt_left_2 = AllplanGeo.IntersectionCalculus(
            left_stiffener_intersection_axis2d_1,
            AllplanGeo.Line2D(start_pnt2.X, start_pnt2.Z, end_pnt2.X, end_pnt2.Z),
        )

        left_stiffener_intersection_axis2d_2 = AllplanGeo.Axis2D(
            AllplanGeo.Point2D(
                self.left_beam_web_thickness / 2.0
                + self.left_beam_stiffener_plate_data["width"]
                - self.channel_beam_entry_data["start_entry_length"],
                0,
            ),
            AllplanGeo.Vector2D(0, 1),
        )
        _, intersect_pnt_left_3 = AllplanGeo.IntersectionCalculus(
            left_stiffener_intersection_axis2d_2,
            AllplanGeo.Line2D(start_pnt1.X, start_pnt1.Z, end_pnt1.X, end_pnt1.Z),
        )
        _, intersect_pnt_left_4 = AllplanGeo.IntersectionCalculus(
            left_stiffener_intersection_axis2d_2,
            AllplanGeo.Line2D(start_pnt2.X, start_pnt2.Z, end_pnt2.X, end_pnt2.Z),
        )

        connector_plate_bolt_data["left_top_channel_beam_bolt_data"] = dict(
            self.left_top_channel_beam_bolt_data
        )
        dim_pnt1 = AllplanGeo.Point3D(
            self.left_beam_web_thickness / 2.0
            + self.left_beam_stiffener_plate_data["width"]
            - self.channel_beam_entry_data["start_entry_length"],
            0,
            max([intersect_pnt_left_1.Y, intersect_pnt_left_3.Y]),
        )
        dim_pnt2 = AllplanGeo.Point3D(
            self.left_beam_web_thickness / 2.0
            + self.left_beam_stiffener_plate_data["width"],
            0,
            min([intersect_pnt_left_2.Y, intersect_pnt_left_4.Y]),
        )

        connector_plate_bolt_data["left_top_channel_beam_bolt_data"][
            "dim_pnt1"
        ] = dim_pnt1
        connector_plate_bolt_data["left_top_channel_beam_bolt_data"][
            "dim_pnt2"
        ] = dim_pnt2

        connector_plate_bolt_data["right_top_channel_beam_bolt_data"] = dict(
            self.right_top_channel_beam_bolt_data
        )

        right_stiffener_intersection_axis2d_1 = AllplanGeo.Axis2D(
            AllplanGeo.Point2D(
                self.x_offset
                - self.right_beam_web_thickness / 2
                - self.right_beam_stiffener_plate_data["width"],
                0,
            ),
            AllplanGeo.Vector2D(0, 1),
        )

        _, intersect_pnt_right_1 = AllplanGeo.IntersectionCalculus(
            right_stiffener_intersection_axis2d_1,
            AllplanGeo.Line2D(start_pnt1.X, start_pnt1.Z, end_pnt1.X, end_pnt1.Z),
        )
        _, intersect_pnt_right_2 = AllplanGeo.IntersectionCalculus(
            right_stiffener_intersection_axis2d_1,
            AllplanGeo.Line2D(start_pnt2.X, start_pnt2.Z, end_pnt2.X, end_pnt2.Z),
        )
        right_stiffener_intersection_axis2d_2 = AllplanGeo.Axis2D(
            AllplanGeo.Point2D(
                self.x_offset
                - self.right_beam_web_thickness / 2.0
                - self.right_beam_stiffener_plate_data["width"]
                + self.channel_beam_entry_data["end_entry_length"],
                0,
            ),
            AllplanGeo.Vector2D(0, 1),
        )
        _, intersect_pnt_right_3 = AllplanGeo.IntersectionCalculus(
            right_stiffener_intersection_axis2d_2,
            AllplanGeo.Line2D(start_pnt1.X, start_pnt1.Z, end_pnt1.X, end_pnt1.Z),
        )
        _, intersect_pnt_right_4 = AllplanGeo.IntersectionCalculus(
            right_stiffener_intersection_axis2d_2,
            AllplanGeo.Line2D(start_pnt2.X, start_pnt2.Z, end_pnt2.X, end_pnt2.Z),
        )

        dim_pnt1 = AllplanGeo.Point3D(
            self.x_offset
            - self.right_beam_web_thickness / 2.0
            - self.right_beam_stiffener_plate_data["width"],
            0,
            max([intersect_pnt_right_1.Y, intersect_pnt_right_3.Y]),
        )
        dim_pnt2 = AllplanGeo.Point3D(
            self.x_offset
            - self.right_beam_web_thickness / 2.0
            - self.right_beam_stiffener_plate_data["width"]
            + self.channel_beam_entry_data["end_entry_length"],
            0,
            min([intersect_pnt_right_2.Y, intersect_pnt_right_4.Y]),
        )

        connector_plate_bolt_data["right_top_channel_beam_bolt_data"][
            "dim_pnt1"
        ] = dim_pnt1
        connector_plate_bolt_data["right_top_channel_beam_bolt_data"][
            "dim_pnt2"
        ] = dim_pnt2

        if self.left_connector_plates:
            connector_plate_bolt_data["left_bot_connector_plate_bolt_data"] = dict(
                self.left_bot_connector_plate_bolts_data
            )
            dim_pnt1 = AllplanGeo.Point3D(
                self.left_beam_web_thickness / 2.0 + self.left_beam_x_offset,
                0,
                -self.left_beam_height
                + self.left_beam_flange_thickness
                + self.left_beam_z_offset,
            )
            dim_pnt2 = AllplanGeo.Point3D(
                self.left_beam_web_thickness / 2.0
                + self.left_beam_stiffener_plate_data["width"],
                0,
                -self.left_beam_height
                + self.left_beam_flange_thickness
                + self.left_beam_z_offset
                + self.left_bot_connector_plate_data["height"],
            )
            connector_plate_bolt_data["left_bot_connector_plate_bolt_data"][
                "dim_pnt1"
            ] = dim_pnt1
            connector_plate_bolt_data["left_bot_connector_plate_bolt_data"][
                "dim_pnt2"
            ] = dim_pnt2

        if self.right_connector_plates:
            connector_plate_bolt_data["right_bot_connector_plate_bolt_data"] = dict(
                self.right_bot_connector_plate_bolts_data
            )
            dim_pnt1 = AllplanGeo.Point3D(
                self.x_offset
                - self.right_beam_web_thickness / 2.0
                - self.right_beam_stiffener_plate_data["width"],
                0,
                self.z_offset
                - self.right_beam_height
                + self.right_beam_flange_thickness
                + self.right_beam_z_offset,
            )
            dim_pnt2 = AllplanGeo.Point3D(
                self.x_offset
                - self.right_beam_web_thickness / 2.0
                - self.right_beam_x_offset,
                0,
                self.z_offset
                - self.right_beam_height
                + self.right_beam_flange_thickness
                + self.right_beam_z_offset
                + self.right_bot_connector_plate_data["height"],
            )
            connector_plate_bolt_data["right_bot_connector_plate_bolt_data"][
                "dim_pnt1"
            ] = dim_pnt1
            connector_plate_bolt_data["right_bot_connector_plate_bolt_data"][
                "dim_pnt2"
            ] = dim_pnt2

        # Generate data for beam bolts creation
        beam_bolt_data = {
            "bot_beam_bolt_data": None,
            "left_angled_beam_bolt_data": None,
            "right_angled_beam_bolt_data": None,
        }
        if self.connection_type == 1:
            bot_beam_start_pnt = self.bot_beam_start_pnt
            bot_beam_end_pnt = self.bot_beam_end_pnt

            left_angled_beam_start_pnt = self.left_angled_beam_start_pnt
            left_angled_beam_end_pnt = self.left_angled_beam_end_pnt

            right_angled_beam_start_pnt = self.right_angled_beam_start_pnt
            right_angled_beam_end_pnt = self.right_angled_beam_end_pnt

            if self.bolt_placement_type == 2:
                data_bot_bar = (
                    json.loads(self.build_ele.SectionPolygonBotBar.value)
                    if len(self.build_ele.SectionPolygonBotBar.value)
                    else self.default_data_L_shaped_1
                )
                bot_beam_vec = AllplanGeo.Vector3D(bot_beam_start_pnt, bot_beam_end_pnt)
                move_vec = AllplanGeo.Vector3D(bot_beam_vec.Z, 0, -bot_beam_vec.X)
                move_vec.Normalize(
                    (data_bot_bar["bw"] / 2.0 - data_bot_bar["xb"])
                    * self.build_ele.MultiplierBotBar.value
                )
                bot_beam_start_pnt = bot_beam_start_pnt + move_vec
                bot_beam_end_pnt = bot_beam_end_pnt + move_vec

                data_left_angled_bar = (
                    json.loads(self.build_ele.SectionPolygonLeftAngledBar.value)
                    if len(self.build_ele.SectionPolygonLeftAngledBar.value)
                    else self.default_data_L_shaped_2
                )
                left_angled_beam_vec = AllplanGeo.Vector3D(
                    left_angled_beam_start_pnt, left_angled_beam_end_pnt
                )
                move_vec = AllplanGeo.Vector3D(
                    left_angled_beam_vec.Z, 0, -left_angled_beam_vec.X
                )
                move_vec.Normalize(
                    (data_left_angled_bar["bw"] / 2.0 - data_left_angled_bar["xb"])
                    * self.build_ele.MultiplierLeftAngledBar.value
                )
                left_angled_beam_start_pnt = left_angled_beam_start_pnt + move_vec
                left_angled_beam_end_pnt = left_angled_beam_end_pnt + move_vec

                data_right_angled_bar = (
                    json.loads(self.build_ele.SectionPolygonRightAngledBar.value)
                    if len(self.build_ele.SectionPolygonRightAngledBar.value)
                    else self.default_data_L_shaped_2
                )
                right_angled_beam_vec = AllplanGeo.Vector3D(
                    right_angled_beam_start_pnt, right_angled_beam_end_pnt
                )
                move_vec = AllplanGeo.Vector3D(
                    right_angled_beam_vec.Z, 0, -right_angled_beam_vec.X
                )
                move_vec.Normalize(
                    (data_right_angled_bar["bw"] / 2.0 - data_right_angled_bar["xb"])
                    * self.build_ele.MultiplierRightAngledBar.value
                )
                right_angled_beam_start_pnt = right_angled_beam_start_pnt + move_vec
                right_angled_beam_end_pnt = right_angled_beam_end_pnt + move_vec

            # Calculate entry lengths for left and right angled beams
            left_beam_start_entry_length = 0
            line = AllplanGeo.Line2D(
                left_angled_beam_start_pnt.X,
                left_angled_beam_start_pnt.Z,
                left_angled_beam_end_pnt.X,
                left_angled_beam_end_pnt.Z,
            )
            polyline = AllplanGeo.Polyline2D()
            if self.left_connector_plates:
                polyline += AllplanGeo.Point2D(
                    self.left_beam_web_thickness / 2.0 + self.left_beam_x_offset,
                    -self.left_beam_height
                    + self.left_beam_flange_thickness
                    + self.left_beam_z_offset
                    + self.left_bot_connector_plate_data["height"],
                )
                polyline += AllplanGeo.Point2D(
                    self.left_beam_web_thickness / 2.0
                    + self.left_beam_x_offset
                    + self.left_bot_connector_plate_data["width"],
                    -self.left_beam_height
                    + self.left_beam_flange_thickness
                    + self.left_beam_z_offset
                    + self.left_bot_connector_plate_data["height"],
                )
                polyline += AllplanGeo.Point2D(
                    self.left_beam_web_thickness / 2.0
                    + self.left_beam_x_offset
                    + self.left_bot_connector_plate_data["width"],
                    -self.left_beam_height
                    + self.left_beam_flange_thickness
                    + self.left_beam_z_offset,
                )
            else:
                polyline += AllplanGeo.Point2D(
                    self.left_beam_web_thickness / 2.0
                    + self.left_beam_stiffener_plate_data["width"],
                    0,
                )
                polyline += AllplanGeo.Point2D(
                    self.left_beam_web_thickness / 2.0
                    + self.left_beam_stiffener_plate_data["width"],
                    -self.left_beam_height,
                )
            res_bool, res_pnts = AllplanGeo.IntersectionCalculus(line, polyline)
            if res_bool:
                left_beam_start_entry_length = AllplanGeo.Vector2D(
                    line.GetStartPoint(), AllplanGeo.Point2D(res_pnts[0].X, res_pnts[0].Y)
                ).GetLength()

            right_beam_end_entry_length = 0
            line = AllplanGeo.Line2D(
                right_angled_beam_start_pnt.X,
                right_angled_beam_start_pnt.Z,
                right_angled_beam_end_pnt.X,
                right_angled_beam_end_pnt.Z,
            )
            polyline = AllplanGeo.Polyline2D()
            if self.right_connector_plates:
                polyline += AllplanGeo.Point2D(
                    self.x_offset
                    - self.right_beam_web_thickness / 2.0
                    - self.right_beam_x_offset
                    - self.right_bot_connector_plate_data["width"],
                    self.z_offset
                    - self.right_beam_height
                    + self.right_beam_flange_thickness
                    + self.right_beam_z_offset,
                )
                polyline += AllplanGeo.Point2D(
                    self.x_offset
                    - self.right_beam_web_thickness / 2.0
                    - self.right_beam_x_offset
                    - self.right_bot_connector_plate_data["width"],
                    self.z_offset
                    - self.right_beam_height
                    + self.right_beam_flange_thickness
                    + self.right_beam_z_offset
                    + self.right_bot_connector_plate_data["height"],
                )
                polyline += AllplanGeo.Point2D(
                    self.x_offset
                    - self.right_beam_web_thickness / 2.0
                    - self.right_beam_x_offset,
                    self.z_offset
                    - self.right_beam_height
                    + self.right_beam_flange_thickness
                    + self.right_beam_z_offset
                    + self.right_bot_connector_plate_data["height"],
                )
            else:
                polyline += AllplanGeo.Point2D(
                    self.x_offset
                    - self.right_beam_web_thickness / 2.0
                    - self.right_beam_stiffener_plate_data["width"],
                    self.z_offset,
                )
                polyline += AllplanGeo.Point2D(
                    self.x_offset
                    - self.right_beam_web_thickness / 2.0
                    - self.right_beam_stiffener_plate_data["width"],
                    self.z_offset - self.right_beam_height,
                )
            res_bool, res_pnts = AllplanGeo.IntersectionCalculus(line, polyline)
            if res_bool:
                right_beam_end_entry_length = AllplanGeo.Vector2D(
                    line.GetEndPoint(), AllplanGeo.Point2D(res_pnts[0].X, res_pnts[0].Y)
                ).GetLength()

            # print("\nleft_beam_start_entry_length: ", left_beam_start_entry_length)
            # print("right_beam_end_entry_length: ", right_beam_end_entry_length)

            if left_beam_start_entry_length:
                left_angled_beam_bolt_data = {
                    "beam_start_pnt": left_angled_beam_start_pnt,
                    "beam_start_entry_length": left_beam_start_entry_length,
                    "beam_end_pnt": left_angled_beam_end_pnt,
                    "beam_end_entry_length": 0,
                    "diameter1": self.connection_beam_bolt_diameter,
                    "number1": self.connection_beam_bolt_number,
                    "start_distance1": self.connection_beam_bolt_start,
                    "end_distance1": self.connection_beam_bolt_end,
                    "diameter2": 0,
                    "number2": 0,
                    "start_distance2": 0,
                    "end_distance2": 0,
                }
            else:
                left_angled_beam_bolt_data = None

            if right_beam_end_entry_length:
                right_angled_beam_bolt_data = {
                    "beam_start_pnt": right_angled_beam_start_pnt,
                    "beam_start_entry_length": 0,
                    "beam_end_pnt": right_angled_beam_end_pnt,
                    "beam_end_entry_length": right_beam_end_entry_length,
                    "diameter1": 0,
                    "number1": 0,
                    "start_distance1": 0,
                    "end_distance1": 0,
                    "diameter2": self.connection_beam_bolt_diameter,
                    "number2": self.connection_beam_bolt_number,
                    "start_distance2": self.connection_beam_bolt_start,
                    "end_distance2": self.connection_beam_bolt_end,
                }
            else:
                right_angled_beam_bolt_data = None

            bot_beam_bolt_data = {
                "beam_start_pnt": bot_beam_start_pnt,
                "beam_start_entry_length": self.bot_beam_start_entry_length,
                "beam_end_pnt": bot_beam_end_pnt,
                "beam_end_entry_length": self.bot_beam_end_entry_length,
                "diameter1": self.connection_beam_bolt_diameter,
                "number1": self.connection_beam_bolt_number,
                "start_distance1": self.connection_beam_bolt_start,
                "end_distance1": self.connection_beam_bolt_end,
                "diameter2": self.connection_beam_bolt_diameter,
                "number2": self.connection_beam_bolt_number,
                "start_distance2": self.connection_beam_bolt_start,
                "end_distance2": self.connection_beam_bolt_end,
            }
            if not self.left_connector_plates:
                left_angled_beam_bolt_data[
                    "diameter1"
                ] = self.connection_beam_fascia_bolt_diameter
                left_angled_beam_bolt_data[
                    "number1"
                ] = self.connection_beam_fascia_bolt_number
                left_angled_beam_bolt_data[
                    "start_distance1"
                ] = self.connection_beam_fascia_bolt_start
                left_angled_beam_bolt_data[
                    "end_distance1"
                ] = self.connection_beam_fascia_bolt_end

                bot_beam_bolt_data[
                    "diameter1"
                ] = self.connection_beam_fascia_bolt_diameter
                bot_beam_bolt_data["number1"] = self.connection_beam_fascia_bolt_number
                bot_beam_bolt_data[
                    "start_distance1"
                ] = self.connection_beam_fascia_bolt_start
                bot_beam_bolt_data["end_distance1"] = self.connection_beam_fascia_bolt_end
            if not self.right_connector_plates:
                right_angled_beam_bolt_data[
                    "diameter2"
                ] = self.connection_beam_fascia_bolt_diameter
                right_angled_beam_bolt_data[
                    "number2"
                ] = self.connection_beam_fascia_bolt_number
                right_angled_beam_bolt_data[
                    "start_distance2"
                ] = self.connection_beam_fascia_bolt_start
                right_angled_beam_bolt_data[
                    "end_distance2"
                ] = self.connection_beam_fascia_bolt_end

                bot_beam_bolt_data[
                    "diameter2"
                ] = self.connection_beam_fascia_bolt_diameter
                bot_beam_bolt_data["number2"] = self.connection_beam_fascia_bolt_number
                bot_beam_bolt_data[
                    "start_distance2"
                ] = self.connection_beam_fascia_bolt_start
                bot_beam_bolt_data["end_distance2"] = self.connection_beam_fascia_bolt_end

            beam_bolt_data = {
                "bot_beam_bolt_data": bot_beam_bolt_data,
                "left_angled_beam_bolt_data": left_angled_beam_bolt_data,
                "right_angled_beam_bolt_data": right_angled_beam_bolt_data,
            }

        self.bolts_builder = BoltBuilder(connector_plate_bolt_data, beam_bolt_data)

        return self.bolts_builder

    def create_studs(self):
        com_prop = AllplanBaseElements.CommonProperties()
        com_prop.GetGlobalProperties()

        studs_data = dict(self.studs_data)

        channel_beam_data = self.channel_beam_data
        start_pnt = channel_beam_data["start_point"]
        end_vector = channel_beam_data["end_vector"]

        end_vector = AllplanGeo.Rotate(
            end_vector,
            AllplanGeo.Axis3D(AllplanGeo.Point3D(0, 0, 0), AllplanGeo.Vector3D(1, 0, 0)),
            AllplanGeo.Angle(math.pi),
        )

        end_pnt = start_pnt + end_vector

        channel_beam_vec = AllplanGeo.Vector3D(start_pnt, end_pnt)
        move_vec = AllplanGeo.Vector3D(-channel_beam_vec.Z, 0, channel_beam_vec.X)
        move_vec.Normalize(
            (channel_beam_data["d"] / 2.0) * channel_beam_data["multiplier"]
        )
        start_pnt = start_pnt + move_vec
        end_pnt = end_pnt + move_vec

        studs_data["placement_start_pnt"] = start_pnt
        studs_data["placement_end_pnt"] = end_pnt
        studs_data["placement_rotation"] = AllplanGeo.Angle(
            -AllplanGeo.Vector2D(channel_beam_vec.X, channel_beam_vec.Z).GetAngle().Get()
        )

        stud_builder = StudBuilder(studs_data)

        self.weight += self.__calculate_stud_weight(stud_builder.studs)

        return stud_builder.create_3d_model_elements(com_prop)

    def create_connector_plates(self):
        """
        Create connector plates for left/right beams.
        """
        connector_plates = []
        com_prop = AllplanBaseElements.CommonProperties()
        com_prop.GetGlobalProperties()

        y_offset = (
            self.__get_max_stiffener_plate_thickness()
            + self.__get_max_connector_plate_thickness()
        )

        if self.left_connector_plates:  # Left
            left_bot_connector_plate = ConnectorPlate(self.left_bot_connector_plate_data)
            insert_point = AllplanGeo.Point3D(
                self.left_beam_web_thickness / 2.0 + self.left_beam_x_offset,
                y_offset,
                -self.left_beam_height
                + self.left_beam_flange_thickness
                + self.left_beam_z_offset,
            )
            connector_plates.append(
                left_bot_connector_plate.create_3D_model_element(com_prop, insert_point)
            )
            err, volume, _, _ = AllplanGeo.CalcMass(left_bot_connector_plate.geometry)
            self.weight += self.__calculate_connector_plates_weight(
                self.left_bot_connector_plate_data["density"], volume
            )

        if self.right_connector_plates:  # Right
            right_bot_connector_plate = ConnectorPlate(
                self.right_bot_connector_plate_data
            )
            insert_point = AllplanGeo.Point3D(
                self.x_offset
                - self.right_beam_web_thickness / 2.0
                - self.right_beam_x_offset
                - right_bot_connector_plate.width,
                y_offset,
                self.z_offset
                - self.right_beam_height
                + self.right_beam_flange_thickness
                + self.right_beam_z_offset,
            )
            connector_plates.append(
                right_bot_connector_plate.create_3D_model_element(com_prop, insert_point)
            )
            err, volume, _, _ = AllplanGeo.CalcMass(right_bot_connector_plate.geometry)
            self.weight += self.__calculate_connector_plates_weight(
                self.right_bot_connector_plate_data["density"], volume
            )

        return connector_plates

    def __calculate_connector_plates_weight(self, density, volume):

        weight = 0.0

        volume = volume / 1000000000

        weight = density * volume

        print("weight", weight)

        return weight

    def create_stiffener_plates(self):
        """
        Create left, right and center stiffener plates as model element 3d.
        """
        stiffener_plates = []
        com_prop = AllplanBaseElements.CommonProperties()
        com_prop.GetGlobalProperties()

        # create plates for left beam
        left_inner_plate = SideStiffenerPlate(self.left_beam_stiffener_plate_data)
        insert_point = AllplanGeo.Point3D(
            self.left_beam_web_thickness / 2,
            0,
            -self.left_beam_height + self.left_beam_flange_thickness,
        )
        stiffener_plates.append(
            left_inner_plate.create_3D_model_element(com_prop, insert_point)
        )
        err, volume, _, _ = AllplanGeo.CalcMass(left_inner_plate.geometry)
        self.weight += self.__calculate_stiffener_plate_weight(
            self.left_beam_stiffener_plate_data["density"], volume
        )
        if self.left_outer_stiffener_plate:  # Left
            left_outer_plate = SideStiffenerPlate(self.left_beam_stiffener_plate_data)
            left_outer_plate.mirror_geometry_on_y_axis()
            insert_point = AllplanGeo.Point3D(
                -self.left_beam_web_thickness / 2,
                0,
                -self.left_beam_height + self.left_beam_flange_thickness,
            )
            stiffener_plates.append(
                left_outer_plate.create_3D_model_element(com_prop, insert_point)
            )
            err, volume, _, _ = AllplanGeo.CalcMass(left_outer_plate.geometry)
            self.weight += self.__calculate_stiffener_plate_weight(
                self.left_beam_stiffener_plate_data["density"], volume
            )

        # create plates for right beam
        right_inner_plate = SideStiffenerPlate(self.right_beam_stiffener_plate_data)
        right_inner_plate.mirror_geometry_on_y_axis()
        insert_point = AllplanGeo.Point3D(
            self.x_offset - self.right_beam_web_thickness / 2,
            0,
            self.z_offset - self.right_beam_height + self.right_beam_flange_thickness,
        )
        stiffener_plates.append(
            right_inner_plate.create_3D_model_element(com_prop, insert_point)
        )
        err, volume, _, _ = AllplanGeo.CalcMass(right_inner_plate.geometry)
        self.weight += self.__calculate_stiffener_plate_weight(
            self.right_beam_stiffener_plate_data["density"], volume
        )
        if self.right_outer_stiffener_plate:  # Right
            right_outer_plate = SideStiffenerPlate(self.right_beam_stiffener_plate_data)
            insert_point = AllplanGeo.Point3D(
                self.x_offset + self.right_beam_web_thickness / 2,
                0,
                self.z_offset - self.right_beam_height + self.right_beam_flange_thickness,
            )
            stiffener_plates.append(
                right_outer_plate.create_3D_model_element(com_prop, insert_point)
            )
            err, volume, _, _ = AllplanGeo.CalcMass(right_outer_plate.geometry)
            self.weight += self.__calculate_stiffener_plate_weight(
                self.right_beam_stiffener_plate_data["density"], volume
            )

        return stiffener_plates

    def __calculate_stiffener_plate_weight(self, density, volume):

        weight = 0.0

        volume = volume / 1000000000

        weight = density * volume

        print("weight", weight)

        return weight

    def create_views(self):
        """
        Create front view of end cross frame diaphragm(inc. dimensions, welding symbols etc)
        """
        view_ele_list = []
        model_ele_list = []
        view_builder = EndCrossFrameViewBuilder(self)
        view_ele_list.extend(view_builder.view_ele_list)
        model_ele_list.extend(view_builder.model_ele_list)

        base_pnt = view_builder.base_point
        move_vec = AllplanGeo.Vector2D(
            0,
            self.left_beam_flange_thickness
            + self.left_beam_stiffener_plate_data["height"],
        )
        if (
            self.right_beam_stiffener_plate_data["height"] - self.z_offset
            > self.left_beam_stiffener_plate_data["height"]
        ):
            move_vec = move_vec + AllplanGeo.Vector2D(
                0,
                self.right_beam_stiffener_plate_data["height"]
                - self.z_offset
                - self.left_beam_stiffener_plate_data["height"],
            )
        if self.left_outer_stiffener_plate:
            move_vec = move_vec + AllplanGeo.Vector2D(
                self.left_beam_web_thickness / 2.0
                + self.left_beam_stiffener_plate_data["width"],
                0,
            )
        base_pnt = base_pnt + move_vec

        weld_symbol_data_list = []

        # Left angled beam - Channel beam weld
        start_pnts = []
        start_pnts.append(
            base_pnt
            + AllplanGeo.Vector2D(
                self.left_angled_beam_end_pnt.X, self.left_angled_beam_end_pnt.Z
            )
        )
        end_pnt = start_pnts[0] + AllplanGeo.Vector2D(-200, -100)
        weld_symbol_data_list.append(
            {
                "start_pnts": start_pnts,
                "end_pnt": end_pnt,
                "weld_symbol_settings_data": self.weld_symbol_data_left_angled_beam_channel_beam,
            }
        )

        # Right angled beam - Channel beam weld
        start_pnts = []
        start_pnts.append(
            base_pnt
            + AllplanGeo.Vector2D(
                self.right_angled_beam_start_pnt.X, self.right_angled_beam_start_pnt.Z
            )
        )
        end_pnt = start_pnts[0] + AllplanGeo.Vector2D(200, 50)
        weld_symbol_data_list.append(
            {
                "start_pnts": start_pnts,
                "end_pnt": end_pnt,
                "weld_symbol_settings_data": self.weld_symbol_data_right_angled_beam_channel_beam,
            }
        )

        if self.connection_type == 2:
            # left stiffener - top beams weld
            start_pnts = []
            start_pnts.append(
                base_pnt
                + AllplanGeo.Vector2D(
                    self.left_angled_beam_start_pnt.X, self.left_angled_beam_start_pnt.Z
                )
            )
            end_pnt = start_pnts[0] + AllplanGeo.Vector2D(200, 100)
            weld_symbol_data_list.append(
                {
                    "start_pnts": start_pnts,
                    "end_pnt": end_pnt,
                    "weld_symbol_settings_data": self.weld_symbol_data_left_angled_beam_left_girder,
                }
            )

            # left stiffener - bot beams weld
            start_pnts = []
            start_pnts.append(
                base_pnt
                + AllplanGeo.Vector2D(
                    self.bot_beam_start_pnt.X, self.bot_beam_start_pnt.Z
                )
            )
            end_pnt = start_pnts[0] + AllplanGeo.Vector2D(200, -100)
            weld_symbol_data_list.append(
                {
                    "start_pnts": start_pnts,
                    "end_pnt": end_pnt,
                    "weld_symbol_settings_data": self.weld_symbol_data_bot_beam_left_girder,
                }
            )

            # right stiffener - top beams weld
            start_pnts = []
            start_pnts.append(
                base_pnt
                + AllplanGeo.Vector2D(
                    self.right_angled_beam_end_pnt.X, self.right_angled_beam_end_pnt.Z
                )
            )
            end_pnt = start_pnts[0] + AllplanGeo.Vector2D(-200, 200)
            weld_symbol_data_list.append(
                {
                    "start_pnts": start_pnts,
                    "end_pnt": end_pnt,
                    "weld_symbol_settings_data": self.weld_symbol_data_right_angled_beam_right_girder,
                }
            )

            # right stiffener - bot beams weld
            start_pnts = []
            start_pnts.append(
                base_pnt
                + AllplanGeo.Vector2D(self.bot_beam_end_pnt.X, self.bot_beam_end_pnt.Z)
            )
            end_pnt = start_pnts[0] + AllplanGeo.Vector2D(-200, -200)
            weld_symbol_data_list.append(
                {
                    "start_pnts": start_pnts,
                    "end_pnt": end_pnt,
                    "weld_symbol_settings_data": self.weld_symbol_data_bot_beam_right_girder,
                }
            )

        model_ele_list.extend(view_builder.create_welding_symbols(weld_symbol_data_list))

        # Left stiffener plate thickness
        pnt1 = AllplanGeo.Point3D(
            base_pnt
            + AllplanGeo.Vector2D(
                self.left_beam_stiffener_plate_data["width"] / 2.0,
                -self.left_beam_stiffener_plate_data["height"] / 2.0,
            )
        )
        pnt2 = pnt1 + AllplanGeo.Vector2D(
            -self.left_beam_stiffener_plate_data["width"] / 2.0 - 50,
            (-self.left_beam_stiffener_plate_data["height"] / 2.0) - 200,
        )
        if self.left_outer_stiffener_plate:
            pnt2 = pnt2 + AllplanGeo.Vector2D(
                -self.left_beam_stiffener_plate_data["width"]
                - self.left_beam_web_thickness,
                0,
            )

        if self.show_dim_as_inches:
            txt = (
                str(round(self.left_beam_stiffener_plate_data["width"] / 25.4, 3))
                + '" X '
                + str(round(self.left_beam_stiffener_plate_data["thickness"] / 25.4, 3))
                + '" '
                + self.left_stiffener_plate_add_text
            )
        else:
            txt = (
                str(round(self.left_beam_stiffener_plate_data["width"], 3))
                + " X "
                + str(round(self.left_beam_stiffener_plate_data["thickness"], 3))
                + '" '
                + self.left_stiffener_plate_add_text
            )
        left_stiffener_thickness_width_symbols = SpecialSizeSymbol(
            self.doc, pnt1, pnt2, txt
        )

        model_ele_list.extend(left_stiffener_thickness_width_symbols.create_element())

        # Right stiffener plate thickness
        if (
            self.right_beam_stiffener_plate_data["width"]
            != self.left_beam_stiffener_plate_data["width"]
            or self.right_beam_stiffener_plate_data["thickness"]
            != self.left_beam_stiffener_plate_data["thickness"]
        ):
            pnt1 = AllplanGeo.Point3D(
                base_pnt
                + AllplanGeo.Vector2D(
                    self.x_offset - self.right_beam_stiffener_plate_data["width"] / 2.0,
                    -self.right_beam_stiffener_plate_data["height"] / 2 + self.z_offset,
                )
            )
            pnt2 = pnt1 + AllplanGeo.Vector2D(
                self.right_beam_stiffener_plate_data["width"] / 2.0 + 50, -200
            )
            if self.right_outer_stiffener_plate:
                pnt2 = pnt2 + AllplanGeo.Vector2D(
                    self.right_beam_stiffener_plate_data["width"]
                    + self.left_beam_web_thickness,
                    0,
                )

            if self.show_dim_as_inches:
                txt = (
                    str(round(self.right_beam_stiffener_plate_data["width"] / 25.4, 3))
                    + '" X '
                    + str(
                        round(self.right_beam_stiffener_plate_data["thickness"] / 25.4, 3)
                    )
                    + '"'
                    + self.right_stiffener_plate_add_text
                )
            else:
                txt = (
                    str(round(self.right_beam_stiffener_plate_data["width"], 3))
                    + " X "
                    + str(round(self.right_beam_stiffener_plate_data["thickness"], 3))
                    + self.right_stiffener_plate_add_text
                )
            right_stiffener_thickness_width_symbols = SpecialSizeSymbol(
                self.doc, pnt1, pnt2, txt
            )

            model_ele_list.extend(
                right_stiffener_thickness_width_symbols.create_element()
            )

        # Fascia girder

        point_one = AllplanGeo.Point2D(base_pnt + AllplanGeo.Point2D(0, 0))

        point_two = point_one + AllplanGeo.Point2D(0, 400)
        txt = self.left_beam_fascia_add_text
        exterior_girder = SpecialSizeSymbol(self.doc, point_one, point_two, txt)
        model_ele_list.extend(exterior_girder.create_element())

        # Interior girder

        point_one = AllplanGeo.Point2D(
            base_pnt + AllplanGeo.Point2D(self.x_offset, self.z_offset)
        )

        point_two = point_one + AllplanGeo.Point2D(0, 400)
        txt = self.right_beam_interior_add_text
        interior_girder = SpecialSizeSymbol(self.doc, point_one, point_two, txt)
        model_ele_list.extend(interior_girder.create_element())

        # Left angled bar
        move_vec = AllplanGeo.Vector3D(
            self.left_angled_beam_start_pnt, self.left_angled_beam_end_pnt
        )
        move_vec.Normalize(move_vec.GetLength() / 2)
        pnt1 = self.left_angled_beam_start_pnt + move_vec

        point_one = AllplanGeo.Point2D(base_pnt + AllplanGeo.Vector2D(pnt1.X, pnt1.Z))
        point_two = point_one + AllplanGeo.Vector2D(200, -200)

        txt = self.section_name_left_angled_bar
        left_angled_bar = SpecialSizeSymbol(self.doc, point_one, point_two, txt)
        model_ele_list.extend(left_angled_bar.create_element())

        # Right angled bar
        move_vec = AllplanGeo.Vector3D(
            self.right_angled_beam_start_pnt, self.right_angled_beam_end_pnt
        )
        move_vec.Normalize(move_vec.GetLength() / 2)
        pnt1 = self.right_angled_beam_start_pnt + move_vec

        point_one = AllplanGeo.Point2D(base_pnt + AllplanGeo.Vector2D(pnt1.X, pnt1.Z))
        point_two = point_one + AllplanGeo.Vector2D(-200, -200)

        txt = self.section_name_right_angled_bar
        right_angled_bar = SpecialSizeSymbol(self.doc, point_one, point_two, txt)
        model_ele_list.extend(right_angled_bar.create_element())

        # Bottom bar
        move_vec = AllplanGeo.Vector3D(self.bot_beam_start_pnt, self.bot_beam_end_pnt)
        move_vec.Normalize(move_vec.GetLength() * 2 / 3)
        pnt1 = self.bot_beam_start_pnt + move_vec

        point_one = AllplanGeo.Point2D(base_pnt + AllplanGeo.Vector2D(pnt1.X, pnt1.Z))
        point_two = point_one + AllplanGeo.Vector2D(100, -300)

        txt = self.section_name_bot_bar
        bottom_bar = SpecialSizeSymbol(self.doc, point_one, point_two, txt)
        model_ele_list.extend(bottom_bar.create_element())

        # Channel beam
        move_vec = self.channel_beam_data["end_vector"]
        move_vec.Normalize(move_vec.GetLength() * 2 / 3)
        pnt1 = self.channel_beam_data["start_point"] + move_vec

        point_one = AllplanGeo.Point2D(base_pnt + AllplanGeo.Vector2D(pnt1.X, pnt1.Z))
        point_two = point_one + AllplanGeo.Vector2D(100, 300)

        txt = self.section_name_channel_beam
        channel_beam = SpecialSizeSymbol(self.doc, point_one, point_two, txt)
        model_ele_list.extend(channel_beam.create_element())

        return view_ele_list, model_ele_list

    def get_degree_angle(self, deg):
        # set degrees as unit (radians are default)
        rot_angle = AllplanGeo.Angle()
        rot_angle.SetDeg(deg)
        return rot_angle

    def rotate_model_elements(self, ele_list, rot_mat):
        new_ele_list = []

        for ele in ele_list:
            geo_obj = ele.GetGeometryObject()
            geo_obj = AllplanGeo.Transform(geo_obj, rot_mat)
            ele.SetGeometryObject(geo_obj)
            new_ele_list.append(ele)

        return new_ele_list

    def create_attributes(self):
        """
        Methods for creation of attributes(weight) for PythonPart
        """
        attr_list = []

        self.weight = (
            self.weight * 2.2046 if self.weight_measurement == "Lb" else self.weight
        )
        attr_list.append(AllplanBaseElements.AttributeDouble(721, self.weight))  # Weight

        return attr_list

    def create_python_part(self):
        """
        PythonPart with attributes creation method

        Args:

        Returns:
            Model elements list
        """
        attr_list = self.create_attributes()

        views = [View2D3D(self.model_ele_list)]

        pythonpart = PythonPart(
            str(self.__class__.__name__),
            parameter_list=self.build_ele.get_params_list(),
            hash_value=self.build_ele.get_hash(),
            python_file=self.build_ele.pyp_file_name,
            views=views,
            attribute_list=attr_list,
        )

        self.model_ele_list = pythonpart.create()

        return pythonpart

    def create_handles(self):
        handle_list = []
        rot_mat = AllplanGeo.Matrix3D()
        rot_mat.Rotation(
            AllplanGeo.Line3D(AllplanGeo.Point3D(), AllplanGeo.Point3D(0, 0, 1000)),
            self.get_degree_angle(self.z_rotation),
        )

        dir_vec = AllplanGeo.Vector3D(
            AllplanGeo.Point3D(0, 0, 0), AllplanGeo.Point3D(1, 0, 0)
        )
        dir_vec = AllplanGeo.Transform(dir_vec, rot_mat)
        handle_list.append(
            HandleProperties(
                "XHandleOffset",
                AllplanGeo.Point3D(self.x_offset, 0, 0),
                AllplanGeo.Point3D(0, 0, 0),
                [("XHandleOffset", HandleDirection.vector_dir)],
                HandleDirection.vector_dir,
                True,
                1.0,
                None,
                dir_vec,
            )
        )
        handle_list.append(
            HandleProperties(
                "LeftBeamHeight",
                AllplanGeo.Point3D(0, 0, -self.left_beam_height),
                AllplanGeo.Point3D(0, 0, 0),
                [("LeftBeamHeight", HandleDirection.z_dir)],
                HandleDirection.z_dir,
                True,
            )
        )
        handle_list.append(
            HandleProperties(
                "LeftBeamFlangeThickness",
                AllplanGeo.Point3D(0, 0, 0),
                AllplanGeo.Point3D(0, 0, -self.left_beam_flange_thickness),
                [("LeftBeamFlangeThickness", HandleDirection.z_dir)],
                HandleDirection.z_dir,
                False,
            )
        )
        handle_list.append(
            HandleProperties(
                "ZHandleOffset",
                AllplanGeo.Point3D(
                    self.x_offset, 0, -self.left_beam_height + self.z_offset
                ),
                AllplanGeo.Point3D(self.x_offset, 0, -self.left_beam_height),
                [("ZHandleOffset", HandleDirection.z_dir)],
                HandleDirection.z_dir,
                False,
            )
        )

        handle_list.append(
            HandleProperties(
                "ZRotationAngle",
                AllplanGeo.Point3D(
                    self.left_beam_stiffener_plate_data["width"]
                    + self.left_beam_web_thickness
                    + 50,
                    0,
                    0,
                ),
                AllplanGeo.Point3D(0, 0, 0),
                [("ZRotationAngle", HandleDirection.angle)],
                HandleDirection.angle,
            )
        )

        if self.z_rotation:
            for handle in handle_list:
                handle.transform(rot_mat)

        return handle_list

    def __calculate_lean_beam_point(
        self,
        channel_beam_angle,
        z_center_offset,
        x_center_offset,
        angle_sign=1,
    ):
        # calculate lean beam point on the channel beam
        sin_a, cos_a, _ = self.__calculate_angle_info(channel_beam_angle)

        # print("\n\n<<===============")

        channel_beam_center_x = (
            self.channel_beam_data["start_point"].X
            + self.channel_beam_data["end_vector"].X / 2
        )
        channel_beam_center_z = (
            self.channel_beam_data["start_point"].Z
            - self.channel_beam_data["end_vector"].Z / 2
        )

        # this adds cross sign in the center of channel beam
        # TODO cross sign is not polyhedron, func self.subtract_bolts_from_list doesn't work
        # self.model_ele_list.extend(
        #     self.create_cross_sign(
        #         AllplanGeo.Point3D(channel_beam_center_x, 0, channel_beam_center_z),
        #         channel_beam_angle
        #     )
        # )

        vector_length = math.sqrt(z_center_offset ** 2 + x_center_offset ** 2)
        offset_sign = math.copysign(1, self.channel_beam_data["end_vector"].Z)

        if x_center_offset == 0 or z_center_offset == 0:
            if x_center_offset == 0:
                x_offset = z_center_offset * sin_a
                z_offset = z_center_offset * cos_a

            if z_center_offset == 0:
                # sin(90 - a) = cos a
                # cos(90 - a) = sin a
                x_offset = x_center_offset * cos_a
                z_offset = -x_center_offset * sin_a * angle_sign * offset_sign
        else:
            vector_angle = math.degrees(math.atan(z_center_offset / x_center_offset))
            sin_y, cos_y, _ = self.__calculate_angle_info(
                vector_angle - angle_sign * offset_sign * channel_beam_angle
            )

            x_offset = vector_length * cos_y
            z_offset = vector_length * sin_y

        point_x = channel_beam_center_x - x_offset * angle_sign
        point_z = channel_beam_center_z - z_offset

        return point_x, point_z

    def create_cross_sign(self, insertion_point):
        cross_sign = []
        # cross sign size = 80
        cross_sign_offset = AllplanGeo.Point3D(40, 40, -40)
        cross_sign_offset2 = AllplanGeo.Point3D(-40, -40, -40)
        cross_sign_offset3 = AllplanGeo.Point3D(-40, 40, -40)

        com_prop = AllplanBaseElements.CommonProperties()
        # green color
        com_prop.Color = 4
        com_prop.HelpConstruction = True

        # three lines to see cross sign in all projections
        line1 = AllplanGeo.Line3D(
            insertion_point + cross_sign_offset3, insertion_point - cross_sign_offset3
        )
        cross_sign.append(AllplanBasisElements.ModelElement3D(com_prop, line1))

        line2 = AllplanGeo.Line3D(
            insertion_point + cross_sign_offset, insertion_point - cross_sign_offset
        )
        cross_sign.append(AllplanBasisElements.ModelElement3D(com_prop, line2))

        line3 = AllplanGeo.Line3D(
            insertion_point + cross_sign_offset2, insertion_point - cross_sign_offset2
        )
        cross_sign.append(AllplanBasisElements.ModelElement3D(com_prop, line3))

        return cross_sign

    def __calculate_delta(self, beam_data, sin_a, cos_a, tg_a=0.0):
        # calculate delta of insertion point and center of inertia
        side_length = beam_data["d"] - beam_data["xb"]
        if tg_a:
            side_length = side_length / tg_a

        delta_x = sin_a * side_length * beam_data["multiplier"]
        delta_z = cos_a * side_length * beam_data["multiplier"]

        return delta_x, delta_z

    def __calculate_angle_info(self, tilt_angle):
        # calculate sin and cos
        sin_a = math.sin(math.radians(tilt_angle))
        cos_a = math.cos(math.radians(tilt_angle))
        tg_a = math.tan(math.radians(tilt_angle))

        return sin_a, cos_a, tg_a
        # return abs(sin_a), abs(cos_a), abs(tg_a)
        # return sin_a, cos_a

    def __create_bar(
        self,
        data,
        com_prop,
        left_bot_connector_plate_data_width,
        left_beam_stiffener_plate_data_width,
        left_beam_x_offset,
        right_bot_connector_plate_data_width,
        right_beam_stiffener_plate_data_width,
        right_beam_x_offset,
        left_beam_z_offset,
        right_beam_z_offset,
        left_connector_plates,
        right_connector_plates,
        x_offset,
        left_beam_web_thickness,
        right_beam_web_thickness,
        bot_beam_end_entry_length,
        bot_beam_start_entry_length,
        z_offset,
        left_beam_height,
        right_beam_height,
        multiplier,
        left_beam_flange_thickness,
        beam_start_entry_height,
        beam_end_entry_height,
        is_bottom_bar,
        y_offset_start,
        is_rounded=True,
        is_channel_beam=False,
        detail_type=0,
    ):
        # print("detail_type", detail_type)
        # Fascia girder settings
        left_length_offset = (
            left_bot_connector_plate_data_width
            - left_beam_stiffener_plate_data_width
            + left_beam_x_offset
        )
        right_length_offset = (
            right_bot_connector_plate_data_width
            - right_beam_stiffener_plate_data_width
            + right_beam_x_offset
        )
        if not left_connector_plates:
            left_length_offset = 0
        if not right_connector_plates:
            right_length_offset = 0

        X = (
            x_offset
            - (
                left_beam_web_thickness / 2.0
                + right_beam_web_thickness / 2.0
                + left_beam_stiffener_plate_data_width
                + right_beam_stiffener_plate_data_width
                + left_length_offset
                + right_length_offset
            )
            + bot_beam_end_entry_length
            + bot_beam_start_entry_length
        )
        Y = 0
        if is_bottom_bar:
            Z = (
                z_offset
                + (left_beam_height - right_beam_height)
                + (beam_end_entry_height - beam_start_entry_height)
            )
        else:
            Z = z_offset + (beam_end_entry_height - beam_start_entry_height)

        end_vector = AllplanGeo.Vector3D(X, Y, Z)
        connector_beam = ConnectorBeam(
            data,
            end_vector,
            math.copysign(1, Z),
            multiplier,
            is_rounded,
            detail_type=detail_type,
        )

        X = (
            left_beam_web_thickness / 2.0
            + left_beam_stiffener_plate_data_width
            + left_length_offset
            - bot_beam_start_entry_length
        )
        Y = -y_offset_start - data["xb"] * multiplier

        if is_bottom_bar:
            Z = -left_beam_height + left_beam_flange_thickness + beam_start_entry_height
        else:
            # Z = left_beam_flange_thickness - beam_start_entry_height
            Z = -left_beam_flange_thickness - beam_start_entry_height

        start_point = AllplanGeo.Point3D(X, Y, Z)

        if is_channel_beam:
            # channel beam, must return geometry object
            # return connector_beam, com_prop, start_point
            return start_point, end_vector, connector_beam

        element = connector_beam.create_3D_model_element(com_prop, start_point)
        return start_point, end_vector, element

    def __calculate_stud_weight(self, studs):
        weight = 0.0

        if studs:
            stud_geo = studs[0].geometry

            err, volume, _, _ = AllplanGeo.CalcMass(stud_geo)
            volume = volume / 1000000000

            weight = self.studs_data["density"] * volume * len(studs)

        return weight

    def __calculate_beam_weight(self, length_mm, nominal_weight, is_inches):
        weight = 0.0

        if is_inches:
            length = length_mm / 304.8
        else:
            length = length_mm / 1000

        weight = nominal_weight * length

        if is_inches:
            weight = weight / 2.2046

        return weight

    def __get_max_connector_plate_thickness(self):
        return max(
            self.right_bot_connector_plate_data["thickness"],
            self.left_bot_connector_plate_data["thickness"],
        )

    def __get_max_stiffener_plate_thickness(self):
        return max(
            self.left_beam_stiffener_plate_data["thickness"],
            self.right_beam_stiffener_plate_data["thickness"],
        )

    def __get_default_detail(self, detail_type, value_type, detail_num):
        path_to_file = (
            os.path.dirname(os.path.abspath(__file__))
            + "\\"
            + self.__define_file(detail_type, value_type)
        )
        values_dict = {}
        keys_values = []

        with open(path_to_file) as csv_file:
            csv_reader = csv.reader(csv_file, delimiter=",")
            line_count = 0
            for row in csv_reader:
                if line_count == 0:
                    line_count += 1
                    keys_values = row
                else:
                    line_count += 1
                    item_size = self.__create_item_dict(keys_values, row)
                    values_dict[row[0]] = item_size
        return list(values_dict.keys())[detail_num]

    def __define_file(self, detail_type, value_type):
        file_names_dict = {
            0: {
                0: "imperial_L_type.csv",
                1: "imperial_C_type.csv",
                2: "imperial_W_type.csv",
            },
            1: {0: "metric_L_type.csv", 1: "metric_C_type.csv", 2: "metric_W_type.csv"},
        }
        return file_names_dict[value_type][detail_type]

    def __create_item_dict(self, keys, values):
        item_dict = []
        for i, value in enumerate(values):
            if i != 0:
                item_dict.append(value)

        return item_dict

    def __add_to_debug(self, obj, color_num):
        debug_com_prop = AllplanBaseElements.CommonProperties()
        debug_com_prop.GetGlobalProperties()
        debug_com_prop.Color = color_num
        self.debug_ele_list.append(
            AllplanBasisElements.ModelElement3D(debug_com_prop, obj)
        )
