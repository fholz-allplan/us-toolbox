# Initial development – Allbau Software GmbH, http://www.allplan-tools.de
import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements
import GeometryValidate as GeometryValidate


class CrossSection:
    def __init__(self):
        self.sect_poly = AllplanGeo.Polygon3D()
        self.section_poly = AllplanGeo.Polygon3D()
        self.length = 1500

    def extrude(self, sect_poly):
        area = AllplanGeo.PolygonalArea3D()
        # area += self.sect_poly
        area += sect_poly

        solid = AllplanGeo.ExtrudedAreaSolid3D()
        solid.SetDirection(AllplanGeo.Vector3D(0, 0, self.length))
        solid.SetExtrudedArea(area)

        err, element3d = AllplanGeo.CreatePolyhedron(solid)
        if GeometryValidate.polyhedron(err):
            return element3d
        pass

class StructuralSteelChannel(CrossSection):
    def __init__(self, data, multiplier):
        super().__init__()
        self.d = data["d"] * multiplier
        self.bf = data["bf"] * multiplier
        self.tf = data["tf"] * multiplier
        self.tw = data["tw"] * multiplier
        self.xb = data["xb"] * multiplier
        self.k = data["k"] * multiplier
        self.interior_rounding_radius = self.k - self.tw / 2
        self.exterior_rounding_radius = self.tf / 2

    def create_poly(self, rounded = False):
        polygon = AllplanGeo.Polygon3D()

        if rounded:
            polygon += AllplanGeo.Point3D(-self.xb, -self.d/2, 0)
            polygon += AllplanGeo.Point3D(-self.xb, self.d/2, 0)
            polygon += AllplanGeo.Point3D(self.bf - self.xb, self.d/2, 0)

            rounded_part = round_lines_by_radius(AllplanGeo.Line3D(AllplanGeo.Point3D(self.bf - self.xb, self.d/2, 0),
                                                                   AllplanGeo.Point3D(self.bf - self.xb, self.d/2 - self.tf, 0)),
                                                 AllplanGeo.Line3D(AllplanGeo.Point3D(self.bf - self.xb, self.d/2 - self.tf, 0),
                                                                   AllplanGeo.Point3D(self.tw - self.xb, self.d/2 - self.tf, 0)),
                                                 self.exterior_rounding_radius)
            for pnt in rounded_part.Points:
                polygon += pnt
            rounded_part = round_lines_by_radius(AllplanGeo.Line3D(AllplanGeo.Point3D(self.bf - self.xb, self.d/2 - self.tf, 0),
                                                                   AllplanGeo.Point3D(self.tw - self.xb, self.d/2 - self.tf, 0)),
                                                 AllplanGeo.Line3D(AllplanGeo.Point3D(self.tw - self.xb, self.d/2 - self.tf, 0),
                                                                   AllplanGeo.Point3D(self.tw - self.xb, -self.d/2 + self.tf, 0)),
                                                 self.interior_rounding_radius)
            for pnt in rounded_part.Points:
                polygon += pnt
            rounded_part = round_lines_by_radius(AllplanGeo.Line3D(AllplanGeo.Point3D(self.tw - self.xb, self.d/2 - self.tf, 0),
                                                                   AllplanGeo.Point3D(self.tw - self.xb, -self.d/2 + self.tf, 0)),
                                                 AllplanGeo.Line3D(AllplanGeo.Point3D(self.tw - self.xb, -self.d/2 + self.tf, 0),
                                                                   AllplanGeo.Point3D(self.bf - self.xb, -self.d/2 + self.tf, 0)),
                                                 self.interior_rounding_radius)
            for pnt in rounded_part.Points:
                polygon += pnt
            rounded_part = round_lines_by_radius(AllplanGeo.Line3D(AllplanGeo.Point3D(self.tw - self.xb, -self.d/2 + self.tf, 0),
                                                                   AllplanGeo.Point3D(self.bf - self.xb, -self.d/2 + self.tf, 0)),
                                                 AllplanGeo.Line3D(AllplanGeo.Point3D(self.bf - self.xb, -self.d/2 + self.tf, 0),
                                                                   AllplanGeo.Point3D(self.bf - self.xb, -self.d/2, 0)),
                                                 self.exterior_rounding_radius)
            for pnt in rounded_part.Points:
                polygon += pnt

            polygon += AllplanGeo.Point3D(self.bf - self.xb, -self.d/2, 0)
            polygon += AllplanGeo.Point3D(-self.xb, -self.d/2, 0)

        else:
            polygon += AllplanGeo.Point3D(-self.xb, -self.d/2, 0)
            polygon += AllplanGeo.Point3D(-self.xb, self.d/2, 0)
            polygon += AllplanGeo.Point3D(self.bf - self.xb, self.d/2, 0)
            polygon += AllplanGeo.Point3D(self.bf - self.xb, self.d/2 - self.tf, 0)
            polygon += AllplanGeo.Point3D(self.tw - self.xb, self.d/2 - self.tf, 0)
            polygon += AllplanGeo.Point3D(self.tw - self.xb, -self.d/2 + self.tf, 0)
            polygon += AllplanGeo.Point3D(self.bf - self.xb, -self.d/2 + self.tf, 0)
            polygon += AllplanGeo.Point3D(self.bf - self.xb, -self.d/2, 0)
            polygon += AllplanGeo.Point3D(-self.xb, -self.d/2, 0)

        return self.extrude(polygon)


class StructuralSteelAngle(CrossSection):

    def __init__(self, data, multiplier):
        super().__init__()
        self.d = data["d"]
        self.bw = data["bw"]
        self.t = data["t"]
        self.xb = data["xb"]
        self.yb = data["yb"]
        self.k = data["k"]
        self.length = data["length"]
        self.interior_rounding_radius = self.k - self.t / 2
        self.exterior_rounding_radius = self.t / 2

    def create_poly(self, rounded = False):
        polygon = AllplanGeo.Polygon3D()
        if rounded:
            polygon += AllplanGeo.Point3D(-self.xb, -self.yb, 0)
            polygon += AllplanGeo.Point3D(-self.xb, self.d-self.yb, 0)

            rounded_part = round_lines_by_radius(AllplanGeo.Line3D(AllplanGeo.Point3D(-self.xb, self.d-self.yb, 0),
                                                                   AllplanGeo.Point3D(self.t-self.xb, self.d-self.yb, 0)),
                                                 AllplanGeo.Line3D(AllplanGeo.Point3D(self.t-self.xb, self.d-self.yb, 0),
                                                                   AllplanGeo.Point3D(self.t-self.xb, self.t-self.yb, 0)),
                                                 self.exterior_rounding_radius)
            for pnt in rounded_part.Points:
                polygon += pnt

            rounded_part = round_lines_by_radius(AllplanGeo.Line3D(AllplanGeo.Point3D(self.t-self.xb, self.d-self.yb, 0),
                                                                   AllplanGeo.Point3D(self.t-self.xb, self.t-self.yb, 0)),
                                                 AllplanGeo.Line3D(AllplanGeo.Point3D(self.t-self.xb, self.t-self.yb, 0),
                                                                   AllplanGeo.Point3D(self.bw-self.xb, self.t-self.yb, 0)),
                                                 self.interior_rounding_radius)
            for pnt in rounded_part.Points:
                polygon += pnt

            rounded_part = round_lines_by_radius(AllplanGeo.Line3D(AllplanGeo.Point3D(self.t-self.xb, self.t-self.yb, 0),
                                                                   AllplanGeo.Point3D(self.bw-self.xb, self.t-self.yb, 0)),
                                                 AllplanGeo.Line3D(AllplanGeo.Point3D(self.bw-self.xb, self.t-self.yb, 0),
                                                                   AllplanGeo.Point3D(self.bw-self.xb, -self.yb, 0)),
                                                 self.exterior_rounding_radius)
            for pnt in rounded_part.Points:
                polygon += pnt

            polygon += AllplanGeo.Point3D(self.bw-self.xb, -self.yb, 0)
            polygon += AllplanGeo.Point3D(-self.xb, -self.yb, 0)
        else:
            polygon += AllplanGeo.Point3D(-self.xb, -self.yb, 0)
            polygon += AllplanGeo.Point3D(-self.xb, self.d-self.yb, 0)
            polygon += AllplanGeo.Point3D(self.t-self.xb, self.d-self.yb, 0)
            polygon += AllplanGeo.Point3D(self.t-self.xb, self.t-self.yb, 0)
            polygon += AllplanGeo.Point3D(self.bw-self.xb, self.t-self.yb, 0)
            polygon += AllplanGeo.Point3D(self.bw-self.xb, -self.yb, 0)
            polygon += AllplanGeo.Point3D(-self.xb, -self.yb, 0)

        return self.extrude(polygon)


class StructuralWideFlange(CrossSection):

    def __init__(self, data, multiplier):
        super().__init__()
        self.d = data["d"] * multiplier
        self.bf = data["bf"] * multiplier
        self.tf = data["tf"] * multiplier
        self.tw = data["tw"] * multiplier
        self.k1 = data["k1"] * multiplier
        # self.interior_rounding_radius = 50
        # self.exterior_rounding_radius = 10
        self.interior_rounding_radius = self.k1 - self.tw / 2
        self.exterior_rounding_radius = self.tf / 2

    def create_poly(self, rounded = False):
        polygon = AllplanGeo.Polygon3D()

        if rounded:
            polygon += AllplanGeo.Point3D(-self.bf/2, self.d/2, 0)
            polygon += AllplanGeo.Point3D(self.bf/2, self.d/2, 0)
            rounded_part = round_lines_by_radius(AllplanGeo.Line3D(AllplanGeo.Point3D(self.bf/2, self.d/2, 0),
                                                                   AllplanGeo.Point3D(self.bf/2, self.d/2-self.tf, 0)),
                                                 AllplanGeo.Line3D(AllplanGeo.Point3D(self.bf/2, self.d/2-self.tf, 0),
                                                                   AllplanGeo.Point3D(self.tw/2, self.d/2-self.tf, 0)),
                                                 self.exterior_rounding_radius)
            for pnt in rounded_part.Points:
                polygon += pnt
            rounded_part = round_lines_by_radius(AllplanGeo.Line3D(AllplanGeo.Point3D(self.bf/2, self.d/2-self.tf, 0),
                                                                   AllplanGeo.Point3D(self.tw/2, self.d/2-self.tf, 0)),
                                                 AllplanGeo.Line3D(AllplanGeo.Point3D(self.tw/2, self.d/2-self.tf, 0),
                                                                   AllplanGeo.Point3D(self.tw/2, -self.d/2+self.tf, 0)),
                                                 self.interior_rounding_radius)
            for pnt in rounded_part.Points:
                polygon += pnt
            rounded_part = round_lines_by_radius(AllplanGeo.Line3D(AllplanGeo.Point3D(self.tw/2, self.d/2-self.tf, 0),
                                                                   AllplanGeo.Point3D(self.tw/2, -self.d/2+self.tf, 0)),
                                                 AllplanGeo.Line3D(AllplanGeo.Point3D(self.tw/2, -self.d/2+self.tf, 0),
                                                                   AllplanGeo.Point3D(self.bf/2, -self.d/2+self.tf, 0)),
                                                 self.interior_rounding_radius)
            for pnt in rounded_part.Points:
                polygon += pnt
            rounded_part = round_lines_by_radius(AllplanGeo.Line3D(AllplanGeo.Point3D(self.tw/2, -self.d/2+self.tf, 0),
                                                                   AllplanGeo.Point3D(self.bf/2, -self.d/2+self.tf, 0)),
                                                 AllplanGeo.Line3D(AllplanGeo.Point3D(self.bf/2, -self.d/2+self.tf, 0),
                                                                   AllplanGeo.Point3D(self.bf/2, -self.d/2, 0)),
                                                 self.exterior_rounding_radius)
            for pnt in rounded_part.Points:
                polygon += pnt
            polygon += AllplanGeo.Point3D(self.bf/2, -self.d/2, 0)
            polygon += AllplanGeo.Point3D(-self.bf/2, -self.d/2, 0)
            rounded_part = round_lines_by_radius(AllplanGeo.Line3D(AllplanGeo.Point3D(-self.bf/2, -self.d/2, 0),
                                                                   AllplanGeo.Point3D(-self.bf/2, -self.d/2+self.tf, 0)),
                                                 AllplanGeo.Line3D(AllplanGeo.Point3D(-self.bf/2, -self.d/2+self.tf, 0),
                                                                   AllplanGeo.Point3D(-self.tw/2, -self.d/2+self.tf, 0)),
                                                 self.exterior_rounding_radius)
            for pnt in rounded_part.Points:
                polygon += pnt
            rounded_part = round_lines_by_radius(AllplanGeo.Line3D(AllplanGeo.Point3D(-self.bf/2, -self.d/2+self.tf, 0),
                                                                   AllplanGeo.Point3D(-self.tw/2, -self.d/2+self.tf, 0)),
                                                 AllplanGeo.Line3D(AllplanGeo.Point3D(-self.tw/2, -self.d/2+self.tf, 0),
                                                                   AllplanGeo.Point3D(-self.tw/2, self.d/2-self.tf, 0)),
                                                 self.interior_rounding_radius)
            for pnt in rounded_part.Points:
                polygon += pnt
            rounded_part = round_lines_by_radius(AllplanGeo.Line3D(AllplanGeo.Point3D(-self.tw/2, -self.d/2+self.tf, 0),
                                                                   AllplanGeo.Point3D(-self.tw/2, self.d/2-self.tf, 0)),
                                                 AllplanGeo.Line3D(AllplanGeo.Point3D(-self.tw/2, self.d/2-self.tf, 0),
                                                                   AllplanGeo.Point3D(-self.bf/2, self.d/2-self.tf, 0)),
                                                 self.interior_rounding_radius)
            for pnt in rounded_part.Points:
                polygon += pnt
            rounded_part = round_lines_by_radius(AllplanGeo.Line3D(AllplanGeo.Point3D(-self.tw/2, self.d/2-self.tf, 0),
                                                                   AllplanGeo.Point3D(-self.bf/2, self.d/2-self.tf, 0)),
                                                 AllplanGeo.Line3D(AllplanGeo.Point3D(-self.bf/2, self.d/2-self.tf, 0),
                                                                   AllplanGeo.Point3D(-self.bf/2, self.d/2, 0)),
                                                 self.exterior_rounding_radius)
            for pnt in rounded_part.Points:
                polygon += pnt
            polygon += AllplanGeo.Point3D(-self.bf/2, self.d/2, 0)
        else:
            polygon += AllplanGeo.Point3D(-self.bf/2, self.d/2, 0)
            polygon += AllplanGeo.Point3D(self.bf/2, self.d/2, 0)
            polygon += AllplanGeo.Point3D(self.bf/2, self.d/2-self.tf, 0)
            polygon += AllplanGeo.Point3D(self.tw/2, self.d/2-self.tf, 0)
            polygon += AllplanGeo.Point3D(self.tw/2, -self.d/2+self.tf, 0)
            polygon += AllplanGeo.Point3D(self.bf/2, -self.d/2+self.tf, 0)
            polygon += AllplanGeo.Point3D(self.bf/2, -self.d/2, 0)
            polygon += AllplanGeo.Point3D(-self.bf/2, -self.d/2, 0)
            polygon += AllplanGeo.Point3D(-self.bf/2, -self.d/2+self.tf, 0)
            polygon += AllplanGeo.Point3D(-self.tw/2, -self.d/2+self.tf, 0)
            polygon += AllplanGeo.Point3D(-self.tw/2, self.d/2-self.tf, 0)
            polygon += AllplanGeo.Point3D(-self.bf/2, self.d/2-self.tf, 0)
            polygon += AllplanGeo.Point3D(-self.bf/2, self.d/2, 0)

        return polygon


def round_lines_by_radius(line1, line2, radius, number_of_segments = 22):
    _,line1,line2,fillet = AllplanGeo.FilletCalculus3D.Calculate(line1, line2, radius)
    path = AllplanGeo.Path3D()
    path += fillet
    polyline = AllplanGeo.Polygonize(path, number_of_segments)
    return polyline