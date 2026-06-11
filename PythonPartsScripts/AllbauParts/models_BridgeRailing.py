"""
Bridge Railing. Allbau Software GmbH
"""
import enum

from abc import ABC, abstractmethod
from typing import List

import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_Utility as AllplanUtil
from PythonPart import View2D3D, PythonPart

from .methods_Bridgerailing import write_attr

class PythonPartObject(ABC):
    def __init__(self, build_ele, doc) -> None:
        self.build_ele = build_ele
        self.doc = doc
        self.model_ele_list = []
        self.geometry_ele_list = []
        self.reinf_ele_list = []
        self.attr_list = []
        self.com_prop = AllplanBaseElements.CommonProperties()
        self.com_prop.GetGlobalProperties()
        self.read_prop_values(build_ele)
        self.name = "none"

    @abstractmethod
    def create(self) -> None:
        """
            Logic for creation of geometry objects, attributes and PythonPart in the end

            return: tuple (Model_ele_list, _, _)
        """
        pass

    @abstractmethod
    def check_input_values(self) -> None:
        """
            Method which checks if input values of .pyp-file are incorrect.

            return: True if no erros, False otherwise
        """
        pass

    def read_prop_values(self, build_ele):
        """
        Read palette parameter values

        Args:
            build_ele:  the building element.
        """

        #----------------- Extract property parameter values
        # set the surface
        self.texturedef         = AllplanBasisElements.TextureDefinition(build_ele.Surface.value)

        # set the style
        self.com_prop.Color             = build_ele.Color.value
        self.com_prop.Pen               = build_ele.Pen.value
        self.com_prop.Stroke            = build_ele.Stroke.value
        self.com_prop.Layer             = build_ele.Layer.value

        #set the style by layer
        self.com_prop.PenByLayer         = build_ele.PenByLayer.value
        self.com_prop.StrokeByLayer      = build_ele.StrokeByLayer.value
        self.com_prop.ColorByLayer       = build_ele.ColorByLayer.value

        #set the helpconstruction
        self.com_prop.HelpConstruction  = build_ele.HelpConstruction.value

    def create_python_part(self):
        """
        Create Object Pythonpart

        """
        pythonpart = PythonPart(
            str(self.name),
            parameter_list=self.build_ele.get_params_list(),
            hash_value=self.build_ele.get_hash(),
            python_file=self.build_ele.pyp_file_name,
            views=[View2D3D(self.geometry_ele_list)],
            reinforcement=self.reinf_ele_list,
            attribute_list = self.attr_list,
        )

        return pythonpart.create()


class BridgeRailing(PythonPartObject):
    def __init__(self, build_ele, doc) -> None:
        super().__init__(build_ele, doc)
        self.name = "BridgeRailing"

    def check_input_values(self) -> None:
        correct_values = True
        if self.build_ele.RailingHeight.value < (self.build_ele.BottomRailingOutsideDiameter.value * 2
                                               + self.build_ele.TopRailingOutsideDiameter.value):
            print("Warning: RailingHeight is less that (BottomRailingOutsideDiameter * 2 + TopRailingOutsideDiameter)")
            correct_values = False

        if self.build_ele.RailingSupportOutsideDiameter.value < max(self.build_ele.RailingSupportInsideDiameter.value + 1,
                                               self.build_ele.BottomRailingOutsideDiameter.value):
            print("Warning: Incorrect input for RailingSupportOutsideDiameter")
            correct_values = False

        if self.build_ele.RailingSupportInsideDiameter.value > self.build_ele.RailingSupportOutsideDiameter.value - 1:
            print("Warning: Incorrect input for RailingSupportInsideDiameter")
            correct_values = False

        if self.build_ele.TopRailingOutsideDiameter.value < max(self.build_ele.TopRailingInsideDiameter.value + 1,
                                               self.build_ele.RailingSupportOutsideDiameter.value):
            print("Warning: Incorrect input for TopRailingOutsideDiameter")
            correct_values = False

        if self.build_ele.TopRailingInsideDiameter.value > self.build_ele.TopRailingOutsideDiameter.value - 1:
            print("Warning: Incorrect input for TopRailingInsideDiameter")
            correct_values = False

        if self.build_ele.TopRailingOffset.value > self.build_ele.TopRailingOutsideDiameter.value /2:
            print("Warning: Incorrect input for TopRailingOffset")
            correct_values = False

        if self.build_ele.BottomRailingOutsideDiameter.value < self.build_ele.BottomRailingInsideDiameter.value +1:
            print("Warning: Incorrect input for BottomRailingOutsideDiameter")
            correct_values = False

        if self.build_ele.BottomRailingInsideDiameter.value > self.build_ele.BottomRailingOutsideDiameter.value -1:
            print("Warning: Incorrect input for BottomRailingInsideDiameter")
            correct_values = False

        if self.build_ele.BottomRailingOffset.value > self.build_ele.RailingSupportOutsideDiameter.value /2:
            print("Warning: Incorrect input for BottomRailingOffset")
            correct_values = False

        return correct_values

    def create(self):
        railing_support = RailingSupport(
            height = self.build_ele.RailingHeight.value + self.build_ele.TopRailingOffset.value,
            railing_top_diameter = self.build_ele.TopRailingOutsideDiameter.value,
            embedment_length = self.build_ele.EmbedmentLength.value,
            outside_diameter = self.build_ele.RailingSupportOutsideDiameter.value,
            inside_diameter = self.build_ele.RailingSupportInsideDiameter.value,
            )
        railing_support.create()

        railing_top = RailingTop(
            railing_support,
            railing_height = self.build_ele.RailingHeight.value,
            railing_run = self.build_ele.RailingRun.value,
            extension_length_start = self.build_ele.StartExtensionLength.value,
            extension_length_end = self.build_ele.EndExtensionLength.value,
            outside_diameter = self.build_ele.TopRailingOutsideDiameter.value,
            inside_diameter = self.build_ele.TopRailingInsideDiameter.value,
            cap_thickness = self.build_ele.EndPlateThickness.value,
            )
        railing_top.create()

        height_without_top_railing = self.build_ele.RailingHeight.value - railing_top.outside_diameter
        step_between_bottom_railings = (height_without_top_railing - self.build_ele.BottomRailingOutsideDiameter.value*2)/3

        first_bottom_railing_offset = step_between_bottom_railings + self.build_ele.BottomRailingOutsideDiameter.value/2.
        second_bottom_railing_offset = step_between_bottom_railings * 2 + self.build_ele.BottomRailingOutsideDiameter.value*3/2.

        railing_bottom_right_1 = RailingBottom(
            railing_support,
            railing_run = self.build_ele.RailingRun.value,
            extension_length = self.build_ele.EndExtensionLength.value,
            placement = Placement.END,
            outside_diameter = self.build_ele.BottomRailingOutsideDiameter.value,
            inside_diameter = self.build_ele.BottomRailingInsideDiameter.value,
            offset = self.build_ele.BottomRailingOffset.value,
            z_offset = first_bottom_railing_offset,
            cap_thickness = self.build_ele.EndPlateThickness.value,
            )
        railing_bottom_right_1.create()

        railing_bottom_right_2 = RailingBottom(
            railing_support,
            railing_run = self.build_ele.RailingRun.value,
            extension_length = self.build_ele.EndExtensionLength.value,
            placement = Placement.END,
            outside_diameter = self.build_ele.BottomRailingOutsideDiameter.value,
            inside_diameter = self.build_ele.BottomRailingInsideDiameter.value,
            offset = self.build_ele.BottomRailingOffset.value,
            z_offset = second_bottom_railing_offset,
            cap_thickness = self.build_ele.EndPlateThickness.value,
            )
        railing_bottom_right_2.create()

        railing_bottom_left_1 = RailingBottom(
            railing_support,
            railing_run = 0,
            extension_length = self.build_ele.StartExtensionLength.value,
            placement = Placement.START,
            outside_diameter = self.build_ele.BottomRailingOutsideDiameter.value,
            inside_diameter = self.build_ele.BottomRailingInsideDiameter.value,
            offset = self.build_ele.BottomRailingOffset.value,
            z_offset = first_bottom_railing_offset,
            cap_thickness = self.build_ele.EndPlateThickness.value,
        )
        railing_bottom_left_1.create()

        railing_bottom_left_2 = RailingBottom(
            railing_support,
            railing_run = 0,
            extension_length = self.build_ele.StartExtensionLength.value,
            placement = Placement.START,
            outside_diameter = self.build_ele.BottomRailingOutsideDiameter.value,
            inside_diameter = self.build_ele.BottomRailingInsideDiameter.value,
            offset = self.build_ele.BottomRailingOffset.value,
            z_offset = second_bottom_railing_offset,
            cap_thickness = self.build_ele.EndPlateThickness.value,
        )
        railing_bottom_left_2.create()

        railing_support.subtract_from_geometry([railing_top.get_filled_geo()])

        railing_bottom_right_subtract_list = [railing_support.get_filled_geo()]
        railing_run_transform_mat = AllplanGeo.Matrix3D()
        railing_run_transform_mat.SetTranslation(AllplanGeo.Vector3D(self.build_ele.RailingRun.value, 0, 0))
        additional_support_on_right = AllplanGeo.Transform(railing_support.get_filled_geo(), railing_run_transform_mat)
        if not railing_bottom_right_1.extension_length and not railing_bottom_right_2.extension_length:
            railing_bottom_right_subtract_list.append(additional_support_on_right)

        railing_bottom_right_1.subtract_from_geometry(railing_bottom_right_subtract_list)
        railing_bottom_right_2.subtract_from_geometry(railing_bottom_right_subtract_list)

        railing_bottom_left_1.subtract_from_geometry([railing_support.get_filled_geo()])
        railing_bottom_left_2.subtract_from_geometry([railing_support.get_filled_geo()])

        self.geometry_ele_list.extend(railing_support.get_model_ele(self.com_prop))
        self.geometry_ele_list.extend(railing_top.get_model_ele(self.com_prop))
        self.geometry_ele_list.extend(railing_bottom_right_1.get_model_ele(self.com_prop))
        self.geometry_ele_list.extend(railing_bottom_right_2.get_model_ele(self.com_prop))
        self.geometry_ele_list.extend(railing_bottom_left_1.get_model_ele(self.com_prop))
        self.geometry_ele_list.extend(railing_bottom_left_2.get_model_ele(self.com_prop))

        err = False
        no_geo = False
        err_message = "Error:"

        if not self.geometry_ele_list:
            err_message += "no geometry created for PythonParts,"
            err = True
            no_geo = True

        if not self.check_input_values():
            err_message += "input values are incorrect,"
            err = True

        if not railing_support.is_valid() or \
            not railing_top.is_valid() or \
            not railing_bottom_right_1.is_valid() or \
            not railing_bottom_right_2.is_valid() or \
            not railing_bottom_left_1.is_valid() or \
            not railing_bottom_left_2.is_valid():
            err_message += "some geometry were not created,"
            err = True

        if err:
            if self.build_ele.DisplayErrorMsg.value:
                err_message += "\n Check Allplan Trace for more details"
                AllplanUtil.ShowMessageBox(err_message, AllplanUtil.MB_OK)
            if no_geo:
                return [], []

        self.create_attributes()

        if self.build_ele.General3DObject.value:
            self.model_ele_list = self.geometry_ele_list
            if self.attr_list:
                for model_ele in self.model_ele_list:
                    model_ele.SetAttributes(AllplanBaseElements.Attributes([AllplanBaseElements.AttributeSet(self.attr_list)]))
        else:
            self.model_ele_list = self.create_python_part()


        return self.model_ele_list, []

    def create_attributes(self) -> None:
        attr_list = []

        # Commented older version of Attributes, because of issues in Allplan Bridge.
        # attr_list.append(write_attr(self.doc,
        #                             self.build_ele.IFCObjectType.attribute_id,
        #                             self.build_ele.IFCObjectType.value)) # IFC Object Type
        # attr_list.append(write_attr(self.doc,
        #                             self.build_ele.IFCObjectSubtype.attribute_id,
        #                             self.build_ele.IFCObjectSubtype.value)) # IFC Object Subtype

        # nominal_length = self.build_ele.StartExtensionLength.value \
        #                 + self.build_ele.RailingRun.value + self.build_ele.EndExtensionLength.value
        # self.build_ele.IFCNominalLength.value = nominal_length
        # attr_list.append(write_attr(self.doc,
        #                             self.build_ele.IFCNominalLength.attribute_id,
        #                             self.build_ele.IFCNominalLength.value)) # IFC Nominal Length

        self.attr_list = attr_list


class BridgeRailingSingleSupport(PythonPartObject):
    def __init__(self, build_ele, doc) -> None:
        super().__init__(build_ele, doc)
        self.name = "BridgeRailingSingleSupport"

    def check_input_values(self) -> None:
        correct_values = True
        if self.build_ele.RailingHeight.value < self.build_ele.TopRailingOutsideDiameter.value:
            print("Warning: RailingHeight is less that TopRailingOutsideDiameter")
            correct_values = False

        if self.build_ele.RailingSupportOutsideDiameter.value < self.build_ele.RailingSupportInsideDiameter.value + 1:
            print("Warning: Incorrect input for RailingSupportOutsideDiameter")
            correct_values = False

        if self.build_ele.RailingSupportInsideDiameter.value > self.build_ele.RailingSupportOutsideDiameter.value - 1:
            print("Warning: Incorrect input for RailingSupportInsideDiameter")
            correct_values = False

        if self.build_ele.TopRailingOutsideDiameter.value < self.build_ele.RailingSupportOutsideDiameter.value:
            print("Warning: Incorrect input for TopRailingOutsideDiameter")
            correct_values = False

        if self.build_ele.TopRailingOffset.value > self.build_ele.TopRailingOutsideDiameter.value /2:
            print("Warning: Incorrect input for TopRailingOffset")
            correct_values = False

        return correct_values

    def create(self) -> None:
        railing_support = RailingSupport(
            height = self.build_ele.RailingHeight.value + self.build_ele.TopRailingOffset.value,
            railing_top_diameter = self.build_ele.TopRailingOutsideDiameter.value,
            embedment_length = self.build_ele.EmbedmentLength.value,
            outside_diameter = self.build_ele.RailingSupportOutsideDiameter.value,
            inside_diameter = self.build_ele.RailingSupportInsideDiameter.value,
            )
        railing_support.create()

        railing_top = RailingTop(
            railing_support,
            railing_height = self.build_ele.RailingHeight.value,
            railing_run = railing_support.outside_diameter * 2,
            extension_length_start = railing_support.outside_diameter,
            extension_length_end = 0,
            outside_diameter = self.build_ele.TopRailingOutsideDiameter.value,
            inside_diameter = 1,
            cap_thickness = 0,
            )
        railing_top.create()

        railing_support.subtract_from_geometry([railing_top.get_filled_geo()])

        self.geometry_ele_list.extend(railing_support.get_model_ele(self.com_prop))

        err = False
        no_geo = False
        err_message = "Error:"

        if not self.geometry_ele_list:
            err_message += "no geometry created for PythonParts,"
            err = True
            no_geo = True

        if not self.check_input_values():
            err_message += "input values are incorrect,"
            err = True

        if err:
            if self.build_ele.DisplayErrorMsg.value:
                err_message += "\n Check Allplan Trace for more details"
                AllplanUtil.ShowMessageBox(err_message, AllplanUtil.MB_OK)
            if no_geo:
                return [], []

        self.create_attributes()

        if self.build_ele.General3DObject.value:
            self.model_ele_list = self.geometry_ele_list
            if self.attr_list:
                for model_ele in self.model_ele_list:
                    model_ele.SetAttributes(AllplanBaseElements.Attributes([AllplanBaseElements.AttributeSet(self.attr_list)]))
        else:
            self.model_ele_list = self.create_python_part()


        return self.model_ele_list, []

    def create_attributes(self) -> None:
        attr_list = []
        # Commented older version of Attributes, because of issues in Allplan Bridge.
        # attr_list.append(write_attr(self.doc,
        #                             self.build_ele.IFCObjectType.attribute_id,
        #                             self.build_ele.IFCObjectType.value)) # IFC Object Type
        # attr_list.append(write_attr(self.doc,
        #                             self.build_ele.IFCObjectSubtype.attribute_id,
        #                             self.build_ele.IFCObjectSubtype.value)) # IFC Object Subtype

        self.attr_list = attr_list


class Placement(enum.Enum):
    START = 0
    END = 1


class GeometryObject(ABC):
    def __init__(self, parameters) -> None:
        self.parameters = parameters
        self.ref_pnt = AllplanGeo.Point3D()
        self.transform_mat = AllplanGeo.Matrix3D()
        self.children : List[GeometryObject] = []
        self.geometry = None

    def create(self):
        if self.is_valid():
            self.create_geometry()
            self.get_transform_mat()
            self.geometry = AllplanGeo.Transform(self.geometry, self.transform_mat)
        else:
            print("Invalid geometryObject in class ", self.__class__.__name__)

    def get_model_ele(self, com_prop):
        model_ele_list = []
        if self.geometry:
            model_ele_list.append(AllplanBasisElements.ModelElement3D(com_prop, self.geometry))
            for child_obj in self.children:
                child_obj.create()
                model_ele_list.extend(child_obj.get_model_ele(com_prop))
        return model_ele_list

    @abstractmethod
    def get_transform_mat(self):
        pass

    @abstractmethod
    def create_geometry(self):
        pass

    @abstractmethod
    def is_valid(self):
        pass

    def subtract_from_geometry(self, subtract_geo_list : List[AllplanGeo.BRep3D]):
        if self.is_valid():
            for subtract_geo in subtract_geo_list:
                err, result = AllplanGeo.MakeSubtraction(self.geometry, subtract_geo)
                if err or not result.IsValid:
                    print("Invalid result while subtracting geometry from RailingSupport")
                    return
                self.geometry = result


class RailingSupport(GeometryObject):
    def __init__(self, **parameters) -> None:
        super().__init__(parameters)
        self.height = parameters["height"]
        self.railing_top_diameter = parameters["railing_top_diameter"]
        self.embedment_length = parameters["embedment_length"]
        self.outside_diameter = parameters["outside_diameter"]
        self.inside_diameter = parameters["inside_diameter"]

    def get_transform_mat(self):
        self.transform_mat.SetTranslation(AllplanGeo.Vector3D(0, 0, -self.embedment_length))

    def create_geometry(self):
        height = self.height + self.embedment_length - self.railing_top_diameter
        geo_outer = AllplanGeo.BRep3D.CreateCylinder(AllplanGeo.AxisPlacement3D(), self.outside_diameter/2., height)
        geo_inner = AllplanGeo.BRep3D.CreateCylinder(AllplanGeo.AxisPlacement3D(), self.inside_diameter/2., height)

        err, result = AllplanGeo.MakeSubtraction(geo_outer, geo_inner)
        if err or not result.IsValid:
            print("Invalid result while creating geometry for RailingSupport")
            return

        self.geometry = result

    def get_filled_geo(self):
        if self.is_valid():
            height = self.height + self.embedment_length - self.railing_top_diameter
            filled_geo = AllplanGeo.BRep3D.CreateCylinder(AllplanGeo.AxisPlacement3D(), self.outside_diameter/2., height)
            return AllplanGeo.Transform(filled_geo, self.transform_mat)
        return None

    def is_valid(self):
        if self.height + self.embedment_length - self.railing_top_diameter/2. <= 0.1:
            print("Invalid length for RailingSupport")
            return False
        if self.outside_diameter <= self.inside_diameter:
            print("Ouside diameter cannot be lower-equal than inside diameter for RailingSupport")
            return False
        return True


class RailingBottom(GeometryObject):
    def __init__(self, railing_support : RailingSupport, **parameters) -> None:
        super().__init__(parameters)
        self.railing_support = railing_support
        self.railing_run = parameters["railing_run"]
        self.extension_length = parameters["extension_length"]
        self.placement = parameters["placement"]
        self.outside_diameter = parameters["outside_diameter"]
        self.inside_diameter = parameters["inside_diameter"]
        self.offset = parameters["offset"]
        self.z_offset = parameters["z_offset"]
        self.cap_thickness = parameters["cap_thickness"]
        if self.extension_length:
            offset = self.railing_run - self.railing_support.outside_diameter/2. + self.offset - self.cap_thickness
            if self.extension_length:
                offset += self.extension_length
            self.children.append(RailingCap(self,
                                            placement = self.placement,
                                            offset = offset,
                                            thickness = self.cap_thickness))

    def get_transform_mat(self):
        if self.placement == Placement.START:
            self.transform_mat.SetRotation(AllplanGeo.Line3D(0,0,0,0,1,0),AllplanGeo.Angle(-1.5708))
        else:
            self.transform_mat.SetRotation(AllplanGeo.Line3D(0,0,0,0,1,0),AllplanGeo.Angle(1.5708))
        offset = self.railing_support.outside_diameter/2. - self.offset
        if self.placement == Placement.START:
            offset = -self.railing_support.outside_diameter/2. + self.offset
        self.transform_mat.SetTranslation(AllplanGeo.Vector3D(offset, 0, self.z_offset))

    def create_geometry(self):
        height = self.railing_run - self.railing_support.outside_diameter + self.offset * 2
        if self.extension_length:
            height += self.extension_length + self.railing_support.outside_diameter / 2. - self.offset - self.cap_thickness
        geo_outer = AllplanGeo.BRep3D.CreateCylinder(AllplanGeo.AxisPlacement3D(), self.outside_diameter/2., height)
        geo_inner = AllplanGeo.BRep3D.CreateCylinder(AllplanGeo.AxisPlacement3D(), self.inside_diameter/2., height)

        err, result = AllplanGeo.MakeSubtraction(geo_outer, geo_inner)
        if err or not result.IsValid:
            print("Invalid result while creating geometry for RailingBottom")
            return
        self.geometry = result

    def get_filled_geo(self):
        height = self.railing_run + self.extension_length
        filled_geo = AllplanGeo.BRep3D.CreateCylinder(AllplanGeo.AxisPlacement3D(), self.outside_diameter/2., height)
        return AllplanGeo.Transform(filled_geo, self.transform_mat)

    def is_valid(self):
        height = self.railing_run + self.extension_length - self.offset
        if height <= 0.1:
            print("Invalid length for RailingBottom")
            return False
        if self.outside_diameter <= self.inside_diameter:
            print("Ouside diameter cannot be lower-equal than inside diameter for RailingBottom")
            return False
        return True


class RailingTop(GeometryObject):
    def __init__(self, railing_support : RailingSupport, **parameters) -> None:
        super().__init__(parameters)
        self.railing_support = railing_support
        self.railing_run = parameters["railing_run"]
        self.railing_height = parameters["railing_height"]
        self.extension_length_start = parameters["extension_length_start"]
        self.extension_length_end = parameters["extension_length_end"]
        self.outside_diameter = parameters["outside_diameter"]
        self.inside_diameter = parameters["inside_diameter"]
        self.cap_thickness = parameters["cap_thickness"]
        if self.extension_length_start > 0:
            self.children.append(RailingCap(self,
                                            placement = Placement.START,
                                            offset = 0,
                                            thickness = self.cap_thickness,
                                            swap_direction = True))
        if self.extension_length_end > 0:
            offset = self.extension_length_start + self.railing_run + self.extension_length_end - self.cap_thickness
            if self.extension_length_start > 0:
                offset -= self.cap_thickness
            self.children.append(RailingCap(self,
                                            placement = Placement.END,
                                            offset = offset,
                                            thickness = self.cap_thickness))

    def get_transform_mat(self):
        self.transform_mat.SetRotation(AllplanGeo.Line3D(0,0,0,0,1,0),AllplanGeo.Angle(1.5708))
        x_translation = 0
        if self.extension_length_start != 0:
            x_translation = -self.extension_length_start + self.cap_thickness
        self.transform_mat.SetTranslation(
            AllplanGeo.Vector3D(x_translation, 0, self.railing_height - self.outside_diameter/2))

    def create_geometry(self):
        height = self.railing_run + self.extension_length_start + self.extension_length_end
        if self.extension_length_start != 0:
            height -= self.cap_thickness
        if self.extension_length_end != 0:
            height -= self.cap_thickness

        geo_outer = AllplanGeo.BRep3D.CreateCylinder(AllplanGeo.AxisPlacement3D(), self.outside_diameter/2., height)
        geo_inner = AllplanGeo.BRep3D.CreateCylinder(AllplanGeo.AxisPlacement3D(), self.inside_diameter/2., height)

        err, result = AllplanGeo.MakeSubtraction(geo_outer, geo_inner)
        if err or not result.IsValid:
            print("Invalid result while creating geometry for RailingTop")
            return

        self.geometry = result

    def get_filled_geo(self):
        height = self.railing_run + self.extension_length_start + self.extension_length_end
        filled_geo = AllplanGeo.BRep3D.CreateCylinder(AllplanGeo.AxisPlacement3D(), self.outside_diameter/2., height)
        transform_mat = AllplanGeo.Matrix3D()
        transform_mat.SetRotation(AllplanGeo.Line3D(0,0,0,0,1,0),AllplanGeo.Angle(1.5708))
        transform_mat.SetTranslation(
            AllplanGeo.Vector3D(-self.extension_length_start - self.railing_support.outside_diameter /2.,
                                0,
                                self.railing_height - self.outside_diameter/2))
        return AllplanGeo.Transform(filled_geo, transform_mat)

    def is_valid(self):
        height = self.railing_run + self.extension_length_start + self.extension_length_end
        if height <= 0.1:
            print("Invalid length for RailingTop")
            return False
        if self.outside_diameter <= self.inside_diameter:
            print("Ouside diameter cannot be lower-equal than inside diameter for RailingTop")
            return False
        return True


class RailingCap(GeometryObject):
    def __init__(self, railing : GeometryObject, **parameters) -> None:
        super().__init__(parameters)
        self.railing = railing
        self.placement = parameters["placement"]
        self.offset = parameters["offset"]
        self.thickness = parameters["thickness"]
        self.radius_major = self.railing.outside_diameter/2
        self.radius_minor = (self.railing.outside_diameter - self.thickness*2)/2
        self.swap_direction = False
        if "swap_direction" in parameters:
            self.swap_direction = parameters["swap_direction"]

    def get_transform_mat(self):
        self.transform_mat.Rotation(AllplanGeo.Line3D(0,0,0,1,0,0), AllplanGeo.Angle(1.5708))
        if self.swap_direction:
            self.transform_mat.Rotation(AllplanGeo.Line3D(0,0,0,0,1,0), AllplanGeo.Angle(3.14159))

        self.transform_mat = self.transform_mat * AllplanGeo.Matrix3D(self.railing.transform_mat)
        if self.placement == Placement.START:
            self.transform_mat.Translate(AllplanGeo.Vector3D(-self.offset, 0, 0))
        if self.placement == Placement.END:
            self.transform_mat.Translate(AllplanGeo.Vector3D(self.offset, 0, 0))

    def create_geometry(self):
        axis_placement = AllplanGeo.AxisPlacement3D(AllplanGeo.Point3D(0, 0, 0),
                                                    AllplanGeo.Vector3D(1, 0, 0),
                                                    AllplanGeo.Vector3D(0, 1, 0))

        geo = AllplanGeo.BRep3D.CreateCylinder(axis_placement, self.radius_major, self.thickness)
        self.geometry = geo

    def is_valid(self):
        if self.thickness <= 0.1:
            print("Invalid thickness for RailingCap")
            return False
        if self.radius_major <= 0.1:
            print("Invalid radius for RailingCap")
            return False
        return True
