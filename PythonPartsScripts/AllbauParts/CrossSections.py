# Initial development – Allbau Software GmbH, http://www.allplan-tools.de
import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements
import GeometryValidate as GeometryValidate
import math

class CrossSection:
    def __init__(self):
        self.section_poly = AllplanGeo.Polygon3D()
        self.insertion_point = AllplanGeo.Point3D()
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
        self.d  = data["d"] * multiplier
        self.bf = data["bf"] * multiplier
        self.tf = data["tf"] * multiplier
        self.tw = data["tw"] * multiplier
        self.xb = data["xb"] * multiplier
        self.k  = data["k"] * multiplier
        self.interior_rounding_radius = self.k - self.tw / 2
        self.exterior_rounding_radius = self.tf / 2
        # Given default ratio
        self.tan_a   = 1/6.
        # Given default angle
        self.beta    = math.radians(130.26883890) 

    def create_poly(self, rounded = False):
        polygon = AllplanGeo.Polygon3D()

        self.insertion_point = AllplanGeo.Point3D(0, 0, 0)

        if rounded:
            D, dline1, dline2, dradius, E, eline1, eline2, eradius = self.__findaddpoints(self.d, self.bf, self.tf, self.tw, 
                                                                                          self.xb, self.k, self.tan_a, self.beta)
            polygon += AllplanGeo.Point3D(-self.xb, 0, 0)
            polygon += AllplanGeo.Point3D(-self.xb, self.d/2, 0)
            polygon += AllplanGeo.Point3D(self.bf - self.xb, self.d/2, 0)
            
            rounded_part = round_lines_by_radius(eline2, eline1, eradius)
            for pnt in rounded_part.Points:
                polygon += pnt
            
            rounded_part = round_lines_by_radius(dline2, dline1, dradius)
            for pnt in rounded_part.Points:
                polygon += pnt
            

            polygon += AllplanGeo.Point3D(self.tw - self.xb, 0, 0)
            polygon += AllplanGeo.Point3D(-self.xb, 0, 0)
            mirror_plane = AllplanGeo.Plane3D(AllplanGeo.Point3D(0, 0, 0), AllplanGeo.Vector3D(0, 0, 1))
            polygon2 = AllplanGeo.Mirror(polygon, AllplanGeo.Axis2D(AllplanGeo.Point2D(0, 0), AllplanGeo.Vector2D(1, 0)))
            polygon2.Reverse()
            
            polygon2.Remove(0)
            polygon2.Remove(0)
            polygon2.RemoveLastPoint()
            polygon.RemoveLastPoint()
            polygon.RemoveLastPoint()
            polygon.Remove(0)

            polygon += polygon2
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

        return polygon
    

    def __findaddpoints(self, d, bf, tf, tw, xb, k, tan_a, beta):
        # TODO: Think if we need to subtract xb
        # Point A(x1, y1)
        x1          = tw - xb
        y1          = d/2. - k
        # Point B(x2, y2)
        x2          = tw + (bf-tw)/2 - xb
        y2          = d/2. - tf 
        # Point C(x3, y3)
        x3          = bf - xb
        y3          = d/2.
        # Find point G(xg, yg)
        xg          = x3
        lg          = math.fabs(x3 - x2)
        hg          = lg * tan_a
        yg          = y2 + hg
        # Find H(xh, yh)
        xh          = x1
        lh          = math.fabs(x1-x2)
        hh          = lh * tan_a
        yh          = y2 - hh
        #yh          = y2 - hg
        # Find D(xd, yd)
        aaxis       = AllplanGeo.Axis2D(AllplanGeo.Point2D(x1, y1), AllplanGeo.Vector2D(AllplanGeo.Angle(math.pi-beta), 1.))
        alpha       = math.atan(tan_a)
        baxis       = AllplanGeo.Axis2D(AllplanGeo.Point2D(x2, y2), AllplanGeo.Vector2D(AllplanGeo.Angle(alpha), 1.))
        #baxis_2     = AllplanGeo.Axis2D(AllplanGeo.Point2D(), AllplanGeo.Point2D(x2, y2), AllplanGeo.Point2D(xh, yh))
        print('baxis', baxis)
        #print('baxis_2', baxis_2)
        flag, D     = AllplanGeo.IntersectionCalculus(aaxis, baxis)  
        if(flag):
            xd      = D.X 
            yd      = D.Y
        else:
            raise Exception
        # Find E(xe, ye)
        сaxis       = AllplanGeo.Axis2D(AllplanGeo.Point2D(), AllplanGeo.Point2D(x3, y3), AllplanGeo.Vector2D(AllplanGeo.Angle(math.pi-beta), 1.))
        flag, E     = AllplanGeo.IntersectionCalculus(сaxis, baxis)
        if(flag):
            xe      = E.X 
            ye      = E.Y
        else:
            raise Exception
        #! In BOTH cases dline1 and eline1 are tangents to corresponding circles
        # Find dline1
        dline1      = AllplanGeo.Line3D(AllplanGeo.Point3D(x1, y1, 0.), AllplanGeo.Point3D(xh, yh, 0.))
        # find dradius
        gamma       = beta - math.pi/2.
        omega       = math.pi - 2*gamma
        l           = AllplanGeo.Vector2D(AllplanGeo.Point2D(x1, y1), AllplanGeo.Point2D(xd, yd)).GetLength()
        dradius     = l*math.sin(gamma) / math.sin(omega)
        # find dline2
        s           = AllplanGeo.Vector2D(AllplanGeo.Point2D(x1, y1), AllplanGeo.Point2D(xh, yh)).GetLength()
        tan_tau     = dradius / s
        tau         = math.atan(tan_tau)
        phi         = 2.*tau - math.pi/2.
        dline2      = AllplanGeo.Line3D(AllplanGeo.Point3D(xh, yh, 0.), AllplanGeo.Vector3D(AllplanGeo.Vector2D(AllplanGeo.Angle(phi+alpha), s)))  
        # find eline1
        eline1      = AllplanGeo.Line3D(AllplanGeo.Point3D(xg, yg, 0.), AllplanGeo.Point3D(xe, ye, 0.))
        # find eraduis
        l           = AllplanGeo.Vector2D(AllplanGeo.Point2D(xe, ye), AllplanGeo.Point2D(x3, y3)).GetLength()
        gamma       = alpha + beta - math.pi/2.
        omega       = 2*math.pi - 2*(alpha + beta)
        eradius     = l*math.sin(gamma) / math.sin(omega)
        # find eline2
        s           = AllplanGeo.Vector2D(AllplanGeo.Point2D(xg, yg), AllplanGeo.Point2D(xe, ye)).GetLength()
        tan_tau     = eradius / s
        tau         = math.atan(tan_tau)
        mu          = math.pi - 2*tau
        ro          = mu + alpha
        eline2      = AllplanGeo.Line3D(AllplanGeo.Point3D(xg, yg, 0), AllplanGeo.Vector3D(AllplanGeo.Vector2D(AllplanGeo.Angle(ro), s)))

        return D, dline1, dline2, dradius, E, eline1, eline2, eradius


class StructuralSteelAngle(CrossSection):

    def __init__(self, data, multiplier, isframe=False):
        super().__init__()
        self.d  = data["d"]  * multiplier
        self.bw = data["bw"] * multiplier
        self.t  = data["t"]  * multiplier
        self.xb = data["xb"] * multiplier
        self.yb = data["yb"] * multiplier
        self.k  = data["k"]  * multiplier
        self.isframe = isframe
        if(self.isframe):
            self.length = data["length"]
        self.interior_rounding_radius = self.k - self.t / 2
        self.exterior_rounding_radius = self.t / 2

        #
        self.x = self.xb
        self.y = self.yb

    def create_poly(self, rounded = False):
        polygon = AllplanGeo.Polygon3D()
        self.insertion_point = AllplanGeo.Point3D(0, 0, 0)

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

        if(self.isframe):
            return self.extrude(polygon)
        else:
            return polygon


class StructuralWideFlange(CrossSection):

    def __init__(self, data, multiplier):
        super().__init__()
        self.d = data["d"] * multiplier
        self.bf = data["bf"] * multiplier
        self.tf = data["tf"] * multiplier
        self.tw = data["tw"] * multiplier
        self.k1 = data["k1"] * multiplier
        self.interior_rounding_radius = self.k1 - self.tw / 2
        self.exterior_rounding_radius = self.tf / 2

    def create_poly(self, rounded = False):
        polygon = AllplanGeo.Polygon3D()
        self.insertion_point = AllplanGeo.Point3D(0, 0, 0)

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
    _,line1, line2, fillet = AllplanGeo.FilletCalculus3D.Calculate(line1, line2, radius)
    path = AllplanGeo.Path3D()
    path += fillet
    polyline = AllplanGeo.Polygonize(path, number_of_segments)
    return polyline