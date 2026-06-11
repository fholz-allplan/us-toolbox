# Initial development – Allbau Software GmbH, http://www.allplan-tools.de

"""
Script for the creation of Precast Column
"""
import webbrowser
from dataclasses import replace

from .part_version import *

import math

import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_Reinforcement as AllplanReinf
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_Utility as AllplanUtil
from BuildingElementListService import BuildingElementListService

import StdReinfShapeBuilder.GeneralReinfShapeBuilder as GeneralShapeBuilder
import StdReinfShapeBuilder.LinearBarPlacementBuilder as LinearBarBuilder

import GeometryValidate as GeometryValidate

# import BarPlacementHelper as BarPlacementHelper
from . import BarPlacementHelper as BarPlacementHelper


from StdReinfShapeBuilder.ConcreteCoverProperties import ConcreteCoverProperties
from StdReinfShapeBuilder.ReinforcementShapeProperties import ReinforcementShapeProperties
from StdReinfShapeBuilder.RotationAngles import RotationAngles
from StdReinfShapeBuilder.BarShapePlacementUtil import BarShapePlacementUtil

from HandleDirection import HandleDirection
from HandleProperties import HandleProperties
from PythonPart import View2D3D, PythonPart

from .CorbelBuilder import CorbelBuilder
from .PrecastColumn_Head import PrecastColumn_Head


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

    APP_name = 'Column'

    event_id = hmmm

    if event_id == 1000:
        print("event fired: ", event_id)
        webbrowser.open(column_youtube)
        return True
    elif event_id == 2000:
        print("event fired: ", event_id)
        webbrowser.open('mailto:' + email_address + '?subject=' + email_subject + APP_name + ' ' + column_version + '&body=' + email_body)
        return True
    else:
        print("unknown event id ", event_id)
        print("unknown event id ", build_ele)
        print("unknown event id ", hmmm)

    return False


# Method for element creation
def create_element(build_ele_list, build_ele_composite, doc):
    """
    Creation of element

    Args:
        build_ele: the building element.
        doc:       input document

    Returns:
            tuple  with created elements, handles and (otional) reinforcement.
    """

    # Delete unused arguments
    del doc
    set_ui_values(build_ele_list, build_ele_composite)

    precastcolumn = PrecastColumn(build_ele_list)

    return precastcolumn.create()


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

    # Stirrup areas
    take_up_area_index = max(1, build_ele_list[0].StirrupAreaCount.value - 1)
    getattr(build_ele_list[0], "StirrupAreaSize" + str(take_up_area_index)).value = 0

    column_height = build_ele_list[0].ColumnHeight.value
    if build_ele_list[0].IncludeHead.value:
        column_height -= build_ele_list[-1].HeightHead.value
    concrete_cover_top = build_ele_list[0].StirrupConcreteCoverTop.value
    concrete_cover_bottom = build_ele_list[0].StirrupConcreteCoverBottom.value
    total_area_length = 0
    for i in range(1, build_ele_list[0].StirrupAreaCount.value + 1):
        area_size = getattr(build_ele_list[0], "StirrupAreaSize" + str(i)).value
        total_area_length += area_size

    getattr(build_ele_list[0], "StirrupAreaSize" + str(take_up_area_index)).value = max(0, column_height - concrete_cover_top - concrete_cover_bottom - total_area_length)

    #Check if total areas length exceeds column height
    if total_area_length > column_height and "StirrupAreaSize" in name:
        getattr(build_ele_list[0], name).value = value - abs(column_height - concrete_cover_top - concrete_cover_bottom - total_area_length)

    # Corbel reinf values
    if build_ele_list[0].UseForAllDifferentCorbelReinfSettings.value:
        for i in range(build_ele_list[0].CorbelsCount.value):
            if build_ele_list[0].ColumnLeftSlope.value == 0 and build_ele_list[0].ColumnLeftSlope.value == 0:
                build_ele_list[i + 1].Loop_Pices_Level_Visible.value = True
            else:
                build_ele_list[i + 1].Loop_Pices_Level_Visible.value = False
    else:
        if build_ele_list[0].ColumnLeftSlope.value == 0 and build_ele_list[0].ColumnLeftSlope.value == 0:
            build_ele_list[1].Loop_Pices_Level_Visible.value = True
        else:
            build_ele_list[1].Loop_Pices_Level_Visible.value = False

    # Show/Hide corbel reinforcement options if specific(left,right,top,bottom) corbels are present/absent
    show_left_corber_reinf_sett = False
    show_right_corber_reinf_sett = False
    show_bottom_corber_reinf_sett = False
    show_top_corber_reinf_sett = False
    if build_ele_list[0].UseForAllDifferentCorbelSettings.value:
        for i in range(build_ele_list[0].CorbelsCount.value):
            if getattr(build_ele_list[0], "UseDifferentCorbelSettings" + str(i+1)).value == True:
                if build_ele_list[0].UseForAllDifferentCorbelReinfSettings.value:
                    build_ele_list[i + 1].CorbelCheckedleft.value = getattr(build_ele_list[0], "BuildCorbelLeft" + str(i+1)).value
                    build_ele_list[i + 1].CorbelCheckedright.value = getattr(build_ele_list[0], "BuildCorbelRight" + str(i+1)).value
                    build_ele_list[i + 1].CorbelCheckedbottom.value = getattr(build_ele_list[0], "BuildCorbelBottom" + str(i+1)).value
                    build_ele_list[i + 1].CorbelCheckedtop.value = getattr(build_ele_list[0], "BuildCorbelTop" + str(i+1)).value
                else:
                    # Check if any of specific corberls are present => show those settings
                    if getattr(build_ele_list[0], "BuildCorbelLeft" + str(i+1)).value == True:
                        show_left_corber_reinf_sett = True
                    if getattr(build_ele_list[0], "BuildCorbelRight" + str(i+1)).value == True:
                        show_right_corber_reinf_sett = True
                    if getattr(build_ele_list[0], "BuildCorbelBottom" + str(i+1)).value == True:
                        show_bottom_corber_reinf_sett = True
                    if getattr(build_ele_list[0], "BuildCorbelTop" + str(i+1)).value == True:
                        show_top_corber_reinf_sett = True
                    build_ele_list[1].CorbelCheckedleft.value = show_left_corber_reinf_sett
                    build_ele_list[1].CorbelCheckedright.value = show_right_corber_reinf_sett
                    build_ele_list[1].CorbelCheckedbottom.value = show_bottom_corber_reinf_sett
                    build_ele_list[1].CorbelCheckedtop.value = show_top_corber_reinf_sett
            else:
                if build_ele_list[0].UseForAllDifferentCorbelReinfSettings.value:
                    build_ele_list[i + 1].CorbelCheckedleft.value = True
                    build_ele_list[i + 1].CorbelCheckedright.value = True
                    build_ele_list[i + 1].CorbelCheckedbottom.value = True
                    build_ele_list[i + 1].CorbelCheckedtop.value = True
                else:
                    build_ele_list[1].CorbelCheckedleft.value = True
                    build_ele_list[1].CorbelCheckedright.value = True
                    build_ele_list[1].CorbelCheckedbottom.value = True
                    build_ele_list[1].CorbelCheckedtop.value = True
                show_left_corber_reinf_sett = True
                show_right_corber_reinf_sett = True
                show_bottom_corber_reinf_sett = True
                show_top_corber_reinf_sett = True
    else:
        if build_ele_list[0].UseForAllDifferentCorbelReinfSettings.value:
            for i in range(build_ele_list[0].CorbelsCount.value):
                build_ele_list[i + 1].CorbelCheckedleft.value = True
                build_ele_list[i + 1].CorbelCheckedright.value = True
                build_ele_list[i + 1].CorbelCheckedbottom.value = True
                build_ele_list[i + 1].CorbelCheckedtop.value = True
        else:
            build_ele_list[1].CorbelCheckedleft.value = True
            build_ele_list[1].CorbelCheckedright.value = True
            build_ele_list[1].CorbelCheckedbottom.value = True
            build_ele_list[1].CorbelCheckedtop.value = True

    return True


def set_ui_values(build_ele_list, build_ele_composite):
    for i in range(len(build_ele_composite.sub_ele_visible)):
        build_ele_composite.sub_ele_visible[i] = 'False'


    # different settings for all corbel levels
    if build_ele_list[0].UseForAllDifferentCorbelReinfSettings.value:
        for i in range(build_ele_list[0].CorbelsCount.value):
            build_ele_composite.sub_ele_visible[i] = 'True'

        for i in range(1, len(build_ele_list) - 1):
            build_ele_list[i].get_pages()[0] = replace(build_ele_list[i].get_pages()[0], text = str(i) + ' - Corbel reinforcement')

    # same settings for all corbel levels
    else:
        if build_ele_list[0].CorbelsCount.value != 0:
            build_ele_composite.sub_ele_visible[0] = 'True'
        build_ele_list[1].get_pages()[0] = replace(build_ele_list[1].get_pages()[0], text = 'All - Corbel reinforcement')

    # settings for Column Head
    if build_ele_list[0].IncludeHead.value:
        build_ele_composite.sub_ele_visible[-1] = 'True'


class PrecastColumn:
    """
    Definition of class PrecastColumn
    """
    def __init__(self, build_ele_list):
        """
        Initialisation of class PrecastColumn

        Args:
            build_ele: the building element
        """
        self.model_ele_list         = []
        self.reinf_ele_list         = []
        self.handle_list            = []
        self.library_ele_list       = []

        self.build_ele_list         = build_ele_list
        build_ele                   = build_ele_list[0]
        self.build_ele              = build_ele

        self.IsPP                   = build_ele.isPP.value
        self.include_reinforcement  = build_ele.IncludeReinf.value
        self.include_head           = build_ele.IncludeHead.value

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
        self.length              = build_ele.ColumnLength.value
        self.width               = build_ele.ColumnWidth.value
        self.left_slope          = build_ele.ColumnLeftSlope.value
        self.right_slope          = build_ele.ColumnRightSlope.value
        self.height              = build_ele.ColumnHeight.value

        # Fixtures Fields
        self.fixture_placement_method = build_ele.FixturePlacementMethod.value
        self.fixtures_placement_points = build_ele.FixturesPlacementPoints.value
        self.fixture = build_ele.PointFixture.value
        self.fixture2 = build_ele.PointFixture2.value
        self.fixture_offset_X = build_ele.FixtureOffsetX.value
        self.fixture_offset_Y = build_ele.FixtureOffsetY.value
        self.fixture_min_distance_to_edge = build_ele.FixtureMinDistanceToEdge.value
        self.fixture_min_distance_between = build_ele.FixtureMinDistanceBetween.value

        self.top_fixture = build_ele.TopPointFixture.value
        self.top_fixture_offset_Z = build_ele.TopFixtureOffsetZ.value
        self.side_fixture_offset_Z = build_ele.PointFixtureOffsetZ.value
        self.side_fixture2_offset_Z = build_ele.PointFixture2OffsetZ.value
        self.side_fixture_edge = build_ele.SideFixtureEdge.value

        #Fixture rotation angles
        self.top_fixture_angle_x = build_ele.RotationAngleXTopPointFixture.value
        self.top_fixture_angle_y = build_ele.RotationAngleYTopPointFixture.value
        self.top_fixture_angle_z = build_ele.RotationAngleZTopPointFixture.value

        self.side_fixture_angle_x = build_ele.RotationAngleXPointFixture.value
        self.side_fixture_angle_y = build_ele.RotationAngleYPointFixture.value
        self.side_fixture_angle_z = build_ele.RotationAngleZPointFixture.value

        self.side_fixture2_angle_x = build_ele.RotationAngleXPointFixture2.value
        self.side_fixture2_angle_y = build_ele.RotationAngleYPointFixture2.value
        self.side_fixture2_angle_z = build_ele.RotationAngleZPointFixture2.value

        self.fixtures_coords_count = build_ele.FixturesCoordCount.value


        # Corbels Fields
        self.corbels_data = []
        for i in range(build_ele.CorbelsCount.value):
            use_different_for_all_levels = build_ele.UseForAllDifferentCorbelSettings.value
            use_different_for_all_in_level = getattr(build_ele, "UseDifferentCorbelSettings" + str(i + 1)).value

            self.corbels_data.append({
                     "top_level"                     : getattr(build_ele, "CorbelTopLevel" + str(i + 1)).value})

            if not use_different_for_all_levels:
                self.corbels_data[i] = {**self.corbels_data[i], **{
                     "left_bottom_connect"  : build_ele.CorbelLeftBottomConnectAllLevels.value,
                     "right_bottom_connect" : build_ele.CorbelRightBottomConnectAllLevels.value,
                     "right_top_connect"    : build_ele.CorbelRightTopConnectAllLevels.value,
                     "left_top_connect"     : build_ele.CorbelLeftTopConnectAllLevels.value,

                     "left_build"          : True,
                     "left_width"          : build_ele.CorbelWidthAllLevels.value,
                     "left_height"         : build_ele.CorbelHeightAllLevels.value,
                     "left_haunch_height"  : build_ele.HaunchHeightAllLevels.value,
                     "left_left_clipping"  : build_ele.LeftClippingAllLevels.value,
                     "left_right_clipping" : build_ele.RightClippingAllLevels.value,

                     "right_build"         : True,
                     "right_width"         : build_ele.CorbelWidthAllLevels.value,
                     "right_height"        : build_ele.CorbelHeightAllLevels.value,
                     "right_haunch_height" : build_ele.HaunchHeightAllLevels.value,
                     "right_left_clipping" : build_ele.LeftClippingAllLevels.value,
                     "right_right_clipping": build_ele.RightClippingAllLevels.value,

                     "top_build"           : True,
                     "top_width"           : build_ele.CorbelWidthAllLevels.value,
                     "top_height"          : build_ele.CorbelHeightAllLevels.value,
                     "top_haunch_height"   : build_ele.HaunchHeightAllLevels.value,
                     "top_left_clipping"   : build_ele.LeftClippingAllLevels.value,
                     "top_right_clipping"  : build_ele.RightClippingAllLevels.value,

                     "bottom_build"          : True,
                     "bottom_width"          : build_ele.CorbelWidthAllLevels.value,
                     "bottom_height"         : build_ele.CorbelHeightAllLevels.value,
                     "bottom_haunch_height"  : build_ele.HaunchHeightAllLevels.value,
                     "bottom_left_clipping"  : build_ele.LeftClippingAllLevels.value,
                     "bottom_right_clipping" : build_ele.RightClippingAllLevels.value}}
            elif not use_different_for_all_in_level:
                self.corbels_data[i] = {**self.corbels_data[i], **{
                     "left_bottom_connect"  : getattr(build_ele, "CorbelLeftBottomConnect" + str(i + 1)).value,
                     "right_bottom_connect" : getattr(build_ele, "CorbelRightBottomConnect" + str(i + 1)).value,
                     "right_top_connect"    : getattr(build_ele, "CorbelRightTopConnect" + str(i + 1)).value,
                     "left_top_connect"     : getattr(build_ele, "CorbelLeftTopConnect" + str(i + 1)).value,

                     "left_build"          : True,
                     "left_width"          : getattr(build_ele, "CorbelWidthAll" + str(i + 1)).value,
                     "left_height"         : getattr(build_ele, "CorbelHeightAll" + str(i + 1)).value,
                     "left_haunch_height"  : getattr(build_ele, "HaunchHeightAll" + str(i + 1)).value,
                     "left_left_clipping"  : getattr(build_ele, "LeftClippingAll" + str(i + 1)).value,
                     "left_right_clipping" : getattr(build_ele, "RightClippingAll" + str(i + 1)).value,

                     "right_build"         : True,
                     "right_width"         : getattr(build_ele, "CorbelWidthAll" + str(i + 1)).value,
                     "right_height"        : getattr(build_ele, "CorbelHeightAll" + str(i + 1)).value,
                     "right_haunch_height" : getattr(build_ele, "HaunchHeightAll" + str(i + 1)).value,
                     "right_left_clipping" : getattr(build_ele, "LeftClippingAll" + str(i + 1)).value,
                     "right_right_clipping": getattr(build_ele, "RightClippingAll" + str(i + 1)).value,

                     "top_build"           : True,
                     "top_width"           : getattr(build_ele, "CorbelWidthAll" + str(i + 1)).value,
                     "top_height"          : getattr(build_ele, "CorbelHeightAll" + str(i + 1)).value,
                     "top_haunch_height"   : getattr(build_ele, "HaunchHeightAll" + str(i + 1)).value,
                     "top_left_clipping"   : getattr(build_ele, "LeftClippingAll" + str(i + 1)).value,
                     "top_right_clipping"  : getattr(build_ele, "RightClippingAll" + str(i + 1)).value,

                     "bottom_build"         : True,
                     "bottom_width"         : getattr(build_ele, "CorbelWidthAll" + str(i + 1)).value,
                     "bottom_height"        : getattr(build_ele, "CorbelHeightAll" + str(i + 1)).value,
                     "bottom_haunch_height" : getattr(build_ele, "HaunchHeightAll" + str(i + 1)).value,
                     "bottom_left_clipping" : getattr(build_ele, "LeftClippingAll" + str(i + 1)).value,
                     "bottom_right_clipping": getattr(build_ele, "RightClippingAll" + str(i + 1)).value}}
            else:
                self.corbels_data[i] = {**self.corbels_data[i], **{
                     "left_bottom_connect"  : getattr(build_ele, "CorbelLeftBottomConnect" + str(i + 1)).value,
                     "right_bottom_connect" : getattr(build_ele, "CorbelRightBottomConnect" + str(i + 1)).value,
                     "right_top_connect"    : getattr(build_ele, "CorbelRightTopConnect" + str(i + 1)).value,
                     "left_top_connect"     : getattr(build_ele, "CorbelLeftTopConnect" + str(i + 1)).value,

                     "left_build"          : getattr(build_ele, "BuildCorbelLeft" + str(i + 1)).value,
                     "left_width"          : getattr(build_ele, "CorbelWidthLeft" + str(i + 1)).value,
                     "left_height"         : getattr(build_ele, "CorbelHeightLeft" + str(i + 1)).value,
                     "left_haunch_height"  : getattr(build_ele, "HaunchHeightLeft" + str(i + 1)).value,
                     "left_left_clipping"  : getattr(build_ele, "LeftClippingLeft" + str(i + 1)).value,
                     "left_right_clipping" : getattr(build_ele, "RightClippingLeft" + str(i + 1)).value,

                     "right_build"         : getattr(build_ele, "BuildCorbelRight" + str(i + 1)).value,
                     "right_width"         : getattr(build_ele, "CorbelWidthRight" + str(i + 1)).value,
                     "right_height"        : getattr(build_ele, "CorbelHeightRight" + str(i + 1)).value,
                     "right_haunch_height" : getattr(build_ele, "HaunchHeightRight" + str(i + 1)).value,
                     "right_left_clipping" : getattr(build_ele, "LeftClippingRight" + str(i + 1)).value,
                     "right_right_clipping": getattr(build_ele, "RightClippingRight" + str(i + 1)).value,

                     "top_build"           : getattr(build_ele, "BuildCorbelTop" + str(i + 1)).value,
                     "top_width"           : getattr(build_ele, "CorbelWidthTop" + str(i + 1)).value,
                     "top_height"          : getattr(build_ele, "CorbelHeightTop" + str(i + 1)).value,
                     "top_haunch_height"   : getattr(build_ele, "HaunchHeightTop" + str(i + 1)).value,
                     "top_left_clipping"   : getattr(build_ele, "LeftClippingTop" + str(i + 1)).value,
                     "top_right_clipping"  : getattr(build_ele, "RightClippingTop" + str(i + 1)).value,

                     "bottom_build"         : getattr(build_ele, "BuildCorbelBottom" + str(i + 1)).value,
                     "bottom_width"         : getattr(build_ele, "CorbelWidthBottom" + str(i + 1)).value,
                     "bottom_height"        : getattr(build_ele, "CorbelHeightBottom" + str(i + 1)).value,
                     "bottom_haunch_height" : getattr(build_ele, "HaunchHeightBottom" + str(i + 1)).value,
                     "bottom_left_clipping" : getattr(build_ele, "LeftClippingBottom" + str(i + 1)).value,
                     "bottom_right_clipping": getattr(build_ele, "RightClippingBottom" + str(i + 1)).value}}

        #Reinforcement fields
        #General Values fields
        self.general_steel_grade                = build_ele.ReinfSteelGrade.value
        self.general_concrete_grade             = build_ele.ReinfConcreteGrade.value
        self.general_bending_roller             = build_ele.ReinfBendingRoller.value

        #Stirrup fields
        self.diamond_shape_stirrup              = build_ele.DiamondShapeStirrup.value
        self.auto_stirrup_shape                 = build_ele.AutoStirrupShape.value
        self.stirrup_diameter                   = build_ele.StirrupDiameter.value
        self.stirrup_hook_start_length          = build_ele.StirrupHookStartLength.value
        self.stirrup_hook_start_angle           = build_ele.StirrupHookStartAngle.value
        self.stirrup_hook_end_length            = build_ele.StirrupHookEndLength.value
        self.stirrup_hook_end_angle             = build_ele.StirrupHookEndAngle.value
        #self.stirrup_bending_roller             = build_ele.StirrupBendingRoller.value
        self.stirrup_concrete_cover_bottom      = build_ele.StirrupConcreteCoverBottom.value
        self.stirrup_concrete_cover_top         = build_ele.StirrupConcreteCoverTop.value
        self.stirrup_concrete_cover_front       = build_ele.StirrupConcreteCoverFront.value
        self.stirrup_concrete_cover_back        = build_ele.StirrupConcreteCoverBack.value
        self.stirrup_concrete_cover_left        = build_ele.StirrupConcreteCoverLeft.value
        self.stirrup_concrete_cover_right       = build_ele.StirrupConcreteCoverRight.value

        #Stirrup additional shapes fields
        #on width
        self.stirrup_W_bending_roller           = build_ele.StirrupWBendingRoller.value
        self.stirrup_W_hook_start_length        = build_ele.StirrupWHookStartLength.value
        self.stirrup_W_hook_start_angle_open         = build_ele.StirrupWHookStartAngleOpen.value
        if self.stirrup_W_hook_start_angle_open == 0:
            self.stirrup_W_hook_start_angle_open = 90
        self.stirrup_W_hook_start_angle_closed         = build_ele.StirrupWHookStartAngleClosed.value
        self.stirrup_W_hook_end_length          = build_ele.StirrupWHookEndLength.value
        self.stirrup_W_hook_end_angle_open           = build_ele.StirrupWHookEndAngleOpen.value
        if self.stirrup_W_hook_end_angle_open == 0:
            self.stirrup_W_hook_end_angle_open = 90
        self.stirrup_W_hook_end_angle_closed           = build_ele.StirrupWHookEndAngleClosed.value
        #on length
        self.stirrup_L_bending_roller           = build_ele.StirrupLBendingRoller.value
        self.stirrup_L_hook_start_length        = build_ele.StirrupLHookStartLength.value
        self.stirrup_L_hook_start_angle_open         = build_ele.StirrupLHookStartAngleOpen.value
        if self.stirrup_L_hook_start_angle_open == 0:
            self.stirrup_L_hook_start_angle_open = 90
        self.stirrup_L_hook_start_angle_closed         = build_ele.StirrupLHookStartAngleClosed.value
        self.stirrup_L_hook_end_length          = build_ele.StirrupLHookEndLength.value
        self.stirrup_L_hook_end_angle_open           = build_ele.StirrupLHookEndAngleOpen.value
        if self.stirrup_L_hook_end_angle_open == 0:
            self.stirrup_L_hook_end_angle_open = 90
        self.stirrup_L_hook_end_angle_closed           = build_ele.StirrupLHookEndAngleClosed.value
        #diamong shape
        self.stirrup_D_bending_roller           = build_ele.StirrupDBendingRoller.value
        self.stirrup_D_hook_start_length        = build_ele.StirrupDHookStartLength.value
        self.stirrup_D_hook_start_angle         = build_ele.StirrupDHookStartAngle.value
        self.stirrup_D_hook_end_length          = build_ele.StirrupDHookEndLength.value
        self.stirrup_D_hook_end_angle           = build_ele.StirrupDHookEndAngle.value

        # Column Head fields
        self.column_head = None
        if self.include_head:
            self.column_head_build_ele = build_ele_list[-1]
            self.column_head = PrecastColumn_Head(self.column_head_build_ele, self)
            self.height -= self.column_head.height_head

        #Stirrup areas fields
        self.stirrup_areas_data = []
        if build_ele.StirrupAreaCount.value == 1:
             build_ele.StirrupAreaSize1.value = self.height - self.stirrup_concrete_cover_top - self.stirrup_concrete_cover_bottom
        for i in range(1, build_ele.StirrupAreaCount.value+1):
            if getattr(build_ele, "StirrupAreaSize" + str(i)).value > 0:
                self.stirrup_areas_data.append({
                         "area_size"             : getattr(build_ele, "StirrupAreaSize" + str(i)).value,
                         "area_bar_spacing"      : getattr(build_ele, "StirrupAreaBarSpacing" + str(i)).value,
                         "area_bar_diameter"     : getattr(build_ele, "StirrupAreaBarDiameter" + str(i)).value,
                         "area_bending_roller"   : getattr(build_ele, "StirrupAreaBendingRoller" + str(i)).value})

        #Custom fixtures fields
        self.custom_fixtures_data = []
        for i in range(1, self.fixtures_coords_count+1):
            self.custom_fixtures_data.append({
                        "side_fixture_edge"     : getattr(build_ele, "SideFixtureEdge"+str(i)).value,
                        "offset_x"              : getattr(build_ele, "FixtureOffsetX"+str(i)).value,
                        "offset_y"              : getattr(build_ele, "FixtureOffsetY"+str(i)).value,
                        "offset_z"              : getattr(build_ele, "FixtureOffsetZ"+str(i)).value })
        print(self.custom_fixtures_data)


        self.max_stirrup_diameter = max(data["area_bar_diameter"] for data in self.stirrup_areas_data)

        #Corner longitudinal rebars fields
        self.corner_rebar_diameter              = build_ele.CornerRebarDiameter.value
        self.corner_rebar_concrete_cover_bottom = build_ele.CornerRebarConcreteCoverBottom.value
        self.corner_rebar_concrete_cover_top    = build_ele.CornerRebarConcreteCoverTop.value
        self.corner_rebar_spacing               = build_ele.CornerRebarSpacing.value
        self.corner_rebar_count                 = build_ele.CornerRebarCount.value

        #longitudinal rebars on length fields
        self.L_long_rebars_count            = build_ele.LengthRebarCount.value
        self.L_long_diameter                = build_ele.LengthRebarDiameter.value
        self.L_long_concrete_cover_bottom   = build_ele.LengthRebarConcreteCoverBottom.value
        self.L_long_concrete_cover_top      = build_ele.LengthRebarConcreteCoverTop.value

        #longitudinal rebars on width fields
        self.W_long_rebars_count            = build_ele.WidthRebarCount.value
        self.W_long_diameter                = build_ele.WidthRebarDiameter.value
        self.W_long_concrete_cover_bottom   = build_ele.WidthRebarConcreteCoverBottom.value
        self.W_long_concrete_cover_top      = build_ele.WidthRebarConcreteCoverTop.value

    def create(self):
        """
        Create the elements

        Args:

        Returns:
            tuple  with created elements and handles.
        """
        self.model_ele_list.extend(self.create_geometry())

        if self.include_reinforcement:
            self.reinf_ele_list.extend(self.create_reinforcement())

        self.create_fixtures()

        if self.IsPP:
            self.create_python_part()
        else:
            self.model_ele_list.extend(self.reinf_ele_list)
            self.model_ele_list.extend(self.library_ele_list)

        return (self.model_ele_list, self.handle_list)

    def create_geometry(self):
        """
        Create geometry of precast column

        Args:

        Returns:
            geometry
        """
        geometry = []

        #----------------- create the polygon
        base_pol = AllplanGeo.Polygon3D()
        base_pol += AllplanGeo.Point3D(0,
                                       0,
                                       0)
        base_pol += AllplanGeo.Point3D(self.left_slope,
                                       self.length,
                                       0)
        base_pol += AllplanGeo.Point3D(self.width - self.right_slope,
                                       self.length,
                                       0)
        base_pol += AllplanGeo.Point3D(self.width,
                                       0,
                                       0)
        base_pol += AllplanGeo.Point3D(0,
                                       0,
                                       0)

        #----------------- create the path
        path = AllplanGeo.Polyline3D()
        path += AllplanGeo.Point3D(0,
                                   0,
                                   0)
        path += AllplanGeo.Point3D(0,
                                   0,
                                   self.height)

        #----------------- create the polyhedron

        err, column = AllplanGeo.CreatePolyhedron(base_pol, path)


        for i in range(len(self.corbels_data)):
            data = self.corbels_data[i]
            build_ele_corbel_reinf = self.build_ele_list[i + 1] if self.build_ele.UseForAllDifferentCorbelReinfSettings.value else self.build_ele_list[1]
            builder = CorbelBuilder(data, self.width, self.length, self.left_slope, self.right_slope, build_ele_corbel_reinf, self.build_ele)
            corbels = builder.create_corbel()
            if self.include_reinforcement:
                self.reinf_ele_list.extend(builder.reinf_ele_list)
            for corbel in corbels:
                err, result = AllplanGeo.MakeUnion(column, corbel)
                if GeometryValidate.polyhedron(err) and result.IsValid():
                    column = result

        if self.include_head:
            column_head_geo = self.column_head.create_geometry()
            if column_head_geo:
                err, result = AllplanGeo.MakeUnion(column, column_head_geo)
                if GeometryValidate.polyhedron(err) and result.IsValid():
                        column = result

        self.polyhedron = column
        geometry.append(AllplanBasisElements.ModelElement3D(self.com_prop, column))
        return geometry

    def create_reinforcement(self):
        """
        Create reinforcements for precast column

        Args:

        Returns:
            list of reinforcements
        """
        reinforcement = []

        reinforcement.extend(self.create_longitudinal_rebars())
        reinforcement.extend(self.create_stirrups())
        if self.include_head:
            reinforcement.extend(self.column_head.create_reinforcement())

        return reinforcement

    def create_longitudinal_rebars(self):
        """
        Create longitudinal rebars

        Args:

        Returns:
            list of longitudinal reinforcements
        """
        reinforcement = []

        reinforcement.extend(self.create_corner_rebars())
        if self.L_long_rebars_count > 0:
            reinforcement.extend(self.create_L_long_rebars())
        if self.W_long_rebars_count > 0:
            reinforcement.extend(self.create_W_long_rebars())

        return reinforcement

    def create_corner_rebars(self):
        """
        Create corner longitudinal rebars

        Args:

        Returns:
            list of corner longitudinal reinforcements
        """
        reinforcement = []

        diameter                = self.corner_rebar_diameter
        steel_grade             = self.general_steel_grade
        concrete_grade          = self.general_concrete_grade
        spacing                 = self.corner_rebar_spacing
        count                   = self.corner_rebar_count

        shape_props = ReinforcementShapeProperties.rebar(diameter,
                                                        -1,
                                                        steel_grade,
                                                        concrete_grade,
                                                        AllplanReinf.BendingShapeType.LongitudinalBar)

        bottom_left_pnt, bottom_right_pnt, top_left_pnt, top_right_pnt = self.find_corner_points()
        bottom_left_pnt = AllplanGeo.Point2D(bottom_left_pnt.X, -bottom_left_pnt.Y)
        bottom_right_pnt = AllplanGeo.Point2D(bottom_right_pnt.X, -bottom_right_pnt.Y)
        top_left_pnt = AllplanGeo.Point2D(top_left_pnt.X, -top_left_pnt.Y)
        top_right_pnt = AllplanGeo.Point2D(top_right_pnt.X, -top_right_pnt.Y)

        reinforcement.append(self.create_corner_long_rebar(bottom_left_pnt, shape_props))
        reinforcement.append(self.create_corner_long_rebar(bottom_right_pnt, shape_props))
        reinforcement.append(self.create_corner_long_rebar(top_left_pnt, shape_props))
        reinforcement.append(self.create_corner_long_rebar(top_right_pnt, shape_props))

        if count > 1:
            direction1 = AllplanGeo.Vector2D(bottom_left_pnt, bottom_right_pnt)
            direction2 = AllplanGeo.Vector2D(bottom_right_pnt, bottom_left_pnt)
            direction3 = AllplanGeo.Vector2D(bottom_left_pnt, top_left_pnt)
            direction4 = AllplanGeo.Vector2D(bottom_right_pnt, top_right_pnt)
            direction5 = AllplanGeo.Vector2D(top_left_pnt, bottom_left_pnt)
            direction6 = AllplanGeo.Vector2D(top_right_pnt, bottom_right_pnt)
            direction1.Normalize()
            direction2.Normalize()
            direction3.Normalize()
            direction4.Normalize()
            direction5.Normalize()
            direction6.Normalize()
            for i in range(2,count + 1):
                new_bottom_left_pnt = bottom_left_pnt
                new_bottom_right_pnt = bottom_right_pnt
                new_top_left_pnt = top_left_pnt
                new_top_right_pnt = top_right_pnt
                if i % 2 == 0: # along X
                    new_bottom_left_pnt = new_bottom_left_pnt + direction1 * spacing * (i // 2)
                    new_bottom_right_pnt = new_bottom_right_pnt + direction2 * spacing * (i // 2)
                    new_top_left_pnt = new_top_left_pnt + direction1 * spacing * (i // 2)
                    new_top_right_pnt = new_top_right_pnt + direction2 * spacing * (i // 2)
                else: # along Y
                    new_bottom_left_pnt = new_bottom_left_pnt + direction3 * spacing * (i // 2)
                    new_bottom_right_pnt = new_bottom_right_pnt + direction4 * spacing * (i // 2)
                    new_top_left_pnt = new_top_left_pnt + direction5 * spacing * (i // 2)
                    new_top_right_pnt = new_top_right_pnt + direction6 * spacing * (i // 2)

                # bottom_left corner
                reinforcement.append(self.create_corner_long_rebar(new_bottom_left_pnt, shape_props))
                # bottom_right corner
                reinforcement.append(self.create_corner_long_rebar(new_bottom_right_pnt, shape_props))
                # top_left corner
                reinforcement.append(self.create_corner_long_rebar(new_top_left_pnt, shape_props))
                # top_right corner
                reinforcement.append(self.create_corner_long_rebar(new_top_right_pnt, shape_props))

        return reinforcement

    def find_corner_points(self):
        """
        find corner points on the plane

        Args:

        Returns:
            tuple(bottom_left_point,bottom_right_point,top_left_point,top_right_point)
        """
        width       = self.width
        left_slope  = self.left_slope
        right_slope = self.right_slope
        length      = self.length
        height      = self.height
        diameter    = self.corner_rebar_diameter

        #create dummy outer general shape to calculate corner points
        stirrup_type    = AllplanReinf.StirrupType.Column
        # Take biggest bar_diameter and bending roller
        temp_length = 0
        bar_diameter = 0
        bending_roller = 0
        for i in range(len(self.stirrup_areas_data)):
            area_bend_length = (self.stirrup_areas_data[i]["area_bending_roller"] / 2. + 0.5) * self.stirrup_areas_data[i]["area_bar_diameter"]
            if area_bend_length > temp_length:
                bar_diameter = self.stirrup_areas_data[i]["area_bar_diameter"]
                bending_roller = self.stirrup_areas_data[i]["area_bending_roller"]

        # Get column points and some distances between rebars
        bottom_left_pnt = AllplanGeo.Point2D(0, 0)
        bottom_right_pnt = AllplanGeo.Point2D(width, 0)
        top_left_pnt = AllplanGeo.Point2D(left_slope, length)
        top_right_pnt = AllplanGeo.Point2D(width - right_slope, length)

        concrete_cover_props = ConcreteCoverProperties(self.stirrup_concrete_cover_left, self.stirrup_concrete_cover_right,
                                                       self.stirrup_concrete_cover_back, self.stirrup_concrete_cover_front)

        shape_props = ReinforcementShapeProperties.rebar(bar_diameter, bending_roller, self.general_steel_grade,
                                                         self.general_concrete_grade, AllplanReinf.BendingShapeType.ColumnStirrup)

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        shape_builder.AddPoints([
                                    (top_right_pnt, concrete_cover_props.top),
                                    (top_left_pnt, concrete_cover_props.top),
                                    (bottom_left_pnt, concrete_cover_props.left),
                                    (bottom_right_pnt, concrete_cover_props.bottom),
                                    (top_right_pnt, concrete_cover_props.right),
                                    (concrete_cover_props.top)
                                    ])
        shape_builder.SetHookStart(0, 0, AllplanReinf.HookType.eStirrup)
        shape_builder.SetHookEnd(0, 0, AllplanReinf.HookType.eStirrup)

        shape = shape_builder.CreateStirrup(shape_props,
                                            stirrup_type)

        self.bar_placement_util = BarShapePlacementUtil()
        self.bar_placement_util.add_shape(0, shape)

        i = 1
        # top_right corner
        res_pnt = self.bar_placement_util.get_placement_in_corner(0, i + 1, diameter, RotationAngles(0, 0, 0))
        top_right_pnt = res_pnt

        # top_left corner
        res_pnt = self.bar_placement_util.get_placement_in_corner(0, i + 2, diameter, RotationAngles(0, 0, 0))
        top_left_pnt = res_pnt

        # bottom_left corner
        res_pnt = self.bar_placement_util.get_placement_in_corner(0, i + 3, diameter, RotationAngles(0, 0, 0))
        bottom_left_pnt = res_pnt

        # bottom_right corner
        res_pnt = self.bar_placement_util.get_placement_in_corner(0, i + 4, diameter, RotationAngles(0, 0, 0))
        bottom_right_pnt = res_pnt

        return bottom_left_pnt, bottom_right_pnt, top_left_pnt, top_right_pnt

    def create_corner_long_rebar(self, pnt, shape_props):
        """
        Create one longitudinal rebar based on point

        Args:
            pnt: point on plain
            shape_props: properties of rebar shape

        Returns:
            AllplanReinf.BarPlacement
        """
        rotation    = RotationAngles(90, 0, 0)
        concrete_cover_bottom   = self.corner_rebar_concrete_cover_bottom
        concrete_cover_top      = self.corner_rebar_concrete_cover_top

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        shape_builder.AddPoints([(AllplanGeo.Point2D(pnt.X, 0), concrete_cover_bottom),
                                    (AllplanGeo.Point2D(pnt.X, self.height), 0),
                                    (concrete_cover_top)])

        shape = shape_builder.CreateShape(shape_props)

        reinf = AllplanReinf.BarPlacement(1, 1, AllplanGeo.Vector3D(), AllplanGeo.Point3D(), AllplanGeo.Point3D(), shape)
        transform_profile = AllplanGeo.Matrix3D()
        transform_profile.Translate(AllplanGeo.Vector3D(0 , 0, pnt.Y))
        transform_profile = transform_profile * rotation.get_rotation_matrix()
        reinf.Transform(transform_profile)

        return reinf

    def create_W_long_rebars(self):
        """
        Create longitudinal rebars on width sides(Bottom and Top sides from Top view)

        Args:

        Returns:
            list of longitudinal reinforcements
        """
        reinforcement = []

        count                   = self.W_long_rebars_count
        diameter                = self.W_long_diameter
        steel_grade             = self.general_steel_grade
        concrete_grade          = self.general_concrete_grade
        concrete_cover_bottom   = self.W_long_concrete_cover_bottom
        concrete_cover_top      = self.W_long_concrete_cover_top

        width       = self.width
        left_slope  = self.left_slope
        right_slope = self.right_slope
        length      = self.length
        height      = self.height

        bottom_left_pnt, bottom_right_pnt, top_left_pnt, top_right_pnt = self.find_corner_points()

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        shape_builder.AddPoints([(AllplanGeo.Point2D(0, 0), concrete_cover_bottom),
                                     (AllplanGeo.Point2D(0, height), 0),
                                     (concrete_cover_top)])

        shape_props = ReinforcementShapeProperties.rebar(diameter,
                                                        -1,
                                                        steel_grade,
                                                        concrete_grade,
                                                        AllplanReinf.BendingShapeType.LongitudinalBar)
        shape = shape_builder.CreateShape(shape_props)
        shape.Rotate(RotationAngles(90, 0, 0))
        i = 1
        #Top Side
        shape_cover_line, _, _ = \
            self.bar_placement_util.get_placement_at_shape_side(0, i + 2, 0.1, True, diameter,
                                                            RotationAngles(0, 0, 0))

        shape_cover_line3d = AllplanGeo.Line3D(shape_cover_line)
        placement = LinearBarBuilder.create_linear_bar_placement_from_to_by_count(1, shape,
                                                                                    shape_cover_line3d.StartPoint,
                                                                                    shape_cover_line3d.EndPoint,
                                                                                    diameter / 2., diameter / 2.,
                                                                                    count + 2,True, 1, 1)
        reinforcement.append(placement)

        #Bottom Side
        shape_cover_line, _, _ = \
            self.bar_placement_util.get_placement_at_shape_side(0, i + 4, 0.1, True, diameter,
                                                            RotationAngles(0, 0, 0))
        shape_cover_line3d = AllplanGeo.Line3D(shape_cover_line)
        placement = LinearBarBuilder.create_linear_bar_placement_from_to_by_count(1, shape,
                                                                                    shape_cover_line3d.StartPoint,
                                                                                    shape_cover_line3d.EndPoint,
                                                                                    diameter / 2., diameter / 2.,
                                                                                    count + 2,True, 1, 1)
        reinforcement.append(placement)

        return reinforcement

    def create_L_long_rebars(self):
        """
        Create longitudinal rebars on length sides(Left and Right sides from Top view)

        Args:

        Returns:
            list of longitudinal reinforcements
        """
        reinforcement = []

        count                  = self.L_long_rebars_count
        diameter               = self.L_long_diameter
        steel_grade            = self.general_steel_grade
        concrete_grade         = self.general_concrete_grade
        concrete_cover_bottom  = self.L_long_concrete_cover_bottom
        concrete_cover_top     = self.L_long_concrete_cover_top

        width       = self.width
        left_slope  = self.left_slope
        right_slope = self.right_slope
        length      = self.length
        height      = self.height

        bottom_left_pnt, bottom_right_pnt, top_left_pnt, top_right_pnt = self.find_corner_points()

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        shape_builder.AddPoints([(AllplanGeo.Point2D(0, 0), concrete_cover_bottom),
                                     (AllplanGeo.Point2D(0, height), 0),
                                     (concrete_cover_top)])

        shape_props = ReinforcementShapeProperties.rebar(diameter,
                                                        -1,
                                                        steel_grade,
                                                        concrete_grade,
                                                        AllplanReinf.BendingShapeType.LongitudinalBar)

        shape = shape_builder.CreateShape(shape_props)
        shape.Rotate(RotationAngles(90, 0, 0))

        i = 1
        #left Side
        shape_cover_line, _, _ = \
            self.bar_placement_util.get_placement_at_shape_side(0, i + 3, 0.1, True, diameter,
                                                            RotationAngles(0, 0, 0))

        shape_cover_line3d = AllplanGeo.Line3D(shape_cover_line)
        placement = LinearBarBuilder.create_linear_bar_placement_from_to_by_count(1, shape,
                                                                                    shape_cover_line3d.StartPoint,
                                                                                    shape_cover_line3d.EndPoint,
                                                                                    diameter / 2., diameter / 2.,
                                                                                    count + 2,True, 1, 1)
        reinforcement.append(placement)
        #right Side
        shape_cover_line, _, _ = \
            self.bar_placement_util.get_placement_at_shape_side(0, i + 5, 0.1, True, diameter,
                                                            RotationAngles(0, 0, 0))

        shape_cover_line3d = AllplanGeo.Line3D(shape_cover_line)
        placement = LinearBarBuilder.create_linear_bar_placement_from_to_by_count(1, shape,
                                                                                    shape_cover_line3d.StartPoint,
                                                                                    shape_cover_line3d.EndPoint,
                                                                                    diameter / 2., diameter / 2.,
                                                                                    count + 2,True, 1, 1)
        reinforcement.append(placement)

        return reinforcement

    def create_stirrups(self):
        """
        Create stirrups

        Args:

        Returns:
            list stirrups
        """
        stirrups = []
        value_list = []
        areas_list = list(((data["area_size"], data["area_bar_spacing"], data["area_bar_diameter"], data["area_bending_roller"]) for data in self.stirrup_areas_data)) # list of (length of area, bar spacing, bar diameter)
        total_areas_length = 0
        rest_index = max(0, self.build_ele_list[0].StirrupAreaCount.value - 2)
        i = 0
        for data in self.stirrup_areas_data:
            if data["area_size"] and i != rest_index:
                total_areas_length += data["area_size"]
            i += 1

        free_length = (self.height - total_areas_length - self.stirrup_concrete_cover_bottom - self.stirrup_concrete_cover_top
                      - self.stirrup_areas_data[0]["area_bar_diameter"] / 2 - self.stirrup_areas_data[-1]["area_bar_diameter"] / 2)

        new_list = []
        i = 0
        for data in self.stirrup_areas_data:
            if data["area_size"] and i != rest_index:
                new_list.append((data["area_size"], data["area_bar_spacing"], data["area_bar_diameter"]))
            if i == rest_index:
                if free_length > 0:
                    new_list.append((free_length, data["area_bar_spacing"], data["area_bar_diameter"]))
                    free_length = 0 # to prevent assigning free length to a lot of 0-length zones
            i += 1
        areas_data_list = new_list


        # Fill value_list and get place points
        for data in areas_data_list:
            value_list.append((data[0], data[1], data[2]))


        place_points = BarPlacementHelper.calculate_areas_points(value_list,
                                                                    AllplanGeo.Point3D(0, 0, 0),
                                                                    AllplanGeo.Point3D(0, 0, self.height),
                                                                    rest_index,
                                                                    self.stirrup_concrete_cover_bottom,
                                                                    self.stirrup_concrete_cover_top)

        print(free_length)
        print(*areas_list)
        print(*place_points)
        print(*value_list)

        for i in range(len(place_points)):
            bar_diameter = areas_list[i][2]
            next_shape_offset = 0
            shapes = self.create_stirrup_shape(areas_list[i][2], areas_list[i][3])
            for shape in shapes:
                if shape == None:
                    continue
                if shape.IsValid():
                    first_pnt = place_points[i][0]
                    second_pnt = place_points[i][1]
                    if next_shape_offset:
                        first_pnt = first_pnt + AllplanGeo.Vector3D(0, 0, next_shape_offset)
                        second_pnt = second_pnt + AllplanGeo.Vector3D(0, 0, next_shape_offset)
                    while second_pnt.Z > self.height - self.stirrup_concrete_cover_top:
                        second_pnt = second_pnt + AllplanGeo.Vector3D(0, 0, -areas_list[i][1])
                    if second_pnt.Z < first_pnt.Z:
                        continue

                    stirrups.append(
                        LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(1, shape,
                                                                                     first_pnt,
                                                                                     second_pnt,
                                                                                     0, 0,
                                                                                     areas_list[i][1]))
                    next_shape_offset += bar_diameter

        return stirrups

    def create_stirrup_shape(self, bar_diameter, bending_roller):
        """
        create stirrup shape based on the count of bars and other parameters

        Args:
            bar_diameter: current stirrup bar diameter
        Returns:
            list of shapes
        """
        shapes = []

        width           = self.width
        length          = self.length
        left_slope      = self.left_slope
        right_slope     = self.right_slope

        stirrup_type    = AllplanReinf.StirrupType.Column
        rotation_angles = RotationAngles(0, 0, 0)

        # Get column points and some distances between rebars
        bottom_left_pnt = AllplanGeo.Point2D(0, 0)
        bottom_right_pnt = AllplanGeo.Point2D(width, 0)
        top_left_pnt = AllplanGeo.Point2D(left_slope, length)
        top_right_pnt = AllplanGeo.Point2D(width - right_slope, length)

        # Get placement lines of W and L long rebars
        l = 1
        top_shape_cover_line, _, _ = \
            self.bar_placement_util.get_placement_at_shape_side(0, l + 2, 0, True, self.W_long_diameter,
                                                            RotationAngles(0, 0, 0))
        left_shape_cover_line, _, _ = \
            self.bar_placement_util.get_placement_at_shape_side(0, l + 3, 0, True, self.L_long_diameter,
                                                            RotationAngles(0, 0, 0))
        bottom_shape_cover_line, _, _ = \
            self.bar_placement_util.get_placement_at_shape_side(0, l + 4, 0, True, self.W_long_diameter,
                                                            RotationAngles(0, 0, 0))
        right_shape_cover_line, _, _ = \
            self.bar_placement_util.get_placement_at_shape_side(0, l + 5, 0, True, self.L_long_diameter,
                                                            RotationAngles(0, 0, 0))

        # Get directions
        direction_top_l_to_r = AllplanGeo.Vector2D(top_shape_cover_line.GetVector().Reverse())
        direction_bot_l_to_r = AllplanGeo.Vector2D(bottom_shape_cover_line.GetVector())
        direction_left_bot_to_top = AllplanGeo.Vector2D(left_shape_cover_line.GetVector().Reverse())
        direction_right_bot_to_top = AllplanGeo.Vector2D(right_shape_cover_line.GetVector())
        direction_top_l_to_r.Normalize()
        direction_bot_l_to_r.Normalize()
        direction_left_bot_to_top.Normalize()
        direction_right_bot_to_top.Normalize()

        #Get long rebar placement points
        bottom_left_long_rebar_pnt_hor = AllplanGeo.Point2D(bottom_shape_cover_line.GetStartPoint()) + direction_bot_l_to_r * self.W_long_diameter
        bottom_right_long_rebar_pnt_hor = AllplanGeo.Point2D(bottom_shape_cover_line.GetEndPoint()) - direction_bot_l_to_r * self.W_long_diameter
        top_left_long_rebar_pnt_hor = AllplanGeo.Point2D(top_shape_cover_line.GetEndPoint()) + direction_top_l_to_r * self.W_long_diameter
        top_right_long_rebar_pnt_hor = AllplanGeo.Point2D(top_shape_cover_line.GetStartPoint()) - direction_top_l_to_r * self.W_long_diameter

        bottom_left_long_rebar_pnt_vert = AllplanGeo.Point2D(left_shape_cover_line.GetEndPoint()) + direction_left_bot_to_top * self.L_long_diameter
        top_left_long_rebar_pnt_vert = AllplanGeo.Point2D(left_shape_cover_line.GetStartPoint()) - direction_left_bot_to_top * self.L_long_diameter
        bottom_right_long_rebar_pnt_vert = AllplanGeo.Point2D(right_shape_cover_line.GetStartPoint()) + direction_right_bot_to_top * self.L_long_diameter
        top_right_long_rebar_pnt_vert = AllplanGeo.Point2D(right_shape_cover_line.GetEndPoint()) - direction_right_bot_to_top * self.L_long_diameter

        # Get correct spacing between W and L long rebars
        hor_distance1 = bottom_left_long_rebar_pnt_hor.GetDistance(bottom_right_long_rebar_pnt_hor) / (self.W_long_rebars_count + 1)
        hor_distance2 = top_left_long_rebar_pnt_hor.GetDistance(top_right_long_rebar_pnt_hor) / (self.W_long_rebars_count + 1)

        ver_distance1 = bottom_left_long_rebar_pnt_vert.GetDistance(top_left_long_rebar_pnt_vert) / (self.L_long_rebars_count + 1)
        ver_distance2 = bottom_right_long_rebar_pnt_vert.GetDistance(top_right_long_rebar_pnt_vert) / (self.L_long_rebars_count + 1)

        concrete_cover_props = ConcreteCoverProperties(self.stirrup_concrete_cover_left, self.stirrup_concrete_cover_right,
                                                       self.stirrup_concrete_cover_back, self.stirrup_concrete_cover_front)

        shape_props = ReinforcementShapeProperties.rebar(bar_diameter, bending_roller, self.general_steel_grade,
                                                         self.general_concrete_grade, AllplanReinf.BendingShapeType.ColumnStirrup)


        # General Outer shape
        hook_start_length     = self.stirrup_hook_start_length
        hook_start_angle      = self.stirrup_hook_start_angle
        hook_end_length     = self.stirrup_hook_end_length
        hook_end_angle      = self.stirrup_hook_end_angle
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        shape_builder.AddPoints([
                                    (top_right_pnt, concrete_cover_props.top), #self.stirrup_concrete_cover_back
                                    (top_left_pnt, concrete_cover_props.top), #self.stirrup_concrete_cover_back
                                    (bottom_left_pnt, concrete_cover_props.left), #self.stirrup_concrete_cover_left
                                    (bottom_right_pnt, concrete_cover_props.bottom), #self.stirrup_concrete_cover_front
                                    (top_right_pnt, concrete_cover_props.right), #self.stirrup_concrete_cover_right
                                    (concrete_cover_props.top) #self.stirrup_concrete_cover_back
                                    ])

        if hook_start_length > 0 :
            shape_builder.SetHookStart(hook_start_length, hook_start_angle, AllplanReinf.HookType.eStirrup)
        if hook_end_length > 0:
            shape_builder.SetHookEnd(hook_end_length, hook_end_angle, AllplanReinf.HookType.eStirrup)

        shape = shape_builder.CreateStirrup(shape_props,
                                            stirrup_type)

        shapes.append(shape)
        if self.auto_stirrup_shape:
            if self.diamond_shape_stirrup:
                if self.L_long_rebars_count % 2 == 1  and self.W_long_rebars_count % 2 == 1:
                    # diamond shape stirrup
                    shape_props_D = ReinforcementShapeProperties.rebar(bar_diameter, self.stirrup_D_bending_roller, self.general_steel_grade,
                                                                        self.general_concrete_grade, AllplanReinf.BendingShapeType.LongitudinalBar)
                    shape_builder = AllplanReinf.ReinforcementShapeBuilder()

                    barIndex_L = int(self.L_long_rebars_count / 2) + 1
                    barIndex_W = int(self.W_long_rebars_count / 2) + 1

                    pnt1 = top_left_long_rebar_pnt_hor + direction_top_l_to_r * hor_distance2 * barIndex_W # Top
                    pnt2 = bottom_left_long_rebar_pnt_vert + direction_left_bot_to_top * ver_distance1 * barIndex_L # Left
                    pnt3 = bottom_left_long_rebar_pnt_hor + direction_bot_l_to_r * hor_distance1 * barIndex_W # Bot
                    pnt4 = bottom_right_long_rebar_pnt_vert + direction_right_bot_to_top * ver_distance2 * barIndex_L # Right


                    shape_builder.AddPoints([
                                             (pnt1, 0),
                                             (pnt2, 0),
                                             (pnt3, 0),
                                             (pnt4, 0),
                                             (pnt1, 0),
                                             (0)
                                             ])

                    if self.stirrup_D_hook_start_length > 0:
                        shape_builder.SetHookStart(self.stirrup_D_hook_start_length, self.stirrup_D_hook_start_angle, AllplanReinf.HookType.eStirrup)
                    if self.stirrup_D_hook_end_length > 0:
                        shape_builder.SetHookEnd(self.stirrup_D_hook_end_length, self.stirrup_D_hook_end_angle, AllplanReinf.HookType.eStirrup)

                    shape = shape_builder.CreateStirrup(shape_props_D,
                                                        stirrup_type)
                    bar_placement_util1 = BarShapePlacementUtil()
                    bar_placement_util1.add_shape(0, shape)
                    j = 0
                    if self.stirrup_D_hook_start_length > 0:
                        j = 1
                        if abs(self.stirrup_D_hook_start_angle) > 0 <= 90:
                            j -= 1
                        if abs(self.stirrup_D_hook_start_angle) > 90:
                            j += 1
                    # top corner
                    res_pnt = bar_placement_util1.get_placement_in_corner(0, j + 1, self.W_long_diameter, RotationAngles(0, 0, 0))
                    top_pnt1 = res_pnt
                    offset_vector_pnt1 = AllplanGeo.Vector2D(AllplanGeo.Point2D(top_pnt1), pnt1)

                    # left corner
                    res_pnt = bar_placement_util1.get_placement_in_corner(0, j + 2, self.L_long_diameter, RotationAngles(0, 0, 0))
                    left_pnt1 = res_pnt
                    offset_vector_pnt2 = AllplanGeo.Vector2D(AllplanGeo.Point2D(left_pnt1), pnt2)

                    # bottom corner
                    res_pnt = bar_placement_util1.get_placement_in_corner(0, j + 3, self.W_long_diameter, RotationAngles(0, 0, 0))
                    bottom_pnt1 = res_pnt
                    offset_vector_pnt3 = AllplanGeo.Vector2D(AllplanGeo.Point2D(bottom_pnt1), pnt3)

                    # right corner
                    res_pnt = bar_placement_util1.get_placement_in_corner(0, j + 4, self.L_long_diameter, RotationAngles(0, 0, 0))
                    right_pnt1 = res_pnt
                    offset_vector_pnt4 = AllplanGeo.Vector2D(AllplanGeo.Point2D(right_pnt1), pnt4)

                    shape_builder = AllplanReinf.ReinforcementShapeBuilder()

                    pnt1 = pnt1 + offset_vector_pnt1 # top
                    pnt2 = pnt2 + offset_vector_pnt2 # left
                    pnt3 = pnt3 + offset_vector_pnt3 # bottom
                    pnt4 = pnt4 + offset_vector_pnt4 # right

                    shape_builder.AddPoints([
                                             (pnt1, 0),
                                             (pnt2, 0),
                                             (pnt3, 0),
                                             (pnt4, 0),
                                             (pnt1, 0),
                                             (0)
                                             ])

                    if self.stirrup_D_hook_start_length > 0:
                        shape_builder.SetHookStart(self.stirrup_D_hook_start_length, self.stirrup_D_hook_start_angle, AllplanReinf.HookType.eStirrup)
                    if self.stirrup_D_hook_end_length > 0:
                        shape_builder.SetHookEnd(self.stirrup_D_hook_end_length, self.stirrup_D_hook_end_angle, AllplanReinf.HookType.eStirrup)

                    shape = shape_builder.CreateStirrup(shape_props_D,
                                                        stirrup_type)

                    shapes.append(shape)
            else:
                # Inner shape along width
                if self.W_long_rebars_count > 0:

                    shape_props_W = ReinforcementShapeProperties.rebar(bar_diameter, self.stirrup_W_bending_roller, self.general_steel_grade,
                                                                        self.general_concrete_grade, AllplanReinf.BendingShapeType.LongitudinalBar)
                    if self.W_long_rebars_count % 2 == 1:
                        #Open stirrup
                        count = self.W_long_rebars_count
                        if self.W_long_rebars_count == 1:
                            count += 1
                        for i in range(1, count, 2):
                            shape_builder = AllplanReinf.ReinforcementShapeBuilder()

                            if self.W_long_rebars_count == 1:
                                pnt1 = top_left_long_rebar_pnt_hor + direction_top_l_to_r * hor_distance2 * i# Top
                                pnt2 = bottom_left_long_rebar_pnt_hor + direction_bot_l_to_r * hor_distance1 * i# bottom
                            else:
                                pnt1 = top_left_long_rebar_pnt_hor + direction_top_l_to_r * hor_distance2 * (i+1) # Top
                                pnt2 = bottom_left_long_rebar_pnt_hor + direction_bot_l_to_r * hor_distance1 * (i+1) # bottom


                            shape_builder.AddPoints([
                                                    (pnt1, 0),
                                                    (pnt2, 0),
                                                    (0)
                                                    ])

                            if self.stirrup_W_hook_start_length > 0:
                                shape_builder.SetHookStart(self.stirrup_W_hook_start_length, self.stirrup_W_hook_start_angle_open, AllplanReinf.HookType.eStirrup)
                            if self.stirrup_W_hook_end_length > 0:
                                shape_builder.SetHookEnd(self.stirrup_W_hook_end_length, self.stirrup_W_hook_end_angle_open, AllplanReinf.HookType.eStirrup)

                            shape = shape_builder.CreateShape(shape_props_W)

                            bar_placement_util1 = BarShapePlacementUtil()
                            bar_placement_util1.add_shape(0, shape)

                            offset_vector_pnt1 = AllplanGeo.Vector2D(pnt1, AllplanGeo.Point2D(pnt1.X + bar_diameter / 2. + self.W_long_diameter / 2., pnt1.Y))
                            offset_vector_pnt2 = AllplanGeo.Vector2D(pnt2, AllplanGeo.Point2D(pnt2.X + bar_diameter / 2. + self.W_long_diameter / 2., pnt2.Y))

                            j = 0
                            # first pnt corner
                            if self.stirrup_W_hook_start_length > 0:
                                j = 1
                                if abs(self.stirrup_W_hook_start_angle_open) > 90:
                                    j += 1
                                res_pnt = bar_placement_util1.get_placement_in_corner(0, j, self.W_long_diameter, RotationAngles(0, 0, 0))
                                corner_pnt1 = res_pnt
                                offset_vector_pnt1 = AllplanGeo.Vector2D(AllplanGeo.Point2D(corner_pnt1), pnt1)

                            # second pnt corner
                            if self.stirrup_W_hook_end_length > 0:
                                res_pnt = bar_placement_util1.get_placement_in_corner(0, j + 1, self.W_long_diameter, RotationAngles(0, 0, 0))
                                corner_pnt2 = res_pnt
                                offset_vector_pnt2 = AllplanGeo.Vector2D(AllplanGeo.Point2D(corner_pnt2), pnt2)

                            shape_builder = AllplanReinf.ReinforcementShapeBuilder()

                            pnt1 = pnt1 + offset_vector_pnt1 # top left
                            pnt2 = pnt2 + offset_vector_pnt2 # top right

                            shape_builder.AddPoints([
                                                    (pnt1, 0),
                                                    (pnt2, 0),
                                                    (0)
                                                    ])

                            if self.stirrup_W_hook_start_length > 0:
                                shape_builder.SetHookStart(self.stirrup_W_hook_start_length, self.stirrup_W_hook_start_angle_open, AllplanReinf.HookType.eStirrup)
                            if self.stirrup_W_hook_end_length > 0:
                                shape_builder.SetHookEnd(self.stirrup_W_hook_end_length, self.stirrup_W_hook_end_angle_open, AllplanReinf.HookType.eStirrup)

                            shape = shape_builder.CreateShape(shape_props_W)

                            shapes.append(shape)
                    else:
                        #Closed stirrup
                        for i in range(0, self.W_long_rebars_count, 1):
                            shape_builder = AllplanReinf.ReinforcementShapeBuilder()

                            pnt1 = top_left_long_rebar_pnt_hor + direction_top_l_to_r * (hor_distance2 * i) # top left
                            pnt2 = top_left_long_rebar_pnt_hor + direction_top_l_to_r * (hor_distance2 * (i + 2)) # top right
                            pnt3 = bottom_left_long_rebar_pnt_hor + direction_bot_l_to_r * (hor_distance1 * i) # bottom left
                            pnt4 = bottom_left_long_rebar_pnt_hor + direction_bot_l_to_r * (hor_distance1 * (i + 2)) # bottom right

                            shape_builder.AddPoints([
                                                        (pnt2, 0),
                                                        (pnt1, 0),
                                                        (pnt3, 0),
                                                        (pnt4, 0),
                                                        (pnt2, 0),
                                                        (0)
                                                        ])

                            if self.stirrup_W_hook_start_length > 0:
                                shape_builder.SetHookStart(
                                    self.stirrup_W_hook_start_length, self.stirrup_W_hook_start_angle_closed, AllplanReinf.HookType.eStirrup)
                            if self.stirrup_W_hook_end_length > 0:
                                shape_builder.SetHookEnd(self.stirrup_W_hook_end_length, self.stirrup_W_hook_end_angle_closed, AllplanReinf.HookType.eStirrup)

                            shape = shape_builder.CreateStirrup(shape_props_W,
                                                                stirrup_type)
                            bar_placement_util1 = BarShapePlacementUtil()
                            bar_placement_util1.add_shape(0, shape)
                            j = 0
                            if self.stirrup_W_hook_start_length > 0:
                                j = 1
                                if abs(self.stirrup_W_hook_start_angle_closed) > 0 <= 90:
                                    j -= 1
                                if abs(self.stirrup_W_hook_start_angle_closed) > 90:
                                    j += 1
                            # top_left corner
                            res_pnt = bar_placement_util1.get_placement_in_corner(0, j + 2, self.W_long_diameter, RotationAngles(0, 0, 0))
                            top_left_pnt1 = res_pnt
                            offset_vector_pnt1 = AllplanGeo.Vector2D(AllplanGeo.Point2D(top_left_pnt1), pnt1)

                            # top_right corner
                            res_pnt = bar_placement_util1.get_placement_in_corner(0, j + 1, self.W_long_diameter, RotationAngles(0, 0, 0))
                            top_right_pnt1 = res_pnt
                            offset_vector_pnt2 = AllplanGeo.Vector2D(AllplanGeo.Point2D(top_right_pnt1), pnt2)

                            # bottom_left corner
                            res_pnt = bar_placement_util1.get_placement_in_corner(0, j + 3, self.W_long_diameter, RotationAngles(0, 0, 0))
                            bottom_left_pnt1 = res_pnt
                            offset_vector_pnt3 = AllplanGeo.Vector2D(AllplanGeo.Point2D(bottom_left_pnt1), pnt3)

                            # bottom_right corner
                            res_pnt = bar_placement_util1.get_placement_in_corner(0, j + 4, self.W_long_diameter, RotationAngles(0, 0, 0))
                            bottom_right_pnt1 = res_pnt
                            offset_vector_pnt4 = AllplanGeo.Vector2D(AllplanGeo.Point2D(bottom_right_pnt1), pnt4)

                            shape_builder = AllplanReinf.ReinforcementShapeBuilder()

                            pnt1 = pnt1 + offset_vector_pnt1 # top left
                            pnt2 = pnt2 + offset_vector_pnt2 # top right
                            pnt3 = pnt3 + offset_vector_pnt3 # bottom left
                            pnt4 = pnt4 + offset_vector_pnt4 # bottom right

                            shape_builder.AddPoints([
                                                        (pnt2, 0),
                                                        (pnt1, 0),
                                                        (pnt3, 0),
                                                        (pnt4, 0),
                                                        (pnt2, 0),
                                                        (0)
                                                        ])

                            if self.stirrup_W_hook_start_length > 0:
                                shape_builder.SetHookStart(
                                    self.stirrup_W_hook_start_length, self.stirrup_W_hook_start_angle_closed, AllplanReinf.HookType.eStirrup)
                            if self.stirrup_W_hook_end_length > 0:
                                shape_builder.SetHookEnd(self.stirrup_W_hook_end_length, self.stirrup_W_hook_end_angle_closed, AllplanReinf.HookType.eStirrup)

                            shape = shape_builder.CreateStirrup(shape_props_W,
                                                                stirrup_type)

                            shapes.append(shape)
                # end of inner shape along width if statement

                # Inner shape along length
                if self.L_long_rebars_count > 0:
                    shape_props_L = ReinforcementShapeProperties.rebar(bar_diameter, self.stirrup_L_bending_roller, self.general_steel_grade,
                                                                        self.general_concrete_grade, AllplanReinf.BendingShapeType.LongitudinalBar)
                    if self.L_long_rebars_count % 2 == 1:
                        #Open stirrup
                        count = self.L_long_rebars_count
                        if self.L_long_rebars_count == 1:
                            count += 1
                        for i in range(1, count, 2):
                            shape_builder = AllplanReinf.ReinforcementShapeBuilder()

                            if self.L_long_rebars_count == 1:
                                pnt1 = bottom_left_long_rebar_pnt_vert + direction_left_bot_to_top * ver_distance1 * i # left
                                pnt2 = bottom_right_long_rebar_pnt_vert + direction_right_bot_to_top * ver_distance2 * i # right
                            else:
                                pnt1 = bottom_left_long_rebar_pnt_vert + direction_left_bot_to_top * ver_distance1 * (i+1) # left
                                pnt2 = bottom_right_long_rebar_pnt_vert + direction_right_bot_to_top * ver_distance2 * (i+1) # right

                            shape_builder.AddPoints([
                                                    (pnt2, 0),
                                                    (pnt1, 0),
                                                    (0)
                                                    ])

                            if self.stirrup_L_hook_start_length > 0:
                                shape_builder.SetHookStart(self.stirrup_L_hook_start_length, self.stirrup_L_hook_start_angle_open, AllplanReinf.HookType.eStirrup)
                            if self.stirrup_L_hook_end_length > 0:
                                shape_builder.SetHookEnd(self.stirrup_L_hook_end_length, self.stirrup_L_hook_end_angle_open, AllplanReinf.HookType.eStirrup)

                            shape = shape_builder.CreateShape(shape_props_L)

                            bar_placement_util1 = BarShapePlacementUtil()
                            bar_placement_util1.add_shape(0, shape)

                            offset_vector_pnt1 = AllplanGeo.Vector2D(pnt1, AllplanGeo.Point2D(pnt1.X, pnt1.Y + bar_diameter / 2. + self.L_long_diameter / 2.))
                            offset_vector_pnt2 = AllplanGeo.Vector2D(pnt2, AllplanGeo.Point2D(pnt2.X, pnt2.Y + bar_diameter / 2. + self.L_long_diameter / 2.))

                            j = 0
                            # first pnt corner
                            if self.stirrup_L_hook_start_length > 0:
                                j = 1
                                if abs(self.stirrup_L_hook_start_angle_open) > 90:
                                    j += 1
                                res_pnt = bar_placement_util1.get_placement_in_corner(0, j, self.L_long_diameter, RotationAngles(0, 0, 0))
                                corner_pnt2 = res_pnt
                                offset_vector_pnt2 = AllplanGeo.Vector2D(AllplanGeo.Point2D(corner_pnt2), pnt2)

                            # second pnt corner
                            if self.stirrup_L_hook_end_length > 0:
                                res_pnt = bar_placement_util1.get_placement_in_corner(0, j + 1, self.L_long_diameter, RotationAngles(0, 0, 0))
                                corner_pnt1 = res_pnt
                                offset_vector_pnt1 = AllplanGeo.Vector2D(AllplanGeo.Point2D(corner_pnt1), pnt1)

                            shape_builder = AllplanReinf.ReinforcementShapeBuilder()

                            pnt1 = pnt1 + offset_vector_pnt1 # top left
                            pnt2 = pnt2 + offset_vector_pnt2 # top right

                            shape_builder.AddPoints([
                                                    (pnt2, 0),
                                                    (pnt1, 0),
                                                    (0)
                                                    ])

                            if self.stirrup_L_hook_start_length > 0:
                                shape_builder.SetHookStart(self.stirrup_L_hook_start_length, self.stirrup_L_hook_start_angle_open, AllplanReinf.HookType.eStirrup)
                            if self.stirrup_L_hook_end_length > 0:
                                shape_builder.SetHookEnd(self.stirrup_L_hook_end_length, self.stirrup_L_hook_end_angle_open, AllplanReinf.HookType.eStirrup)

                            shape = shape_builder.CreateShape(shape_props_L)

                            shapes.append(shape)

                    else:
                        #Closed stirrup
                        for i in range(0, self.L_long_rebars_count, 1):
                            shape_builder = AllplanReinf.ReinforcementShapeBuilder()

                            pnt1 = bottom_left_long_rebar_pnt_vert + direction_left_bot_to_top * (ver_distance1 * i) # bottom left
                            pnt2 = bottom_left_long_rebar_pnt_vert + direction_left_bot_to_top * (ver_distance1 * (i + 2)) # top left
                            pnt3 = bottom_right_long_rebar_pnt_vert + direction_right_bot_to_top * (ver_distance2 * i) # bottom right
                            pnt4 = bottom_right_long_rebar_pnt_vert + direction_right_bot_to_top * (ver_distance2 * (i + 2)) # top right

                            shape_builder.AddPoints([
                                                        (pnt4, 0),
                                                        (pnt2, 0),
                                                        (pnt1, 0),
                                                        (pnt3, 0),
                                                        (pnt4, 0),
                                                        (0)
                                                        ])

                            if self.stirrup_L_hook_start_length > 0:
                                shape_builder.SetHookStart(self.stirrup_L_hook_start_length,
                                    self.stirrup_L_hook_start_angle_closed, AllplanReinf.HookType.eStirrup)
                            if self.stirrup_L_hook_end_length > 0:
                                shape_builder.SetHookEnd(self.stirrup_L_hook_end_length, self.stirrup_L_hook_end_angle_closed, AllplanReinf.HookType.eStirrup)

                            shape = shape_builder.CreateStirrup(shape_props_L,
                                                                stirrup_type)
                            bar_placement_util1 = BarShapePlacementUtil()
                            bar_placement_util1.add_shape(0, shape)
                            j = 0
                            if self.stirrup_L_hook_start_length > 0:
                                j = 1
                                if abs(self.stirrup_L_hook_start_angle_closed) > 0 <= 90:
                                    j -= 1
                                if abs(self.stirrup_L_hook_start_angle_closed) > 90:
                                    j += 1
                            # bottom_left corner
                            res_pnt = bar_placement_util1.get_placement_in_corner(0, j + 3, self.L_long_diameter, RotationAngles(0, 0, 0))
                            bottom_left_pnt1 = res_pnt
                            offset_vector_pnt1 = AllplanGeo.Vector2D(AllplanGeo.Point2D(bottom_left_pnt1), pnt1)

                            # top_left corner
                            res_pnt = bar_placement_util1.get_placement_in_corner(0, j + 2, self.L_long_diameter, RotationAngles(0, 0, 0))
                            top_left_pnt1 = res_pnt
                            offset_vector_pnt2 = AllplanGeo.Vector2D(AllplanGeo.Point2D(top_left_pnt1), pnt2)

                            # bottom_right corner
                            res_pnt = bar_placement_util1.get_placement_in_corner(0, j + 4, self.L_long_diameter, RotationAngles(0, 0, 0))
                            bottom_right_pnt1 = res_pnt
                            offset_vector_pnt3 = AllplanGeo.Vector2D(AllplanGeo.Point2D(bottom_right_pnt1), pnt3)

                            # top_right corner
                            res_pnt = bar_placement_util1.get_placement_in_corner(0, j + 1, self.L_long_diameter, RotationAngles(0, 0, 0))
                            top_right_pnt1 = res_pnt
                            offset_vector_pnt4 = AllplanGeo.Vector2D(AllplanGeo.Point2D(top_right_pnt1), pnt4)

                            shape_builder = AllplanReinf.ReinforcementShapeBuilder()

                            pnt1 = pnt1 + offset_vector_pnt1 # top left
                            pnt2 = pnt2 + offset_vector_pnt2 # top right
                            pnt3 = pnt3 + offset_vector_pnt3 # bottom left
                            pnt4 = pnt4 + offset_vector_pnt4 # bottom right

                            shape_builder.AddPoints([
                                                        (pnt4, 0),
                                                        (pnt2, 0),
                                                        (pnt1, 0),
                                                        (pnt3, 0),
                                                        (pnt4, 0),
                                                        (0)
                                                        ])

                            if self.stirrup_L_hook_start_length > 0:
                                shape_builder.SetHookStart(self.stirrup_L_hook_start_length,
                                    self.stirrup_L_hook_start_angle_closed, AllplanReinf.HookType.eStirrup)
                            if self.stirrup_L_hook_end_length > 0:
                                shape_builder.SetHookEnd(self.stirrup_L_hook_end_length,
                                    self.stirrup_L_hook_end_angle_closed, AllplanReinf.HookType.eStirrup)

                            shape = shape_builder.CreateStirrup(shape_props_L,
                                                                stirrup_type)

                            shapes.append(shape)
                # end of inner shape along length if statement

        return shapes

    def GetBendingRollerVector(self, shape, bending_roller):
        bendingRoller = shape.GetBendingRoller()
        bending_roller_vec = AllplanUtil.VecDoubleList()
        for roller in bendingRoller:
            bending_roller_vec.append(bending_roller)
        return bending_roller_vec

    def create_fixtures(self):
        if self.build_ele.TopPointFixtureCheckbox.value:
            height = self.height
            if self.include_head: height = height + self.column_head.height_head
            self.library_ele_list.append(self.create_library_element([self.width / 2, self.length / 2, height + self.top_fixture_offset_Z], self.top_fixture,
                                                                     self.top_fixture_angle_x, self.top_fixture_angle_y, self.top_fixture_angle_z))
        self.create_side_fixtures()
        return

    def _get_point_side_offset(self, point, side_elem, side_fixture_angle_z):
        _,_,_,gravity_point = AllplanGeo.CalcMass(self.polyhedron)
        x = gravity_point.X
        y = gravity_point.Y
        if side_elem == 0:
            x = 0
            if self.left_slope:
                left_angle = math.atan(self.left_slope / self.length)
                x = y * math.tan(left_angle)
                side_fixture_angle_z = side_fixture_angle_z - left_angle * 180 / math.pi
            side_fixture_angle_z += 90

        if side_elem == 1:
            x = self.width
            if self.right_slope:
                right_angle = math.atan(self.right_slope / self.length)
                x = x - y * math.tan(right_angle)
                side_fixture_angle_z = side_fixture_angle_z + right_angle * 180 / math.pi
            side_fixture_angle_z += 270
        if side_elem == 2:
            y = self.length
        if side_elem == 3:
            y = 0
            side_fixture_angle_z += 180

        x += point[0]
        y += point[1]

        end_point = []
        end_point.append(x)
        end_point.append(y)
        end_point.append(point[2])
        return end_point, side_fixture_angle_z


    def create_side_fixtures(self):
        if self.fixture_placement_method == 0:

            points = self._convert_to_points(self.custom_fixtures_data)
            '''points = []
            _,_,_,gravity_point = AllplanGeo.CalcMass(self.polyhedron)
            point = []
            point.append(gravity_point.X)
            point.append(gravity_point.Y)
            point.append(gravity_point.Z)
            points.append(point)'''
            print("points", points)
            side_fixture_angle_z = self.side_fixture2_angle_z
            for i in range(len(points)):
                new_point, angle_z = self._get_point_side_offset(points[i], self.custom_fixtures_data[i]["side_fixture_edge"], side_fixture_angle_z)
                print("new point: ", new_point)
                self.library_ele_list.append(self.create_library_element(new_point, self.fixture,
                                                                         self.side_fixture_angle_x, self.side_fixture_angle_y, angle_z))
        else:
            _,_,_,gravity_point = AllplanGeo.CalcMass(self.polyhedron)

            height = self.height
            if self.include_head: height = height + self.column_head.height_head
            z_offset1 = max(height / 4 + self.side_fixture_offset_Z, self.fixture_min_distance_between / 2)
            z_offset2 = max(height / 4 - self.side_fixture2_offset_Z, self.fixture_min_distance_between / 2)

            x = gravity_point.X
            y = gravity_point.Y

            if self.side_fixture_edge == 0:
                x = 0
                if self.left_slope:
                    left_angle = math.atan(self.left_slope / self.length)
                    x = y * math.tan(left_angle)
                    self.side_fixture_angle_z = self.side_fixture_angle_z - left_angle * 180 / math.pi
                    self.side_fixture2_angle_z = self.side_fixture2_angle_z - left_angle * 180 / math.pi
                self.side_fixture_angle_z += 90
                self.side_fixture2_angle_z += 90

            if self.side_fixture_edge == 1:
                x = self.width
                if self.right_slope:
                    right_angle = math.atan(self.right_slope / self.length)
                    x = x - y * math.tan(right_angle)
                    self.side_fixture_angle_z = self.side_fixture_angle_z + right_angle * 180 / math.pi
                    self.side_fixture2_angle_z = self.side_fixture2_angle_z + right_angle * 180 / math.pi
                self.side_fixture_angle_z += 270
                self.side_fixture2_angle_z += 270
            if self.side_fixture_edge == 2:
                y = self.length
            if self.side_fixture_edge == 3:
                y = 0
                self.side_fixture_angle_z += 180
                self.side_fixture2_angle_z += 180

            x += self.fixture_offset_X
            y += self.fixture_offset_Y

            z1 = gravity_point.Z + z_offset1
            z2 = gravity_point.Z - z_offset2
            if z1 > height - self.fixture_min_distance_to_edge: #if distance from fixture to edge greater than minimum value
                z1 = self.length - self.fixture_min_distance_to_edge
            if z2 < self.fixture_min_distance_to_edge: #if distance from fixture to edge greater than minimum value
                z2 = self.fixture_min_distance_to_edge

            if z1 - z2 < self.fixture_min_distance_between: #if distance between two fixtures greater than minimum value
                AllplanUtil.ShowMessageBox("Error in placement of fixtures", AllplanUtil.MB_OK)
                return

            point1 = [x, y, z1]
            point2 = [x, y, z2]
            if self.build_ele.PointFixtureCheckbox.value:
                self.library_ele_list.append(self.create_library_element(point1, self.fixture,
                                                                         self.side_fixture_angle_x, self.side_fixture_angle_y, self.side_fixture_angle_z))
            if self.build_ele.PointFixture2Checkbox.value:
                self.library_ele_list.append(self.create_library_element(point2, self.fixture2,
                                                                         self.side_fixture2_angle_x, self.side_fixture2_angle_y, self.side_fixture2_angle_z))

        return

    def _convert_to_points(self, custom_fixtures_data):
        points = []
        for fix_data in custom_fixtures_data:
            point = []
            point.append(fix_data["offset_x"])
            point.append(fix_data["offset_y"])
            point.append(fix_data["offset_z"])
            points.append(point)
        return points

    def create_library_element(self, point, fixture, angle_x, angle_y, angle_z):
        placement_mat = RotationAngles(angle_x, angle_y, angle_z).get_rotation_matrix()
        placement_mat.SetTranslation(AllplanGeo.Vector3D(point[0], point[1], point[2]))

        lib_ele_prop = AllplanBasisElements.LibraryElementProperties(fixture.GetPath(), fixture.GetGroup(), fixture.GetElement(),
                                                                        AllplanBasisElements.LibraryElementType.eFixture, placement_mat)

        return AllplanBasisElements.LibraryElement(lib_ele_prop)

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
