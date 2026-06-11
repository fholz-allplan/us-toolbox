import abc

import NemAll_Python_Geometry as AllplanGeo

from .ElementInterface import ElementInterface


class CreatableElement(ElementInterface, abc.ABC):
    @abc.abstractmethod
    def create(self):
        pass

    def build(self):
        elements_list = self.create()
        elements_list = [
            AllplanGeo.Move(element, AllplanGeo.Vector3D(self.reference_point))
            for element in elements_list
        ]

        if self._elements:
            for element in self._elements:
                elements_list.extend(element.build())

        return elements_list
