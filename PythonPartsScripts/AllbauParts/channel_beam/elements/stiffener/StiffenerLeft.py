from ..beam.CBeam import CBeam
import NemAll_Python_Geometry as AllplanGeo
from NemAll_Python_Geometry import Move, Vector3D, Point3D

from .Stiffener import Stiffener
from typing import Any


class StiffenerLeft(Stiffener):
    def __init__(
        self, height, width, thickness, slope_data, pillar_web_thickness, outer
    ):
        super().__init__(
            height, width, thickness, slope_data, pillar_web_thickness, outer
        )
        Stiffener.data_left["height"] = height
        Stiffener.data_left["width"] = width
        Stiffener.data_left["thickness"] = thickness
        Stiffener.data_left["slope_data"] = slope_data
        Stiffener.data_left["pillar_web_thickness"] = pillar_web_thickness
        Stiffener.data_left["outer"] = outer

    def add_child_element(self, child_element: Any, child_local_point: Point3D, child_shift_vector: Vector3D) -> None:
        if isinstance(child_element, CBeam):
            child_element_start_vector = child_shift_vector + Vector3D(child_local_point).Reverse()
            child_element.start_point = Move(self.reference_point, child_element_start_vector)
            child_element.reference_point = child_element.start_point
            self._child_elements.add(child_element)
        else:
            super().add_child_element(child_element, child_local_point, child_shift_vector)

    def create(self):
        main_stiffener_geometry = super().create()[0]
        if self._outer:
            outer_stiffener_geometry = super().create()[0]
            outer_stiffener_geometry = AllplanGeo.Move(
                outer_stiffener_geometry,
                AllplanGeo.Vector3D(-(self._pillar_web_thickness + self.width), 0, 0),
            )
            return [main_stiffener_geometry, outer_stiffener_geometry]
        return [main_stiffener_geometry]

    def set_width(self):
        Stiffener.width_left = self._width

    def __str__(self):
        return "Stiffener left"
