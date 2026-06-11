import NemAll_Python_Geometry as AllplanGeo

from .Stiffener import Stiffener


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

    def set_up_local_point(self):
        self._local_point = AllplanGeo.Point3D(0, 0, 0)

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

    def __str__(self):
        return "Stiffener left"
