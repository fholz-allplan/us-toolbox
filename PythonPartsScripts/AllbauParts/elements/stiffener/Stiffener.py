import abc

import NemAll_Python_Geometry as AllplanGeo

from ...abstract_classes.CreatableElement import CreatableElement


class Stiffener(CreatableElement, abc.ABC):

    # Filled with left stiffner settings if pillars are symmetric
    data_left = {}

    def __init__(
        self, height, width, thickness, slope_data, pillar_web_thickness, outer
    ):
        super().__init__()
        self._height = height
        self._width = width
        self._thickness = thickness
        self._slope_data = dict((key, value) for key, value in slope_data.items())
        self._pillar_web_thickness = pillar_web_thickness
        self._outer = outer
        self.set_up_local_point()

    # ------------------- Getters --------------------------

    @property
    def height(self):
        return self._height

    @property
    def width(self):
        return self._width

    @property
    def thickness(self):
        return self._thickness

    @property
    def slope_data(self):
        return self._slope_data

    # ------------------- End Getters ----------------------

    def create(self):
        start_polygon = AllplanGeo.Polygon3D()
        start_polygon += AllplanGeo.Point3D(0, 0, self._slope_data["inner_height"])
        start_polygon += AllplanGeo.Point3D(
            0, 0, self._height - self._slope_data["inner_height"]
        )
        start_polygon += AllplanGeo.Point3D(
            self._slope_data["inner_width"], 0, self._height
        )
        start_polygon += AllplanGeo.Point3D(
            self._width - self._slope_data["top_outer_width"], 0, self._height
        )
        start_polygon += AllplanGeo.Point3D(
            self._width, 0, self._height - self._slope_data["top_outer_height"]
        )
        start_polygon += AllplanGeo.Point3D(
            self._width, 0, self._slope_data["bot_outer_height"]
        )
        start_polygon += AllplanGeo.Point3D(
            self._width - self._slope_data["bot_outer_width"], 0, 0
        )
        start_polygon += AllplanGeo.Point3D(self._slope_data["inner_width"], 0, 0)
        start_polygon += AllplanGeo.Point3D(0, 0, self._slope_data["inner_height"])

        end_polygon = AllplanGeo.Move(
            start_polygon, AllplanGeo.Vector3D(0, self._thickness, 0)
        )

        err, geometry = AllplanGeo.CreatePolyhedron(start_polygon, end_polygon)
        return [geometry]
