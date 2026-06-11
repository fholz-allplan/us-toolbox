# Initial development – Allbau Software GmbH, http://www.allplan-tools.de
"""
Script for building bolts for stiffener plates and beams.
"""
import math

import NemAll_Python_Geometry as AllplanGeo


class Bolt:
    def __init__(self, diameter, location):
        self.geometry = None
        self.count_of_segments = 20
        self.diameter = diameter
        self.length = 500
        self.location = location
        self.create()

    def create(self):
        cylinder = AllplanGeo.Cylinder3D(
            self.diameter / 2.0,
            self.diameter / 2.0,
            AllplanGeo.Point3D(0, 0, self.length),
        )
        cylinder = AllplanGeo.Move(
            cylinder, AllplanGeo.Vector3D(0, 0, -self.length / 2.0)
        )
        cylinder = AllplanGeo.Rotate(
            cylinder,
            AllplanGeo.Axis3D(AllplanGeo.Point3D(0, 0, 0), AllplanGeo.Vector3D(1, 0, 0)),
            AllplanGeo.Angle(math.pi / 2),
        )
        err, self.geometry = AllplanGeo.CreatePolyhedron(cylinder, self.count_of_segments)
        self.geometry = AllplanGeo.Move(self.geometry, AllplanGeo.Vector3D(self.location))
        return self.geometry


class BoltBuilder:
    def __init__(self, connector_plate_bolt_data, beam_bolt_data):
        self.bolts = []

        self.left_bot_connector_plate_data = connector_plate_bolt_data[
            "left_bot_connector_plate_bolt_data"
        ]
        self.right_bot_connector_plate_data = connector_plate_bolt_data[
            "right_bot_connector_plate_bolt_data"
        ]
        self.left_top_channel_beam_bolt_data = connector_plate_bolt_data[
            "left_top_channel_beam_bolt_data"
        ]
        self.right_top_channel_beam_bolt_data = connector_plate_bolt_data[
            "right_top_channel_beam_bolt_data"
        ]

        self.bot_beam_data = beam_bolt_data["bot_beam_bolt_data"]

        self.left_angled_beam_data = beam_bolt_data["left_angled_beam_bolt_data"]

        self.right_angled_beam_data = beam_bolt_data["right_angled_beam_bolt_data"]

        self.create_bolts()

    def create_bolts(self):  # noqa C901
        bolts = []

        # Create Channel beam bolts
        if self.left_top_channel_beam_bolt_data:
            try:
                bolts.extend(
                    self.create_connector_plate_bolts(
                        self.left_top_channel_beam_bolt_data
                    )
                )
            except Exception as e:
                print("Error: cannot create bolts for left bottom plate\n" + str(e))
        if self.right_top_channel_beam_bolt_data:
            try:
                bolts.extend(
                    self.create_connector_plate_bolts(
                        self.right_top_channel_beam_bolt_data
                    )
                )
            except Exception as e:
                print("Error: cannot create bolts for right bottom plate\n" + str(e))

        # Create connector plate bolts
        if self.left_bot_connector_plate_data:
            try:
                bolts.extend(
                    self.create_connector_plate_bolts(self.left_bot_connector_plate_data)
                )
            except Exception as e:
                print("Error: cannot create bolts for left bottom plate\n" + str(e))
                raise Exception
        if self.right_bot_connector_plate_data:
            try:
                bolts.extend(
                    self.create_connector_plate_bolts(self.right_bot_connector_plate_data)
                )
            except Exception as e:
                print("Error: cannot create bolts for right bottom plate\n" + str(e))
                raise Exception

        # Create bottom beam bolts
        if self.bot_beam_data:
            try:
                bolts.extend(self.create_beam_bolts(self.bot_beam_data))
            except Exception as e:
                print("Error: cannot create bolts for bottom beam\n" + str(e))
                raise Exception

        # Create left lean beam bolts
        if self.left_angled_beam_data:
            try:
                bolts.extend(self.create_beam_bolts(self.left_angled_beam_data))
            except Exception as e:
                print("Error: cannot create bolts for left lean beam\n" + str(e))
                raise Exception

        # Create right lean beam bolts
        if self.right_angled_beam_data:
            try:
                bolts.extend(self.create_beam_bolts(self.right_angled_beam_data))
            except Exception as e:
                print("Error: cannot create bolts for right lean beam\n" + str(e))
                raise Exception

        self.bolts = bolts

    def create_connector_plate_bolts(self, data):
        bolts = []
        # dim points defining placement of bolts inside of plate(without edge offset).
        dim_pnt1 = data["dim_pnt1"]
        dim_pnt2 = data["dim_pnt2"]

        bolt_diameter = data["diameter"]
        bolt_num_x = data["number_x"]
        bolt_num_y = data["number_y"]
        bolt_edge_offset = data["edge_offset"]

        start_x = dim_pnt1.X + bolt_edge_offset
        end_x = dim_pnt2.X - bolt_edge_offset
        if end_x < start_x:
            raise Exception("X coordinates for plate bolts are incorrect")

        start_z = dim_pnt1.Z + bolt_edge_offset
        end_z = dim_pnt2.Z - bolt_edge_offset
        if end_z < start_z:
            raise Exception("Z coordinates for plate bolts are incorrect")

        for x_coord in self.get_placements_coords_by_number(start_x, end_x, bolt_num_x):
            for z_coord in self.get_placements_coords_by_number(
                start_z, end_z, bolt_num_y
            ):
                bolts.append(
                    Bolt(bolt_diameter, AllplanGeo.Point3D(x_coord, dim_pnt1.Y, z_coord))
                )

        return bolts

    def get_placements_coords_by_number(self, from_coord, to_coord, number):
        coords = []

        if number == 1:
            coords.append(from_coord + (to_coord - from_coord) / 2)
        else:
            step = (to_coord - from_coord) / (number - 1)
            for i in range(number):
                coords.append(from_coord + step * i)

        return coords

    def create_beam_bolts(self, data, start_bolts=True, end_bolts=True):
        bolts = []
        beam_start_pnt = data["beam_start_pnt"]
        beam_start_entry_length = data["beam_start_entry_length"]
        beam_end_pnt = data["beam_end_pnt"]
        beam_end_entry_length = data["beam_end_entry_length"]

        if start_bolts:
            start_bolt_diameter = data["diameter1"]
            start_bolt_number = data["number1"]
            start_bolt_start_distance = data["start_distance1"]
            start_bolt_end_distance = data["end_distance1"]

            start_pnt = AllplanGeo.Point3D(beam_start_pnt)
            move_vec = AllplanGeo.Vector3D(beam_start_pnt, beam_end_pnt)
            move_vec.Normalize(start_bolt_start_distance)
            start_pnt = start_pnt + move_vec

            end_pnt = AllplanGeo.Point3D(beam_start_pnt)
            move_vec.Normalize(beam_start_entry_length - start_bolt_end_distance)
            end_pnt = end_pnt + move_vec

            for pnt in self.get_placements_pnts_by_number_from_to_pnt(
                start_pnt, end_pnt, start_bolt_number
            ):
                bolts.append(Bolt(start_bolt_diameter, pnt))

        if end_bolts:
            end_bolt_diameter = data["diameter2"]
            end_bolt_number = data["number2"]
            end_bolt_start_distance = data["start_distance2"]
            end_bolt_end_distance = data["end_distance2"]

            start_pnt = AllplanGeo.Point3D(beam_end_pnt)
            move_vec = AllplanGeo.Vector3D(beam_end_pnt, beam_start_pnt)
            move_vec.Normalize(end_bolt_start_distance)
            start_pnt = start_pnt + move_vec

            end_pnt = AllplanGeo.Point3D(beam_end_pnt)
            move_vec.Normalize(beam_end_entry_length - end_bolt_end_distance)
            end_pnt = end_pnt + move_vec

            for pnt in self.get_placements_pnts_by_number_from_to_pnt(
                start_pnt, end_pnt, end_bolt_number
            ):
                bolts.append(Bolt(end_bolt_diameter, pnt))

        return bolts

    def get_placements_pnts_by_number_from_to_pnt(self, from_pnt, to_pnt, number):
        pnts = []
        dist_vec = AllplanGeo.Vector3D(from_pnt, to_pnt)

        move_vec = AllplanGeo.Vector3D(dist_vec)
        if number == 1:
            move_vec.Normalize(dist_vec.GetLength() / 2)
            pnts.append(from_pnt + move_vec)
        else:
            move_vec.Normalize(dist_vec.GetLength() / (number - 1))
            for i in range(number):
                pnts.append(from_pnt + move_vec * i)

        return pnts

    def get_subtraction_geo_list(self):
        return [bolt.geometry for bolt in self.bolts]
