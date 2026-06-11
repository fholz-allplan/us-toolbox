# Initial development – Allbau Software GmbH, http://www.allplan-tools.de
import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_Reinforcement as AllplanReinf
import NemAll_Python_IFW_ElementAdapter as AllplanElementAdapter

from ..CommonReinforcement.ShapeTools import get_shape_from_polyline
from ..CommonReinforcement.ShapeTools import get_shapes_from_brep
from ..CommonReinforcement.ShapeTools import check_rebar_segment_length
from ..CommonReinforcement.ShapeTools import intersect_bar_poly_with_surf
from ..CommonReinforcement.ShapeTools import ShapePosGenerator

import AllbauLibrary.StdReinfShapeBuilder.LinearBarPlacementBuilder as LinearBarBuilder


def create_placement_from_polylines(polylines_list, d, steel_grade, concrete_grade, distance_vector, pos_gen=None):
    if not polylines_list:
        return

    shape = get_shape_from_polyline(polylines_list[0], d, steel_grade, concrete_grade)

    if len(polylines_list) == 1:
        return single_placement(shape)

    # Генератор номеров позиций
    pos = 1
    if pos_gen is not None:
        pos = pos_gen.gen_next(shape)

    return LinearBarBuilder.create_linear_bar_placement_from_by_dist_count(
        pos,
        shape,
        polylines_list[0][0],
        polylines_list[-1][0],
        -shape.GetDiameter() / 2,
        distance_vector.GetLength(),
        len(polylines_list),
        False)


def get_cuted_bar_placements(bar_base, d, steel_grade, concrete_grade, surf, min_segment=None, pos_gen=None):
    """
    TODO
    :param bar_base:
    :param d:
    :param steel_grade:
    :param concrete_grade:
    :param surf:
    :param min_segment:
    :return:
    """
    cut_result = intersect_bar_poly_with_surf(bar_base, surf)
    placements = list()
    for shape in get_shapes_from_brep(cut_result, d, steel_grade, concrete_grade):
        if min_segment is not None:
            check_rebar = check_rebar_segment_length(shape, min_segment)
        if check_rebar is not False:
            placements.append(single_placement(shape, pos_gen))
    return placements


def single_placement(shape, pos_gen=None):
    """
    Function returns single shape placement
    :param shape:
    :return:
    """
    # Генератор номеров позиций
    pos = 1
    if pos_gen is not None:
        pos = pos_gen.gen_next(shape)

    return AllplanReinf.BarPlacement(
        pos,
        1,
        AllplanGeo.Vector3D(),
        AllplanGeo.Point3D(),
        AllplanGeo.Point3D(),
        shape)


def calc_real_distance_vector(line, d, cover_start, cover_end, distance):
    length_vec = line.GetVector()
    real_dist = calc_real_distance(
        length_vec.GetLength(),
        d,
        cover_start,
        cover_end,
        distance)

    return length_vec * real_dist/length_vec.GetLength()


def calc_real_distance(length, d, cover_start, cover_end, distance):
    """
    Returns real distance equal or less then then given in accordance of given covers
    :param length:
    :param cover_start:
    :param cover_end:
    :param distance:
    :return:
    """

    clear_len = length - cover_start - cover_end - d
    if clear_len <= 0:
        return 0

    if clear_len <= distance:
        return clear_len

    try:
        if clear_len % distance == 0:
            return distance
    except ZeroDivisionError:
        return 0

    else:
        part_number = clear_len // distance + 1
        return clear_len/part_number


class SurfaceBasedPlacementBuilder:
    """
    Построитель размещений заданой формы ограниченных поверхностью.
    Поверхность определяется основанием и линией выдавливания
    В поверхности допускаются отверстия. Окончательная форма
    стержня определяется как результат пересечения плоскости
    ограниченной точками формы и поверхностью.
    Предполагается, что заданная форма уже находится в точке
    начала размещеня.
    """
    def __init__(self):
        self._bar_poly = None
        self._d = None
        self._steel_grade = None
        self._concrete_grade = None
        self._base_surface = None
        self._placement_length = None
        self._distance_vector = None
        self._holes = None


class RPosEnumerator:
    """
    Класс - предоставляет простой менеджер номеров позиций
    Хранит словарь установленных позиций. Предоставляет метод генерации
    следующего порядкового номера для переданной гибочной формы и компаратору.
    Предоставляет возможность поиска номера позиции среди ранее установленных
    по переданной форме стержня и компаратору.
    """
    _last_pos = 0
    _shapes_dict = dict()

    def __init__(self, document):
        self.doc = document
        self.trace = False
        __class__._shapes_dict.clear()
        __class__._last_pos = AllplanReinf.ReinforcementUtil.GetNextBarPositionNumber(self.doc)
        self.last = 0

    def next(self, shape, comp=None):
        pos_num = __class__._last_pos
        __class__._last_pos += 1
        return pos_num

    def _register_new(self, shape):
        pos_num = self.current_free()
        __class__._shapes_dict[shape] = pos_num
        self.last = pos_num
        __class__._last_pos += 1
        return pos_num

    def current_free(self):
        return __class__._last_pos

    def get_shapes_dict(self):
        return __class__._shapes_dict

    def get_shape_pos(self, shape, comp):
        pos_num = None
        if comp:
            try:
                registered_shape = next(known_shape for known_shape in __class__._shapes_dict.keys()
                                        if comp(shape, known_shape))
                pos_num = __class__._shapes_dict[registered_shape]
            except StopIteration:
                pos_num = None
        elif shape in __class__._shapes_dict.keys():
            # Если переданная форма уже зарегистрирована то отдать ее номер
            pos_num = __class__._shapes_dict[shape]

        return pos_num

    def clear(self):
        __class__._shapes_dict.clear()
        __class__._last_pos = AllplanReinf.ReinforcementUtil.GetNextBarPositionNumber(self.doc)
        self.last = 0

    def __str__(self):
        descr = '<' + __class__.__name__ + '>' + \
                '\n\t[' + \
                f'\n\tNext bar position: {self.current_free()}' + \
                '\n\t]'
        return descr


if __name__ == '__main__':
    print(calc_real_distance(3110, 10, 50, 50, 200))
    print(calc_real_distance_vector(AllplanGeo.Line3D(0, 0, 0, 1000, 0, 0),
                                    12,
                                    44,
                                    44,
                                    100))
