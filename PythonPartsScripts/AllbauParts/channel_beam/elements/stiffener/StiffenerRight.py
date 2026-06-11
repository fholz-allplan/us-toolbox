import NemAll_Python_Geometry as AllplanGeo
from NemAll_Python_Geometry import Point3D, Vector3D, Move

from ...abstract_classes.RightSided import RightSided
from .Stiffener import Stiffener
from ..beam.CBeam import CBeam
from typing import Any

class StiffenerRight(Stiffener, RightSided):

    def __init__(
        self,
        height,
        width,
        thickness,
        slope_data,
        pillar_web_thickness,
        outer,
        symmetric,
    ):
        if symmetric:
            if not Stiffener.data_left:
                raise Exception("Dictionary Stiffener.data_left is empty!")
            super().__init__(
                Stiffener.data_left["height"],
                Stiffener.data_left["width"],
                Stiffener.data_left["thickness"],
                Stiffener.data_left["slope_data"],
                Stiffener.data_left["pillar_web_thickness"],
                Stiffener.data_left["outer"],
            )
        else:
            super().__init__( height, width, thickness, slope_data, pillar_web_thickness, outer)
        width = self._width
        RightSided.__init__(self, symmetric)

    def add_child_element(self, child_element: Any, child_local_point: Point3D, child_shift_vector: Vector3D) -> None:
        if(isinstance(child_element, CBeam)):
            child_element_end_vector = child_shift_vector + Vector3D(child_local_point).Reverse()
            child_element.end_point = Move(self.reference_point, child_element_end_vector)
            self._child_elements.add(child_element)
        else:
            super().add_child_element(child_element, child_local_point, child_shift_vector)

    def create(self):
        main_stiffener_geometry = super().create()[0]
        if self._outer:
            outer_stiffener_geometry = super().create()[0]
            outer_stiffener_geometry = AllplanGeo.Move(
                outer_stiffener_geometry,
                AllplanGeo.Vector3D(self._pillar_web_thickness + self.width, 0, 0),
            )
            return [main_stiffener_geometry, outer_stiffener_geometry]
        return [main_stiffener_geometry]

    def set_width(self):
        Stiffener.width_right = self._width



    def __str__(self):
        return "Stiffener right"
