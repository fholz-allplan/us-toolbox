# Initial development – Allbau Software GmbH, http://www.allplan-tools.de
"""
Cross section example
"""

import json
import math
import sys
import tkinter as tk

import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_Geometry as AllplanGeo
from HandleDirection import HandleDirection
from HandleProperties import HandleProperties
from PythonPart import PythonPart, View2D3D

from .CrossEndFrameBeamBuilder import ConnectorBeam
from .CrossEndFrameBoltsBuilder import BoltBuilder
from .CrossEndFramePlatesBuilder import ConnectorPlate, SideStiffenerPlate
from .CrossFrameTkinter import CrossSectionFrame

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
    print("Buttons.py (on_control_event called, eventId: ", event_id, ")")

    if event_id in [1001, 1002, 1003, 1004, 1005]:
        if event_id == 1005:
            # C-shaped detail
            detail_type = 1
        else:
            # L-shaped detail
            detail_type = 0

        root = tk.Tk()
        app = None

        try:
            root.focus_force()
            app = CrossSectionFrame(
                master=root, is_rounded=build_ele.IsRounded.value, detail_type=detail_type
            )
            root.resizable(False, False)
            root.mainloop()
        except ImportError:
            print("\nUnexpected error:", sys.exc_info()[0])
            raise
        finally:
            try:
                root.destroy()
            except ImportError:
                pass

        if app and len(app.data):
            if event_id == 1001:
                build_ele.SectionPolygonTopBar.value = app.data
                build_ele.SectionNameTopBar.value = app.chosen_item_name
                build_ele.MultiplierTopBar.value = app.multiplier
            if event_id == 1002:
                build_ele.SectionPolygonLeftAngledBar.value = app.data
                build_ele.SectionNameLeftAngledBar.value = app.chosen_item_name
                build_ele.MultiplierLeftAngledBar.value = app.multiplier
            if event_id == 1003:
                build_ele.SectionPolygonRightAngledBar.value = app.data
                build_ele.SectionNameRightAngledBar.value = app.chosen_item_name
                build_ele.MultiplierRightAngledBar.value = app.multiplier
            if event_id == 1004:
                build_ele.SectionPolygonBotBar.value = app.data
                build_ele.SectionNameBotBar.value = app.chosen_item_name
                build_ele.MultiplierBotBar.value = app.multiplier
            if event_id == 1005:
                build_ele.SectionPolygonChannelBeam.value = app.data
                build_ele.SectionNameChannelBeam.value = app.chosen_item_name
                build_ele.MultiplierChannelBeam.value = app.multiplier

            return True
    else:
        print("unknown event id ", event_id)
        return False

    return True


class CrossEndFrame:
    def __init__(self, build_ele, doc):
        self.build_ele = build_ele
        self.doc = doc
        self.model_ele_list = []
        self.handles_list = []
        self.views_ele_list = []
        self.stiffener_plates = []
        self.bolts_list = []

        self.connection_type = build_ele.ConnectionTypeRadioGroup.value
        self.bolt_placement_type = build_ele.BoltPlacementTypeRadioGroup.value

        self.x_offset = build_ele.XHandleOffset.value
        self.z_offset = build_ele.ZHandleOffset.value

        self.left_beam_same_as_right = build_ele.LeftBeamSameAsRightCheckbox.value
        self.create_as_PP = build_ele.CreateAsPythonPartCheckbox.value
        self.fascia_girder = build_ele.FasciaGirderRadioGroup.value

        self.left_beam_height = build_ele.LeftBeamHeight.value
        self.left_beam_flange_thickness = build_ele.LeftBeamFlangeThickness.value
        self.left_beam_web_thickness = build_ele.LeftBeamWebThickness.value
        self.left_beam_x_offset = build_ele.LeftBeamXOffset.value
        self.left_beam_z_offset = build_ele.LeftBeamZOffset.value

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
        }
        if build_ele.RightStiffenerSameAsLeft.value:
            self.right_beam_stiffener_plate_data = dict(
                self.left_beam_stiffener_plate_data
            )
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
            }

        if self.fascia_girder == 2:
            build_ele.LeftBeamLeftOffsetRight.value = (
                self.left_beam_stiffener_plate_data["width"] - self.left_beam_x_offset
            )
        if self.fascia_girder == 3:
            build_ele.RightBeamRightOffsetLeft.value = (
                self.right_beam_stiffener_plate_data["width"] - self.right_beam_x_offset
            )

        self.left_bot_connector_plate_data = {
            "width": build_ele.ConnectorPlateWidthLeftBot.value,
            "height": build_ele.ConnectorPlateHeightLeftBot.value,
            "thickness": build_ele.ConnectorPlateThicknessLeftBot.value,
        }
        self.right_bot_connector_plate_data = {
            "width": build_ele.ConnectorPlateWidthRightBot.value,
            "height": build_ele.ConnectorPlateHeightRightBot.value,
            "thickness": build_ele.ConnectorPlateThicknessRightBot.value,
        }
        if build_ele.LeftConnectorPlateSameAsRightCheckbox.value:
            self.right_bot_connector_plate_data = dict(self.left_bot_connector_plate_data)

        # -------------------------Bolt fields
        self.bolts_builder = None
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

        # -------------------------Beam fields
        self.bot_beam_element = None
        self.bot_beam_start_pnt = None
        self.bot_beam_end_pnt = None
        # self.bot_beam_section_poly       = build_ele.SectionPolygonBotBar.value
        self.bot_beam_start_entry_length = build_ele.SectionStartEntryLengthBotBar.value
        self.bot_beam_end_entry_length = build_ele.SectionEndEntryLengthBotBar.value
        self.bot_beam_start_entry_height = build_ele.SectionStartEntryHeightBotBar.value
        self.bot_beam_end_entry_height = build_ele.SectionEndEntryHeightBotBar.value

        self.channel_beam_entry_data = {
            "start_entry_length": build_ele.SectionStartEntryLengthChannelBeam.value,
            "end_entry_length": build_ele.SectionEndEntryLengthChannelBeam.value,
            "start_entry_height": build_ele.SectionStartEntryHeightChannelBeam.value,
            "end_entry_height": build_ele.SectionEndEntryHeightChannelBeam.value,
        }

        self.multiplier = 25.4
        # default beam size
        self.default_data_L_shaped = {
            "d": 3,
            "bw": 3,
            "t": 0.25,
            "xb": 0.836,
            "yb": 0.836,
            "k": 0.625,
        }

        self.default_data_C_shaped = {
            "d": 10,
            "bf": 2.6,
            "tf": 0.436,
            "tw": 0.24,
            "xb": 0.634,
            "k": 1,
        }

        # ----------------------------Views fields

        self.same_weld_symbol_settings = (
            build_ele.SameWeldSymbolSettingsForAllCheckbox.value
        )
        self.show_dim_as_inches = build_ele.ShowDimensionInInchesCheckbox.value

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
            self.weld_symbol_data_bot_beam_central = self.weld_symbol_data_all
            self.weld_symbol_data_left_angled_beam_central = self.weld_symbol_data_all
            self.weld_symbol_data_central_stiffener = self.weld_symbol_data_all
            self.weld_symbol_data_bot_beam_left_girder = self.weld_symbol_data_all
            self.weld_symbol_data_bot_beam_right_girder = self.weld_symbol_data_all
            self.weld_symbol_data_top_beam_left_girder = self.weld_symbol_data_all
            self.weld_symbol_data_top_beam_right_girder = self.weld_symbol_data_all
            self.weld_symbol_data_left_angled_beam_left_girder = self.weld_symbol_data_all
            self.weld_symbol_data_right_angled_beam_right_girder = (
                self.weld_symbol_data_all
            )
        else:
            self.weld_symbol_data_bot_beam_central = {
                "weld_type": build_ele.WeldTypeBotBeamCentral.value,
                "location": build_ele.LocationBotBeamCentral.value,
                "groove_type": build_ele.GrooveTypeBotBeamCentral.value,
                "weld_around": build_ele.WeldAroundBotBeamCentral.value,
                "field_weld": build_ele.FieldWeldBotBeamCentral.value,
                "show_size": build_ele.ShowSizeBotBeamCentral.value,
                "weld_size": build_ele.WeldSizeBotBeamCentral.value,
                "weld_size0": build_ele.WeldSizeOBotBeamCentral.value,
                "groove_size": build_ele.GrooveSizeABotBeamCentral.value,
                "groove_size0": build_ele.GrooveSizeOBotBeamCentral.value,
                "show_length": build_ele.ShowLengthBotBeamCentral.value,
                "weld_length": build_ele.WeldLengthBotBeamCentral.value,
                "weld_length0": build_ele.WeldLengthOBotBeamCentral.value,
                "show_pitch": build_ele.ShowPitchBotBeamCentral.value,
                "weld_pitch": build_ele.WeldPitchBotBeamCentral.value,
                "weld_pitch0": build_ele.WeldPitchOBotBeamCentral.value,
                "tail_note": build_ele.TailNoteBotBeamCentral.value,
            }
            self.weld_symbol_data_left_angled_beam_central = {
                "weld_type": build_ele.WeldTypeLeftAngledBeamCentral.value,
                "location": build_ele.LocationLeftAngledBeamCentral.value,
                "groove_type": build_ele.GrooveTypeLeftAngledBeamCentral.value,
                "weld_around": build_ele.WeldAroundLeftAngledBeamCentral.value,
                "field_weld": build_ele.FieldWeldLeftAngledBeamCentral.value,
                "show_size": build_ele.ShowSizeLeftAngledBeamCentral.value,
                "weld_size": build_ele.WeldSizeLeftAngledBeamCentral.value,
                "weld_size0": build_ele.WeldSizeOLeftAngledBeamCentral.value,
                "groove_size": build_ele.GrooveSizeALeftAngledBeamCentral.value,
                "groove_size0": build_ele.GrooveSizeOLeftAngledBeamCentral.value,
                "show_length": build_ele.ShowLengthLeftAngledBeamCentral.value,
                "weld_length": build_ele.WeldLengthLeftAngledBeamCentral.value,
                "weld_length0": build_ele.WeldLengthOLeftAngledBeamCentral.value,
                "show_pitch": build_ele.ShowPitchLeftAngledBeamCentral.value,
                "weld_pitch": build_ele.WeldPitchLeftAngledBeamCentral.value,
                "weld_pitch0": build_ele.WeldPitchOLeftAngledBeamCentral.value,
                "tail_note": build_ele.TailNoteLeftAngledBeamCentral.value,
            }
            self.weld_symbol_data_central_stiffener = {
                "weld_type": build_ele.WeldTypeCentralStiffener.value,
                "location": build_ele.LocationCentralStiffener.value,
                "groove_type": build_ele.GrooveTypeCentralStiffener.value,
                "weld_around": build_ele.WeldAroundCentralStiffener.value,
                "field_weld": build_ele.FieldWeldCentralStiffener.value,
                "show_size": build_ele.ShowSizeCentralStiffener.value,
                "weld_size": build_ele.WeldSizeCentralStiffener.value,
                "weld_size0": build_ele.WeldSizeOCentralStiffener.value,
                "groove_size": build_ele.GrooveSizeACentralStiffener.value,
                "groove_size0": build_ele.GrooveSizeOCentralStiffener.value,
                "show_length": build_ele.ShowLengthCentralStiffener.value,
                "weld_length": build_ele.WeldLengthCentralStiffener.value,
                "weld_length0": build_ele.WeldLengthOCentralStiffener.value,
                "show_pitch": build_ele.ShowPitchCentralStiffener.value,
                "weld_pitch": build_ele.WeldPitchCentralStiffener.value,
                "weld_pitch0": build_ele.WeldPitchOCentralStiffener.value,
                "tail_note": build_ele.TailNoteCentralStiffener.value,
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
            self.weld_symbol_data_top_beam_left_girder = {
                "weld_type": build_ele.WeldTypeTopBeamLeftGirder.value,
                "location": build_ele.LocationTopBeamLeftGirder.value,
                "groove_type": build_ele.GrooveTypeTopBeamLeftGirder.value,
                "weld_around": build_ele.WeldAroundTopBeamLeftGirder.value,
                "field_weld": build_ele.FieldWeldTopBeamLeftGirder.value,
                "show_size": build_ele.ShowSizeTopBeamLeftGirder.value,
                "weld_size": build_ele.WeldSizeTopBeamLeftGirder.value,
                "weld_size0": build_ele.WeldSizeOTopBeamLeftGirder.value,
                "groove_size": build_ele.GrooveSizeATopBeamLeftGirder.value,
                "groove_size0": build_ele.GrooveSizeOTopBeamLeftGirder.value,
                "show_length": build_ele.ShowLengthTopBeamLeftGirder.value,
                "weld_length": build_ele.WeldLengthTopBeamLeftGirder.value,
                "weld_length0": build_ele.WeldLengthOTopBeamLeftGirder.value,
                "show_pitch": build_ele.ShowPitchTopBeamLeftGirder.value,
                "weld_pitch": build_ele.WeldPitchTopBeamLeftGirder.value,
                "weld_pitch0": build_ele.WeldPitchOTopBeamLeftGirder.value,
                "tail_note": build_ele.TailNoteTopBeamLeftGirder.value,
            }
            self.weld_symbol_data_top_beam_right_girder = {
                "weld_type": build_ele.WeldTypeTopBeamRightGirder.value,
                "location": build_ele.LocationTopBeamRightGirder.value,
                "groove_type": build_ele.GrooveTypeTopBeamRightGirder.value,
                "weld_around": build_ele.WeldAroundTopBeamRightGirder.value,
                "field_weld": build_ele.FieldWeldTopBeamRightGirder.value,
                "show_size": build_ele.ShowSizeTopBeamRightGirder.value,
                "weld_size": build_ele.WeldSizeTopBeamRightGirder.value,
                "weld_size0": build_ele.WeldSizeOTopBeamRightGirder.value,
                "groove_size": build_ele.GrooveSizeATopBeamRightGirder.value,
                "groove_size0": build_ele.GrooveSizeOTopBeamRightGirder.value,
                "show_length": build_ele.ShowLengthTopBeamRightGirder.value,
                "weld_length": build_ele.WeldLengthTopBeamRightGirder.value,
                "weld_length0": build_ele.WeldLengthOTopBeamRightGirder.value,
                "show_pitch": build_ele.ShowPitchTopBeamRightGirder.value,
                "weld_pitch": build_ele.WeldPitchTopBeamRightGirder.value,
                "weld_pitch0": build_ele.WeldPitchOTopBeamRightGirder.value,
                "tail_note": build_ele.TailNoteTopBeamRightGirder.value,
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

    def create(self):
        # TODO replace with dynamic data later
        # values are in inches
        com_prop = AllplanBaseElements.CommonProperties()
        com_prop.GetGlobalProperties()

        self.model_ele_list.extend(self.create_stiffener_plates())
        self.model_ele_list.extend(self.create_connector_plates())
        self.model_ele_list.extend(self.create_channel_beam())
        self.model_ele_list.extend(self.create_connector_beams())
        # Will be modified further
        # self.model_ele_list.extend(self.create_lean_connector_beams())

        self.create_bolts()
        self.model_ele_list = self.subtract_bolts_from_list(self.model_ele_list)

        if self.create_as_PP:
            self.create_python_part()

        handles_list = self.create_handles()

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
            else self.default_data_L_shaped
        )
        self.bottom_beam_data = data_bot_bar
        self.bottom_beam_data["multiplier"] = self.build_ele.MultiplierBotBar.value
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
            self.fascia_girder,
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
            self.__get_max_connector_plate_thickness(),
            self.build_ele.IsRounded.value,
        )
        self.bot_beam_start_pnt = start_pnt
        self.bot_beam_end_pnt = start_pnt + end_vector
        self.bot_beam_element = bot_bar
        self.bottom_beam_data["end_vector"] = end_vector

        return [bot_bar]

    def create_lean_connector_beams(self):
        com_prop = AllplanBaseElements.CommonProperties()
        com_prop.GetGlobalProperties()
        connector_beams = []
        return connector_beams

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
        fascia_girder = 4

        channel_beam, com_prop, start_point = self.__create_bar(
            data_channel_beam,
            com_prop,
            0,
            self.left_beam_stiffener_plate_data["width"],
            self.left_beam_x_offset,
            0,
            self.right_beam_stiffener_plate_data["width"],
            self.right_beam_x_offset,
            self.left_beam_z_offset,
            self.right_beam_z_offset,
            fascia_girder,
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
            self.channel_beam_entry_data["start_entry_height"],
            self.channel_beam_entry_data["end_entry_height"],
            False,
            -2 * self.channel_beam_data["xb"] * self.channel_beam_data["multiplier"]
            - self.__get_max_stiffener_plate_thickness(),
            self.build_ele.IsRoundedChannelBeam.value,
            detail_type,
        )
        rot_angle = AllplanGeo.Angle()
        rot_angle.SetDeg(180)
        transform_profile = AllplanGeo.Matrix3D()
        transform_profile.Rotation(AllplanGeo.Line3D(0, 0, 0, 1, 0, 0), rot_angle)

        channel_beam_geometry = channel_beam.get_geometry()
        channel_beam_geometry = AllplanGeo.Transform(
            channel_beam_geometry, transform_profile
        )
        channel_beam.set_geometry(channel_beam_geometry)

        return [channel_beam.create_3D_model_element(com_prop, start_point)]

    def subtract_bolts_from_list(self, ele_list):
        """
        Create left angled, right angled, bottom and top beams.
        """
        new_ele_list = []

        for ele in ele_list:
            geo_obj = ele.GetGeometryObject()
            for bolt in self.bolts_builder.get_subtraction_geo_list():
                _, geo_obj = AllplanGeo.MakeSubtraction(geo_obj, bolt)
            ele.SetGeometryObject(geo_obj)
            new_ele_list.append(ele)

        return new_ele_list

    def create_bolts(self):
        """
        Create bolts for connector plates and beams using BoltsBuilder module
        """
        # Generate data for connector plate bolts creation
        connector_plate_bolt_data = {
            "left_bot_connector_plate_bolt_data": None,
            "right_bot_connector_plate_bolt_data": None,
        }
        if self.fascia_girder != 2:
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

        if self.fascia_girder != 3:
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
        }
        if self.connection_type == 1:
            bot_beam_start_pnt = self.bot_beam_start_pnt
            bot_beam_end_pnt = self.bot_beam_end_pnt

            if self.bolt_placement_type == 2:
                data_bot_bar = (
                    json.loads(self.build_ele.SectionPolygonBotBar.value)
                    if len(self.build_ele.SectionPolygonBotBar.value)
                    else self.default_data_L_shaped
                )
                bot_beam_vec = AllplanGeo.Vector3D(bot_beam_start_pnt, bot_beam_end_pnt)
                move_vec = AllplanGeo.Vector3D(bot_beam_vec.Z, 0, -bot_beam_vec.X)
                move_vec.Normalize(
                    (data_bot_bar["bw"] / 2.0 - data_bot_bar["xb"])
                    * self.build_ele.MultiplierBotBar.value
                )
                bot_beam_start_pnt = bot_beam_start_pnt + move_vec
                bot_beam_end_pnt = bot_beam_end_pnt + move_vec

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
            if self.fascia_girder == 2:
                bot_beam_bolt_data[
                    "diameter1"
                ] = self.connection_beam_fascia_bolt_diameter
                bot_beam_bolt_data["number1"] = self.connection_beam_fascia_bolt_number
                bot_beam_bolt_data[
                    "start_distance1"
                ] = self.connection_beam_fascia_bolt_start
                bot_beam_bolt_data["end_distance1"] = self.connection_beam_fascia_bolt_end
            if self.fascia_girder == 3:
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
            }

        self.bolts_builder = BoltBuilder(connector_plate_bolt_data, beam_bolt_data)

        return self.bolts_builder

    def create_connector_plates(self):
        """
        Create connector plates for left/right beams.
        """
        connector_plates = []
        com_prop = AllplanBaseElements.CommonProperties()
        com_prop.GetGlobalProperties()
        if self.fascia_girder != 2:  # Left
            left_bot_connector_plate = ConnectorPlate(self.left_bot_connector_plate_data)
            insert_point = AllplanGeo.Point3D(
                self.left_beam_web_thickness / 2.0 + self.left_beam_x_offset,
                0,
                -self.left_beam_height
                + self.left_beam_flange_thickness
                + self.left_beam_z_offset,
            )
            connector_plates.append(
                left_bot_connector_plate.create_3D_model_element(com_prop, insert_point)
            )

        if self.fascia_girder != 3:  # Right
            right_bot_connector_plate = ConnectorPlate(
                self.right_bot_connector_plate_data
            )
            insert_point = AllplanGeo.Point3D(
                self.x_offset
                - self.right_beam_web_thickness / 2.0
                - self.right_beam_x_offset
                - right_bot_connector_plate.width,
                0,
                self.z_offset
                - self.right_beam_height
                + self.right_beam_flange_thickness
                + self.right_beam_z_offset,
            )
            connector_plates.append(
                right_bot_connector_plate.create_3D_model_element(com_prop, insert_point)
            )

        return connector_plates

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
        if self.fascia_girder != 2:  # Left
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
        if self.fascia_girder != 3:  # Right
            right_outer_plate = SideStiffenerPlate(self.right_beam_stiffener_plate_data)
            insert_point = AllplanGeo.Point3D(
                self.x_offset + self.right_beam_web_thickness / 2,
                0,
                self.z_offset - self.right_beam_height + self.right_beam_flange_thickness,
            )
            stiffener_plates.append(
                right_outer_plate.create_3D_model_element(com_prop, insert_point)
            )

        return stiffener_plates

    def create_views(self):
        """
        Create front view of cross frame diaphragm(inc. dimensions, welding symbols etc)
        """
        return None

    def get_degree_angle(self, deg):
        # set degrees as unit (radians are default)
        rot_angle = AllplanGeo.Angle()
        rot_angle.SetDeg(deg)
        return rot_angle

    def create_python_part(self):
        """
        PythonPart with attributes creation method

        Args:

        Returns:
            Model elements list
        """

        views = [View2D3D(self.model_ele_list)]

        pythonpart = PythonPart(
            str(self.__class__.__name__),
            parameter_list=self.build_ele.get_params_list(),
            hash_value=self.build_ele.get_hash(),
            python_file=self.build_ele.pyp_file_name,
            views=views,
        )

        self.model_ele_list = pythonpart.create()

        return pythonpart

    def create_handles(self):
        handle_list = []
        handle_list.append(
            HandleProperties(
                "XHandleOffset",
                AllplanGeo.Point3D(self.x_offset, 0, 0),
                AllplanGeo.Point3D(0, 0, 0),
                [("XHandleOffset", HandleDirection.x_dir)],
                HandleDirection.x_dir,
                True,
            )
        )
        handle_list.append(
            HandleProperties(
                "ZHandleOffset",
                AllplanGeo.Point3D(self.x_offset, 0, self.z_offset),
                AllplanGeo.Point3D(self.x_offset, 0, 0),
                [("ZHandleOffset", HandleDirection.z_dir)],
                HandleDirection.z_dir,
                False,
            )
        )
        return handle_list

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
        fascia_girder,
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
        detail_type=0,
    ):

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
        if fascia_girder == 2:
            left_length_offset = 0
        elif fascia_girder == 3:
            right_length_offset = 0
        elif fascia_girder == 4:
            # for channel beam
            left_length_offset = 0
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
            data, end_vector, math.copysign(1, Z), multiplier, is_rounded, detail_type
        )

        X = (
            left_beam_web_thickness / 2.0
            + left_beam_stiffener_plate_data_width
            + left_length_offset
            - bot_beam_start_entry_length
        )
        Y = -y_offset_start - data["xb"] * multiplier
        # print("\ny_offset_start: ", y_offset_start)

        if is_bottom_bar:
            Z = -left_beam_height + left_beam_flange_thickness + beam_start_entry_height
        else:
            Z = left_beam_flange_thickness - beam_start_entry_height

        start_point = AllplanGeo.Point3D(X, Y, Z)

        if fascia_girder == 4:
            # channel beam, must return geometry object
            return connector_beam, com_prop, start_point

        element = connector_beam.create_3D_model_element(com_prop, start_point)
        return start_point, end_vector, element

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
