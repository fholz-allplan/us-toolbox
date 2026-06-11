"""
Example Script for Macro, MacroPlacement and MacroGroup
"""

import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements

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
    element = MacroGroupExample(doc)
    return element.create(build_ele)


class MacroGroupExample():
    """
    Definition of class MacroGroupExample
    """

    def __init__(self, doc):
        """
        Initialisation of class MacroGroupExample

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
        # define macro definition, taken from MacroExample script
        macro = MacroExample(self.document).create_macro("MyMacroDef")
        self.model_ele_list.append(macro)

        # define macro placements, taken from MacroPlacementExample script
        macro_placements = []
        macro_placements.append(
            MacroPlacementsExample(self.document).create_macro_placement(macro, AllplanGeo.Vector3D(0, 0, 0)))
        macro_placements.append(
            MacroPlacementsExample(self.document).create_macro_placement(macro, AllplanGeo.Vector3D(0, 1500, 0)))

        # define macro group holding the macro placements
        macrogroup = self.create_macro_group(build_ele, macro_placements)
        self.model_ele_list.append(macrogroup)

        AllplanBaseElements.ElementTransform(AllplanGeo.Vector3D(),
                                             build_ele.RotationAngleX.value,
                                             build_ele.RotationAngleY.value,
                                             build_ele.RotationAngleZ.value,
                                             self.model_ele_list)

        return (self.model_ele_list, self.handle_list)

    def create_macro_group(self, build_ele, macro_placements):
        """
        Create the element geometries

        Args:
            build_ele:         the building element.
            macro_placements:  the list of macro placements
        Returns:
            created macro group.
        """

        #------------------ Define common properties, take global Allplan settings
        com_prop = AllplanBaseElements.CommonProperties()
        com_prop.GetGlobalProperties()

        #------------------ Define 2 macro placements referencing the macro definition

        macrogroup_prop = AllplanBasisElements.MacroGroupProperties()
        macrogroup_prop.Name = build_ele.Name.value
        macrogroup = AllplanBasisElements.MacroGroupElement(com_prop, macrogroup_prop, macro_placements)
        return macrogroup
