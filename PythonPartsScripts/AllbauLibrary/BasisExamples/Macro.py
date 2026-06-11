"""
Example Script for Macro and MacroPlacement
"""

import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_Geometry as AllplanGeo

from BasisExamples.ElementGroup import ElementGroupExample

class MacroExample():
    """
    Definition of class MacroExample
    """

    def __init__(self, doc):
        """
        Initialisation of class MacroExample

        Args:
            doc: input document
        """
        self.document = doc

    def create_macro(self, name):
        """
        Create the macro definition

        Args:
            name:  the name of the macro
        Returns:
            created macro definition.
        """

        #------------------ Define one macro slide with 5 objects
        #                   Take the objects from element group example
        object_list = ElementGroupExample(self.document).create_object_list(AllplanGeo.Point2D())

        slide = AllplanBasisElements.MacroSlideElement(
            AllplanBasisElements.MacroSlideProperties(),
            object_list)

        slide_list = []
        slide_list.append(slide)

        #------------------ Define macro definition

        macro_prop = AllplanBasisElements.MacroProperties()
        macro_prop.Name = name
        macro_prop.CatalogName = "STD\\Library" # set to some useful value

        macro = AllplanBasisElements.MacroElement(macro_prop, slide_list)
        return macro

