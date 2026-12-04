# Initial development – Allbau Software GmbH, http://www.allplan-tools.de
import NemAll_Python_Geometry as AllplanGeo
import math
import AllbauLibrary.StdReinfShapeBuilder.MeshPlacementBuilder as MeshPlacementBuilder
from AllbauLibrary.StdReinfShapeBuilder.RotationAngles import RotationAngles
from AllbauLibrary.StdReinfShapeBuilder.ReinforcementShapeProperties import ReinforcementShapeProperties

from ..Manhole.ManholeEnums import ePartConnectionType
from ..CommonGeometry.Holes import *
from ..CommonGeometry.MatrixProviders import BoxMatrixProvider
from ..CommonReinforcement.RectBarPlacement import RectBarPlacementWithHoles
from ..CommonReinforcement.RectBarPlacement import eDir
from ..CommonReinforcement.RectBarPlacement import calc_surf_replacement_vectors
from ..CommonReinforcement.MeshPlacements import create_mesh_placement_by_mesh_dimensions

from ..CommonReinforcement.PlacementTools import *

from .PartReinforcement import VaultPartReinforcement


class PrecastVaultTopPart(VaultPartReinforcement):
    """Represents PrecastVault part with top slab"""
    def __init__(self, base_pnt, height):
        super().__init__(base_pnt, height)
        self.part_type = 'Top_part'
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
            self.bar_config = 3
            self.horizontal_leg_length = 50
            self.vertical_leg_length = 50
            self.overlap_length = 50
            self.has_top_mat = False
            self.d_top_mat = [16, 16]
            self.step_top_mat = [200, 200]


    def set_reinf_parameters(self, parameters):
        super().set_reinf_parameters(parameters)
        self.single_mat_mode = parameters['single_mat_mode_base']
        self.reinf_layer = parameters['reinf_layer']

    def set_slab_parameters(self, parameters):
        """
        TODO Description
        :return:
        """
        if self.with_reinf:
            self.has_top_mat = parameters['top_mat']
            self.d_s = [parameters['d_x'], parameters['d_y']]
            self.step_s = [parameters['step_x'],
                           parameters['step_y']]
            self.d_top_mat = [parameters['top_mat_d_x'], parameters['top_mat_d_y']]
            self.step_top_mat = [parameters['top_mat_step_x'],
                           parameters['top_mat_step_y']]
            self.cover_s = [parameters['x_bar_cover'],
                            parameters['y_bar_cover']]

            self.cover_top_w = parameters['bar_cover_top_w']
            self.cover = [list(self.cover[eDir.X]), list(self.cover[eDir.Y])]
            self.cover[eDir.X][1] = self.cover_top_w # Change wall cover for bottom
            self.cover[eDir.Y][1] = self.cover_top_w # Change wall cover for bottom

            self.pl_cover_long = [list(self.pl_cover_long[eDir.X]), list(self.pl_cover_long[eDir.Y])]
            self.pl_cover_long[eDir.Y][1] += self.cover_top_w # Change wall cover for bottom

            self.pl_cover_short = [list(self.pl_cover_short[eDir.X]), list(self.pl_cover_short[eDir.Y])]
            self.pl_cover_short[eDir.Y][1] += self.cover_top_w # Change wall cover for bottom

            self.pl_cover_s = [parameters['x_placement_cover'],
                               parameters['y_placement_cover']]
            self.z_cover_s = parameters['z_cover']
            self.bot_dir_s = parameters['bot_dir']
            self.mesh_type_s = parameters['mesh_type']
            self.mesh_overlap = parameters['mesh_overlap']
            self.mesh_bending_dir_s = parameters['mesh_bending_dir']
            self.mesh_type_top_mat_s = parameters['top_mat_mesh_type']

            self.top_ang_mesh = parameters['top_ang_mesh']
            self.top_ang_mesh_mesh_type = parameters['top_ang_mesh_mesh_type']
            self.top_ang_mesh_wall_length = parameters['top_ang_mesh_wall_length']
            self.top_ang_mesh_slab_length = parameters['top_ang_mesh_slab_length']

            self.bar_config = parameters['bar_config']
            self.L_bar_d = parameters['L_bar_d']
            self.horizontal_leg_length = parameters['horizontal_leg_length'] # For 0 an 1 config
            self.vertical_leg_length = parameters['vertical_leg_length'] # for 0 config
            self.overlap_length = parameters['overlap_length'] # for 2 config

            self.reinf_layer_s = parameters['reinf_layer']
            self.reinf_layer_top_mat = parameters['reinf_layer_top_mat']

    def create(self):
        """
        Main creation method
        """
        self.body_geo = self.create_body_geo()

        if self.vault.has_baffle:
            self.body_geo = self.add_baffle_slots(self.body_geo)

        _, polyhedron = AllplanGeo.CreatePolyhedron(self.body_geo, AllplanGeo.ApproximationSettings(
            AllplanGeo.eApproximationSettingsType.ASET_BREP_TESSELATION, 0.5))
        main_geometry = AllplanBasisElements.ModelElement3D(self.com_prop, polyhedron)

        self.model_ele_list.append(main_geometry)

        if self.lifters_data['include_lifters']:
            if self.lifters_data['foundation_lifters'] == 'Walls':
                self.create_lifters()  # <-- Call parent method
            else:
                self.create_slab_lifters()

        if self.with_reinf and self.vault.reinforcement_mode == 0:
            self.create_reinforcement()
        if self.with_reinf and self.vault.reinforcement_mode == 1:
            self.create_mesh_reinforcement()

    def create_body_geo(self):
        wall_geo = self.create_body()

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
        axis = AllplanGeo.AxisPlacement3D(AllplanGeo.Point3D(-0.5 * x_size, 0.5 * y_size, self.center.Z + self.height),
                                          AllplanGeo.Vector3D(1000, 0, 0),
                                          AllplanGeo.Vector3D(0, 0, -1000))

        dropkey_brep = AllplanGeo.BRep3D.CreateCuboid(axis, x_size, y_size, z_size)

        axis = AllplanGeo.AxisPlacement3D(AllplanGeo.Point3D(-0.5 * self.x_size, -0.5 * self.y_size, self.center.Z + self.height),
                                          AllplanGeo.Vector3D(1000, 0, 0),
                                          AllplanGeo.Vector3D(0, 0, 1000))
        slab_brep = AllplanGeo.BRep3D.CreateCuboid(
            axis, self.x_size, self.y_size, self.z_size)

        err, slab_dropkey_geo = AllplanGeo.MakeUnion(dropkey_brep, slab_brep)

        if err == AllplanGeo.eOK:
            err, body_geo = AllplanGeo.MakeUnion(slab_dropkey_geo, wall_geo)
            if err == AllplanGeo.eOK:
                body_geo = self._add_holes(body_geo, self.vault.hole_data)

            return body_geo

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

    def __fill_points_list(self, length, width, top_level):
        return [AllplanGeo.Point3D(-0.5 * length, -0.5 * width, top_level),
                AllplanGeo.Point3D(0.5 * length, -0.5 * width, top_level),
                AllplanGeo.Point3D(0.5 * length, 0.5 * width, top_level),
                AllplanGeo.Point3D(-0.5 * length, 0.5 * width, top_level)]

    def _lifter_top_level(self):
        return self.center.Z + self.height + self.top_slab_thickness

    def create_mesh_reinforcement(self):
        # First layer wall mesh
        self.create_wall_mesh_reinforcement()
        # Second layer wall mesh
        if self.second_layer_raiser_mesh:
            self.create_wall_mesh_reinforcement(self.second_layer_cover_raiser_mesh)
        self.create_top_slab_mesh_reinforcement()

        if self.top_ang_mesh:
            self.add_top_ang_meshes()

        if self.with_supplemental_bars:
            self.add_hole_reinforcement()

    def create_top_slab_mesh_reinforcement(self):
        bend_dir = AllplanReinf.MeshBendingDirection.LongitudinalBars
        if self.mesh_bending_dir_s == 'Cross':
            bend_dir = AllplanReinf.MeshBendingDirection.CrossBars

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        shape_builder.AddPoints([
            (AllplanGeo.Point2D(-self.x_size / 2., 0),
             self.cover_s[eDir.X][0]),
            (AllplanGeo.Point2D(self.x_size / 2., 0), 0),
            (self.cover_s[eDir.X][0])])

        shape_props = ReinforcementShapeProperties.mesh(self.mesh_type_s, bend_dir,
                                                        5,  # <- This is up to user
                                                        -1,
                                                        AllplanReinf.BendingShapeType.Freeform)
        shape = shape_builder.CreateShape(shape_props)

        if shape.IsValid():
            placement_list = []
            create_mesh_placement_by_mesh_dimensions(shape,
                                                     AllplanGeo.Point3D(0, -self.y_size / 2.,
                                                                        self.center.Z + self.height + self.z_size - self.z_cover_s),
                                                     AllplanGeo.Point3D(0, self.y_size / 2.,
                                                                        self.center.Z + self.height + self.z_size - self.z_cover_s),
                                                     1, self.cover_s[eDir.Y][0], self.cover_s[eDir.Y][0],
                                                     placement_list, self.mesh_overlap)


            placement_list = self.set_common_property(placement_list, self.reinf_layer_s)
            self.reinf_ele_list.extend(placement_list)

        if self.has_top_mat:
            shape_builder = AllplanReinf.ReinforcementShapeBuilder()

            shape_builder.AddPoints([
                (AllplanGeo.Point2D(-self.x_size / 2., 0),
                 self.cover_s[eDir.X][0]),
                (AllplanGeo.Point2D(self.x_size / 2., 0), 0),
                (self.cover_s[eDir.X][0])])

            shape_props = ReinforcementShapeProperties.mesh(self.mesh_type_top_mat_s, bend_dir,
                                                            5,  # <- This is up to user
                                                            -1,
                                                            AllplanReinf.BendingShapeType.Freeform)
            shape = shape_builder.CreateShape(shape_props)

            if shape.IsValid():
                placement_list = []
                create_mesh_placement_by_mesh_dimensions(shape,
                                                         AllplanGeo.Point3D(0, -self.y_size / 2.,
                                                                            self.center.Z + self.height + self.z_cover_s),
                                                         AllplanGeo.Point3D(0, self.y_size / 2.,
                                                                            self.center.Z + self.height + self.z_cover_s),
                                                         1, self.cover_s[eDir.Y][0], self.cover_s[eDir.Y][0],
                                                         placement_list, self.mesh_overlap)

                placement_list = self.set_common_property(placement_list, self.reinf_layer_top_mat)
                self.reinf_ele_list.extend(placement_list)

    def add_top_ang_meshes(self):

        x_size = self.x_size
        y_size = self.y_size
        bend_dir = AllplanReinf.MeshBendingDirection.LongitudinalBars
        if self.mesh_bending_dir_s == 'Cross':
            bend_dir = AllplanReinf.MeshBendingDirection.CrossBars

        # Left wall
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        shape_builder.AddPoints([
            (AllplanGeo.Point2D(-x_size / 2., -self.top_ang_mesh_wall_length), 0),
            (AllplanGeo.Point2D(-x_size / 2., 0), -self.concrete_cover_raiser_mesh),
            (AllplanGeo.Point2D(-x_size / 2 + self.top_ang_mesh_slab_length + self.concrete_cover_raiser_mesh, 0), 0),
            (0)])

        shape_props = ReinforcementShapeProperties.mesh(self.top_ang_mesh_mesh_type, bend_dir,
                                                        5,  # <- This is up to user
                                                        -1,
                                                        AllplanReinf.BendingShapeType.Freeform)
        shape = shape_builder.CreateShape(shape_props)
        shape.Rotate(RotationAngles(90, 0, 0))

        if shape.IsValid():
            value_list = [(shape, 0)]
            placement_list = []
            MeshPlacementBuilder.create_mesh_placement_by_points(value_list,
                                                                 AllplanGeo.Point3D(
                                                                     0, -y_size / 2.,
                                                                        self.center.Z + self.height + self.z_size - self.z_cover_s),
                                                                 AllplanGeo.Point3D(
                                                                     0, y_size / 2.,
                                                                        self.center.Z + self.height + self.z_size - self.z_cover_s),
                                                                 1,
                                                                 self.concrete_cover_raiser_mesh,
                                                                 self.concrete_cover_raiser_mesh,
                                                                 placement_list)

            placement_list = self.set_common_property(placement_list, self.reinf_layer)
            self.reinf_ele_list.extend(placement_list)
        # Right wall
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        shape_builder.AddPoints([
            (AllplanGeo.Point2D(x_size / 2., -self.top_ang_mesh_wall_length), 0),
            (AllplanGeo.Point2D(x_size / 2., 0), self.concrete_cover_raiser_mesh),
            (AllplanGeo.Point2D(x_size / 2 - self.top_ang_mesh_slab_length - self.concrete_cover_raiser_mesh, 0), 0),
            (0)])

        shape_props = ReinforcementShapeProperties.mesh(self.top_ang_mesh_mesh_type, bend_dir,
                                                        5,  # <- This is up to user
                                                        -1,
                                                        AllplanReinf.BendingShapeType.Freeform)
        shape = shape_builder.CreateShape(shape_props)
        shape.Rotate(RotationAngles(90, 0, 0))

        if shape.IsValid():
            value_list = [(shape, 0)]
            placement_list = []
            MeshPlacementBuilder.create_mesh_placement_by_points(value_list,
                                                                 AllplanGeo.Point3D(
                                                                     0, -y_size / 2.,
                                                                        self.center.Z + self.height + self.z_size - self.z_cover_s),
                                                                 AllplanGeo.Point3D(
                                                                     0, y_size / 2.,
                                                                        self.center.Z + self.height + self.z_size - self.z_cover_s),
                                                                 1,
                                                                 self.concrete_cover_raiser_mesh,
                                                                 self.concrete_cover_raiser_mesh,
                                                                 placement_list)
            placement_list = self.set_common_property(placement_list, self.reinf_layer)
            self.reinf_ele_list.extend(placement_list)
        # Back wall
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        shape_builder.AddPoints([
            (AllplanGeo.Point2D(-self.top_ang_mesh_wall_length, -y_size / 2.), 0),
            (AllplanGeo.Point2D(0., -y_size / 2.), self.concrete_cover_raiser_mesh),
            (AllplanGeo.Point2D(0, -y_size / 2. + self.top_ang_mesh_slab_length + self.concrete_cover_raiser_mesh), 0),
            (0)])

        shape_props = ReinforcementShapeProperties.mesh(self.top_ang_mesh_mesh_type, bend_dir,
                                                        5,  # <- This is up to user
                                                        -1,
                                                        AllplanReinf.BendingShapeType.Freeform)
        shape = shape_builder.CreateShape(shape_props)
        shape.Rotate(RotationAngles(0, -90, 0))

        if shape.IsValid():
            value_list = [(shape, 0)]
            placement_list = []
            MeshPlacementBuilder.create_mesh_placement_by_points(value_list,
                                                                 AllplanGeo.Point3D(
                                                                     -x_size / 2., 0,
                                                                     self.center.Z + self.height + self.z_size - self.z_cover_s),
                                                                 AllplanGeo.Point3D(
                                                                     x_size / 2., 0,
                                                                     self.center.Z + self.height + self.z_size - self.z_cover_s),
                                                                 1,
                                                                 self.concrete_cover_raiser_mesh,
                                                                 self.concrete_cover_raiser_mesh,
                                                                 placement_list)

            placement_list = self.set_common_property(placement_list, self.reinf_layer)
            self.reinf_ele_list.extend(placement_list)
        # Front wall
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        shape_builder.AddPoints([
            (AllplanGeo.Point2D(-self.top_ang_mesh_wall_length, y_size / 2.), 0),
            (AllplanGeo.Point2D(0., y_size / 2.), -self.concrete_cover_raiser_mesh),
            (AllplanGeo.Point2D(0, y_size / 2. - self.top_ang_mesh_slab_length - self.concrete_cover_raiser_mesh), 0),
            (0)])

        shape_props = ReinforcementShapeProperties.mesh(self.top_ang_mesh_mesh_type, bend_dir,
                                                        5,  # <- This is up to user
                                                        -1,
                                                        AllplanReinf.BendingShapeType.Freeform)
        shape = shape_builder.CreateShape(shape_props)
        shape.Rotate(RotationAngles(0, -90, 0))

        if shape.IsValid():
            value_list = [(shape, 0)]
            placement_list = []
            MeshPlacementBuilder.create_mesh_placement_by_points(value_list,
                                                                 AllplanGeo.Point3D(
                                                                     -x_size / 2., 0,
                                                                     self.center.Z + self.height + self.z_size - self.z_cover_s),
                                                                 AllplanGeo.Point3D(
                                                                     x_size / 2., 0,
                                                                     self.center.Z + self.height + self.z_size - self.z_cover_s),
                                                                 1,
                                                                 self.concrete_cover_raiser_mesh,
                                                                 self.concrete_cover_raiser_mesh,
                                                                 placement_list)

            placement_list = self.set_common_property(placement_list, self.reinf_layer)
            self.reinf_ele_list.extend(placement_list)

    def create_reinforcement(self):
        """General reinforcement creation method"""
        # ---------- Walls (Same for all configurations) ----------
        # Используется во всех конфигурациях(армирование в стенах(Внутрення полная сетка и горизонтальные стержни внешней сетки))
        self.create_horizontal_reinforcement()

        # ---------- Slab top mat (Same for all configurations) ----------
        self.create_top_mat()

        # ---------- Configurations ----------
        if self.bar_config == 0: # 3 straight bars with 2 L’s
            self.height += self.top_slab_thickness
            self.create_wall_reinforcement(face_list=[1])
            self.height -= self.top_slab_thickness
            self.create_slab_straight_bars()
            self.create_L_bars()
        elif self.bar_config == 1: # L bars in the wall connected by a straight bar in the slab
            self.create_slab_straight_bars()
            self.create_L_bars()
        elif self.bar_config == 2: # 2 L bars lapped in the slab
            self.create_L_bars_lapped()
        elif self.bar_config == 3: # U bar
            self.create_U_bars()

        # ---------- Supplemental bars(Same for all configurations) ----------
        if self.with_supplemental_bars:
            self.add_hole_reinforcement()

    def create_horizontal_reinforcement(self):  # TODO add details
        self.height += self.top_slab_thickness
        if self.bar_config != 0:
            self.create_wall_reinforcement(eDir.Y, face_list=[1])
        self.create_wall_reinforcement(face_list=[0])
        self.height -= self.top_slab_thickness

    def create_slab_straight_bars(self):
        length = self.length + 2 * self.wall_thickness_short
        width = self.width + 2 * self.wall_thickness_long
        height = self.top_slab_thickness
        mat_provider = BoxMatrixProvider(length, width, height)
        matrix = mat_provider.get_matrix('top')
        matrix.Translate(AllplanGeo.Vector3D(0, 0, self.center.Z + self.height))
        rplacer = RectBarPlacementWithHoles(
        length, width, matrix, self.hole_cover)
        rplacer.set_pos_enumerator(self.vault.pm)
        rplacer.steel_grade = self.steel_grade
        rplacer.concrete_grade = self.concrete_grade
        rplacer.d_x = self.d_s[eDir.X]
        rplacer.d_y = self.d_s[eDir.Y]
        rplacer.x_bar_cover = self.cover_s[eDir.X]
        rplacer.y_bar_cover = self.cover_s[eDir.Y]
        rplacer.x_placement_cover = self.pl_cover_s[eDir.X]
        rplacer.y_placement_cover = self.pl_cover_s[eDir.Y]
        rplacer.hole_cover = self.hole_cover
        rplacer.step_x = self.step_s[eDir.X]
        rplacer.step_y = self.step_s[eDir.Y]
        rplacer.bot_dir = self.bot_dir_s
        rplacer.z_cover = - rplacer.get_d(eDir.invert(rplacer.bot_dir)) - rplacer.get_d(rplacer.bot_dir) - self.z_cover_s
        rplacer.min_rebar_segment = self.min_rebar_segment
        rplacer.consider_replacement_bars = self.with_replacement_bars
        rplacer.replacement_bars_multiplier = self.vault.replacement_bars_multiplier
        
        if self.holes:
            for hole in self.holes:
                reinf_concrete_distance = rplacer.z_cover + rplacer.get_d(eDir.invert(rplacer.bot_dir)) / 2. + rplacer.get_d(rplacer.bot_dir)
                rplacer.add_hole(hole, reinf_concrete_distance)

        rplacer.create_reinforcement()

        placements = self.set_common_property(rplacer.reinf_ele_list, self.reinf_layer_s)
        self.reinf_ele_list.extend(placements)

    def create_top_mat(self):
        if self.has_top_mat:
            length = self.length + 2 * self.wall_thickness_short
            width = self.width + 2 * self.wall_thickness_long
            height = self.top_slab_thickness
            mat_provider = BoxMatrixProvider(length, width, height)
            matrix = mat_provider.get_matrix('top')
            matrix.Translate(AllplanGeo.Vector3D(0, 0, self.center.Z + self.height - self.top_slab_thickness))
            rplacer = RectBarPlacementWithHoles(
            length, width, matrix, self.hole_cover)
            rplacer.set_pos_enumerator(self.vault.pm)
            rplacer.steel_grade = self.steel_grade
            rplacer.concrete_grade = self.concrete_grade
            rplacer.d_x = self.d_top_mat[eDir.X]
            rplacer.d_y = self.d_top_mat[eDir.Y]
            rplacer.x_bar_cover = self.cover_s[eDir.X]
            rplacer.y_bar_cover = self.cover_s[eDir.Y]
            rplacer.x_placement_cover = self.pl_cover_s[eDir.X]
            rplacer.y_placement_cover = self.pl_cover_s[eDir.Y]
            rplacer.hole_cover = self.hole_cover
            rplacer.step_x = self.step_top_mat[eDir.X]
            rplacer.step_y = self.step_top_mat[eDir.Y]
            rplacer.z_cover = self.z_cover_s
            rplacer.min_rebar_segment = self.min_rebar_segment
            rplacer.consider_replacement_bars = self.with_replacement_bars
            rplacer.replacement_bars_multiplier = self.vault.replacement_bars_multiplier
            # This mat lies at the slab bottom face; the straight slab bars at the top face have
            # invert(bot_dir_s) outermost, so the outermost bottom-face layer must run the same way.
            rplacer.bot_dir = eDir.invert(self.bot_dir_s)
            if self.holes:
                for hole in self.holes:
                    reinf_concrete_distance = rplacer.z_cover + rplacer.get_d(eDir.invert(rplacer.bot_dir)) / 2. + rplacer.get_d(rplacer.bot_dir)
                    rplacer.add_hole(hole, reinf_concrete_distance)

            rplacer.create_reinforcement()

            placements = self.set_common_property(rplacer.reinf_ele_list, self.reinf_layer_top_mat)
            self.reinf_ele_list.extend(placements)

    def create_L_bars_lapped(self):
        length = self.length + 2 * self.wall_thickness_short
        width = self.width + 2 * self.wall_thickness_long
        top = self.top_slab_thickness - \
                 self.z_cover_s - 0.5 * self.d[eDir.X]
        height = self._reinf_wall_height()

        # on long side
        cov = self.d[eDir.X] + 2 * self.z_cover
        if self.bot_dir == eDir.Y:
            cov += 2 * self.d[eDir.Y]

        back_bar_base = AllplanGeo.Polyline3D()
        back_bar_base += AllplanGeo.Point3D(0, 0.5 * (width - cov), -height)
        back_bar_base += AllplanGeo.Point3D(0, 0.5 * (width - cov), top)
        back_bar_base += AllplanGeo.Point3D(0, -self.overlap_length/2, top)

        placement_line = AllplanGeo.Line3D(-0.5 * length, 0, 0, 0.5 * length, 0, 0)

        dist_vec = calc_real_distance_vector(placement_line, self.d[eDir.X],
                                             self.pl_cover_long[eDir.X][0],
                                             self.pl_cover_long[eDir.X][1],
                                             self.step[eDir.X])
        move_vec = AllplanGeo.Vector3D(
            placement_line.StartPoint.X +
            self.pl_cover_long[eDir.X][0] + 0.5 * self.d[eDir.X],
            0,
            self.center.Z + self.height)
        # Move to start position
        back_bar_base = AllplanGeo.Move(back_bar_base, move_vec)
        front_bar_base = AllplanGeo.Mirror(back_bar_base, AllplanGeo.Plane3D(AllplanGeo.Point3D(),
                                                                                AllplanGeo.Vector3D(0, 1, 0)))
        front_bar_base = AllplanGeo.Move(front_bar_base, AllplanGeo.Vector3D(self.d[eDir.X], 0, 0))
        self.inner_surf = self._vert_bar_center_surf(eDir.X)
        position_key = 'long_outer_vertical'
        # check each bar base to intersection with holes

        self.reinf_ele_list.extend(self.create_placement_by_bar_base(front_bar_base, placement_line, dist_vec, self.inner_surf, self.d[eDir.X], self.pl_cover_long[eDir.X][0], self.pl_cover_long[eDir.X][1], position_key, self.__get_wall_side_reinf_layer("front")))
        self.reinf_ele_list.extend(self.create_placement_by_bar_base(back_bar_base, placement_line, dist_vec, self.inner_surf, self.d[eDir.X], self.pl_cover_long[eDir.X][0], self.pl_cover_long[eDir.X][1], position_key, self.__get_wall_side_reinf_layer("back")))
        # on short side
        top -= self.d[eDir.X]
        cov = self.d[eDir.X] + 2 * self.z_cover
        if self.bot_dir == eDir.Y:
            cov += 2 * self.d[eDir.Y]

        right_bar_base = AllplanGeo.Polyline3D()
        right_bar_base += AllplanGeo.Point3D(0.5 *
                                                (length - cov), 0, -height)
        right_bar_base += AllplanGeo.Point3D(0.5 *
                                                (length - cov), 0, top)
        right_bar_base += AllplanGeo.Point3D(-self.overlap_length/2, 0, top)

        placement_line = AllplanGeo.Line3D(0, -0.5 * width, 0, 0, 0.5 * width, 0)

        dist_vec = calc_real_distance_vector(placement_line, self.d[eDir.X],
                                             self.pl_cover_short[eDir.X][0],
                                             self.pl_cover_short[eDir.X][1],
                                             self.step[eDir.X])
        move_vec = AllplanGeo.Vector3D(
            0,
            placement_line.StartPoint.Y +
            self.pl_cover_short[eDir.X][0] + 0.5 * self.d[eDir.X],
            self.center.Z + self.height)
        # Move to start position
        right_bar_base = AllplanGeo.Move(right_bar_base, move_vec)
        left_bar_base = AllplanGeo.Mirror(right_bar_base, AllplanGeo.Plane3D(AllplanGeo.Point3D(),
                                                                                AllplanGeo.Vector3D(1, 0, 0)))
        left_bar_base = AllplanGeo.Move(left_bar_base, AllplanGeo.Vector3D(0, self.d[eDir.X], 0))
        self.inner_surf = self._vert_bar_center_surf(eDir.Y)
        position_key = 'short_outer_vertical'
        # check each bar base to intersection with holes
        self.reinf_ele_list.extend(self.create_placement_by_bar_base(left_bar_base, placement_line, dist_vec, self.inner_surf, self.d[eDir.X], self.pl_cover_short[eDir.X][0], self.pl_cover_short[eDir.X][1], position_key, self.__get_wall_side_reinf_layer("left")))
        self.reinf_ele_list.extend(self.create_placement_by_bar_base(right_bar_base, placement_line, dist_vec, self.inner_surf, self.d[eDir.X], self.pl_cover_short[eDir.X][0], self.pl_cover_short[eDir.X][1], position_key, self.__get_wall_side_reinf_layer("right")))

    def create_L_bars(self):
        length = self.length + 2 * self.wall_thickness_short
        width = self.width + 2 * self.wall_thickness_long
        top = self.top_slab_thickness - \
                 self.z_cover_s - 0.5 * self.d_s[eDir.X] - self.d_s[eDir.Y]
        if self.bot_dir_s == eDir.Y:
            top = self.top_slab_thickness - \
                    self.z_cover_s - 0.5 * self.d_s[eDir.X]
        height = self._reinf_wall_height()

        L_bar_d_X = self.L_bar_d if self.bar_config == 0 else self.d[eDir.X]

        slab_segment_length = self.horizontal_leg_length
        if self.bar_config == 0:
            wall_segment_length = top - self.vertical_leg_length
        elif self.bar_config == 1:
            wall_segment_length = -height

        # on long side
        cov = self.d[eDir.X] + 2 * self.z_cover
        if self.bot_dir == eDir.Y:
            cov += 2 * self.d[eDir.Y]

        back_bar_base = AllplanGeo.Polyline3D()
        back_bar_base += AllplanGeo.Point3D(0, 0.5 * (width - cov), wall_segment_length + self.d[eDir.Y]/2)
        back_bar_base += AllplanGeo.Point3D(0, 0.5 * (width - cov), top)
        back_bar_base += AllplanGeo.Point3D(0, 0.5 * (width - cov) - slab_segment_length + self.d[eDir.Y]/2, top)

        placement_line = AllplanGeo.Line3D(-0.5 * length, 0, 0, 0.5 * length, 0, 0)

        dist_vec = calc_real_distance_vector(placement_line, L_bar_d_X,
                                             self.pl_cover_long[eDir.X][0],
                                             self.pl_cover_long[eDir.X][1],
                                             self.step[eDir.X])
        move_vec = AllplanGeo.Vector3D(
            placement_line.StartPoint.X +
            self.pl_cover_long[eDir.X][0] + self.d[eDir.X] + 0.5 * L_bar_d_X,
            0,
            self.center.Z + self.height)
        # Move to start position
        back_bar_base = AllplanGeo.Move(back_bar_base, move_vec)
        front_bar_base = AllplanGeo.Mirror(back_bar_base, AllplanGeo.Plane3D(AllplanGeo.Point3D(),
                                                                                AllplanGeo.Vector3D(0, 1, 0)))
        self.inner_surf = self._vert_bar_center_surf(eDir.invert(self.bot_dir_s))
        position_key = 'long_outer_vertical'
        # check each bar base to intersection with holes

        self.reinf_ele_list.extend(self.create_placement_by_bar_base(front_bar_base, placement_line, dist_vec, self.inner_surf, L_bar_d_X, self.pl_cover_long[eDir.X][0], self.pl_cover_long[eDir.X][1], position_key, self.__get_wall_side_reinf_layer("front")))
        self.reinf_ele_list.extend(self.create_placement_by_bar_base(back_bar_base, placement_line, dist_vec, self.inner_surf, L_bar_d_X, self.pl_cover_long[eDir.X][0], self.pl_cover_long[eDir.X][1], position_key, self.__get_wall_side_reinf_layer("back")))
        # on short side
        top = self.top_slab_thickness - \
                 self.z_cover_s - 0.5 * self.d_s[eDir.Y]
        if self.bot_dir_s == eDir.Y:
            top = self.top_slab_thickness - \
                    self.z_cover_s - self.d_s[eDir.X] - 0.5 * self.d_s[eDir.Y]

        cov = self.d[eDir.X] + 2 * self.z_cover
        if self.bot_dir == eDir.Y:
            cov += 2 * self.d[eDir.Y]

        right_bar_base = AllplanGeo.Polyline3D()
        right_bar_base += AllplanGeo.Point3D(0.5 * (length - cov), 0, wall_segment_length + self.d[eDir.Y]*1.5)
        right_bar_base += AllplanGeo.Point3D(0.5 * (length - cov), 0, top)
        right_bar_base += AllplanGeo.Point3D(0.5 * (length - cov) - slab_segment_length + self.d[eDir.Y]/2, 0, top)

        placement_line = AllplanGeo.Line3D(0, -0.5 * width, 0, 0, 0.5 * width, 0)

        dist_vec = calc_real_distance_vector(placement_line, L_bar_d_X,
                                             self.pl_cover_short[eDir.X][0],
                                             self.pl_cover_short[eDir.X][1],
                                             self.step[eDir.X])
        move_vec = AllplanGeo.Vector3D(
            0,
            placement_line.StartPoint.Y +
            self.pl_cover_short[eDir.X][0] + self.d[eDir.X] + 0.5 * L_bar_d_X,
            self.center.Z + self.height)
        # Move to start position
        right_bar_base = AllplanGeo.Move(right_bar_base, move_vec)
        left_bar_base = AllplanGeo.Mirror(right_bar_base, AllplanGeo.Plane3D(AllplanGeo.Point3D(),
                                                                                AllplanGeo.Vector3D(1, 0, 0)))
        self.inner_surf = self._vert_bar_center_surf(self.bot_dir_s)
        position_key = 'short_outer_vertical'
        # check each bar base to intersection with holes

        self.reinf_ele_list.extend(self.create_placement_by_bar_base(left_bar_base, placement_line, dist_vec, self.inner_surf, L_bar_d_X, self.pl_cover_short[eDir.X][0], self.pl_cover_short[eDir.X][1], position_key, self.__get_wall_side_reinf_layer("left")))
        self.reinf_ele_list.extend(self.create_placement_by_bar_base(right_bar_base, placement_line, dist_vec, self.inner_surf, L_bar_d_X, self.pl_cover_short[eDir.X][0], self.pl_cover_short[eDir.X][1], position_key, self.__get_wall_side_reinf_layer("right")))

    def create_U_bars(self):
        length = self.length + 2 * self.wall_thickness_short
        width = self.width + 2 * self.wall_thickness_long
        top = self.top_slab_thickness - \
                 self.z_cover_s - 0.5 * self.d[eDir.X]
        height = self._reinf_wall_height()

        # ---------- long wall section ----------

        cov = self.d[eDir.X] / 2. + self.z_cover
        if self.bot_dir == eDir.Y:
            cov += self.d[eDir.Y]

        bar_base = AllplanGeo.Polyline3D()
        bar_base += AllplanGeo.Point3D(0, -0.5 * (width - 2 * cov), -height)
        bar_base += AllplanGeo.Point3D(0, -0.5 * (width - 2 * cov), top)
        bar_base += AllplanGeo.Point3D(0, 0.5 * (width - 2 * cov), top)
        bar_base += AllplanGeo.Point3D(0, 0.5 * (width - 2 * cov), -height)

        placement_line = AllplanGeo.Line3D(-0.5 * length, 0, 0, 0.5 * length, 0, 0)
        dist_vec = calc_real_distance_vector(placement_line, self.d[eDir.X],
                                             self.pl_cover_long[eDir.X][0],
                                             self.pl_cover_long[eDir.X][1],
                                             self.step[eDir.X])
        # Move to start position
        move_vec = AllplanGeo.Vector3D(
            placement_line.StartPoint.X + self.pl_cover_long[eDir.X][0] + 0.5 * self.d[eDir.X],
            0,
            self.center.Z + self.height)
        bar_base = AllplanGeo.Move(bar_base, move_vec)
        self.inner_surf = self._vert_bar_center_surf(eDir.X)
        position_key = 'long_outer_vertical'
        self.reinf_ele_list.extend(self.create_placement_by_bar_base(bar_base, placement_line, dist_vec, self.inner_surf, self.d[eDir.X], self.pl_cover_long[eDir.X][0], self.pl_cover_long[eDir.X][1], position_key, self.reinf_layer_s))

        # ---------- short wall section ----------

        # placement line
        l_placement_line = AllplanGeo.Line3D(0, -0.5 * width, 0,
                                                  0, 0.5 * width, 0)
        top -= self.d[eDir.X]

        cov = self.d[eDir.X] / 2. + self.z_cover
        if self.bot_dir == eDir.Y:
            cov += self.d[eDir.Y]

        dist_vec = calc_real_distance_vector(l_placement_line, self.d[eDir.X],
                                             self.pl_cover_short[eDir.X][0],
                                             self.pl_cover_short[eDir.X][1],
                                             self.step[eDir.X])
        move_vec = AllplanGeo.Vector3D(
            0,
            l_placement_line.StartPoint.Y +
            self.pl_cover_short[eDir.X][0] + 0.5 * self.d[eDir.X],
            self.center.Z + self.height)

        bar_base = AllplanGeo.Polyline3D()
        bar_base += AllplanGeo.Point3D(-0.5 *
                                        (length - 2 * cov), 0, -height)
        bar_base += AllplanGeo.Point3D(-0.5 *
                                        (length - 2 * cov), 0, top)
        bar_base += AllplanGeo.Point3D(0.5 * (length - 2 * cov), 0, top)
        bar_base += AllplanGeo.Point3D(0.5 * (length - 2 * cov), 0, -height)

        # Move to start position
        bar_base = AllplanGeo.Move(bar_base, move_vec)
        self.inner_surf = self._vert_bar_center_surf(eDir.Y)
        position_key = 'short_outer_vertical'
        self.reinf_ele_list.extend(self.create_placement_by_bar_base(bar_base, l_placement_line, dist_vec, self.inner_surf, self.d[eDir.X], self.pl_cover_short[eDir.X][0], self.pl_cover_short[eDir.X][1], position_key, self.reinf_layer_s))

    def supplemental_bar_surf(self, bar_ends_cover=20):
        if not self._suppl_surf:
            bot_pnt, height = self._recalc_bot_top_with_joints(
                self.center, self.height, 0)
            z = bot_pnt.Z  + self.height + self.top_slab_thickness - bar_ends_cover
            height += self.top_slab_thickness - 2 * bar_ends_cover

            if self.top_joint:
                height -= self.vault.joint_depth

            length = self.length + 2 * \
                     (self.wall_thickness_short - bar_ends_cover)
            width = self.width + 2 * \
                    (self.wall_thickness_long - bar_ends_cover)

            lines = [
                ('front', AllplanGeo.Line3D(-0.5 * length, -0.5 *
                                            self.width, z, 0.5 * length, -0.5 * self.width, z)),
                ('right', AllplanGeo.Line3D(0.5 * self.length, -
                0.5 * width, z, 0.5 * self.length, 0.5 * width, z)),
                ('back', AllplanGeo.Line3D(-0.5 * length, 0.5 *
                                           self.width, z, 0.5 * length, 0.5 * self.width, z)),
                ('left', AllplanGeo.Line3D(-0.5 * self.length, -
                0.5 * width, z, -0.5 * self.length, 0.5 * width, z))
            ]

            result_surf = dict()
            for base in lines:
                path = AllplanGeo.Line3D(
                    base[1].StartPoint, AllplanGeo.Vector3D(0, 0, -height))
                err, surf = AllplanGeo.CreateSweptBRep3D(
                    [base[1]], path, False, False, None, 0)
                result_surf[base[0]] = surf

            length = self.length + 2 * \
                     (self.wall_thickness_short - bar_ends_cover)
            width = self.width + 2 * \
                    (self.wall_thickness_long - bar_ends_cover)

            base = AllplanGeo.Polyline3D()
            base += AllplanGeo.Point3D(-0.5 * length, -0.5 * width, self.center.Z + self.height)
            base += AllplanGeo.Point3D(0.5 * length, -0.5 * width, self.center.Z + self.height)
            base += AllplanGeo.Point3D(0.5 * length, 0.5 * width, self.center.Z + self.height)
            base += AllplanGeo.Point3D(-0.5 * length, 0.5 * width, self.center.Z + self.height)
            base += base.StartPoint

            err, surf = AllplanGeo.CreatePlanarBRep3D(base)
            result_surf['top'] = surf

            if not err:
                self._suppl_surf = result_surf
        return self._suppl_surf

    def supplemental_bar_move_vec(self, side, hole, line_number):
        if side == 'top':
            vectors = list()

            # for inner reinf mat
            thickness = self.top_slab_thickness
            first_pos = thickness - self.z_cover_s - self.d[0] - \
                        self.d[0] - 0.5 * self.sup_bars_dia
            if line_number % 2 > 0 and isinstance(hole, RoundHoleFree):  # odd number
                first_pos -= self.sup_bars_dia
            vectors.append(AllplanGeo.Vector3D(0, 0, first_pos))

            # for outer reinf mat
            if self.has_top_mat:
                second_pos = self.z_cover_s + \
                            self.d_s[0] + self.d_s[1] + 0.5 * self.sup_bars_dia
                if line_number % 2 > 0 and isinstance(hole, RoundHoleFree):  # odd number
                    second_pos += self.sup_bars_dia
                vectors.append(AllplanGeo.Vector3D(0, 0, second_pos))

            return vectors
        else:
            return super().supplemental_bar_move_vec(side, hole, line_number)

    def _vert_bar_center_surf(self, direction):
        length = self.length + 2 * self.wall_thickness_short
        width = self.width + 2 * self.wall_thickness_long

        cov = self.d[eDir.X]/2. + self.z_cover
        if self.bot_dir == eDir.Y:
            cov += self.d[eDir.Y]

        clear_len = length - 2 * cov
        clear_width = width - 2 * cov

        if direction == eDir.X:
            top = self.top_slab_thickness - \
                     self.z_cover_s - 0.5 * self.d_s[eDir.X]
        else:
            top = self.top_slab_thickness - \
                     self.z_cover_s - self.d_s[eDir.X] - 0.5 * self.d_s[eDir.X]
        height = self._reinf_wall_height()

        base = AllplanGeo.Polyline3D()
        base += AllplanGeo.Point3D(-0.5 * clear_len, -
        0.5 * clear_width, top)
        base += AllplanGeo.Point3D(0.5 * clear_len, -0.5 * clear_width, top)
        base += AllplanGeo.Point3D(0.5 * clear_len, 0.5 * clear_width, top)
        base += AllplanGeo.Point3D(-0.5 * clear_len, 0.5 * clear_width, top)
        base += base.StartPoint

        path = AllplanGeo.Line3D(
            base.StartPoint, AllplanGeo.Vector3D(0, 0, -height - abs(top)))

        err, top_surf = AllplanGeo.CreatePlanarBRep3D(base)
        err, surf = AllplanGeo.CreateSweptBRep3D(
            [base], path, False, False, None, 0)
        err, surf = AllplanGeo.MakeUnion(top_surf, surf)
        surf = AllplanGeo.Move(surf, AllplanGeo.Vector3D(0,0,self.center.Z + self.height))

        for hole in self.holes:
            err, surf = AllplanGeo.MakeSubtraction(
                surf, hole.get_hole_geo_with_cover_full_depth(self.hole_cover))

        return surf

    def _reinf_wall_height(self):
        height = self.height
        if self.top_joint:
            if (self.vault.joint_type == ePartConnectionType.EXT) or (self.vault.joint_type == ePartConnectionType.SYM):
                height -= self.vault.joint_depth

        height -= self.cover[eDir.X][1]
        return height

    def get_reinf_sections_dims(self, proj_str):

        cover_dim = DimLineData()

        wall_covers = super().get_reinf_sections_dims(proj_str)

        # ---------- bot mat cover points ----------
        points = AllplanGeo.Point3DList()
        points.append(AllplanGeo.Point3D(
            self.center.X, self.center.Y, self.center.Z + self.height))
        points.append(AllplanGeo.Point3D(
            self.center.X, self.center.Y, self.center.Z + self.height + self.z_cover_s))

        if proj_str == 'front':
            offs_vec = AllplanGeo.Vector2D(0.25 * self.length, 0)
        else:
            offs_vec = AllplanGeo.Vector2D(0.25 * self.width, 0)
        dir_vec = AllplanGeo.Vector2D(0, 1000)

        cover_dim.push_back(points, offs_vec, dir_vec)

        # ---------- top mat cover points ----------
        bot_level = self.center.Z + self.height + self.top_slab_thickness
        points = AllplanGeo.Point3DList()
        points.append(AllplanGeo.Point3D(
            self.center.X, self.center.Y, bot_level))
        points.append(AllplanGeo.Point3D(
            self.center.X, self.center.Y, bot_level - self.z_cover))
        cover_dim.push_back(points, offs_vec, dir_vec)

        cover_dim.extend(wall_covers)

        return cover_dim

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