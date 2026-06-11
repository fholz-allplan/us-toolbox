# Initial development – Allbau Software GmbH, http://www.allplan-tools.de

import math
import webbrowser
from .part_version import *

import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_IFW_Input as AllplanIFW

from BuildingElementPaletteService import BuildingElementPaletteService
from BuildingElementService import BuildingElementService
from PythonPart import View2D3D, PythonPart
from BuildingElementListService import BuildingElementListService

from AllbauLibrary.StdReinfShapeBuilder.RotationAngles import RotationAngles

from .TendonBarPlacementHelper import TendonBarPlacementHelper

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
    print("Check version")
    # Support all versions
    return True


# Method for element creation
def create_element(build_ele, doc):
    """
    Creation of element

    Args:
        build_ele: the building element.
        doc:       input document

    Returns:
            tuple  with created elements, handles and (otional) reinforcement.
    """

    # Delete unused arguments
    # del doc

    com_prop = AllplanBaseElements.CommonProperties()

    com_prop.GetGlobalProperties()

    poly = AllplanGeo.Polyline3D()
    poly += AllplanGeo.Point3D(0,0,0)
    poly += AllplanGeo.Point3D(0,0,1000)
    poly += AllplanGeo.Point3D(500,0,1000)
    poly += AllplanGeo.Point3D(500,500,2000)

    model_ele_list = [AllplanBasisElements.ModelElement3D(com_prop, poly)]
    return (model_ele_list, None, None)


def move_handle(build_ele, handle_prop, input_pnt, doc):
    """
    Modify the element geometry by handles

    Args:
        build_ele:  the building element.
        handle_prop handle properties
        input_pnt:  input point
        doc:        input document

    Returns:
            tuple  with created elements and handles
    """

    build_ele.change_property(handle_prop, input_pnt)

    return create_element(build_ele, doc)


def create_interactor(coord_input, pyp_path, show_pal_close_btn, str_table_service, build_ele_list, build_ele_composite, control_props_list, modify_uuid_list):
    """
    Create the interactor

    Args:
        coord_input:        coordinate input
        pyp_path:           path of the pyp file
        str_table_service:  string table service
    """

    return TendonPlacement(coord_input, pyp_path, str_table_service, build_ele_list, build_ele_composite, control_props_list, modify_uuid_list)


class TendonPlacement():
    def __init__(self, coord_input, pyp_path, str_table_service, build_ele_list, build_ele_composite, control_props_list, modify_uuid_list):
        self.is_select_point_for_move = False
        self.is_move_selected_point   = False
        self.enter_path_point         = False
        self.select_path_point        = False

        self.coord_input       = coord_input
        self.pyp_path          = pyp_path
        self.str_table_service = str_table_service
        self.first_point_input = True
        self.first_point       = AllplanGeo.Point3D()
        self.reinf_ele_list    = []
        self.model_ele_list    = []
        self.library_ele_list  = []
        self.preview_ele_list  = None
        self.build_ele_service = BuildingElementService()

        self.current_point     = AllplanGeo.Point3D()
        self.valid_input       = False
        self.b_use_input_pnt   = True

        self.build_ele_list      = build_ele_list
        self.build_ele_composite = build_ele_composite
        self.control_props_list  = control_props_list
        self.modify_uuid_list    = modify_uuid_list

        self.text_prop = self.create_text_prop()

        self.set_ui_default_values(self.build_ele_list)
        
        self.palette_service = BuildingElementPaletteService(self.build_ele_list, self.build_ele_composite,
                                                             "",
                                                             self.control_props_list, "TendonPlacementInteractor")

        self.palette_service.show_palette("TendonPlacementInteractor")
        self.com_prop = AllplanBaseElements.CommonProperties()

        self.build_ele = self.build_ele_list[0]

        self.create_element()

    def set_ui_default_values(self, build_ele_list):
        build_ele_list[0].ColorNumber0.value = "Black"
        build_ele_list[0].ColorNumber1.value = "Yellow"
        build_ele_list[0].ColorNumber2.value = "Blue"
        build_ele_list[0].ColorNumber3.value = "Green"
        build_ele_list[0].ColorNumber4.value = "Purple"
        build_ele_list[0].ColorNumber5.value = "Red"
        build_ele_list[0].ColorNumber6.value = "Orange"
        build_ele_list[0].ColorNumber7.value = "White"
        build_ele_list[0].ColorNumber8.value = "Silver"
        build_ele_list[0].ColorNumber9.value = "Brown"

    def modify_element_property(self, page, name, value):
        """
        Modify property of element

        Args:
            page:   the page of the property
            name:   the name of the property.
            value:  new value for property.
        """
        if name == 'CreatePythonPart' and value:
            self.build_ele.SaveSpline3D.value = 1
        update_palette = self.palette_service.modify_element_property(page, name, value)

        if update_palette:
            self.palette_service.update_palette(-1, False)

        self.create_element()
    
    def on_cancel_function(self):
        """
        Check for input function cancel in case of ESC

        Returns:
            True/False for success.
        """

        #if entering of point is canceled
        if self.valid_input and self.enter_path_point:
            self.create_element()
            self.palette_service.update_palette(-1, True)
            self.enter_path_point = False
            return False

        #if selection of line is canceled
        if self.select_path_point:
            self.select_path_point = False
            return False

        #if selection of point is canceled
        if self.valid_input and self.is_select_point_for_move:
            self.create_element()
            self.is_select_point_for_move = False
            self.is_move_selected_point = False
            return False

        #if moving of point is canceled
        if self.valid_input and self.is_move_selected_point:
            self.is_select_point_for_move = False
            self.is_move_selected_point = False

            spline = self.build_ele_list[0].PlacementSpline.value
            spline[self.selected_point_index] = self.old_point

            self.create_element()
            return False

        #if dialog is canceled
        if len(self.reinf_ele_list) > 0:
            if self.build_ele_list[0].CreatePythonPart.value:
                ele_list = self.preview_spline
                ele_list.extend(self.model_ele_list)
                pythonpart = PythonPart("TendonPlacement",
                                        parameter_list  = BuildingElementListService.get_params_list(self.build_ele_list),
                                        hash_value      = BuildingElementListService.get_hash(self.build_ele_list),
                                        python_file     = self.build_ele_list[0].pyp_file_name,
                                        views           = [View2D3D(ele_list)],
                                        matrix          = AllplanGeo.Matrix3D(),
                                        reinforcement   = self.reinf_ele_list,
                                        library_elements= self.library_ele_list)

                AllplanBaseElements.CreateElements(self.coord_input.GetInputViewDocument(),
                                                    AllplanGeo.Matrix3D(),
                                                    pythonpart.create(), self.modify_uuid_list, None)
            else:
                ele_list = self.preview_spline if self.build_ele_list[0].SaveSpline3D.value else []
                ele_list.extend(self.reinf_ele_list)
                ele_list.extend(self.library_ele_list)
                AllplanBaseElements.CreateElements(self.coord_input.GetInputViewDocument(),
                                                    AllplanGeo.Matrix3D(),
                                                    ele_list, self.modify_uuid_list, None)

        self.palette_service.close_palette()
        return True

    def on_preview_draw(self):
        """
        Handles the preview draw event
        """
        if self.first_point_input:
            return

        input_pnt = self.coord_input.GetCurrentPoint(self.first_point).GetPoint()
        self.draw_preview(input_pnt, False)

    def on_mouse_leave(self):
        """
        Handles the mouse leave event
        """
        self.on_preview_draw()

    def process_mouse_msg(self, mouse_msg, pnt, msg_info):
        """
        Process the mouse message event

        Args:
            mouse_msg:  the mouse message.
            pnt:        the input point in view coordinates
            msg_info:   additional message info.

        Returns:
            True/False for success.
        """
        if self.select_path_point:
            self.spline_selection(mouse_msg, pnt, msg_info)
            AllplanBaseElements.DrawElementPreview(self.coord_input.GetInputViewDocument(),
                                               AllplanGeo.Matrix3D(),
                                               self.model_ele_list, False, None)
            self.draw_preview(None, False)
            return True


        input_pnt = self.coord_input.GetInputPoint(mouse_msg, pnt, msg_info, self.current_point,
                                                   not self.first_point_input).GetPoint()
        self.draw_preview(input_pnt, self.enter_path_point)

        #draw preview if user move mouse to change point position
        if self.is_move_selected_point:
            self.preview_move_selected_point(input_pnt)

        if self.coord_input.IsMouseMove(mouse_msg):
            return True
        #----------------- Change to "Next point" input
        if self.first_point_input:
            self.first_point_input = False

        if self.enter_path_point:
            self.spline_creation(input_pnt)

        #if user click on a new position of selected point
        if self.is_move_selected_point:
            self.is_move_selected_point = False
            self.create_element()
            self.palette_service.update_palette(-1, True)
            self.draw_preview(None, False)

        #if user click on point of spline
        if self.is_select_point_for_move:
            self.select_point_for_move(input_pnt) #select this point and save its index
        
        return True

    def spline_creation(self, input_pnt):
        """
        Method for entering the points of placement spline
        """
        self.current_point = input_pnt
        self.build_ele_list[0].PlacementSpline.value += input_pnt
        if self.build_ele_list[0].PlacementSpline.value.Count() > 1:
            self.valid_input = True
        self.coord_input.InitNextPointInput(AllplanIFW.InputStringConvert("Next point"))
        self.palette_service.update_palette(-1, True)
        return

    def select_point_for_move(self, input_pnt):
        """
        Method for selecting the point of placement spline to move
        """
        spline = self.build_ele_list[0].PlacementSpline.value
        bb, _ = AllplanGeo.CalcMinMax(spline)
        tolerance = min(bb.GetSizeX() / 10, bb.GetSizeY() / 10)

        for i in range(spline.Count()):
            if self.equals_2D(spline[i], input_pnt, tolerance):
                self.old_point = spline[i]
                self.selected_point_index = i
                self.is_move_selected_point = True
                self.is_select_point_for_move = False

        return 

    def preview_move_selected_point(self, input_pnt):
        """
        Method for preview moving of selected point of placement spline
        """
        spline = self.build_ele_list[0].PlacementSpline.value
        input_pnt.Z = spline[self.selected_point_index].Z   # save Z coord of old point
        spline[self.selected_point_index] = input_pnt
        spline[self.selected_point_index] = input_pnt
        return 

    def spline_selection(self, mouse_msg, pnt, msg_info):
        """
        Method for selection of placement spline
        """
        self.coord_input.SelectElement(mouse_msg, pnt, msg_info, True, True, True)

        if self.coord_input.IsMouseMove(mouse_msg):
            return True

        geo_ele = self.coord_input.GetSelectedGeometryElement()
        if not geo_ele:
            return True

        geo_type = str(geo_ele)
        geo_type = geo_type[0 : geo_type.find("(")]
        if geo_type == "Spline3D":
            self.build_ele_list[0].PlacementSpline.value.Clear()
            for k in range(0, geo_ele.Count()):
                self.build_ele_list[0].PlacementSpline.value += geo_ele[k]
            self.create_element()

        if geo_type == "Spline2D":
            self.build_ele_list[0].PlacementSpline.value.Clear()
            for k in range(0, geo_ele.Count()):
                self.build_ele_list[0].PlacementSpline.value += AllplanGeo.Point3D(geo_ele[k].X, geo_ele[k].Y, 0.0)
            self.create_element()

        if geo_type == "Polyline3D" or geo_type == "Line3D":
            self.build_ele_list[0].PlacementSpline.value.Clear()
            self.build_ele_list[0].PlacementSpline.value += geo_ele
            self.create_element()

        if geo_type == "Polyline2D":
            self.build_ele_list[0].PlacementSpline.value.Clear()
            for k in range(0, geo_ele.Count()):
                self.build_ele_list[0].PlacementSpline.value += AllplanGeo.Point3D(geo_ele[k].X, geo_ele[k].Y, 0.0)
            self.create_element()

        if geo_type == "Line2D":
            self.build_ele_list[0].PlacementSpline.value.Clear()
            self.build_ele_list[0].PlacementSpline.value += AllplanGeo.Point3D(geo_ele.GetStartPoint().X, geo_ele.GetStartPoint().Y, 0.0)
            self.build_ele_list[0].PlacementSpline.value += AllplanGeo.Point3D(geo_ele.GetEndPoint().X, geo_ele.GetEndPoint().Y, 0.0)
            self.create_element()

        self.palette_service.update_palette(-1, True)
        return True

    def create_element(self):
        _dmmy_pnt = AllplanGeo.Point3D()
        self.b_use_input_pnt = False
        try:
            self.create()
        except Exception:
            return

    def draw_preview(self, input_pnt, b_use_input_pnt):
        if self.build_ele_list[0].PlacementSpline.value.Count() < 1:
            return

        if b_use_input_pnt == True:
            self.b_use_input_pnt = True
        else:
            self.b_use_input_pnt = False

        self.__create_line_preview__(input_pnt)

        self.preview = []
        ele_list = []
        ele_list.extend(self.reinf_ele_list)
        ele_list.extend(self.library_ele_list)
        ele_list.extend(self.preview_spline)

        if self.build_ele_list[0].PreviewNumberAndCrossSign.value:
            ele_list.extend(self.create_cross_signs_and_labels_for_points())

        for ele in ele_list:
            self.preview.append(ele)
        AllplanBaseElements.DrawElementPreview(self.coord_input.GetInputViewDocument(),
                                               AllplanGeo.Matrix3D(),
                                               self.preview, False, None)

    def __create_line_preview__(self, input_pnt):
        if self.build_ele_list[0].PlacementSpline.value.Count() >= 1: # polyline could be created
            spline = self.polyline2spline(self.build_ele.PlacementSpline.value)

            if self.b_use_input_pnt == True:
                spline += input_pnt
        
            spline = AllplanGeo.Move(spline, AllplanGeo.Vector3D(0, 0, self.build_ele.StartZOffset.value))

            elems = []
            elems.append(AllplanBasisElements.ModelElement3D(self.com_prop, spline))
            self.preview_spline = elems
            return
        
    def create_cross_signs_and_labels_for_points(self):
        cross_signs = []
        point_labels = []
        spline = self.build_ele_list[0].PlacementSpline.value
        bb, _ = AllplanGeo.CalcMinMax(spline)
        sign_length = min(bb.GetSizeX() / 10, bb.GetSizeY() / 10)

        for k in range(0, spline.Count()):
            line = AllplanGeo.Line3D(spline[k] + AllplanGeo.Vector3D(0, -sign_length, 0), spline[k] + AllplanGeo.Vector3D(0, sign_length, 0))
            cross_signs.append(AllplanBasisElements.ModelElement3D(self.com_prop, line))
            line = AllplanGeo.Line3D(spline[k] + AllplanGeo.Vector3D(-sign_length, 0, 0), spline[k] + AllplanGeo.Vector3D(sign_length, 0, 0))
            cross_signs.append(AllplanBasisElements.ModelElement3D(self.com_prop, line))

            point_label = AllplanBasisElements.TextElement(self.com_prop, self.text_prop, str(k + 1), AllplanGeo.Point2D(spline[k] + AllplanGeo.Vector3D(0, sign_length * 1.1, 0)))
            point_labels.append(point_label)
            if self.build_ele_list[0].SavePointNumber.value:
                self.model_ele_list.append(point_label)

        return cross_signs + point_labels

    def __create_model_element__(self, input_pnt):
        self.create()

    def create(self):
        """
        Main method for creating the reinforcement
        """
        if len(self.build_ele_list[0].PlacementSpline.value.Points) == 0:
            return
        spline = self.polyline2spline(self.build_ele_list[0].PlacementSpline.value)
        
        spline = AllplanGeo.Move(spline, AllplanGeo.Vector3D(0, 0, self.build_ele.StartZOffset.value))

        self.model_ele_list = []
        self.reinf_ele_list = []
        self.library_ele_list = []

        diameter       = self.build_ele.RebarDiameter.value
        concrete_grade = self.build_ele.ReinfConcreteGrade.value
        steel_grade    = self.build_ele.ReinfSteelGrade.value
        points_number  = self.build_ele.PointsNumber.value

        count   = 1
        spacing = self.build_ele.TendonsSpacing.value
        direction = self.get_direction_vector(self.build_ele.DirectionRadioButton.value)

        #create bar placement
        helper = TendonBarPlacementHelper()
        if self.build_ele_list[0].TendonsSeriesCheckbox.value:
            count = self.build_ele.TendonsCount.value
            placements = helper.create_series_tendon_bar_placement(spline, diameter, concrete_grade, steel_grade, 1, count, spacing, direction, points_number)
        else:
            placements = helper.create_single_tendon_bar_placement(spline, diameter, concrete_grade, steel_grade, 1, points_number)

        #create attributes for placement
        tendon_length = 0
        tendon_length += AllplanGeo.CalcLength(spline)
        stressing_length = self.build_ele.StressingLength.value
        if self.build_ele.LiveAnchorCheckbox.value and stressing_length:
            if self.build_ele.LiveEndRadioButton.value == 0 or self.build_ele.LiveEndRadioButton.value == 1:
                tendon_length += stressing_length
            else:
                tendon_length += stressing_length * 2
        _update_palette = self.palette_service.modify_element_property(0, 'TendonLength', tendon_length)

        for i, placement in enumerate(placements):
            attr_list = []
            if self.build_ele_list[0].TendonsSeriesCheckbox.value:
                attr_list = self.create_attributes(placement, tendon_length, str(i + 1))
            else:
                attr_list = self.create_attributes(placement, tendon_length)
            attr_set_list = []
            attr_set_list.append(AllplanBaseElements.AttributeSet(attr_list))
            attributes = AllplanBaseElements.Attributes(attr_set_list)
            placement.SetAttributes(attributes)

        #create fixtures for all bar in placement
        splines = self.create_tendon_splines_array_for_fixtures(spline, count, spacing, direction)
        self.create_fixtures(splines)

        self.reinf_ele_list.extend(placements)
        return 

    def create_fixtures(self, splines):
        for spline in splines:
            if len(spline.Points) < 2:
                return
        
            last_index = len(spline.Points) - 1
            if self.build_ele.LiveEndRadioButton.value == 0:
                self.create_live_anchor(spline[0])
                self.create_dead_anchor(spline[last_index])
            elif self.build_ele.LiveEndRadioButton.value == 1:
                self.create_dead_anchor(spline[0])
                self.create_live_anchor(spline[last_index])
            else:
                self.create_live_anchor(spline[0])
                self.create_live_anchor(spline[last_index])

        return 

    def create_live_anchor(self, point):
        if self.build_ele.LiveAnchorCheckbox.value:
            live_fixture = self.build_ele.LiveAnchorFixture.value
            angle_x = self.build_ele.RotationAngleXLiveAnchorFixture.value
            angle_y = self.build_ele.RotationAngleYLiveAnchorFixture.value
            angle_z = self.build_ele.RotationAngleZLiveAnchorFixture.value
            self.library_ele_list.append(self.create_library_element(point, live_fixture, angle_x, angle_y, angle_z))
        return
    
    def create_dead_anchor(self, point):
        if self.build_ele.DeadAnchorCheckbox.value:
            dead_fixture = self.build_ele.DeadAnchorFixture.value
            angle_x = self.build_ele.RotationAngleXDeadAnchorFixture.value
            angle_y = self.build_ele.RotationAngleYDeadAnchorFixture.value
            angle_z = self.build_ele.RotationAngleZDeadAnchorFixture.value
            self.library_ele_list.append(self.create_library_element(point, dead_fixture, angle_x, angle_y, angle_z))
        return

    def create_library_element(self, point, fixture, angle_x, angle_y, angle_z):
        placement_mat = RotationAngles(angle_x, angle_y, angle_z).get_rotation_matrix()
        placement_mat.SetTranslation(AllplanGeo.Vector3D(point))

        lib_ele_prop = AllplanBasisElements.LibraryElementProperties(fixture.GetPath(), fixture.GetGroup(), fixture.GetElement(),
                                                                        AllplanBasisElements.LibraryElementType.eFixture, placement_mat)
        
        return AllplanBasisElements.LibraryElement(lib_ele_prop)

    def get_direction_vector(self, direction_radio_button):
        if direction_radio_button == 0:
            return AllplanGeo.Vector3D(1, 0, 0)
        elif direction_radio_button == 1:
            return AllplanGeo.Vector3D(0, 1, 0)
        else:
            return AllplanGeo.Vector3D(0, 0, 1)

    def create_tendon_splines_array_for_fixtures(self, spline, count, spacing, direction):
        splines = []
        for i in range(count):
            new_spline = AllplanGeo.Spline3D(spline)
            move_vector = AllplanGeo.Vector3D(direction)
            move_vector.Normalize(i * spacing)
            new_spline = AllplanGeo.Move(new_spline, move_vector)

            dist = -(count - 1) * spacing / 2.
            move_vector = AllplanGeo.Vector3D(direction)
            move_vector.Normalize(dist)
            new_spline = AllplanGeo.Move(new_spline, move_vector)
            splines.append(new_spline)

        return splines

    def create_attributes(self, placement, tendon_length, tendon_group = ""):
        """
        Create attributes for bar placement

        Args:
            placement: bar placement.
            tendon_length: tendon length.
            tendon_group: string value which contains index of specific bar placement(starting with 1).

        Returns:
            list of bar placement attributes
        """
        shape = placement.GetBendingShape()
        if self.build_ele_list[0].TendonsSeriesCheckbox.value:
            color_code_str = self.get_color_code_str(tendon_length, tendon_group)
        else:
            color_code_str = self.get_color_code_str(tendon_length)

        attr_list = []
        attr_list.append(AllplanBaseElements.AttributeString(507, getattr(self.build_ele, "TendonDesignation" + tendon_group).value))
        attr_list.append(AllplanBaseElements.AttributeInteger(1211, placement.GetBarCount()))
        attr_list.append(AllplanBaseElements.AttributeDouble(760, tendon_length))
        attr_list.append(AllplanBaseElements.AttributeString(501, str(shape.GetDiameter())))
        attr_list.append(AllplanBaseElements.AttributeString(502, str(shape.GetSteelGrade())))
        attr_list.append(AllplanBaseElements.AttributeString(503, color_code_str))
        attr_list.append(AllplanBaseElements.AttributeString(504, str(self.build_ele.BeginingElongation.value)))
        attr_list.append(AllplanBaseElements.AttributeString(505, str(self.build_ele.EndElongation.value)))

        return attr_list

    def get_color_code_str(self, tendon_length, tendon_group = ""):
        """
        Get color coding for specific tendon group

        Args:
            tendon_length: float value - length of tendon (Used for automatic calculation of color code).
            tendon_group: string value which contains index of specific bar placement(starting with 1).

        Returns:
            string value of color coding
        """
        color_code_str = ''

        if self.build_ele.AutoColorCode.value:
            color_code_str = self.calculate_color_code_by_length(tendon_length, tendon_group)
        else:
            if getattr(self.build_ele, "UseColorByNumber" + tendon_group).value:
                color_code_1 = getattr(self.build_ele, "ColorNumber" + str(getattr(self.build_ele, "ColorCodeNumberCombobox1" + tendon_group).value)).value
                color_code_2 = getattr(self.build_ele, "ColorNumber" + str(getattr(self.build_ele, "ColorCodeNumberCombobox2" + tendon_group).value)).value
                color_code_3 = getattr(self.build_ele, "ColorNumber" + str(getattr(self.build_ele, "ColorCodeNumberCombobox3" + tendon_group).value)).value
                
                if color_code_1 != '':
                    color_code_str += color_code_1 + ' '
                if color_code_2 != '':
                    color_code_str += color_code_2 + ' '
                if color_code_3 != '':
                    color_code_str += color_code_3 + ' '
            else:
                color_code_1 = getattr(self.build_ele, "ColorCodeCombobox1" + tendon_group).value
                color_code_2 = getattr(self.build_ele, "ColorCodeCombobox2" + tendon_group).value
                color_code_3 = getattr(self.build_ele, "ColorCodeCombobox3" + tendon_group).value

                if color_code_1 != 'None':
                    color_code_str += color_code_1 + ' '
                if color_code_2 != 'None':
                    color_code_str += color_code_2 + ' '
                if color_code_3 != 'None':
                    color_code_str += color_code_3 + ' '

        return color_code_str.rstrip()

    def calculate_color_code_by_length(self, tendon_length, tendon_group = ""):
        """
        Calculate automatically color code using tendon length value

        Args:
            tendon_length: float value - length of tendon (Used for automatic calculation of color code).

        Returns:
            string value of color coding
        """
        color_code_num_1 = 0
        color_code_num_2 = 0
        color_code_num_3 = 0

        feet_length = math.floor(tendon_length / (25.4 * 12))

        feet_length_str = str(feet_length)
        if len(feet_length_str) >= 3:
            color_code_num_1 = int(feet_length_str[0])
            color_code_num_2 = int(feet_length_str[1])
            color_code_num_3 = int(feet_length_str[2])
        elif len(feet_length_str) == 2:
            color_code_num_2 = int(feet_length_str[0])
            color_code_num_3 = int(feet_length_str[1])
        elif len(feet_length_str) == 1:
            color_code_num_3 = int(feet_length_str[0])

        self.change_color_coding_properties((color_code_num_1, color_code_num_2, color_code_num_3), tendon_group)

        color_code_1 = getattr(self.build_ele, "ColorNumber" + str(color_code_num_1)).value
        color_code_2 = getattr(self.build_ele, "ColorNumber" + str(color_code_num_2)).value
        color_code_3 = getattr(self.build_ele, "ColorNumber" + str(color_code_num_3)).value
        
        color_code_str = ""
        if color_code_1 != '':
            color_code_str += color_code_1 + ' '
        if color_code_2 != '':
            color_code_str += color_code_2 + ' '
        if color_code_3 != '':
            color_code_str += color_code_3 + ' '

        return color_code_str

    def change_color_coding_properties(self, color_code_numbers, tendon_group = ""):
        """
        Change build_ele color coding properties values based on new color code numbers

        Args:
            color_code_numbers: tuple of (first number, second number, third number) which color code consists of
        """
        color_code_num_1 = color_code_numbers[0]
        color_code_num_2 = color_code_numbers[1]
        color_code_num_3 = color_code_numbers[2]

        self.palette_service.modify_element_property(0, "ColorCodeNumberCombobox1" + tendon_group, color_code_num_1)
        self.palette_service.modify_element_property(0, "ColorCodeNumberCombobox2" + tendon_group, color_code_num_2)
        self.palette_service.modify_element_property(0, "ColorCodeNumberCombobox3" + tendon_group, color_code_num_3)

    def spline_elogation(self): 
        spline = self.polyline2spline(self.build_ele.PlacementSpline.value)
        begining_elongation = self.build_ele.BeginingElongation.value
        end_elongation = self.build_ele.EndElongation.value

        if begining_elongation != 0:
            vector = AllplanGeo.Vector3D(spline[1], spline[0])
            vector.Normalize(begining_elongation)
            start_point = spline[0] + vector
            spline.Insert(start_point, 0)

        if end_elongation != 0:
            last_index = len(spline.Points) - 1
            vector = AllplanGeo.Vector3D(spline[last_index - 1], spline[last_index])
            vector.Normalize(end_elongation)
            end_point = spline[last_index] + vector
            spline.Insert(end_point, last_index + 1)

        return spline

    def on_control_event(self, event_id):
        """
        On control event

        Args:
            build_ele:  the building element.
            event_id:   event id of control.

        Returns:
            True/False if palette refresh is necessary
        """
        
        if event_id == 2001: #EnterPath button
            self.enter_path_point = True
            self.select_path_point = False
            self.is_select_point_for_move = False
            self.clear()
        if event_id == 2002: #SelectPath button
            self.coord_input.InitFirstElementInput(AllplanIFW.InputStringConvert("Select element"))
            self.select_path_point = True
            self.enter_path_point = False
            self.is_select_point_for_move = False
            self.clear()
        if event_id == 2003: #MovePoint button
            self.is_select_point_for_move = True
            self.enter_path_point = False
            self.select_path_point = False


        APP_name = 'Tendon placement'
    
        if event_id == 1000:
            print("event fired: ", event_id)
            webbrowser.open(tendon_placement_youtube)
            return True
        elif event_id == 2000:
            print("event fired: ", event_id)
            webbrowser.open('mailto:' + email_address + '?subject=' + email_subject + APP_name + ' ' + tendon_placement_version + '&body=' + email_body)
            return True


        return True

    def clear(self):
        self.build_ele_list[0].PlacementSpline.value.Clear()
        self.model_ele_list = []
        self.reinf_ele_list = []
        self.library_ele_list = []
        self.palette_service.update_palette(-1, True)

    def polyline2spline(self, polyline3D):
        spline3D = AllplanGeo.Spline3D()
        for k in range(0, polyline3D.Count()):
            spline3D += polyline3D[k]
        return spline3D

    def equals_2D(self, point1, point2, tolerance):
        point1_2D = AllplanGeo.Point2D(point1)
        point2_2D = AllplanGeo.Point2D(point2)
        vect = AllplanGeo.Vector2D(point1_2D, point2_2D)
        distance = vect.GetLength()
        return distance <= tolerance

    def create_text_prop(self):
        text_prop = AllplanBasisElements.TextProperties()
        text_prop.Alignment = AllplanBasisElements.TextAlignment.eMiddleBottom
        text_prop.Font = 21
        text_prop.HasBackgroundColor = False
        text_prop.TextAngle = AllplanGeo.Angle()
        return text_prop