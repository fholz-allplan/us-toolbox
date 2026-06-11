"""
Example Script for ElementGroup
"""

import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements

from BasisExamples.Hatch import HatchExample
from BasisExamples.Pattern import PatternExample
from BasisExamples.Filling import FillingExample
from BasisExamples.FaceStyle import FaceStyleExample
from BasisExamples.BitmapArea import BitmapAreaExample

print('Load ElementGroup.py')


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
    element = ElementGroupExample(doc)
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


class ElementGroupExample():
    """
    Definition of class ElementGroupExample
    """

    def __init__(self, doc):
        """
        Initialisation of class ElementGroupExample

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
            Tuple  with created elements and handles.
        """
        #------------------ Extract values from property Palette
        name = build_ele.Name.value

        #------------------ Create element group element
        elem = self.create_element_group(name, AllplanGeo.Point2D())

        #------------------ Append for creation as new Allplan elements
        self.model_ele_list.append(elem)

        AllplanBaseElements.ElementTransform(AllplanGeo.Vector3D(),
                                             build_ele.RotationAngleX.value,
                                             build_ele.RotationAngleY.value,
                                             build_ele.RotationAngleZ.value,
                                             self.model_ele_list)

        #------------------ Return element- and handle-lists to python framework
        return (self.model_ele_list, self.handle_list)


    def create_object_list(self, location):
        """
        Create some element group objects

        Args:
            location:   Point2D element for global position
        Returns:
            List with created elements.
        """

        #------------------ Define the Allplan elements for the element group
        elemenentgroup_object_list = []

        point = AllplanGeo.Point2D(location.X, location.Y)
        elemenentgroup_object_list.append(HatchExample(self.document).create_default(point, 900))
        point = AllplanGeo.Point2D(location.X+1000, location.Y)
        elemenentgroup_object_list.append(PatternExample(self.document).create_default(point, 900))
        point = AllplanGeo.Point2D(location.X+2000, location.Y)
        elemenentgroup_object_list.append(FillingExample(self.document).create_default(point, 900))
        point = AllplanGeo.Point2D(location.X+3000, location.Y)
        elemenentgroup_object_list.append(FaceStyleExample(self.document).create_default(point, 900))
        point = AllplanGeo.Point2D(location.X+4000, location.Y)
        elemenentgroup_object_list.append(BitmapAreaExample(self.document).create_default(point, 900))

        return elemenentgroup_object_list

    def create_element_group(self, name, location):
        """
        Create one element group

        Args:
            name:       Name of the element group
            location:   Point2D element for global position
        Returns:
            Created element group
        """

        #------------------ Create some objects for element group
        elemenentgroup_object_list = self.create_object_list (location)

        #------------------ Define common properties, take global Allplan settings
        com_prop = AllplanBaseElements.CommonProperties()
        com_prop.GetGlobalProperties()

        #------------------ Define common properties, take global Allplan settings

        prop = AllplanBasisElements.ElementGroupProperties()
        prop.Name = name
        prop.ModifiableFlag = False
        prop.SubType = AllplanBasisElements.SubType.eUseNoSpecialSubType

        return AllplanBasisElements.ElementGroupElement(com_prop, prop, elemenentgroup_object_list)



