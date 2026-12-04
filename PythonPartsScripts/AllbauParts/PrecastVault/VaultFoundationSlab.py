# Initial development – Allbau Software GmbH, http://www.allplan-tools.de
import NemAll_Python_Geometry as AllplanGeo
from AllbauLibrary.StdReinfShapeBuilder.ReinforcementShapeProperties import ReinforcementShapeProperties

from ..CommonGeometry.Holes import *
from ..CommonGeometry.MatrixProviders import BoxMatrixProvider
from ..CommonReinforcement.RectBarPlacement import RectBarPlacementWithHoles
from ..CommonReinforcement.RectBarPlacement import eDir
from ..CommonReinforcement.ShapeTools import shape_by_len_comp
from ..CommonReinforcement.MeshPlacements import create_mesh_placement_by_mesh_dimensions

from ..CommonReinforcement.PlacementTools import *

from .VaultTopSlab import PrecastVaultTopSlab
from .VaultPart import make_library_element


class PrecastVaultFoundationSlab(PrecastVaultTopSlab):
    """Represents  separate foundation slab for PrecastVault"""

    def __init__(self, base_pnt, height):
        super().__init__(base_pnt, height)
        self.part_type = 'Foundation_slab'

        self.ledge_length_short = super().vault.ledge_length_short
        self.ledge_length_long = super().vault.ledge_length_long
        self.bottom_slab_thickness = super().vault.bottom_slab_thickness

        self.ledge_x_size = self.length + 2 * \
                            self.wall_thickness_short + 2 * self.ledge_length_short
        self.ledge_y_size = self.width + 2 * \
                            self.wall_thickness_long + 2 * self.ledge_length_long
        self.ledge_z_size = self.bottom_slab_thickness
        # ---------- Default Reinforcement ----------
        if self.with_reinf:
            self.d = [16, 16]
            self.step = [200, 200]
            self.cover = [[20, 20], [20, 20]]
            self.pl_cover = [[50, 50], [50, 50]]
            self.z_cover = 30
            self.bot_dir = eDir.X
            self.has_top_mat = False
            self.d_top_mat = [16, 16]
            self.step_top_mat = [200, 200]

    def _lifter_top_level(self):
        return self.center.Z

    def create_lifters(self):
        if self.lifters_data['include_lifters']:
            self.create_slab_lifters()
        if self.lifters_data['include_pull_steel'] and self.lifters_data.get('pull_iron_placement', 'Slab') == 'Slab':
            self.create_pull_steel()

    def create_slab_lifters(self):
        """Lifters creation method"""
        length = self.length + 2 * self.wall_thickness_short - \
                 2 * self.lifters_data['lifters_x']
        width = self.width + 2 * self.wall_thickness_long - \
                2 * self.lifters_data['lifters_y']

        # corner points
        point_list = self.__fill_points_list(length, width)

        for pnt in point_list:
            placement_mat = AllplanGeo.Matrix3D()
            trans_vec = AllplanGeo.Vector3D(AllplanGeo.Point3D(), pnt)
            placement_mat.Translate(trans_vec)

            lib_ele = self.get_library_element(placement_mat)
            if lib_ele is not None:
                self.library_ele_list.append(lib_ele)

    def create_pull_steel(self):
        """Pull steel creation method"""
        point_list = self.__fill_centered_points_list(self.length, self.width, self.lifters_data['lifters_center'])

        for pnt in point_list:
            placement_mat = AllplanGeo.Matrix3D()
            trans_vec = AllplanGeo.Vector3D(AllplanGeo.Point3D(), pnt)
            placement_mat.Translate(trans_vec)
            lib_ele = make_library_element(self.lifters_data['pull_steel_spec'], placement_mat)
            if lib_ele is not None:
                self.library_ele_list.append(lib_ele)

    def __fill_points_list(self, length, width, top_level=None):
        return [AllplanGeo.Point3D(-0.5 * length, -0.5 * width, 0),
                AllplanGeo.Point3D(0.5 * length, -0.5 * width, 0),
                AllplanGeo.Point3D(0.5 * length, 0.5 * width, 0),
                AllplanGeo.Point3D(-0.5 * length, 0.5 * width, 0)]

    def __fill_centered_points_list(self, length, width, offset):
        return [AllplanGeo.Point3D(0, -0.5 * width + offset, 0),
                AllplanGeo.Point3D(0.5 * length - offset, 0, 0),
                AllplanGeo.Point3D(0, 0.5 * width - offset, 0),
                AllplanGeo.Point3D(-0.5 * length + offset, 0, 0)]

    def set_reinf_parameters(self, parameters):
        """
        Method sets reinforcement parameters for vault part
        :return:
        """
        if self.with_reinf:
            self.d = [parameters['d_x'], parameters['d_y']]
            self.step = [parameters['step_x'], parameters['step_y']]
            self.cover = [parameters['x_bar_cover'], parameters['y_bar_cover']]
            self.pl_cover = [parameters['x_placement_cover'],
                             parameters['y_placement_cover']]
            self.z_cover = parameters['z_cover']
            self.bot_dir = parameters['bot_dir']
            self.mesh_type = parameters['mesh_type']
            self.mesh_bending_dir = parameters['mesh_bending_dir']
            self.mesh_overlap = parameters['mesh_overlap']
            self.has_top_mat = parameters['top_mat']
            self.d_top_mat = [parameters['top_mat_d_x'],
                              parameters['top_mat_d_y']]
            self.step_top_mat = [
                parameters['top_mat_step_x'], parameters['top_mat_step_y']]

            self.mesh_type_top_mat = parameters['top_mat_mesh_type']
            self.bot_ang_mesh = parameters['bot_ang_mesh']
            self.bot_ang_mesh_mesh_type = parameters['bot_ang_mesh_mesh_type']
            self.bot_ang_mesh_wall_length = parameters['bot_ang_mesh_wall_length']
            self.bot_ang_mesh_slab_length = parameters['bot_ang_mesh_slab_length']
            self.reinf_layer = parameters['reinf_layer']
            self.reinf_layer_top_mat = parameters['reinf_layer_top_mat']

    def create_body_geo(self):
        return self.create_ledge()

    def create_ledge(self):

        axis = AllplanGeo.AxisPlacement3D(AllplanGeo.Point3D(-0.5 * self.ledge_x_size,
                                                             -0.5 * self.ledge_y_size,
                                                             -self.ledge_z_size),
                                          AllplanGeo.Vector3D(1000, 0, 0),
                                          AllplanGeo.Vector3D(0, 0, 1000))

        ledge_geo = AllplanGeo.BRep3D.CreateCuboid(
            axis, self.ledge_x_size, self.ledge_y_size, self.ledge_z_size)
        ledge_geo = self._add_holes(ledge_geo, self.vault.hole_data)

        return ledge_geo

    def create_reinforcement(self):

        mat_provider = BoxMatrixProvider(
            self.ledge_x_size, self.ledge_y_size, self.ledge_z_size)
        matrix = mat_provider.get_matrix('bottom')

        rplacer = RectBarPlacementWithHoles(
            self.ledge_x_size, self.ledge_y_size, matrix, self.hole_cover)
        rplacer.set_pos_enumerator(self.vault.pm)
        rplacer.steel_grade = self.steel_grade
        rplacer.concrete_grade = self.concrete_grade
        rplacer.d_x = self.d[eDir.X]
        rplacer.d_y = self.d[eDir.Y]
        rplacer.x_bar_cover = self.cover[eDir.X]
        rplacer.y_bar_cover = self.cover[eDir.Y]
        rplacer.x_placement_cover = self.pl_cover[eDir.X]
        rplacer.y_placement_cover = self.pl_cover[eDir.Y]
        rplacer.step_x = self.step[eDir.X]
        rplacer.step_y = self.step[eDir.Y]
        rplacer.bot_dir = self.bot_dir
        rplacer.z_cover = self.bottom_slab_thickness - rplacer.get_d(eDir.invert(rplacer.bot_dir)) - rplacer.get_d(rplacer.bot_dir) -  self.z_cover
        rplacer.min_rebar_segment = self.min_rebar_segment
        rplacer.consider_replacement_bars = self.with_replacement_bars
        rplacer.replacement_bars_multiplier = self.vault.replacement_bars_multiplier

        if self.holes:
            for hole in self.holes:
                reinf_concrete_distance = self.bottom_slab_thickness - rplacer.get_d(eDir.invert(rplacer.bot_dir)) / 2. -  self.z_cover
                rplacer.add_hole(hole, reinf_concrete_distance)

        placements = rplacer.create_reinforcement()
        placements = self.set_common_property(placements, self.reinf_layer)

        self.reinf_ele_list.extend(placements)

        base_ver_shape = rplacer.get_basic_shape_for_direction(eDir.X)
        base_ver_pos = self.vault.pm.get_shape_pos(
            base_ver_shape, shape_by_len_comp)
        self.base_bar_pos[self.part_type + '_bottom_x'] = base_ver_pos

        base_hor_shape = rplacer.get_basic_shape_for_direction(eDir.Y)
        base_hor_pos = self.vault.pm.get_shape_pos(
            base_hor_shape, shape_by_len_comp)
        self.base_bar_pos[self.part_type + '_bottom_y'] = base_hor_pos

        if self.has_top_mat:
            rplacer = RectBarPlacementWithHoles(
                self.ledge_x_size, self.ledge_y_size, matrix, self.hole_cover)
            rplacer.set_pos_enumerator(self.vault.pm)
            rplacer.steel_grade = self.steel_grade
            rplacer.concrete_grade = self.concrete_grade
            rplacer.d_x = self.d_top_mat[eDir.X]
            rplacer.d_y = self.d_top_mat[eDir.Y]
            rplacer.x_bar_cover = self.cover[eDir.X]
            rplacer.y_bar_cover = self.cover[eDir.Y]
            rplacer.x_placement_cover = self.pl_cover[eDir.X]
            rplacer.y_placement_cover = self.pl_cover[eDir.Y]
            rplacer.step_x = self.step_top_mat[eDir.X]
            rplacer.step_y = self.step_top_mat[eDir.Y]
            rplacer.z_cover = self.z_cover
            # Outermost top-mat layer (from the top face) matches the outermost bottom-mat layer
            # (from the bottom face), which is invert(bot_dir).
            rplacer.bot_dir = eDir.invert(self.bot_dir)
            rplacer.min_rebar_segment = self.min_rebar_segment
            rplacer.consider_replacement_bars = self.with_replacement_bars
            rplacer.replacement_bars_multiplier = self.vault.replacement_bars_multiplier

            if self.holes:
                for hole in self.holes:
                    reinf_concrete_distance = rplacer.z_cover + rplacer.get_d(eDir.invert(rplacer.bot_dir)) / 2. + rplacer.get_d(rplacer.bot_dir)
                    rplacer.add_hole(hole, reinf_concrete_distance)

            placements = rplacer.create_reinforcement()

            base_ver_shape_b = rplacer.get_basic_shape_for_direction(eDir.X)
            base_ver_pos_b = self.vault.pm.get_shape_pos(
                base_ver_shape_b, shape_by_len_comp)
            self.base_bar_pos[self.part_type + '_top_x'] = base_ver_pos_b

            base_hor_shape_b = rplacer.get_basic_shape_for_direction(eDir.Y)
            base_hor_pos_b = self.vault.pm.get_shape_pos(
                base_hor_shape_b, shape_by_len_comp)
            self.base_bar_pos[self.part_type + '_top_y'] = base_hor_pos_b

            placements = self.set_common_property(placements, self.reinf_layer_top_mat)
            self.reinf_ele_list.extend(placements)

        if self.with_supplemental_bars:
            self.add_hole_reinforcement()

    def create_mesh_reinforcement(self):
        bend_dir = AllplanReinf.MeshBendingDirection.LongitudinalBars
        if self.mesh_bending_dir == 'Cross':
            bend_dir = AllplanReinf.MeshBendingDirection.CrossBars

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        shape_builder.AddPoints([
            (AllplanGeo.Point2D(-self.ledge_x_size / 2., 0),
             self.cover[eDir.X][0]),
            (AllplanGeo.Point2D(self.ledge_x_size / 2., 0), 0),
            (self.cover[eDir.X][0])])

        shape_props = ReinforcementShapeProperties.mesh(self.mesh_type, bend_dir,
                                                        5,  # <- This is up to user
                                                        -1,
                                                        AllplanReinf.BendingShapeType.Freeform)
        shape = shape_builder.CreateShape(shape_props)

        result = []
        if shape.IsValid():
            value_list = [(shape, 0)]
            placement_list = []
            create_mesh_placement_by_mesh_dimensions(shape,
                                                     AllplanGeo.Point3D(0, -self.ledge_y_size / 2.,
                                                                        self.center.Z - self.ledge_z_size + self.z_cover),
                                                     AllplanGeo.Point3D(0, self.ledge_y_size / 2.,
                                                                        self.center.Z - self.ledge_z_size + self.z_cover),
                                                     1, self.cover[eDir.Y][0], self.cover[eDir.Y][0],
                                                     placement_list, self.mesh_overlap)
            placement_list = self.set_common_property(placement_list, self.reinf_layer)
            self.reinf_ele_list.extend(placement_list)

        if self.has_top_mat:
            shape_builder = AllplanReinf.ReinforcementShapeBuilder()

            shape_builder.AddPoints([
                (AllplanGeo.Point2D(-self.ledge_x_size / 2., 0),
                 self.cover[eDir.X][0]),
                (AllplanGeo.Point2D(self.ledge_x_size / 2., 0), 0),
                (self.cover[eDir.X][0])])

            shape_props = ReinforcementShapeProperties.mesh(self.mesh_type_top_mat, bend_dir,
                                                            5,  # <- This is up to user
                                                            -1,
                                                            AllplanReinf.BendingShapeType.Freeform)
            shape = shape_builder.CreateShape(shape_props)

            result = []
            if shape.IsValid():
                value_list = [(shape, 0)]
                placement_list = []
                create_mesh_placement_by_mesh_dimensions(shape,
                                                         AllplanGeo.Point3D(0, -self.ledge_y_size / 2.,
                                                                            self.center.Z - self.z_cover),
                                                         AllplanGeo.Point3D(0, self.ledge_y_size / 2.,
                                                                            self.center.Z - self.z_cover),
                                                         1, self.cover[eDir.Y][0], self.cover[eDir.Y][0],
                                                         placement_list, self.mesh_overlap)
                placement_list = self.set_common_property(placement_list, self.reinf_layer_top_mat)
                self.reinf_ele_list.extend(placement_list)

        if self.with_supplemental_bars:
            self.add_hole_reinforcement()

    def supplemental_bar_surf(self, bar_base_cover=20):
        if not self._suppl_surf:
            result_surf = dict()
            length = self.length + 2 * \
                     (self.wall_thickness_short + self.ledge_length_short - bar_base_cover)
            width = self.width + 2 * \
                    (self.wall_thickness_long + self.ledge_length_long - bar_base_cover)

            base = AllplanGeo.Polyline3D()
            base += AllplanGeo.Point3D(-0.5 * length, -0.5 * width, self.center.Z)
            base += AllplanGeo.Point3D(0.5 * length, -0.5 * width, self.center.Z)
            base += AllplanGeo.Point3D(0.5 * length, 0.5 * width, self.center.Z)
            base += AllplanGeo.Point3D(-0.5 * length, 0.5 * width, self.center.Z)
            base += base.StartPoint

            err, surf = AllplanGeo.CreatePlanarBRep3D(base)
            result_surf['bottom'] = surf
            if not err:
                self._suppl_surf = result_surf

        return self._suppl_surf

    def supplemental_bar_move_vec(self, side, hole, line_number):

        vectors = list()
        thickness = self.bottom_slab_thickness
        first_pos = thickness - self.z_cover - \
                    self.d[0] - self.d[1] - 0.5 * self.sup_bars_dia
        if line_number % 2 > 0 and isinstance(hole, RoundHoleFree):  # odd number
            first_pos -= self.sup_bars_dia
        vectors.append(AllplanGeo.Vector3D(0, 0, first_pos))
        # for inner reinf mat

        # for outer reinf mat
        if self.has_top_mat:
            second_pos = self.z_cover + self.d[0] + \
                         self.d[1] + 0.5 * self.sup_bars_dia
            if line_number % 2 > 0 and isinstance(hole, RoundHoleFree):  # odd number
                second_pos += self.sup_bars_dia
            vectors.append(AllplanGeo.Vector3D(0, 0, second_pos))

        return vectors

    def get_reinf_sections_dims(self, proj_str):
        cover_dim = DimLineData()
        # ---------- top mat cover points ----------
        points = AllplanGeo.Point3DList()
        points.append(self.center)
        points.append(AllplanGeo.Point3D(
            self.center.X, self.center.Y, self.center.Z - self.z_cover))

        if proj_str == 'front':
            offs_vec = AllplanGeo.Vector2D(0.25 * self.length, 0)
        else:
            offs_vec = AllplanGeo.Vector2D(0.25 * self.width, 0)
        dir_vec = AllplanGeo.Vector2D(0, 1000)

        cover_dim.push_back(points, offs_vec, dir_vec)

        # ---------- bot mat cover points ----------
        if self.has_top_mat:
            bot_level = self.center.Z - self.bottom_slab_thickness
            points = AllplanGeo.Point3DList()
            points.append(AllplanGeo.Point3D(
                self.center.X, self.center.Y, bot_level))
            points.append(AllplanGeo.Point3D(
                self.center.X, self.center.Y, bot_level + self.z_cover))
            cover_dim.push_back(points, offs_vec, dir_vec)

        return cover_dim

    def get_reinf_labels(self, proj_str, placement_pnt):
        label_prop = AllplanReinf.ReinforcementLabelProperties()

        label_prop.ShowBarDiameter = True
        label_prop.ShowBarCount = True
        label_prop.ShowBarDistance = True
        label_prop.ShowTwoLineText = False

        labels = AllplanReinf.ReinforcementLabelList()

        key_list = ['_top_x', '_top_y', '_bottom_x', '_bottom_y']
        if proj_str == 'right':
            key_list = ['_top_y', '_top_x', '_bottom_y', '_bottom_x']
        # top mat
        # В фронтальной проекции размещение вдоль X всегда будет точками, а вдоль Y линиями
        pointer_prop = AllplanReinf.ReinforcementLabelPointerProperties(
            60, True, 500)
        label1 = AllplanReinf.ReinforcementLabel(AllplanReinf.Bar, AllplanReinf.LabelWithDimensionLine,
                                                 self.base_bar_pos[self.part_type +
                                                                   key_list[0]],
                                                 label_prop,
                                                 pointer_prop,
                                                 False, 300)

        label_prop.ShowTwoLineText = True
        label2 = AllplanReinf.ReinforcementLabel(AllplanReinf.Bar, AllplanReinf.LabelWithPointer,
                                                 self.base_bar_pos[self.part_type +
                                                                   key_list[1]],
                                                 label_prop,
                                                 1, 0.4,
                                                 AllplanGeo.Vector2D(0, 600),
                                                 AllplanGeo.Angle())

        labels.append(label1)
        labels.append(label2)

        # bottom mat
        if self.has_top_mat:
            pointer_prop = AllplanReinf.ReinforcementLabelPointerProperties(
                60, True, 500)
            label_prop.ShowTwoLineText = False
            label3 = AllplanReinf.ReinforcementLabel(AllplanReinf.Bar, AllplanReinf.LabelWithDimensionLine,
                                                     self.base_bar_pos[self.part_type +
                                                                       key_list[2]],
                                                     label_prop,
                                                     pointer_prop,
                                                     False, -300)

            label_prop.ShowTwoLineText = True
            label4 = AllplanReinf.ReinforcementLabel(AllplanReinf.Bar, AllplanReinf.LabelWithPointer,
                                                     self.base_bar_pos[self.part_type +
                                                                       key_list[3]],
                                                     label_prop,
                                                     1, 0.6,
                                                     AllplanGeo.Vector2D(
                                                         0, 600),
                                                     AllplanGeo.Angle())

            labels.append(label3)
            labels.append(label4)

        return labels

