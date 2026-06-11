import abc

import NemAll_Python_Geometry as AllplanGeo


class RightSided(abc.ABC):

    __shift_vector = None
    __symmetric = False

    @staticmethod
    def set_shift_vector(spacing, offset):
        RightSided.__shift_vector = AllplanGeo.Vector3D(spacing, 0, offset)

    @staticmethod
    def get_static_shift_vector():
        if RightSided.__symmetric:
            symmetric_shift_vector = AllplanGeo.Vector3D(RightSided.__shift_vector)
            symmetric_shift_vector.Z = 0
            return symmetric_shift_vector
        return RightSided.__shift_vector

    @staticmethod
    def set_symmetric(symmetric):
        RightSided.__symmetric = symmetric

    def __init__(self, symmetric):
        self._symmetric = symmetric

    def get_shift_vector(self):
        if not RightSided.__shift_vector:
            raise Exception("No shift vector instatiated")
        if not self._symmetric:
            return RightSided.__shift_vector
        else:
            symmetric_shift_vector = AllplanGeo.Vector3D(RightSided.__shift_vector)
            symmetric_shift_vector.Z = 0
            return symmetric_shift_vector
