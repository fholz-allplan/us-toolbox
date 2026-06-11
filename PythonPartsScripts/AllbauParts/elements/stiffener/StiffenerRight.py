import NemAll_Python_Geometry as AllplanGeo

from ...abstract_classes.RightSided import RightSided
from .Stiffener import Stiffener


class StiffenerRight(Stiffener, RightSided):
    def __init__(
        self,
        height,
        width,
        thickness,
        slope_data,
        pillar_web_thickness,
        outer,
        symmetric,
    ):
        if symmetric:
            if not Stiffener.data_left:
                raise Exception("Dictionary Stiffener.data_left is empty!")
            Stiffener.__init__(
                self,
                Stiffener.data_left["height"],
                Stiffener.data_left["width"],
                Stiffener.data_left["thickness"],
                Stiffener.data_left["slope_data"],
                Stiffener.data_left["pillar_web_thickness"],
                Stiffener.data_left["outer"],
            )
        else:
            Stiffener.__init__(
                self, height, width, thickness, slope_data, pillar_web_thickness, outer
            )
        RightSided.__init__(self, symmetric)

    def set_up_local_point(self):
        self._local_point = AllplanGeo.Point3D(0, 0, 0)

    def create(self):
        main_stiffener_geometry = super().create()[0]
        if self._outer:
            outer_stiffener_geometry = super().create()[0]
            outer_stiffener_geometry = AllplanGeo.Move(
                outer_stiffener_geometry,
                AllplanGeo.Vector3D(self._pillar_web_thickness + self.width, 0, 0),
            )
            return [main_stiffener_geometry, outer_stiffener_geometry]
        return [main_stiffener_geometry]

        return self._symmetric

    def __str__(self):
        return "Stiffener right"
