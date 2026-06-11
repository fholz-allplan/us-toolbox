"""
Example Script for adding attributes to all Basis Elements
"""

import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_Utility as AllplanUtil # VecDoubleList, VecIntList, VecStringList
import NemAll_Python_BaseElements as AllplanBaseElements

from GeometryExamples.GeometryElements import GeometryElements
from BasisExamples.Hatch import HatchExample
from BasisExamples.Pattern import PatternExample
from BasisExamples.Filling import FillingExample
from BasisExamples.FaceStyle import FaceStyleExample
from BasisExamples.BitmapArea import BitmapAreaExample
from BasisExamples.Symbol2D import Symbol2DExample
from BasisExamples.Symbol3D import Symbol3DExample
from BasisExamples.ElementGroup import ElementGroupExample
from BasisExamples.Text import TextExample
from BasisExamples.Macro import MacroExample
from BasisExamples.MacroPlacements import MacroPlacementsExample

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


def create_element(build_ele, doc):
    """
    Creation of element

    Args:
        build_ele: the building element.
        doc:       input document
    """
    element = AttributeExample(doc, build_ele)
    return element.create()

class AttributeExample():
    """
    Definition of class AttributeExample
    """

    def __init__(self, doc, build_ele):
        """
        Initialisation of class AttributeExample

        Args:
            doc:       input document
            build_ele: building element
        """
        self.elems = []
        self.handle_list = None
        self.doc = doc
        self.building_element = build_ele

    def create(self):
        """
        Create the elements

        Args:
            build_ele:  the building element.

        Returns:
            tuple  with created elements and handles.
        """
        self.create_elements_with_attributes()
        return (self.elems, self.handle_list)

    def create_attribute_list(self):
        """
        Create the elements

        Returns:
            AllplanBaseElements.Attributes object filled with attributes
        """
        #------------------ Define attributes for elements
        attr_list = []
        # laufende Nummer
        attr_list.append(AllplanBaseElements.AttributeInteger(206, 11111111))
        # Schichtdicke
        attr_list.append(AllplanBaseElements.AttributeDouble(211, 1111.11111))
        # Faktor_Wärmebedarf
        attr_list.append(AllplanBaseElements.AttributeString(987, "11111111"))
        # Abrechnungsart
        attr_list.append(AllplanBaseElements.AttributeEnum(120, 11))
        # Freigabe-Datum
        attr_list.append(AllplanBaseElements.AttributeDate(386, 11, 11, 1980))

        # Freigabe-Datum
        values = AllplanUtil.VecIntList()
        values[:] = [11111111, 1111111, 1111111]
        attr_list.append(AllplanBaseElements.AttributeIntegerVec(55, values))

        # Freigabe-Datum
        values = AllplanUtil.VecDoubleList()
        values[:] = [1111.11111, 1111.11111, 1111.11111]
        attr_list.append(AllplanBaseElements.AttributeDoubleVec(50, values))

        # invisible StringVector attribute
        values = AllplanUtil.VecStringList()
        values[:] = ["11111111", "11111111", "11111111"]
        attr_list.append(AllplanBaseElements.AttributeStringVec(611, values))

        # invisible ByteVector attribute
        values = AllplanUtil.VecByteList()
        values[:] = bytes(
            [0x00, 0x01, 0x02, 0x03, 0x04, 0x05, 0x06, 0x07, 0x08, 0x09, 0x0A, 0x0B, 0x0C, 0x0D, 0x0E, 0x0F,
             0x10, 0x11, 0x12, 0x13, 0x14, 0x15, 0x16, 0x17, 0x18, 0x19, 0x1A, 0x1B, 0x1C, 0x1D, 0x1E, 0x1F,
             0x20, 0x21, 0x22, 0x23, 0x24, 0x25, 0x26, 0x27, 0x28, 0x29, 0x2A, 0x2B, 0x2C, 0x2D, 0x2E, 0x2F,
             0x30, 0x31, 0x32, 0x33, 0x34, 0x35, 0x36, 0x37, 0x38, 0x39, 0x3A, 0x3B, 0x3C, 0x3D, 0x3E, 0x3F,
             0x40, 0x41, 0x42, 0x43, 0x44, 0x45, 0x46, 0x47, 0x48, 0x49, 0x4A, 0x4B, 0x4C, 0x4D, 0x4E, 0x4F,
             0x50, 0x51, 0x52, 0x53, 0x54, 0x55, 0x56, 0x57, 0x58, 0x59, 0x5A, 0x5B, 0x5C, 0x5D, 0x5E, 0x5F,
             0x60, 0x61, 0x62, 0x63, 0x64, 0x65, 0x66, 0x67, 0x68, 0x69, 0x6A, 0x6B, 0x6C, 0x6D, 0x6E, 0x6F,
             0x70, 0x71, 0x72, 0x73, 0x74, 0x75, 0x76, 0x77, 0x78, 0x79, 0x7A, 0x7B, 0x7C, 0x7D, 0x7E, 0x7F])
        attr_list.append(AllplanBaseElements.AttributeByteVec(610, values))

        # Extract all parameters from building element and add them as attribute to Allplan element
        param_dict = self.building_element.get_parameter_dict()
        if param_dict is not None:
            attr_list.append(AllplanBaseElements.AttributeString(38, repr(param_dict)))

        attr_set_list = []
        attr_set_list.append(AllplanBaseElements.AttributeSet(attr_list))

        attributes = AllplanBaseElements.Attributes(attr_set_list)
        return attributes

    def create_elements_with_attributes(self):
        """
        Create some elements and add attributes
        """

        #------------------ Define common properties, take global Allplan settings
        com_prop = AllplanBaseElements.CommonProperties()
        com_prop.GetGlobalProperties()

        #------------------ Define the Allplan elements
        self.elems.append(TextExample(self.doc).create_text("2D model elements", -6000, 0))
        self.elems.append(GeometryElements(self.doc).create_line2d())
        self.elems[-1].SetAttributes(self.create_attribute_list())
        self.elems.append(GeometryElements(self.doc).create_polyline2d())
        self.elems[-1].SetAttributes(self.create_attribute_list())
        self.elems.append(GeometryElements(self.doc).create_polygon2d())
        self.elems[-1].SetAttributes(self.create_attribute_list())
        self.elems.append(GeometryElements(self.doc).create_arc2d())
        self.elems[-1].SetAttributes(self.create_attribute_list())
        self.elems.append(GeometryElements(self.doc).create_spline2d())
        self.elems[-1].SetAttributes(self.create_attribute_list())

        self.elems.append(TextExample(self.doc).create_text("3D model elements", -6000, 2000))
        self.elems.append(GeometryElements(self.doc).create_line3d())
        self.elems[-1].SetAttributes(self.create_attribute_list())
        self.elems.append(GeometryElements(self.doc).create_polyline3d())
        self.elems[-1].SetAttributes(self.create_attribute_list())
        self.elems.append(GeometryElements(self.doc).create_polygon3d())
        self.elems[-1].SetAttributes(self.create_attribute_list())
        self.elems.append(GeometryElements(self.doc).create_arc3d())
        self.elems[-1].SetAttributes(self.create_attribute_list())
        self.elems.append(GeometryElements(self.doc).create_spline3d())
        self.elems[-1].SetAttributes(self.create_attribute_list())
        self.elems.append(GeometryElements(self.doc).create_polyhedron3d())
        self.elems[-1].SetAttributes(self.create_attribute_list())
        self.elems.append(GeometryElements(self.doc).create_brep3d())
        self.elems[-1].SetAttributes(self.create_attribute_list())
        self.elems.append(GeometryElements(self.doc).create_ellipsoid3d())
        self.elems[-1].SetAttributes(self.create_attribute_list())
        self.elems.append(GeometryElements(self.doc).create_cuboid3d())
        self.elems[-1].SetAttributes(self.create_attribute_list())
        self.elems.append(GeometryElements(self.doc).create_cone3d())
        self.elems[-1].SetAttributes(self.create_attribute_list())
        self.elems.append(GeometryElements(self.doc).create_cylinder3d())
        self.elems[-1].SetAttributes(self.create_attribute_list())

        self.elems.append(TextExample(self.doc).create_text("2D hatch", -6000, 3000))
        self.elems.append(HatchExample(self.doc).create_default(AllplanGeo.Point2D(0, 3000), 900))
        self.elems[-1].SetAttributes(self.create_attribute_list())

        self.elems.append(TextExample(self.doc).create_text("2D pattern", -6000, 4000))
        self.elems.append(PatternExample(self.doc).create_default(AllplanGeo.Point2D(0, 4000), 900))
        self.elems[-1].SetAttributes(self.create_attribute_list())

        self.elems.append(TextExample(self.doc).create_text("2D filling", -6000, 5000))
        self.elems.append(FillingExample(self.doc).create_default(AllplanGeo.Point2D(0, 5000), 900, 255, 128, 50))
        self.elems[-1].SetAttributes(self.create_attribute_list())

        self.elems.append(TextExample(self.doc).create_text("2D facestyle", -6000, 6000))
        self.elems.append(FaceStyleExample(self.doc).create_default(AllplanGeo.Point2D(0, 6000), 900))
        self.elems[-1].SetAttributes(self.create_attribute_list())

        self.elems.append(TextExample(self.doc).create_text("2D bitmap area", -6000, 7000))
        self.elems.append(BitmapAreaExample(self.doc).create_default(AllplanGeo.Point2D(0, 7000), 900))
        self.elems[-1].SetAttributes(self.create_attribute_list())

        self.elems.append(TextExample(self.doc).create_text("2D symbol", -6000, 8000))
        self.elems.append(Symbol2DExample(self.doc).create_default(AllplanGeo.Point2D(500, 8500), True))
        self.elems[-1].SetAttributes(self.create_attribute_list())

        self.elems.append(TextExample(self.doc).create_text("3D symbol", -6000, 9000))
        self.elems.append(Symbol3DExample(self.doc).create_default(AllplanGeo.Point3D(500, 9500, 0), True))

        self.elems.append(TextExample(self.doc).create_text("Element group", -6000, 10000))
        self.elems.append(ElementGroupExample(self.doc).create_element_group("", AllplanGeo.Point2D(0, 10000)))
        self.elems[-1].SetAttributes(self.create_attribute_list())

        self.elems.append(TextExample(self.doc).create_text("Macro placement", -6000, 11000))
        self.elems.append(MacroExample(self.doc).create_macro("MyMacroDef"))
        transvec = AllplanGeo.Vector3D(0, 11000, 0)
        self.elems.append(MacroPlacementsExample(self.doc).create_macro_placement(self.elems[-1], transvec))
        self.elems[-1].SetAttributes(self.create_attribute_list())


