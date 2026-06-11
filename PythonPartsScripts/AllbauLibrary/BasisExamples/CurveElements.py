"""
Example Script for CurveElements
"""

import math

import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements

from HandleDirection import HandleDirection
from HandleProperties import HandleProperties


print('Load CurveElements.py')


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
    element = CurveElementsExample(doc)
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


class CurveElementsExample():
    """
    Definition of class CurveElementsExample
    """

    def __init__(self, doc):
        """
        Initialisation of class CurveElementsExample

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
        self.create_geometry(build_ele)
        return (self.model_ele_list, self.handle_list)


    def create_geometry(self, build_ele):
        """
        Create the element geometries

        Args:
            build_ele:  the building element.
        """

        #----------------- Extract palette parameter values

        length = build_ele.Length.value
        width = build_ele.Width.value

        #------------------ Define the curve elements
        line = AllplanGeo.Line2D(0, 0, 0, width/2)

        polyline = AllplanGeo.Polyline2D()
        polyline += AllplanGeo.Point2D(length/2,0)
        polyline += AllplanGeo.Point2D(length/2 + length/4,0)
        polyline += AllplanGeo.Point2D(length/2 + length/4,width/2)
        polyline += AllplanGeo.Point2D(length,width/2)

        arc = AllplanGeo.Arc2D(AllplanGeo.Point2D(length/4, width/2 + width/4),
                               length/4, width/4, math.pi / 2, 0, math.pi, True)

        spline = AllplanGeo.Spline2D()
        spline += AllplanGeo.Point2D(length/2, width/2)
        spline += AllplanGeo.Point2D(length/2+length/4, width/2+width/4)
        spline += AllplanGeo.Point2D(length, width)
        spline.SetStartVector(AllplanGeo.Vector2D(1, 0))
        spline.SetEndVector(AllplanGeo.Vector2D(1, 0))

        #------------------ Define common properties, take global Allplan settings

        common_prop = AllplanBaseElements.CommonProperties()
        common_prop.GetGlobalProperties()

        #------------------ Define pattern curve properties
        patterncurve_prop = AllplanBasisElements.PatternCurveProperties()
        if build_ele.HasPatternCurve.value:
            patterncurve_prop.PatternID = build_ele.PatternID.value
            patterncurve_prop.Height = build_ele.PatternHeight.value
            patterncurve_prop.Width = build_ele.PatternWidth.value
            patterncurve_prop.AlignmentType = self.alignment_type_converter(build_ele.Alignment.value)
            patterncurve_prop.IntersectionType = self.intersection_type_converter(build_ele.Intersection.value)

        #------------------ Define end symbols properties
        endsymbols_prop = AllplanBasisElements.EndSymbolsProperties()
        if build_ele.HasStartSymbol.value:
            endsymbols_prop.StartID = build_ele.StartSymbolID.value
            endsymbols_prop.StartSize = build_ele.StartSymbolSize.value
        if build_ele.HasEndSymbol.value:
            endsymbols_prop.EndID = build_ele.EndSymbolID.value
            endsymbols_prop.EndSize = build_ele.EndSymbolSize.value

        #------------------ Append 2D line as new Allplan elements

        self.model_ele_list.append(AllplanBasisElements.ModelElement2D(common_prop, patterncurve_prop,
                                                                       endsymbols_prop, line))
        self.model_ele_list.append(AllplanBasisElements.ModelElement2D(common_prop, patterncurve_prop,
                                                                       endsymbols_prop, polyline))
        self.model_ele_list.append(AllplanBasisElements.ModelElement2D(common_prop, patterncurve_prop,
                                                                       endsymbols_prop, arc))
        self.model_ele_list.append(AllplanBasisElements.ModelElement2D(common_prop, patterncurve_prop,
                                                                       endsymbols_prop, spline))

        #------------------ Handles

        origin = AllplanGeo.Point3D(0, 0, 0)
        corner = AllplanGeo.Point3D(length, width, 0)

        handle1 = HandleProperties("EndPoint",
                                   corner,
                                   origin,
                                   [("Length", HandleDirection.x_dir),
                                    ("Width", HandleDirection.y_dir)],
                                   HandleDirection.xy_dir,
                                   True)
        self.handle_list.append(handle1)

    def alignment_type_converter(self, argument):
        """
        Converter for alignment type
        """
        switcher = {
            "Left": AllplanBasisElements.PatternCurveAlignment.eLeft,
            "Center": AllplanBasisElements.PatternCurveAlignment.eCenter,
            "Right": AllplanBasisElements.PatternCurveAlignment.eRight,
            }
        return switcher.get(argument, 1)

    def intersection_type_converter(self, argument):
        """
        Converter for intersection type
        """
        switcher = {
            "Disabled": AllplanBasisElements.PatternCurveIntersectionType.eDisabled,
            "Miter": AllplanBasisElements.PatternCurveIntersectionType.eMiter,
            "Joint": AllplanBasisElements.PatternCurveIntersectionType.eJoint,
            "Seamless": AllplanBasisElements.PatternCurveIntersectionType.eSeamless,
            }
        return switcher.get(argument, 1)
