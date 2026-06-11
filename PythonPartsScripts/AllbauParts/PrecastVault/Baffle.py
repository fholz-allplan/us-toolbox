# Initial development – Allbau Software GmbH, http://www.allplan-tools.de
import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_Reinforcement as AllplanReinf

import AllbauLibrary.StdReinfShapeBuilder.MeshPlacementBuilder as MeshPlacementBuilder
from AllbauLibrary.StdReinfShapeBuilder.ReinforcementShapeProperties import ReinforcementShapeProperties
from AllbauLibrary.StdReinfShapeBuilder.RotationAngles import RotationAngles

from ..CommonGeometry.Wall import Wall
from ..CommonReinforcement.RectBarPlacement import RectBarPlacementWithHoles
from ..CommonReinforcement.MeshPlacements import create_mesh_placement_by_mesh_dimensions
from ..CommonGeometry.MatrixProviders import BoxMatrixProvider
from ..CommonReinforcement.ShapeTools import shape_by_len_comp
# from ..PrecastVault.PrecastVault import PrecastVault


class Baffle(Wall):
    def __init__(self, axis_line, thickness, height, reinforcement_mode, axis_x, reinf_layer):
        assert isinstance(axis_line, AllplanGeo.Polyline3D)
        if axis_line.LineCount() > 1:
            raise ValueError("Polyline with 2 points only acceptable!")
        super().__init__(axis_line, thickness, height)
        self.baffle_slot_geo = None
        self.has_reinf = False
        self.d = None
        self.dist = None
        self.bar_cover = None
        self.placement_cover = None
        self.reinf_ele_list = []
        self.pos_enumerator = None
        self.reinforcement_mode = reinforcement_mode
        self.concrete_grade = None
        self.steel_grade = None
        self.mesh_type = None
        self.cover_dict = None
        self.mesh_direction = None
        self.mesh_overlap = None
        self.baffle_offset_x = axis_x
        self.axis_line = axis_line
        self.floor_depth = 0
        self.reinf_layer = reinf_layer

    def __str__(self):
        return ("\nself.baffle_slot_geo: " + str(self.baffle_slot_geo) +
                "\nself.has_reinf: " + str(self.has_reinf) +
                "\nself.d: " + str(self.d) +
                "\nself.dist: " + str(self.dist))

    def set_pos_enumerator(self, position_manager):
        self.pos_enumerator = position_manager

    def set_baffle_slot(self, width, floor_depth, wall_depth, height, extend_wall=0):
        self.floor_depth = floor_depth

        # Проверим корректность данных
        if extend_wall > wall_depth:
            extend_wall = wall_depth
        if width < self.thickness:
            width = self.thickness
        if height < self.height:
            height = self.height

        # 1. Модифицировать стену

        # Расширить стену для защемления в пазах подготовить ось слота
        line = self.axis.GetLine(0)
        slot_axis = AllplanGeo.Line3D(line)

        line.TrimEnd(-extend_wall)
        line.TrimStart(-extend_wall)

        self.axis = AllplanGeo.Polyline3D()
        self.axis += line

        # Сместить основание стены и слота и увеличить высоту стены и слота
        self.axis = AllplanGeo.Move(self.axis, AllplanGeo.Vector3D(0, 0, -floor_depth))
        slot_axis = AllplanGeo.Move(slot_axis, AllplanGeo.Vector3D(0, 0, -floor_depth))
        self.height += floor_depth
        height += floor_depth

        # 2. Подготовить сам Baffle Slot
        offs_dist = 0.5 * (width - self.thickness)
        slot_axis.TrimEnd(-wall_depth)
        slot_axis.TrimStart(-wall_depth)

        slot_axis2d = AllplanGeo.Line2D(slot_axis)
        err, slot_axis2d = AllplanGeo.Offset(offs_dist, slot_axis2d)

        poly_axis = AllplanGeo.Polyline3D()
        poly_axis += AllplanGeo.Point3D(slot_axis2d.GetStartPoint().X,
                                        slot_axis2d.GetStartPoint().Y,
                                        slot_axis.GetStartPoint().Z)
        poly_axis += AllplanGeo.Point3D(slot_axis2d.GetEndPoint().X,
                                        slot_axis2d.GetEndPoint().Y,
                                        slot_axis.GetEndPoint().Z)

        self.baffle_slot_geo = Wall(poly_axis, width, height).get_geo()

        # Перестроить армирование если ранее оно было создано
        if self.has_reinf:
            if self.reinforcement_mode == 0:
                self._get_reinf()
            elif self.reinforcement_mode == 1:
                self._get_mesh_reinf()

    def add_reinforcement(self, d, dist, placement_cover, bar_cover):
        self.has_reinf = True
        self.d = d
        self.dist = dist
        self.bar_cover = bar_cover
        self.placement_cover = placement_cover

        self._get_reinf()
    
    def add_mesh_reinforcement(self, concrete_grade, steel_grade, mesh_type, cover_dict, mesh_direction, mesh_overlap, vault):
        self.has_reinf = True
        self.concrete_grade = concrete_grade
        self.steel_grade = steel_grade
        self.mesh_type = mesh_type
        self.cover_dict = cover_dict
        self.mesh_direction = mesh_direction
        self.mesh_overlap = mesh_overlap
        self.vault = vault
        self._get_mesh_reinf()

    def _get_reinf(self):
        mat = self._get_matrix_provider().get_matrix('front')

        rplacer = RectBarPlacementWithHoles(self.baffle_length, self.height)
        if self.pos_enumerator:
            rplacer.set_pos_enumerator(self.pos_enumerator)
        rplacer.matrix = mat
        rplacer.step_x = rplacer.step_y = self.dist
        rplacer.d_x = rplacer.d_y = self.d
        rplacer.x_bar_cover = rplacer.y_bar_cover = [self.bar_cover, self.bar_cover]
        rplacer.x_placement_cover = rplacer.y_placement_cover = [self.placement_cover, self.placement_cover]
        rplacer.z_cover = -self.d
        placements = rplacer.create_reinforcement()
        # call parent class method
        placements = self.set_common_property(placements, self.reinf_layer)

        self.reinf_ele_list = placements

    # TODO create separate file for mesh reinforcement
    def _get_mesh_reinf(self):
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        model_angles = RotationAngles(-90, 0, 0)

        # calculate mesh height
        mesh_height = self.height - self.cover_dict['top'] - self.cover_dict['bottom']

        # mesh shape
        shape_builder.AddPoints([
            (AllplanGeo.Point2D(-self.vault.length/2., -mesh_height), 0),
            (AllplanGeo.Point2D(-self.vault.length/2., 0), 0),
            0])

        # for mesh it`s calculating automatically
        # so '0' is only stub value
        bar_diameter = 0

        mesh_bend_direction = AllplanReinf.MeshBendingDirection.LongitudinalBars
        if self.mesh_direction == 'Cross':
            mesh_bend_direction = AllplanReinf.MeshBendingDirection.CrossBars

        shape_props = ReinforcementShapeProperties(bar_diameter,
                                                   -1,
                                                   self.steel_grade,
                                                   self.concrete_grade,
                                                   AllplanReinf.BendingShapeType.Freeform,
                                                   self.mesh_type,
                                                   mesh_bend_direction)

        shape = shape_builder.CreateShape(shape_props)

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        # x position of mesh for current baffle(center of baffle)
        mesh_offset_x = self.baffle_offset_x + self.cover_dict['start']

        # z position of mesh considering baffle depth in floor
        mesh_offset_z = - self.floor_depth + self.cover_dict['bottom']

        result = []
        if shape.IsValid():
            create_mesh_placement_by_mesh_dimensions(shape,
                                                     AllplanGeo.Point3D(mesh_offset_x,
                                                                        -self.baffle_length / 2,
                                                                        mesh_offset_z),
                                                     AllplanGeo.Point3D(mesh_offset_x,
                                                                        self.baffle_length / 2,
                                                                        mesh_offset_z),
                                                     0,
                                                     self.cover_dict['left'],
                                                     self.cover_dict['right'],
                                                     result, self.mesh_overlap)

        result = self.set_common_property(result, self.reinf_layer)
        self.reinf_ele_list = result

    @property
    def baffle_length(self):
        return self.axis.GetLine(0).GetVector().GetLength()

    @property
    def plan_angle(self):
        line = AllplanGeo.Line2D(self.axis.GetLine(0))
        angle = line.GetAngle()
        return angle

    def _get_matrix_provider(self):
        mat_provider = BoxMatrixProvider(self.baffle_length, self.thickness, self.height)
        mat_provider.GlobalRotate(AllplanGeo.Line3D(0, 0, 0, 0, 0, 1000), self.plan_angle)
        move_vec = AllplanGeo.Vector3D(AllplanGeo.Point3D(0, 0, 0), self.axis.GetLine(0).GetCenterPoint())
        mat_provider.GlobalMove(move_vec)

        return mat_provider
