import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_BasisElements as AllplanBasisElements
from .CrossFrameSections import StructuralSteelAngle

import math


class ConnectorBeam:

    def __init__(self, data, direction_vector, direction_sign, multiplier, is_rounded):
        # if imperial values multiplier = 25.4
        # if metric = 1
        self.multiplier = multiplier

        self.geometry = None
        self.direction_vector = direction_vector
        self.direction_sign = direction_sign
        self.create(data, is_rounded)

    def create_3D_model_element(self, com_prop, insert_point):
        self.geometry = AllplanGeo.Move(self.geometry, AllplanGeo.Vector3D(insert_point))
        return AllplanBasisElements.ModelElement3D(com_prop, self.geometry)

    def create(self, data, is_rounded):
        """
        Manage 3d element creation, placement and rotation
        """
        length = AllplanGeo.Vector3D.GetLength(self.direction_vector)
        rot_angle_x = math.degrees(math.acos(self.direction_vector.X / length))

        # print("\nrot_angle_X: ", rot_angle_x)
        # print("self.direction_vector: ", self.direction_vector)

        data["length"] = length
        section = StructuralSteelAngle(data, self.multiplier, True)

        element_3d = section.create_poly(is_rounded)
        # ROTATE BEAM TO DEFAULT POSITION
        # rotate beam to place its length along axis X
        polyhedron1 = self.__rotate_element(element_3d, AllplanGeo.Line3D(0, 0, 0, 0, 1, 0),
                                            self.__get_degree_angle(90))
        # rotate beam to place its profile in proper position
        polyhedron2 = self.__rotate_element(polyhedron1, AllplanGeo.Line3D(0, 0, 0, 1, 0, 0),
                                            self.__get_degree_angle(-90))

        self.geometry = self.__transform_element(polyhedron2,
                                                 AllplanGeo.Line3D(0, 0, 0, 0, 1, 0),
                                                 self.__get_degree_angle(-rot_angle_x * self.direction_sign),
                                                 AllplanGeo.Vector3D(0, 0, 0))

        return self.geometry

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
