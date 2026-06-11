import abc

import NemAll_Python_Geometry as AllplanGeo
from NemAll_Python_Geometry import MakeUnion, Vector3D

# from .ElementInterface import ElementInterface
from .ElementDisplayable import ElementDisplayable


class ElementCreatable(ElementDisplayable, abc.ABC):
    
    def __init__(self):
        super().__init__()