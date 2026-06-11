# Initial development – Allbau Software GmbH, http://www.allplan-tools.de
"""
Script for building bolts for stiffener plates and beams.
"""
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_Geometry as AllplanGeo


class Stud:
    def __init__(
        self, body_diameter, head_diameter, head_height, length, rotation, location
    ):
        self.geometry = None
        self.count_of_segments = 20
        self.body_diameter = body_diameter
        self.head_diameter = head_diameter
        self.head_height = head_height
        self.length = length
        self.rotation = rotation
        self.location = location
        self.create()

    def create(self):
        body_cylinder = AllplanGeo.Cylinder3D(
            self.body_diameter / 2.0,
            self.body_diameter / 2.0,
            AllplanGeo.Point3D(0, 0, self.length),
        )
        head_cylinder = AllplanGeo.Cylinder3D(
            self.head_diameter / 2.0,
            self.head_diameter / 2.0,
            AllplanGeo.Point3D(0, 0, self.head_height),
        )
        head_cylinder = AllplanGeo.Move(
            head_cylinder, AllplanGeo.Vector3D(0, 0, self.length - self.head_height)
        )
        err, self.body_cylinder_geometry = AllplanGeo.CreatePolyhedron(
            body_cylinder, self.count_of_segments
        )
        err, self.head_cylinder_geometry = AllplanGeo.CreatePolyhedron(
            head_cylinder, self.count_of_segments
        )
        err, self.geometry = AllplanGeo.MakeUnion(
            self.body_cylinder_geometry, self.head_cylinder_geometry
        )
        self.geometry = AllplanGeo.Rotate(
            self.geometry,
            AllplanGeo.Axis3D(AllplanGeo.Point3D(0, 0, 0), AllplanGeo.Vector3D(0, 1, 0)),
            self.rotation,
        )
        self.geometry = AllplanGeo.Move(self.geometry, AllplanGeo.Vector3D(self.location))
        return self.geometry


class StudBuilder:
    def __init__(self, studs_data):
        self.studs = []

        self.studs_data = studs_data

        self.create_studs()

    def create_studs(self):  # noqa C901
        studs = []

        if self.studs_data:
            try:
                studs.extend(self.create_beam_studs(self.studs_data))
            except Exception as e:
                print("Error: cannot create bolts for left bottom plate\n" + str(e))
                raise Exception
        self.studs = studs

    def create_beam_studs(self, data):
        studs = []
        placement_start_pnt = data["placement_start_pnt"]
        placement_end_pnt = data["placement_end_pnt"]
        placement_start_distance = data["placement_start_distance"]
        placement_end_distance = data["placement_end_distance"]
        placement_rotation = data["placement_rotation"]

        studs_number = data["number"]

        body_diameter = data["body_diameter"]
        head_diameter = data["head_diameter"]
        head_height = data["head_height"]
        length = data["length"]

        start_pnt = AllplanGeo.Point3D(placement_start_pnt)
        move_vec = AllplanGeo.Vector3D(placement_start_pnt, placement_end_pnt)
        move_vec.Normalize(placement_start_distance)
        start_pnt = start_pnt + move_vec

        end_pnt = AllplanGeo.Point3D(placement_end_pnt)
        move_vec = AllplanGeo.Vector3D(placement_end_pnt, placement_start_pnt)
        move_vec.Normalize(placement_end_distance)
        end_pnt = end_pnt + move_vec

        for pnt in self.get_placements_pnts_by_number_from_to_pnt(
            start_pnt, end_pnt, studs_number
        ):
            studs.append(
                Stud(
                    body_diameter,
                    head_diameter,
                    head_height,
                    length,
                    placement_rotation,
                    pnt,
                )
            )

        return studs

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

    def get_geo_list(self):
        return [stud.geometry for stud in self.studs]

    def create_3d_model_elements(self, com_prop):
        return [
            AllplanBasisElements.ModelElement3D(com_prop, geo)
            for geo in self.get_geo_list()
        ]
