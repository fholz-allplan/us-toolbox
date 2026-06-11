import abc

import NemAll_Python_Geometry as AllplanGeo

from ...abstract_classes.displayable.ElementCreatable import ElementCreatable


class Connector(ElementCreatable, abc.ABC):

    # Filled with left connector settings if connectors are symmetric
    data_left = {}

    def __init__(self, height, width, thickness, is_shown):
        super().__init__()
        self._width = width
        self._height = height
        self._thickness = thickness
        self._is_shown = is_shown

    # ------------------- Getters --------------------------

    @property
    def width(self):
        return self._width

    @property
    def height(self):
        return self._height

    @property
    def thickness(self):
        return self._thickness

    # ------------------- End Getters ----------------------
    def show(self):
        return self._is_shown

    def create(self):
        start_polygon = AllplanGeo.Polygon3D()
        start_polygon += AllplanGeo.Point3D(0, 0, 0)
        start_polygon += AllplanGeo.Point3D(0, 0, self._height)
        start_polygon += AllplanGeo.Point3D(self._width, 0, self._height)
        start_polygon += AllplanGeo.Point3D(self._width, 0, 0)
        start_polygon += AllplanGeo.Point3D(0, 0, 0)

        end_polygon = AllplanGeo.Move(
            start_polygon, AllplanGeo.Vector3D(0, self._thickness, 0)
        )

        err, geometry = AllplanGeo.CreatePolyhedron(start_polygon, end_polygon)
        return [geometry]
