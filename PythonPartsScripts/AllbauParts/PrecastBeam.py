# Initial development – Allbau Software GmbH, http://www.allplan-tools.de
"""
Script for the creation of Precast Beam
"""
import webbrowser
from dataclasses import replace

from .part_version import *

import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_Reinforcement as AllplanReinf
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_Utility as AllplanUtil
from BuildingElementListService import BuildingElementListService

import StdReinfShapeBuilder.GeneralReinfShapeBuilder as GeneralShapeBuilder
import StdReinfShapeBuilder.LinearBarPlacementBuilder as LinearBarBuilder

import GeometryValidate as GeometryValidate

from StdReinfShapeBuilder.ConcreteCoverProperties import ConcreteCoverProperties
from StdReinfShapeBuilder.ReinforcementShapeProperties import ReinforcementShapeProperties
from StdReinfShapeBuilder.RotationAngles import RotationAngles

from HandleDirection import HandleDirection
from HandleProperties import HandleProperties
from PythonPart import View2D3D, PythonPart

from .PrecastBeam_LongRebar import LongRebarBuilder

from .Stirrup import Stirrup
from .StirrupPlacement import StirrupPlacement
from .StirrupPlacement import ZoneData
from .StirrupSettings import StirrupSettings
from .StirrupPlacementSettings import StirrupPlacementSettings
from .PrestressedStrandHelper import PrestressedStrandHelper
from .DapReinf import DapReinf

# Print some information
print('Load PrecastBeam.py')


# Method for checking the supported versions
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

# button presses
def on_control_event(build_ele, event_id, hmmm):
    print ("============================================")
    print ("on_control_event called, eventId: ", event_id)
    print ("============================================")


    APP_name = 'Beam'

    event_id = hmmm

    if event_id == 1000:
        print("event fired: ", event_id)
        webbrowser.open(beam_youtube)
        return True
    elif event_id == 2000:
        print("event fired: ", event_id)
        webbrowser.open('mailto:' + email_address + '?subject=' + email_subject + APP_name + ' ' + beam_version + '&body=' + email_body)
        return True
    else:
        print("unknown event id ", event_id)

    return False

# Method for element creation
def create_element(build_ele_list, build_ele_composite, doc):
    """
    Creation of element

    Args:
        build_ele_list:  the building elements
        doc:             input document

    Returns:
            tuple  with created elements, handles and (otional) reinforcement.
    """

    # Delete unused arguments
    del doc
    set_ui_values(build_ele_list, build_ele_composite)

    precastbeam = PrecastBeam(build_ele_list)

    return precastbeam.create()

def modify_element_property(build_ele_list, build_ele_composite, name, value, build_ele_index):
    """
    Modify property of element

    Args:
        build_ele_list:  the building element.
        name:            the name of the property.
        value:           new value for property.
        build_ele_index: index of the building element with the modified value

    Returns:
        True/False if palette refresh is necessary
    """
    build_ele = build_ele_list[build_ele_index]
    if name == "BeamLength":
        build_ele.LeftCutLength.value = build_ele.BeamLength.value
        build_ele.RightCutLength.value = build_ele.BeamLength.value
    if name == "DiameterLedge":
        build_ele.DiameterArea1Ledge.value = self.build_ele_ledge_stirrups.DiameterLedge.value
        build_ele.DiameterArea2Ledge.value = self.build_ele_ledge_stirrups.DiameterLedge.value
        build_ele.DiameterArea3Ledge.value = self.build_ele_ledge_stirrups.DiameterLedge.value
        build_ele.DiameterArea4Ledge.value = self.build_ele_ledge_stirrups.DiameterLedge.value
        build_ele.DiameterArea5Ledge.value = self.build_ele_ledge_stirrups.DiameterLedge.value
    if name == "DiameterStem":
        build_ele.DiameterArea1Stem.value = build_ele.DiameterStem.value
        build_ele.DiameterArea2Stem.value = build_ele.DiameterStem.value
        build_ele.DiameterArea3Stem.value = build_ele.DiameterStem.value
        build_ele.DiameterArea4Stem.value = build_ele.DiameterStem.value
        build_ele.DiameterArea5Stem.value = build_ele.DiameterStem.value
    return True


def move_handle(build_ele_list, build_ele_composite, handle_prop, input_pnt, doc):
    """
    Modify the element geometry by handles

    Args:
        build_ele_list:  the building element list
        handle_prop:     handle properties
        input_pnt:       input point
        doc:             input document
    """
    build_ele = build_ele_list[0]
    if handle_prop.handle_id == "BeamLength":
        build_ele.LeftCutLength.value = build_ele.BeamLength.value
        build_ele.RightCutLength.value = build_ele.BeamLength.value

    build_ele.change_property(handle_prop, input_pnt)
    return create_element(build_ele_list, build_ele_composite, doc)


def set_ui_values(build_ele_list, build_ele_composite):
    build_ele_stem        = build_ele_list[1]
    build_ele_ledge_stirrups = build_ele_list[2]
    build_ele_right_ledge = build_ele_list[3]
    build_ele_left_ledge  = build_ele_list[4]
    build_ele_dap_start   = build_ele_list[5]
    build_ele_dap_end     = build_ele_list[6]


    build_ele_stem.Picture1.value = 'PrecastBeam_LongRebar_Stem.png'
    build_ele_left_ledge.Picture1.value = 'PrecastBeam_LongRebar_LeftLedge.png'
    build_ele_right_ledge.Picture1.value = 'PrecastBeam_LongRebar_RightLedge.png'

    build_ele_stem.get_pages()[0]        = replace(build_ele_stem.get_pages()[0], text = 'Stem - Longitudinal Rebar')
    build_ele_left_ledge.get_pages()[0]  = replace(build_ele_left_ledge.get_pages()[0], text = 'Left ledge - Longitudinal Rebar')
    build_ele_right_ledge.get_pages()[0] = replace(build_ele_right_ledge.get_pages()[0], text = 'Right ledge - Longitudinal Rebar')


    if build_ele_list[0].WithSupportStart.value and build_ele_list[0].CreateSupportStartReinforcement.value: #Dap reinf - start
        build_ele_composite.sub_ele_visible[4] = 'True'
    else:
        build_ele_composite.sub_ele_visible[4] = 'False'

    if build_ele_list[0].WithSupportEnd.value and build_ele_list[0].CreateSupportEndReinforcement.value: #Dap reinf - end
        build_ele_composite.sub_ele_visible[5] = 'True'
    else:
        build_ele_composite.sub_ele_visible[5] = 'False'

    build_ele_dap_start.get_pages()[0]   = replace(build_ele_dap_start.get_pages()[0], text = 'Dap reinf - start')
    build_ele_dap_end.get_pages()[0]     = replace(build_ele_dap_end.get_pages()[0], text = 'Dap reinf - end')

    if not build_ele_list[0].UseDifferentDapReinfSettings.value:
        if build_ele_list[0].WithSupportStart.value and build_ele_list[0].CreateSupportStartReinforcement.value and build_ele_list[0].WithSupportEnd.value and build_ele_list[0].CreateSupportEndReinforcement.value:
            build_ele_dap_start.get_pages()[0]   = replace(build_ele_dap_start.get_pages()[0], text = 'Dap reinf - both')
            build_ele_composite.sub_ele_visible[4] = 'True' #Dap reinf - start
            build_ele_composite.sub_ele_visible[5] = 'False' #Dap reinf - end


    #Page - Left ledge - Longitudinal Rebar
    if build_ele_list[0].LeftCutCheckbox.value:
        build_ele_composite.sub_ele_visible[3] = 'True'
    else:
        build_ele_composite.sub_ele_visible[3] = 'False'

    #Page - Right ledge - Longitudinal Rebar
    if build_ele_list[0].RightCutCheckbox.value:
        build_ele_composite.sub_ele_visible[2] = 'True'
    else:
        build_ele_composite.sub_ele_visible[2] = 'False'

    # Page - Ledge Stirrups
    if build_ele_list[0].RightCutCheckbox.value or build_ele_list[0].LeftCutCheckbox.value:
        build_ele_composite.sub_ele_visible[1] = 'True'
    else:
        build_ele_composite.sub_ele_visible[1] = 'False'


class PrecastBeam:
    """
    Definition of class PrecastBeam
    """
    def __init__(self, build_ele_list):
        """
        Initialisation of class PrecastBeam

        Args:
            build_ele_list:  the building element list
        """
        self.model_ele_list      = []
        self.reinf_ele_list      = []
        self.handle_list         = []
        self.library_ele_list    = []
        self.build_ele_list      = build_ele_list


        build_ele                       = build_ele_list[0]
        self.build_ele                  = build_ele
        self.build_ele_stem             = build_ele_list[1]
        self.build_ele_ledge_stirrups   = build_ele_list[2]
        self.build_ele_right_ledge      = build_ele_list[3]
        self.build_ele_left_ledge       = build_ele_list[4]
        self.build_ele_dap_start        = build_ele_list[5]
        self.build_ele_dap_end          = build_ele_list[6]

        self.IsPP                = build_ele.isPP.value
        self.isReinforcementOff  = build_ele.isReinforcementOff.value

        #default values for long rebar
        if self.build_ele_stem.IsDefault.value == True:
            LoadDefaultsStem(self.build_ele_stem)

        if self.build_ele_left_ledge.IsDefault.value == True:
            LoadDefaultsLedge(self.build_ele_left_ledge)

        if self.build_ele_right_ledge.IsDefault.value == True:
            LoadDefaultsLedge(self.build_ele_right_ledge)

        # style_props
        self.com_prop = AllplanBaseElements.CommonProperties()
        if build_ele.UseGlobalProperties.value == 1:
            self.com_prop.GetGlobalProperties()
        else:
            self.com_prop.Color             = build_ele.Color.value
            self.com_prop.ColorByLayer      = build_ele.ColorByLayer.value
            self.com_prop.Pen               = build_ele.Pen.value
            self.com_prop.PenByLayer        = build_ele.PenByLayer.value
            self.com_prop.Stroke            = build_ele.Stroke.value
            self.com_prop.StrokeByLayer     = build_ele.StrokeByLayer.value
            self.com_prop.Layer             = build_ele.Layer.value
            self.com_prop.use_global_props  = build_ele.UseGlobalProperties.value

        # Body Fields
        self.length              = build_ele.BeamLength.value
        self.width               = build_ele.BeamWidth.value
        self.height              = build_ele.BeamHeight.value


        self.left_outcut_checkbox     = build_ele.LeftCutCheckbox.value
        self.left_outcut_length       = build_ele.LeftCutLength.value
        self.left_outcut_width        = build_ele.LeftCutWidth.value
        self.left_outcut_height       = build_ele.LeftCutHeight.value
        self.left_outcut_offset       = build_ele.LeftCutOffset.value
        self.left_outcut_bottom_level = build_ele.LeftCutBottomLevel.value
        if not self.left_outcut_checkbox:
            self.left_outcut_width = 0
            self.left_outcut_length = 0
            self.left_outcut_offset = 0
            self.left_outcut_bottom_level = 0

        self.right_outcut_checkbox     = build_ele.RightCutCheckbox.value
        self.right_outcut_length       = build_ele.RightCutLength.value
        self.right_outcut_width        = build_ele.RightCutWidth.value
        self.right_outcut_height       = build_ele.RightCutHeight.value
        self.right_outcut_offset       = build_ele.RightCutOffset.value
        self.right_outcut_bottom_level = build_ele.RightCutBottomLevel.value
        if not self.right_outcut_checkbox:
            self.right_outcut_width = 0
            self.right_outcut_length = 0
            self.right_outcut_offset = 0
            self.right_outcut_bottom_level = 0

        self.two_stirrups_connection_type = self.build_ele_ledge_stirrups.TwoStirrupsConnectionType.value
        self.offset_by_length_ledge       = self.build_ele_ledge_stirrups.OffsetByLengthLedge.value

        #assign the additional geometrie parameter-support - start - end
        self.withsupportstart                   = build_ele.WithSupportStart.value
        self.create_support_reinforcement_start = build_ele.CreateSupportStartReinforcement.value
        self.support_start_length               = build_ele.Support_Start_Length.value
        self.support_start_height               = build_ele.Support_Start_Height.value

        self.withsupportend                     = build_ele.WithSupportEnd.value
        self.create_support_reinforcement_end   = build_ele.CreateSupportEndReinforcement.value
        self.support_end_length                 = build_ele.Support_End_Length.value
        self.support_end_height                 = build_ele.Support_End_Height.value


        # Reinforcement Fields
        self.reinf_longtitudal_list = []
        self.reinf_stirrup_list = []

        # Fixtures Fields
        self.fixture_placement_method = build_ele.FixturePlacementMethod.value
        self.fixtures_placement_points = build_ele.FixturesPlacementPoints.value
        self.fixture = build_ele.PointFixture.value
        self.fixture2 = build_ele.PointFixture2.value
        self.distance_from_the_end = build_ele.DistanceFromTheEnd.value
        self.fixture_offset_Z = build_ele.FixtureOffsetZ.value
        self.fixture_min_distance_to_edge = build_ele.FixtureMinDistanceToEdge.value
        self.fixture_min_distance_between = build_ele.FixtureMinDistanceBetween.value

        # Stirrups placement settings
        self.zones_data = self.create_zones_data()
        concrete_cover_ledge = []
        if self.build_ele_ledge_stirrups.UseDifferentCoverLedge.value:
            for i in range(5):
                concrete_cover_left_ledge = getattr(self.build_ele_ledge_stirrups, "ConcreteCoverLeftLedge"+ str(i + 1)).value
                concrete_cover_right_ledge = getattr(self.build_ele_ledge_stirrups, "ConcreteCoverRightLedge"+ str(i + 1)).value
                concrete_cover_top_ledge = getattr(self.build_ele_ledge_stirrups, "ConcreteCoverTopLedge"+ str(i + 1)).value
                concrete_cover_bottom_ledge = getattr(self.build_ele_ledge_stirrups, "ConcreteCoverBottomLedge"+ str(i + 1)).value

                concrete_cover_ledge.append([concrete_cover_left_ledge, concrete_cover_right_ledge, concrete_cover_top_ledge, concrete_cover_bottom_ledge])
        else:
            for i in range(5):
                concrete_cover_ledge.append([self.build_ele_ledge_stirrups.ConcreteCoverLeftLedge.value, self.build_ele_ledge_stirrups.ConcreteCoverRightLedge.value,
                                       self.build_ele_ledge_stirrups.ConcreteCoverTopLedge.value, self.build_ele_ledge_stirrups.ConcreteCoverBottomLedge.value])


        height = self.left_outcut_height if self.left_outcut_height < self.right_outcut_height else self.right_outcut_height
        height = height if height != 0 else self.height
        width = self.width

        add_concrete_cover_start_ledge = min(self.left_outcut_offset, self.right_outcut_offset)
        add_concrete_cover_end_ledge = self.length - max(self.left_outcut_offset + self.left_outcut_length, self.right_outcut_offset + self.right_outcut_length)

        self.ledge_placement_settings = StirrupPlacementSettings(build_ele.BeamWidth.value, build_ele.BeamWidth.value, height, build_ele.BeamLength.value,
                                                                    concrete_cover_ledge,
                                                                    self.build_ele_ledge_stirrups.ConcreteGradeLedge.value,
                                                                    self.build_ele_ledge_stirrups.BendingRollerLedge.value, self.build_ele_ledge_stirrups.SteelGradeLedge.value,
                                                                    self.build_ele_ledge_stirrups.StirrupTypeLedge.value, self.build_ele_ledge_stirrups.HookLengthLedge.value,
                                                                    0, self.two_stirrups_connection_type)
        self.ledge_placement_settings.set_area_fields_from_to_by_dist(self.build_ele_ledge_stirrups.LedgePlaceArea1.value, self.build_ele_ledge_stirrups.SpacingArea1Ledge.value, self.build_ele_ledge_stirrups.LengthArea1Ledge.value, self.build_ele_ledge_stirrups.DiameterArea1Ledge.value,
                                                                      self.build_ele_ledge_stirrups.LedgePlaceArea2.value, self.build_ele_ledge_stirrups.SpacingArea2Ledge.value, self.build_ele_ledge_stirrups.LengthArea2Ledge.value, self.build_ele_ledge_stirrups.DiameterArea2Ledge.value,
                                                                      self.build_ele_ledge_stirrups.LedgePlaceArea3.value, self.build_ele_ledge_stirrups.SpacingArea3Ledge.value, self.build_ele_ledge_stirrups.DiameterArea3Ledge.value,
                                                                      self.build_ele_ledge_stirrups.SameAsLeftEndLedge.value,
                                                                      self.build_ele_ledge_stirrups.LedgePlaceArea4.value, self.build_ele_ledge_stirrups.SpacingArea4Ledge.value, self.build_ele_ledge_stirrups.LengthArea4Ledge.value, self.build_ele_ledge_stirrups.DiameterArea4Ledge.value,
                                                                      self.build_ele_ledge_stirrups.ConcreteCoverStartLedge.value, self.build_ele_ledge_stirrups.ConcreteCoverEndLedge.value, add_concrete_cover_start_ledge, add_concrete_cover_end_ledge,
                                                                      self.build_ele_ledge_stirrups.LedgePlaceArea5.value, self.build_ele_ledge_stirrups.SpacingArea5Ledge.value, self.build_ele_ledge_stirrups.LengthArea5Ledge.value, self.build_ele_ledge_stirrups.DiameterArea5Ledge.value)


        height = self.height
        width = self.width - self.left_outcut_width - self.right_outcut_width

        concrete_cover_stem = []
        for i in range(5):
            concrete_cover_stem.append([build_ele.ConcreteCoverLeftStem.value, build_ele.ConcreteCoverRightStem.value,
                                        build_ele.ConcreteCoverTopStem.value, build_ele.ConcreteCoverBottomStem.value])

        start_offset = self.support_start_length if self.withsupportstart else 0
        end_offset = self.support_end_length if self.withsupportend else 0
        self.stem_placement_settings = StirrupPlacementSettings(build_ele.BeamWidth.value, width, height, build_ele.BeamLength.value,
                                                                concrete_cover_stem,
                                                                build_ele.ConcreteGradeStem.value,
                                                                build_ele.BendingRollerStem.value, build_ele.SteelGradeStem.value,
                                                                build_ele.StirrupTypeStem.value, build_ele.HookLengthStem.value,
                                                                self.left_outcut_width, 0)
        self.stem_placement_settings.set_area_fields_from_to_by_dist(build_ele.StemPlaceArea1.value, build_ele.SpacingArea1Stem.value, build_ele.LengthArea1Stem.value, build_ele.DiameterArea1Stem.value,
                                                                     build_ele.StemPlaceArea2.value, build_ele.SpacingArea2Stem.value, build_ele.LengthArea2Stem.value, build_ele.DiameterArea2Stem.value,
                                                                     build_ele.StemPlaceArea3.value, build_ele.SpacingArea3Stem.value, build_ele.DiameterArea3Stem.value,
                                                                     build_ele.SameAsLeftEndStem.value,
                                                                     build_ele.StemPlaceArea4.value, build_ele.SpacingArea4Stem.value, build_ele.LengthArea4Stem.value, build_ele.DiameterArea4Stem.value,
                                                                     build_ele.ConcreteCoverStartStem.value, build_ele.ConcreteCoverEndStem.value, start_offset, end_offset,
                                                                     build_ele.StemPlaceArea5.value, build_ele.SpacingArea5Stem.value, build_ele.LengthArea5Stem.value, build_ele.DiameterArea5Stem.value)

        # Strand Pattern Fields
        self.str_spacing_x = build_ele.GridSpacingAlongX.value
        self.str_spacing_y = build_ele.GridSpacingAlongY.value

        self.concrete_cover_start_strand_pattern = build_ele.ConcreteCoverStartStrandPattern.value
        self.concrete_cover_end_strand_pattern   = build_ele.ConcreteCoverEndStrandPattern.value



        self.strand_pattern_data = []
        for i in range(build_ele.StrandRowsCount.value):
            self.strand_pattern_data.append({
                     "row"                 : getattr(build_ele, "StrandRow" + str(i + 1)).value,
                     "columns"             : getattr(build_ele, "StrandColumns" + str(i + 1)).value,
                     "reinfbardiameter"    : getattr(build_ele, "StrandSize" + str(i + 1)).value,
                     "reinfsteelgrade"     : build_ele.StrandSteelGrade.value,
                     "reinfconcretegrade"  : build_ele.StrandConcreteGrade.value,
                     "reinfconcretecover"  : 0,
                     "rebaroffset"         : 0,
                     "rebarlengthtype"     : 'Full Length',
                     "rebarlocation"       : 'BottomLeft',
                     "rebarl"              : 0,
                     "rebarc"              : 0,
                     "rebard"              : 0})

        # Additional crutch for text document with all the values being rewrited if nothing else is changed
        build_ele.HiddenValue.value += 1


    def create(self):
        """
        Create the elements

        Args:

        Returns:
            tuple  with created elements and handles.
        """
        AllplanBaseElements.CloseElementPreview()

        self.model_ele_list.extend(self.create_geometry())

        self.handle_list.extend(self.create_handles())


        if(not self.isReinforcementOff):
            self.reinf_ele_list.extend(self.create_reinf_long(self.build_ele_stem, self.height, self.length, self.left_outcut_width, self.right_outcut_width, 0, 0, True))
            if self.left_outcut_checkbox:
                self.reinf_ele_list.extend(self.create_reinf_long(self.build_ele_left_ledge, self.left_outcut_height, self.left_outcut_length, 0, self.width - self.left_outcut_width, self.left_outcut_offset, self.left_outcut_bottom_level))
            if self.right_outcut_checkbox:
                self.reinf_ele_list.extend(self.create_reinf_long(self.build_ele_right_ledge, self.right_outcut_height, self.right_outcut_length, self.width - self.right_outcut_width, 0, self.right_outcut_offset, self.right_outcut_bottom_level))


            self.reinf_ele_list.extend(self.create_strand_reinf())
            self.reinf_ele_list.extend(self.create_stirrups())

            self.create_fixtures()

            self.reinf_ele_list.extend(self.create_reinforcement_head_start_end())

        if self.IsPP:
            self.create_python_part()
        else:
            self.model_ele_list.extend(self.reinf_ele_list)
            self.model_ele_list.extend(self.library_ele_list)

        return (self.model_ele_list, self.handle_list)

    def create_geometry(self):
        """
        Create geometry of precast beam

        Args:

        Returns:
            geometry
        """
        geometry = []

        x1 = self.width / 2.

        point1 = AllplanGeo.Point3D(-x1 + self.left_outcut_width, 0, 0)
        point2 = AllplanGeo.Point3D(x1 - self.right_outcut_width, self.length, self.height)

        beam = AllplanGeo.Polyhedron3D.CreateCuboid(point1, point2)

        #left outcut
        if self.left_outcut_checkbox:
            if(self.left_outcut_width != 0 and self.left_outcut_length != 0 and self.left_outcut_height != 0 ):
                point1 = AllplanGeo.Point3D(-x1, self.left_outcut_offset, self.left_outcut_bottom_level)
                point2 = AllplanGeo.Point3D(-x1 + self.left_outcut_width, self.left_outcut_offset + self.left_outcut_length, self.left_outcut_bottom_level + self.left_outcut_height)

                left_outcut = AllplanGeo.Polyhedron3D.CreateCuboid(point1, point2)

                err, result = AllplanGeo.MakeUnion(beam, left_outcut)
                if GeometryValidate.polyhedron(err) and result.IsValid():
                    beam = result


        #right outcut
        if self.right_outcut_checkbox:
            if(self.right_outcut_width != 0 and self.right_outcut_length != 0 and self.right_outcut_height != 0 ):
                point1 = AllplanGeo.Point3D(x1 - self.right_outcut_width, self.right_outcut_offset, self.right_outcut_bottom_level)
                point2 = AllplanGeo.Point3D(x1, self.right_outcut_offset + self.right_outcut_length, self.right_outcut_bottom_level + self.right_outcut_height)

                right_outcut = AllplanGeo.Polyhedron3D.CreateCuboid(point1, point2)

                err, result = AllplanGeo.MakeUnion(beam, right_outcut)
                if GeometryValidate.polyhedron(err) and result.IsValid():
                    beam = result


        #support
        if self.withsupportstart:
            point1s = AllplanGeo.Point3D(-x1 + self.left_outcut_width, 0, 0)
            point2s = AllplanGeo.Point3D(x1 - self.right_outcut_width, self.support_start_length, self.support_start_height)
            polyhedronsupportstart = AllplanGeo.Polyhedron3D.CreateCuboid(point1s, point2s)

            err, beam = AllplanGeo.MakeSubtraction(beam, polyhedronsupportstart)

        if self.withsupportend:
            point1e = AllplanGeo.Point3D(-x1 + self.left_outcut_width, 0, 0)
            point2e = AllplanGeo.Point3D(x1 - self.right_outcut_width, self.support_end_length, self.support_end_height)
            polyhedronsupportend = AllplanGeo.Polyhedron3D.CreateCuboid(point1e, point2e)
            polyhedronsupportend = AllplanGeo.Move(polyhedronsupportend, AllplanGeo.Vector3D(0, self.length - self. support_end_length, 0))

            err, beam = AllplanGeo.MakeSubtraction(beam, polyhedronsupportend)

        self.polyhedron = beam
        geometry.append(AllplanBasisElements.ModelElement3D(self.com_prop, beam))

        return geometry

    def create_reinf_long(self, build_ele, height, length, x_offset_for_left, x_offset_for_right, y_additional_offset, z_offset, check_support = False):
        """
        Create the longtitudinal reinfocements

        Args:

        Returns:
            longtitudinal reinfocements
        """
        reinforcements = []
        # Longitudinal Rebar Fields
        long_rebar_data = self.create_long_rebar_data(build_ele)

        for data in long_rebar_data:
            builder = LongRebarBuilder(data, self.width, height, length, x_offset_for_left, x_offset_for_right, y_additional_offset, z_offset)
            if check_support:
                builder.set_support_parameters(self.withsupportstart, self.support_start_height, self.support_start_length, self.withsupportend, self.support_end_height, self.support_end_length)
            print(builder)
            long_rebars = builder.create_longitudinal_bar_placement()
            reinforcements.extend(long_rebars)

        return reinforcements

    def create_strand_reinf(self):
        """
        Create the prestressed strand reinfocements

        Args:

        Returns:
            prestressed strand reinfocements
        """
        reinforcements = []
        try:
            helper = PrestressedStrandHelper(self.str_spacing_x, self.str_spacing_y)
        except Exception:
            return reinforcements

        for data in self.strand_pattern_data:
            row = data["row"]
            str_columns = data["columns"]

            columns = helper.parse_columns(str_columns)
            for column in columns:
                (x, y) = helper.get_x_y_location(row, column)
                if x == None or y == None:
                    continue
                if x > self.width or y > self.height: #if bar is not in beam geometry
                    continue

                y_offset = 0
                length = self.length
                #check ledges
                if x < self.left_outcut_width:
                    if y < self.left_outcut_bottom_level or y > self.left_outcut_bottom_level + self.left_outcut_height:
                        continue
                    y_offset = self.left_outcut_offset
                    length = self.left_outcut_length

                if x > self.width - self.right_outcut_width:
                    if y < self.right_outcut_bottom_level or y > self.right_outcut_bottom_level + self.right_outcut_height:
                        continue
                    y_offset = self.right_outcut_offset
                    length = self.right_outcut_length

                #check support
                if x >= self.left_outcut_width and x <= self.width - self.right_outcut_width:
                    if self.withsupportstart and y < self.support_start_height:
                        length -= self.support_start_length
                        y_offset += self.support_start_length
                    if self.withsupportend and y < self.support_end_height:
                        length -= self.support_end_length

                length -= self.concrete_cover_start_strand_pattern + self.concrete_cover_end_strand_pattern
                data["rebarx"] = x
                data["rebary"] = y
                builder = LongRebarBuilder(data, self.width, self.height, length, 0, 0, y_offset + self.concrete_cover_start_strand_pattern, 0)
                print(builder)
                long_rebars = builder.create_longitudinal_bar_placement()

                reinforcements.extend(long_rebars)

        return reinforcements

    def create_stirrups(self):
        """
        Create the stirrups

        Args:

        Returns:
            stirrups
        """
        stirrups = []
        element = StirrupPlacement()
        if self.left_outcut_checkbox or self.right_outcut_checkbox:
            stirrups.extend(element.create_reinforcement_from_to_by_dist(self.ledge_placement_settings, self.zones_data))
        stirrups.extend(element.create_reinforcement_from_to_by_dist(self.stem_placement_settings, [ZoneData(self.length, self.left_outcut_width, self.width - self.left_outcut_width - self.right_outcut_width, self.height, 0)]))

        return stirrups

    def create_fixtures(self):
        if self.fixture_placement_method == 0:
            points = self.fixtures_placement_points
            for i in range(len(points)):
                self.library_ele_list.append(self.create_library_element(points[i], self.fixture))

        else:
            _,_,_,gravity_point = AllplanGeo.CalcMass(self.polyhedron)

            y_offset = (self.length - 2*self.distance_from_the_end) / 2

            x = gravity_point.X
            y1 = gravity_point.Y + y_offset
            y2 = gravity_point.Y - y_offset
            z = self.height + self.fixture_offset_Z
            if y1 > self.length - self.fixture_min_distance_to_edge: #if distance from fixture to edge greater than minimum value
                y1 = self.length - self.fixture_min_distance_to_edge
                y2 = max(y1 - 2*y_offset, self.fixture_min_distance_to_edge)
            if y2 < self.fixture_min_distance_to_edge: #if distance from fixture to edge greater than minimum value
                y2 = self.fixture_min_distance_to_edge
                y1 = min(y2 + 2*y_offset, self.length - self.fixture_min_distance_to_edge)

            if y1 - y2 < self.fixture_min_distance_between: #if distance between two fixtures greater than minimum value
                AllplanUtil.ShowMessageBox("Error in placement of fixtures", AllplanUtil.MB_OK)
                return

            point1 = [x, y1, z]
            point2 = [x, y2, z]
            self.library_ele_list.append(self.create_library_element(point1, self.fixture))
            self.library_ele_list.append(self.create_library_element(point2, self.fixture2))

        return

    def create_library_element(self, point, fixture):
        placement_mat = AllplanGeo.Matrix3D()
        placement_mat.SetTranslation(AllplanGeo.Vector3D(point[0], point[1], point[2]))

        lib_ele_prop = AllplanBasisElements.LibraryElementProperties(fixture.GetPath(), fixture.GetGroup(), fixture.GetElement(),
                                                                        AllplanBasisElements.LibraryElementType.eFixture, placement_mat)

        return AllplanBasisElements.LibraryElement(lib_ele_prop)

    def create_handles(self):
        """
        Handles creation method

        Args:

        Returns:
            Handles list
        """
        handle_list = []
        # Handle for Height
        handle_list.append(
            HandleProperties("BeamHeight",
                                AllplanGeo.Point3D(0, 0, self.height),
                                AllplanGeo.Point3D(0, 0, 0),
                                [("BeamHeight", HandleDirection.z_dir)],
                                HandleDirection.z_dir,
                                True))

        # Handle for Length
        handle_list.append(
            HandleProperties("BeamLength",
                                AllplanGeo.Point3D(0, self.length, 0),
                                AllplanGeo.Point3D(0, 0, 0),
                                [("BeamLength", HandleDirection.y_dir)],
                                HandleDirection.y_dir,
                                True))

        # Handle for Width
        handle_list.append(
            HandleProperties("BeamWidth",
                             AllplanGeo.Point3D(self.width / 2, 0, 0),
                             AllplanGeo.Point3D(-self.width / 2, 0, 0),
                             [("BeamWidth", HandleDirection.x_dir)],
                             HandleDirection.x_dir,
                             True))

        return handle_list

    def create_python_part(self):
        """
        PythonPart with attributes creation method

        Args:

        Returns:
            Model elements list
        """

        views = [View2D3D(self.model_ele_list)]

        pythonpart = PythonPart(str(self.__class__.__name__),
                                parameter_list=BuildingElementListService.get_params_list(self.build_ele_list),
                                hash_value=BuildingElementListService.get_hash(self.build_ele_list),
                                python_file=self.build_ele.pyp_file_name,
                                views=views,
                                reinforcement=self.reinf_ele_list,
                                library_elements=self.library_ele_list)

        self.model_ele_list = pythonpart.create()

        return pythonpart

    def create_long_rebar_data(self, build_ele):
        # Longitudinal Rebar Fields
        long_rebar_data = []
        for i in range(build_ele.RebarsCount.value):
            long_rebar_data.append({
                     "reinfbardiameter"    : getattr(build_ele, "LongRebarSize" + str(i + 1)).value,
                     "reinfsteelgrade"     : AllplanReinf.ReinforcementSettings.GetSteelGrade(),
                     "reinfconcretegrade"  : getattr(build_ele, "LongRebarConcreteGrade" + str(i + 1)).value,
                     "reinfconcretecover"  : 0,
                     "rebaroffset"         : build_ele.RebarMinOffset.value,
                     "rebarx"              : getattr(build_ele, "LongRebarX" + str(i + 1)).value,
                     "rebary"              : getattr(build_ele, "LongRebarY" + str(i + 1)).value,
                     "rebarlengthtype"     : getattr(build_ele, "LongRebarLengthTypeComboBox" + str(i + 1)).value,
                     "rebarlocation"       : getattr(build_ele, "LongRebarLocationComboBox" + str(i + 1)).value,
                     "rebarl"              : getattr(build_ele, "LongRebarL" + str(i + 1)).value,
                     "rebarc"              : getattr(build_ele, "LongRebarC" + str(i + 1)).value,
                     "rebard"              : getattr(build_ele, "LongRebarD" + str(i + 1)).value})
        return long_rebar_data

    def create_zones_data(self):
        zones = []

        offset_by_length = self.offset_by_length_ledge

        left_height = self.left_outcut_height
        right_height = self.right_outcut_height
        left_bottom = self.left_outcut_bottom_level
        right_bottom = self.right_outcut_bottom_level

        central_zone_left_offset = central_zone_right_offset = 0
        central_zone_left_width = self.width
        central_zone_right_width = 0

        if self.left_outcut_height != self.right_outcut_height or self.left_outcut_bottom_level != self.right_outcut_bottom_level:
            central_zone_left_width = self.width - self.right_outcut_width

            central_zone_right_offset = self.left_outcut_width
            central_zone_right_width = self.width - self.left_outcut_width

        left = [self.left_outcut_offset, self.left_outcut_length, self.length - self.left_outcut_offset - self.left_outcut_length]
        right = [self.right_outcut_offset, self.right_outcut_length, self.length - self.right_outcut_offset - self.right_outcut_length]
        if left[0] + left[1] <= right[0]: #left starts first, don't intersect
            zones.append(ZoneData(left[0], 0, 0, 0, 0))
            zones.append(ZoneData(left[1], 0, self.width - self.right_outcut_width, left_height, left_bottom))
            zones.append(ZoneData(right[0] - left[0] - left[1], 0, 0, 0, 0))
            zones.append(ZoneData(right[1], self.left_outcut_width, self.width - self.left_outcut_width, right_height, right_bottom))
            zones.append(ZoneData(right[2], 0, 0, 0, 0))
        elif right[0] + right[1] <= left[0]: #right starts first, don't intersect
            zones.append(ZoneData(right[0], 0, 0, 0, 0))
            zones.append(ZoneData(right[1], self.left_outcut_width, self.width - self.left_outcut_width, right_height, right_bottom))
            zones.append(ZoneData(left[0] - right[0] - right[1], 0, 0, 0, 0))
            zones.append(ZoneData(left[1], 0, self.width - self.right_outcut_width, left_height, left_bottom))
            zones.append(ZoneData(left[2], 0, 0, 0, 0))
        elif left[0] <= right[0] and left[2] >= right[2]: #left starts first, intersect
            zones.append(ZoneData(left[0], 0, 0, 0, 0))
            zones.append(ZoneData(right[0] - left[0], 0, self.width - self.right_outcut_width, left_height, left_bottom))
            zones.append(ZoneData(left[1] - (right[0] - left[0]), central_zone_left_offset, central_zone_left_width, left_height, left_bottom, central_zone_right_offset, central_zone_right_width, right_height, right_bottom, offset_by_length))
            zones.append(ZoneData(left[2] - right[2], self.left_outcut_width, self.width - self.left_outcut_width, right_height, right_bottom))
            zones.append(ZoneData(right[2], 0, 0, 0, 0))
        elif left[0] >= right[0] and left[2] <= right[2]: #right starts first, intersect
            zones.append(ZoneData(right[0], 0, 0, 0, 0))
            zones.append(ZoneData(left[0] - right[0], self.left_outcut_width, self.width - self.left_outcut_width, right_height, right_bottom))
            zones.append(ZoneData(right[1] - (left[0] - right[0]), central_zone_left_offset, central_zone_left_width, left_height, left_bottom, central_zone_right_offset, central_zone_right_width, right_height, right_bottom, offset_by_length))
            zones.append(ZoneData(right[2] - left[2], 0, self.width - self.right_outcut_width, left_height, left_bottom))
            zones.append(ZoneData(left[2], 0, 0, 0, 0))
        elif left[0] <= right[0] and left[2] <= right[2]: #left starts first, left contains right
            zones.append(ZoneData(left[0], 0, 0, 0, 0))
            zones.append(ZoneData(right[0] - left[0], 0, self.width - self.right_outcut_width, left_height, left_bottom))
            zones.append(ZoneData(right[1], central_zone_left_offset, central_zone_left_width, left_height, left_bottom, central_zone_right_offset, central_zone_right_width, right_height, right_bottom, offset_by_length))
            zones.append(ZoneData(right[2] - left[2], 0, self.width - self.right_outcut_width, left_height, left_bottom))
            zones.append(ZoneData(left[2], 0, 0, 0, 0))
        else: #right starts first, right contains left
            zones.append(ZoneData(right[0], 0, 0, 0, 0))
            zones.append(ZoneData(left[0] - right[0], self.left_outcut_width, self.width - self.left_outcut_width, right_height, right_bottom))
            zones.append(ZoneData(left[1], central_zone_left_offset, central_zone_left_width, left_height, left_bottom, central_zone_right_offset, central_zone_right_width, right_height, right_bottom, offset_by_length))
            zones.append(ZoneData(left[2] - right[2], self.left_outcut_width, self.width - self.left_outcut_width, right_height, right_bottom))
            zones.append(ZoneData(right[2], 0, 0, 0, 0))
        return zones

    def create_reinforcement_head_start_end(self):
        reinf_ele_list = []


        start_matrix = AllplanGeo.Matrix3D()
        build_ele_dap_start = self.build_ele_dap_start
        dap_reinf_element_start = DapReinf(build_ele_dap_start, self.support_start_height, self.support_start_length,
                                           self.width, self.height, self.left_outcut_width, self.right_outcut_width,
                                           self.build_ele.BendingRollerStem.value, self.build_ele.SteelGradeStem.value,
                                           start_matrix)
        if self.withsupportstart and self.create_support_reinforcement_start:
            reinf_ele_list.extend(dap_reinf_element_start.create_reinforcement())


        end_matrix = RotationAngles(0, 0, 180).get_rotation_matrix()
        end_matrix.SetTranslation(AllplanGeo.Vector3D(0, self.length, 0))
        build_ele_dap_end = self.build_ele_dap_end if self.build_ele.UseDifferentDapReinfSettings.value or not self.withsupportstart else self.build_ele_dap_start
        dap_reinf_element_end = DapReinf(build_ele_dap_end, self.support_end_height, self.support_end_length,
                                           self.width, self.height, self.right_outcut_width, self.left_outcut_width,
                                           self.build_ele.BendingRollerStem.value, self.build_ele.SteelGradeStem.value,
                                           end_matrix, True)
        if self.withsupportend and self.create_support_reinforcement_end:
            reinf_ele_list.extend(dap_reinf_element_end.create_reinforcement())

        return reinf_ele_list


def LoadDefaultsStem(build_ele):
    build_ele.LongRebarX1.value = 38.1
    build_ele.LongRebarY1.value = 63.5
    build_ele.LongRebarLocationComboBox1.value = "TopLeft and TopRight"
    build_ele.LongRebarSize1.value = 6.0

    build_ele.LongRebarX2.value = 38.1
    build_ele.LongRebarY2.value = 76.2
    build_ele.LongRebarLocationComboBox2.value = "BottomLeft and BottomRight"
    build_ele.LongRebarSize2.value = 6.0

    build_ele.LongRebarX3.value = 38.1
    build_ele.LongRebarY3.value = 101.6
    build_ele.LongRebarLocationComboBox3.value = "TopLeft and TopRight"
    build_ele.LongRebarSize3.value = 6.0

    build_ele.LongRebarX4.value = 38.1
    build_ele.LongRebarY4.value = 127.0
    build_ele.LongRebarLocationComboBox4.value = "TopLeft and TopRight"
    build_ele.LongRebarSize4.value = 6.0

    build_ele.LongRebarX5.value = 38.1
    build_ele.LongRebarY5.value = 76.2
    build_ele.LongRebarLocationComboBox5.value = "TopLeft and TopRight"
    build_ele.LongRebarSize5.value = 6.0

    build_ele.LongRebarX6.value = 38.1
    build_ele.LongRebarY6.value = 152.4
    build_ele.LongRebarLocationComboBox6.value = "AllSides"
    build_ele.LongRebarSize6.value = 6.0

    build_ele.IsDefault.value = False

def LoadDefaultsLedge(build_ele):
    build_ele.LongRebarX1.value = 38.1
    build_ele.LongRebarY1.value = 63.5
    build_ele.LongRebarLocationComboBox1.value = "AllSides"
    build_ele.LongRebarSize1.value = 6.0

    build_ele.IsDefault.value = False