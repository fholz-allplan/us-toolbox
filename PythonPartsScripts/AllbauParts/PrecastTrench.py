# Initial development – Allbau Software GmbH, http://www.allplan-tools.de
import webbrowser
from .part_version import *

import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_IFW_Input as AllplanIFW
from .CrossSectionGenerator import CrossSectionGenerator

from BuildingElementPaletteService import BuildingElementPaletteService
from BuildingElementService import BuildingElementService
from PythonPart import View2D3D, PythonPart
from BuildingElementListService import BuildingElementListService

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

    #return PrecastTrench()
    return PrecastTrench(coord_input, pyp_path, str_table_service, build_ele_list, build_ele_composite, control_props_list, modify_uuid_list)


class PrecastTrench():
    def __init__(self, coord_input, pyp_path, str_table_service, build_ele_list, build_ele_composite, control_props_list, modify_uuid_list):
        self.enter_path_point    = False
        self.select_path_point   = False

        self.coord_input       = coord_input
        self.pyp_path          = pyp_path
        self.str_table_service = str_table_service
        self.first_point_input = True
        self.first_point       = AllplanGeo.Point3D()
        self.model_ele_list    = []
        self.preview_ele_list    = None
        self.build_ele_service = BuildingElementService()


        self.current_point     = AllplanGeo.Point3D()
        self.valid_input       = False
        self.b_use_input_pnt   = True

        self.build_ele_list      = build_ele_list
        self.build_ele_composite = build_ele_composite
        self.control_props_list  = control_props_list
        
        self.palette_service = BuildingElementPaletteService(self.build_ele_list, self.build_ele_composite,
                                                             "",
                                                             self.control_props_list, "PrecastTrenchInteractor")

        #load or set cross-section configuration
        self.csg = CrossSectionGenerator()
        if len(modify_uuid_list) == 0 or modify_uuid_list[0] == '00000000-0000-0000-0000-000000000000--0':
            self.load_config_and_update_palette()
        else:
            self.csg.cross_section_data = self.build_ele_list[0].CrossSectionData.value

        self.palette_service.show_palette("PrecastTrenchInteractor")
        self.com_prop = AllplanBaseElements.CommonProperties()

        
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

        #if entering of point is canceled
        if self.valid_input and self.enter_path_point:
            self.create_element()
            self.enter_path_point = False
            return False

        #if selection of line is canceled
        if self.select_path_point:
            self.select_path_point = False
            return False

        #if dialog is canceled
        if len(self.model_ele_list) > 0:
            ele_list = self.preview_ele_list if self.build_ele_list[0].SavePolyline3D.value else self.model_ele_list
            if self.build_ele_list[0].CreatePythonPart.value:
                pythonpart = PythonPart("PrecastTrench",
                                        parameter_list = BuildingElementListService.get_params_list(self.build_ele_list),
                                        hash_value     = BuildingElementListService.get_hash(self.build_ele_list),
                                        python_file    = self.build_ele_list[0].pyp_file_name,
                                        views          = [View2D3D(ele_list)],
                                        matrix          = AllplanGeo.Matrix3D())

                AllplanBaseElements.CreateElements(self.coord_input.GetInputViewDocument(),
                                                    AllplanGeo.Matrix3D(),
                                                    pythonpart.create(), [], None)
            else:
                AllplanBaseElements.CreateElements(self.coord_input.GetInputViewDocument(),
                                                    AllplanGeo.Matrix3D(),
                                                    ele_list, [], None)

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
            self.line_selection(mouse_msg, pnt, msg_info)
            AllplanBaseElements.DrawElementPreview(self.coord_input.GetInputViewDocument(),
                                               AllplanGeo.Matrix3D(),
                                               self.model_ele_list, False, None)
            return True


        input_pnt = self.coord_input.GetInputPoint(mouse_msg, pnt, msg_info, self.current_point,
                                                   not self.first_point_input).GetPoint()
        self.draw_preview(input_pnt, self.enter_path_point)

        if self.coord_input.IsMouseMove(mouse_msg):
            return True
        #----------------- Change to "Next point" input
        if self.first_point_input:
            self.first_point_input = False

        if self.enter_path_point:
            self.line_creation(input_pnt)
        
        return True

    def line_creation(self, input_pnt):
        """
        Method for entering the points of placement line
        """
        self.current_point = input_pnt
        self.build_ele_list[0].Polyline3D.value += input_pnt
        if self.build_ele_list[0].Polyline3D.value.Count() > 1:
            self.valid_input = True
        self.coord_input.InitNextPointInput(AllplanIFW.InputStringConvert("Next point"))
        self.palette_service.update_palette(-1, True)
        return

    def line_selection(self, mouse_msg, pnt, msg_info):
        """
        Method for selection of placement line
        """
        self.coord_input.SelectElement(mouse_msg, pnt, msg_info, True, True, True)

        if self.coord_input.IsMouseMove(mouse_msg):
            return True

        geo_ele = self.coord_input.GetSelectedGeometryElement()
        if not geo_ele:
            return True

        geo_type = str(geo_ele)
        geo_type = geo_type[0 : geo_type.find("(")]
        if geo_type == "Polyline3D" or geo_type == "Line3D":
            self.build_ele_list[0].Polyline3D.value.Clear()
            self.build_ele_list[0].Polyline3D.value += geo_ele
            self.create_element()

        if geo_type == "Polyline2D":
            self.build_ele_list[0].Polyline3D.value.Clear()
            for k in range(0, geo_ele.Count()):
                self.build_ele_list[0].Polyline3D.value += AllplanGeo.Point3D(geo_ele[k].X, geo_ele[k].Y, 0.0)
            self.create_element()

        if geo_type == "Line2D":
            self.build_ele_list[0].Polyline3D.value.Clear()
            self.build_ele_list[0].Polyline3D.value += AllplanGeo.Point3D(geo_ele.GetStartPoint().X, geo_ele.GetStartPoint().Y, 0.0)
            self.build_ele_list[0].Polyline3D.value += AllplanGeo.Point3D(geo_ele.GetEndPoint().X, geo_ele.GetEndPoint().Y, 0.0)
            self.create_element()

        self.palette_service.update_palette(-1, True)
        return True

    def create_element(self):
        """
        Create the element

        Args:
            point_list:  Point list
        """
        dmmy_pnt = AllplanGeo.Point3D()
        self.b_use_input_pnt = False
        self.__create_model_element__(dmmy_pnt)

    def draw_preview(self, input_pnt, b_use_input_pnt):
        """
        Draw the preview

        Args:
            input_pnt:  Input point
        """
        if self.build_ele_list[0].Polyline3D.value.Count() < 1:
            return

        if b_use_input_pnt == True:
            self.b_use_input_pnt = True
        else:
            self.b_use_input_pnt = False

        self.__create_line_preview__(input_pnt)
        if not self.preview_ele_list:
            return

        for ele in self.model_ele_list:
            self.preview_ele_list.append(ele)
        AllplanBaseElements.DrawElementPreview(self.coord_input.GetInputViewDocument(),
                                               AllplanGeo.Matrix3D(),
                                               self.preview_ele_list, False, None)

    def __create_line_preview__(self, input_pnt):
        if self.build_ele_list[0].Polyline3D.value.Count() >= 1: # polyline could be created
            polygon = AllplanGeo.Polyline3D(self.build_ele_list[0].Polyline3D.value)

            if self.b_use_input_pnt == True:
                polygon += input_pnt

            elems = []
            elems.append(AllplanBasisElements.ModelElement3D(self.com_prop, polygon))
            self.preview_ele_list = elems
            return

    def create(self):
        """
        Main method for creating the geometry
        """
        self.model_ele_list = []
        self.breplist = AllplanGeo.BRep3DList()

        lines = self.build_ele_list[0].Polyline3D.value.GetLines()
        if (len(lines) < 1):
            return True
        first_line = lines[0]
        first_vector = first_line.GetVector()
        first_vector.Reverse()
        first_point = first_line.GetStartPoint()

        plane = AllplanGeo.Plane3D(first_point, first_vector) #plane for start cross-section
        matrix = plane.GetTransformationMatrix()

        first_cross_section = self.csg.get_start_cross_section()
        prev_cross_section = AllplanGeo.Polyline3D()
        for k in range(0, first_cross_section.Count()):
            prev_cross_section += first_cross_section[k] * matrix


        total_path_length = self.calc_total_path_length(self.build_ele_list[0].Polyline3D.value)
        curr_path_length = 0.0
        for i in range(len(lines) - 1):
            vec1 = lines[i].GetVector()
            vec2 = lines[i + 1].GetVector()

            curr_path_length += vec1.GetLength()

            vec1.Reverse()
            vec2.Reverse()
            vec1.Normalize()
            vec2.Normalize()

            vec3 = vec1 + vec2
            curr_plane = AllplanGeo.Plane3D(lines[i].GetEndPoint(), vec3) #plane for intermediate cross-section


            curr_cross_section = AllplanGeo.Polyline3D()
            ortho_plane = AllplanGeo.Plane3D(lines[i].GetStartPoint(), vec1)
            ortho_matrix = ortho_plane.GetTransformationMatrix()

            #create intermediate cross-section and loft
            profile = self.csg.get_intermediate_cross_section(curr_path_length, total_path_length)
            for k in range(0, profile.Count()):
                profile[k] = profile[k] * ortho_matrix

            for j in range(0, profile.Count()):
                axis = AllplanGeo.Axis3D(profile[j], vec1)
                result, intersection_point = AllplanGeo.IntersectionCalculus(axis, curr_plane, 0.00001)
                curr_cross_section += intersection_point

            self.create_loft(prev_cross_section, curr_cross_section)
            prev_cross_section = curr_cross_section


        last_line = lines[len(lines) - 1]
        last_vector = last_line.GetVector()
        last_vector.Reverse()
        last_point = last_line.GetEndPoint()

        plane = AllplanGeo.Plane3D(last_point, last_vector) #plane for end cross-section
        matrix = plane.GetTransformationMatrix()

        end_cross_section = self.csg.get_end_cross_section()
        curr_cross_section = AllplanGeo.Polyline3D()
        for k in range(0, end_cross_section.Count()):
            curr_cross_section += end_cross_section[k] * matrix


        self.create_loft(prev_cross_section, curr_cross_section)

        err, result = AllplanGeo.MakeUnion(self.breplist)
        if not err and result.IsValid:
            _, polyhedron = AllplanGeo.CreatePolyhedron(result, AllplanGeo.ApproximationSettings(
                            AllplanGeo.eApproximationSettingsType.ASET_BREP_TESSELATION, 0.5))
            self.model_ele_list.append(AllplanBasisElements.ModelElement3D(self.com_prop, polyhedron))

        return 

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
            self.clear()
        if event_id == 2002: #SelectPath button
            self.coord_input.InitFirstElementInput(AllplanIFW.InputStringConvert("Select element"))
            self.select_path_point = True
            self.enter_path_point = False
            self.clear()
        if event_id == 2003: #DefaultConfig button
            self.load_config_and_update_palette()
            self.palette_service.update_palette(-1, False)
            self.create_element()
        if event_id == 2004: #RefreshPalette button
            self.palette_service.update_palette(-1, False)
            self.csg.cross_section_data = self.build_ele_list[0].CrossSectionData.value
            self.create_element()


        APP_name = 'Trench'
    
        if event_id == 1000:
            print("event fired: ", event_id)
            webbrowser.open(trench_youtube)
            return True
        elif event_id == 2000:
            print("event fired: ", event_id)
            webbrowser.open('mailto:' + email_address + '?subject=' + email_subject + APP_name + ' ' + trench_version + '&body=' + email_body)
            return True
        
        return True

    def load_config_and_update_palette(self):
        config = self.csg.load_json(self.pyp_path + "\\config.json")
        self.build_ele_list[0].CoordCount.value = len(config)
        self.build_ele_list[0].CrossSectionData.value = config

    def __create_model_element__(self, input_pnt):
        self.create()

    def create_loft(self, section1, section2):
        solid = None
        err, brep = AllplanGeo.CreateLoftedBRep3D([section1, section2], [], True, False, True, False)
        if err == AllplanGeo.eOK:
            self.breplist.append(brep)

    def calc_total_path_length(self, path):
        res = 0.0
        lines = path.GetLines()
        for i in range(len(lines)):
            res += lines[i].GetVector().GetLength()
        return res

    def clear(self):
        self.build_ele_list[0].Polyline3D.value.Clear()
        self.model_ele_list = []
        self.palette_service.update_palette(-1, True)