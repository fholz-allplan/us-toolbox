import NemAll_Python_Geometry as AllplanGeo

from ...abstract_classes.RightSided import RightSided
from .Pillar import Pillar


class PillarRight(Pillar, RightSided):
    def __init__(
        self,
        height,
        flange_thickness,
        web_thickness,
        offset_flange,
        offset_web,
        stiffener_width,
        symmetric,
    ):
        if symmetric:
            if not Pillar.data_left:
                raise Exception("Dictionary Pillar.data_left is empty!")
            Pillar.__init__(
                self,
                Pillar.data_left["height"],
                Pillar.data_left["flange_thickness"],
                Pillar.data_left["web_thickness"],
                Pillar.data_left["offset_flange"],
                Pillar.data_left["offset_web"],
                Pillar.data_left["stiffener_width"],
            )
        else:
            Pillar.__init__(
                self,
                height,
                flange_thickness,
                web_thickness,
                offset_flange,
                offset_web,
                stiffener_width,
            )
        RightSided.__init__(self, symmetric)

    def set_up_local_point(self):
        if not self._stiffener_width:
            raise Exception("Set Stiffener width to enter local point!")
        self._local_point = AllplanGeo.Point3D(0, 0, 0)

    def __str__(self):
        return "Pillar right"
