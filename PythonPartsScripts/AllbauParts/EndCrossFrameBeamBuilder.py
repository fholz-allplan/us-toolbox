import math

import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_Geometry as AllplanGeo

from .CrossFrameSections import StructuralSteelAngle, StructuralSteelChannel


class ConnectorBeam:
    def __init__(
        self,
        data,
        direction_vector,
        direction_sign,
        multiplier,
        is_rounded,
        detail_type=0,
        tilt_angle=0,
    ):
        # if imperial values multiplier = 25.4
        # if metric = 1
        self.multiplier = multiplier

        self.geometry = None
        self.direction_vector = direction_vector
        self.direction_sign = direction_sign
        self.tilt_angle = tilt_angle
        self.create(data, is_rounded, detail_type)

    def get_geometry(self):
        return self.geometry

    def set_geometry(self, geometry):
        self.geometry = geometry

    def create_3D_model_element(self, com_prop, insert_point):
        self.set_geometry(
            AllplanGeo.Move(self.geometry, AllplanGeo.Vector3D(insert_point))
        )
        return AllplanBasisElements.ModelElement3D(com_prop, self.geometry)

    def create(self, data, is_rounded, detail_type=0):
        """
        Manage 3d element creation, placement and rotation

        detail type:
            0: L-shaped
            1: C-shaped
        """
        length = AllplanGeo.Vector3D.GetLength(self.direction_vector)
        rot_angle_x = self.tilt_angle or math.degrees(
            math.acos(self.direction_vector.X / length)
        )

        data["length"] = length
        if detail_type == 1:
            # for channel beam extend beam length to cut edges then
            tg_a = math.tan(math.radians(rot_angle_x))
            data["length"] = length + data["d"] * data["multiplier"] * tg_a

            section = StructuralSteelChannel(data, self.multiplier, True)
        elif detail_type == 0:
            section = StructuralSteelAngle(data, self.multiplier, True)
        else:
            raise Exception
        element_3d = section.create_poly(is_rounded)
        # ROTATE BEAM TO DEFAULT POSITION
        # rotate beam to place its length along axis X
        polyhedron1 = self.__rotate_element(
            element_3d, AllplanGeo.Line3D(0, 0, 0, 0, 1, 0), self.__get_degree_angle(90)
        )
        # rotate beam to place its profile in proper position
        polyhedron2 = self.__rotate_element(
            polyhedron1, AllplanGeo.Line3D(0, 0, 0, 1, 0, 0), self.__get_degree_angle(-90)
        )

        self.set_geometry(
            self.__transform_element(
                polyhedron2,
                AllplanGeo.Line3D(0, 0, 0, 0, 1, 0),
                self.__get_degree_angle(-rot_angle_x * self.direction_sign),
                AllplanGeo.Vector3D(0, 0, 0),
            )
        )

        return self.get_geometry()

    def __get_degree_angle(self, deg):
        # set degrees as unit (radians are default)
        rot_angle = AllplanGeo.Angle()
        rot_angle.SetDeg(deg)
        return rot_angle

    def __transform_element(self, polyhedron, rot_vector, rot_angle, move_coords):
        rotated_element = self.__rotate_element(polyhedron, rot_vector, rot_angle)
        moved_element = self.__place_element(rotated_element, move_coords)
        return moved_element

    def __rotate_element(self, polyhedron, rot_vector, rot_angle):
        transform_profile = AllplanGeo.Matrix3D()
        transform_profile.Rotation(rot_vector, rot_angle)
        return AllplanGeo.Transform(polyhedron, transform_profile)

    def __place_element(self, polyhedron, coords):
        return AllplanGeo.Move(polyhedron, coords)
