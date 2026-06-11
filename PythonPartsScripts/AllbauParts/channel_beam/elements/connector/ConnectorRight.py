# import NemAll_Python_Geometry as AllplanGeo

from ...abstract_classes.RightSided import RightSided
from .Connector import Connector
from ..beam.Beam import Beam
import NemAll_Python_Geometry as AllplanGeo
from NemAll_Python_Geometry import Point3D, Vector3D, Move

from typing import Any

class ConnectorRight(Connector, RightSided):
    def __init__(self, height, width, thickness, symmetric, is_shown):
        if symmetric:
            if not Connector.data_left:
                raise Exception("Dictionary Connector.data_left is empty!")
            Connector.__init__(
                self,
                Connector.data_left["height"],
                Connector.data_left["width"],
                Connector.data_left["thickness"],
                Connector.data_left["is_shown"],
            )
        else:
            Connector.__init__(self, height, width, thickness, is_shown)
        RightSided.__init__(self, symmetric)


    def add_child_element(self, child_element: Any, child_local_point: Point3D, child_shift_vector: Vector3D) -> None:
        if(isinstance(child_element, Beam)):
            child_element_end_vector = child_shift_vector + Vector3D(child_local_point).Reverse()
            child_element.end_point = Move(self.reference_point, child_element_end_vector)
            self._child_elements.add(child_element)
        else:
            super().add_child_element(child_element, child_local_point, child_shift_vector)


    def __str__(self):
        return "Connector right"
