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

from .PartReinforcement import VaultPartReinforcement


class PrecastVaultTopSlab(VaultPartReinforcement):
    """Represents PrecastVault top slab"""

    def __init__(self, base_pnt, height):
        super().__init__(base_pnt, height)
        self.part_type = 'Top_slab'
        self.dropkey_depth = self.vault.dropkey_depth
        self.dropkey_width = self.vault.dropkey_width
        self.top_slab_thickness = self.vault.top_slab_thickness
        # ---------- Slab sizes ----------
        self.x_size = self.length + 2 * self.wall_thickness_short
        self.y_size = self.width + 2 * self.wall_thickness_long
        self.z_size = self.top_slab_thickness

        # ---------- Default Reinforcement ----------
        if self.with_reinf:
            del self.pl_cover_long, self.pl_cover_short
            self.d = [16, 16]
            self.step = [200, 200]
            self.cover = [[20, 20], [20, 20]]
            self.pl_cover = [[50, 50], [50, 50]]
            self.z_cover = 30
            self.bot_dir = eDir.X
            self.has_top_mat = False
            self.d_top_mat = [16, 16]
            self.step_top_mat = [200, 200]

    def set_reinf_parameters(self, parameters):
        """
        Method sets reinforcement parameters for vault part
        :return:
        """
        if self.with_reinf:
            self.d = [parameters['d_x'], parameters['d_y']]
            print(self.d[0], 'Jhooooon')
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
            self.mesh_type_top_mat = parameters['top_mat_mesh_type']
            self.d_top_mat = [parameters['top_mat_d_x'],
                              parameters['top_mat_d_y']]
            self.step_top_mat = [
                parameters['top_mat_step_x'], parameters['top_mat_step_y']]
            self.reinf_layer = parameters['reinf_layer']
            self.reinf_layer_top_mat = parameters['reinf_layer_top_mat']

    def create(self):
        """
        Main creation method
        """
        body_geo = self.create_body_geo()

        if self.vault.has_baffle:
            body_geo = self.add_baffle_slots(body_geo)

        _, polyhedron = AllplanGeo.CreatePolyhedron(body_geo, AllplanGeo.ApproximationSettings(
            AllplanGeo.eApproximationSettingsType.ASET_BREP_TESSELATION, 0.5))
        main_geometry = AllplanBasisElements.ModelElement3D(self.com_prop, polyhedron)

        self.model_ele_list.append(main_geometry)

        # self.model_ele_list.append(
        #     AllplanBasisElements.ModelElement3D(self.com_prop, body_geo)
        # )

        if self.lifters_data['include_lifters']:
            self.create_lifters()

        if self.with_reinf and self.vault.reinforcement_mode == 0:
            self.create_reinforcement()
        if self.with_reinf and self.vault.reinforcement_mode == 1:
            self.create_mesh_reinforcement()

    def create_body_geo(self):
        max_wall = max(self.wall_thickness_long, self.wall_thickness_short)
        if self.dropkey_width < max_wall:
            self.dropkey_width = max_wall
            dropkey_delta = 0
        else:
            dropkey_delta = self.dropkey_width - \
                            max(self.wall_thickness_long, self.wall_thickness_short)
        x_size = self.length - 2 * dropkey_delta
        y_size = self.width - 2 * dropkey_delta
        z_size = self.dropkey_depth
        axis = AllplanGeo.AxisPlacement3D(AllplanGeo.Point3D(-0.5 * x_size, 0.5 * y_size, self.center.Z),
                                          AllplanGeo.Vector3D(1000, 0, 0),
                                          AllplanGeo.Vector3D(0, 0, -1000))

        brep1 = AllplanGeo.BRep3D.CreateCuboid(axis, x_size, y_size, z_size)

        axis = AllplanGeo.AxisPlacement3D(AllplanGeo.Point3D(-0.5 * self.x_size, -0.5 * self.y_size, self.center.Z),
                                          AllplanGeo.Vector3D(1000, 0, 0),
                                          AllplanGeo.Vector3D(0, 0, 1000))
        brep2 = AllplanGeo.BRep3D.CreateCuboid(
            axis, self.x_size, self.y_size, self.z_size)

        err, body_geo = AllplanGeo.MakeUnion(brep1, brep2)

        if err == AllplanGeo.eOK:
            body_geo = self._add_holes(body_geo, self.vault.hole_data)

            return body_geo

    def create_lifters(self):
        """Lifters creation method"""
        length = self.length + 2 * self.wall_thickness_short - \
                 2 * self.lifters_data['lifters_x']
        width = self.width + 2 * self.wall_thickness_long - \
                2 * self.lifters_data['lifters_y']
        top_level = self._lifter_top_level()

        point_list = self.__fill_points_list(length, width, top_level)

        for pnt in point_list:
            placement_mat = AllplanGeo.Matrix3D()
            trans_vec = AllplanGeo.Vector3D(AllplanGeo.Point3D(), pnt)
            placement_mat.Translate(trans_vec)

            lib_ele = self.get_library_element(placement_mat)
            if lib_ele is not None:
                self.library_ele_list.append(lib_ele)

    def __fill_points_list(self, length, width, top_level):
        return [AllplanGeo.Point3D(-0.5 * length, -0.5 * width, top_level),
                AllplanGeo.Point3D(0.5 * length, -0.5 * width, top_level),
                AllplanGeo.Point3D(0.5 * length, 0.5 * width, top_level),
                AllplanGeo.Point3D(-0.5 * length, 0.5 * width, top_level)]

    def create_reinforcement(self):

        mat_provider = BoxMatrixProvider(self.x_size, self.y_size, self.z_size)
        matrix = mat_provider.get_matrix('top')
        matrix.Translate(AllplanGeo.Vector3D(
            0, 0, self.center.Z - self.z_size))

        rplacer = RectBarPlacementWithHoles(
            self.x_size, self.y_size, matrix, self.hole_cover)
        rplacer.set_pos_enumerator(self.vault.pm)
        rplacer.steel_grade = self.steel_grade
        rplacer.concrete_grade = self.concrete_grade
        rplacer.d_x = self.d[eDir.X]
        rplacer.d_y = self.d[eDir.Y]
        rplacer.x_bar_cover = self.cover[eDir.X]
        rplacer.y_bar_cover = self.cover[eDir.Y]
        rplacer.x_placement_cover = self.pl_cover[eDir.X]
        rplacer.y_placement_cover = self.pl_cover[eDir.Y]
        rplacer.z_cover = self.z_cover
        rplacer.step_x = self.step[eDir.X]
        rplacer.step_y = self.step[eDir.Y]
        rplacer.bot_dir = self.bot_dir
        rplacer.min_rebar_segment = self.min_rebar_segment
        rplacer.consider_replacement_bars = self.with_replacement_bars
        rplacer.replacement_bars_multiplier = self.vault.replacement_bars_multiplier
        
        if self.holes:
            for hole in self.holes:
                reinf_concrete_distance = rplacer.z_cover + rplacer.get_d(eDir.invert(rplacer.bot_dir)) / 2. + rplacer.get_d(rplacer.bot_dir)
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
                self.x_size, self.y_size, matrix, self.hole_cover)
            rplacer.set_pos_enumerator(self.vault.pm)
            rplacer.steel_grade = self.steel_grade
            rplacer.concrete_grade = self.concrete_grade
            rplacer.d_x = self.d_top_mat[eDir.X]
            rplacer.d_y = self.d_top_mat[eDir.Y]
            rplacer.x_bar_cover = self.cover[eDir.X]
            rplacer.y_bar_cover = self.cover[eDir.Y]
            rplacer.x_placement_cover = self.pl_cover[eDir.X]
            rplacer.y_placement_cover = self.pl_cover[eDir.Y]
            rplacer.z_cover = self.z_cover
            rplacer.step_x = self.step_top_mat[eDir.X]
            rplacer.step_y = self.step_top_mat[eDir.Y]
            # Outermost top-mat layer (from the top face) matches the outermost bottom-mat layer
            # (from the bottom face), which is bot_dir.
            rplacer.bot_dir = eDir.invert(self.bot_dir)
            rplacer.min_rebar_segment = self.min_rebar_segment
            rplacer.consider_replacement_bars = self.with_replacement_bars
            rplacer.replacement_bars_multiplier = self.vault.replacement_bars_multiplier

            if self.holes:
                for hole in self.holes:
                    reinf_concrete_distance = self.top_slab_thickness - \
                                              rplacer.z_cover - \
                                              rplacer.get_d(eDir.invert(rplacer.bot_dir)) / 2.
                    rplacer.add_hole(hole, reinf_concrete_distance)

            z_dist = self.top_slab_thickness - 2 * \
                     rplacer.z_cover - rplacer.d_x - rplacer.d_y
            placements = rplacer.create_reinforcement()

            base_ver_shape_t = rplacer.get_basic_shape_for_direction(eDir.X)
            base_ver_pos_t = self.vault.pm.get_shape_pos(
                base_ver_shape_t, shape_by_len_comp)
            self.base_bar_pos[self.part_type + '_top_x'] = base_ver_pos_t

            base_hor_shape_t = rplacer.get_basic_shape_for_direction(eDir.Y)
            base_hor_pos_t = self.vault.pm.get_shape_pos(
                base_hor_shape_t, shape_by_len_comp)
            self.base_bar_pos[self.part_type + '_top_y'] = base_hor_pos_t

            placements = self.set_common_property(placements, self.reinf_layer_top_mat)

            for placement in placements:
                placement.Move(AllplanGeo.Vector3D(0, 0, z_dist))
                self.reinf_ele_list.append(placement)

        if self.with_supplemental_bars:
            self.add_hole_reinforcement()

    def create_mesh_reinforcement(self):
        bend_dir = AllplanReinf.MeshBendingDirection.LongitudinalBars
        if self.mesh_bending_dir == 'Cross':
            bend_dir = AllplanReinf.MeshBendingDirection.CrossBars

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        shape_builder.AddPoints([
            (AllplanGeo.Point2D(-self.x_size / 2., 0), self.cover[eDir.X][0]),
            (AllplanGeo.Point2D(self.x_size / 2., 0), 0),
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
                                                     AllplanGeo.Point3D(0, -self.y_size / 2.,
                                                                        self.center.Z + self.z_cover),
                                                     AllplanGeo.Point3D(0, self.y_size / 2.,
                                                                        self.center.Z + self.z_cover),
                                                     1, self.cover[eDir.Y][0], self.cover[eDir.Y][0],
                                                     placement_list, self.mesh_overlap)

            placement_list = self.set_common_property(placement_list, self.reinf_layer)
            self.reinf_ele_list.extend(placement_list)

        if self.has_top_mat:
            shape_builder = AllplanReinf.ReinforcementShapeBuilder()

            shape_builder.AddPoints([
                (AllplanGeo.Point2D(-self.x_size / 2., 0),
                 self.cover[eDir.X][0]),
                (AllplanGeo.Point2D(self.x_size / 2., 0), 0),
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
                                                         AllplanGeo.Point3D(0, -self.y_size / 2.,
                                                                            self.center.Z + self.z_size - self.z_cover),
                                                         AllplanGeo.Point3D(0, self.y_size / 2.,
                                                                            self.center.Z + self.z_size - self.z_cover),
                                                         1, self.cover[eDir.Y][0], self.cover[eDir.Y][0],
                                                         placement_list, self.mesh_overlap)
                placement_list = self.set_common_property(placement_list, self.reinf_layer_top_mat)
                self.reinf_ele_list.extend(placement_list)

        if self.with_supplemental_bars:
            self.add_hole_reinforcement()

    def _lifter_top_level(self):
        return self.center.Z + self.top_slab_thickness

    def supplemental_bar_surf(self, bar_base_cover=20):
        if not self._suppl_surf:
            result_surf = dict()
            length = self.length + 2 * \
                     (self.wall_thickness_short - bar_base_cover)
            width = self.width + 2 * (self.wall_thickness_long - bar_base_cover)

            base = AllplanGeo.Polyline3D()
            base += AllplanGeo.Point3D(-0.5 * length, -0.5 * width, self.center.Z)
            base += AllplanGeo.Point3D(0.5 * length, -0.5 * width, self.center.Z)
            base += AllplanGeo.Point3D(0.5 * length, 0.5 * width, self.center.Z)
            base += AllplanGeo.Point3D(-0.5 * length, 0.5 * width, self.center.Z)
            base += base.StartPoint

            err, surf = AllplanGeo.CreatePlanarBRep3D(base)
            result_surf['top'] = surf
            if not err:
                self._suppl_surf = result_surf
        return self._suppl_surf

    def supplemental_bar_move_vec(self, side, hole, line_number):

        vectors = list()

        # for inner reinf mat
        first_pos = self.z_cover + self.d[0] + \
                    self.d[1] + 0.5 * self.sup_bars_dia
        if line_number % 2 > 0 and isinstance(hole, RoundHoleFree):  # odd number
            first_pos += self.sup_bars_dia
        vectors.append(AllplanGeo.Vector3D(0, 0, first_pos))

        # for outer reinf mat
        if self.has_top_mat:
            thickness = self.top_slab_thickness
            second_pos = thickness - self.z_cover - \
                         self.d[0] - self.d[1] - 0.5 * self.sup_bars_dia
            if line_number % 2 > 0 and isinstance(hole, RoundHoleFree):  # odd number
                second_pos -= self.sup_bars_dia
            vectors.append(AllplanGeo.Vector3D(0, 0, second_pos))

        return vectors

    def get_reinf_sections_dims(self, proj_str):
        cover_dim = DimLineData()
        # ---------- dim points ----------
        points = AllplanGeo.Point3DList()
        points.append(AllplanGeo.Point3D(
            self.center.X, self.center.Y, self.center.Z + self.z_cover))
        points.append(AllplanGeo.Point3D(
            self.center.X, self.center.Y, self.center.Z - self.dropkey_depth))

        if proj_str == 'front':
            offs_vec = AllplanGeo.Vector2D(0.25 * self.length, 0)
        else:
            offs_vec = AllplanGeo.Vector2D(0.25 * self.width, 0)
        dir_vec = AllplanGeo.Vector2D(0, 1000)

        cover_dim.push_back(points, offs_vec, dir_vec)

        # ---------- bot mat cover points ----------
        if self.has_top_mat:
            top_level = self.center.Z + self.top_slab_thickness
            points = AllplanGeo.Point3DList()
            points.append(AllplanGeo.Point3D(
                self.center.X, self.center.Y, top_level))
            points.append(AllplanGeo.Point3D(
                self.center.X, self.center.Y, top_level - self.z_cover))
            cover_dim.push_back(points, offs_vec, dir_vec)

        return cover_dim

    def get_reinf_labels(self, proj_str, placement_pnt):
        label_prop = AllplanReinf.ReinforcementLabelProperties()

        label_prop.ShowBarDiameter = True
        label_prop.ShowBarCount = True
        label_prop.ShowBarDistance = True
        label_prop.ShowTwoLineText = False

        labels = AllplanReinf.ReinforcementLabelList()

        # Default for front proj
        key_list = ['_bottom_x', '_bottom_y', '_top_x', '_top_y']
        if proj_str == 'right':
            key_list = ['_bottom_y', '_bottom_x', '_top_y', '_top_x']

            # bottom mat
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
                                                 AllplanGeo.Vector2D(0, -600),
                                                 AllplanGeo.Angle())
        labels.append(label1)
        labels.append(label2)

        # top mat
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
