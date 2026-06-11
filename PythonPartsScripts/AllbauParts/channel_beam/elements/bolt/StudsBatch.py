import NemAll_Python_Geometry as AllplanGeo

from ...abstract_classes.displayable.ElementCreatable import ElementCreatable


class StudsBatch(ElementCreatable):
    # Filled with left bolt batch settings if they are symmetric
    # data_left = {}

    def __init__(
        self,
        length,
        body_diameter,
        head_diameter,
        head_height,
        studs_number,
        start_offset,
        end_offset,
    ):
        super().__init__()
        self._count_of_segments = 20
        self._body_diameter = body_diameter
        self._head_diameter = head_diameter
        self._head_height = head_height
        self._length = length
        self._studs_number = studs_number
        self._start_offset = start_offset
        self._end_offset = end_offset
        self.beam_length = None
        # self._is_shown = is_shown

    def show(self):
        return True

    def __str__(self):
        return "Studs Batch"

    def __create_stud_geometry(self, location):
        body_cylinder = AllplanGeo.Cylinder3D(
            self._body_diameter / 2.0,
            self._body_diameter / 2.0,
            AllplanGeo.Point3D(0, 0, self._length),
        )
        head_cylinder = AllplanGeo.Cylinder3D(
            self._head_diameter / 2.0,
            self._head_diameter / 2.0,
            AllplanGeo.Point3D(0, 0, self._head_height),
        )
        head_cylinder = AllplanGeo.Move(
            head_cylinder, AllplanGeo.Vector3D(0, 0, self._length - self._head_height)
        )
        err, body_cylinder_geometry = AllplanGeo.CreatePolyhedron(
            body_cylinder, self._count_of_segments
        )
        err, head_cylinder_geometry = AllplanGeo.CreatePolyhedron(
            head_cylinder, self._count_of_segments
        )
        err, geometry = AllplanGeo.MakeUnion(
            body_cylinder_geometry, head_cylinder_geometry
        )
        # self.geometry = AllplanGeo.Rotate(
        #     self.geometry,
        #     AllplanGeo.Axis3D(AllplanGeo.Point3D(0, 0, 0), AllplanGeo.Vector3D(0, 1, 0)),
        #     self.rotation,
        # )

        geometry = AllplanGeo.Move(geometry, AllplanGeo.Vector3D(location))
        return geometry

    @staticmethod
    def __float_range(start, stop, step):
        # generator for float range
        while start <= stop:
            yield float(start)
            start += step

    def create(self):
        studs_batch = []

        step = (self.beam_length - self._start_offset - self._end_offset) / (
            self._studs_number - 1
        )

        x_range = self.__float_range(
            self._start_offset, self.beam_length - self._end_offset, step
        )

        for j in x_range:
            bolt = self.__create_stud_geometry(AllplanGeo.Point3D(j, 0, 0))
            studs_batch.append(bolt)
            # print(">>bolt: ", j, i)
        # print()

        return studs_batch
