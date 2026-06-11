import abc

import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_Geometry as AllplanGeo


class ElementInterface(abc.ABC):
    def __init__(self):
        self._com_prop = AllplanBaseElements.CommonProperties()
        self._com_prop.GetGlobalProperties()
        self._elements = []
        self._local_point = None
        self._reference_point = None
        self._reference_point_not_updated_error = Exception(
            self.__str__()
            + " class reference point has not been updated!\n "
            + "Continue after update!"
        )

    # --------------- Getters and Setters ----------------------

    @property
    def com_prop(self):
        """Get standart common properties"""
        return self._com_prop

    @com_prop.setter
    def com_prop(self, value):
        """Set standart common properties"""
        self._com_prop = value

    @property
    def reference_point(self):
        return self._reference_point

    @reference_point.setter
    def reference_point(self, value):
        self._reference_point = value

    @property
    def local_point(self):
        return self._local_point

    # --------------- End of Getters and Setters ----------------------

    def update_reference_point(self, local_point):
        self._reference_point = AllplanGeo.Move(
            self._reference_point, AllplanGeo.Vector3D(local_point).Reverse()
        )
        self._reference_point_not_updated_error = None

    def add_internal_element(self, element):
        self._elements.append(element)

    def build(self):
        elements_list = []
        if self._reference_point_not_updated_error:
            raise self._reference_point_not_updated_error
        if not self._elements:
            return []
        else:
            for element in self._elements:
                elements_list.extend(element.build())
            return elements_list

    @abc.abstractmethod
    def set_up_local_point(self):
        pass

    @abc.abstractclassmethod
    def __str__(self):
        pass
