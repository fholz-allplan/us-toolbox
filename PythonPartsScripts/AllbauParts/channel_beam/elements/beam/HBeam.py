from NemAll_Python_Geometry import Line3D, Point3D, Polygon3D

from .Beam import Beam


class HBeam(Beam):
    def __init__(
        self,
        start_length,
        start_height,
        end_length,
        end_height,
        multiplier,
        is_shown,
        is_rounded=False,
    ):
        super().__init__(start_length, start_height, end_length, end_height, is_rounded)
        default_data = {"d": 10, "bf": 2.6, "tf": 0.436, "tw": 0.24, "k1": 0.634}
        data = default_data
        self._d = data["d"] * multiplier
        self._bf = data["bf"] * multiplier
        self._tf = data["tf"] * multiplier
        self._tw = data["tw"] * multiplier
        self._k1 = data["k1"] * multiplier
        self._is_shown = is_shown

    # --------------- Getters ---------------
    @property
    def bf(self):
        return self._bf

    @property
    def tw(self):
        return self._tw

    @property
    def width(self):
        return self._d

    # ------------- End Getters --------------

    def show(self):
        return self._is_shown == 2

    def create_polygon(self):
        interior_rounding_radius = self._k1 - self._tw / 2
        exterior_rounding_radius = self._tf / 2
        polygon = Polygon3D()
        # insertion_point = Point3D(0, 0, 0)

        if self._is_rounded:
            polygon += Point3D(-self._bf / 2, self._d / 2, 0)
            polygon += Point3D(self._bf / 2, self._d / 2, 0)
            rounded_part = self._round_lines_by_radius(
                Line3D(
                    Point3D(self._bf / 2, self._d / 2, 0),
                    Point3D(self._bf / 2, self._d / 2 - self._tf, 0),
                ),
                Line3D(
                    Point3D(self._bf / 2, self._d / 2 - self._tf, 0),
                    Point3D(self._tw / 2, self._d / 2 - self._tf, 0),
                ),
                exterior_rounding_radius,
            )
            for pnt in rounded_part.Points:
                polygon += pnt
            rounded_part = self._round_lines_by_radius(
                Line3D(
                    Point3D(self._bf / 2, self._d / 2 - self._tf, 0),
                    Point3D(self._tw / 2, self._d / 2 - self._tf, 0),
                ),
                Line3D(
                    Point3D(self._tw / 2, self._d / 2 - self._tf, 0),
                    Point3D(self._tw / 2, -self._d / 2 + self._tf, 0),
                ),
                interior_rounding_radius,
            )
            for pnt in rounded_part.Points:
                polygon += pnt
            rounded_part = self._round_lines_by_radius(
                Line3D(
                    Point3D(self._tw / 2, self._d / 2 - self._tf, 0),
                    Point3D(self._tw / 2, -self._d / 2 + self._tf, 0),
                ),
                Line3D(
                    Point3D(self._tw / 2, -self._d / 2 + self._tf, 0),
                    Point3D(self._bf / 2, -self._d / 2 + self._tf, 0),
                ),
                interior_rounding_radius,
            )
            for pnt in rounded_part.Points:
                polygon += pnt
            rounded_part = self._round_lines_by_radius(
                Line3D(
                    Point3D(self._tw / 2, -self._d / 2 + self._tf, 0),
                    Point3D(self._bf / 2, -self._d / 2 + self._tf, 0),
                ),
                Line3D(
                    Point3D(self._bf / 2, -self._d / 2 + self._tf, 0),
                    Point3D(self._bf / 2, -self._d / 2, 0),
                ),
                exterior_rounding_radius,
            )
            for pnt in rounded_part.Points:
                polygon += pnt
            polygon += Point3D(self._bf / 2, -self._d / 2, 0)
            polygon += Point3D(-self._bf / 2, -self._d / 2, 0)
            rounded_part = self._round_lines_by_radius(
                Line3D(
                    Point3D(-self._bf / 2, -self._d / 2, 0),
                    Point3D(-self._bf / 2, -self._d / 2 + self._tf, 0),
                ),
                Line3D(
                    Point3D(-self._bf / 2, -self._d / 2 + self._tf, 0),
                    Point3D(-self._tw / 2, -self._d / 2 + self._tf, 0),
                ),
                exterior_rounding_radius,
            )
            for pnt in rounded_part.Points:
                polygon += pnt
            rounded_part = self._round_lines_by_radius(
                Line3D(
                    Point3D(-self._bf / 2, -self._d / 2 + self._tf, 0),
                    Point3D(-self._tw / 2, -self._d / 2 + self._tf, 0),
                ),
                Line3D(
                    Point3D(-self._tw / 2, -self._d / 2 + self._tf, 0),
                    Point3D(-self._tw / 2, self._d / 2 - self._tf, 0),
                ),
                interior_rounding_radius,
            )
            for pnt in rounded_part.Points:
                polygon += pnt
            rounded_part = self._round_lines_by_radius(
                Line3D(
                    Point3D(-self._tw / 2, -self._d / 2 + self._tf, 0),
                    Point3D(-self._tw / 2, self._d / 2 - self._tf, 0),
                ),
                Line3D(
                    Point3D(-self._tw / 2, self._d / 2 - self._tf, 0),
                    Point3D(-self._bf / 2, self._d / 2 - self._tf, 0),
                ),
                interior_rounding_radius,
            )
            for pnt in rounded_part.Points:
                polygon += pnt
            rounded_part = self._round_lines_by_radius(
                Line3D(
                    Point3D(-self._tw / 2, self._d / 2 - self._tf, 0),
                    Point3D(-self._bf / 2, self._d / 2 - self._tf, 0),
                ),
                Line3D(
                    Point3D(-self._bf / 2, self._d / 2 - self._tf, 0),
                    Point3D(-self._bf / 2, self._d / 2, 0),
                ),
                exterior_rounding_radius,
            )
            for pnt in rounded_part.Points:
                polygon += pnt
            polygon += Point3D(-self._bf / 2, self._d / 2, 0)
        else:
            polygon += Point3D(-self._bf / 2, self._d / 2, 0)
            polygon += Point3D(self._bf / 2, self._d / 2, 0)
            polygon += Point3D(self._bf / 2, self._d / 2 - self._tf, 0)
            polygon += Point3D(self._tw / 2, self._d / 2 - self._tf, 0)
            polygon += Point3D(self._tw / 2, -self._d / 2 + self._tf, 0)
            polygon += Point3D(self._bf / 2, -self._d / 2 + self._tf, 0)
            polygon += Point3D(self._bf / 2, -self._d / 2, 0)
            polygon += Point3D(-self._bf / 2, -self._d / 2, 0)
            polygon += Point3D(-self._bf / 2, -self._d / 2 + self._tf, 0)
            polygon += Point3D(-self._tw / 2, -self._d / 2 + self._tf, 0)
            polygon += Point3D(-self._tw / 2, self._d / 2 - self._tf, 0)
            polygon += Point3D(-self._bf / 2, self._d / 2 - self._tf, 0)
            polygon += Point3D(-self._bf / 2, self._d / 2, 0)

        return polygon

    def __str__(self):
        return "H Shaped Beam"
