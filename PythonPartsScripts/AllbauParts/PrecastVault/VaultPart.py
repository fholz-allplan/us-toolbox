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
from ..CommonReinforcement.ShapeTools import ShapePosGenerator, shape_by_segments_comp, shape_by_len_comp
from ..CommonReinforcement.MeshPlacements import create_mesh_placement_by_mesh_dimensions
from StdReinfShapeBuilder.ConcreteCoverProperties import ConcreteCoverProperties

from ..CommonReinforcement.PlacementTools import *

import os
import NemAll_Python_BasisElements as AllplanBasisElements


def resolve_fixture_path(path):
    """Resolve a FixtureDialog path (USR\\..., STD\\..., ETC\\..., PRJ\\... or absolute) to an existing file."""
    if not path:
        return ""
    path = str(path).strip()
    if os.path.isabs(path):
        return path if os.path.isfile(path) else ""
    try:
        from FileNameService import FileNameService
        abs_path = FileNameService.get_global_standard_path(path)
    except Exception as err:  # noqa: BLE001
        print(f"Vault: cannot resolve fixture path '{path}': {err}")
        return ""
    return abs_path if abs_path and os.path.isfile(abs_path) else ""


def make_library_element(spec, placement_mat, polyline=None):
    """
    Create a library element from a fixture spec.

    spec: str  - library file (.pfx/.lfx) chosen with the FixtureDialog
          tuple - legacy (path, group, element) fixture definition
    polyline: Polyline3D in world coordinates for linear (.lfx) fixtures
    Returns None (and prints a warning) when the spec is not usable.
    """
    if isinstance(spec, tuple):
        path, group, element = spec
        if not element:
            print("Vault: legacy fixture has no element - skipped")
            return None
        prop = AllplanBasisElements.LibraryElementProperties(
            path, group, element, AllplanBasisElements.LibraryElementType.eFixture, placement_mat)
        return AllplanBasisElements.LibraryElement(prop)

    abs_path = resolve_fixture_path(spec)
    if not abs_path:
        print(f"Vault: fixture file not found '{spec}' - skipped")
        return None

    prop = AllplanBasisElements.LibraryElementProperties(
        "", "", "", abs_path, AllplanBasisElements.LibraryElementType.eFixtureSingleFile, placement_mat)
    if polyline is not None:
        prop.SetPolyline(polyline)
    return AllplanBasisElements.LibraryElement(prop)


class PrecastVaultPart:
    """Base class for PrecastVault parts classes"""
    vault = None
    with_mesh = False
    with_reinf = False
    doc = None
    terminators_data = None
    lifters_data = None

    def __init__(self, base_pnt, height):
        """
        Constructor

        doc:        NemAll_Python_IFW_ElementAdapter.DocumentAdapter - input document
        manhole:    parent_vault - ref to parent object
        base_pnt:   NemAll_Python_Geometry.Point3D - bottom center point for vault riser
        height:     float - height of vault riser
        """
        self.part_type = 'Riser'
        self.model_ele_list = []
        self.reinf_ele_list = []
        self.mesh_ele_list = []
        self.library_ele_list = []
        # self.vault = parent_vault

        # ---------- Geometry fields ----------
        self.center = base_pnt
        self.height = height
        self.width = self.vault.width
        self.length = self.vault.length
        self.wall_thickness_long = self.vault.wall_thickness_long
        self.wall_thickness_short = self.vault.wall_thickness_short
        self.top_joint = False
        self.bottom_joint = False

        # ---------- Lifters_data ----------
        # self.lifters_data = lifters_data

        # ---------- Terminators_data ----------
        # self.terminators_dict = terminators_dict

        # ---------- Style fields ----------
        self.com_prop = self.vault.com_prop

        # ---------- Holes data ----------
        self.holes = []
        self._suppl_surf = None

    def set_mesh_parameters(self, parameters):
        """
        Method sets reinforcement parameters for vault part
        :return:
        """
        self.top_cover_raiser_mesh = parameters['top_cover_raiser_mesh']
        self.bottom_cover_raiser_mesh = parameters['bottom_cover_raiser_mesh']
        self.concrete_cover_raiser_mesh = parameters['concrete_cover_raiser_mesh']
        self.second_layer_raiser_mesh = parameters['second_layer_raiser_mesh']
        self.second_layer_cover_raiser_mesh = parameters['second_layer_cover_raiser_mesh']
        self.wall_reinf_diameter_raiser_mesh = parameters['wall_reinf_diameter_raiser_mesh']
        self.bending_roller = parameters['bending_roller']
        self.wall_ext_mesh_type = parameters['wall_ext_mesh_type']
        self.mesh_overlap = parameters['mesh_overlap']
        # self.reinf_layer = parameters['reinf_layer']
        # Corner mesh
        self.wall_corner_ext_mesh_type = parameters['wall_corner_ext_mesh_type']
        self.short_side_length_corner_mesh = parameters['short_side_length_corner_mesh']
        self.long_side_length_corner_mesh = parameters['long_side_length_corner_mesh']

    def create(self):
        """
        Main creation method
        """
        body_geo = self.create_body()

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

        if self.with_reinf:
            self.create_reinforcement()

    def add_baffle_slots(self, body_geo):
        # --------- Check baffle_slot_height
        if (self.center.Z + self.height) <= self.vault.get_baffle_slot_height():
            for baffle in self.vault.baffle_list:
                err, body_geo = AllplanGeo.MakeSubtraction(
                    body_geo, baffle.baffle_slot_geo)

        return body_geo

    def create_body(self, show_axis=True):
        """
        Method for concrete body creation
        :param show_axis:   bool - if true will create part axis as construction line
        :return:            NemAll_Python_BasisElements.ModelElement3D - concrete body
        """
        wall_geo = self.__wall_geo(self.bottom_joint, self.top_joint)
        return wall_geo

    def create_lifters(self):
        angles = {
            'front': (90., 0., 0.),
            'back': (90., 0., 180.),
            'left': (90., 0., 270.),
            'right': (90., 0., 90.)
        }
        top_level = self.center.Z + self.height - \
                    self.lifters_data['lifters_wall_distance']

        def point_list(x, y, z):
            return [AllplanGeo.Point3D(-0.5 * x, -0.5 * y, z),
                    AllplanGeo.Point3D(0.5 * x, -0.5 * y, z),
                    AllplanGeo.Point3D(0.5 * x, 0.5 * y, z),
                    AllplanGeo.Point3D(-0.5 * x, 0.5 * y, z)]

        if (self.lifters_data['lifters_wall_rule'] == 'Long side') or (
                self.lifters_data['lifters_wall_rule'] == 'Both sides'):
            length, width = self.get_lifters_len_wid('Long side')
            sides = ['front', 'front', 'back', 'back']
            self.add_lifters_to_wall(point_list(
                length, width, top_level), sides, angles)

        if (self.lifters_data['lifters_wall_rule'] == 'Short side') or (
                self.lifters_data['lifters_wall_rule'] == 'Both sides'):
            length, width = self.get_lifters_len_wid('Short side')
            sides = ['left', 'right', 'right', 'left']
            self.add_lifters_to_wall(point_list(
                length, width, top_level), sides, angles)

    def get_library_element(self, placement_mat):
        """Retrives library element and set it's placement matrix"""

        return make_library_element(self.lifters_data['fixture_spec'], placement_mat)

    def get_lifters_len_wid(self, side):

        length = width = 0
        if side == 'Long side':
            length = self.length + 2 * self.wall_thickness_short - \
                     2 * self.lifters_data['lifters_x']
            if self.lifters_data['lifters_wall_face'] == "Outside":
                width = self.width + 2 * self.wall_thickness_long
            else:
                width = self.width
        else:
            width = self.width + 2 * self.wall_thickness_long - \
                    2 * self.lifters_data['lifters_y']
            if self.lifters_data['lifters_wall_face'] == "Outside":
                length = self.length + 2 * self.wall_thickness_short
            else:
                length = self.length

        return length, width

    def add_lifters_to_wall(self, points, sides, angles):
        for i, pnt in enumerate(points):
            if self.lifters_data['lifters_wall_face'] == "Outside":
                rot_angles = RotationAngles(
                    angles[sides[i]][0], angles[sides[i]][1], angles[sides[i]][2])
            else:
                rot_angles = RotationAngles(
                    angles[sides[i]][0], angles[sides[i]][1], angles[sides[i]][2] + 180.)

            placement_mat = rot_angles.get_rotation_matrix()
            placement_mat.Translate(
                AllplanGeo.Vector3D(AllplanGeo.Point3D(), pnt))
            lib_ele = self.get_library_element(placement_mat)
            if lib_ele is not None:
                self.library_ele_list.append(lib_ele)

    def create_reinforcement(self):
        """General reinforcement creation method"""
        self.create_wall_reinforcement()
        if self.with_supplemental_bars:
            self.add_hole_reinforcement()

    def create_wall_mesh_reinforcement(self, second_layer_cover=0.):
        for i in range(len(self.vault.riser_input)):
            # self.short_side_length_corner_mesh
            # self.long_side_length_corner_mesh
            concrete_cover_props = ConcreteCoverProperties.left_right_bottom(self.concrete_cover_raiser_mesh,
                                                                             self.concrete_cover_raiser_mesh,
                                                                             self.concrete_cover_raiser_mesh)

            local_height = self.vault.riser_input[i][1]
            indent = 0
            for j in range(i):
                indent += self.vault.riser_input[j][1]

            concrete_cover = self.concrete_cover_raiser_mesh
            top_cover = self.top_cover_raiser_mesh
            bottom_cover = self.bottom_cover_raiser_mesh
            height = local_height + indent

            left_right_indent = self.vault.length / 2. + self.vault.wall_thickness_short
            left_right_length = self.vault.width
            top_bottom_indent = self.vault.width / 2. + self.vault.wall_thickness_long
            top_bottom_length = self.vault.length

            short_side_corner_length = self.short_side_length_corner_mesh
            long_side_corner_length = self.long_side_length_corner_mesh

            sides = dict()

            sides["left"] = WallMeshSide((AllplanGeo.Point2D(-left_right_indent + concrete_cover + second_layer_cover,
                                                             -left_right_length / 2.), 0),
                                         (AllplanGeo.Point2D(-left_right_indent + concrete_cover + second_layer_cover,
                                                             left_right_length / 2.), 0),
                                         0,
                                         AllplanGeo.Point3D(0, 0, indent + bottom_cover),
                                         AllplanGeo.Point3D(0, 0, height - top_cover))

            sides["right"] = WallMeshSide((AllplanGeo.Point2D(left_right_indent - concrete_cover - second_layer_cover,
                                                              -left_right_length / 2.), 0),
                                          (AllplanGeo.Point2D(left_right_indent - concrete_cover - second_layer_cover,
                                                              left_right_length / 2.), 0),
                                          0,
                                          AllplanGeo.Point3D(0, 0, indent + bottom_cover),
                                          AllplanGeo.Point3D(0, 0, height - top_cover))

            sides["bottom"] = WallMeshSide((AllplanGeo.Point2D(-top_bottom_length / 2.,
                                                               -top_bottom_indent + concrete_cover + second_layer_cover),
                                            0),
                                           (AllplanGeo.Point2D(top_bottom_length / 2.,
                                                               -top_bottom_indent + concrete_cover + second_layer_cover),
                                            0),
                                           0,
                                           AllplanGeo.Point3D(0, 0, indent + bottom_cover),
                                           AllplanGeo.Point3D(0, 0, height - top_cover))

            sides["top"] = WallMeshSide((AllplanGeo.Point2D(-top_bottom_length / 2.,
                                                            top_bottom_indent - concrete_cover - second_layer_cover),
                                         0),
                                        (AllplanGeo.Point2D(top_bottom_length / 2.,
                                                            top_bottom_indent - concrete_cover - second_layer_cover),
                                         0),
                                        0,
                                        AllplanGeo.Point3D(0, 0, indent + bottom_cover),
                                        AllplanGeo.Point3D(0, 0, height - top_cover))

            corners = dict()

            #   we should add this value to get correct value of mesh length
            corner_cover = concrete_cover + second_layer_cover

            corners["left_bottom"] = WallMeshCorner(
                (AllplanGeo.Point2D(-left_right_indent, -top_bottom_indent + short_side_corner_length + corner_cover),
                 0),
                (AllplanGeo.Point2D(-left_right_indent, -top_bottom_indent), concrete_cover + second_layer_cover),
                (AllplanGeo.Point2D(-left_right_indent + long_side_corner_length + corner_cover, -top_bottom_indent),
                 concrete_cover + second_layer_cover),
                0,
                AllplanGeo.Point3D(0, 0, indent),
                AllplanGeo.Point3D(0, 0, height))
            corners["right_bottom"] = WallMeshCorner(
                (AllplanGeo.Point2D(left_right_indent - long_side_corner_length - corner_cover, -top_bottom_indent), 0),
                (AllplanGeo.Point2D(left_right_indent, -top_bottom_indent), concrete_cover + second_layer_cover),
                (AllplanGeo.Point2D(left_right_indent, -top_bottom_indent + short_side_corner_length + corner_cover),
                 concrete_cover + second_layer_cover),
                0,
                AllplanGeo.Point3D(0, 0, indent),
                AllplanGeo.Point3D(0, 0, height))
            corners["right_top"] = WallMeshCorner(
                (AllplanGeo.Point2D(left_right_indent, top_bottom_indent - short_side_corner_length - corner_cover), 0),
                (AllplanGeo.Point2D(left_right_indent, top_bottom_indent), concrete_cover + second_layer_cover),
                (AllplanGeo.Point2D(left_right_indent - long_side_corner_length - corner_cover, top_bottom_indent),
                 concrete_cover + second_layer_cover),
                0,
                AllplanGeo.Point3D(0, 0, indent),
                AllplanGeo.Point3D(0, 0, height))
            corners["left_top"] = WallMeshCorner(
                (AllplanGeo.Point2D(-left_right_indent + long_side_corner_length + corner_cover, top_bottom_indent), 0),
                (AllplanGeo.Point2D(-left_right_indent, top_bottom_indent), concrete_cover + second_layer_cover),
                (AllplanGeo.Point2D(-left_right_indent, top_bottom_indent - short_side_corner_length - corner_cover),
                 concrete_cover + second_layer_cover),
                0,
                AllplanGeo.Point3D(0, 0, indent),
                AllplanGeo.Point3D(0, 0, height))

            for side in sides.keys():
                riser_result = self._build_wall_mesh_side(sides[side])
                riser_result = self.set_common_property(riser_result, None)
                self.mesh_ele_list.extend(riser_result)

            for corner in corners.keys():
                corner_result = self._build_wall_mesh_corner(corners[corner])
                corner_result = self.set_common_property(corner_result, None)
                self.mesh_ele_list.extend(corner_result)

    def _build_wall_mesh_corner(self, corner):
        top_cover = self.top_cover_raiser_mesh
        bottom_cover = self.bottom_cover_raiser_mesh
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()
        shape_props = ReinforcementShapeProperties.mesh(self.wall_corner_ext_mesh_type,
                                                        AllplanReinf.MeshBendingDirection.CrossBars,
                                                        5,  # <- This is up to user
                                                        -1,
                                                        AllplanReinf.BendingShapeType.Freeform)

        shape_builder.AddPoints([corner.get_shape_builder_tuple1(),
                                 corner.get_shape_builder_tuple2(),
                                 corner.get_shape_builder_tuple3(),
                                 0])

        shape = shape_builder.CreateShape(shape_props)

        result = []
        if shape.IsValid():
            value_list = [(shape, 0)]
            MeshPlacementBuilder.create_mesh_placement_by_points(value_list,
                                                                 corner.get_placement_point1(),
                                                                 corner.get_placement_point2(),
                                                                 1, bottom_cover, top_cover,
                                                                 result)
        return result

    def _build_wall_mesh_side(self, side):
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()
        shape_props = ReinforcementShapeProperties.mesh(self.wall_ext_mesh_type,
                                                        AllplanReinf.MeshBendingDirection.LongitudinalBars,
                                                        5,  # <- This is up to user
                                                        -1,
                                                        AllplanReinf.BendingShapeType.Freeform)

        shape_builder.AddPoints([side.get_shape_builder_tuple1(),
                                 side.get_shape_builder_tuple2(),
                                 side.get_shape_builder_offset()])

        shape = shape_builder.CreateShape(shape_props)

        result = []
        if shape.IsValid():
            create_mesh_placement_by_mesh_dimensions(shape,
                                                     side.get_placement_point1(),
                                                     side.get_placement_point2(),
                                                     1, 0, 0,
                                                     result, self.mesh_overlap)
        return result

    def _recalc_with_joints(self, face, height, matrix):
        """
        Метод для пересчета параметров прямоугольника размещения
        с учетом швов между секциями
        :return:
        """
        bot_pnt, height = self._recalc_bot_top_with_joints(
            self.center, height, face)
        matrix.Translate(AllplanGeo.Vector3D(0, 0, bot_pnt.Z - self.center.Z))

        return height, matrix

    def _recalc_bot_top_with_joints(self, bottom_pnt, height, face):
        z = AllplanGeo.Point3D(bottom_pnt)
        if self.vault.joint_type == ePartConnectionType.INT:
            if face == 0:  # На внутренней грани
                if self.bottom_joint:
                    # перенести вниз
                    z = z + AllplanGeo.Vector3D(0, 0, -self.vault.joint_depth)
                    # Увеличить высоту
                    height += self.vault.joint_depth
                if self.top_joint:
                    # Уменьшить высоту
                    height -= self.vault.joint_depth

        elif self.vault.joint_type == ePartConnectionType.EXT:
            if face == 1:  # На внешней грани
                if self.bottom_joint:
                    # перенести вниз
                    z = z + AllplanGeo.Vector3D(0, 0, -self.vault.joint_depth)
                    # Увеличить высоту
                    height += self.vault.joint_depth
                if self.top_joint:
                    # Уменьшить высоту
                    height -= self.vault.joint_depth

        elif self.vault.joint_type == ePartConnectionType.SYM:
            if self.bottom_joint:
                # перенести вниз
                z = z + AllplanGeo.Vector3D(0, 0, -self.vault.joint_depth)
            else:
                # Уменьшить высоту
                height -= self.vault.joint_depth
            if not self.top_joint:
                # Увеличить высоту
                height += self.vault.joint_depth

        return z, height

    def __wall_geo(self, has_bottom_joint=False, has_top_joint=False):
        wall_geo = self.__base_wall_geo()

        if has_bottom_joint or has_top_joint:

            if has_bottom_joint:
                joint_geo = self.__joint_geo()
                if joint_geo:
                    joint_geo = AllplanGeo.Move(
                        joint_geo, AllplanGeo.Vector3D(0, 0, self.center.Z))
                    err, wall_geo = AllplanGeo.MakeUnion(wall_geo, joint_geo)

            if has_top_joint:
                joint_geo = self.__joint_geo()
                if joint_geo:
                    joint_geo = AllplanGeo.Move(joint_geo, AllplanGeo.Vector3D(
                        0, 0, self.center.Z + self.height))
                    err, wall_geo = AllplanGeo.MakeSubtraction(wall_geo, joint_geo)

        wall_geo = self._add_holes(wall_geo, self.vault.hole_data)

        return wall_geo

    def __base_wall_geo(self):
        """
        Helper method for basic wall geometry creation

        :return:    NemAll_Python_Geometry.Brep3D - Walls geometry
        """
        wall_list = []

        wall_axis = AllplanGeo.Polyline3D()
        wall_axis += AllplanGeo.Point3D(-0.5 *
                                        self.length, -0.5 * self.width, self.center.Z)
        wall_axis += AllplanGeo.Point3D(0.5 *
                                        self.length, -0.5 * self.width, self.center.Z)
        wall_list.append(
            Wall(wall_axis, self.wall_thickness_long, self.height))

        wall_axis = AllplanGeo.Polyline3D()
        line = AllplanGeo.Line3D(AllplanGeo.Point3D(0.5 * self.length, -0.5 * self.width, self.center.Z),
                                 AllplanGeo.Point3D(0.5 * self.length, 0.5 * self.width, self.center.Z))
        line.TrimStart(-self.wall_thickness_long)
        line.TrimEnd(-self.wall_thickness_long)
        wall_axis += line
        wall_list.append(
            Wall(wall_axis, self.wall_thickness_short, self.height))

        wall_axis = AllplanGeo.Polyline3D()
        wall_axis += AllplanGeo.Point3D(0.5 * self.length,
                                        0.5 * self.width, self.center.Z)
        wall_axis += AllplanGeo.Point3D(-0.5 * self.length,
                                        0.5 * self.width, self.center.Z)
        wall_list.append(
            Wall(wall_axis, self.wall_thickness_long, self.height))

        wall_axis = AllplanGeo.Polyline3D()
        line = AllplanGeo.Line3D(AllplanGeo.Point3D(-0.5 * self.length, 0.5 * self.width, self.center.Z),
                                 AllplanGeo.Point3D(-0.5 * self.length, -0.5 * self.width, self.center.Z))
        line.TrimStart(-self.wall_thickness_long)
        line.TrimEnd(-self.wall_thickness_long)
        wall_axis += line
        wall_list.append(
            Wall(wall_axis, self.wall_thickness_short, self.height))

        brep_list = AllplanGeo.BRep3DList()
        for wall in wall_list[1:]:
            brep_list.append(wall.get_geo())

        err, res_brep = AllplanGeo.MakeUnion(wall_list[0].get_geo(), brep_list)
        if err == AllplanGeo.eOK:
            return res_brep

    def _add_holes(self, geo, holes_list):
        geo, created_holes = add_holes(geo, holes_list)
        self.holes += created_holes
        return geo

    def __joint_geo(self):
        res_brep = None
        poly = self.__joint_profile(
            self.vault.joint_depth, self.vault.joint_length, self.vault.joint_slope)

        if self.vault.joint_type == ePartConnectionType.INT:
            path = self.__joint_line(self.length, self.width)
            poly = AllplanGeo.Transform(
                poly, self.__joint_matrix(path, -0.5 * math.pi))
            res_brep = self.__joint_brep(poly, path)

        elif self.vault.joint_type == ePartConnectionType.EXT:
            path = self.__joint_line(self.length + 2 * self.wall_thickness_short,
                                     self.width + 2 * self.wall_thickness_long)
            poly = AllplanGeo.Transform(
                poly, self.__joint_matrix(path, 0.5 * math.pi))
            res_brep = self.__joint_brep(poly, path)

        elif self.vault.joint_type == ePartConnectionType.SYM:
            # copy base profile
            poly2 = AllplanGeo.Polyline3D(poly)

            # inner_part
            path = self.__joint_line(self.length, self.width)
            poly = AllplanGeo.Transform(
                poly, self.__joint_matrix(path, -0.5 * math.pi))
            brep1 = self.__joint_brep(poly, path)

            # outer part
            path2 = self.__joint_line(self.length + 2 * self.wall_thickness_short,
                                      self.width + 2 * self.wall_thickness_long)
            poly2 = AllplanGeo.Transform(
                poly2, self.__joint_matrix(path2, 0.5 * math.pi))
            brep2 = self.__joint_brep(poly2, path2)

            err, brep = AllplanGeo.MakeUnion(brep1, brep2)
            if not err:
                res_brep = brep

        return res_brep

    def __joint_matrix(self, path, rot_angle):
        trans_mat = AllplanGeo.Matrix3D()
        trans_mat.Rotation(AllplanGeo.Line3D(AllplanGeo.Point3D(), AllplanGeo.Vector3D(0, 0, 1000)),
                           AllplanGeo.Angle(rot_angle))
        trans_mat.Translate(AllplanGeo.Vector3D(
            AllplanGeo.Point3D(), path.StartPoint))
        return trans_mat

    def __joint_brep(self, profile, path):
        err, brep = AllplanGeo.CreateSweptBRep3D(
            [profile], path, True, True, None, 0)
        if err == AllplanGeo.eOK:
            return brep

    def __joint_profile(self, joint_depth, joint_length, joint_slope):
        poly = AllplanGeo.Polyline3D()
        poly += AllplanGeo.Point3D()
        poly += AllplanGeo.Point3D(0, 0, -joint_depth)
        poly += AllplanGeo.Point3D(joint_length, 0, -joint_depth)
        poly += AllplanGeo.Point3D(joint_length + joint_slope, 0, 0)
        poly += poly.StartPoint

        return poly

    def __joint_line(self, length, width):
        poly = AllplanGeo.Polyline3D()
        poly += AllplanGeo.Point3D(-0.5 * length, -0.5 * width, 0)
        poly += AllplanGeo.Point3D(0.5 * length, -0.5 * width, 0)
        poly += AllplanGeo.Point3D(0.5 * length, 0.5 * width, 0)
        poly += AllplanGeo.Point3D(-0.5 * length, 0.5 * width, 0)
        poly += poly.StartPoint

        return poly

    def supplemental_bar_surf(self, bar_ends_cover=20):

        if not self._suppl_surf:

            length = self.length + 2 * \
                     (self.wall_thickness_short - bar_ends_cover)
            width = self.width + 2 * (self.wall_thickness_long - bar_ends_cover)
            bot_pnt, height = self._recalc_bot_top_with_joints(
                self.center, self.height, 0)
            z = bot_pnt.Z + bar_ends_cover
            height -= 2 * bar_ends_cover

            if self.top_joint:
                height -= self.vault.joint_depth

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
                    base[1].StartPoint, AllplanGeo.Vector3D(0, 0, height))
                err, surf = AllplanGeo.CreateSweptBRep3D(
                    [base[1]], path, False, False, None, 0)
                result_surf[base[0]] = surf

            self._suppl_surf = result_surf

        return self._suppl_surf

    def get_reinf_sections_dims(self, proj_str):
        cover_dim = DimLineData()
        # ---------- outer mat cover ----------
        offs_vec = AllplanGeo.Vector2D(0, -0.25 * self.height)
        dir_vec = AllplanGeo.Vector2D(1000, 0)
        points = AllplanGeo.Point3DList()
        inner_points = AllplanGeo.Point3DList()
        z = self.center.Z + 0.5 * self.height
        if proj_str == 'front':
            x = 0.5 * self.length + self.wall_thickness_short
            points.append(AllplanGeo.Point3D(-x, 0, z))
            points.append(AllplanGeo.Point3D(-x + self.z_cover, 0, z))
            if not self.single_mat_mode:
                inner_points.append(AllplanGeo.Point3D(-0.5 * self.length, 0, z))
                inner_points.append(
                    AllplanGeo.Point3D(-0.5 * self.length - self.z_cover, 0, z))

        elif proj_str == 'right':
            y = 0.5 * self.width + self.wall_thickness_long
            points.append(AllplanGeo.Point3D(0, -y, z))
            points.append(AllplanGeo.Point3D(0, -y + self.z_cover, z))
            if not self.single_mat_mode:
                inner_points.append(AllplanGeo.Point3D(0, -0.5 * self.width, z))
                inner_points.append(AllplanGeo.Point3D(
                    0, -0.5 * self.width - self.z_cover, z))

        cover_dim.push_back(points, offs_vec, dir_vec)
        if not self.single_mat_mode:
            cover_dim.push_back(inner_points, offs_vec, dir_vec)

        return cover_dim

    def get_reinf_labels(self, proj_str, placement_pnt):
        label_prop = AllplanReinf.ReinforcementLabelProperties()

        label_prop.ShowBarDiameter = True
        label_prop.ShowBarCount = True
        label_prop.ShowBarDistance = True
        label_prop.ShowTwoLineText = False

        labels = AllplanReinf.ReinforcementLabelList()

        # Default for front proj
        wall_key = 'short'
        key_list = ['_outer_vertical', '_outer_horizontal',
                    '_inner_vertical', '_inner_horizontal']
        if proj_str == 'right':
            wall_key = 'long'

            # bottom mat
            # В фронтальной проекции размещение вдоль X всегда будет точками, а вдоль Y линиями
        pointer_prop = AllplanReinf.ReinforcementLabelPointerProperties(
            60, True, 500)
        label1 = AllplanReinf.ReinforcementLabel(AllplanReinf.Bar, AllplanReinf.LabelWithDimensionLine,
                                                 self.base_bar_pos[wall_key +
                                                                   key_list[1]],
                                                 label_prop,
                                                 pointer_prop,
                                                 False, -300)

        label_prop.ShowTwoLineText = True
        label2 = AllplanReinf.ReinforcementLabel(AllplanReinf.Bar, AllplanReinf.LabelWithPointer,
                                                 self.base_bar_pos[wall_key +
                                                                   key_list[0]],
                                                 label_prop,
                                                 1, 0.4,
                                                 AllplanGeo.Vector2D(-600, 0),
                                                 AllplanGeo.Angle())
        labels.append(label1)
        labels.append(label2)

        # top mat
        if not self.single_mat_mode:
            pointer_prop = AllplanReinf.ReinforcementLabelPointerProperties(
                60, True, 500)
            label_prop.ShowTwoLineText = False
            label3 = AllplanReinf.ReinforcementLabel(AllplanReinf.Bar, AllplanReinf.LabelWithDimensionLine,
                                                     self.base_bar_pos[wall_key +
                                                                       key_list[3]],
                                                     label_prop,
                                                     pointer_prop,
                                                     False, 300)

            label_prop.ShowTwoLineText = True
            label4 = AllplanReinf.ReinforcementLabel(AllplanReinf.Bar, AllplanReinf.LabelWithPointer,
                                                     self.base_bar_pos[wall_key +
                                                                       key_list[2]],
                                                     label_prop,
                                                     1, 0.6,
                                                     AllplanGeo.Vector2D(-600, 0),
                                                     AllplanGeo.Angle())
            labels.append(label3)
            labels.append(label4)

        return labels

    def traceg3(self, geo, color):
        self.model_ele_list.append(get_3d_ele(geo, color))

    @staticmethod
    def set_common_property(placements, layer):
        com_prop = AllplanBaseElements.CommonProperties()
        com_prop.GetGlobalProperties()

        if layer:
            com_prop.Layer = layer

        for reinf in placements:
            reinf.SetCommonProperties(com_prop)

        return placements


class WallMeshSide:
    "Retains properties of each distinct side of wall to produce mesh on it"

    def __init__(self, shape_builder_tuple1, shape_builder_tuple2, shape_builder_offset, placement_point1,
                 placement_point2):
        self.__shape_builder_tuple1 = shape_builder_tuple1
        self.__shape_builder_tuple2 = shape_builder_tuple2
        self.__shape_builder_offset = shape_builder_offset
        self.__placement_point1 = placement_point1
        self.__placement_point2 = placement_point2

    def get_shape_builder_tuple1(self):
        return self.__shape_builder_tuple1

    def get_shape_builder_tuple2(self):
        return self.__shape_builder_tuple2

    def get_shape_builder_offset(self):
        return self.__shape_builder_offset

    def get_placement_point1(self):
        return self.__placement_point1

    def get_placement_point2(self):
        return self.__placement_point2


class WallMeshCorner:
    "Retains properties of each distinct corner of wall to produce mesh on it"

    def __init__(self, shape_builder_tuple1, shape_builder_tuple2, shape_builder_tuple3, shape_builder_offset,
                 placement_point1, placement_point2):
        self.__shape_builder_tuple1 = shape_builder_tuple1
        self.__shape_builder_tuple2 = shape_builder_tuple2
        self.__shape_builder_tuple3 = shape_builder_tuple3
        self.__shape_builder_offset = shape_builder_offset
        self.__placement_point1 = placement_point1
        self.__placement_point2 = placement_point2

    def get_shape_builder_tuple1(self):
        return self.__shape_builder_tuple1

    def get_shape_builder_tuple2(self):
        return self.__shape_builder_tuple2

    def get_shape_builder_tuple3(self):
        return self.__shape_builder_tuple3

    def get_shape_builder_offset(self):
        return self.__shape_builder_offset

    def get_placement_point1(self):
        return self.__placement_point1

    def get_placement_point2(self):
        return self.__placement_point2
