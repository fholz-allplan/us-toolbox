# Initial development – Allbau Software GmbH, http://www.allplan-tools.de
from enum import Enum


class eViewRepresentation(Enum):
    """Associative View filters enumeration"""
    eAll = 0
    eOpalZD = 1
    eOpalReinf = 2
    eOpal = 3


class ePartConnectionType(Enum):  # Types of connections between manhole parts
    """Walls joint types enumeration"""
    INT = 1   # upper joint tooth is on internal side of the wall
    EXT = 2   # upper joint tooth is on external side of the wall
    SYM = 3   # upper joint tooth is in the middle of the wall
