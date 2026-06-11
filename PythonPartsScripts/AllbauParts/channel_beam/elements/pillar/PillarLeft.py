# import NemAll_Python_Geometry as AllplanGeo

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

    def __str__(self):
        return "Pillar left"
