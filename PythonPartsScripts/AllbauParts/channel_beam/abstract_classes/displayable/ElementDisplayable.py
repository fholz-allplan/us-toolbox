import abc

from ..ElementInterface import ElementInterface
from NemAll_Python_Geometry import MakeSubtraction, Vector3D, Move, Polyhedron3D
from typing import List, Tuple, Any
# import NemAll_Python_Geometry as AllplanGeo
# from NemAll_Python_Geometry import Vector3D


class ElementDisplayable(ElementInterface, abc.ABC):

    def __init__(self):
        super().__init__()

    @abc.abstractmethod
    def create(self) -> List[Polyhedron3D]:
        pass

    @abc.abstractmethod
    def show(self) -> bool:
        pass

    def build(self):
        #self.adjust_points()
        elements_list: List[Tuple[ElementInterface, Polyhedron3D]] = list()
        if self.show():
            geometry_list: List[Polyhedron3D] = self.create()
            for i in range(len(geometry_list)):
                geometry_element = geometry_list[i]
                geometry_element = Move(
                    geometry_element, Vector3D(self.reference_point)
                )
                geometry_list[i] = geometry_element
                elements_list.append((self, geometry_element))
        else:
            geometry_list = []
        # self.object_geometry_list.extend(geometry_list)

        if self._child_elements:
            for element in self._child_elements:
                elements_list.extend(element.build())
        return elements_list
