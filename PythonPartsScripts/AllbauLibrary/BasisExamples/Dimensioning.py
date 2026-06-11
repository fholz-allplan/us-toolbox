"""
Example Script for Dimensioning
"""

import math

import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements

from HandleDirection import HandleDirection
from HandleProperties import HandleProperties


print('Load Dimensioning.py')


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

    # disable pylint warning for unused arguments
    del build_ele
    del name
    del value

    return True

def create_element(build_ele, doc):
    """
    Creation of element

    Args:
        build_ele: the building element.
        doc:       input document
    """
    element = DimensioningExample(doc)
    return element.create(build_ele)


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
    return create_element(build_ele, doc)


class DimensioningExample():
    """
    Definition of class DimensioningExample
    """

    def __init__(self, doc):
        """
        Initialisation of class DimensioningExample

        Args:
            doc: input document
        """

        self.model_ele_list = []
        self.handle_list = []
        self.document = doc


    def create(self, build_ele):
        """
        Create the elements

        Args:
            build_ele:  the building element.

        Returns:
            tuple  with created elements and handles.
        """

        #----------------- Extract palette parameter values

        length = build_ele.Length.value
        height = build_ele.Height.value


        #------------------ Define the elements

        dim_points = AllplanGeo.Point3DList()

        polyline = AllplanGeo.Polyline2D()
        polyline += AllplanGeo.Point2D()

        for i in range(1,5):
            polyline += AllplanGeo.Point2D(length * i,height * (i - 1))
            polyline += AllplanGeo.Point2D(length * i,height * i)

        for i in range(0,polyline.Count()):
            dim_points.append(AllplanGeo.Point3D(polyline[i]))


        #------------------ Define common properties, take global Allplan settings

        common_prop = AllplanBaseElements.CommonProperties()
        common_prop.GetGlobalProperties()

        dim_prop = AllplanBasisElements.DimensionProperties(self.document, AllplanBasisElements.Dimensioning.eDimensionLine)

        dim_prop.TextHeightDimensionNumber = 3
        dim_prop.FontIDDimensionNumber     = 3
        dim_prop.LeadingCharacter          = "lead "
        dim_prop.TailingCharacters         = " tail"
        dim_prop.TextLocation              = AllplanBasisElements.TextLocation.eBASIS_DIM_TOP_CENTER

        dim_line_x = AllplanBasisElements.DimensionLineElement(dim_points, AllplanGeo.Vector2D(0, -1500), AllplanGeo.Vector2D(1000, 0), dim_prop)

        dim_prop.LeadingCharacter          = ""
        dim_prop.TailingCharacters         = ""

        dim_line_y = AllplanBasisElements.DimensionLineElement(dim_points, AllplanGeo.Vector2D(-1500, 0), AllplanGeo.Vector2D(0, 1000), dim_prop)

        dim_line_x.SetCommonProperties(common_prop)
        dim_line_y.SetCommonProperties(common_prop)

        elevation_prop = AllplanBasisElements.DimensionProperties(self.document, AllplanBasisElements.Dimensioning.eElevation)

        elevation_prop.TextHeightDimensionNumber = 3
        elevation_prop.FontIDDimensionNumber     = 3
        elevation_prop.PointSymbol               = 1001
        elevation_prop.ElevationBaseOffset       = 5000

        elevation_x = AllplanBasisElements.ElevationElement(dim_points, AllplanGeo.Vector2D(0, -500), AllplanGeo.Vector2D(1000, 0), elevation_prop)

        elevation_prop.PointSymbol         = 1051
        elevation_prop.ElevationBaseOffset = 8000
        elevation_prop.TextOffset          = 2

        elevation_y = AllplanBasisElements.ElevationElement(dim_points, AllplanGeo.Vector2D(-500, 0), AllplanGeo.Vector2D(0, 1000), elevation_prop)

        elevation_x.SetCommonProperties(common_prop)
        elevation_y.SetCommonProperties(common_prop)


        #------------------ Append 2D line as new Allplan elements

        self.model_ele_list.append(AllplanBasisElements.ModelElement2D(common_prop, polyline))
        self.model_ele_list.append(dim_line_x)
        self.model_ele_list.append(dim_line_y)
        self.model_ele_list.append(elevation_x)
        self.model_ele_list.append(elevation_y)

        return (self.model_ele_list, self.handle_list)

