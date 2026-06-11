"""
Example Script for BitmapArea
"""

import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements

from HandleDirection import HandleDirection
from HandleProperties import HandleProperties
from GeometryExamples.GeometryElements import GeometryElements

print('Load BitmapArea.py')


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
    element = BitmapAreaExample(doc)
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


class BitmapAreaExample():
    """
    Definition of class BitmapAreaExample
    """

    def __init__(self, doc):
        """
        Initialisation of class BitmapAreaExample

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

    def create_default(self, location, size):
        """
        Create simple bitmap area element

        Args:
            location:  the Point2D location in global coordinates of base polygon
            size:      the width and height of the polygon

        Returns:
            Created bitmap area element
        """
        com_prop = AllplanBaseElements.CommonProperties()
        com_prop.GetGlobalProperties()

        elem = AllplanBasisElements.BitmapAreaElement(
            com_prop,
            AllplanBasisElements.BitmapAreaProperties(),
            GeometryElements(self.document).create_square2d(location, size))
        return elem

    def create_geometry(self, build_ele):
        """
        Create the element geometries

        Args:
            build_ele:  the building element.
        """

        #----------------- Extract palette parameter values

        length                 = build_ele.Length.value
        width                  = build_ele.Width.value

        #------------------ Define the polygon

        polygon = AllplanGeo.Polygon2D()
        polygon += AllplanGeo.Point2D(0,0)
        polygon += AllplanGeo.Point2D(length,0)
        polygon += AllplanGeo.Point2D(length,width)
        polygon += AllplanGeo.Point2D(0,width)
        polygon += AllplanGeo.Point2D(0,0)

        #------------------ Define common properties, take global Allplan settings

        com_prop = AllplanBaseElements.CommonProperties()
        com_prop.GetGlobalProperties()

        #------------------ Define BitmapArea properties

        bitmaparea_prop = AllplanBasisElements.BitmapAreaProperties()
        bitmaparea_prop.BitmapName                   = build_ele.BitmapName.value
        bitmaparea_prop.UseMetricalValues            = build_ele.UseMetricalValues.value
        bitmaparea_prop.UseRepeatTile                = build_ele.UseRepeatTile.value
        bitmaparea_prop.UsePixelMask                 = build_ele.UsePixelMask.value
        bitmaparea_prop.TransparentColor             = AllplanBasisElements.ARGB (build_ele.TransparentRed.value,
                                                                                  build_ele.TransparentGreen.value,
                                                                                  build_ele.TransparentBlue.value,
                                                                                  build_ele.TransparentAlpha.value)
        bitmaparea_prop.TransparentColorTolerance    = build_ele.TransparentColorTolerance.value

        bitmaparea_prop.UseReferencePoint            = build_ele.UseReferencePoint.value
        bitmaparea_prop.ReferencePoint               = AllplanGeo.Point2D (build_ele.ReferencePointX.value,
                                                                           build_ele.ReferencePointY.value)
        bitmaparea_prop.UseDirectionToReferenceLine  = build_ele.UseDirectionToReferenceLine.value
        if build_ele.DirectionToReferenceLine.value:
            bitmaparea_prop.DirectionToReferenceLine = build_ele.DirectionToReferenceLine.value

        rotation_angle                               = AllplanGeo.Angle ()
        rotation_angle.Deg                           = build_ele.RotationAngle.value
        bitmaparea_prop.RotationAngle                = rotation_angle
        bitmaparea_prop.XOffset                      = build_ele.XOffset.value
        bitmaparea_prop.YOffset                      = build_ele.YOffset.value
        bitmaparea_prop.XScalingFactor               = build_ele.XScalingFactor.value
        bitmaparea_prop.YScalingFactor               = build_ele.YScalingFactor.value

        #------------------ Append for creation as new Allplan elements

        self.model_ele_list.append(AllplanBasisElements.BitmapAreaElement(com_prop, bitmaparea_prop, polygon))

        #------------------ Handles
        origin = AllplanGeo.Point3D(0, 0, 0)
        corner = AllplanGeo.Point3D(length, width, 0)

        handle1 = HandleProperties("UpperRightCorner",
                                   corner,
                                   origin,
                                   [("Length", HandleDirection.x_dir),
                                    ("Width", HandleDirection.y_dir)],
                                   HandleDirection.xy_dir,
                                   True)
        self.handle_list.append(handle1)
