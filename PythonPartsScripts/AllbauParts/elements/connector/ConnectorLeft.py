import NemAll_Python_Geometry as AllplanGeo

from .Connector import Connector


class ConnectorLeft(Connector):
    def __init__(self, height, width, thickness):
        super().__init__(height, width, thickness)
        Connector.data_left["height"] = height
        Connector.data_left["width"] = width
        Connector.data_left["thickness"] = thickness

    def set_up_local_point(self):
        self._local_point = AllplanGeo.Point3D(0, 0, 0)

    def __str__(self):
        return "Connector left"
