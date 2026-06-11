import NemAll_Python_Geometry as AllplanGeo

from .Pillar import Pillar


class PillarLeft(Pillar):
    def __init__(
        self,
        height,
        flange_thickness,
        web_thickness,
        offset_flange,
        offset_web,
        stiffener_width,
    ):
        super().__init__(
            height,
            flange_thickness,
            web_thickness,
            offset_flange,
            offset_web,
            stiffener_width,
        )
        Pillar.data_left["height"] = height
        Pillar.data_left["flange_thickness"] = flange_thickness
        Pillar.data_left["web_thickness"] = web_thickness
        Pillar.data_left["offset_flange"] = offset_flange
        Pillar.data_left["offset_web"] = offset_web
        Pillar.data_left["stiffener_width"] = stiffener_width

    def set_up_local_point(self):
        if not self._stiffener_width:
            raise Exception("Set Stiffener width to enter local point!")
        self._local_point = AllplanGeo.Point3D(0, 0, 0)

    def __str__(self):
        return "Pillar left"
