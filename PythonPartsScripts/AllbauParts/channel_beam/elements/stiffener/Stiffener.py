import abc

import NemAll_Python_Geometry as AllplanGeo
from NemAll_Python_Geometry import Point3D, Vector3D, Move

from ...abstract_classes.displayable.ElementCreatable import ElementCreatable
from ..beam.Beam import Beam
from ..beam.HBeam import HBeam
from ..beam.CBeam import CBeam
from ..connector.Connector import Connector
from ..connector.ConnectorLeft import ConnectorLeft
from ..connector.ConnectorRight import ConnectorRight
from typing import Any

class Stiffener(ElementCreatable, abc.ABC):

    # Filled with left stiffner settings if pillars are symmetric
    data_left = {}
    width_left: float = 0
    width_right: float = 0
    _child_cbeam = None
    _child_connector_left = None
    _child_connector_right = None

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
        self.set_width()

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
    @abc.abstractclassmethod
    def set_width(self):
        pass

    def show(self):
        return True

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
