import abc

from NemAll_Python_Geometry import Point3D, Vector3D
import NemAll_Python_Geometry as AllplanGeo

from .ElementInterface import ElementInterface


class ElementCreatable(ElementInterface, abc.ABC):
    @abc.abstractmethod
    def create(self):
        pass

    @abc.abstractmethod
    def show(self) -> bool:
        pass

    def build(self):
        if(self.show()):
            elements_list = self.create()
            for i in range(len(elements_list)):
                element = elements_list[i]
                element = AllplanGeo.Move(element, Vector3D(self.reference_point))
                elements_list[i] = element
        else:
            elements_list = []

        if self._child_elements:
            for element in self._child_elements:
                elements_list.extend(element.build())

        return elements_list
