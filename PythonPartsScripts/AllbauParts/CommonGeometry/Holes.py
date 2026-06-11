# Initial development – Allbau Software GmbH, http://www.allplan-tools.de
import NemAll_Python_Geometry as AllplanGeo

from ..Manhole.ManholeFunc import *
from ..CommonExceptions.PPExceptions import WrongParameterException
from ..CommonViews.ViewsUtils import DimensionsInterface, DimLineData, ViewMatTypes
from ..CommonGeometry.MatrixProviders import check_matrix3D_compatibility

# from PP_dev.Manhole.ManholeFunc import *
# from PP_dev.CommonExceptions.PPExceptions import WrongParameterException
# from PP_dev.CommonViews.ViewsUtils import DimensionsInterface, DimLineData, ViewMatTypes
# from PP_dev.CommonGeometry.MatrixProviders import check_matrix3D_compatibility

def add_holes(geo, holes_list):
    """
    Function adds holes from holes list to given geometry
    :param geo:         NemAll_Python_Geometry.BRep3D - geometry object
    :param holes_list:  Hole derived objects list
    :return:            tuple (result geometry (NemAll_Python_Geometry.BRep3D ),
                               list of created holes(Hole derived object))
    """
    created_holes_list = []
    for hole in holes_list:
        try:
            neg_volume = hole.geometry_object
            if AllplanGeo.Intersecting(geo, neg_volume):
                err, geo = AllplanGeo.MakeSubtraction(geo, neg_volume)
                created_holes_list.append(hole)
        except WrongParameterException as exc:
            print(exc.msg)
            print(f"Hole object:\n{hole}was not created!")
            continue

    return geo, created_holes_list


class Hole:
    """
    Base class for holes in concrete structures. This class should not be instantiated
    """
    '''length = 50

    @staticmethod
    def set_length(value):
        __class__.length = value'''

    def __init__(self, hole_bot, length, angle, angleXY=90):
        """
        Constructor
        :param hole_bot:        float - bottom level of the hole
        :param angle:           float - angle(deg) around global Z axis
        :param angleXY:         float - angle(deg) around global X axis
        """
        self.length = length
        self.__level = 0
        self.__angle = 0
        self.__angleXY = 0
        self.__x = 0
        self.__y = 0
        self.__description_dict = {'type': 'Basic Hole',
                                   'size': 'no size',
                                   'bottom_level': 'no level',
                                   'angle': 'no angle'}

        self.bottom_level = hole_bot
        self.angle = angle
        self.angleXY = angleXY
        # Additional params
        self.recess_type = None
        self.concrete_cover_side = None
        self.side = None
        self.con_cov = None
        self.depth = None

    def __repr__(self):
        """
                General object info
                """
        description = '<%s>\n' \
                      '   bottom_level          = %s\n' \
                      '   angle                 = %s\n' \
                      '   angleXY               = %s\n' \
                      % (self.__class__.__name__,
                         self.bottom_level,
                         self.angle,
                         self.angleXY)

        return description

    @property
    def X(self):
        return self.__x

    @X.setter
    def X(self, value):
        self.__x = value

    @property
    def Y(self):
        return self.__y

    @Y.setter
    def Y(self, value):
        self.__y = value

    @property
    def bottom_level(self):
        return self.__level

    @bottom_level.setter
    def bottom_level(self, value):
        self.__level = value

    @property
    def angle(self):
        return self.__angle - 90

    @angle.setter
    def angle(self, value):
        self.__angle = 90 + value

    @property
    def angle_object(self):
        return AllplanGeo.Angle(AllplanGeo.Angle.DegToRad(self.__angle))

    @property
    def angleXY(self):
        return self.__angleXY

    @angleXY.setter
    def angleXY(self, value):
        self.__angleXY = value

    @property
    def angleXY_object(self):
        return AllplanGeo.Angle(AllplanGeo.Angle.DegToRad(self.__angleXY))

    def description_dict(self):
        return self.__description_dict

    def set_description_dict(self, new_dict):
        self.__description_dict = new_dict

    def is_valid(self):
        print('this method should be override in subclasses')


class RoundHole(Hole):
    """
    Round hole class
    """

    def __init__(self, hole_d, hole_bot, number, length, center_Z, angle, angleXY=90):
        """
        Constructor
        :param hole_d:          float - hole diameter
        :param hole_bot:        float - bottom level of the hole
        :param angle:           float - angle(deg) around global Z axis
        :param angleXY:         float - angle(deg) around global X axis
        """
        super().__init__(hole_bot, length, angle, angleXY)

        self.__d = 0
        self.diameter = hole_d
        self.number = number
        self.center_Z = center_Z

    def __repr__(self):
        """
        General object info
        """
        description = '<%s>\n' \
                      '   bottom_level          = %s\n' \
                      '   angle                 = %s\n' \
                      '   angleXY               = %s\n' \
                      '   diameter              = %s\n' \
                      '   number                = %s\n' \
                      % (self.__class__.__name__,
                         self.bottom_level,
                         self.angle,
                         self.angleXY,
                         self.diameter,
                         self.number)

        return description

    @property
    def diameter(self):
        return self.__d

    @diameter.setter
    def diameter(self, value):
        if value >= 0:
            self.__d = value

    @property
    def center(self):
        return AllplanGeo.Point3D(self.X, self.Y, self.bottom_level + 0.5*self.diameter)

    @property
    def matrix(self):
        trans_mat = AllplanGeo.Matrix3D()

        # Поднять до уровня ценра
        trans_mat.Translate(AllplanGeo.Vector3D(0, 0, self.center.Z))

        # Перевод в горизонатльное положение
        trans_mat.Rotation(AllplanGeo.Line3D(self.center, self.center + AllplanGeo.Vector3D(1, 0, 0)),
                           self.angleXY_object)
        # поворот из GUI
        trans_mat.Rotation(AllplanGeo.Line3D(self.center, self.center + AllplanGeo.Vector3D(0, 0, 1)),
                           self.angle_object)
        return trans_mat

    @property
    def geometry_object(self):
        if self.is_valid():
            # Имитация пересечения с трубой
            brep_hole = create_cylinder(AllplanGeo.Point3D(self.center.X, self.center.Y, self.center_Z),
                                        self.diameter, self.length)
            return AllplanGeo.Transform(brep_hole, self.matrix)
        raise WrongParameterException(f"Hole diameter should be greater than 0. Actual value is {self.diameter}")

    @property
    def axis_placement_object(self):
        axis = AllplanGeo.Line3D(self.center, AllplanGeo.Vector3D(0, 0, self.length))
        return AllplanGeo.Transform(axis, self.matrix)

    def extract_base_geo(self, as_bspline=False):
        if self.is_valid():
            base = AllplanGeo.Arc3D(AllplanGeo.Point3D(), 0.5*self.diameter, 0.5*self.diameter, 0, 2*math.pi)
            if as_bspline:
                base = AllplanGeo.BSpline3D.CreateArc3D(base)
            return AllplanGeo.Transform(base, self.matrix)

    def get_hole_geo_with_cover(self, cover):
        """
        Method returns BRep3D object
        :param cover:       float - radius extension for reinforcement cut
        :return:            NemAll_Python_Geometry.BRep3D - geometry object
        """

        if self.is_valid():
            brep_hole = create_cylinder(AllplanGeo.Point3D(self.center.X, self.center.Y, self.center_Z),
                                        self.diameter + 2*cover, self.length)
            return AllplanGeo.Transform(brep_hole, self.matrix)
        raise WrongParameterException(f"Hole diameter should be greater than 0. Actual value is {self.diameter}")

    def get_hole_geo_with_cover_full_depth(self, cover):
        """
        Method returns BRep3D object
        :param cover:       float - radius extension for reinforcement cut
        :return:            NemAll_Python_Geometry.BRep3D - geometry object with depth = concrete cover of the wall
        """

        if self.is_valid():
            brep_hole = create_cylinder(AllplanGeo.Point3D(self.center.X, self.center.Y, 0),
                                        self.diameter + 2*cover, self.length + self.depth)
            return AllplanGeo.Transform(brep_hole, self.matrix)
        raise WrongParameterException(f"Hole diameter should be greater than 0. Actual value is {self.diameter}")


    def get_coord_range(self, cover=0):
        dia = self.diameter + 2*cover
        return AllplanGeo.Transform(AllplanGeo.Point3D(-0.5*dia, -0.5*dia, 0), self.matrix),\
               AllplanGeo.Transform(AllplanGeo.Point3D(0.5*dia, 0.5*dia, 0), self.matrix)

    def is_valid(self):
        """
        Check if hole object has correct parameters
        :return:    bool - True if object is correct
        """
        if self.diameter > 0:
            return True
        return False


class RectangularHole(Hole):
    """
    Rectangular hole class
    """

    def __init__(self, width, height, hole_bot, number, length, center_Z, angle, angleXY=90):
        """
        Constructor
        :param width:           float - hole width
        :param height:          float - hole height
        :param hole_bot:        float - bottom level of the hole
        :param angle:           float - angle(deg) around global Z axis
        :param angleXY:         float - angle(deg) around global X axis
        """
        super().__init__(hole_bot, length, angle, angleXY)

        self.__width = 0
        self.__height = 0
        self.width = width
        self.height = height
        self.number = number
        self.center_Z = center_Z

    def __repr__(self):
        """
        General object info
        """
        description = '<%s>\n' \
                      '   bottom_level          = %s\n' \
                      '   angle                 = %s\n' \
                      '   angleXY               = %s\n' \
                      '   Width                 = %s\n' \
                      '   Height                = %s\n' \
                      '   Number                = %s\n' \
                      % (self.__class__.__name__,
                         self.bottom_level,
                         self.angle,
                         self.angleXY,
                         self.width,
                         self.height,
                         self.number)

        return description

    @property
    def width(self):
        return self.__width

    @width.setter
    def width(self, value):
        if value >= 0:
            self.__width = abs(value)

    @property
    def height(self):
        return self.__height

    @height.setter
    def height(self, value):
        if value >= 0:
            self.__height = abs(value)

    @property
    def center(self):
        return AllplanGeo.Point3D(self.X, self.Y, self.bottom_level + 0.5 * self.height)

    @property
    def matrix(self):
        trans_mat = AllplanGeo.Matrix3D()

        # Поднять до уровня ценра
        trans_mat.Translate(AllplanGeo.Vector3D(0, 0, self.center.Z))

        # Перевод в горизонатльное положение
        trans_mat.Rotation(AllplanGeo.Line3D(self.center, self.center + AllplanGeo.Vector3D(1, 0, 0)),
                           self.angleXY_object)
        # поворот из GUI
        trans_mat.Rotation(AllplanGeo.Line3D(self.center, self.center + AllplanGeo.Vector3D(0, 0, 1)),
                           self.angle_object)
        return trans_mat

    @property
    def geometry_object(self):
        if self.is_valid() > 0:
            brep_hole = AllplanGeo.BRep3D.CreateCuboid(self.box_axis(), self.width, self.height, self.length)
            brep_hole = AllplanGeo.Transform(brep_hole, self.matrix)
            return brep_hole
        raise WrongParameterException(f"Hole Sizes should be greater than 0. Actual width is {self.width} actual height is {self.height}")

    def extract_base_geo(self, as_bspline=False):
        if self.is_valid():
            base = AllplanGeo.Polyline3D()
            base += AllplanGeo.Point3D(-self.width*0.5, -self.height*0.5, 0)
            base += AllplanGeo.Point3D(self.width*0.5, -self.height*0.5, 0)
            base += AllplanGeo.Point3D(self.width*0.5, self.height*0.5, 0)
            base += AllplanGeo.Point3D(-self.width*0.5, self.height*0.5, 0)
            base += base.StartPoint
            if as_bspline:
                base = AllplanGeo.BSpline3D.CreatePolyline3D(base)
            return AllplanGeo.Transform(base, self.matrix)

    @property
    def axis_line(self):
        axis = AllplanGeo.Line3D(AllplanGeo.Point3D(self.center.X, self.center.Y, 0),
                                 AllplanGeo.Vector3D(0, 0, self.length))
        return AllplanGeo.Transform(axis, self.matrix)

    def box_axis(self, cover=0):
        return AllplanGeo.AxisPlacement3D(AllplanGeo.Point3D(-self.width * 0.5 - cover, - self.height * 0.5 - cover, self.center_Z),
                                          AllplanGeo.Vector3D(1, 0, 0),
                                          AllplanGeo.Vector3D(0, 0, self.length))

    def get_hole_geo_with_cover(self, cover):
        """
        Method returns BRep3D object
        :param cover:       float - extension of width and height for reinforcement cut
        :return:            NemAll_Python_Geometry.BRep3D - geometry object
        """
        if self.is_valid():
            brep_hole = AllplanGeo.BRep3D.CreateCuboid(self.box_axis(cover),
                                                       self.width + 2 * cover,
                                                       self.height + 2 * cover, self.length)
            brep_hole = AllplanGeo.Transform(brep_hole, self.matrix)
            return brep_hole
        raise WrongParameterException(f"Hole Sizes should be greater than 0. Actual width is {self.width} actual height is {self.height}")

    def get_hole_geo_with_cover_full_depth(self, cover):
        """
        Method returns BRep3D object
        :param cover:       float - extension of width and height for reinforcement cut
        :return:            NemAll_Python_Geometry.BRep3D - geometry object
        """
        if self.is_valid():
            box_axis = AllplanGeo.AxisPlacement3D(AllplanGeo.Point3D(-self.width * 0.5 - cover, - self.height * 0.5 - cover, 0),
                                                  AllplanGeo.Vector3D(1, 0, 0),
                                                  AllplanGeo.Vector3D(0, 0, self.length + self.depth))
            brep_hole = AllplanGeo.BRep3D.CreateCuboid(box_axis,
                                                       self.width + 2 * cover,
                                                       self.height + 2 * cover, self.length + self.depth)
            brep_hole = AllplanGeo.Transform(brep_hole, self.matrix)
            return brep_hole
        raise WrongParameterException(f"Hole Sizes should be greater than 0. Actual width is {self.width} actual height is {self.height}")

    def get_coord_range(self, cover=0):
        size_x = self.width + cover
        size_y = self.height + cover
        return AllplanGeo.Transform(AllplanGeo.Point3D(-0.5 * size_x, -0.5 * size_y, 0), self.matrix), \
               AllplanGeo.Transform(AllplanGeo.Point3D(0.5 * size_x, 0.5 * size_y, 0), self.matrix)

    def is_valid(self):
        """
        Check if hole object has correct parameters
        :return:    bool - True if object is correct
        """
        if self.width * self.height > 0:
            return True
        return False


class RoundHoleFree(RoundHole, DimensionsInterface):
    def __init__(self, hole_d, number, length, center_Z, hole_bot=0, angle=0, angleXY=90, matrix=AllplanGeo.Matrix3D()):
        super().__init__(hole_d, hole_bot, number, length, center_Z, angle, angleXY)
        self._matrix = None
        self.matrix = matrix
        self.number = number

    @property
    def matrix(self):
        return self._matrix

    @matrix.setter
    def matrix(self, value):
        self._matrix = value

    def get_supplemental_geo(self, offset, angle=0, overlap=100, count = 1, step = 0):
        mat = AllplanGeo.Matrix3D(self.matrix)
        mat.Reverse()
        llist = AllplanGeo.Line3DList()
        add_overlap = step * (count - 1)
        for c in range(count):
            ps, pe = self.get_coord_range(offset)
            ps = AllplanGeo.Transform(ps, mat)
            pe = AllplanGeo.Transform(pe, mat)

            line1 = AllplanGeo.Line3D(ps, AllplanGeo.Point3D(ps.X, pe.Y, ps.Z))
            line1.TrimStart(-(overlap + add_overlap))
            line1.TrimEnd(-(overlap + add_overlap))
            alpha = angle
            for i in range(4):
                line = AllplanGeo.Rotate(line1, AllplanGeo.Point2D(), AllplanGeo.Angle(alpha))
                llist.append(AllplanGeo.Transform(line, self.matrix))
                alpha += math.pi / 2
            offset += step
            add_overlap -= step
        return llist

    def GetProjectionDims(self, proj_name):
        dim_data = DimLineData()
        dummy_offs_vec = AllplanGeo.Vector2D()
        dummy_dir_vec = AllplanGeo.Vector2D()

        # ---------- X projection ----------
        dim_points = AllplanGeo.Point3DList()
        for pnt in [AllplanGeo.Point3D(-0.5*self.diameter, 0, 0),
                    AllplanGeo.Point3D(0.5 * self.diameter, 0, 0)]:
            dim_points.append(AllplanGeo.Transform(pnt, self.matrix))

        dim_data.push_back(dim_points, dummy_offs_vec, dummy_dir_vec)

        # ---------- Y projection ----------
        dim_points = AllplanGeo.Point3DList()
        for pnt in [AllplanGeo.Point3D(0, -0.5*self.diameter, 0),
                    AllplanGeo.Point3D(0, 0.5 * self.diameter, 0)]:
            dim_points.append(AllplanGeo.Transform(pnt, self.matrix))

        dim_data.push_back(dim_points, dummy_offs_vec, dummy_dir_vec)

        return dim_data

    def GetProjectionElevations(self, proj_name):
        pass


class RectangularHoleFree(RectangularHole, DimensionsInterface):
    def __init__(self, width, height, hole_bot, number, length, center_Z, angle,  angleXY=90, matrix=AllplanGeo.Matrix3D()):
        super().__init__(width, height, hole_bot, number, length, center_Z, angle, angleXY)
        self._matrix = None
        self.matrix = matrix
        self.number = number

    @property
    def matrix(self):
        return self._matrix

    @matrix.setter
    def matrix(self, value):
        self._matrix = value

    def get_supplemental_geo(self, offset, angle=0, length=600, count = 1, step = 0):
        mat = AllplanGeo.Matrix3D(self.matrix)
        mat.Reverse()
        llist = AllplanGeo.Line3DList()
        for i in range(count):
            ps, _ = self.get_coord_range((offset + step * i) / math.sin(angle))
            ps = AllplanGeo.Transform(ps, mat)
            vec = AllplanGeo.Vector3D(0.5*length, 0, 0)
            axis = AllplanGeo.Axis3D(ps, AllplanGeo.Vector3D(0, 0, 1000))
            lvec = AllplanGeo.Rotate(vec, axis, AllplanGeo.Angle(math.pi/2 + angle))
            rvec = AllplanGeo.Rotate(vec, axis, AllplanGeo.Angle(-angle))
            bar_s = ps + rvec
            bar_e = ps + lvec

            lbot_line = AllplanGeo.Line3D(bar_s, bar_e)
            ltop_line = AllplanGeo.Mirror(lbot_line, AllplanGeo.Plane3D(AllplanGeo.Point3D(),
                                                                    AllplanGeo.Vector3D(0, 1, 0)))
            rbot_line = AllplanGeo.Mirror(lbot_line, AllplanGeo.Plane3D(AllplanGeo.Point3D(),
                                                                    AllplanGeo.Vector3D(1, 0, 0)))
            rtop_line = AllplanGeo.Mirror(rbot_line, AllplanGeo.Plane3D(AllplanGeo.Point3D(),
                                                                    AllplanGeo.Vector3D(0, 1, 0)))
            for line in [lbot_line, ltop_line, rbot_line, rtop_line]:
                llist.append(AllplanGeo.Transform(line, self.matrix))

        return llist


    def GetProjectionDims(self, proj_name):
        dim_data = DimLineData()
        dummy_offs_vec = AllplanGeo.Vector2D()
        dummy_dir_vec = AllplanGeo.Vector2D()

        # ---------- X projection ----------
        dim_points = AllplanGeo.Point3DList()
        for pnt in [AllplanGeo.Point3D(-0.5*self.width, 0, 0),
                    AllplanGeo.Point3D(0.5*self.width, 0, 0)]:
            dim_points.append(AllplanGeo.Transform(pnt, self.matrix))

        dim_data.push_back(dim_points, dummy_offs_vec, dummy_dir_vec)

        # ---------- Y projection ----------
        dim_points = AllplanGeo.Point3DList()
        for pnt in [AllplanGeo.Point3D(0, -0.5*self.height, 0),
                    AllplanGeo.Point3D(0, 0.5*self.height, 0)]:
            dim_points.append(AllplanGeo.Transform(pnt, self.matrix))

        dim_data.push_back(dim_points, dummy_offs_vec, dummy_dir_vec)

        return dim_data

    def GetProjectionElevations(self, proj_name):
        pass
