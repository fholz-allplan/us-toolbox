import NemAll_Python_Geometry as AllplanGeo

from ..Manhole.ManholeFunc import *
from ..Manhole.ManholeExceptions import WrongParameterException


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
    length = 10000

    @staticmethod
    def set_length(value):
        __class__.length = value

    def __init__(self, hole_bot, angle, angleXY=90):
        """
        Constructor
        :param hole_bot:        float - bottom level of the hole
        :param angle:           float - angle(deg) around global Z axis
        :param angleXY:         float - angle(deg) around global X axis
        """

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

    def __init__(self, hole_d, hole_bot, angle, angleXY=90):
        """
        Constructor
        :param hole_d:          float - hole diameter
        :param hole_bot:        float - bottom level of the hole
        :param angle:           float - angle(deg) around global Z axis
        :param angleXY:         float - angle(deg) around global X axis
        """
        super().__init__(hole_bot, angle, angleXY)

        self.__d = 0
        self.diameter = hole_d

    def __repr__(self):
        """
        General object info
        """
        description = '<%s>\n' \
                      '   bottom_level          = %s\n' \
                      '   angle                 = %s\n' \
                      '   angleXY               = %s\n' \
                      '   diameter              = %s\n' \
                      % (self.__class__.__name__,
                         self.bottom_level,
                         self.angle,
                         self.angleXY,
                         self.diameter)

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
            brep_hole = create_cylinder(AllplanGeo.Point3D(self.center.X, self.center.Y, 0),
                                        self.diameter, self.length)
            return AllplanGeo.Transform(brep_hole, self.matrix)
        raise WrongParameterException(f"Hole diameter should be greater than 0. Actual value is {self.diameter}")

    @property
    def axis_placement_object(self):
        axis = AllplanGeo.Line3D(self.center, AllplanGeo.Vector3D(0, 0, self.length))
        return AllplanGeo.Transform(axis, self.matrix)

    def get_hole_geo_with_cover(self, cover):
        """
        Method returns BRep3D object
        :param cover:       float - radius extension for reinforcement cut
        :return:            NemAll_Python_Geometry.BRep3D - geometry object
        """

        if self.is_valid():
            brep_hole = create_cylinder(AllplanGeo.Point3D(self.center.X, self.center.Y, 0),
                                        self.diameter + 2*cover, self.length)
            return AllplanGeo.Transform(brep_hole, self.matrix)
        raise WrongParameterException(f"Hole diameter should be greater than 0. Actual value is {self.diameter}")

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

    def __init__(self, width, height, hole_bot, angle, angleXY=90):
        """
        Constructor
        :param width:           float - hole width
        :param height:          float - hole height
        :param hole_bot:        float - bottom level of the hole
        :param angle:           float - angle(deg) around global Z axis
        :param angleXY:         float - angle(deg) around global X axis
        """
        super().__init__(hole_bot, angle, angleXY)

        self.__width = 0
        self.__height = 0
        self.width = width
        self.height = height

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
                      % (self.__class__.__name__,
                         self.bottom_level,
                         self.angle,
                         self.angleXY,
                         self.width,
                         self.height)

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

    @property
    def axis_line(self):
        axis = AllplanGeo.Line3D(AllplanGeo.Point3D(self.center.X, self.center.Y, 0),
                                 AllplanGeo.Vector3D(0, 0, self.length))
        return AllplanGeo.Transform(axis, self.matrix)


    def box_axis(self, cover=0):
        return AllplanGeo.AxisPlacement3D(AllplanGeo.Point3D(-self.width * 0.5 - cover, - self.height * 0.5 - cover, 0),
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

    def is_valid(self):
        """
        Check if hole object has correct parameters
        :return:    bool - True if object is correct
        """
        if self.width * self.height > 0:
            return True
        return False


class RoundHoleFree(RoundHole):
    def __init__(self, hole_d, hole_bot=0, angle=0, angleXY=90, matrix=AllplanGeo.Matrix3D()):
        super().__init__(hole_d, hole_bot, angle, angleXY)
        self._matrix = None
        self.matrix = matrix

    @property
    def matrix(self):
        return self._matrix

    @matrix.setter
    def matrix(self, value):
        self._matrix = value


class RectangularHoleFree(RectangularHole):
    def __init__(self, width, height, hole_bot, angle, angleXY=90,  matrix=AllplanGeo.Matrix3D()):
        super().__init__(width, height, hole_bot, angle, angleXY)
        self._matrix = None
        self.matrix = matrix

    @property
    def matrix(self):
        return self._matrix

    @matrix.setter
    def matrix(self, value):
        self._matrix = value