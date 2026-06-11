# Initial development – Allbau Software GmbH, http://www.allplan-tools.de
import math

import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_BaseElements as AllplanBaseElements

from . import Holes


class Wall:
    """
    Class represents simple single layer wall object, defined with it's axis, thickness, and, height
    """
    def __init__(self, axis_line, thickness, height):
        """
        Constructor.
        :param axis_line:   NemAll_Python_Geometry.Polyline3D - wall axis. Z coordinate is wall bottom
        :param thickness:   float - wall thickness
        :param height:      float - wall height
        :return:
        """
        # Public:
        self.axis = axis_line
        self.thickness = thickness
        self.height = height

        # Private:
        self.__holes_list = []

    def get_geo(self):
        """
        Geometry creation method
        :return:    NemAll_Python_Geometry.BRep3D - wall geometry
        """
        # Псостроить пересечение body_geo со всеми объектами hole

        body_geo = self.__body_geo()
        # ---------- Check intersections ----------

        return body_geo

    def add_hole(self, hole_obj):
        """
        Method adds hole object to the holes list
        :param hole_obj:    Hole derived object - hole to add
        :return:
        """
        assert issubclass(hole_obj, Holes.Hole)
        if hole_obj.is_valid() and self.intersects(hole_obj.geometry_object):
            pass

    def intersects(self, geo):
        """
        Checks if given geo intersects wall body
        :param geo:     geometry object - object for intersection checking
        :return:        True if intersection exist
        """
        pass

    def __body_geo(self):
        """
        Build clear wall geometry without holes
        :return:    NemAll_Python_Geometry.BRep3D - wall body geometry
        """
        profile = self.__get_profile()
        err, brep = AllplanGeo.CreateSweptBRep3D([profile], self.axis, True, True, None, 0)

        if err == AllplanGeo.eOK:
            return brep
        raise ValueError('Brep3D creation failed')

    def __get_profile(self):
        assert isinstance(self.axis, AllplanGeo.Polyline3D)
        if self.axis.Count == 0:
            raise ValueError('Profile creation failed')
        profile = AllplanGeo.Polyline3D()

        # ---------- Get Orientation of first path segment ----------
        s_pnt = self.axis[0]
        e_pnt = self.axis[1]
        path_vec = AllplanGeo.Vector3D(s_pnt, e_pnt)/AllplanGeo.Vector3D(s_pnt, e_pnt).GetLength()

        # ---------- build profile at path's start point ----------
        profile += s_pnt
        profile += AllplanGeo.Line3D(s_pnt, path_vec*self.thickness).GetEndPoint()
        profile += AllplanGeo.Line3D(profile.GetEndPoint(), AllplanGeo.Vector3D(0, 0, 1)*self.height).GetEndPoint()
        profile += AllplanGeo.Line3D(profile.GetEndPoint(), path_vec*(-self.thickness)).GetEndPoint()
        profile += s_pnt

        # ---------- set profile orthogonal to path ----------
        trans_mat = AllplanGeo.Matrix3D()
        trans_mat.Rotation(AllplanGeo.Line3D(profile.GetStartPoint(), AllplanGeo.Vector3D(0, 0, 1000)),
                           AllplanGeo.Angle(-0.5*math.pi))
        profile = AllplanGeo.Transform(profile, trans_mat)

        return profile

    @staticmethod
    def set_common_property(placements, layer):
        com_prop = AllplanBaseElements.CommonProperties()
        com_prop.GetGlobalProperties()
        com_prop.Layer = layer

        for reinf in placements:
            reinf.SetCommonProperties(com_prop)
        # self.m_model_ele_list[-1].SetCommonProperties(com_prop)

        return placements
