from NemAll_Python_Geometry import Path3D, FilletCalculus3D, Polygonize, PolygonalArea3D, ExtrudedAreaSolid3D, Vector3D, \
    CreatePolyhedron, Angle, Matrix3D, Transform, Move, Line3D, Point3D
from ...abstract_classes.RightSided import RightSided
from ...abstract_classes.displayable.ElementCreatable import ElementCreatable
from ..bolt.StudsBatch import StudsBatch
from typing import Any

import math
import abc
import GeometryValidate as GeometryValidate
import csv
import json
import os
import sys
import tkinter as tk
from tkinter import (
    Button,
    E,
    Frame,
    IntVar,
    Label,
    N,
    Radiobutton,
    S,
    Text,
    W,
    messagebox,
    ttk,
)


class Beam(ElementCreatable, abc.ABC):

    # start_point = None
    # end_point = None

    def __init__(self, start_length, start_height, end_length, end_height, is_rounded):
        super().__init__()
        self._start_length = start_length
        self._start_height = start_height
        self._end_length = end_length
        self._end_height = end_height
        self._is_rounded = is_rounded
        self._length = None
        self._rot_angle_x = None
        self._start_point: Point3D = None
        self._end_point: Point3D = None

    # --------------- Getters And Setters--------------------------
    @property
    def start_length(self):
        return self._start_length

    @property
    def start_height(self):
        return self._start_height

    @property
    def end_length(self):
        return self._end_length

    @property
    def end_height(self):
        return self._end_height

    @property
    def start_point(self):
        return self._start_point

    @property
    def end_point(self):
        return self._end_point

    @start_point.setter
    def start_point(self, value):
        self._start_point = value

    @end_point.setter
    def end_point(self, value):
        self._end_point = value

    @property
    def length(self):
        return self._length

    @property
    def rot_angle_x(self):
        return self._rot_angle_x

    # --------------- End Getters And Setters-----------------------

    @abc.abstractmethod
    def create_polygon(self):
        pass

    def add_child_element(
        self,
        child_element: Any,
        child_local_point: Point3D,
        child_shift_vector: Vector3D,
    ) -> None:

        # if isinstance(child_element, StudsBatch):
        child_element.beam_length = Vector3D(self._start_point, self._end_point).GetLength()

        super().add_child_element(child_element, child_local_point, child_shift_vector)

    def create(self):
        polygon = self.create_polygon()
        self._length = Vector3D(self._start_point, self._end_point).GetLength()
        # Beam.start_point = self._start_point
        # Beam.end_point = self._end_point
        self._rot_angle_x = math.atan(math.fabs(self.start_point.Z - self.end_point.Z) \
                                      / math.fabs(self.start_point.X - self.end_point.X))
        # ROTATE BEAM TO DEFAULT POSITION
        # rotate beam to place its length along axis X
        polygon1 = self.rotate_element(
            polygon, Line3D(0, 0, 0, 0, 1, 0), self._get_degree_angle(90)
        )
        # rotate beam to place its profile in proper position
        polygon2 = self.rotate_element(
            polygon1, Line3D(0, 0, 0, 1, 0, 0), self._get_degree_angle(-90)
        )
        # ! Hard coded direction sign
        direction_sign = 1
        polygon3 = Move(polygon2, Vector3D(self._length, 0, 0))
        err, geometry = CreatePolyhedron(polygon2, polygon3)
        geometry1 = self._transform_element(
            geometry,
            Line3D(0, 0, 0, 0, 1, 0),
            self._get_degree_angle(-self._rot_angle_x * direction_sign),
            Vector3D(0, 0, 0),
        )
        return [geometry1]

    def _extrude(self, sect_poly):
        area = PolygonalArea3D()
        # area += self.sect_poly
        area += sect_poly

        solid = ExtrudedAreaSolid3D()
        solid.SetDirection(Vector3D(0, 0, self._length))
        solid.SetExtrudedArea(area)

        err, element3d = CreatePolyhedron(solid)
        if GeometryValidate.polyhedron(err):
            return element3d
        pass

    def _round_lines_by_radius(self, line1, line2, radius, number_of_segments=22):
        _, line1, line2, fillet = FilletCalculus3D.Calculate(line1, line2, radius)
        path = Path3D()
        path += fillet
        polyline = Polygonize(path, number_of_segments)
        return polyline

    def _get_degree_angle(self, deg):
        # set degrees as unit (radians are default)
        rot_angle = Angle()
        rot_angle.SetDeg(deg)
        return rot_angle

    def _transform_element(self, polyhedron, rot_vector, rot_angle, move_coords):
        rotated_element = self.rotate_element(polyhedron, rot_vector, rot_angle)
        moved_element = self._place_element(rotated_element, move_coords)
        return moved_element

    def rotate_element(self, polyhedron, rot_vector, rot_angle):
        transform_profile = Matrix3D()
        transform_profile.Rotation(rot_vector, rot_angle)
        return Transform(polyhedron, transform_profile)

    def _place_element(self, polyhedron, coords):
        return Move(polyhedron, coords)
