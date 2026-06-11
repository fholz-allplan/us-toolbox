import abc
import math

import NemAll_Python_Geometry as AllplanGeo

from ...abstract_classes.displayable.ElementRemovable import ElementRemovable


class BoltBatch(ElementRemovable, abc.ABC):
    # Filled with left bolt batch settings if they are symmetric
    data_left = {}

    def __init__(
        self,
        diameter,
        bolts_number_x,
        bolts_number_z,
        edge_distance,
        placement_width,
        placement_height,
        is_shown,
    ):
        super().__init__()
        self._diameter = diameter
        self._bolts_number_x = bolts_number_x
        self._bolts_number_z = bolts_number_z
        self._edge_distance = edge_distance
        self._count_of_segments = 20
        self._length = 500
        self._placement_width = placement_width
        self._placement_height = placement_height
        self._is_shown = is_shown

    def show(self):
        return self._is_shown

    def __create_bolt_geometry(self, location):
        cylinder = AllplanGeo.Cylinder3D(
            self._diameter / 2.0,
            self._diameter / 2.0,
            AllplanGeo.Point3D(0, 0, self._length),
        )
        cylinder = AllplanGeo.Move(
            cylinder, AllplanGeo.Vector3D(0, 0, -self._length / 2.0)
        )
        cylinder = AllplanGeo.Rotate(
            cylinder,
            AllplanGeo.Axis3D(
                AllplanGeo.Point3D(0, 0, 0), AllplanGeo.Vector3D(1, 0, 0)
            ),
            AllplanGeo.Angle(math.pi / 2),
        )
        geometry = AllplanGeo.Move(cylinder, AllplanGeo.Vector3D(location))
        err, geometry = AllplanGeo.CreatePolyhedron(geometry, self._count_of_segments)
        return geometry

    def __float_range(self, start, stop, step):
        # generator for float range
        while start <= stop:
            yield float(start)
            start += step

    def create(self):
        bolt_batch = []

        if self._bolts_number_x > 1:
            step_x = (self._placement_width - 2 * self._edge_distance) / (
                self._bolts_number_x - 1
            )
            x_range = list(
                self.__float_range(
                    self._edge_distance,
                    self._placement_width - self._edge_distance,
                    step_x,
                )
            )
        else:
            x_range = [self._placement_width / 2]

        if self._bolts_number_z > 1:
            step_z = (self._placement_height - 2 * self._edge_distance) / (
                self._bolts_number_z - 1
            )
            z_range = list(
                self.__float_range(
                    self._edge_distance,
                    self._placement_height,
                    step_z,
                )
            )
        else:
            z_range = [self._placement_height / 2]

        print("self._placement_height: ", self._placement_height)

        for i in z_range:
            for j in x_range:
                bolt = self.__create_bolt_geometry(AllplanGeo.Point3D(j, 0, i))
                bolt_batch.append(bolt)
                print(">>bolt: ", j, i)
        print()

        return bolt_batch
