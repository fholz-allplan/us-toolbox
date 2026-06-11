"""
Example Script for Text
"""

import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements

print('Load Text.py')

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
    element = TextExample(doc)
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


class TextExample():
    """
    Definition of class TextExample
    """

    def __init__(self, doc):
        """
        Initialisation of class TextExample

        Args:
            doc: input document
        """

        self.model_ele_list = []
        self.handle_list = None
        self.document = doc

    def create(self, build_ele):
        """
        Create the elements

        Args:
            build_ele:  the building element.

        Returns:
            tuple  with created elements and handles.
        """
        #------------------ Create text propery element
        props = self.create_text_prop (build_ele)

        #------------------ Create some text elements
        self.model_ele_list.append(
            self.create_text(build_ele.Text.value, 0, 0, props))

        #------------------ Return element- and handle-lists to python
        #framework
        return (self.model_ele_list, self.handle_list)


    def create_text(self
                    ,text
                    ,xlocation=0.0
                    ,ylocation=0.0
                    ,text_prop=AllplanBasisElements.TextProperties()):
        """
        Create one text element

        Args:
            text:                Text string for text element
            xlocation:           Global X coordinate for text element
            ylocation:           Global Y coordinate for text element
            text_prop:           Text property element
        Return:
            Created text element
        """

        #------------------ Define common properties, take global Allplan
        com_prop = AllplanBaseElements.CommonProperties()
        com_prop.GetGlobalProperties()

        #------------------ Define Text
        location = AllplanGeo.Point2D(xlocation,ylocation)
        return AllplanBasisElements.TextElement(com_prop, text_prop, text, location)


    def create_text_prop(self, build_ele):
        """
        Create one text element

        Args:
            build_ele:  the building element.
        Return:
            Created text property element
        """

        #------------------ Define Text properties
        text_angle = AllplanGeo.Angle()
        text_angle.Deg = build_ele.RotationAngle.value
        slope_angle = AllplanGeo.Angle()
        slope_angle.Deg = build_ele.ColumnSlopeAngle.value
        font_angle = AllplanGeo.Angle()
        font_angle.Deg = build_ele.FontAngle.value

        text_prop = AllplanBasisElements.TextProperties()
        text_prop.Height = build_ele.Height.value
        text_prop.Width = build_ele.Width.value
        text_prop.Alignment = self.alignment_type_converter(build_ele.Alignment.value)
        text_prop.TextAngle = text_angle
        text_prop.FontAngle = font_angle
        text_prop.ColumnSlopeAngle = slope_angle
        text_prop.LineFeed = build_ele.LineFeed.value
        text_prop.IsScaleDependent = build_ele.IsScaleDependent.value
        text_prop.HasTextFrame = build_ele.HasTextFrame.value
        if build_ele.HasTextFrame.value:
            text_prop.TextFramePen = build_ele.FramePen.value
            text_prop.TextFrameStroke = build_ele.FrameStroke.value
            text_prop.TextFrameColor = build_ele.FrameColor.value
        text_prop.HasBackgroundColor = build_ele.HasBackgroundColor.value
        if build_ele.HasBackgroundColor.value:
            text_prop.BackgroundColor = build_ele.BackgroundColor.value
        text_prop.Type = AllplanBasisElements.TextType.eNormalText
        text_prop.Font = build_ele.FontId.value
        text_prop.Expansion = 1

        return text_prop

    def alignment_type_converter(self, key):
        """
        Converter for text alignment type
        """
        # define a dictonary
        switcher = {
            "LeftBottom":  AllplanBasisElements.TextAlignment.eLeftBottom,
            "RightBottom": AllplanBasisElements.TextAlignment.eRightBottom,
            "RightTop":    AllplanBasisElements.TextAlignment.eRightTop,
            "LeftTop":     AllplanBasisElements.TextAlignment.eLeftTop,
            "MiddleMiddle":AllplanBasisElements.TextAlignment.eMiddleMiddle,
            "MiddleBottom":AllplanBasisElements.TextAlignment.eMiddleBottom,
            "RightMiddle": AllplanBasisElements.TextAlignment.eRightMiddle,
            "MiddleTop":   AllplanBasisElements.TextAlignment.eMiddleTop,
            "LeftMiddle":  AllplanBasisElements.TextAlignment.eLeftMiddle,
            }
        # extract value by key, default == AllplanBasisElements.TextAlignment.eMiddleMiddle
        return switcher.get(key, AllplanBasisElements.TextAlignment.eMiddleMiddle)

