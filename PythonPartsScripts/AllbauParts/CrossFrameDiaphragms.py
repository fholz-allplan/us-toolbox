# Initial development – Allbau Software GmbH, http://www.allplan-tools.de
"""
Cross section example
"""

import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_Utility as AllplanUtility

import GeometryValidate as GeometryValidate
from HandleDirection import HandleDirection
from HandleProperties import HandleProperties
from PythonPart import View2D3D, PythonPart

import math
import json
import os

from .CrossFrameSections import StructuralSteelAngle
from .CrossFrameTkinter import *
from .CrossFrameDiaphragmsPlatesBuilder import SideStiffenerPlate, CentralStiffenerPlate, ConnectorPlate
from .CrossFrameDiaphragmsBoltsBuilder import Bolt, BoltBuilder
from .CrossFrameDiaphragmsViewBuilder import CrossFrameViewBuilder, SpecialSizeSymbol
from .CrossFrameDiaphragmsBeamBuilder import ConnectorBeam

print("Load CrossFrameDiaphragms.py")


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
    element = CrossFrameDiaphragms(build_ele, doc)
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

    element = CrossFrameDiaphragms(build_ele, doc)

    return element.create()


def on_control_event(build_ele, event_id):
    """
    On control event

    Args:
        build_ele:  the building element.
        event_id:   event id of control.

    Returns:
        True/False if palette refresh is necessary
    """
    print("Buttons.py (on_control_event called, eventId: ", event_id, ")")
    if event_id in [1001, 1002, 1003, 1004]:
        root = tk.Tk()
        app = None

        try:
            root.focus_force()
            if event_id == 1001:
                section_name = build_ele.SectionNameTopBar.value
                section_rb_number = build_ele.SectionRbNumberTopBar.value
                multiplier = build_ele.MultiplierTopBar.value
            elif event_id == 1002:
                section_name = build_ele.SectionNameLeftAngledBar.value
                section_rb_number = build_ele.SectionRbNumberLeftAngledBar.value
                multiplier = build_ele.MultiplierLeftAngledBar.value
            elif event_id == 1003:
                section_name = build_ele.SectionNameRightAngledBar.value
                section_rb_number = build_ele.SectionRbNumberRightAngledBar.value
                multiplier = build_ele.MultiplierRightAngledBar.value
            elif event_id == 1004:
                section_name = build_ele.SectionNameBotBar.value
                section_rb_number = build_ele.SectionRbNumberBotBar.value
                multiplier = build_ele.MultiplierBotBar.value

            if not section_rb_number == "":
                section_rb_number = int(section_rb_number)
            app = CrossSectionFrame(section_name, section_rb_number, multiplier, master=root,
                                    is_rounded=build_ele.IsRounded.value)
            root.resizable(False, False)
            root.mainloop()
        except:
            print("\nUnexpected error:", sys.exc_info()[0])
            raise
        finally:
            try:
                root.destroy()
            except:
                pass

        if app and len(app.data):
            if event_id == 1001:
                build_ele.SectionPolygonTopBar.value = app.data
                build_ele.SectionNameTopBar.value = app.chosen_item_name
                build_ele.SectionRbNumberTopBar.value = app.chosen_rb_number
                build_ele.MultiplierTopBar.value = app.multiplier
            if event_id == 1002:
                build_ele.SectionPolygonLeftAngledBar.value = app.data
                build_ele.SectionNameLeftAngledBar.value = app.chosen_item_name
                build_ele.SectionRbNumberLeftAngledBar.value = app.chosen_rb_number
                build_ele.MultiplierLeftAngledBar.value = app.multiplier
            if event_id == 1003:
                build_ele.SectionPolygonRightAngledBar.value = app.data
                build_ele.SectionNameRightAngledBar.value = app.chosen_item_name
                build_ele.SectionRbNumberRightAngledBar.value = app.chosen_rb_number
                build_ele.MultiplierRightAngledBar.value = app.multiplier
            if event_id == 1004:
                build_ele.SectionPolygonBotBar.value = app.data
                build_ele.SectionNameBotBar.value = app.chosen_item_name
                build_ele.SectionRbNumberBotBar.value = app.chosen_rb_number
                build_ele.MultiplierBotBar.value = app.multiplier

            return True
    else:
        print("unknown event id ", event_id)
        return False

    return True


class CrossFrameDiaphragms:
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
        self.create_views_bool = build_ele.CreateViewsCheckbox.value
        self.x_offset = build_ele.XHandleOffset.value
        self.z_offset = build_ele.ZHandleOffset.value
        self.z_rotation = build_ele.ZRotationAngle.value

        self.left_beam_same_as_right = build_ele.LeftBeamSameAsRightCheckbox.value
        self.create_as_PP = build_ele.CreateAsPythonPartCheckbox.value
        self.left_outer_stiffener_plate = build_ele.LeftOuterStiffenerCheckbox.value
        self.right_outer_stiffener_plate = build_ele.RightOuterStiffenerCheckbox.value
        self.left_connector_plates = build_ele.LeftConnectorPlateCheckbox.value
        self.right_connector_plates = build_ele.RightConnectorPlateCheckbox.value

        self.left_beam_height = build_ele.LeftBeamHeight.value
        self.left_beam_flange_thickness = build_ele.LeftBeamFlangeThickness.value
        self.left_beam_web_thickness = build_ele.LeftBeamWebThickness.value
        self.left_beam_x_offset = build_ele.LeftBeamXOffset.value
        self.left_beam_z_offset = build_ele.LeftBeamZOffset.value

        if build_ele.LeftBeamSameAsRightCheckbox.value:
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
            "bot_outer_slope_height": build_ele.LeftStiffenerPlateBottomOuterSlopeHeight.value
        }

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
                "bot_outer_slope_height": build_ele.LeftStiffenerPlateBottomOuterSlopeHeight.value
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
                "bot_outer_slope_height": build_ele.RightStiffenerPlateBottomOuterSlopeHeight.value
            }
        self.central_stiffener_plate_data = {
            "width": build_ele.CenterStiffenerPlateWidth.value,
            "height": build_ele.CenterStiffenerPlateHeight.value,
            "thickness": build_ele.CenterStiffenerPlateThickness.value,
            "left_slope_width": build_ele.CenterStiffenerPlateLeftSlopeWidth.value,
            "left_slope_height": build_ele.CenterStiffenerPlateLeftSlopeHeight.value,
            "right_slope_width": build_ele.CenterStiffenerPlateRightSlopeWidth.value,
            "right_slope_height": build_ele.CenterStiffenerPlateRightSlopeHeight.value,
            "bottom_beam_height": build_ele.CenterStiffenerPlateBottomBeamHeight.value,
            "insert_point": AllplanGeo.Point3D(),
            "tilt_angle": 0
        }

        # -------------------------Connection plates fields
        self.left_top_connector_plate_data = {
            "width": build_ele.ConnectorPlateWidthLeftTop.value,
            "height": build_ele.ConnectorPlateHeightLeftTop.value,
            "thickness": build_ele.ConnectorPlateThicknessLeftTop.value
        }
        self.left_bot_connector_plate_data = {
            "width": build_ele.ConnectorPlateWidthLeftBot.value,
            "height": build_ele.ConnectorPlateHeightLeftBot.value,
            "thickness": build_ele.ConnectorPlateThicknessLeftBot.value
        }
        self.right_top_connector_plate_data = {
            "width": build_ele.ConnectorPlateWidthRightTop.value,
            "height": build_ele.ConnectorPlateHeightRightTop.value,
            "thickness": build_ele.ConnectorPlateThicknessRightTop.value
        }
        self.right_bot_connector_plate_data = {
            "width": build_ele.ConnectorPlateWidthRightBot.value,
            "height": build_ele.ConnectorPlateHeightRightBot.value,
            "thickness": build_ele.ConnectorPlateThicknessRightBot.value
        }

        if build_ele.LeftConnectorPlateSameAsRightCheckbox.value and build_ele.TopConnectorPlateSameAsBottomCheckbox.value and self.left_connector_plates:
            self.left_bot_connector_plate_data = dict(self.left_top_connector_plate_data)
            self.right_top_connector_plate_data = dict(self.left_top_connector_plate_data)
            self.right_bot_connector_plate_data = dict(self.left_top_connector_plate_data)
        elif build_ele.TopConnectorPlateSameAsBottomCheckbox.value:
            self.left_bot_connector_plate_data = dict(self.left_top_connector_plate_data)
            self.right_bot_connector_plate_data = dict(self.right_top_connector_plate_data)
        elif build_ele.LeftConnectorPlateSameAsRightCheckbox.value and self.left_connector_plates:
            self.right_top_connector_plate_data = dict(self.left_top_connector_plate_data)
            self.right_bot_connector_plate_data = dict(self.left_bot_connector_plate_data)

        # -------------------------Bolt fields
        self.bolts_builder = None
        self.left_top_connector_plate_bolts_data = {
            "diameter": build_ele.ConnectorPlateBoltDiameterLeftTop.value,
            "number_x": build_ele.ConnectorPlateBoltNumberXLeftTop.value,
            "number_y": build_ele.ConnectorPlateBoltNumberYLeftTop.value,
            "edge_offset": build_ele.ConnectorPlateBoltEdgeOffsetLeftTop.value
        }
        self.left_bot_connector_plate_bolts_data = {
            "diameter": build_ele.ConnectorPlateBoltDiameterLeftBot.value,
            "number_x": build_ele.ConnectorPlateBoltNumberXLeftBot.value,
            "number_y": build_ele.ConnectorPlateBoltNumberYLeftBot.value,
            "edge_offset": build_ele.ConnectorPlateBoltEdgeOffsetLeftBot.value
        }
        self.right_top_connector_plate_bolts_data = {
            "diameter": build_ele.ConnectorPlateBoltDiameterRightTop.value,
            "number_x": build_ele.ConnectorPlateBoltNumberXRightTop.value,
            "number_y": build_ele.ConnectorPlateBoltNumberYRightTop.value,
            "edge_offset": build_ele.ConnectorPlateBoltEdgeOffsetRightTop.value
        }
        self.right_bot_connector_plate_bolts_data = {
            "diameter": build_ele.ConnectorPlateBoltDiameterRightBot.value,
            "number_x": build_ele.ConnectorPlateBoltNumberXRightBot.value,
            "number_y": build_ele.ConnectorPlateBoltNumberYRightBot.value,
            "edge_offset": build_ele.ConnectorPlateBoltEdgeOffsetRightBot.value
        }

        if build_ele.LeftConnectorPlateSameAsRightCheckbox.value and build_ele.TopConnectorPlateSameAsBottomCheckbox.value and self.left_connector_plates:
            self.left_bot_connector_plate_bolts_data = dict(self.left_top_connector_plate_bolts_data)
            self.right_top_connector_plate_bolts_data = dict(self.left_top_connector_plate_bolts_data)
            self.right_bot_connector_plate_bolts_data = dict(self.left_top_connector_plate_bolts_data)
        elif build_ele.TopConnectorPlateSameAsBottomCheckbox.value:
            self.left_bot_connector_plate_bolts_data = dict(self.left_top_connector_plate_bolts_data)
            self.right_bot_connector_plate_bolts_data = dict(self.right_top_connector_plate_bolts_data)
        elif build_ele.LeftConnectorPlateSameAsRightCheckbox.value and self.left_connector_plates:
            self.right_top_connector_plate_bolts_data = dict(self.left_top_connector_plate_bolts_data)
            self.right_bot_connector_plate_bolts_data = dict(self.left_bot_connector_plate_bolts_data)

        self.connection_beam_bolt_diameter = build_ele.ConnectionBarsBoltDiameter.value
        self.connection_beam_bolt_number = build_ele.ConnectionBarsBoltNumber.value
        self.connection_beam_bolt_step = build_ele.ConnectionBarsBoltStep.value
        self.connection_beam_bolt_start = build_ele.ConnectionBarsBoltStartDistance.value
        self.connection_beam_bolt_end = build_ele.ConnectionBarsBoltEndDistance.value

        self.connection_beam_fascia_bolt_diameter = build_ele.ConnectionBarsFasciaBoltDiameter.value
        self.connection_beam_fascia_bolt_number = build_ele.ConnectionBarsFasciaBoltNumber.value
        self.connection_beam_fascia_bolt_step = build_ele.ConnectionBarsFasciaBoltStep.value
        self.connection_beam_fascia_bolt_start = build_ele.ConnectionBarsFasciaBoltStartDistance.value
        self.connection_beam_fascia_bolt_end = build_ele.ConnectionBarsFasciaBoltEndDistance.value

        # -------------------------Connection beam fields
        self.left_angled_beam_element = None
        self.left_angled_beam_start_pnt = None
        self.left_angled_beam_end_pnt = None
        self.left_lean_beam_entry_data = {
            "left_end_top_offset": build_ele.LeftBeamLeftOffsetTop.value,
            "left_end_right_offset": build_ele.LeftBeamLeftOffsetRight.value,
            "right_end_top_offset": build_ele.LeftBeamRightOffsetTop.value,
            "right_end_left_offset": build_ele.LeftBeamRightOffsetLeft.value
        }

        self.right_angled_beam_element = None
        self.right_angled_beam_start_pnt = None
        self.right_angled_beam_end_pnt = None

        detail_type, value_type, detail_num = 0, 0, 109
        if (build_ele.SectionNameLeftAngledBar.value == ""):
            build_ele.SectionNameLeftAngledBar.value = self.__get_default_detail(detail_type, value_type, detail_num)
            build_ele.SectionRbNumberLeftAngledBar.value = str(detail_type)
        if (build_ele.SectionNameRightAngledBar.value == ""):
            build_ele.SectionNameRightAngledBar.value = self.__get_default_detail(detail_type, value_type, detail_num)
            build_ele.SectionRbNumberRightAngledBar.value = str(detail_type)
        detail_type, value_type, detail_num = 0, 0, 81
        if (build_ele.SectionNameTopBar.value == ""):
            build_ele.SectionNameTopBar.value = self.__get_default_detail(detail_type, value_type, detail_num)
            build_ele.SectionRbNumberTopBar.value = str(detail_type)
        if (build_ele.SectionNameBotBar.value == ""):
            build_ele.SectionNameBotBar.value = self.__get_default_detail(detail_type, value_type, detail_num)
            build_ele.SectionRbNumberBotBar.value = str(detail_type)

        if build_ele.RightLeanBeamSameAsLeft.value:
            self.right_lean_beam_entry_data = {
                "right_end_top_offset": build_ele.LeftBeamLeftOffsetTop.value,
                "right_end_left_offset": build_ele.LeftBeamLeftOffsetRight.value,
                "left_end_top_offset": build_ele.LeftBeamRightOffsetTop.value,
                "left_end_right_offset": build_ele.LeftBeamRightOffsetLeft.value
            }
            self.section_polygon_right_angled_bar = build_ele.SectionPolygonLeftAngledBar.value
            self.section_name_right_angled_bar = build_ele.SectionNameLeftAngledBar.value
            self.multiplier_right_angled_bar = build_ele.MultiplierLeftAngledBar.value
        else:
            self.right_lean_beam_entry_data = {
                "right_end_top_offset": build_ele.RightBeamRightOffsetTop.value,
                "right_end_left_offset": build_ele.RightBeamRightOffsetLeft.value,
                "left_end_top_offset": build_ele.RightBeamLeftOffsetTop.value,
                "left_end_right_offset": build_ele.RightBeamLeftOffsetRight.value
            }
            self.section_polygon_right_angled_bar = build_ele.SectionPolygonRightAngledBar.value
            self.section_name_right_angled_bar = build_ele.SectionNameRightAngledBar.value
            self.multiplier_right_angled_bar = build_ele.MultiplierRightAngledBar.value

        self.top_bar = build_ele.TopBarCheckbox.value
        self.top_beam_element = None
        self.top_beam_start_pnt = None
        self.top_beam_end_pnt = None
        # self.top_beam_section_poly = build_ele.SectionPolygonTopBar.value
        self.top_beam_start_entry_length = build_ele.SectionStartEntryLengthTopBar.value
        self.top_beam_end_entry_length = build_ele.SectionEndEntryLengthTopBar.value
        self.top_beam_start_entry_height = build_ele.SectionStartEntryHeightTopBar.value
        self.top_beam_end_entry_height = build_ele.SectionEndEntryHeightTopBar.value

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
        self.section_name_top_bar = build_ele.SectionNameTopBar.value

        self.multiplier = 25.4
        # default beam size
        self.default_data = {
            "d": 3,
            "bw": 3,
            "t": 0.25,
            "xb": 0.836,
            "yb": 0.836,
            "k": 0.625,
            "A": 1.44,
            "W": 4.9,
        }

        # -------------------------
        self.right_lean_beam_entry_data["right_end_left_offset"] = build_ele.RightBeamRightOffsetLeft.value if \
            not build_ele.RightLeanBeamSameAsLeft.value else \
            build_ele.LeftBeamLeftOffsetRight.value

        if not build_ele.LeftConnectorPlateCheckbox.value:
            build_ele.LeftBeamXOffset.value = self.left_beam_stiffener_plate_data["width"] \
                                              - self.left_lean_beam_entry_data["left_end_right_offset"]

        if not build_ele.RightConnectorPlateCheckbox.value:
            build_ele.RightBeamXOffset.value = self.right_beam_stiffener_plate_data["width"] \
                                               - self.right_lean_beam_entry_data["right_end_left_offset"]

        self.left_beam_x_offset = build_ele.LeftBeamXOffset.value

        # check if LEAN beams are same
        self.right_beam_x_offset = build_ele.LeftBeamXOffset.value if build_ele.RightLeanBeamSameAsLeft.value else build_ele.RightBeamXOffset.value
        # check if VERTICAL beams are same
        self.right_beam_x_offset = build_ele.LeftBeamXOffset.value if build_ele.LeftBeamSameAsRightCheckbox.value else build_ele.RightBeamXOffset.value

        # ----------------------------Views fields

        self.same_weld_symbol_settings = build_ele.SameWeldSymbolSettingsForAllCheckbox.value
        self.show_dim_as_inches = build_ele.ShowDimensionInInchesCheckbox.value

        self.beam_spacing_add_text              = build_ele.GirderSpacingTailingText.value
        self.left_beam_depth_add_text           = build_ele.LeftBeamDepthTailingText.value
        self.right_beam_depth_add_text          = build_ele.RightBeamDepthTailingText.value
        self.left_stiffener_plate_add_text      = build_ele.LeftStiffenerPlateTailingText.value
        self.left_beam_fascia_add_text          = build_ele.LeftBeamSpecialText.value
        self.right_beam_interior_add_text       = build_ele.RightBeamSpecialText.value
        self.right_stiffener_plate_add_text     = build_ele.RightStiffenerPlateTailingText.value
        self.left_bolt_pitch_add_text           = build_ele.LeftBoltPitchTailingText.value
        self.left_bolt_edge_distance_add_text   = build_ele.LeftBoltEdgeDistanceTailingText.value
        self.right_bolt_pitch_add_text          = build_ele.RightBoltPitchTailingText.value
        self.right_bolt_edge_distance_add_text  = build_ele.RightBoltEdgeDistanceTailingText.value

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
            "tail_note": build_ele.TailNoteAll.value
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
            self.weld_symbol_data_right_angled_beam_right_girder = self.weld_symbol_data_all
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
                "tail_note": build_ele.TailNoteBotBeamCentral.value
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
                "tail_note": build_ele.TailNoteLeftAngledBeamCentral.value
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
                "tail_note": build_ele.TailNoteCentralStiffener.value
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
                "tail_note": build_ele.TailNoteBotBeamLeftGirder.value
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
                "tail_note": build_ele.TailNoteBotBeamRightGirder.value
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
                "tail_note": build_ele.TailNoteTopBeamLeftGirder.value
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
                "tail_note": build_ele.TailNoteTopBeamRightGirder.value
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
                "tail_note": build_ele.TailNoteLeftAngledBeamLeftGirder.value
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
                "tail_note": build_ele.TailNoteRightAngledBeamRightGirder.value
            }

        # ---------------------------- Attributes fields
        self.weight_measurement = build_ele.WeightAttributeCombobox.value
        self.weight = 0.

    def create(self):
        # TODO replace with dynamic data later
        # values are in inches
        com_prop = AllplanBaseElements.CommonProperties()
        com_prop.GetGlobalProperties()

        self.model_ele_list.extend(self.create_stiffener_plates())
        self.model_ele_list.extend(self.create_connector_plates())
        self.model_ele_list.extend(self.create_connector_beams())
        self.model_ele_list.append(self.create_central_stiffener_plate())
        self.model_ele_list.extend(self.create_lean_connector_beams())

        self.create_bolts()
        self.model_ele_list = self.subtract_bolts_from_list(self.model_ele_list)

        if self.create_views_bool:
            view_ele_list, symbol_ele_list = self.create_views()
            # self.model_ele_list.extend(model_ele_list)
            self.views_ele_list.extend(view_ele_list)

        if self.z_rotation:
            rot_mat = AllplanGeo.Matrix3D()
            rot_mat.Rotation(AllplanGeo.Line3D(AllplanGeo.Point3D(), AllplanGeo.Point3D(0, 0, 1000)),
                             self.get_degree_angle(self.z_rotation))
            self.model_ele_list = self.rotate_model_elements(self.model_ele_list, rot_mat)

        if self.create_views_bool:
            self.model_ele_list.extend(symbol_ele_list)

        if self.create_as_PP:
            self.create_python_part()

        if self.create_views_bool:
            self.model_ele_list.extend(self.views_ele_list)

        handles_list = self.create_handles()

        return self.model_ele_list, handles_list

    def create_connector_beams(self):
        """
            Create left angled, right angled, bottom and top beams.
        """
        connector_beams = []
        com_prop = AllplanBaseElements.CommonProperties()
        com_prop.GetGlobalProperties()

        data_bot_bar = json.loads(self.build_ele.SectionPolygonBotBar.value) if len(
            self.build_ele.SectionPolygonBotBar.value) else self.default_data
        self.bottom_beam_data = data_bot_bar
        self.bottom_beam_data["multiplier"] = self.build_ele.MultiplierBotBar.value

        bot_bar_start_entry_height = self.bot_beam_start_entry_height + (data_bot_bar["d"] - data_bot_bar["xb"]) * \
                                     data_bot_bar["multiplier"]
        bot_bar_end_entry_height = self.bot_beam_end_entry_height + (data_bot_bar["d"] - data_bot_bar["xb"]) * \
                                   data_bot_bar["multiplier"]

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
            bot_bar_start_entry_height,
            bot_bar_end_entry_height, True,
            self.__get_max_conector_plate_thickness())
        self.bot_beam_start_pnt = start_pnt
        self.bot_beam_end_pnt = start_pnt + end_vector
        self.bot_beam_element = bot_bar
        self.bottom_beam_data["end_vector"] = end_vector
        self.bottom_beam_data["start_point"] = start_pnt

        self.weight += self.__calculate_beam_weight(end_vector.GetLength(),
                                                    data_bot_bar["W"],
                                                    True if self.bottom_beam_data["multiplier"] != 1 else False)

        data_top_bar = json.loads(self.build_ele.SectionPolygonTopBar.value) if len(
            self.build_ele.SectionPolygonTopBar.value) else self.default_data
        data_top_bar["multiplier"] = self.build_ele.MultiplierTopBar.value
        top_beam_start_entry_height = self.top_beam_start_entry_height + data_top_bar["xb"] * data_top_bar["multiplier"]
        top_beam_end_entry_height = self.top_beam_end_entry_height + data_top_bar["xb"] * data_top_bar["multiplier"]

        start_pnt, end_vector, top_bar = self.__create_bar(data_top_bar,
                                                           com_prop,
                                                           self.left_top_connector_plate_data["width"],
                                                           self.left_beam_stiffener_plate_data["width"],
                                                           self.left_beam_x_offset,
                                                           self.right_top_connector_plate_data["width"],
                                                           self.right_beam_stiffener_plate_data["width"],
                                                           self.right_beam_x_offset,
                                                           self.left_beam_z_offset,
                                                           self.right_beam_z_offset,
                                                           self.left_connector_plates,
                                                           self.right_connector_plates,
                                                           self.x_offset,
                                                           self.left_beam_web_thickness,
                                                           self.right_beam_web_thickness,
                                                           self.top_beam_end_entry_length,
                                                           self.top_beam_start_entry_length,
                                                           self.z_offset,
                                                           self.left_beam_height,
                                                           self.right_beam_height,
                                                           self.build_ele.MultiplierTopBar.value,
                                                           self.left_beam_flange_thickness,
                                                           top_beam_start_entry_height,
                                                           top_beam_end_entry_height, False,
                                                           self.__get_max_conector_plate_thickness())
        self.top_beam_start_pnt = start_pnt
        self.top_beam_end_pnt = start_pnt + end_vector
        self.top_beam_element = top_bar

        if self.top_bar:
            self.weight += self.__calculate_beam_weight(end_vector.GetLength(),
                                                        data_top_bar["W"],
                                                        True if data_top_bar["multiplier"] != 1 else False)

        if self.top_bar:
            return [bot_bar, top_bar]
        else:
            return [bot_bar]

    def create_lean_connector_beams(self):
        com_prop = AllplanBaseElements.CommonProperties()
        com_prop.GetGlobalProperties()
        connector_beams = []

        tilt_angle_cos = math.cos(self.central_stiffener_plate_data["tilt_angle"])
        tilt_angle_sin = math.sin(self.central_stiffener_plate_data["tilt_angle"])

        # === RIGHT LEAN BEAM ===
        # start point = insertion point

        data_2 = json.loads(self.section_polygon_right_angled_bar) if len(
            self.section_polygon_right_angled_bar) else self.default_data
        right_lean_beam_offset_y = -data_2["xb"] * self.multiplier_right_angled_bar

        if self.top_bar:
            lean_beam_offset_top = -self.right_beam_flange_thickness - self.right_beam_z_offset - self.top_beam_start_entry_height - \
                                   self.default_data["d"] * 25.4 + (
                                           self.default_data["d"] * 25.4 - self.default_data["xb"])
        else:
            lean_beam_offset_top = -self.right_beam_flange_thickness - self.right_beam_z_offset

        right_beam_attachment_x = (self.central_stiffener_plate_data["width"] / 2 - self.right_lean_beam_entry_data[
            "left_end_right_offset"]) * tilt_angle_cos \
                                  - (self.central_stiffener_plate_data["height"] - self.right_lean_beam_entry_data[
            "left_end_top_offset"]) * tilt_angle_sin

        right_beam_attachment_z = (self.central_stiffener_plate_data["width"] / 2 - self.right_lean_beam_entry_data[
            "left_end_right_offset"]) * tilt_angle_sin \
                                  + (self.central_stiffener_plate_data["height"] - self.right_lean_beam_entry_data[
            "left_end_top_offset"]) * tilt_angle_cos

        start_point1 = self.central_stiffener_plate_data["insert_point"] + AllplanGeo.Point3D(
            right_beam_attachment_x,
            right_lean_beam_offset_y,
            right_beam_attachment_z)

        if not self.right_connector_plates:
            right_lean_offset_x = self.x_offset - self.right_beam_web_thickness / 2 - \
                                  self.right_beam_stiffener_plate_data["width"] + self.right_lean_beam_entry_data[
                                      "right_end_left_offset"]
        else:
            right_lean_offset_x = self.x_offset - self.right_beam_web_thickness / 2 - self.right_beam_x_offset - \
                                  self.right_top_connector_plate_data["width"] + self.right_lean_beam_entry_data[
                                      "right_end_left_offset"]

        end_point1 = AllplanGeo.Point3D(right_lean_offset_x,
                                        right_lean_beam_offset_y,
                                        lean_beam_offset_top - self.right_lean_beam_entry_data[
                                            "right_end_top_offset"] + self.z_offset)

        right_connector_beam = ConnectorBeam(data_2, AllplanGeo.Vector3D(start_point1, end_point1), 1,
                                             self.multiplier_right_angled_bar, self.build_ele.IsRounded.value)

        element2 = right_connector_beam.create_3D_model_element(com_prop, start_point1)
        self.right_angled_beam_element = element2
        self.right_angled_beam_start_pnt = start_point1
        self.right_angled_beam_end_pnt = start_point1 + AllplanGeo.Vector3D(start_point1, end_point1)

        self.weight += self.__calculate_beam_weight(AllplanGeo.Vector3D(start_point1, end_point1).GetLength(),
                                                    data_2["W"],
                                                    True if self.multiplier_right_angled_bar != 1 else False)

        # ======================
        # === LEFT LEAN BEAM ===
        # start point = insertion point

        data_3 = json.loads(self.build_ele.SectionPolygonLeftAngledBar.value) if len(
            self.build_ele.SectionPolygonLeftAngledBar.value) else self.default_data
        left_lean_beam_offset_y = -data_3[
            "xb"] * self.build_ele.MultiplierLeftAngledBar.value - self.__get_max_conector_plate_thickness()

        if self.top_bar:
            lean_beam_offset_top = -self.left_beam_flange_thickness - self.left_beam_z_offset - self.top_beam_start_entry_height - \
                                   self.default_data["d"] * 25.4 + (
                                           self.default_data["d"] * 25.4 - self.default_data["xb"])
        else:
            lean_beam_offset_top = -self.left_beam_flange_thickness - self.left_beam_z_offset

        if not self.left_connector_plates:
            left_lean_offset_x = self.left_beam_web_thickness / 2 + self.left_beam_stiffener_plate_data["width"] - \
                                 self.left_lean_beam_entry_data["left_end_right_offset"]
        else:
            left_lean_offset_x = self.left_beam_web_thickness / 2 + self.left_beam_x_offset + \
                                 self.left_top_connector_plate_data[
                                     "width"] - self.left_lean_beam_entry_data["left_end_right_offset"]

        start_point2 = AllplanGeo.Point3D(
            left_lean_offset_x,
            left_lean_beam_offset_y,
            lean_beam_offset_top - self.left_lean_beam_entry_data["left_end_top_offset"])

        left_beam_attachment_x = (self.central_stiffener_plate_data["width"] / 2 - self.left_lean_beam_entry_data[
            "right_end_left_offset"]) * tilt_angle_cos \
                                 - (-self.central_stiffener_plate_data["height"] + self.left_lean_beam_entry_data[
            "right_end_top_offset"]) * tilt_angle_sin

        left_beam_attachment_z = (self.central_stiffener_plate_data["width"] / 2 - self.left_lean_beam_entry_data[
            "right_end_left_offset"]) * tilt_angle_sin \
                                 + (-self.central_stiffener_plate_data["height"] + self.left_lean_beam_entry_data[
            "right_end_top_offset"]) * tilt_angle_cos

        end_point2 = self.central_stiffener_plate_data["insert_point"] - AllplanGeo.Point3D(
            left_beam_attachment_x,
            0,
            left_beam_attachment_z
        )

        left_connector_beam = ConnectorBeam(data_3, AllplanGeo.Vector3D(start_point2, end_point2), -1,
                                            self.build_ele.MultiplierLeftAngledBar.value,
                                            self.build_ele.IsRounded.value)

        element3 = left_connector_beam.create_3D_model_element(com_prop, start_point2)
        self.left_angled_beam_element = element3
        self.left_angled_beam_start_pnt = start_point2
        self.left_angled_beam_end_pnt = start_point2 + AllplanGeo.Vector3D(start_point2, end_point2)

        self.weight += self.__calculate_beam_weight(AllplanGeo.Vector3D(start_point2, end_point2).GetLength(),
                                                    data_3["W"],
                                                    True if  self.build_ele.MultiplierLeftAngledBar.value != 1 else False)

        connector_beams.append(element2)
        connector_beams.append(element3)

        return connector_beams

    def subtract_bolts_from_list(self, ele_list):
        """
            Create left angled, right angled, bottom and top beams.
        """
        new_ele_list = []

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

    def create_bolts(self):
        """
            Create bolts for connector plates and beams using BoltsBuilder module
        """
        # Generate data for connector plate bolts creation
        connector_plate_bolt_data = {
            "left_top_connector_plate_bolt_data": None,
            "left_bot_connector_plate_bolt_data": None,
            "right_top_connector_plate_bolt_data": None,
            "right_bot_connector_plate_bolt_data": None
        }
        if self.left_connector_plates:
            connector_plate_bolt_data["left_top_connector_plate_bolt_data"] = dict(
                self.left_top_connector_plate_bolts_data)
            dim_pnt1 = AllplanGeo.Point3D(self.left_beam_web_thickness / 2. + self.left_beam_x_offset, 0,
                                          -self.left_top_connector_plate_data[
                                              "height"] - self.left_beam_flange_thickness - self.left_beam_z_offset)
            dim_pnt2 = AllplanGeo.Point3D(
                self.left_beam_web_thickness / 2. + self.left_beam_stiffener_plate_data["width"], 0,
                - self.left_beam_flange_thickness - self.left_beam_z_offset)
            connector_plate_bolt_data["left_top_connector_plate_bolt_data"]["dim_pnt1"] = dim_pnt1
            connector_plate_bolt_data["left_top_connector_plate_bolt_data"]["dim_pnt2"] = dim_pnt2

            connector_plate_bolt_data["left_bot_connector_plate_bolt_data"] = dict(
                self.left_bot_connector_plate_bolts_data)
            dim_pnt1 = AllplanGeo.Point3D(self.left_beam_web_thickness / 2. + self.left_beam_x_offset, 0,
                                          -self.left_beam_height + self.left_beam_flange_thickness + self.left_beam_z_offset)
            dim_pnt2 = AllplanGeo.Point3D(
                self.left_beam_web_thickness / 2. + self.left_beam_stiffener_plate_data["width"], 0,
                -self.left_beam_height + self.left_beam_flange_thickness + self.left_beam_z_offset +
                self.left_bot_connector_plate_data["height"])
            connector_plate_bolt_data["left_bot_connector_plate_bolt_data"]["dim_pnt1"] = dim_pnt1
            connector_plate_bolt_data["left_bot_connector_plate_bolt_data"]["dim_pnt2"] = dim_pnt2

        if self.right_connector_plates:
            connector_plate_bolt_data["right_top_connector_plate_bolt_data"] = dict(
                self.right_top_connector_plate_bolts_data)
            dim_pnt1 = AllplanGeo.Point3D(
                self.x_offset - self.right_beam_web_thickness / 2. - self.right_beam_stiffener_plate_data["width"], 0,
                self.z_offset - self.right_beam_flange_thickness - self.right_beam_z_offset -
                self.right_top_connector_plate_data["height"])
            dim_pnt2 = AllplanGeo.Point3D(self.x_offset - self.right_beam_web_thickness / 2. - self.right_beam_x_offset,
                                          0,
                                          self.z_offset - self.right_beam_flange_thickness - self.right_beam_z_offset)
            connector_plate_bolt_data["right_top_connector_plate_bolt_data"]["dim_pnt1"] = dim_pnt1
            connector_plate_bolt_data["right_top_connector_plate_bolt_data"]["dim_pnt2"] = dim_pnt2

            connector_plate_bolt_data["right_bot_connector_plate_bolt_data"] = dict(
                self.right_bot_connector_plate_bolts_data)
            dim_pnt1 = AllplanGeo.Point3D(
                self.x_offset - self.right_beam_web_thickness / 2. - self.right_beam_stiffener_plate_data["width"], 0,
                self.z_offset - self.right_beam_height + self.right_beam_flange_thickness + self.right_beam_z_offset)
            dim_pnt2 = AllplanGeo.Point3D(self.x_offset - self.right_beam_web_thickness / 2. - self.right_beam_x_offset,
                                          0,
                                          self.z_offset - self.right_beam_height + self.right_beam_flange_thickness + self.right_beam_z_offset +
                                          self.right_bot_connector_plate_data["height"])
            connector_plate_bolt_data["right_bot_connector_plate_bolt_data"]["dim_pnt1"] = dim_pnt1
            connector_plate_bolt_data["right_bot_connector_plate_bolt_data"]["dim_pnt2"] = dim_pnt2

        # Generate data for beam bolts creation
        beam_bolt_data = {
            "left_angled_beam_bolt_data": None,
            "right_angled_beam_bolt_data": None,
            "top_beam_bolt_data": None,
            "bot_beam_bolt_data": None
        }
        if self.connection_type == 1:
            left_angled_beam_start_pnt = self.left_angled_beam_start_pnt
            left_angled_beam_end_pnt = self.left_angled_beam_end_pnt

            right_angled_beam_start_pnt = self.right_angled_beam_start_pnt
            right_angled_beam_end_pnt = self.right_angled_beam_end_pnt

            top_beam_start_pnt = self.top_beam_start_pnt
            top_beam_end_pnt = self.top_beam_end_pnt

            bot_beam_start_pnt = self.bot_beam_start_pnt
            bot_beam_end_pnt = self.bot_beam_end_pnt

            if self.bolt_placement_type == 2:
                data_top_bar = json.loads(self.build_ele.SectionPolygonTopBar.value) if len(
                    self.build_ele.SectionPolygonTopBar.value) else self.default_data
                top_beam_vec = AllplanGeo.Vector3D(top_beam_start_pnt, top_beam_end_pnt)
                move_vec = AllplanGeo.Vector3D(top_beam_vec.Z, 0, -top_beam_vec.X)
                move_vec.Normalize(
                    (data_top_bar["bw"] / 2. - data_top_bar["xb"]) * self.build_ele.MultiplierTopBar.value)
                top_beam_start_pnt = top_beam_start_pnt + move_vec
                top_beam_end_pnt = top_beam_end_pnt + move_vec

                data_bot_bar = json.loads(self.build_ele.SectionPolygonBotBar.value) if len(
                    self.build_ele.SectionPolygonBotBar.value) else self.default_data
                bot_beam_vec = AllplanGeo.Vector3D(bot_beam_start_pnt, bot_beam_end_pnt)
                move_vec = AllplanGeo.Vector3D(bot_beam_vec.Z, 0, -bot_beam_vec.X)
                move_vec.Normalize(
                    (data_bot_bar["bw"] / 2. - data_bot_bar["xb"]) * self.build_ele.MultiplierBotBar.value)
                bot_beam_start_pnt = bot_beam_start_pnt + move_vec
                bot_beam_end_pnt = bot_beam_end_pnt + move_vec

                data_left_angled_bar = json.loads(self.build_ele.SectionPolygonLeftAngledBar.value) if len(
                    self.build_ele.SectionPolygonLeftAngledBar.value) else self.default_data
                left_angled_beam_vec = AllplanGeo.Vector3D(left_angled_beam_start_pnt, left_angled_beam_end_pnt)
                move_vec = AllplanGeo.Vector3D(left_angled_beam_vec.Z, 0, -left_angled_beam_vec.X)
                move_vec.Normalize((data_left_angled_bar["bw"] / 2. - data_left_angled_bar[
                    "xb"]) * self.build_ele.MultiplierLeftAngledBar.value)
                left_angled_beam_start_pnt = left_angled_beam_start_pnt + move_vec
                left_angled_beam_end_pnt = left_angled_beam_end_pnt + move_vec

                data_right_angled_bar = json.loads(self.section_polygon_right_angled_bar) if len(
                    self.section_polygon_right_angled_bar) else self.default_data
                right_angled_beam_vec = AllplanGeo.Vector3D(right_angled_beam_start_pnt, right_angled_beam_end_pnt)
                move_vec = AllplanGeo.Vector3D(right_angled_beam_vec.Z, 0, -right_angled_beam_vec.X)
                move_vec.Normalize(
                    (data_right_angled_bar["bw"] / 2. - data_right_angled_bar["xb"]) * self.multiplier_right_angled_bar)
                right_angled_beam_start_pnt = right_angled_beam_start_pnt + move_vec
                right_angled_beam_end_pnt = right_angled_beam_end_pnt + move_vec

            left_angled_beam_bolt_data = {
                "beam_start_pnt": left_angled_beam_start_pnt,
                # "beam_start_entry_length": self.left_angled_beam_start_entry_length,
                "beam_start_entry_length": self.left_lean_beam_entry_data["left_end_right_offset"],
                "beam_end_pnt": left_angled_beam_end_pnt,
                # "beam_end_entry_length": self.left_angled_beam_end_entry_length,
                "beam_end_entry_length": self.left_lean_beam_entry_data["right_end_left_offset"],
                "diameter1": self.connection_beam_bolt_diameter,
                "number1": self.connection_beam_bolt_number,
                "start_distance1": self.connection_beam_bolt_start,
                "end_distance1": self.connection_beam_bolt_end,
                "diameter2": 0,
                "number2": 0,
                "start_distance2": 0,
                "end_distance2": 0
            }
            right_angled_beam_bolt_data = {
                "beam_start_pnt": right_angled_beam_start_pnt,
                # "beam_start_entry_length": self.right_angled_beam_start_entry_length,
                "beam_start_entry_length": self.right_lean_beam_entry_data["left_end_right_offset"],
                "beam_end_pnt": right_angled_beam_end_pnt,
                # "beam_end_entry_length": self.right_angled_beam_end_entry_length,
                "beam_end_entry_length": self.right_lean_beam_entry_data["right_end_left_offset"],
                "diameter1": 0,
                "number1": 0,
                "start_distance1": 0,
                "end_distance1": 0,
                "diameter2": self.connection_beam_bolt_diameter,
                "number2": self.connection_beam_bolt_number,
                "start_distance2": self.connection_beam_bolt_start,
                "end_distance2": self.connection_beam_bolt_end
            }
            if self.top_bar:
                top_beam_bolt_data = {
                    "beam_start_pnt": top_beam_start_pnt,
                    "beam_start_entry_length": self.top_beam_start_entry_length,
                    "beam_end_pnt": top_beam_end_pnt,
                    "beam_end_entry_length": self.top_beam_end_entry_length,
                    "diameter1": self.connection_beam_bolt_diameter,
                    "number1": self.connection_beam_bolt_number,
                    "start_distance1": self.connection_beam_bolt_start,
                    "end_distance1": self.connection_beam_bolt_end,
                    "diameter2": self.connection_beam_bolt_diameter,
                    "number2": self.connection_beam_bolt_number,
                    "start_distance2": self.connection_beam_bolt_start,
                    "end_distance2": self.connection_beam_bolt_end
                }
            else:
                top_beam_bolt_data = None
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
                "end_distance2": self.connection_beam_bolt_end
            }
            if not self.left_connector_plates:
                left_angled_beam_bolt_data["diameter1"] = self.connection_beam_fascia_bolt_diameter
                left_angled_beam_bolt_data["number1"] = self.connection_beam_fascia_bolt_number
                left_angled_beam_bolt_data["start_distance1"] = self.connection_beam_fascia_bolt_start
                left_angled_beam_bolt_data["end_distance1"] = self.connection_beam_fascia_bolt_end

                bot_beam_bolt_data["diameter1"] = self.connection_beam_fascia_bolt_diameter
                bot_beam_bolt_data["number1"] = self.connection_beam_fascia_bolt_number
                bot_beam_bolt_data["start_distance1"] = self.connection_beam_fascia_bolt_start
                bot_beam_bolt_data["end_distance1"] = self.connection_beam_fascia_bolt_end

                if self.top_bar:
                    top_beam_bolt_data["diameter1"] = self.connection_beam_fascia_bolt_diameter
                    top_beam_bolt_data["number1"] = self.connection_beam_fascia_bolt_number
                    top_beam_bolt_data["start_distance1"] = self.connection_beam_fascia_bolt_start
                    top_beam_bolt_data["end_distance1"] = self.connection_beam_fascia_bolt_end
            if not self.right_connector_plates:
                right_angled_beam_bolt_data["diameter2"] = self.connection_beam_fascia_bolt_diameter
                right_angled_beam_bolt_data["number2"] = self.connection_beam_fascia_bolt_number
                right_angled_beam_bolt_data["start_distance2"] = self.connection_beam_fascia_bolt_start
                right_angled_beam_bolt_data["end_distance2"] = self.connection_beam_fascia_bolt_end

                bot_beam_bolt_data["diameter2"] = self.connection_beam_fascia_bolt_diameter
                bot_beam_bolt_data["number2"] = self.connection_beam_fascia_bolt_number
                bot_beam_bolt_data["start_distance2"] = self.connection_beam_fascia_bolt_start
                bot_beam_bolt_data["end_distance2"] = self.connection_beam_fascia_bolt_end

                if self.top_bar:
                    top_beam_bolt_data["diameter2"] = self.connection_beam_fascia_bolt_diameter
                    top_beam_bolt_data["number2"] = self.connection_beam_fascia_bolt_number
                    top_beam_bolt_data["start_distance2"] = self.connection_beam_fascia_bolt_start
                    top_beam_bolt_data["end_distance2"] = self.connection_beam_fascia_bolt_end

            beam_bolt_data = {
                "left_angled_beam_bolt_data": left_angled_beam_bolt_data,
                "right_angled_beam_bolt_data": right_angled_beam_bolt_data,
                "top_beam_bolt_data": top_beam_bolt_data,
                "bot_beam_bolt_data": bot_beam_bolt_data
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
        if self.left_connector_plates:  # Left
            left_top_connector_plate = ConnectorPlate(self.left_top_connector_plate_data)
            insert_point = AllplanGeo.Point3D(self.left_beam_web_thickness / 2. + self.left_beam_x_offset,
                                              0,
                                              -left_top_connector_plate.height - self.left_beam_flange_thickness - self.left_beam_z_offset)
            connector_plates.append(left_top_connector_plate.create_3D_model_element(com_prop, insert_point))
            left_top_connector_plate.geometry
            err, volume, _, _ = AllplanGeo.CalcMass(left_top_connector_plate.geometry)
            density = 7900
            self.weight += self.__calculate_connector_plates_weight(density, volume)

            left_bot_connector_plate = ConnectorPlate(self.left_bot_connector_plate_data)
            insert_point = AllplanGeo.Point3D(self.left_beam_web_thickness / 2. + self.left_beam_x_offset,
                                              0,
                                              -self.left_beam_height + self.left_beam_flange_thickness + self.left_beam_z_offset)
            connector_plates.append(left_bot_connector_plate.create_3D_model_element(com_prop, insert_point))
            left_bot_connector_plate.geometry
            err, volume, _, _ = AllplanGeo.CalcMass(left_bot_connector_plate.geometry)
            density = 7900
            self.weight += self.__calculate_connector_plates_weight(density, volume)

        if self.right_connector_plates:  # Right
            right_top_connector_plate = ConnectorPlate(self.right_top_connector_plate_data)
            insert_point = AllplanGeo.Point3D(
                self.x_offset - self.right_beam_web_thickness / 2. - self.right_beam_x_offset - right_top_connector_plate.width,
                0,
                self.z_offset - self.right_beam_flange_thickness - self.right_beam_z_offset - right_top_connector_plate.height)
            connector_plates.append(right_top_connector_plate.create_3D_model_element(com_prop, insert_point))
            right_top_connector_plate.geometry

            err, volume, _, _ = AllplanGeo.CalcMass(right_top_connector_plate.geometry)
            density = 7900
            self.weight += self.__calculate_connector_plates_weight(density, volume)

            right_bot_connector_plate = ConnectorPlate(self.right_bot_connector_plate_data)
            insert_point = AllplanGeo.Point3D(
                self.x_offset - self.right_beam_web_thickness / 2. - self.right_beam_x_offset - right_bot_connector_plate.width,
                0,
                self.z_offset - self.right_beam_height + self.right_beam_flange_thickness + self.right_beam_z_offset)
            connector_plates.append(right_bot_connector_plate.create_3D_model_element(com_prop, insert_point))
            right_bot_connector_plate.geometry
            err, volume, _, _ = AllplanGeo.CalcMass(right_bot_connector_plate.geometry)
            density = 7900
            self.weight += self.__calculate_connector_plates_weight(density, volume)

        return connector_plates

    def __calculate_connector_plates_weight(self, density, volume):

        weight = 0.

        volume = volume / 1000000000

        weight = density * volume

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
        insert_point = AllplanGeo.Point3D(self.left_beam_web_thickness / 2, 0,
                                          -self.left_beam_height + self.left_beam_flange_thickness)
        stiffener_plates.append(left_inner_plate.create_3D_model_element(com_prop, insert_point))
        left_inner_plate.geometry
        err, volume, _, _ = AllplanGeo.CalcMass(left_inner_plate.geometry)
        density = 7900
        self.weight += self.__calculate_stiffener_plate_weight(density, volume)

        if self.left_outer_stiffener_plate:  # Left
            left_outer_plate = SideStiffenerPlate(self.left_beam_stiffener_plate_data)
            left_outer_plate.mirror_geometry_on_y_axis()
            insert_point = AllplanGeo.Point3D(-self.left_beam_web_thickness / 2, 0,
                                              -self.left_beam_height + self.left_beam_flange_thickness)
            stiffener_plates.append(left_outer_plate.create_3D_model_element(com_prop, insert_point))
            left_outer_plate.geometry
            err, volume, _, _ = AllplanGeo.CalcMass(left_outer_plate.geometry)
            density = 7900
            self.weight += self.__calculate_stiffener_plate_weight(density, volume)

        # create plates for right beam
        right_inner_plate = SideStiffenerPlate(self.right_beam_stiffener_plate_data)
        right_inner_plate.mirror_geometry_on_y_axis()
        insert_point = AllplanGeo.Point3D(self.x_offset - self.right_beam_web_thickness / 2, 0,
                                          self.z_offset - self.right_beam_height + self.right_beam_flange_thickness)
        stiffener_plates.append(right_inner_plate.create_3D_model_element(com_prop, insert_point))
        right_inner_plate.geometry
        err, volume, _, _ = AllplanGeo.CalcMass(right_inner_plate.geometry)
        density = 7900
        self.weight += self.__calculate_stiffener_plate_weight(density, volume)
        if self.right_outer_stiffener_plate:  # Right
            right_outer_plate = SideStiffenerPlate(self.right_beam_stiffener_plate_data)
            insert_point = AllplanGeo.Point3D(self.x_offset + self.right_beam_web_thickness / 2, 0,
                                              self.z_offset - self.right_beam_height + self.right_beam_flange_thickness)
            stiffener_plates.append(right_outer_plate.create_3D_model_element(com_prop, insert_point))
            right_outer_plate.geometry
            err, volume, _, _ = AllplanGeo.CalcMass(right_outer_plate.geometry)
            density = 7900
            self.weight += self.__calculate_stiffener_plate_weight(density, volume)

        return stiffener_plates

    def __calculate_stiffener_plate_weight(self, density, volume):

        weight = 0.

        volume = volume / 1000000000

        weight = density * volume

        return weight

    def create_central_stiffener_plate(self):
        com_prop = AllplanBaseElements.CommonProperties()
        com_prop.GetGlobalProperties()

        delta_entry_height = self.bot_beam_end_entry_height - self.bot_beam_start_entry_height
        delta_height = self.z_offset + (self.left_beam_height - self.right_beam_height)
        delta_z_offset = (self.right_beam_z_offset - self.left_beam_z_offset)

        sign_delta = delta_z_offset + delta_height + delta_entry_height

        # create central plate
        central_plate = CentralStiffenerPlate(self.central_stiffener_plate_data)

        bot_beam_z_position = (self.bottom_beam_data["start_point"] + self.bottom_beam_data["end_vector"] / 2).Z

        # along axis Y central stiffener plate is on same level with the thickest connector plate
        insert_point = AllplanGeo.Point3D(self.x_offset / 2.,
                                          -self.__get_max_conector_plate_thickness(),
                                          bot_beam_z_position - (
                                                  self.bottom_beam_data["d"] - self.bottom_beam_data["xb"]) *
                                          self.bottom_beam_data["multiplier"] - self.central_stiffener_plate_data[
                                              "bottom_beam_height"])

        bottom_beam_length = AllplanGeo.Vector3D.GetLength(self.bottom_beam_data["end_vector"])
        bottom_beam_angle = math.acos(self.bottom_beam_data["end_vector"].X / bottom_beam_length) * math.copysign(1, sign_delta)

        self.central_stiffener_plate_data["insert_point"] = insert_point
        self.central_stiffener_plate_data["tilt_angle"] = bottom_beam_angle

        self.central_stiffener_plate = central_plate.create_3D_model_element(com_prop, insert_point, -bottom_beam_angle)
        central_plate.geometry
        err, volume, _, _ = AllplanGeo.CalcMass(central_plate.geometry)
        density = 7900
        self.weight += self.__calculate_central_stiffener_plate_weight(density, volume)

        return self.central_stiffener_plate

    def __calculate_central_stiffener_plate_weight(self, volume, density):

        weight = 0.

        volume = volume / 1000000000

        weight = density * volume

        return weight

    def create_views(self):
        """
            Create front view of cross frame diaphragm(inc. dimensions, welding symbols etc)
        """
        view_ele_list = []
        model_ele_list = []
        view_builder = CrossFrameViewBuilder(self)
        view_ele_list.extend(view_builder.view_ele_list)
        model_ele_list.extend(view_builder.model_ele_list)

        base_pnt = view_builder.base_point
        move_vec = AllplanGeo.Vector2D(0, self.left_beam_flange_thickness + self.left_beam_stiffener_plate_data[
            "height"] + 0)
        if self.right_beam_stiffener_plate_data["height"] - self.z_offset > self.left_beam_stiffener_plate_data["height"]:
            move_vec = move_vec + AllplanGeo.Vector2D(0, self.right_beam_stiffener_plate_data["height"] - self.z_offset - self.left_beam_stiffener_plate_data["height"])
        if self.left_outer_stiffener_plate:
            move_vec = move_vec + AllplanGeo.Vector2D(
                self.left_beam_web_thickness / 2. + self.left_beam_stiffener_plate_data["width"], 0)
        base_pnt = base_pnt + move_vec

        weld_symbol_data_list = []

        # Central stiffener generic weld
        pnts = self.central_stiffener_plate.GetGeometryObject().GetVertices()
        start_pnts = []
        start_pnts.append(base_pnt + AllplanGeo.Vector2D(pnts[0].X, pnts[0].Z))
        end_pnt = start_pnts[0] + AllplanGeo.Vector2D(-200, -100)
        weld_symbol_data_list.append({
            "start_pnts": start_pnts,
            "end_pnt": end_pnt,
            "weld_symbol_settings_data": self.weld_symbol_data_central_stiffener
        })

        # Central stiffener - bot beam weld
        _, bot_beam_edges = self.bot_beam_element.GetGeometryObject().GetEdgesLines()
        intersection_pnts = []
        for edge in bot_beam_edges:
            res, res_pnt = AllplanGeo.IntersectionCalculus(
                AllplanGeo.Plane3D(AllplanGeo.Point3D(self.x_offset / 2., 0, 0), AllplanGeo.Vector3D(1, 0, 0)), edge,
                0.01)
            if res:
                intersection_pnts.extend(res_pnt)
        vect1 = AllplanGeo.Vector2D(self.x_offset / 2., min([pnt.Z for pnt in intersection_pnts]))
        vect2 = AllplanGeo.Vector2D(self.x_offset / 2., max([pnt.Z for pnt in intersection_pnts]))
        start_pnts = []
        start_pnts.append(base_pnt + vect1)
        start_pnts.append(base_pnt + vect2)
        end_pnt = start_pnts[0] + AllplanGeo.Vector2D(-100, -300)
        weld_symbol_data_list.append({
            "start_pnts": start_pnts,
            "end_pnt": end_pnt,
            "weld_symbol_settings_data": self.weld_symbol_data_bot_beam_central
        })

        # Central stiffener - angled beam weld
        start_pnts = []
        start_pnts.append(
            base_pnt + AllplanGeo.Vector2D(self.left_angled_beam_end_pnt.X, self.left_angled_beam_end_pnt.Z))
        end_pnt = start_pnts[0] + AllplanGeo.Vector2D(-200, 50)
        weld_symbol_data_list.append({
            "start_pnts": start_pnts,
            "end_pnt": end_pnt,
            "weld_symbol_settings_data": self.weld_symbol_data_left_angled_beam_central
        })

        if self.connection_type == 2:
            # left stiffener - top beams weld
            start_pnts = []
            start_pnts.append(
                base_pnt + AllplanGeo.Vector2D(self.left_angled_beam_start_pnt.X, self.left_angled_beam_start_pnt.Z))
            end_pnt = start_pnts[0] + AllplanGeo.Vector2D(200, 100)
            weld_symbol_data_list.append({
                "start_pnts": start_pnts,
                "end_pnt": end_pnt,
                "weld_symbol_settings_data": self.weld_symbol_data_left_angled_beam_left_girder
            })
            if self.top_bar:
                start_pnts = []
                start_pnts.append(base_pnt + AllplanGeo.Vector2D(self.top_beam_start_pnt.X, self.top_beam_start_pnt.Z))
                end_pnt = start_pnts[0] + AllplanGeo.Vector2D(200, 200)
                weld_symbol_data_list.append({
                    "start_pnts": start_pnts,
                    "end_pnt": end_pnt,
                    "weld_symbol_settings_data": self.weld_symbol_data_top_beam_left_girder
                })

            # left stiffener - bot beams weld
            start_pnts = []
            start_pnts.append(base_pnt + AllplanGeo.Vector2D(self.bot_beam_start_pnt.X, self.bot_beam_start_pnt.Z))
            end_pnt = start_pnts[0] + AllplanGeo.Vector2D(200, -100)
            weld_symbol_data_list.append({
                "start_pnts": start_pnts,
                "end_pnt": end_pnt,
                "weld_symbol_settings_data": self.weld_symbol_data_bot_beam_left_girder
            })

            # right stiffener - top beams weld
            start_pnts = []
            start_pnts.append(
                base_pnt + AllplanGeo.Vector2D(self.right_angled_beam_end_pnt.X, self.right_angled_beam_end_pnt.Z))
            end_pnt = start_pnts[0] + AllplanGeo.Vector2D(-200, 200)
            weld_symbol_data_list.append({
                "start_pnts": start_pnts,
                "end_pnt": end_pnt,
                "weld_symbol_settings_data": self.weld_symbol_data_right_angled_beam_right_girder
            })
            if self.top_bar:
                start_pnts = []
                start_pnts.append(base_pnt + AllplanGeo.Vector2D(self.top_beam_end_pnt.X, self.top_beam_end_pnt.Z))
                end_pnt = start_pnts[0] + AllplanGeo.Vector2D(200, 200)
                weld_symbol_data_list.append({
                    "start_pnts": start_pnts,
                    "end_pnt": end_pnt,
                    "weld_symbol_settings_data": self.weld_symbol_data_top_beam_right_girder
                })

            # right stiffener - bot beams weld
            start_pnts = []
            start_pnts.append(base_pnt + AllplanGeo.Vector2D(self.bot_beam_end_pnt.X, self.bot_beam_end_pnt.Z))
            end_pnt = start_pnts[0] + AllplanGeo.Vector2D(-200, -200)
            weld_symbol_data_list.append({
                "start_pnts": start_pnts,
                "end_pnt": end_pnt,
                "weld_symbol_settings_data": self.weld_symbol_data_bot_beam_right_girder
            })

        model_ele_list.extend(view_builder.create_welding_symbols(weld_symbol_data_list))

        pnt1 = AllplanGeo.Point3D(base_pnt + AllplanGeo.Vector2D(self.left_beam_stiffener_plate_data["width"] / 2.,
                                                                 - self.left_beam_stiffener_plate_data["height"] / 2.))
        pnt2 = pnt1 + AllplanGeo.Vector2D(-self.left_beam_stiffener_plate_data["width"] / 2. - 50,  (-self.left_beam_stiffener_plate_data["height"] / 2.0) -200)
        if self.left_outer_stiffener_plate:
            pnt2 = pnt2 + AllplanGeo.Vector2D(
                -self.left_beam_stiffener_plate_data["width"] - self.left_beam_web_thickness, 0)

        if self.show_dim_as_inches:
            txt = str(round(self.left_beam_stiffener_plate_data["width"] / 25.4, 3)) + "\" X " + str(
                round(self.left_beam_stiffener_plate_data["thickness"] / 25.4, 3)) + "\" " + self.left_stiffener_plate_add_text
        else:
            txt = str(round(self.left_beam_stiffener_plate_data["width"], 3)) + " X " + str(
                round(self.left_beam_stiffener_plate_data["thickness"], 3)) + " " + self.left_stiffener_plate_add_text
        left_stiffener_thickness_width_symbols = SpecialSizeSymbol(self.doc, pnt1, pnt2, txt)

        model_ele_list.extend(left_stiffener_thickness_width_symbols.create_element())

        if (self.right_beam_stiffener_plate_data["width"] != self.left_beam_stiffener_plate_data["width"]
            or self.right_beam_stiffener_plate_data["thickness"] != self.left_beam_stiffener_plate_data["thickness"]):
            pnt1 = AllplanGeo.Point3D(base_pnt + AllplanGeo.Vector2D(self.x_offset -
                                                                    self.right_beam_stiffener_plate_data["width"] / 2.,
                                                                    - self.right_beam_stiffener_plate_data["height"] / 2
                                                                    + self.z_offset))
            pnt2 = pnt1 + AllplanGeo.Vector2D(self.right_beam_stiffener_plate_data["width"] / 2. + 50, (-self.right_beam_stiffener_plate_data["height"] / 2.0) -200)
            if self.right_outer_stiffener_plate:
                pnt2 = pnt2 + AllplanGeo.Vector2D(
                    self.right_beam_stiffener_plate_data["width"] + self.left_beam_web_thickness, 0)

            if self.show_dim_as_inches:
                txt = str(round(self.right_beam_stiffener_plate_data["width"] / 25.4, 3)) + "\" X " + str(
                    round(self.right_beam_stiffener_plate_data["thickness"] / 25.4, 3)) + "\" " + self.right_stiffener_plate_add_text
            else:
                txt = str(round(self.right_beam_stiffener_plate_data["width"], 3)) + " X " + str(
                    round(self.right_beam_stiffener_plate_data["thickness"], 3)) + " " + self.right_stiffener_plate_add_text
            right_stiffener_thickness_width_symbols = SpecialSizeSymbol(self.doc, pnt1, pnt2, txt)

            model_ele_list.extend(right_stiffener_thickness_width_symbols.create_element())

        # Fascia girder

        point_one = AllplanGeo.Point2D(
            base_pnt
            + AllplanGeo.Point2D(
                0,
                0
            )
        )

        point_two = point_one + AllplanGeo.Point2D(
                0,
                400
            )
        txt = (
            self.left_beam_fascia_add_text
        )
        exterior_girder = SpecialSizeSymbol(
                self.doc, point_one, point_two, txt
            )
        model_ele_list.extend(exterior_girder.create_element())

        # Interior girder

        point_one = AllplanGeo.Point2D(
            base_pnt
            + AllplanGeo.Point2D(
                self.x_offset,
                self.z_offset
            )
        )

        point_two = point_one + AllplanGeo.Point2D(
                0,
                400
            )
        txt = (
            self.right_beam_interior_add_text
        )
        interior_girder = SpecialSizeSymbol(
                self.doc, point_one, point_two, txt
            )
        model_ele_list.extend(interior_girder.create_element())

        # Left angled bar
        move_vec = AllplanGeo.Vector3D(self.left_angled_beam_start_pnt, self.left_angled_beam_end_pnt)
        move_vec.Normalize(move_vec.GetLength()/2)
        pnt1 = self.left_angled_beam_start_pnt + move_vec

        point_one = AllplanGeo.Point2D(
            base_pnt
            + AllplanGeo.Vector2D(
                pnt1.X, pnt1.Z
        ))
        point_two = point_one + AllplanGeo.Vector2D(
                200, 200)

        txt = (
            self.section_name_left_angled_bar
        )
        left_angled_bar = SpecialSizeSymbol(
                self.doc, point_one, point_two, txt
            )
        model_ele_list.extend(left_angled_bar.create_element())

        # Right angled bar
        move_vec = AllplanGeo.Vector3D(self.right_angled_beam_start_pnt, self.right_angled_beam_end_pnt)
        move_vec.Normalize(move_vec.GetLength()/2)
        pnt1 = self.right_angled_beam_start_pnt + move_vec

        point_one = AllplanGeo.Point2D(
            base_pnt
            + AllplanGeo.Vector2D(
                pnt1.X, pnt1.Z
        ))
        point_two = point_one + AllplanGeo.Vector2D(
                -200, 200)

        txt = self.section_name_right_angled_bar
        right_angled_bar = SpecialSizeSymbol(
                self.doc, point_one, point_two, txt
            )
        model_ele_list.extend(right_angled_bar.create_element())

        # Bottom bar
        move_vec = AllplanGeo.Vector3D(self.bot_beam_start_pnt, self.bot_beam_end_pnt)
        move_vec.Normalize(move_vec.GetLength()*2/3)
        pnt1 = self.bot_beam_start_pnt + move_vec

        point_one = AllplanGeo.Point2D(
            base_pnt
            + AllplanGeo.Vector2D(
                pnt1.X, pnt1.Z
        ))
        point_two = point_one + AllplanGeo.Vector2D(
                100, -300)

        txt = (
            self.section_name_bot_bar
        )
        bottom_bar = SpecialSizeSymbol(
                self.doc, point_one, point_two, txt
            )
        model_ele_list.extend(bottom_bar.create_element())

        # Top beam
        if self.top_bar:
            move_vec = AllplanGeo.Vector3D(self.top_beam_start_pnt, self.top_beam_end_pnt)
            move_vec.Normalize(move_vec.GetLength()*2/3)
            pnt1 = self.top_beam_start_pnt + move_vec

            point_one = AllplanGeo.Point2D(
                base_pnt
                + AllplanGeo.Vector2D(
                    pnt1.X, pnt1.Z
            ))
            point_two = point_one + AllplanGeo.Vector2D(
                    100, 300)

            txt = self.section_name_top_bar
            channel_beam = SpecialSizeSymbol(
                    self.doc, point_one, point_two, txt
                )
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

        self.weight = self.weight * 2.2046 if self.weight_measurement == "Lb" else self.weight
        attr_list.append(AllplanBaseElements.AttributeDouble(721, self.weight)) # Weight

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

        pythonpart = PythonPart(str(self.__class__.__name__),
                                parameter_list=self.build_ele.get_params_list(),
                                hash_value=self.build_ele.get_hash(),
                                python_file=self.build_ele.pyp_file_name,
                                views=views,
                                attribute_list=attr_list)

        self.model_ele_list = pythonpart.create()

        return pythonpart

    def create_handles(self):
        handle_list = []
        rot_mat = AllplanGeo.Matrix3D()
        rot_mat.Rotation(AllplanGeo.Line3D(AllplanGeo.Point3D(), AllplanGeo.Point3D(0, 0, 1000)),
                         self.get_degree_angle(self.z_rotation))

        dir_vec = AllplanGeo.Vector3D(AllplanGeo.Point3D(0, 0, 0), AllplanGeo.Point3D(1, 0, 0))
        dir_vec = AllplanGeo.Transform(dir_vec, rot_mat)
        handle_list.append(
            HandleProperties("XHandleOffset",
                             AllplanGeo.Point3D(self.x_offset, 0, 0),
                             AllplanGeo.Point3D(0, 0, 0),
                             [("XHandleOffset", HandleDirection.vector_dir)],
                             HandleDirection.vector_dir,
                             True, 1.0, None, dir_vec))
        handle_list.append(
            HandleProperties("LeftBeamHeight",
                             AllplanGeo.Point3D(0, 0, -self.left_beam_height),
                             AllplanGeo.Point3D(0, 0, 0),
                             [("LeftBeamHeight", HandleDirection.z_dir)],
                             HandleDirection.z_dir,
                             True))

        handle_list.append(
            HandleProperties("LeftBeamFlangeThickness",
                             AllplanGeo.Point3D(0, 0, 0),
                             AllplanGeo.Point3D(0, 0, -self.left_beam_flange_thickness),
                             [("LeftBeamFlangeThickness", HandleDirection.z_dir)],
                             HandleDirection.z_dir,
                             False))
        handle_list.append(
            HandleProperties("ZHandleOffset",
                             AllplanGeo.Point3D(self.x_offset, 0, - self.left_beam_height + self.z_offset),
                             AllplanGeo.Point3D(self.x_offset, 0, - self.left_beam_height),
                             [("ZHandleOffset", HandleDirection.z_dir)],
                             HandleDirection.z_dir,
                             False))

        handle_list.append(
            HandleProperties("ZRotationAngle",
                             AllplanGeo.Point3D(
                                 self.left_beam_stiffener_plate_data["width"] + self.left_beam_web_thickness + 50, 0,
                                 0),
                             AllplanGeo.Point3D(0, 0, 0),
                             [("ZRotationAngle", HandleDirection.angle)],
                             HandleDirection.angle))

        if self.z_rotation:
            for handle in handle_list:
                handle.transform(rot_mat)

        return handle_list

    def __create_bar(self,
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
                     left_connector_plate,
                     right_connector_plate,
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
                     y_offset_start):

        # Fascia girder settings
        left_length_offset = left_bot_connector_plate_data_width - left_beam_stiffener_plate_data_width + left_beam_x_offset
        right_length_offset = right_bot_connector_plate_data_width - right_beam_stiffener_plate_data_width + right_beam_x_offset

        left_height_offset = left_beam_z_offset
        right_height_offset = right_beam_z_offset

        if not left_connector_plate:
            left_length_offset = 0
            left_height_offset = 0
        if not right_connector_plate:
            right_length_offset = 0
            right_height_offset = 0

        X = x_offset - (
                left_beam_web_thickness / 2. + right_beam_web_thickness / 2. + left_beam_stiffener_plate_data_width + right_beam_stiffener_plate_data_width + left_length_offset + right_length_offset) + bot_beam_end_entry_length + bot_beam_start_entry_length
        Y = 0
        if is_bottom_bar:
            Z = z_offset + (left_beam_height - right_beam_height) + (
                    beam_end_entry_height - beam_start_entry_height) + (right_height_offset - left_height_offset)
        else:
            Z = z_offset - (beam_end_entry_height - beam_start_entry_height) - (
                    right_height_offset - left_height_offset)

        end_vector = AllplanGeo.Vector3D(X, Y, Z)
        connector_beam = ConnectorBeam(data, end_vector, math.copysign(1, Z), multiplier,
                                       self.build_ele.IsRounded.value)

        X = left_beam_web_thickness / 2. + left_beam_stiffener_plate_data_width + left_length_offset - bot_beam_start_entry_length
        Y = -y_offset_start - data["xb"] * multiplier

        if is_bottom_bar:
            Z = -left_beam_height + left_beam_flange_thickness + beam_start_entry_height + left_height_offset
        else:
            Z = -left_beam_flange_thickness - beam_start_entry_height - left_height_offset

        start_point = AllplanGeo.Point3D(X, Y, Z)
        element = connector_beam.create_3D_model_element(com_prop, start_point)
        return start_point, end_vector, element

    def __calculate_beam_weight(self, length_mm, nominal_weight, is_inches):
        weight = 0.

        if is_inches:
            length = length_mm / 304.8
        else:
            length = length_mm / 1000

        weight  = nominal_weight * length

        if is_inches:
            weight = weight / 2.2046

        return weight

    def __get_max_conector_plate_thickness(self):
        return max(self.right_top_connector_plate_data["thickness"],
                   self.right_top_connector_plate_data["thickness"],
                   self.left_top_connector_plate_data["thickness"],
                   self.left_bot_connector_plate_data["thickness"])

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
                2: "imperial_W_type.csv"
            },
            1: {
                0: "metric_L_type.csv",
                1: "metric_C_type.csv",
                2: "metric_W_type.csv"
            }
        }
        return file_names_dict[value_type][detail_type]

    def __create_item_dict(self, keys, values):
        item_dict = []
        for i, value in enumerate(values):
            if i != 0:
                item_dict.append(value)

        return item_dict
