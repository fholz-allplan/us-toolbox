import abc

import NemAll_Python_Geometry as AllplanGeo
from NemAll_Python_Geometry import MakeSubtraction, Vector3D

# from .ElementInterface import ElementInterface
from .ElementDisplayable import ElementDisplayable


class ElementRemovable(ElementDisplayable, abc.ABC):
    
    def __init__(self):
        super().__init__()