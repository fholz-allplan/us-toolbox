import abc
from typing import Any, List, Tuple, Set

import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_Geometry as AllplanGeo
from NemAll_Python_Geometry import Point3D, Polyhedron3D, Vector3D


# from .ElementDisplayable import ElementDisplayable


class ElementInterface(abc.ABC):

    elements_displayable = {"creatable": [], "removable": []}

    def __init__(self):
        self._com_prop: Any = AllplanBaseElements.CommonProperties()
        self._com_prop.GetGlobalProperties()
        self._child_elements: Set[ElementInterface] = set()
        self._reference_point: Point3D = None
        self._shift_vector: Vector3D = None
        self._reference_point_not_updated_error: Any = Exception(
            self.__str__()
            + " class reference point has not been updated!\n "
            + "Continue after update!"
        )

    # --------------- Getters and Setters ----------------------

    @property
    def com_prop(self) -> Any:
        """Get standart common properties"""
        return self._com_prop

    @com_prop.setter
    def com_prop(self, value):
        """Set standart common properties"""
        self._com_prop = value

    @property
    def reference_point(self) -> Point3D:
        return self._reference_point

    @reference_point.setter
    def reference_point(self, value: Point3D):
        self._reference_point = value

    @property
    def shift_vector(self) -> Vector3D:
        return self._shift_vector

    @shift_vector.setter
    def shift_vector(self, value):
        self._shift_vector = value

    # --------------- End of Getters and Setters ----------------------
    def build(self):
        #self.adjust_points()
        built_child_elements: List = []
        for child_element in self._child_elements:
            built_child_elements.extend(child_element.build())
        return built_child_elements

    def add_child_element(
        self,
        child_element: Any,
        child_local_point: Point3D,
        child_shift_vector: Vector3D,
    ) -> None:
        child_shift_vector = child_shift_vector + Vector3D(child_local_point).Reverse() 
        child_element._shift_vector = child_shift_vector
        child_element.reference_point = AllplanGeo.Move(self.reference_point, child_element._shift_vector)

        self._child_elements.add(child_element)

    def remove_child_element(self, child_element: Any):
        if child_element in self._child_elements:
            child_element.shift_vector = None
            self._child_elements.remove(child_element)
            return True
        raise Exception("Nothing to remove!")

    '''def adjust_points(self):
        self.reference_point = AllplanGeo.Move(self.reference_point, self.shift_vector)
        for child_element in self._child_elements:
            child_element.reference_point = self.reference_point'''

    @abc.abstractclassmethod
    def __str__(self):
        pass
