"""
Example Script for MacroPlacements
"""

import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements

from BasisExamples.Macro import MacroExample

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
    element = MacroPlacementsExample(doc)

    return element.create(build_ele)


class MacroPlacementsExample():
    """
    Definition of class MacroPlacementsExample
    """

    def __init__(self, doc):
        """
        Initialisation of class MacroPlacementsExample

        Args:
            doc: input document
        """
        self.model_ele_list = []
        self.handle_list = []
        self.document = doc


    def create(self, build_ele):
        """
        Create the elements

        Returns:
            tuple  with created elements and handles.
        """
        # define macro definition
        macro = MacroExample(self.document).create_macro("MyMacroDef")
        self.model_ele_list.append(macro)

        # define fist placement
        self.model_ele_list.append(self.create_macro_placement(macro, AllplanGeo.Vector3D(0, 0, 0)))

        # define second placement
        self.model_ele_list.append(self.create_macro_placement(macro, AllplanGeo.Vector3D(0, 1500, 0)))

        AllplanBaseElements.ElementTransform(AllplanGeo.Vector3D(),
                                             build_ele.RotationAngleX.value,
                                             build_ele.RotationAngleY.value,
                                             build_ele.RotationAngleZ.value,
                                             self.model_ele_list)

        return (self.model_ele_list, self.handle_list)

    def create_macro_placement(self, macro, transvec):
        """
        Create a macro placements referencing the macro definition

        Args:
            transvec:  Vector3D translation vector for macro placement matrix

        Returns:
            created macro placement.
        """

        #------------------ Define common properties, take global Allplan settings
        com_prop = AllplanBaseElements.CommonProperties()
        com_prop.GetGlobalProperties()

        #------------------ Define macro placement referencing the macro definition

        matrix = AllplanGeo.Matrix3D()
        matrix.Translate (transvec)
        mp_prop = AllplanBasisElements.MacroPlacementProperties()
        mp_prop.Matrix = matrix

        macroplacement = AllplanBasisElements.MacroPlacementElement(com_prop, mp_prop, macro, [])
        return macroplacement

