# Initial development – Allbau Software GmbH, http://www.allplan-tools.de
from enum import IntEnum
from pprint import pprint
from itertools import groupby

import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_Reinforcement as AllplanReinf

from AllbauLibrary.StdReinfShapeBuilder.RotationAngles import RotationAngles
from AllbauLibrary.StdReinfShapeBuilder.ConcreteCoverProperties import ConcreteCoverProperties
from AllbauLibrary.StdReinfShapeBuilder.ReinforcementShapeProperties import ReinforcementShapeProperties

import AllbauLibrary.StdReinfShapeBuilder.GeneralReinfShapeBuilder as GeneralShapeBuilder
import AllbauLibrary.StdReinfShapeBuilder.LinearBarPlacementBuilder as LinearBarBuilder

from ..CommonGeometry.Holes import *
from ..CommonReinforcement.ShapeTools import check_poly_segment_length
from ..CommonReinforcement.ShapeTools import get_bending_roller
from ..CommonReinforcement.PlacementTools import calc_real_distance
from ..CommonReinforcement.PlacementTools import RPosEnumerator
from ..CommonGeometry.MatrixProviders import check_matrix3D_compatibility
from ..CommonReinforcement.ShapeTools import intersect_bar_poly_with_surf
from ..CommonReinforcement.ShapeTools import extract_shape_lines
from ..CommonReinforcement.ShapeTools import shape_by_len_comp



class eDir(IntEnum):
    X = 0
    Y = 1

    @staticmethod
    def invert(eDir_value):
        if eDir_value == eDir.X:
            return eDir.Y
        else:
            return eDir.X


class RectBarPlacement:
    """
    Represents bar placement inside rectangle.
    """

    def __init__(self, x_len, y_len):
        self.reinf_ele_list = []
        self.shape_list = []
        self.concrete_grade = 0
        self.steel_grade = 0
        self.com_prop = AllplanBaseElements.CommonProperties()

        # ------ private fields ------
        self._matrix = AllplanGeo.Matrix3D()
        self._len = [0, 0]
        self._D = [0, 0]
        self._step = [0, 0]
        self._bar_cover = [[0, 0], [0, 0]]
        self._placement_cover = [[0, 0], [0, 0]]
        self._zplacement_cover = 0
        self._shapes = [None, None]
        self._bot_dir = eDir.X
        self.adjust_distance = True
        self.min_rebar_segment = 50

        self.x_len = x_len
        self.y_len = y_len

    def create_reinforcement(self):
        self._create_dir_placement(eDir.X)
        self._create_dir_placement(eDir.Y)

        placements = []
        for placement in self.reinf_ele_list:
            assert isinstance(placement, AllplanReinf.BarPlacement)
            placements.append(placement.Transform(self.matrix))
        return self.reinf_ele_list

    def get_d(self, direction):
        return self._D[direction]

    def _create_dir_placement(self, direction):

        s_pnt = AllplanGeo.Point3D()
        e_pnt = AllplanGeo.Point3D(0, self.y_len, 0) if direction == eDir.Y else AllplanGeo.Point3D(self.x_len, 0, 0)

        self.reinf_ele_list.append(
            LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(1, self.shapes[direction],
                                                                         s_pnt,
                                                                         e_pnt,
                                                                         self._placement_cover[direction][0],
                                                                         self._placement_cover[direction][1],
                                                                         self._step[direction])
        )
        self.reinf_ele_list[-1].SetCommonProperties(self.com_prop)

    @property
    def x_len(self):
        return self._len[eDir.X]

    @x_len.setter
    def x_len(self, value):
        self._len[eDir.X] = abs(value)

    @property
    def y_len(self):
        return self._len[eDir.Y]

    @y_len.setter
    def y_len(self, value):
        self._len[eDir.Y] = abs(value)

    @property
    def d_x(self):
        return self._D[eDir.X]

    @d_x.setter
    def d_x(self, value):
        self._D[eDir.X] = value

    @property
    def d_y(self):
        return self._D[eDir.Y]

    @d_y.setter
    def d_y(self, value):
        self._D[eDir.Y] = value

    @property
    def step_x(self):
        return self._step[eDir.X]

    @step_x.setter
    def step_x(self, value):
        if value <= 0:
            raise ValueError('distance must be greater than 0')
        self._step[eDir.X] = value

    @property
    def step_y(self):
        return self._step[eDir.Y]

    @step_y.setter
    def step_y(self, value):
        if value <= 0:
            raise ValueError('distance must be greater than 0')
        self._step[eDir.Y] = value

    @property
    def matrix(self):
        return self._matrix

    @matrix.setter
    def matrix(self, value):
        assert isinstance(value, AllplanGeo.Matrix3D)
        self._matrix = value

    @property
    def bar_cover(self):
        return self._bar_cover

    @property
    def x_bar_cover(self):
        return self._bar_cover[eDir.X][0], self._bar_cover[eDir.X][1]

    @x_bar_cover.setter
    def x_bar_cover(self, value):
        self._bar_cover[eDir.X] = value[0:2]

    @property
    def y_bar_cover(self):
        return self._bar_cover[eDir.Y][0], self._bar_cover[eDir.Y][1]

    @y_bar_cover.setter
    def y_bar_cover(self, value):
        self._bar_cover[eDir.Y] = value[0:2]

    @property
    def x_placement_cover(self):
        return self._placement_cover[eDir.X][0], self._placement_cover[eDir.X][1]

    @x_placement_cover.setter
    def x_placement_cover(self, value):
        self._placement_cover[eDir.X] = value[0:2]

    @property
    def y_placement_cover(self):
        return self._placement_cover[eDir.Y][0], self._placement_cover[eDir.Y][1]

    @y_placement_cover.setter
    def y_placement_cover(self, value):
        self._placement_cover[eDir.Y] = value[0:2]

    @property
    def z_cover(self):
        return self._zplacement_cover

    @z_cover.setter
    def z_cover(self, value):
        self._zplacement_cover = value

    @property
    def bot_dir(self):
        return self._bot_dir

    @bot_dir.setter
    def bot_dir(self, value):
        if value in [0, 1]:
            self._bot_dir = value
        else:
            raise ValueError(f'Bad value {value}. Acceptable values: {eDir.X, eDir.Y}')

    @property
    def x_shape(self):
        if not self._shapes[eDir.X]:
            self._shapes[eDir.X] = self.__standard_shape(eDir.X)
        return self._shapes[eDir.X]

    @property
    def y_shape(self):
        if not self._shapes[eDir.Y]:
            self._shapes[eDir.Y] = self.__standard_shape(eDir.Y)
        return self._shapes[eDir.Y]

    @property
    def shapes(self):
        return self.x_shape, self.y_shape

    def __standard_shape(self, direction):
        ang_dict = {eDir.X: RotationAngles(90, 0, 90),
                    eDir.Y: RotationAngles(90, 0, 0)}

        model_angles = ang_dict[direction]
        d = self._D[direction]

        shape_props = ReinforcementShapeProperties.rebar(d, get_bending_roller(self.steel_grade, d),
                                                         self.steel_grade, self.concrete_grade,
                                                         AllplanReinf.BendingShapeType.LongitudinalBar)

        bot_cover = self.z_cover
        if self.bot_dir != direction:
            bot_cover += self._D[eDir.X if direction == eDir.Y else eDir.Y]

        concrete_cover_props = ConcreteCoverProperties.left_right_bottom(self._bar_cover[direction][0],
                                                                         self._bar_cover[direction][1],
                                                                         bot_cover)

        len_dict = {eDir.X: self._len[eDir.Y],
                    eDir.Y: self._len[eDir.X]}

        shape = GeneralShapeBuilder.create_longitudinal_shape_with_hooks(len_dict[direction],
                                                                         model_angles,
                                                                         shape_props,
                                                                         concrete_cover_props,
                                                                         start_hook=-1,
                                                                         end_hook=-1)
        return shape

    def _adjust_distance(self, direction):
        return round(calc_real_distance(self._len[direction],
                                        self._D[direction],
                                        self._placement_cover[direction][0],
                                        self._placement_cover[direction][1],
                                        self._step[direction]), 9)


class RectBarPlacementWithHoles(RectBarPlacement):
    ii = 0
    def __init__(self, x_len, y_len, matrix=AllplanGeo.Matrix3D(), hole_cover=20):
        super().__init__(x_len, y_len)
        self.hole_list = []
        self.reinf_ele_list = []
        self.matrix = matrix
        self.hole_cover = hole_cover
        self.consider_replacement_bars = False
        self.replacement_bars_multiplier = 1
        self.pos_enumerator = None
        self.concrete_distance = dict()

        self._placement_polygon = None

    def __str__(self):
        descr = '<' + __class__.__name__ + '>[\n' + \
                f'\tadjust_distance: {self.adjust_distance}\n' + \
                '\t' + '_'*30 + '\n' +\
                '\tX Direction{\n' + \
                f'\tlength:          {self.x_len}\n' + \
                f'\td:               {self.d_x}\n' + \
                f'\tstep:            {self.step_x}\n' + \
                f'\tcover at ends:   {self.x_bar_cover}\n' + \
                f'\tplacement cover: {self.x_placement_cover}\n' + \
                '\t}\n' + \
                '\t' + '_' * 30 + '\n' + \
                '\tY Direction{\n' + \
                f'\tlength:          {self.y_len}\n' + \
                f'\td:               {self.d_y}\n' + \
                f'\tstep:            {self.step_y}\n' + \
                f'\tcover at ends:   {self.y_bar_cover}\n' + \
                f'\tplacement cover: {self.y_placement_cover}\n' + \
                '\t}\n' + \
                ']'
        return descr

    def set_pos_enumerator(self, pos_manager):
        self.pos_enumerator = pos_manager

    def add_hole(self, hole, concrete_disance, for_test=False):
        self.concrete_distance[hole] = concrete_disance
        self.for_test = for_test
        self.hole_list.append(hole)

    def set_matrix(self, matrix):
        self.matrix = matrix

    def set_size(self, size_x, size_y):
        self.x_len = size_x
        self.y_len = size_y

    def _build_placement_polygon(self):
        self.placement_polygon = PlacementPolygon()
        self.placement_polygon.matrix = self.matrix
        self.placement_polygon.bar_cover = self._bar_cover
        self.placement_polygon.pl_cover = self._placement_cover
        self.placement_polygon.hole_cover = self.hole_cover
        self.placement_polygon.d_x = self.d_x
        self.placement_polygon.d_y = self.d_y
        self.placement_polygon.z_cover = self.z_cover
        if self.adjust_distance:
            self._step = [self._adjust_distance(direction) for direction in (eDir.X, eDir.Y)]

        self.placement_polygon.step = self._step

        poly = AllplanGeo.Polyline3D()
        poly += AllplanGeo.Point3D()
        poly += AllplanGeo.Point3D(self.x_len, 0, 0)
        poly += AllplanGeo.Point3D(self.x_len, self.y_len, 0)
        poly += AllplanGeo.Point3D(0, self.y_len, 0)
        poly += poly.StartPoint

        self.placement_polygon.add_border(poly)

        for hole in self.hole_list:
            self.placement_polygon.add_hole(hole, self.concrete_distance, self._bot_dir, self.for_test)
            #self.placement_polygon.add_hole(hole)

    def create_reinforcement(self, direction=None):
        """
        TODO Description
        :param direction:
        :return:
        """
        reinf_list = []

        self._build_placement_polygon()
        self.reinf_ele_list.clear()

        if direction is None:
            reinf_list.extend(self.get_placements(eDir.X))
            reinf_list.extend(self.get_placements(eDir.Y))

            if self.consider_replacement_bars:
                reinf_list.extend(self.add_replacement_steel(eDir.X))
                reinf_list.extend(self.add_replacement_steel(eDir.Y))
        else:
            reinf_list.extend(self.get_placements(direction))
            if self.consider_replacement_bars:
                reinf_list.extend(self.add_replacement_steel(direction))

        self.reinf_ele_list.extend(reinf_list)

        return self.reinf_ele_list

    def get_placements(self, direction):
        """
        Creates placements for gived direction
        :param direction:         enum - direction
        :return:                  list of placements
        """
        placements = []
        pl_data = self.placement_polygon.placement_data_x if direction == eDir.X else self.placement_polygon.placement_data_y

        for data in pl_data:
            placement = self.create_placement_from_data(data, direction)
            if placement:
                #placement.Move(AllplanGeo.Vector3D(0, 0, 400))
                placements.append(placement)


        return placements

    def cover_transform_vector(self, direction):
        addition = 0.5*self.get_d(direction)
        if direction != self.bot_dir:
            addition += self._D[self.bot_dir]
        trans_vec = AllplanGeo.Vector3D(0, 0, self.z_cover + addition)
        trans_vec = AllplanGeo.Transform(trans_vec, self.matrix)
        return trans_vec

    def create_placement_from_data(self, data, direction):
        if data['bar_cnt'] == 1:
            placement = self._single_placement(data)
        else:
            placement = self._linear_placement(data)

        if placement is not None:
            placement.Transform(self.matrix)
            placement.Move(self.cover_transform_vector(direction))
            return placement

    def get_bar_coords(self, direction):
        return self.placement_polygon.bar_coords[direction]

    def get_cut_bar_indexes(self, direction):
        return self.placement_polygon.cut_bar_indexes[direction]

    def get_cut_bars_by_holes(self, direction):
        assert isinstance(direction, eDir)
        result = dict()
        # Получить координаты обрезанных стержней для направления
        bar_coords = self.get_bar_coords(direction)
        cut_bar_indexes = self.get_cut_bar_indexes(direction)

        # Распределить какие стержни к какому отверстию относятся
        for hole in self.hole_list:
            coord_range = self.get_hole_coord_range(hole, direction)

            index_list = [i for i in cut_bar_indexes
                          if coord_range[0] <= bar_coords[i] <= coord_range[1]]

            result[hole] = index_list

        return result

    def get_hole_coord_range(self, hole, direction):
        ps, pe = hole.get_coord_range(cover=self.hole_cover)
        # Привести точки к координатам базового полигона
        ps = AllplanGeo.Transform(ps, self.placement_polygon.re_matrix)
        pe = AllplanGeo.Transform(pe, self.placement_polygon.re_matrix)

        return ps.GetCoords()[direction], pe.GetCoords()[direction]

    def add_replacement_steel(self, direction):
        replacements_list = []

        hole_cuts = self.get_cut_bars_by_holes(direction)
        if all(hasattr(hole, 'repl') for hole in self.hole_list):
            return self._add_per_hole_replacement_steel(direction, hole_cuts)

        holes_ranges = list()
        for hole in hole_cuts.keys():
            holes_ranges.append(self.get_hole_coord_range(hole, direction))

        repl_coords_list = calc_replacement_coords(self.get_bar_coords(direction),
                                                   self.get_cut_bars_by_holes(direction),
                                                   holes_ranges,
                                                   self.get_cut_bar_indexes(direction),
                                                   self.replacement_bars_multiplier)

        for coord in repl_coords_list:
            replacements_list.append(self.insert_replacement_bar(direction, coord))

        return replacements_list

    def _hole_extent(self, hole, direction):
        """Sorted (min, max) of the opening itself (no cover) along `direction` in placement coordinates."""
        ps, pe = hole.get_coord_range(cover=0)
        ps = AllplanGeo.Transform(ps, self.placement_polygon.re_matrix)
        pe = AllplanGeo.Transform(pe, self.placement_polygon.re_matrix)
        values = (ps.GetCoords()[direction], pe.GetCoords()[direction])
        return min(values), max(values)

    def _add_per_hole_replacement_steel(self, direction, hole_cuts):
        """
        Replacement bars from each opening's own settings: `qty` bars on each side of the opening,
        midway between main bars, full length or limited to the opening plus `proj` at each end.
        """
        along = eDir.invert(direction)
        poly = self.placement_polygon
        along_min, along_max = (poly.min_y, poly.max_y) if direction == eDir.X else (poly.min_x, poly.max_x)
        bar_start = along_min + self._bar_cover[direction][0]
        bar_end = along_max - self._bar_cover[direction][1]

        ranges = {hole: tuple(sorted(self.get_hole_coord_range(hole, direction))) for hole in self.hole_list}
        along_ranges = {hole: tuple(sorted(self.get_hole_coord_range(hole, along))) for hole in self.hole_list}
        used = set()
        result = []
        for hole, cut_indexes in hole_cuts.items():
            repl = getattr(hole, 'repl', None)
            if not cut_indexes or not repl or repl['qty'] < 1:
                continue
            if repl['proj'] > 0:
                lo, hi = self._hole_extent(hole, along)
                seg = (max(bar_start, lo - repl['proj']), min(bar_end, hi + repl['proj']))
            else:
                seg = (bar_start, bar_end)

            def is_blocked(coord, seg=seg):
                return any(r[0] <= coord <= r[1] and along_ranges[h][0] < seg[1] and along_ranges[h][1] > seg[0]
                           for h, r in ranges.items())

            coords = side_replacement_positions(self.get_bar_coords(direction), ranges[hole],
                                                repl['qty'], is_blocked, used)
            for coord in coords:
                placement = self.insert_replacement_bar(direction, coord, seg if repl['proj'] > 0 else None)
                if placement is not None:
                    result.append(placement)
        return result

    def insert_replacement_bar(self, direction, coord, seg=None):
        if seg is not None:
            if direction == eDir.X:
                ps_coords, pe_coords = [coord, seg[0], 0], [coord, seg[1], 0]
            else:
                ps_coords, pe_coords = [seg[0], coord, 0], [seg[1], coord, 0]
            shape_line = AllplanGeo.Line3D(AllplanGeo.Point3D(*ps_coords), AllplanGeo.Point3D(*pe_coords))
            return self.create_placement_from_data(placement_data(direction, 1, shape_line, coord), direction)

        ps_coords, pe_coords = self.placement_polygon.get_base_line_coords(direction, coord)
        shape_line = AllplanGeo.Line3D(AllplanGeo.Point3D(*ps_coords),
                                       AllplanGeo.Point3D(*pe_coords))
        shape_line.TrimStart(self._bar_cover[direction][0])
        shape_line.TrimEnd(self._bar_cover[direction][1])
        pl_data = placement_data(direction, 1, shape_line, coord)

        return self.create_placement_from_data(pl_data, direction)

    def get_cut_bar_coords(self, direction):
        coords = self.get_bar_coords(direction)
        return [coords[i] for i in self.get_cut_bar_indexes(direction)]

    def _pos_nr(self, shape):
        if self.pos_enumerator:
            return self.pos_enumerator.next(shape, shape_by_len_comp)
        return 1

    def _single_placement(self, data):
        shape = self._get_shape_from_line(data)
        if shape:
            return AllplanReinf.BarPlacement(self._pos_nr(shape), 1, AllplanGeo.Vector3D(), AllplanGeo.Point3D(),
                                             AllplanGeo.Point3D(), shape)

    def _linear_placement(self, data):
        shape = self._get_shape_from_line(data)
        if data['direction'] == eDir.X:
            dir_vec = AllplanGeo.Vector3D(self.step_x, 0, 0)
        else:
            dir_vec = AllplanGeo.Vector3D(0, self.step_y, 0)
        start_point = AllplanGeo.Point3D()
        direction_point = start_point + dir_vec  # self._step[data['direction']]

        if shape:
            placement = LinearBarBuilder.create_linear_bar_placement_from_by_dist_count(
                self._pos_nr(shape),
                shape,
                start_point,
                direction_point,
                -self._D[data['direction']]/2,
                self._step[data['direction']],
                data['bar_cnt'],
                global_move=True)
            return placement

    def _get_shape_from_line(self, data):
        """
        Method creates linear bar shape from given line
        """
        direction = data['direction']
        bar_line = data['shape_line']
        d = self._D[direction]

        bendling_roller_list = AllplanUtil.VecDoubleList()

        dummy_profile = AllplanGeo.Polyline3D()
        dummy_profile += bar_line.StartPoint
        dummy_profile += bar_line.EndPoint

        dummy_profile = check_poly_segment_length(dummy_profile, self.min_rebar_segment)

        if dummy_profile:
            shape = AllplanReinf.BendingShape(dummy_profile,
                                              bendling_roller_list,
                                              d,
                                              self.steel_grade,
                                              self.concrete_grade,
                                              AllplanReinf.BendingShapeType.LongitudinalBar)

            return shape
        else:
            return None

    @property
    def placenent_polygon(self):
        if self._placement_polygon is None:
            self._build_placement_polygon()
        return self._placement_polygon

    def get_basic_shape_for_direction(self, direction):
        pos_len = self._len[eDir.invert(direction)] - self.bar_cover[direction][0] - self.bar_cover[direction][1]
        pl_data = placement_data(direction, 1,
                                 AllplanGeo.Line3D(0, 0, 0, pos_len, 0, 0),
                                 AllplanGeo.Point3D())
        shape = self._get_shape_from_line(pl_data)
        return shape


class PlacementPolygon:
    """
    Represents polygon for reinforcement bar placement
    """
    def __init__(self):
        self.model_ele_list = []
        self.matrix = AllplanGeo.Matrix3D()
        self._re_matrix = None
        self._border = None
        self._re_points = None
        self.hole_list = []
        self.com_prop = AllplanBaseElements.CommonProperties()
        self.polygon_geo = self._get_border_brep()
        self.bar_coords = dict()
        self.cut_bar_indexes = dict()
        # ----- Placement parameters -----
        self.bar_cover = [[30, 30], [30, 30]]
        self.pl_cover = [[50, 50], [50, 50]]
        self.step = [200, 100]
        self.hole_cover = 20
        self.d_x = 0
        self.d_y = 0
        self.z_cover = None

    def add_border(self, polyline):
        """
        Add polygon border
        :param polyline:    NemAll_Python_Geometry.Polyline3D - border of polygon
        :return:
        """
        assert isinstance(polyline, AllplanGeo.Polyline3D)
        if polyline.IsValid() and polyline.IsPlanar() and (polyline.StartPoint == polyline.EndPoint):
            self._border = polyline
            self.polygon_geo = AllplanGeo.Transform(self._get_border_brep(), self.matrix)
        else:
            raise ValueError("Bad Polyline")

    def add_hole(self, hole_obj, concrete_distance, bot_dir, for_test):
        """
        Add Hole object to hole list
        :param hole_obj:    Hole derived object
        :return:
        """
        if hole_obj.is_valid():
            # since concrete distance is dictionary of all distances,
            # we are interested in the one, responsible for current hole
            concrete_distance = concrete_distance[hole_obj]

            if check_matrix3D_compatibility(self.matrix, hole_obj.matrix):
                err, normal_vector = self.polygon_geo.GetFaceGeometry(0).GetNormalVector(AllplanGeo.Point2D(0, 0))
                normal_vector.Normalize(concrete_distance)
                bar_poly = AllplanGeo.Move(self.polygon_geo, normal_vector)

                intersecting = AllplanGeo.Intersecting(bar_poly, hole_obj.get_hole_geo_with_cover(self.hole_cover))
                # if recess_type == 2 ==> don't subtract reinforcement
                if (intersecting and hole_obj.recess_type == 1) or hole_obj.recess_type == 0:
                    # Если все ок то добавляем новое отверстие в список и перестраиваем геометрию
                    self.hole_list.append(hole_obj)
                    err, polygon_geo = AllplanGeo.MakeSubtraction(self.polygon_geo,
                                                                hole_obj.get_hole_geo_with_cover_full_depth(self.hole_cover))
                    if not err:
                        print(err)
                        self.polygon_geo = polygon_geo
            else:
                print("Incompatible hole orientation")

    def is_valid(self):
        return self.polygon_geo is not None

    def _get_border_brep(self):
        """
        Return basic polygon bounded with border polyline
        :return:
        """
        if self._border:
            err, brep_poly = AllplanGeo.CreatePlanarBRep3D([self._border])
            if not err:
                return brep_poly

    def get_placement_polygon(self):
        """
        Returns objects of placement polygon
        :return:
        """
        if self.polygon_geo:
            _, polyhedron = AllplanGeo.CreatePolyhedron(self.polygon_geo, AllplanGeo.ApproximationSettings(
                AllplanGeo.eApproximationSettingsType.ASET_BREP_TESSELATION, 0.5))
            self.model_ele_list.append(
                AllplanBasisElements.ModelElement3D(self.com_prop, polyhedron)
            )
            # self.model_ele_list.append(
            #     AllplanBasisElements.ModelElement3D(self.com_prop, self.polygon_geo)
            # )
            return self.model_ele_list

    def get_base_line_coords(self, direction, cur_coord):
        if direction == eDir.X:
            ps_coords = [cur_coord, 0, 0]
            pe_coords = [cur_coord, self.y_len, 0]
        else:
            ps_coords = [0, cur_coord, 0]
            pe_coords = [self.x_len, cur_coord, 0]

        return ps_coords, pe_coords

    def _get_bar_lines(self, direction):

        # Приведение полигона к базовым координатам
        polygon = self.re_polygon

        # Контейнер для линий будущей арматуры
        placement_struct = []

        # Выборка исходных данных
        pl_cov_s = self.pl_cover[direction][0]
        pl_cov_e = self.pl_cover[direction][1]
        if direction == eDir.X:
            cur_coord = self.min_x + pl_cov_s + 0.5*self.d_x
            coord_end = self.min_x + self.x_len - pl_cov_e - 0.5*self.d_x
            add_coord = lambda x, :  [x, 0, 0]

        else:
            cur_coord = self.min_y + pl_cov_s + 0.5*self.d_y
            coord_end = self.min_y + self.y_len - pl_cov_e - 0.5*self.d_y
            add_coord = lambda y: [0, y, 0]

        ps_coords, pe_coords = self.get_base_line_coords(direction, cur_coord)

        # Подготовка словарей координат стержней
        self.bar_coords[direction] = list()
        self.cut_bar_indexes[direction] = list()

        # В цикле создаем имитации стержней и находим их пересечения с полигоном
        bar_index = 0
        while round(cur_coord, 3) <= coord_end + 0.005:  # <-- 0.005 - были проблемы с точностью

            # Подготовка базовой линии каждого стержня
            ps = AllplanGeo.Point3D(*ps_coords)
            pe = AllplanGeo.Point3D(*pe_coords)
            line = AllplanGeo.Line3D(ps, pe)

            # Проверка допустимой длины
            if line.GetVector().GetLength() > sum(self.bar_cover[direction]):
                line.TrimStart(self.bar_cover[direction][0])
                line.TrimEnd(self.bar_cover[direction][1])
            else:
                # Если линия слишком короткая то такой стрежень пропускаем
                cur_coord += self.step[direction]
                ps_coords = [coord + add for coord, add in zip(ps_coords, add_coord(self.step[direction]))]
                pe_coords = [coord + add for coord, add in zip(pe_coords, add_coord(self.step[direction]))]
                continue

            # Записать координаты стержня в словарь
            self.bar_coords[direction].append(cur_coord)

            # Получаем объект проверяемый на пересечение
            err, bar_brep = BRep_by_base_and_height(line, 16)

            # Результат пересечения
            err, brep_candidate = AllplanGeo.MakeIntersection(polygon, bar_brep)

            # Получение всех линий пересечения с контуром
            lines3d = self._extract_lines(brep_candidate)

            # Если вернулось больше чем одна линия или одна линия, но
            # ее длина меньше чем длина изначальной линии, значит
            # была обрезка и координату надо учесть в словаре обрезанных
            # стержней для соответствующего направления
            if len(lines3d) > 0 and (len(lines3d) > 1 or (round(lines3d[0].GetVector().GetLength(), 3) <
                                                          round(line.GetVector().GetLength(), 3))):
                self.cut_bar_indexes[direction].append(bar_index)
            # Добавляем все найденные линии будущих стержней в список
            placement_struct.extend(lines3d)

            # Переход к следующей линии стержня
            ps_coords = [coord + add for coord, add in zip(ps_coords, add_coord(self.step[direction]))]
            pe_coords = [coord + add for coord, add in zip(pe_coords, add_coord(self.step[direction]))]
            cur_coord += self.step[direction]
            bar_index += 1

        # Получаем множество длин будущих стержней
        len_set = set([line.GetVector().GetLength() for line in placement_struct])

        # Готовим словарь. Ключи - это длины стрежней. Значения - Итератор линиий соответствующей длины
        bar_len_dict = dict()
        for pos_len in len_set:
            # Создаем фильтрующую функцию
            lenfilter = LenFilter(pos_len)

            # Заполняем словарь профильтрованными итераторами
            bar_len_dict[pos_len] = filter(lenfilter, placement_struct)

        # Возвращаем данные для создания размещений стержней
        return self._get_placements_params(bar_len_dict, direction)

    def _extract_lines(self, brep):
        """
        Extracts all lines from given BRep
        :param brep:    NemAll_Python_Geometry.Brep3D - flat BRep
        :return:        list of NemAll_Python_Geometry.Line3D
        """
        assert isinstance(brep, AllplanGeo.BRep3D)
        ednge_cnt = brep.GetEdgeCount()
        lines = list()
        for i in range(ednge_cnt):
            edge_points = brep.GetEdgeGeometry(i).Get()[0]
            lines.append(AllplanGeo.Line3D(point3D_round(edge_points[0]), point3D_round(edge_points[1])))
        return lines


    def _get_placements_params(self, bar_len_dict, direction):
        """
        Returns data struct for Reinforcement placement creation
        :param bar_len_dict:        dict of lists
        :param direction:           enum placement direction
        :return: {'direction': ...,'bar_cnt': ..., 'shape_line': ..., 'start_pnt': ...}
        """
        result = []

        # Подготовка функции для проверки шага последовательности
        step_check = check_step(direction, self.step[direction])
        # В цикле обрабатываются списки линий одинаковой длины
        for key in bar_len_dict.keys():
            bar_list = list(bar_len_dict[key])
            # Выделить стержни с уникальной длиной
            if len(bar_list) == 1:
                result.append(placement_data(direction, 1, bar_list[0], bar_list[0].StartPoint))

            # Для стержней длина которых встречается многократно - выделяем последовательные размещения
            else:
                # Создать группы по координате начала
                for coord, group in groupby(bar_list, coord_filter(direction)):
                    group = list(group)

                    # Выявить последовательности в группе
                    sequences_list = [[]]  # <-- Контейнер последовательностей
                    sequences_list[0] = [group[0]]  # <-- контейнер для сбора последовательных значений
                    for i in range(1, len(group)):
                        next_el = group[i]
                        prev_el = sequences_list[-1][-1]

                        # Если нарушается последовательность:
                        if not step_check(next_el, prev_el):

                            # Сформировть данные для размещения арматурных стержней
                            result.append(placement_data(direction, len(sequences_list[-1]),
                                                         sequences_list[-1][0], sequences_list[-1][0].StartPoint))

                            sequences_list.append([])  # <-- Добавляем новую последовательность

                        sequences_list[-1].append(next_el)   # <-- Добавляем элемент к последней последовательности

                    # Сформировать данные из последней последовательности
                    result.append(placement_data(direction, len(sequences_list[-1]),
                                                 sequences_list[-1][0], sequences_list[-1][0].StartPoint))

        return result

    @property
    def placement_data_x(self):
        return self._get_bar_lines(eDir.X)

    @property
    def placement_data_y(self):
        return self._get_bar_lines(eDir.Y)

    @property
    def min_x(self):
        return min([p.X for p in self.re_points])

    @property
    def max_x(self):
        return max([p.X for p in self.re_points])

    @property
    def min_y(self):
        return min([p.Y for p in self.re_points])

    @property
    def max_y(self):
        return max([p.Y for p in self.re_points])

    @property
    def x_len(self):
        return self.max_x - self.min_x

    @property
    def y_len(self):
        return self.max_y - self.min_y

    def _recalc_points(self):
        if not self._re_points:
            assert isinstance(self.polygon_geo, AllplanGeo.BRep3D)
            assert isinstance(self.matrix, AllplanGeo.Matrix3D)
            face_geo = self.polygon_geo.GetFaceGeometry(0)  # <-- BSplineSurface3D

            # Получить точки полигона
            points = face_geo.GetPoints()

            # точки для анализа
            self._re_points = AllplanGeo.Point3DList()
            for point in points:  # <-- Point3DList
                self._re_points.append(point * self.re_matrix)

        return self._re_points

    def _get_reversed_matrix(self):
        if not self._re_matrix:
            recalc_mat = AllplanGeo.Matrix3D(self.matrix)
            recalc_mat.Reverse()
            self._re_matrix = recalc_mat
        return self._re_matrix

    @property
    def re_points(self):
        return self._recalc_points()

    @property
    def re_matrix(self):
        return self._get_reversed_matrix()

    @property
    def re_polygon(self):
        return AllplanGeo.Transform(self.polygon_geo, self.re_matrix)


class LenFilter:
    base_value = 0

    def __init__(self, base):
        self.base_value = base

    def __call__(self, line):
        return line.GetVector().GetLength() == self.base_value


def coord_filter(direction):
    if direction == eDir.X:
        return lambda line: line.StartPoint.Y
    return lambda line: line.StartPoint.X


def check_step(direction, step):
    if direction == eDir.X:
        return lambda next_el, prev_el: round(next_el.StartPoint.X - prev_el.StartPoint.X, 3) == round(step, 3)
    return lambda next_el, prev_el: round(next_el.StartPoint.Y - prev_el.StartPoint.Y, 3) == round(step, 3)


def placement_data(direction, bar_cnt, shape_line, start_pnt):
    return {'direction': direction,
            'bar_cnt': bar_cnt,
            'shape_line': shape_line,
            'start_pnt': start_pnt}


class ReplacementInserter:
    """
    Функциональный объект возврщающий координаты для вставки замещающих стержней
    """
    invalid_bars = set()  # Множество стержней обрезаемых отверстиями
    used_positions = set()  # Множество пар стержней между которыми уже есть компенсирующая арматура
    bar_coords = list()  # список координат стержней
    list_of_hole_ranges = list()
    replaced_indexes = set()
    replaced_indexes_count_dict = dict()

    @staticmethod
    def config(bar_coords, invalid_indexes, holes_ranges, replacements_cnt):
        """
        Преобразует переданный список во множество стержней вырезанных отверстиями
        :param bar_coords:         list - список координат стержней
        :param invalid_indexes:    list - список индексов стержней вырезанных отверстиями
        :return:
        """
        __class__.bar_coords = bar_coords
        __class__.invalid_bars = set(invalid_indexes)
        __class__.list_of_hole_ranges = holes_ranges
        __class__.replacements_cnt = replacements_cnt

    def __init__(self, cut_indexes, step, block_index):
        self.cut_indexes = cut_indexes
        self.replaced_indexes_count_dict = dict.fromkeys(self.cut_indexes, 0)
        self.step = step
        self.block_index = block_index
        if self.step < 0:
            self.cur_replacement_index_position = 0
        else:
            self.cur_replacement_index_position = -1

        self.replacement_index = self.cut_indexes[self.cur_replacement_index_position]
        self.cur_index = self.replacement_index
        self._valid_obj()

    def insert(self):
        """
        Вставка нового компенсирующего стержня
        :return:    tuple(bool result, double coordinate)
        """

        # Пока объект не блокирован или пока не найдена подходящая позиция продолжать поиск
        while not self.is_blocked():
            # Не был ли текущий проверяемый индекс заменен ранее при обработке другой дырки
            if self.cut_indexes[self.cur_replacement_index_position] in self.replaced_indexes:
                if self.replaced_indexes_count_dict[self.cut_indexes[self.cur_replacement_index_position]] == __class__.replacements_cnt:
                    return True, None

            # Находим соседний индекс
            adjacent_index = self.cur_index + self.step

            # Если оба индекса находятся среди обрезанных то нужно искать дальше
            if self.cur_index in __class__.invalid_bars and adjacent_index in __class__.invalid_bars:
                self.cur_index += self.step
                continue

            # Если поток здесь то формируем пару стержней между которыми можно попробовать поставить
            # компенсирующую арматуру
            bar_pair = (min(self.cur_index, adjacent_index), max(self.cur_index, adjacent_index))

            # Если эта позиция уже занята или не пригодна то нужно искать дальше
            if bar_pair in __class__.used_positions:
                self.cur_index += self.step
                continue

            # Если свободно то получаем координаты для данной позиции
            repl_coord = (__class__.bar_coords[bar_pair[0]] +
                         (__class__.bar_coords[bar_pair[1]] - __class__.bar_coords[bar_pair[0]]) / 2)

            # Проверить не будет ли найденное положение срезано какой-либо из дырок
            if self._is_inside_hole(repl_coord):
                # Учтем на будущее что эта позиция не пригодна
                self.used_positions.add(bar_pair)
                self.cur_index += self.step
                continue

            # Если поток здесь - значит позиция найдена

            # Нужно пополнить множество занятых позиций
            self.used_positions.add(bar_pair)

            # Нужно пополнить множество замененных стержней
            self.replaced_indexes.add(self.cut_indexes[self.cur_replacement_index_position])
            self.replaced_indexes_count_dict[self.cut_indexes[self.cur_replacement_index_position]] += 1

            # Наращиваем текущий индекс для следующих поисков
            self.cur_index += self.step

            # Наращиваем индекс позиции в списке обрезанных стержней
            if self.replaced_indexes_count_dict[self.cut_indexes[self.cur_replacement_index_position]] >= __class__.replacements_cnt:
                self.cur_replacement_index_position -= self.step

            # Возвращаем результаты
            return True, repl_coord

        else:
            # Если объект блокирован - то возвращаем неудачный результат
            return False, None

    def is_blocked(self):
        if self.cur_index == self.block_index:
            return True
        return False

    def _valid_obj(self):
        """
        Проверка достижимости условия блокировки
        :return:
        """
        # Проверка конфигурации
        if len(__class__.invalid_bars) == 0:
            raise ValueError("Invalid indexes set is empty")
        if len(__class__.bar_coords) == 0:
            raise ValueError("Bar coords list is empty")

        # Проверка достижимости условия блокировки
        if not self.is_blocked():
            if self.block_index < self.replacement_index:
                assert self.step < 0
                return True
            elif self.block_index > self.replacement_index:
                assert self.step > 0
                return True
            else:
                raise ValueError("Block condition is unreachable")

    def _is_inside_hole(self, coord):
        for hole_range in self.list_of_hole_ranges:
            if hole_range[0] <= coord <= hole_range[1]:
                return True
        return False


class SurfaceReplacer:
    bar_vecs = list()
    invalid_bars = set()  # Множество стержней обрезаемых отверстиями
    used_positions = set()  # Множество пар стержней между которыми уже есть компенсирующая арматура
    replaced_indexes = set()
    replaced_indexes_count_dict = dict()
    surface = None
    bar_base = None

    @staticmethod
    def config(bar_vecs, invalid_indexes, surface, bar_base, replacements_cnt = 1):
        """
        Преобразует переданный список во множество стержней вырезанных отверстиями
        :param bar_coords:         list - список координат стержней
        :param invalid_indexes:    list - список индексов стержней вырезанных отверстиями
        :return:
        """
        __class__.bar_vecs = bar_vecs
        __class__.invalid_bars = set(invalid_indexes)
        __class__.surface = surface
        __class__.bar_base = bar_base
        __class__.replacements_cnt = replacements_cnt

    def __init__(self, cut_indexes, step, block_index):
        self.cut_indexes = cut_indexes
        self.replaced_indexes_count_dict = dict.fromkeys(self.cut_indexes, 0)
        self.step = step
        self.block_index = block_index
        if self.step < 0:
            self.cur_replacement_index_position = 0
        else:
            self.cur_replacement_index_position = -1

        self.replacement_index = self.cut_indexes[self.cur_replacement_index_position]
        self.cur_index = self.replacement_index
        self._valid_obj()

    def is_blocked(self):
        return self.cur_index == self.block_index

    def insert(self):
        # Пока объект не блокирован или пока не найдена подходящая позиция продолжать поиск
        while not self.is_blocked():
            # Не был ли текущий проверяемый индекс заменен ранее при обработке другой дырки
            if self.cut_indexes[self.cur_replacement_index_position] in self.replaced_indexes:
                if self.replaced_indexes_count_dict[self.cut_indexes[self.cur_replacement_index_position]] == __class__.replacements_cnt:
                    return True, None

            # Находим соседний индекс
            adjacent_index = self.cur_index + self.step

            # Если оба индекса находятся среди обрезанных то нужно искать дальше
            if self.cur_index in __class__.invalid_bars and adjacent_index in __class__.invalid_bars:
                self.cur_index += self.step
                continue

            # Если поток здесь то формируем пару стержней между которыми можно попробовать поставить
            # компенсирующую арматуру
            bar_pair = (min(self.cur_index, adjacent_index), max(self.cur_index, adjacent_index))

            # Если эта позиция уже занята или не пригодна то нужно искать дальше
            if bar_pair in __class__.used_positions:
                self.cur_index += self.step
                continue

            # Если свободно то получаем вектор для данной позиции
            repl_vec = (__class__.bar_vecs[bar_pair[0]] +
                          (__class__.bar_vecs[bar_pair[1]] - __class__.bar_vecs[bar_pair[0]]) / 2)

            # Двигаем стержень в окончательное положение
            bar_base = AllplanGeo.Move(__class__.bar_base, repl_vec)

            # Проверить не будет ли найденное положение снова срезано какой-либо из дырок
            if self._is_cuted_by_hole(bar_base):
                # Учтем на будущее что эта позиция не пригодна
                self.used_positions.add(bar_pair)
                self.cur_index += self.step
                continue

            # Если поток здесь - значит позиция найдена

            # Нужно пополнить множество занятых позиций
            self.used_positions.add(bar_pair)

            # Нужно пополнить множество замененных стержней
            self.replaced_indexes.add(self.cut_indexes[self.cur_replacement_index_position])
            self.replaced_indexes_count_dict[self.cut_indexes[self.cur_replacement_index_position]] += 1

            # Наращиваем текущий индекс для следующих поисков
            self.cur_index += self.step

            # Наращиваем индекс позиции в списке обрезанных стержней, если он был замещен нужное кол-во раз
            if self.replaced_indexes_count_dict[self.cut_indexes[self.cur_replacement_index_position]] >= __class__.replacements_cnt:
                self.cur_replacement_index_position -= self.step

            # Возвращаем результаты
            return True, repl_vec

        else:
            # Если объект блокирован - то возвращаем неудачный результат
            return False, None


    def _valid_obj(self):
        """
        Проверка достижимости условия блокировки
        :return:
        """
        # Проверка конфигурации
        if len(__class__.invalid_bars) == 0:
            raise ValueError("Invalid indexes set is empty")
        if len(__class__.bar_vecs) == 0:
            raise ValueError("Bar coords list is empty")

        # Проверка достижимости условия блокировки
        if not self.is_blocked():
            if self.block_index < self.replacement_index:
                assert self.step < 0
                return True
            elif self.block_index > self.replacement_index:
                assert self.step > 0
                return True
            else:
                raise ValueError("Block condition is unreachable")

    def _is_cuted_by_hole(self, bar_base):
        cut_result = intersect_bar_poly_with_surf(bar_base, __class__.surface)
        shape_lines = [line for line in extract_shape_lines(cut_result)]

        if len(shape_lines) > 1:
            return True
        elif len(shape_lines) == 1:
            len1 = sum([round(line.GetVector().GetLength(), 3) for line in shape_lines[0].GetLines()])
            len2 = sum([round(line.GetVector().GetLength(), 3) for line in __class__.bar_base.GetLines()])
            return len1 != len2
        else:
            return False


def calc_replacement_coords(bar_coords, hole_cuts_dict, holes_ranges, hole_cut_indexes, cnt_multiplier = 1):

    # Для вычисления координат будем использовать два экземпляра
    # специального класса раскладчика доп. стержней. Один экземпляр
    # работает по одну сторону от края отверстия другой по другую
    # (lhs, rhs)
    # Этот класс вычисляет координаты компенсирующих стержней, если
    # такой стержень можно установить. Стержень нельзя установить
    # если достигнут крайний стержень основного размещения. По достижении
    # условия блокировки на одной из сторон, стержень передается
    # раскладчику другой стороны. Если оба объекта достигли предела блокировки
    # то вызвать ошибку - Не вся дополнительная арматура может быть установлена.
    # Если координата стержня попадает в диапазон какого-то другого отверстия,
    # то такой стержень не нужно устанавливать, а надо двигаться дальше к условию
    # блокировки, пытаясь обнаружить координату не вырезанную другими отверстиями.
    # Так как по условию требуется укладка строго между основными стержнями - можно
    # сформировать множество пар стержней, между которыми размещать компенсирующие
    # стержни не годится.

    # Конфигурация класса размещающего компенсирующие стержни
    ReplacementInserter.config(bar_coords, hole_cut_indexes, holes_ranges, cnt_multiplier)

    # готовим список координат
    repl_coords_list = list()
    for key, values in hole_cuts_dict.items():
        # Если дырка ничего не вырезает то пропустить
        if not values:
            continue
        # Создание экземпляров раскладывающих арматуру слева и справа от дырки
        lhs_inserter = ReplacementInserter(values, -1, 0)
        rhs_inserter = ReplacementInserter(values, 1, len(ReplacementInserter.bar_coords) - 1)

        # Сколько компенсирующих надо положить
        repl_bar_cnt = len(values)
        repl_bar_cnt = round(repl_bar_cnt * cnt_multiplier)

        # Если обрезается нечетное число стержней - то добавляем до четного
        # repl_bar_cnt = len(values) if len(values)%2 == 0 else len(values) + 1

        # вычисляем кол-во докладываемых стержней по левую и по правую сторону
        lhs_bar_cnt = repl_bar_cnt // 2
        rhs_bar_cnt = repl_bar_cnt - lhs_bar_cnt

        # Найти координаты для стержней слева
        for i in range(lhs_bar_cnt):
            res, coord = lhs_inserter.insert()
            if not res:
                res, coord = rhs_inserter.insert()

            if coord is not None:
                repl_coords_list.append(coord)

        # Найти координаты для стержней справа
        for i in range(rhs_bar_cnt):
            res, coord = rhs_inserter.insert()
            if not res:
                res, coord = lhs_inserter.insert()

            if coord is not None:
                repl_coords_list.append(coord)

    # очистить список использованных позиций
    ReplacementInserter.used_positions.clear()
    ReplacementInserter.replaced_indexes.clear()

    return repl_coords_list


def calc_surf_replacement_vectors(bar_vecs, cut_indexes, hole_cuts_dict, surface, bar_base, cnt_multiplier = 1):
    SurfaceReplacer.config(bar_vecs, cut_indexes, surface, bar_base, cnt_multiplier)

    repl_vec_list = AllplanGeo.Vector3DList()
    for key, values in hole_cuts_dict.items():
        # Если дырка ничего не вырезает то пропустить
        if not values:
            continue
        # Создание экземпляров раскладывающих арматуру слева и справа от дырки
        lhs_inserter = SurfaceReplacer(values, -1, 0)
        rhs_inserter = SurfaceReplacer(values, 1, len(SurfaceReplacer.bar_vecs) - 1)

        # Сколько компенсирующих надо положить
        repl_bar_cnt = len(values)
        repl_bar_cnt = round(repl_bar_cnt * cnt_multiplier)

        # вычисляем кол-во докладываемых стержней по левую и по правую сторону
        lhs_bar_cnt = repl_bar_cnt // 2
        rhs_bar_cnt = repl_bar_cnt - lhs_bar_cnt

        # Найти вектора для стержней слева
        for i in range(lhs_bar_cnt):
            res, vec = lhs_inserter.insert()
            if not res:
                res, vec = rhs_inserter.insert()

            if vec is not None:
                repl_vec_list.append(vec)

        # Найти вектора для стержней справа
        for i in range(rhs_bar_cnt):
            res, vec = rhs_inserter.insert()
            if not res:
                res, vec = lhs_inserter.insert()

            if vec is not None:
                repl_vec_list.append(vec)

    # очистить список использованных позиций

    SurfaceReplacer.used_positions.clear()
    SurfaceReplacer.replaced_indexes.clear()

    return repl_vec_list


def get_hole_cuts_params(rplacer, direction):
    holes_ranges = list()
    for hole in rplacer.hole_list:
        coord_range = rplacer.get_hole_coord_range(hole, direction)
        holes_ranges.append(coord_range)

    return holes_ranges


def side_replacement_positions(bar_coords, hole_range, qty, is_blocked=None, used=None):
    """
    Coordinates for `qty` replacement bars on each side of an opening, midway between
    adjacent main bars, searching outward from the opening.
    :param bar_coords:  main bar coordinates (placement direction)
    :param hole_range:  (min, max) of the opening incl. cover in the same coordinates
    :param qty:         bars per side
    :param is_blocked:  callable(coord) -> True if the position is unusable (e.g. inside another opening)
    :param used:        set of already used rounded coordinates, updated in place
    :return:            list of coordinates
    """
    used = set() if used is None else used
    coords = sorted(bar_coords)
    mids = [(coords[k] + coords[k + 1]) / 2 for k in range(len(coords) - 1)]
    lo, hi = min(hole_range), max(hole_range)
    result = []
    for side_name, candidates in (('left', [m for m in reversed(mids) if m < lo]),
                                  ('right', [m for m in mids if m > hi])):
        placed = 0
        for coord in candidates:
            if placed >= qty:
                break
            key = round(coord, 3)
            if key in used or (is_blocked is not None and is_blocked(coord)):
                continue
            used.add(key)
            result.append(coord)
            placed += 1
        if placed < qty:
            print(f"Replacement bars: only {placed} of {qty} bars fit on the {side_name} side of an opening")
    return result


def clip_points_to_box(points, box_min, box_max):
    """
    Clip a polyline (list of (x, y, z)) to an axis aligned box.
    :return: list of polylines (lists of (x, y, z)) inside the box
    """
    pieces = []
    current = []
    for p0, p1 in zip(points[:-1], points[1:]):
        t0, t1 = 0.0, 1.0
        d = [p1[k] - p0[k] for k in range(3)]
        inside = True
        for k in range(3):
            if abs(d[k]) < 1e-12:
                if p0[k] < box_min[k] or p0[k] > box_max[k]:
                    inside = False
                    break
                continue
            ta = (box_min[k] - p0[k]) / d[k]
            tb = (box_max[k] - p0[k]) / d[k]
            t0, t1 = max(t0, min(ta, tb)), min(t1, max(ta, tb))
            if t0 > t1:
                inside = False
                break
        if not inside or t1 - t0 < 1e-9:
            if current:
                pieces.append(current)
                current = []
            continue
        a = tuple(p0[k] + d[k] * t0 for k in range(3))
        b = tuple(p0[k] + d[k] * t1 for k in range(3))
        if current and max(abs(current[-1][k] - a[k]) for k in range(3)) < 1e-6:
            current.append(b)
        else:
            if current:
                pieces.append(current)
            current = [a, b]
    if current:
        pieces.append(current)
    return pieces


def clip_bar_to_hole_projection(bar_poly, hole, proj):
    """
    Part of a bar polyline lying within the opening extent plus `proj` along the bar,
    limited to the opening's member (local Z within the member thickness).
    :return: list of NemAll_Python_Geometry.Polyline3D
    """
    re_mat = AllplanGeo.Matrix3D(hole.matrix)
    re_mat.Reverse()
    local = [AllplanGeo.Transform(pnt, re_mat) for pnt in bar_poly.Points]
    pts = [(p.X, p.Y, p.Z) for p in local]
    if len(pts) < 2:
        return []

    # Bar direction near the opening: segment closest to the opening axis inside the member
    thickness = hole.con_cov if hole.con_cov else 1000.
    best, best_dist = None, None
    for p0, p1 in zip(pts[:-1], pts[1:]):
        if abs(p1[0] - p0[0]) < 1e-9 and abs(p1[1] - p0[1]) < 1e-9:
            continue
        mid_z = 0.5 * (p0[2] + p1[2])
        if mid_z < -0.5 * thickness or mid_z > 1.5 * thickness:
            continue
        dist = _seg_point_dist_2d(p0, p1)
        if best_dist is None or dist < best_dist:
            best, best_dist = (p0, p1), dist
    if best is None:
        return []
    along = 0 if abs(best[1][0] - best[0][0]) >= abs(best[1][1] - best[0][1]) else 1
    half = hole.half_extents()[along]

    big = 1.0e7
    box_min = [-big, -big, -0.5 * thickness]
    box_max = [big, big, 1.5 * thickness]
    box_min[along], box_max[along] = -(half + proj), half + proj

    result = []
    for piece in clip_points_to_box(pts, box_min, box_max):
        poly = AllplanGeo.Polyline3D()
        for p in piece:
            poly += AllplanGeo.Transform(AllplanGeo.Point3D(*p), hole.matrix)
        result.append(poly)
    return result


def _seg_point_dist_2d(p0, p1):
    """Distance in local XY from the origin to segment p0-p1."""
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    t = max(0., min(1., -(p0[0] * dx + p0[1] * dy) / (dx * dx + dy * dy)))
    x, y = p0[0] + t * dx, p0[1] + t * dy
    return (x * x + y * y) ** 0.5


def calc_per_hole_surf_replacement_bars(bar_vecs, hole_cuts_dict, bar_base, holes, is_cut_by_holes):
    """
    Replacement bars for surface based placements (e.g. wrapped wall bars) from each opening's
    own settings: `qty` bars each side, midway between main bars, full length or limited to the
    opening plus `proj` at each end.
    :param bar_vecs:          move vectors of the main bars (ordered along the placement)
    :param hole_cuts_dict:    {hole: [indexes of bars cut by the hole]}
    :param bar_base:          Polyline3D of the first main bar
    :param holes:             all openings of the member
    :param is_cut_by_holes:   callable(Polyline3D) -> True if the bar is cut by an opening
    :return:                  list of Polyline3D
    """
    result = []
    used = set()
    count = len(bar_vecs)
    for hole, cut_indexes in hole_cuts_dict.items():
        repl = getattr(hole, 'repl', None)
        if not cut_indexes or not repl or repl['qty'] < 1:
            continue
        lo_idx, hi_idx = min(cut_indexes), max(cut_indexes)
        sides = (('left', [(k, k + 1) for k in range(lo_idx - 1, -1, -1)]),
                 ('right', [(k, k + 1) for k in range(hi_idx, count - 1)]))
        for side_name, pairs in sides:
            placed = 0
            for k0, k1 in pairs:
                if placed >= repl['qty']:
                    break
                if k0 in cut_indexes and k1 in cut_indexes:
                    continue
                vec = bar_vecs[k0] + (bar_vecs[k1] - bar_vecs[k0]) / 2
                key = (round(vec.X, 3), round(vec.Y, 3), round(vec.Z, 3))
                if key in used:
                    continue
                full_bar = AllplanGeo.Move(bar_base, vec)
                bars = clip_bar_to_hole_projection(full_bar, hole, repl['proj']) if repl['proj'] > 0 else [full_bar]
                bars = [bar for bar in bars if bar.Count() > 1]
                if not bars or any(is_cut_by_holes(bar) for bar in bars):
                    continue
                used.add(key)
                result.extend(bars)
                placed += 1
            if placed < repl['qty']:
                print(f"Replacement bars: only {placed} of {repl['qty']} bars fit on the {side_name} side of an opening")
    return result
