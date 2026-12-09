# Initial development – Allbau Software GmbH, http://www.allplan-tools.de
import NemAll_Python_Geometry as AllplanGeo
import math
import AllbauLibrary.StdReinfShapeBuilder.MeshPlacementBuilder as MeshPlacementBuilder
import NemAll_Python_BaseElements as AllplanBaseElements
from AllbauLibrary.StdReinfShapeBuilder.RotationAngles import RotationAngles
from AllbauLibrary.StdReinfShapeBuilder.ReinforcementShapeProperties import ReinforcementShapeProperties

from ..CommonGeometry.Wall import Wall
from ..Manhole.ManholeEnums import ePartConnectionType
from ..CommonGeometry.Holes import *
from ..CommonGeometry.MatrixProviders import BoxMatrixProvider
from ..CommonGeometry.GeometryConversionTools import get_3d_ele
from ..CommonReinforcement.RectBarPlacement import RectBarPlacementWithHoles
from ..CommonReinforcement.RectBarPlacement import eDir
from ..CommonReinforcement.RectBarPlacement import calc_surf_replacement_vectors
from ..CommonReinforcement.RectBarPlacement import calc_per_hole_surf_replacement_bars
from ..CommonReinforcement.ShapeTools import ShapePosGenerator, shape_by_segments_comp, shape_by_len_comp
from ..CommonReinforcement.ShapeTools import check_poly_segment_length
from ..CommonReinforcement.MeshPlacements import create_mesh_placement_by_mesh_dimensions
from StdReinfShapeBuilder.ConcreteCoverProperties import ConcreteCoverProperties

from ..CommonReinforcement.PlacementTools import *
from .VaultPart import PrecastVaultPart

class VaultPartReinforcement(PrecastVaultPart):
    """
        Support class for Vault Part.
        Contains all methods for reinforcement creation(without meshes).
    """
    layer_reinf_input = None

    def __init__(self, base_pnt, height) -> None:
        super().__init__(base_pnt, height)
        # ---------- Reinforcement fields ----------
        # self.with_reinf = with_reinf
        # self.with_mesh = with_mesh
        self.main_reinf_layer = self.layer_reinf_input["reinf_layer"] if self.layer_reinf_input else None

        if self.with_reinf:
            self.concrete_grade = self.vault.concrete_grade
            self.steel_grade = self.vault.steel_grade
            self.single_mat_mode = True
            self.d = [16, 16]
            self.d_inn = [16, 16]
            self.step = [200, 200]
            self.step_inn = [200, 200]
            self.cover = [[20, 20], [20, 20]]
            self.pl_cover_long = [[50, 50], [50, 50]]
            self.pl_cover_short = [[50, 50], [50, 50]]
            self.z_cover = 30
            self.bot_dir = eDir.X
            self.hole_cover = self.vault.hole_cover
            self.min_rebar_segment = self.vault.min_rebar_segment
            self.wrap_bar_hook_len = 400
            self.horizontal_bar_hook_len = 400
            self.with_replacement_bars = self.vault.with_replacement_bars
            self.with_supplemental_bars = self.vault.with_supplemental_bars
            self.sup_bars_dia = self.vault.sup_bars_dia
            self.sup_bars_count = self.vault.sup_bars_count
            self.base_bar_pos = dict()
            if self.with_mesh:
                self.top_cover_raiser_mesh = self.vault.top_cover_raiser_mesh
                self.bottom_cover_raiser_mesh = self.vault.bottom_cover_raiser_mesh
                self.concrete_cover_raiser_mesh = self.vault.concrete_cover_raiser_mesh
                self.second_layer_raiser_mesh = self.vault.second_layer_raiser_mesh
                self.second_layer_cover_raiser_mesh = self.vault.second_layer_cover_raiser_mesh
                self.wall_reinf_diameter_raiser_mesh = self.vault.wall_reinf_diameter_raiser_mesh
                self.bending_roller = self.vault.bending_roller
                self.wall_ext_mesh_type = self.vault.wall_ext_mesh_type
                # Corner mesh
                self.short_side_length_corner_mesh = 50
                self.long_side_length_corner_mesh = 50

    def set_reinf_parameters(self, parameters):
        """
        Method sets reinforcement parameters for vault part
        :return:
        """
        if self.with_reinf:
            self.single_mat_mode = parameters['single_mat_mode']
            self.d = [parameters['d_x'], parameters['d_y']]
            self.step = [parameters['step_x'], parameters['step_y']]
            self.d_inn = [parameters['d_x_inn'], parameters['d_y_inn']]

            self.step_inn = [parameters['step_x_inn'],
                             parameters['step_y_inn']]
            self.cover = [parameters['x_bar_cover'], parameters['y_bar_cover']]
            self.pl_cover_long = [
                parameters['x_placement_cover_long'], parameters['y_placement_cover_long']]
            self.pl_cover_short = [
                parameters['x_placement_cover_short'], parameters['y_placement_cover_short']]
            self.z_cover = parameters['z_cover']
            self.bot_dir = parameters['bot_dir']
            self.u_bar_checkbox = parameters['u_bar_checkbox']
            self.l_bar_checkbox = parameters['l_bar_checkbox']
            self.horizontal_bar_checkbox = parameters['horizontal_bar_checkbox']
            self.wrap_bar_hook_len = parameters['wrap_bar_hook_len']
            self.l_bar_ancorage_len = parameters['l_bar_ancorage_len']
            self.horizontal_bar_hook_len = parameters['horizontal_bar_hook_len']


    def create_wall_reinforcement(self, direction=None, face_list=[0, 1]):
        """
        TODO Description
        :param direction:
        :param face_list:
        :return:
        """
        d_list = [self.d_inn, self.d]
        step_list = [self.step_inn, self.step]
        if self.with_reinf and self.with_mesh:
            # First layer
            self.create_wall_mesh_reinforcement()
            # Second layer wall mesh
            if self.second_layer_raiser_mesh:
                self.create_wall_mesh_reinforcement(self.second_layer_cover_raiser_mesh)
        elif self.with_reinf and not self.with_mesh:
            for side in ['front', 'left', 'back', 'right']:
                for face in face_list:  # 0 - inner wall face; 1 - outer wall face
                    if face == 0 and self.single_mat_mode:
                        continue

                    reinf_layer = self.__get_wall_side_reinf_layer(side)

                    if side in ['front', 'back']:
                        length = self.length + 2 * self.wall_thickness_short
                        width = self.width
                        wall_thickness = self.wall_thickness_long
                        pl_cover = self.pl_cover_long
                        pl_length = self.length + 2 * self.wall_thickness_short
                        wall_key = 'long'
                    else:
                        length = self.length
                        width = self.width + 2 * self.wall_thickness_long
                        wall_thickness = self.wall_thickness_short
                        pl_cover = self.pl_cover_short
                        pl_length = self.width + 2 * self.wall_thickness_long
                        wall_key = 'short'

                    mat_provider = BoxMatrixProvider(
                        length, width, self.height)
                    matrix = mat_provider.get_matrix(side)
                    matrix.Translate(AllplanGeo.Vector3D(0, 0, self.center.Z))

                    height, matrix = self._recalc_with_joints(
                        face, self.height, matrix)

                    rplacer = RectBarPlacementWithHoles(pl_length, height, matrix, self.hole_cover)
                    rplacer.set_pos_enumerator(self.vault.pm)
                    rplacer.steel_grade = self.steel_grade
                    rplacer.concrete_grade = self.concrete_grade
                    rplacer.d_x = d_list[face][eDir.X]
                    rplacer.d_y = d_list[face][eDir.Y]
                    rplacer.x_bar_cover = self.cover[eDir.X]
                    rplacer.y_bar_cover = self.cover[eDir.Y]
                    rplacer.x_placement_cover = pl_cover[eDir.X]
                    rplacer.y_placement_cover = pl_cover[eDir.Y]
                    rplacer.step_x = step_list[face][eDir.X]
                    rplacer.step_y = step_list[face][eDir.Y]
                    rplacer.min_rebar_segment = self.min_rebar_segment
                    rplacer.consider_replacement_bars = self.with_replacement_bars
                    rplacer.replacement_bars_multiplier = self.vault.replacement_bars_multiplier

                    side_key = 'outer'
                    if face == 0:
                        rplacer.z_cover = self.z_cover
                        rplacer.bot_dir = self.bot_dir
                        side_key = 'inner'
                    else:
                        rplacer.z_cover = (wall_thickness - rplacer.get_d(eDir.invert(self.bot_dir)) -
                                           rplacer.get_d(self.bot_dir) - self.z_cover)
                        rplacer.bot_dir = eDir.invert(self.bot_dir)

                    if self.holes:
                        for hole in self.holes:
                            if face == 0:
                                reinf_concrete_distance = rplacer.z_cover + \
                                                            rplacer.get_d(eDir.invert(self.bot_dir))/2 + \
                                                            rplacer.get_d(self.bot_dir)
                            else:
                                reinf_concrete_distance = wall_thickness - self.z_cover - \
                                                          rplacer.get_d(self.bot_dir)/2
                            for_test = "VaultPart"
                            '''
                            if face == 0:
                                reinf_concrete_distance += (rplacer.d_x + rplacer.d_y)
                                for_test = "VaultPart(Inner mat)"
                            elif face == 1:
                                reinf_concrete_distance += (rplacer.d_x + rplacer.d_y)'''
                            rplacer.add_hole(hole, reinf_concrete_distance, for_test)

                    # Для сторон с внешенй стороны
                    if face == 1:
                        if direction is None:
                            if self.l_bar_checkbox:
                                placements = rplacer.create_reinforcement()
                                placements = self.set_common_property(placements, reinf_layer)
                                self.reinf_ele_list.extend(placements)
                                l_pos, l_placements = self.create_horizontal_l_bars(side,
                                                                                        height,
                                                                                        matrix.GetTranslationVector().Z,
                                                                                        self.d[1])
                                self.reinf_ele_list.extend(l_placements)
                                base_ver_shape = rplacer.get_basic_shape_for_direction(eDir.X)
                                base_hor_shape = rplacer.get_basic_shape_for_direction(eDir.Y)
                                base_ver_pos = self.vault.pm.get_shape_pos(base_ver_shape, shape_by_len_comp)
                                base_hor_pos = self.vault.pm.get_shape_pos(base_hor_shape, shape_by_len_comp)

                            elif self.u_bar_checkbox and (side == 'left' or side == 'right'):
                                base_ver_shape = rplacer.get_basic_shape_for_direction(eDir.X)
                                placements = rplacer.create_reinforcement(eDir.X)
                                placements = self.set_common_property(placements, reinf_layer)

                                self.reinf_ele_list.extend(placements)

                                base_ver_pos = self.vault.pm.get_shape_pos(base_ver_shape, shape_by_len_comp)
                                base_hor_pos, placements = self.create_wrapped_wall_bars(height,
                                                                                        side,
                                                                                        matrix.GetTranslationVector().Z,
                                                                                        self.wrap_bar_hook_len - self.d[eDir.Y]/2,
                                                                                        face,
                                                                                        rplacer.get_d(eDir.Y), 
                                                                                        reinf_layer)
                                placements = self.set_common_property(placements, reinf_layer)
                                self.reinf_ele_list.extend(placements)

                            else:
                                placements = rplacer.create_reinforcement()
                                placements = self.set_common_property(placements, reinf_layer)
                                self.reinf_ele_list.extend(placements)
                                base_ver_shape = rplacer.get_basic_shape_for_direction(eDir.X)
                                base_hor_shape = rplacer.get_basic_shape_for_direction(eDir.Y)
                                base_ver_pos = self.vault.pm.get_shape_pos(base_ver_shape, shape_by_len_comp)
                                base_hor_pos = self.vault.pm.get_shape_pos(base_hor_shape, shape_by_len_comp)

                            self.base_bar_pos[wall_key + '_' + side_key + '_vertical'] = base_ver_pos
                            self.base_bar_pos[wall_key + '_' + side_key + '_horizontal'] = base_hor_pos
                        else:
                            if self.l_bar_checkbox:
                                placements = rplacer.create_reinforcement(eDir.Y)
                                placements = self.set_common_property(placements, reinf_layer)
                                self.reinf_ele_list.extend(placements)
                                l_pos, l_placements = self.create_horizontal_l_bars(side,
                                                                                        height,
                                                                                        matrix.GetTranslationVector().Z,
                                                                                        self.d[1])
                                self.reinf_ele_list.extend(l_placements)
                                base_hor_shape = rplacer.get_basic_shape_for_direction(eDir.Y)
                                base_hor_pos = self.vault.pm.get_shape_pos(base_hor_shape, shape_by_len_comp)

                            elif self.u_bar_checkbox and (side == 'left' or side == 'right'):
                                base_hor_pos, placements = self.create_wrapped_wall_bars(height,
                                                                                        side,
                                                                                        matrix.GetTranslationVector().Z,
                                                                                        self.wrap_bar_hook_len - self.d[eDir.Y]/2,
                                                                                        face,
                                                                                        rplacer.get_d(eDir.Y),
                                                                                        reinf_layer)
                                placements = self.set_common_property(placements, reinf_layer)
                                self.reinf_ele_list.extend(placements)

                            else:
                                placements = rplacer.create_reinforcement(eDir.Y)
                                placements = self.set_common_property(placements, reinf_layer)
                                self.reinf_ele_list.extend(placements)
                                base_hor_shape = rplacer.get_basic_shape_for_direction(eDir.Y)
                                base_hor_pos = self.vault.pm.get_shape_pos(base_hor_shape, shape_by_len_comp)

                            self.base_bar_pos[wall_key + '_' + side_key + '_horizontal'] = base_hor_pos
                    # Для сторон с внутренней стороны
                    else:

                        base_hor_shape = rplacer.get_basic_shape_for_direction(eDir.Y)

                        if self.horizontal_bar_hook_len:
                            # create horizontal bars with hooks
                            base_hor_pos, placements = self.create_wrapped_wall_bars(height,
                                                                                    side,
                                                                                    matrix.GetTranslationVector().Z,
                                                                                    self.horizontal_bar_hook_len,
                                                                                    face,
                                                                                    self.d[1] #horizontal bar diameter
                                                                                    )
                            # create vertical bars
                            placements.extend(rplacer.create_reinforcement(eDir.X))
                        else:
                            placements = rplacer.create_reinforcement()

                        if side == 'left' or side == 'back':
                            placements = self.set_common_property(placements, reinf_layer)

                            for placement in placements:
                                shape = placement.GetBendingShape()
                                poly = shape.GetShapePolyline()
                                if poly[0].Z == poly[1].Z:
                                    poly.Reverse()
                                    shape.SetShapePolyline(poly)
                                    placement.SetBendingShape(shape)

                                self.reinf_ele_list.append(placement)
                        else:
                            placements = self.set_common_property(placements, reinf_layer)
                            self.reinf_ele_list.extend(placements)

                        if self.part_type == "Riser" or face == 0:
                            base_ver_shape = rplacer.get_basic_shape_for_direction(eDir.X)
                            base_ver_pos = self.vault.pm.get_shape_pos(base_ver_shape, shape_by_len_comp)
                            self.base_bar_pos[wall_key + '_' + side_key + '_vertical'] = base_ver_pos

                        base_hor_pos = self.vault.pm.get_shape_pos(base_hor_shape, shape_by_len_comp)
                        self.base_bar_pos[wall_key + '_' + side_key + '_horizontal'] = base_hor_pos

    def create_horizontal_l_bars(self, side, height, z_bot, bar_z_shift=0):
        # ---------- L Bars ----------
        width = self.width + 2 * self.wall_thickness_long
        length = self.length + 2 * self.wall_thickness_short
        # hook_len = self.wrap_bar_hook_len
        dir_x = eDir.X
        dir_y = eDir.Y

        pl_cover = self.pl_cover_short
        if side == 'front' or side == 'back':
            pl_cover = self.pl_cover_long


        cov_long = 0.5 * self.d[dir_y] + self.z_cover
        if self.bot_dir == dir_x:
            cov_long += self.d[dir_x]
        cov_short = cov_long

        clear_len = length - 2 * cov_short
        clear_width = width - 2 * cov_long

        hook_len = self.l_bar_ancorage_len

        bar_base = AllplanGeo.Polyline3D()

        bar_base += AllplanGeo.Point3D(-0.5 * clear_len +
                                        hook_len - self.d[eDir.Y]/2, -0.5 * clear_width, 0)
        bar_base += AllplanGeo.Point3D(-0.5 *
                                        clear_len, -0.5 * clear_width, 0)

        bar_base += AllplanGeo.Point3D(-0.5 *
                                        clear_len, -0.5 * clear_width + hook_len - self.d[eDir.Y]/2, 0)


        '''if side == 'right':
            bar_base = AllplanGeo.Mirror(bar_base, AllplanGeo.Plane3D(AllplanGeo.Point3D(),
                                                                      AllplanGeo.Vector3D(1, 0, 0)))
        elif side == 'front':
            bar_base = AllplanGeo.Mirror(bar_base, AllplanGeo.Plane3D(AllplanGeo.Point3D(),
                                                                      AllplanGeo.Vector3D(0, 1, 0)))
        elif side == 'back':
            bar_base = AllplanGeo.Mirror(bar_base, AllplanGeo.Plane3D(AllplanGeo.Point3D(),
                                                                      AllplanGeo.Vector3D(-1, 1, 0)))'''
        if side == 'right':
            bar_base = AllplanGeo.Mirror(bar_base, AllplanGeo.Plane3D(AllplanGeo.Point3D(),
                                                                      AllplanGeo.Vector3D(1, 0, 0)))
        elif side == 'front':
            bar_base = AllplanGeo.Mirror(bar_base, AllplanGeo.Plane3D(AllplanGeo.Point3D(),
                                                                      AllplanGeo.Vector3D(0, 1, 0)))
        elif side == 'back':
            bar_base = AllplanGeo.Mirror(bar_base, AllplanGeo.Plane3D(AllplanGeo.Point3D(),
                                                                      AllplanGeo.Vector3D(1, 0, 0)))
            bar_base = AllplanGeo.Mirror(bar_base, AllplanGeo.Plane3D(AllplanGeo.Point3D(),
                                                                      AllplanGeo.Vector3D(0, 1, 0)))
        # placement line
        placement_line = AllplanGeo.Line3D(0, 0, z_bot + bar_z_shift,
                                           0, 0, z_bot + height + bar_z_shift)

        dist_vec = calc_real_distance_vector(placement_line, self.d[dir_y],
                                             pl_cover[dir_y][0],
                                             pl_cover[dir_y][1],
                                             self.step[dir_y])
        # Move to start position
        move_vec = AllplanGeo.Vector3D(
            0,
            0,
            placement_line.StartPoint.Z + pl_cover[dir_y][0] + 0.5 * self.d[dir_y])

        bar_base = AllplanGeo.Move(bar_base, move_vec)
        surf = self._hor_bar_center_surf(height, z_bot, 1)

        bar_vectors, cut_bar_indexes, cuted_by_hole, standart_bar_pos_num = self.create_placements_by_surf(
            bar_base,
            self.d[dir_y],
            self.holes,
            placement_line.GetVector().GetLength() -
            pl_cover[dir_y][0] - pl_cover[dir_y][1],
            dist_vec,
            surf)

        placements_list = []

        if len(cut_bar_indexes) > 0 and self.with_replacement_bars:
            for repl_poly in self.per_hole_surf_replacement_bars(bar_vectors, cuted_by_hole, bar_base):
                placement = create_placement_from_polylines(
                    [repl_poly],
                    self.d[dir_y],
                    self.steel_grade,
                    self.concrete_grade,
                    dist_vec)
                placement = self.set_common_property([placement], self.main_reinf_layer)

                placements_list.extend(placement)
                # self.reinf_ele_list.extend(placement)

        # return bar_vectors, cut_bar_indexes, cuted_by_hole, standart_bar_pos_num,
        return standart_bar_pos_num, placements_list

    def per_hole_surf_replacement_bars(self, bar_vectors, cuted_by_hole, bar_base):
        """Replacement bar polylines for surface based placements from the per-opening settings."""
        def is_cut_by_holes(poly):
            curve = AllplanGeo.BSpline3D.CreatePolyline3D(poly)
            for hole in self.holes:
                if hole.recess_type == 1 and AllplanGeo.Intersecting(curve, hole.get_hole_geo_with_cover(self.hole_cover)):
                    return True
                if hole.recess_type == 0 and AllplanGeo.Intersecting(
                        curve, hole.get_hole_geo_with_cover_full_depth(self.hole_cover)):
                    return True
            return False

        result = []
        for poly in calc_per_hole_surf_replacement_bars(bar_vectors, cuted_by_hole, bar_base, self.holes,
                                                        is_cut_by_holes):
            poly = check_poly_segment_length(poly, self.min_rebar_segment)
            if poly is not None and poly.Count() > 1:
                result.append(poly)
        return result

    def create_wrapped_wall_bars(self, height, side, z_bot, hook_len, face, bar_z_shift=0, layer = None):
        if layer == None:
            layer = self.main_reinf_layer
        # ---------- U Bars ----------
        width = self.width + 2 * self.wall_thickness_long
        length = self.length + 2 * self.wall_thickness_short
        # hook_len = self.wrap_bar_hook_len
        dir_x = eDir.X
        dir_y = eDir.Y

        pl_cover = self.pl_cover_short
        if side == 'front' or side == 'back':
            pl_cover = self.pl_cover_long

        if face == 1:
            cov_long = 0.5 * self.d[dir_y] + self.z_cover
            if self.bot_dir == dir_x:
                cov_long += self.d[dir_x]
            cov_short = cov_long
        if face == 0:
            cov_long = self.wall_thickness_long - self.z_cover - 0.5 * self.d[dir_x]
            cov_short = self.wall_thickness_short - self.z_cover - 0.5 * self.d[dir_x]
            if self.bot_dir == dir_x:
                cov_long -= self.d[dir_y]
                cov_short -= self.d[dir_y]

        if side == 'right' or side == 'left':
            clear_len = length - 2 * cov_short
            clear_width = width - 2 * cov_long
        else:
            clear_len = width - 2 * cov_long
            clear_width = length - 2 * cov_short

        bar_base = AllplanGeo.Polyline3D()
        if hook_len:
            bar_base += AllplanGeo.Point3D(-0.5 * clear_len +
                                        hook_len, -0.5 * clear_width, 0)
        bar_base += AllplanGeo.Point3D(-0.5 * clear_len, -0.5 * clear_width, 0)
        bar_base += AllplanGeo.Point3D(-0.5 * clear_len, 0.5 * clear_width, 0)
        if hook_len:
            bar_base += AllplanGeo.Point3D(-0.5 *
                                        clear_len + hook_len, 0.5 * clear_width, 0)

        if side == 'right':
            bar_base = AllplanGeo.Mirror(bar_base, AllplanGeo.Plane3D(AllplanGeo.Point3D(),
                                                                      AllplanGeo.Vector3D(1, 0, 0)))
        elif side == 'front':
            bar_base = AllplanGeo.Mirror(bar_base, AllplanGeo.Plane3D(AllplanGeo.Point3D(),
                                                                      AllplanGeo.Vector3D(1, 1, 0)))
        elif side == 'back':
            bar_base = AllplanGeo.Mirror(bar_base, AllplanGeo.Plane3D(AllplanGeo.Point3D(),
                                                                      AllplanGeo.Vector3D(-1, 1, 0)))

        # placement line
        placement_line = AllplanGeo.Line3D(0, 0, z_bot + bar_z_shift,
                                           0, 0, z_bot + height + bar_z_shift)

        dist_vec = calc_real_distance_vector(placement_line, self.d[dir_y],
                                             pl_cover[dir_y][0],
                                             pl_cover[dir_y][1],
                                             self.step[dir_y])
        # Move to start position
        move_vec = AllplanGeo.Vector3D(
            0,
            0,
            placement_line.StartPoint.Z + pl_cover[dir_y][0] + 0.5 * self.d[dir_y])

        bar_base = AllplanGeo.Move(bar_base, move_vec)
        surf = self._hor_bar_center_surf(height, z_bot, face)

        bar_vectors, cut_bar_indexes, cuted_by_hole, standart_bar_pos_num = self.create_placements_by_surf(
            bar_base,
            self.d[dir_y],
            self.holes,
            placement_line.GetVector().GetLength() -
            pl_cover[dir_y][0] - pl_cover[dir_y][1],
            dist_vec,
            surf,
            layer)

        placements_list = []

        if len(cut_bar_indexes) > 0 and self.with_replacement_bars:
            for repl_poly in self.per_hole_surf_replacement_bars(bar_vectors, cuted_by_hole, bar_base):
                placement = create_placement_from_polylines(
                    [repl_poly],
                    self.d[dir_y],
                    self.steel_grade,
                    self.concrete_grade,
                    dist_vec)
                placement = self.set_common_property([placement], layer)

                placements_list.extend(placement)
                # self.reinf_ele_list.extend(placement)

        # return bar_vectors, cut_bar_indexes, cuted_by_hole, standart_bar_pos_num,
        return standart_bar_pos_num, placements_list

    def add_hole_reinforcement(self):
        base_extrude_vec = AllplanGeo.Vector3D(0, 0, max(self.wall_thickness_long,
                                                         self.wall_thickness_short,
                                                         self.vault.bottom_slab_thickness,
                                                         self.vault.top_slab_thickness))
        for hole in self.holes:
            if not (getattr(hole, 'sup_diag', None) or getattr(hole, 'sup_align', None)):
                continue
            if hole not in self.vault.holes_sides:
                continue
            lines = hole.get_per_hole_supplemental_geo(self.hole_cover)
            if not lines:
                continue

            extrude_vec = AllplanGeo.Transform(base_extrude_vec, hole.matrix)
            side = self.vault.holes_sides[hole]
            side_surf = self.supplemental_bar_surf(20)[side]
            reinf_layer = self.__get_wall_side_reinf_layer(side)
            dropped = 0
            for line, layer in lines:
                path = AllplanGeo.Line3D(line.StartPoint, extrude_vec)
                err, bar_surf = AllplanGeo.CreateSweptBRep3D(
                    [line], path, False, False, None, 0)
                if err:
                    continue
                err, cut_result = AllplanGeo.MakeIntersection(
                    side_surf, bar_surf)
                if err:
                    continue

                for shape in get_shapes_from_brep(cut_result, self.sup_bars_dia, self.steel_grade, self.concrete_grade):
                    if not check_rebar_segment_length(shape, self.vault.sup_bars_min_segment):
                        dropped += 1
                        continue
                    for vec in self.supplemental_bar_move_vec(side, hole, layer):
                        placement = single_placement(
                            shape, ShapePosGenerator(self.vault.pm, shape_by_len_comp))

                        placement.Move(
                            AllplanGeo.Transform(vec, hole.matrix))

                        placement = self.set_common_property([placement], reinf_layer)

                        self.reinf_ele_list.extend(placement)
            if dropped:
                print(f"Supplemental bars: {dropped} bar piece(s) at an opening on side '{side}' "
                      f"shorter than the minimum segment were omitted")

    def supplemental_bar_move_vec(self, side, hole, layer):
        wall_thickness = self.wall_thickness_long
        vectors = list()
        if side in ('left', 'right'):
            wall_thickness = self.wall_thickness_short

        # for outer reinf mat
        first_pos = wall_thickness - self.z_cover - \
                    self.d[0] - self.d[1] - 0.5 * self.sup_bars_dia
        first_pos -= layer * self.sup_bars_dia
        vectors.append(AllplanGeo.Vector3D(0, 0, first_pos))

        # for inner reinf mat
        if not self.single_mat_mode:
            second_pos = self.z_cover + \
                         self.d[0] + self.d[1] + 0.5 * self.sup_bars_dia
            second_pos += layer * self.sup_bars_dia
            vectors.append(AllplanGeo.Vector3D(0, 0, second_pos))

        return vectors

    def _hor_bar_center_surf(self, height, z_bot, face):

        length = self.length + 2 * self.wall_thickness_short
        width = self.width + 2 * self.wall_thickness_long

        if face == 1:
            cov_long = 0.5 * self.d[eDir.Y] + self.z_cover
            if self.bot_dir == eDir.X:
                cov_long += self.d[eDir.X]
            cov_short = cov_long
        if face == 0:
            cov_long = self.wall_thickness_long - self.z_cover - 0.5 * self.d[eDir.X]
            cov_short = self.wall_thickness_short - self.z_cover - 0.5 * self.d[eDir.X]
            if self.bot_dir == eDir.X:
                cov_long -= self.d[eDir.Y]
                cov_short -= self.d[eDir.Y]

        clear_len = length - 2 * cov_short
        clear_width = width - 2 * cov_long

        base = AllplanGeo.Polyline3D()
        base += AllplanGeo.Point3D(-0.5 * clear_len, -
        0.5 * clear_width, z_bot)
        base += AllplanGeo.Point3D(0.5 * clear_len, -
        0.5 * clear_width, z_bot)
        base += AllplanGeo.Point3D(0.5 * clear_len,
                                   0.5 * clear_width, z_bot)
        base += AllplanGeo.Point3D(-0.5 * clear_len,
                                   0.5 * clear_width, z_bot)
        base += base.StartPoint

        path = AllplanGeo.Line3D(
            base.StartPoint, AllplanGeo.Vector3D(0, 0, height))

        err, surf = AllplanGeo.CreateSweptBRep3D(
            [base], path, False, False, None, 0)

        for hole in self.holes:
            err, surf = AllplanGeo.MakeSubtraction(
                surf, hole.get_hole_geo_with_cover_full_depth(self.hole_cover))

        return surf

    def create_placement_by_bar_base(self, bar_base, placement_line, dist_vec, inner_surf, d, start_cover, end_cover, position_key, layer = None):
        placement_list = []
        if layer == None:
            layer = self.main_reinf_layer
        # check each bar base to intersection with holes
        bar_vectors, cut_bar_indexes, cuted_by_hole, base_ver_pos = self.create_placements_by_surf(
            bar_base,
            d,
            self.holes,
            placement_line.GetVector().GetLength() -
            start_cover - end_cover,
            dist_vec,
            inner_surf,
            layer)

        # Fill dict of number positions of basic bars
        self.base_bar_pos[position_key] = base_ver_pos

        if len(cut_bar_indexes) > 0 and self.with_replacement_bars:
            for repl_poly in self.per_hole_surf_replacement_bars(bar_vectors, cuted_by_hole, bar_base):
                placement = create_placement_from_polylines(
                    [repl_poly],
                    d,
                    self.steel_grade,
                    self.concrete_grade,
                    dist_vec)
                placement = self.set_common_property([placement], layer)
                placement_list.extend(placement)
        return placement_list

    def create_placements_by_surf(self, bar_poly, d, holes_list, length, trans_vector, surf, layer = None):
        """
        TODO Description
        :param bar_poly:
        :param d:
        :param holes_list:
        :param length:
        :param trans_vector:
        :param surf:
        :return:
        """
        if layer == None:
            layer = self.main_reinf_layer
        # create empty container for whole bar placements
        standard_placement = []
        bar_base = AllplanGeo.Polyline3D(bar_poly)
        cur_vec = AllplanGeo.Vector3D()
        cut_bar_indexes = list()
        bar_vectors = AllplanGeo.Vector3DList()
        cuted_by_hole = dict()
        cur_index = -1
        standard_bar_pos = None
        while round(cur_vec.GetLength(), 9) <= length:
            cur_index += 1
            bar_vectors.append(cur_vec)
            need_cut = False

            for hole in holes_list:
                 # if recess_type == 2 ==> don't subtract reinforcement
                if (hole.recess_type == 1 and AllplanGeo.Intersecting(AllplanGeo.BSpline3D.CreatePolyline3D(bar_base),
                                        hole.get_hole_geo_with_cover(self.hole_cover))) or \
                                        (hole.recess_type == 0 and AllplanGeo.Intersecting(AllplanGeo.BSpline3D.CreatePolyline3D(bar_base),
                                        hole.get_hole_geo_with_cover_full_depth(self.hole_cover))):
                    need_cut = True

                    # Сохраняем индекс срезанного стержня
                    cut_bar_indexes.append(cur_index)

                    # Сохраняем какая дырка какой индекс срезала
                    if hole in cuted_by_hole.keys():
                        cuted_by_hole[hole].append(cur_index)
                    else:
                        cuted_by_hole[hole] = [cur_index]
                    break

            # if not need_cut:
            #     # add whole bar to placement container and go next
            #     standard_placement.append(bar_base)
            #     bar_base = AllplanGeo.Move(bar_base, trans_vector)
            #     cur_vec += trans_vector
            #     continue

            placements = get_cuted_bar_placements(bar_base,
                                                 d,
                                                 self.steel_grade,
                                                 self.concrete_grade,
                                                 surf,
                                                 self.min_rebar_segment,
                                                 pos_gen=ShapePosGenerator(self.vault.pm,
                                                                           shape_by_segments_comp))
            placements = self.set_common_property(placements, layer)

            self.reinf_ele_list.extend(placements)

            # create new whole placement
            if standard_placement:
                placement = create_placement_from_polylines(
                    standard_placement,
                    d,
                    self.steel_grade,
                    self.concrete_grade,
                    trans_vector,
                    pos_gen=ShapePosGenerator(self.vault.pm, shape_by_segments_comp))

                placement = self.set_common_property([placement], layer)
                self.reinf_ele_list.extend(placement)

                standard_bar_pos = self.vault.pm.last
            # clear standart placements container
            standard_placement.clear()
            # prepare next loop step
            bar_base = AllplanGeo.Move(bar_base, trans_vector)
            cur_vec += trans_vector

        # Create last placement if possible
        if standard_placement:
            placement = create_placement_from_polylines(
                standard_placement,
                d,
                self.steel_grade,
                self.concrete_grade,
                trans_vector,
                pos_gen=ShapePosGenerator(self.vault.pm, shape_by_segments_comp))
            placement = self.set_common_property([placement], layer)
            self.reinf_ele_list.extend(placement)

            standard_bar_pos = self.vault.pm.last
            standard_placement.clear()

        return bar_vectors, cut_bar_indexes, cuted_by_hole, standard_bar_pos

    def __get_wall_side_reinf_layer(self, wall_side):
        if not self.layer_reinf_input:
            return None

        if wall_side == "front":
            return self.layer_reinf_input['front_wall_layer']
        elif wall_side == "back":
            return self.layer_reinf_input['back_wall_layer']
        elif wall_side == "right":
            return self.layer_reinf_input['right_wall_layer']
        elif wall_side == "left":
            return self.layer_reinf_input['left_wall_layer']
        else:
            return self.layer_reinf_input['reinf_layer']
