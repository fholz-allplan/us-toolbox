# Initial development – Allbau Software GmbH, http://www.allplan-tools.de
"""
Cross section example
"""

import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_Utility as AllplanUtility
import NemAll_Python_IFW_Input as AllplanIFW

import GeometryValidate as GeometryValidate

from BuildingElementPaletteService import BuildingElementPaletteService

from PythonPart import View2D3D, PythonPart
from .CrossSections import *
from .CrossSectionFrame import *

import tkinter as tk
import sys

print("Load CrossSectionCatalog.py")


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


# def modify_element_property(build_ele, name, value):
#     """
#     Modify property of element
#
#     Args:
#         build_ele:  the building element.
#         name:       the name of the property.
#         value:      new value for property.
#
#     Returns:
#         True/False if palette refresh is necessary
#     """
#     return True


def create_element(build_ele, doc):
    """
    Creation of element

    Args:
        build_ele: the building element.
        doc:       input document
    """
    # element = CrossSectionCatalog(build_ele)
    del build_ele
    del doc

    return [], None, None


def create_interactor(coord_input, pyp_path, show_pal_close_btn, str_table_service, build_ele_list, build_ele_composite,
                      control_props_list, modify_uuid_list):
    """
    Create the interactor

    Args:
        coord_input:        coordinate input
        pyp_path:           path of the pyp file
        str_table_service:  string table service
    """
    return CrossSectionCatalog(coord_input, pyp_path, str_table_service, build_ele_list, build_ele_composite,
                               control_props_list, modify_uuid_list)


class CrossSectionCatalog:

    def __init__(self, coord_input, pyp_path, str_table_service, build_ele, build_ele_composite,
                 control_props_list, modify_uuid_list):
        self.build_ele = build_ele
        self.build_ele_composite = build_ele_composite
        self.control_props_list = control_props_list

        self.palette_service = BuildingElementPaletteService(self.build_ele, self.build_ele_composite,
                                                             "",
                                                             self.control_props_list, "CrossSectionCatalogExample")
        self.palette_service.show_palette("CrossSectionCatalogExample")

        self.coord_input = coord_input
        self.input_point = None
        self.sect_poly = AllplanGeo.Polygon3D()
        self.length = build_ele[0].ExtrudeLength.value
        self.is_rounded = build_ele[0].IsRounded.value

        self.model_ele_list = []
        self.insertion_point = None

        self.basic_attr_values = []
        self.name_attr_values = []
        self.user_attr_values = []
        self.counted_attr_values = []

        self.coord_input.InitFirstPointInput(AllplanIFW.InputStringConvert("Reference point"))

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

    def on_preview_draw(self):
        """
        Handles the preview draw event
        """
        input_pnt = self.coord_input.GetCurrentPoint().GetPoint()

        self.draw_preview(input_pnt)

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

        input_pnt = self.coord_input.GetInputPoint(mouse_msg, pnt, msg_info).GetPoint()

        self.draw_preview(input_pnt)

        if self.coord_input.IsMouseMove(mouse_msg):
            return True

        # ----------------- Create the element
        self.model_ele_list = self.create(input_pnt)
        AllplanBaseElements.ElementTransform(AllplanGeo.Vector3D(input_pnt), 0, 0, 0, self.model_ele_list)

        AllplanBaseElements.CreateElements(self.coord_input.GetInputViewDocument(),
                                           AllplanGeo.Matrix3D(),
                                           self.model_ele_list, [], None)

        self.palette_service.update_palette(-1, True)
        return True

    def draw_preview(self, input_pnt):
        """
        Draw the preview

        Args:
            input_pnt:  Input point
        """
        model_ele_list = self.create(input_pnt)
        AllplanBaseElements.ElementTransform(AllplanGeo.Vector3D(input_pnt), 0, 0, 0, model_ele_list)

        AllplanBaseElements.DrawElementPreview(self.coord_input.GetInputViewDocument(),
                                               AllplanGeo.Matrix3D(),
                                               model_ele_list, False, None)

    def create(self, input_pnt):
        if not self.sect_poly.IsValid():
            return []

        model_ele_list = []
        com_prop = AllplanBaseElements.CommonProperties()
        com_prop.GetGlobalProperties()
        self.length = self.build_ele[0].ExtrudeLength.value

        model_ele_list.append(
            AllplanBasisElements.ModelElement3D(com_prop, self.create_3d_element(self.sect_poly, self.length)))

        self.fill_user_attributes_list(self.build_ele)
        model_ele_list[-1].SetAttributes(self.create_attributes_list(self.basic_attr_values,
                                                                     self.name_attr_values,
                                                                     self.user_attr_values,
                                                                     input_pnt))

        if self.insertion_point:
            insertion_point_coords = self.insertion_point.GetCoords()
            insertion_point_tuple = (self.insertion_point,
                                     AllplanGeo.Point3D(insertion_point_coords[0], insertion_point_coords[1],
                                                        self.length))
            model_ele_list.extend(self.create_cross_sign(insertion_point_tuple))

        return model_ele_list

    def on_cancel_function(self):
        """
        Check for input function cancel in case of ESC

        Returns:
            True/False for success.
        """
        self.palette_service.close_palette()

        return True

    def on_control_event(self, event_id):
        """
        On control event

        Args:
            build_ele:  the building element.
            event_id:   event id of control.

        Returns:
            True/False if palette refresh is necessary
        """
        print("Buttons.py (on_control_event called, eventId: ", event_id, ")")

        if event_id == 1000:
            root = tk.Tk()
            app = None

            self.build_ele[0].SectionName.value = ""

            try:
                root.focus_force()
                app = CrossSectionFrame(master=root, is_rounded=self.build_ele[0].IsRounded.value)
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

            if app and app.saved_poly:
                # detail starts displaying at this moment (when self.sect_poly is not empty)
                self.sect_poly = app.saved_poly
                self.insertion_point = app.insertion_point

                self.basic_attr_values = app.basic_attr_values
                self.name_attr_values = app.name_attr_values

                self.build_ele[0].SectionName.value = app.chosen_item_name

                return True
        else:
            print("unknown event id ", event_id)
            return False

        return True

    def create_3d_element(self, sect_poly, length):
        """
        Manage 3d element creation, placement and rotation
        """
        element_3d = self.extrude(sect_poly, length)
        return element_3d

    def extrude(self, sect_poly, length):
        area = AllplanGeo.PolygonalArea3D()
        area += sect_poly

        solid = AllplanGeo.ExtrudedAreaSolid3D()
        solid.SetDirection(AllplanGeo.Vector3D(0, 0, length))
        solid.SetExtrudedArea(area)

        err, element3d = AllplanGeo.CreatePolyhedron(solid)
        if GeometryValidate.polyhedron(err):
            return element3d
        pass

    def create_attributes_list(self, basic_data_list, name_data_list, user_data_list, input_point):
        attr_list = []

        # order of keys DOES MATTER
        # keys_list: ["type", "nomenclature", "label"]
        name_attr_codes = [1444, 1121, 18106]
        for i, val in enumerate(name_attr_codes):
            attr_list.append(AllplanBaseElements.AttributeString(val, name_data_list[i]))

        # order of keys DOES MATTER
        # keys_list: ["W", "A", "ddet", "bfdet", "twdet", "tfdet", "kdet", "k1", "xb", "yb", "T"]
        detailing_attr_codes = [5002, 1446, 18049, 18060, 18021, 18030, 18063, 18044, 5004, 5003, 18016]
        for i, val in enumerate(detailing_attr_codes):
            if basic_data_list[i]:
                attr_list.append(AllplanBaseElements.AttributeDouble(val, basic_data_list[i]))

        print("user_data_list: ", user_data_list)
        # order of keys DOES MATTER
        user_attr_codes = [684, 120, 507, 508, 495, 1394, 5005, 573, 1448, 230]
        for i, val in enumerate(user_attr_codes):
            if not user_data_list[i]:
                continue
            if val == 573 or val == 120:
                attr_list.append(AllplanBaseElements.AttributeInteger(val, user_data_list[i]))
            elif val == 230:
                attr_list.append(AllplanBaseElements.AttributeDouble(val, user_data_list[i]))
            elif len(user_data_list[i]):
                attr_list.append(AllplanBaseElements.AttributeString(val, user_data_list[i]))

        # axis start and end points
        axis_start_point = input_point.GetCoords()
        axis_end_point = AllplanGeo.Point3D(axis_start_point[0], axis_start_point[1], -self.length).GetCoords()
        attr_list.append(AllplanBaseElements.AttributeDouble(18174, axis_start_point[0]))
        attr_list.append(AllplanBaseElements.AttributeDouble(18175, axis_start_point[1]))
        attr_list.append(AllplanBaseElements.AttributeDouble(18176, axis_start_point[2]))
        attr_list.append(AllplanBaseElements.AttributeDouble(18177, axis_end_point[0]))
        attr_list.append(AllplanBaseElements.AttributeDouble(18178, axis_end_point[1]))
        attr_list.append(AllplanBaseElements.AttributeDouble(18179, axis_end_point[2]))

        # object rotation angle
        # TODO set to 0 for now, can't rotate CrossSection with another angle in Allplan
        attr_list.append(AllplanBaseElements.AttributeDouble(18180, 0))

        # length
        attr_list.append(AllplanBaseElements.AttributeDouble(220, self.length))

        attr_set_list = []
        attr_set_list.append(AllplanBaseElements.AttributeSet(attr_list))

        attributes = AllplanBaseElements.Attributes(attr_set_list)
        return attributes

    def create_cross_sign(self, insertion_point_tuple):
        cross_sign = []
        # cross sign size = 80
        cross_sign_offset = AllplanGeo.Point3D(40, 40, -40)
        cross_sign_offset2 = AllplanGeo.Point3D(-40, -40, -40)
        cross_sign_offset3 = AllplanGeo.Point3D(-40, 40, -40)

        com_prop = AllplanBaseElements.CommonProperties()
        # green color
        com_prop.Color = 4
        com_prop.HelpConstruction = True

        for insertion_point in insertion_point_tuple:
            # three lines to see cross sign in all projections
            line1 = AllplanGeo.Line3D(insertion_point + cross_sign_offset3, insertion_point - cross_sign_offset3)
            cross_sign.append(AllplanBasisElements.ModelElement3D(com_prop, line1))

            line2 = AllplanGeo.Line3D(insertion_point + cross_sign_offset, insertion_point - cross_sign_offset)
            cross_sign.append(AllplanBasisElements.ModelElement3D(com_prop, line2))

            line2 = AllplanGeo.Line3D(insertion_point + cross_sign_offset2, insertion_point - cross_sign_offset2)
            cross_sign.append(AllplanBasisElements.ModelElement3D(com_prop, line2))

        return cross_sign

    def fill_user_attributes_list(self, build_ele):
        self.user_attr_values = [build_ele[0].IFCObjectType.value, build_ele[0].CalculationMode.value,
                                 build_ele[0].Name.value, build_ele[0].Material.value,
                                 build_ele[0].SteelGradeShorName.value, build_ele[0].Finish.value,
                                 build_ele[0].ShellSurface.value, build_ele[0].StructuralLoadBearing.value,
                                 build_ele[0].Description.value, build_ele[0].Factor.value
                                 ]
