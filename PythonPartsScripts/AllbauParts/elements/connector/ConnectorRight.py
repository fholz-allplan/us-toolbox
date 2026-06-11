import NemAll_Python_Geometry as AllplanGeo

from ...abstract_classes.RightSided import RightSided
from .Connector import Connector


class ConnectorRight(Connector, RightSided):
    def __init__(self, height, width, thickness, symmetric):
        if symmetric:
            if not Connector.data_left:
                raise Exception("Dictionary Connector.data_left is empty!")
            Connector.__init__(
                self,
                Connector.data_left["height"],
                Connector.data_left["width"],
                Connector.data_left["thickness"],
            )
        else:
            Connector.__init__(self, height, width, thickness)
        RightSided.__init__(self, symmetric)

    def set_up_local_point(self):
        self._local_point = AllplanGeo.Point3D(self._width, 0, 0)

    def __str__(self):
        return "Connector right"
