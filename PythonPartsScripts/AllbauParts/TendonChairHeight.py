# Initial development – Allbau Software GmbH, http://www.allplan-tools.de

import webbrowser
from .part_version import *

import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_IFW_Input as AllplanIFW
import NemAll_Python_IFW_ElementAdapter as AllplanElementAdapter
import NemAll_Python_AllplanSettings as AllplanSettings

from BuildingElementPaletteService import BuildingElementPaletteService
from BuildingElementService import BuildingElementService
from PythonPart import View2D3D, PythonPart
from BuildingElementListService import BuildingElementListService

from AllbauLibrary.StdReinfShapeBuilder.RotationAngles import RotationAngles

from .ConvertToFeetInches import ConvertToFeetInches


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

    return TendonChairHeight(coord_input, pyp_path, str_table_service, build_ele_list, build_ele_composite, control_props_list, modify_uuid_list)


class TendonChairHeight():
    def __init__(self, coord_input, pyp_path, str_table_service, build_ele_list, build_ele_composite, control_props_list, modify_uuid_list):
        self.is_select_tendon_placement  = False

        self.coord_input       = coord_input
        self.pyp_path          = pyp_path
        self.str_table_service = str_table_service
        self.model_ele_list    = []
        self.build_ele_service = BuildingElementService()


        self.build_ele_list      = build_ele_list
        self.build_ele_composite = build_ele_composite
        self.control_props_list  = control_props_list
        self.modify_uuid_list    = modify_uuid_list
        
        self.palette_service = BuildingElementPaletteService(self.build_ele_list, self.build_ele_composite,
                                                             "",
                                                             self.control_props_list, "TendonChairHeightInteractor")

        self.palette_service.show_palette("TendonChairHeightInteractor")
        self.com_prop = AllplanBaseElements.CommonProperties()

        self.build_ele = self.build_ele_list[0]
        
        self.coord_input.InitFirstElementInput(AllplanIFW.InputStringConvert("Select tendon placement PythonPart"))
        pythonpart_query     = AllplanIFW.QueryTypeID(AllplanElementAdapter.PythonPart_TypeUUID)
        sub_pythonpart_query = AllplanIFW.QueryTypeID(AllplanElementAdapter.SubPythonPart_TypeUUID)
        sel_query = AllplanIFW.SelectionQuery([pythonpart_query, sub_pythonpart_query])
        self.element_filter = AllplanIFW.ElementSelectFilterSetting(sel_query, True)

        self.create_element()

    def modify_element_property(self, page, name, value):
        """
        Modify property of element

        Args:
            page:   the page of the property
            name:   the name of the property.
            value:  new value for property.
        """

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

        #if selection of line is canceled
        if self.is_select_tendon_placement:
            self.is_select_tendon_placement = False
            return False

        #if dialog is canceled
        if len(self.model_ele_list) > 0:
            if self.build_ele_list[0].CreatePythonPart.value:
                pythonpart = PythonPart("TendonChairHeight",
                                        parameter_list = BuildingElementListService.get_params_list(self.build_ele_list),
                                        hash_value     = BuildingElementListService.get_hash(self.build_ele_list),
                                        python_file    = self.build_ele_list[0].pyp_file_name,
                                        views          = [View2D3D(self.model_ele_list)],
                                        matrix         = AllplanGeo.Matrix3D())

                AllplanBaseElements.CreateElements(self.coord_input.GetInputViewDocument(),
                                                    AllplanGeo.Matrix3D(),
                                                    pythonpart.create(), self.modify_uuid_list, None)
            else:
                AllplanBaseElements.CreateElements(self.coord_input.GetInputViewDocument(),
                                                    AllplanGeo.Matrix3D(),
                                                    self.model_ele_list, self.modify_uuid_list, None)

        self.palette_service.close_palette()
        return True

    def on_preview_draw(self):
        """
        Handles the preview draw event
        """
        self.draw_preview()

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
        if self.is_select_tendon_placement:
            self.select_tendon_placement(mouse_msg, pnt, msg_info)
            self.create_element()

        self.draw_preview()
        return True

    def select_tendon_placement(self, mouse_msg, pnt, msg_info):
        self.coord_input.SelectElement(mouse_msg, pnt, msg_info, True, True, True, self.element_filter)
        self.python_part = self.coord_input.GetSelectedElement()

        if self.coord_input.IsMouseMove(mouse_msg) or self.python_part.IsNull():
            return True
        self.is_select_tendon_placement = False

        success, name, parameter = AllplanBaseElements.PythonPartService.GetParameter(self.python_part)

        build_ele_service = BuildingElementService()
        result, build_ele_script, build_ele_list, control_props_list, build_ele_composite, part_name, file_name = \
            build_ele_service.read_data_from_pyp(name, self.str_table_service.str_table, False, 
                                                      self.str_table_service.material_str_table)
        BuildingElementListService.read_fav_data(parameter, build_ele_list)

        self.build_ele.SelectedPlacementSpline.value.Clear()
        self.build_ele.SelectedPlacementSpline.value += build_ele_list[0].PlacementSpline.value
        self.palette_service.update_palette(-1, True)
        return True

    def create_element(self):
        try:
            self.create()
        except Exception:
            return

    def draw_preview(self):
        AllplanBaseElements.DrawElementPreview(self.coord_input.GetInputViewDocument(),
                                            AllplanGeo.Matrix3D(),
                                            self.model_ele_list, False, None)
        return

    def __create_model_element__(self, input_pnt):
        self.create()

    def create(self):
        """
        Main method for creating chair heights
        """
        if len(self.build_ele.SelectedPlacementSpline.value.Points) == 0:
            return
        self.model_ele_list = []
        text_prop = self.create_text_prop()

        support_length = self.build_ele.SupportLength.value
        support_offset = self.build_ele.SupportOffset.value
        text_offset    = self.build_ele.TextOffset.value
        orientation    = self.build_ele.OrientationRadioButton.value
        zone_number    = self.build_ele.ZoneNumber.value

        spline = self.polyline2spline(self.build_ele.SelectedPlacementSpline.value)
        
        bb, _ = AllplanGeo.CalcMinMax(spline)
        placement_length = self.get_placement_length(bb, orientation)
        line2D_direction = self.get_line2D_vector(orientation)
        line2D_direction.Normalize(support_length / 2.)
        
        acc = 0.0
        for i in range(0, zone_number):
            use_spacing = getattr(self.build_ele, "ZoneUseSpacing" + str(i + 1)).value
            lines_number = getattr(self.build_ele, "ZoneNumberOfLines" + str(i + 1)).value
            lines_spacing = getattr(self.build_ele, "ZoneSpacing" + str(i + 1)).value
            if not use_spacing:
                chairs_number = getattr(self.build_ele, "ZoneNumberChairs" + str(i + 1)).value
                zone_length = getattr(self.build_ele, "ZoneLength" + str(i + 1)).value
                lines_number, lines_spacing = self.calc_lines_spacing_by_zone_length(chairs_number, zone_length)
            for j in range(0, lines_number):
                acc += lines_spacing
                spacing_direction = self.get_direction_vector(orientation)
                spacing_direction.Normalize(acc)
                if acc <= placement_length:
                    # calc placement point
                    support_center_point = self.calc_support_center_point(spline, spacing_direction)
                    support_center_point2D = AllplanGeo.Point2D(support_center_point)

                    # move point on offset
                    support_offset_direction = AllplanGeo.Vector2D(line2D_direction)
                    support_offset_direction.Normalize(support_offset)
                    support_center_point2D = support_center_point2D + support_offset_direction

                    # create 2D line
                    line2D = AllplanGeo.Line2D(support_center_point2D + line2D_direction, support_center_point2D - line2D_direction)
                    self.model_ele_list.append(AllplanBasisElements.ModelElement2D(self.com_prop, line2D))

                    # create label
                    after_point = 2
                    height = support_center_point.Z
                    if AllplanSettings.ImperialUnitService.IsImperialUnit():
                        height = ConvertToFeetInches(height, after_point)
                    else:
                        height = str(round(height, after_point))

                    text_offset_vector = AllplanGeo.Vector2D(spacing_direction)
                    text_offset_vector.Normalize(text_offset)
                    support_label = AllplanBasisElements.TextElement(self.com_prop, text_prop, height, support_center_point2D + text_offset_vector)
                    self.model_ele_list.append(support_label)
                else:
                    break


        return

    def get_direction_vector(self, orientation):
        if orientation == 0:
            return AllplanGeo.Vector3D(1, 0, 0)
        elif orientation == 1:
            return AllplanGeo.Vector3D(0, 1, 0)
        else:
            return AllplanGeo.Vector3D()

    def get_line2D_vector(self, orientation):
        if orientation == 0:
            return AllplanGeo.Vector2D(0, 1)
        elif orientation == 1:
            return AllplanGeo.Vector2D(1, 0)
        else:
            return AllplanGeo.Vector2D()

    def get_placement_length(self, bb, orientation):
        if orientation == 0:
            return bb.GetSizeX()
        elif orientation == 1:
            return bb.GetSizeY()
        else:
            return 0.0

    def create_text_prop(self):
        text_prop = AllplanBasisElements.TextProperties()
        text_prop.Alignment = AllplanBasisElements.TextAlignment.eMiddleBottom
        text_prop.Font = self.build_ele.FontId.value
        text_prop.HasBackgroundColor = False
        
        text_angle = AllplanGeo.Angle()
        if self.build_ele.OrientationRadioButton.value == 0:
            text_angle.Deg = -90

        text_prop.TextAngle = text_angle
        return text_prop

    def calc_support_center_point(self, spline, spacing_direction):
        point = spline[0] + spacing_direction
        plane = AllplanGeo.Plane3D(point, spacing_direction)
        _, intersection_points = AllplanGeo.IntersectionCalculus(plane, spline, 0.001, 1)

        return intersection_points[0]

    def calc_lines_spacing_by_zone_length(self, chairs_number, zone_length):
        """
        Calculate lines spacing which is equally spaced in zone by zone length and chairs number

        Args:
            chairs_number:  the building element.
            zone_length:   event id of control.

        Returns:
            tuple of (number of chairs ,spacing of chairs inside zone)
        """
        line_spacing = zone_length if chairs_number == 1 else zone_length / chairs_number 

        return chairs_number, line_spacing

    def on_control_event(self, event_id):
        """
        On control event

        Args:
            build_ele:  the building element.
            event_id:   event id of control.

        Returns:
            True/False if palette refresh is necessary
        """
     
        APP_name = 'Chair heights'
        
        if event_id == 1000:
            print("event fired: ", event_id)
            webbrowser.open(chair_heights_youtube)
            return True
        elif event_id == 2000:
            print("event fired: ", event_id)
            webbrowser.open('mailto:' + email_address + '?subject=' + email_subject + APP_name + ' ' + chair_heights_version + '&body=' + email_body)
            return True
        
        if event_id == 2001: #SelectTendonPlacement button
            self.is_select_tendon_placement = True

        return True

    def polyline2spline(self, polyline3D):
        spline3D = AllplanGeo.Spline3D()
        for k in range(0, polyline3D.Count()):
            spline3D += polyline3D[k]
        return spline3D