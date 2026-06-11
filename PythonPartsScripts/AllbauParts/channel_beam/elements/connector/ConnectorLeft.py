# import NemAll_Python_Geometry as AllplanGeo

from .Connector import Connector
from ..beam.Beam import Beam
import NemAll_Python_Geometry as AllplanGeo
from NemAll_Python_Geometry import Point3D, Vector3D, Move

from typing import Any


class ConnectorLeft(Connector):
    def __init__(self, height, width, thickness, is_shown):
        super().__init__(height, width, thickness, is_shown)
        Connector.data_left["height"] = height
        Connector.data_left["width"] = width
        Connector.data_left["thickness"] = thickness
        Connector.data_left["is_shown"] = is_shown


    def add_child_element(self, child_element: Any, child_local_point: Point3D, child_shift_vector: Vector3D) -> None:
        if(isinstance(child_element, Beam)):
            child_element_start_vector = child_shift_vector + Vector3D(child_local_point).Reverse()
            child_element.start_point = Move(self.reference_point, child_element_start_vector)
            child_element.reference_point = child_element.start_point
            self._child_elements.add(child_element)
        else:
            super().add_child_element(child_element, child_local_point, child_shift_vector)

    def __str__(self):
        return "Connector left"
