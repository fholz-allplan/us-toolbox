# Initial development – Allbau Software GmbH, http://www.allplan-tools.de
"""
Script for the showing Cone handling
"""
import math
import tkinter as tk
import webbrowser

import GeometryValidate as GeometryValidate
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_Reinforcement as AllplanReinf
import NemAll_Python_Utility as AllplanUtility
import StdReinfShapeBuilder.LinearBarPlacementBuilder as LinearBarBuilder
import StdReinfShapeBuilder.MeshPlacementBuilder as MeshPlacementBuilder
from PythonPart import PythonPart, View2D3D
from StdReinfShapeBuilder.ConcreteCoverProperties import ConcreteCoverProperties
from StdReinfShapeBuilder.ReinforcementShapeProperties import ReinforcementShapeProperties
from StdReinfShapeBuilder.RotationAngles import RotationAngles

from .part_version import *  # noqa: F403


def check_allplan_version(build_ele, version):
    """
    Check the current Allplan version

    Args:
        build_ele: the building element.
        version:   the current Allplan version

    Returns:
        True/False if version is supported by this script
    """

    # Delete unused arguments
    del build_ele
    del version

    # Support all versions
    return True


def create_element(build_ele, doc):
    """
    Creation of element

    Args:
        build_ele: the building element.
        doc:       input document
    """

    element = Cone(doc)
    return element.create(build_ele)


def modify_element_property(build_ele, name, value):
    """
    Modify property of element

    Args:
        build_ele:  the building element.
        name:       the name of the property.
        value:      new value for property.

    Returns:
        True/False if palette refresh is necessary
    """

    return True


def move_handle(build_ele, handle_prop, input_pnt, doc):
    """
    Modify the element geometry by handles

    Args:
        build_ele:  the building element.
        handle_prop handle properties
        input_pnt:  input point
        doc:        input document
    """
    build_ele.change_property(handle_prop, input_pnt)
    return create_element(build_ele, doc)


class Cone:
    """
    Definition of class Cone
    """

    def __init__(self, doc):
        """
        Initialisation of class Cone

        Args:
            doc: input document
        """

        self.model_ele_list = []
        self.handle_list = []
        self.document = doc

    def create(self, build_ele):
        """
        Create the elements

        Args:
            build_ele:  the building element.

        Returns:
            tuple  with created elements and handles.
        """
        self.create_python_part = build_ele.CreatePythonPart.value
        self.create_views = build_ele.CreateView.value
        self.include_reinf = build_ele.IncludeReinf.value
        self.build_ele = build_ele

        self.span = build_ele.Span.value
        self.height = build_ele.Height.value
        self.length = build_ele.Length.value
        self.skew = build_ele.Skew.value / 180.0 * 3.14159265

        self.top_slab = build_ele.TopSlab.value
        self.bottom_slab = build_ele.BottomSlab.value
        self.wall = build_ele.Wall.value
        self.haunch = build_ele.Haunch.value

        self.bell_checked = build_ele.BellChecked.value
        self.spigot_checked = build_ele.SpigotChecked.value
        self.joint_width = build_ele.JointWidth.value
        self.joint_depth = build_ele.JointDepth.value
        self.joint_slope = build_ele.JointSlope.value

        self.headwall_checked = build_ele.HeadwallChecked.value
        self.headwall_width = build_ele.HeadwallWidth.value
        self.headwall_height = build_ele.HeadwallDepth.value

        self.bar_pos = None
        self.reinf_mesh = build_ele.ReinfMesh.value
        # self.concrete_cover         = build_ele.ConcreteCover.value
        self.exterior_concrete_cover = build_ele.ExteriorConcreteCover.value
        self.interior_concrete_cover = build_ele.InteriorConcreteCover.value
        self.top_slab_exterior_concrete_cover = (
            build_ele.TopSlabExteriorConcreteCover.value
        )

        self.diameter = build_ele.Diameter.value
        self.bending_roller = build_ele.BendingRoller.value
        self.concrete_grade = build_ele.ConcreteGrade.value
        self.steel_grade = build_ele.SteelGrade.value
        self.hook_length = build_ele.HookLength.value

        # Mesh
        # Exterior
        self.slab_to_wall_2_bar_ext_mesh_type = build_ele.SlabWallSlab2ExtMeshType.value # 2-bar config
        self.slab_to_wall_4_bar_ext_mesh_type = build_ele.SlabWallSlab4ExtMeshType.value # 4-bar config
        self.top_slab_ext_mesh_type = build_ele.TopSlabExtMeshType.value # 4 or 8-bar config
        self.bot_slab_ext_mesh_type = build_ele.BotSlabExtMeshType.value # 4 or 8-bar config
        self.top_corner_ext_mesh_type = build_ele.TopCornerExtMeshType.value # 8-bar config
        self.bot_corner_ext_mesh_type = build_ele.BotCornerExtMeshType.value  # 8-bar config
        self.wall_ext_mesh_type = build_ele.WallExtMeshType.value  # 8-bar config

        # Interior
        self.wall_top_int_mesh_type = build_ele.WallTopIntMeshType.value  # 2-bar config
        self.wall_bot_int_mesh_type = build_ele.WallBotIntMeshType.value  # 2-bar config
        self.top_slab_int_mesh_type = build_ele.TopSlabIntMeshType.value  # 4-bar config
        self.bot_slab_int_mesh_type = build_ele.BotSlabIntMeshType.value  # 4-bar config
        self.wall_int_mesh_type = build_ele.WallIntMeshType.value  # 4-bar config

        # Laps
        self.lap_twobar_ext_meshes = build_ele.ExtTwoLapLengthMeshes.value
        self.lap_vertical_eightbar_a1_meshes = build_ele.ExtEightA1VerticalLapLengthMeshes.value
        self.lap_vertical_eightbar_a2_meshes = build_ele.ExtEightA2VerticalLapLengthMeshes.value
        self.lap_horizontal_eightbar_a1_meshes = build_ele.ExtEightA1HorizontalLapLengthMeshes.value
        self.lap_horizontal_eightbar_a2_meshes = build_ele.ExtEightA2HorizontalLapLengthMeshes.value
        self.lap_twobar_int_meshes = build_ele.IntTwoLapLengthMeshes.value
        self.interior_lap_meshes = build_ele.IntFourLapLengthMeshes.value
        self.hook_length_meshes = build_ele.HookLengthMeshes.value

        self.layer = "RU_ALL"
        self.pen_by_layer = False
        self.stroke_by_layer = False
        self.color_by_layer = False

        # Material fields

        self.volume = build_ele.Volume.value
        self.surface = build_ele.Surface.value
        self.density = build_ele.Density.value
        build_ele.Weight.value = self.density * self.volume
        self.weight = build_ele.Weight.value

        # Cast in place zone
        self.cast_in_place = build_ele.CastInPlaceZone.value
        if self.cast_in_place:
            self.cast_in_place_length = build_ele.CastInPlaceLength.value + self.exterior_concrete_cover
        else:
            self.cast_in_place_length = 0
        # views on dev
        dim_line_prop = AllplanBasisElements.Dimensioning.eDimensionLine
        props = AllplanBaseElements.CommonProperties()
        props.Stroke = 10
        # dim_line_prop.SetCommonProperties(props)
        self.dim_prop = AllplanBasisElements.DimensionProperties(
            self.document, dim_line_prop
        )
        self.dim_prop.FontIDDimensionNumber = 3
        self.dim_prop.PointSymbol = 2
        self.dim_prop.TextLocation = (
            AllplanBasisElements.TextLocation.eBASIS_DIM_TOP_CENTER
        )
        self.common_prop = AllplanBaseElements.CommonProperties()

        # different reinforcement settings
        self.exterior_config_mode_rb = build_ele.ExteriorConfigRadioGroup.value
        self.interior_config_mode_rb = build_ele.InteriorConfigRadioGroup.value
        self.exterior_config_mode_rb_bar = build_ele.ExteriorConfigRadioGroupBar.value
        self.interior_config_mode_rb_bar = build_ele.InteriorConfigRadioGroupBar.value
        # default reinforcement types
        self.A100Size = build_ele.A100Size.value  # Top Slab Interior
        self.A100Spacing = build_ele.A100Spacing.value  # Top Slab Interior
        self.A200Size = build_ele.A200Size.value  # Bottom Slab Interior
        self.A200Spacing = build_ele.A200Spacing.value  # Bottom Slab Interior
        self.A300Size = build_ele.A300Size.value  # Top Slab Exterior
        self.A300Spacing = build_ele.A300Spacing.value  # Top Slab Exterior
        self.A400Size = build_ele.A400Size.value  # Bottom Slab Exterior
        self.A400Spacing = build_ele.A400Spacing.value  # Bottom Slab Exterior
        self.A1Size = build_ele.A1Size.value  # Corner/Exterior wall
        self.A1Spacing = build_ele.A1Spacing.value  # Corner/Exterior wall
        self.B1Size = build_ele.B1Size.value  # Wall Interior
        self.B1Spacing = build_ele.B1Spacing.value  # Wall Interior
        self.C1Size = build_ele.C1Size.value  # Longitudinal Exterior
        self.C1Spacing = build_ele.C1Spacing.value  # Longitudinal Exterior
        self.C100Size = build_ele.C100Size.value  # Top Slab longitudinal Interior
        self.C100Spacing = build_ele.C100Spacing.value  # Top Slab longitudinal Interior
        self.C200Size = build_ele.C200Size.value  # Bottom Slab longitudinal Interior
        self.C200Spacing = (
            build_ele.C200Spacing.value
        )  # Bottom Slab longitudinal Interior
        # two bar exterior
        self.A1SizeTwoExt = build_ele.A1SizeTwoExt.value
        self.A1SpacingTwoExt = build_ele.A1SpacingTwoExt.value
        # --------------- other settings are already assigned ---------------
        # four bar exterior
        # --------------- all the settings are already assigned ---------------
        # eight bar exterior
        self.A1SizeEightExt = build_ele.A1SizeEightExt.value
        self.A1SpacingEightExt = build_ele.A1SpacingEightExt.value
        self.A2SizeEightExt = build_ele.A2SizeEightExt.value
        self.A2SpacingEightExt = build_ele.A2SpacingEightExt.value
        self.B2SizeEightExt = build_ele.B2SizeEightExt.value
        self.B2SpacingEightExt = build_ele.B2SpacingEightExt.value
        # --------------- other settings are already assigned ---------------
        # two bar interior
        self.A100SizeTwoInt = build_ele.A100SizeTwoInt.value
        self.A100SpacingTwoInt = build_ele.A100SpacingTwoInt.value
        self.A200SizeTwoInt = build_ele.A200SizeTwoInt.value
        self.A200SpacingTwoInt = build_ele.A200SpacingTwoInt.value
        # eight bar interior
        # --------------- other settings are already assigned ---------------
        # laps
        self.lap_twobar_ext = build_ele.ExtTwoLapLength.value
        self.lap_vertical_eightbar_a1 = build_ele.ExtEightA1VerticalLapLength.value
        self.lap_vertical_eightbar_a2 = build_ele.ExtEightA2VerticalLapLength.value
        self.lap_horizontal_eightbar_a1 = build_ele.ExtEightA1HorizontalLapLength.value
        self.lap_horizontal_eightbar_a2 = build_ele.ExtEightA2HorizontalLapLength.value
        self.lap_twobar_int = build_ele.IntTwoLapLength.value
        self.interior_lap = build_ele.IntFourLapLength.value
        # indent
        self.vertical_shift = self.height / 2.0 + self.bottom_slab

        # --------------- reinforcement position numbers --------------------
        self.reinf_A1_pos = None
        self.reinf_A2_pos = None
        self.reinf_B2_pos = None
        self.reinf_A1_A2_B2_A300_A400_pos = None
        self.reinf_A1_A2_B2_pos = None
        self.reinf_A300_pos = None
        self.reinf_A400_pos = None
        self.reinf_C1_ext_pos = None
        self.reinf_A100_pos = None
        self.reinf_A200_pos = None
        self.reinf_A100_B1_pos = None
        self.reinf_A200_B1_pos = None
        self.reinf_B1_pos = None
        self.reinf_C100_pos = None
        self.reinf_C200_pos = None
        self.reinf_C1_int_pos = None

        self.create_cone3d(build_ele)
        return (self.model_ele_list, self.handle_list)

    def create_reinf_common_prop(self):
        """
        Create the reinforcement common properties
        """

        com_prop = AllplanBaseElements.CommonProperties()

        com_prop.GetGlobalProperties()

        if self.layer == "Standard":
            com_prop.Layer = 3700

        elif self.layer == "RU_ALL":
            com_prop.Layer = 3864

        elif self.layer == "RU_R":
            com_prop.Layer = 3829

        com_prop.PenByLayer = self.pen_by_layer
        com_prop.StrokeByLayer = self.stroke_by_layer
        com_prop.ColorByLayer = self.color_by_layer

        return com_prop

    def calculate_volume_and_surface(self, polyhed):
        err, volume, surface, GravityPoint = AllplanGeo.CalcMass(polyhed)

        if err:
            self.build_ele.Volume.value = 0.0
            self.build_ele.Surface.value = 0.0
        else:
            self.build_ele.Volume.value = volume / 28316846.592
            self.build_ele.Surface.value = surface / 92903.04

        self.volume = self.build_ele.Volume.value
        self.surface = self.build_ele.Surface.value
        self.density = self.build_ele.Density.value
        self.weight = self.density * self.volume
        self.build_ele.Weight.value = self.weight

    def create_attributes(self):
        attr_list = []
        attr_list.append(AllplanBaseElements.AttributeDouble(223, self.volume))
        attr_list.append(AllplanBaseElements.AttributeDouble(721, self.weight))
        attr_list.append(AllplanBaseElements.AttributeDouble(722, self.surface))

        return attr_list

    def create_cone3d(self, build_ele):
        """
        Main method for creating the geometry and reinforcements

        Args:
            build_ele:  the building element.

        Returns:
            tuple of geometry and handles
        """
        geometry = []
        self.reinf_ele_list = []

        com_prop = AllplanBaseElements.CommonProperties()
        com_prop.GetGlobalProperties()

        if self.bell_checked:
            self.length -= self.joint_depth
        # if self.spigot_checked:
        #     self.length -= self.joint_depth

        x1 = self.span / 2.0 + self.wall
        x2 = x1 - self.wall
        x3 = x2 - self.haunch

        y11 = self.height / 2.0 + self.top_slab
        y21 = y11 - self.top_slab
        y31 = y21 - self.haunch
        y12 = self.height / 2.0 + self.bottom_slab
        y22 = y12 - self.bottom_slab
        y32 = y22 - self.haunch

        outer1 = AllplanGeo.Polyline3D()
        outer1 += AllplanGeo.Point3D(-(self.span / 2.0 + self.wall), 0, -y12)
        outer1 += AllplanGeo.Point3D(-(self.span / 2.0 + self.wall), 0, y11)
        outer1 += AllplanGeo.Point3D(self.span / 2.0 + self.wall, 0.0, y11)
        outer1 += AllplanGeo.Point3D(self.span / 2.0 + self.wall, 0.0, -y12)
        outer1 += outer1.GetStartPoint()

        # self.model_ele_list.append(AllplanBasisElements.ModelElement3D(com_prop, outer1))

        outer2 = AllplanGeo.Polyline3D(outer1)

        skew_in_degrees = self.skew * 180 / 3.14159265
        xAdjustment = math.tan(self.skew) * self.length
        LAdjustment = (1.0 / math.cos(self.skew) - 1) * self.length

        count = outer2.Count()
        for index in range(0, count):
            point = outer2[index]
            point.X = point.X - xAdjustment
            point.Y = self.length
            outer2[index] = point

        # self.model_ele_list.append(AllplanBasisElements.ModelElement3D(com_prop, outer2))

        outerprofiles = [outer1, outer2]

        inner1 = AllplanGeo.Polyline3D()
        inner1 += AllplanGeo.Point3D(-x2, 0.0, -y32)
        inner1 += AllplanGeo.Point3D(-x2, 0.0, y31)
        inner1 += AllplanGeo.Point3D(-x3, 0.0, y21)
        inner1 += AllplanGeo.Point3D(x3, 0.0, y21)
        inner1 += AllplanGeo.Point3D(x2, 0.0, y31)
        inner1 += AllplanGeo.Point3D(x2, 0.0, -y32)
        inner1 += AllplanGeo.Point3D(x3, 0.0, -y22)
        inner1 += AllplanGeo.Point3D(-x3, 0.0, -y22)
        inner1 += inner1.GetStartPoint()

        inner2 = AllplanGeo.Polyline3D(inner1)

        count = inner2.Count()
        for index in range(0, count):
            point = inner2[index]
            point.X = point.X - xAdjustment
            point.Y = self.length
            inner2[index] = point

        innerprofiles = [inner1, inner2]

        err, brep = AllplanGeo.CreateLoftedBRep3D(
            outerprofiles, innerprofiles, True, True, False, False
        )

        # Bell
        if self.bell_checked and (
            self.joint_width <= self.top_slab
            or self.joint_width <= self.bottom_slab
            or self.joint_width <= self.wall
        ):
            bell = self.create_bell()
            err, brep = AllplanGeo.MakeUnion(brep, bell)
            # geometry.append(bell)

        # Spigot
        if self.spigot_checked and (
            self.joint_width <= self.top_slab
            or self.joint_width <= self.bottom_slab
            or self.joint_width <= self.wall
        ):
            spigot = self.create_spigot()
            err, brep = AllplanGeo.MakeUnion(brep, spigot)
            # geometry.append(spigot)

        # Headwall
        if self.headwall_checked:
            headwall = self.create_headwall()
            if headwall:
                err, brep = AllplanGeo.MakeUnion(brep, headwall)
            # geometry.append(spigot)

        if not err and brep.IsValid:
            _, polyhedron = AllplanGeo.CreatePolyhedron(
                brep,
                AllplanGeo.ApproximationSettings(
                    AllplanGeo.eApproximationSettingsType.ASET_BREP_TESSELATION, 0.5
                ),
            )
            self.calculate_volume_and_surface(polyhedron)
            polyhedron = AllplanGeo.Move(
                polyhedron, AllplanGeo.Vector3D(0, 0, self.vertical_shift)
            )
            main_geometry = AllplanBasisElements.ModelElement3D(com_prop, polyhedron)

        geometry.append(main_geometry)
        if self.include_reinf:
            self.reinf_ele_list = self.create_reinforcements(
                x1, y11, y12, skew_in_degrees, xAdjustment, LAdjustment
            )
        for r in self.reinf_ele_list:
            r.Move(AllplanGeo.Vector3D(0, 0, self.vertical_shift))
        if self.create_python_part:
            views = []
            views = [View2D3D(geometry)]
            attr_list = self.create_attributes()
            pythonpart = PythonPart(
                "Box Culvert",
                parameter_list=build_ele.get_params_list(),
                hash_value=build_ele.get_hash(),
                python_file=build_ele.pyp_file_name,
                views=views,
                reinforcement=self.reinf_ele_list,
                attribute_list=attr_list,
            )
            self.model_ele_list = pythonpart.create()
        else:
            self.model_ele_list.extend(geometry)
            self.model_ele_list.extend(self.reinf_ele_list)

        if self.create_views:
            self.model_ele_list.extend(self.create_sections_and_views())

    def get_position_number(self):
        """
        get unique position number for reinforcement

        return: int - position number
        """
        if self.bar_pos:
            self.bar_pos += 1
            return self.bar_pos
        else:
            self.bar_pos = AllplanReinf.ReinforcementUtil.GetNextBarPositionNumber(
                self.document
            )
            return self.bar_pos

    def create_reinforcements(
        self, x1, y11, y12, skew_in_degrees, xAdjustment, LAdjustment
    ):
        """
        create reinforcements(either bars or meshes)

        Args:
            x1: x value to wall end point
            y11: y value to top slab end point
            y12: y value to the bottom slab end point
            skew_in_degrees: skew in degrees
            xAdjustment: x adjustments in case of the skew
            LAdjustment: L adjustments in case of the skew

        Returns:
            list of reinforcements
        """

        reinforcement = []
        if self.reinf_mesh:
            reinforcement = self.create_reinf_meshes(
                x1, y11, y12, skew_in_degrees, xAdjustment, LAdjustment
            )
        else:
            reinforcement = self.create_reinf_bars(
                x1, y11, y12, skew_in_degrees, xAdjustment, LAdjustment
            )

        return reinforcement

    def create_reinf_meshes(
        self, x1, y11, y12, skew_in_degrees, xAdjustment, LAdjustment
    ):
        """
        create reinforcements(either bars or meshes)

        Args:
            x1: x value to wall end point
            y11: y value to top slab end point
            y12: y value to the bottom slab end point
            skew_in_degrees: skew in degrees
            xAdjustment: x adjustments in case of the skew
            LAdjustment: L adjustments in case of the skew

        Returns:
            list of reinforcement meshes
        """
        reinforcement = []

        x2 = x1 - self.wall
        y21 = y11 - self.top_slab
        y22 = y12 - self.bottom_slab

        if self.exterior_config_mode_rb == 0:  # exterior 2-bar
            reinforcement.extend(
                self.create_meshes_ext_2_bar(x1, y11, y12, xAdjustment)
            )
        elif self.exterior_config_mode_rb == 1:  # exterior 4-bar
            reinforcement.extend(
                self.create_meshes_ext_4_bar(x1, y11, y12, xAdjustment)
            )
        elif self.exterior_config_mode_rb == 2:  # exterior 8-bar
            reinforcement.extend(
                self.create_meshes_ext_8_bar(x1, y11, y12, xAdjustment)
            )
        if self.interior_config_mode_rb == 0:  # interior 2-bar
            reinforcement.extend(
                self.create_meshes_int_2_bar(x2, y21, y22, xAdjustment)
            )
        elif self.interior_config_mode_rb == 1:  # interior 4-bar
            reinforcement.extend(
                self.create_meshes_int_4_bar(x2, y21, y22, xAdjustment)
            )

        return reinforcement

    def create_meshes_ext_2_bar(self, x1, y11, y12, xAdjustment):
        reinforcement = []

        bell_depth = 0
        if self.bell_checked and self.skew == 0:
            bell_depth = self.joint_depth

        concrete_cover_props = ConcreteCoverProperties.left_right_bottom(
            self.exterior_concrete_cover,
            self.exterior_concrete_cover,
            self.exterior_concrete_cover,
        )

        # Left wall
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        model_angles = RotationAngles(-90, 0, 0)

        shape_builder.AddPoints(
            [
                (AllplanGeo.Point2D(-x1, -y11), concrete_cover_props.bottom),
                (AllplanGeo.Point2D(-x1, y12), -concrete_cover_props.left),
                (self.top_slab_exterior_concrete_cover),
            ]
        )

        shape_builder.SetHookStart(
            self.span / 2.0 + self.wall - self.exterior_concrete_cover + self.lap_twobar_ext_meshes / 2.0, -90, AllplanReinf.HookType.eAnchorage
        )
        shape_builder.SetHookEnd(
            self.span / 2.0 + self.wall - self.exterior_concrete_cover + self.lap_twobar_ext_meshes / 2.0, -90, AllplanReinf.HookType.eAnchorage
        )

        shape_props = ReinforcementShapeProperties(
            self.A1Size,
            self.bending_roller,
            self.steel_grade,
            self.concrete_grade,
            AllplanReinf.BendingShapeType.Freeform,
            self.slab_to_wall_2_bar_ext_mesh_type,
            AllplanReinf.MeshBendingDirection.LongitudinalBars,
        )

        shape = shape_builder.CreateShape(shape_props)

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        result = []
        if shape.IsValid():
            value_list = [(shape, 0)]
            MeshPlacementBuilder.create_mesh_placement_by_points(
                value_list,
                AllplanGeo.Point3D(0, 0, 0),
                AllplanGeo.Point3D(
                    -xAdjustment,
                    self.length + bell_depth + self.cast_in_place_length,
                    0,
                ),
                1,
                self.exterior_concrete_cover,
                self.exterior_concrete_cover,
                result,
            )
        
        reinforcement.extend(result)

        # Right wall
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        model_angles = RotationAngles(-90, 0, 0)

        shape_builder.AddPoints(
            [
                (AllplanGeo.Point2D(x1, -y11), concrete_cover_props.bottom),
                (AllplanGeo.Point2D(x1, y12), concrete_cover_props.left),
                (self.top_slab_exterior_concrete_cover),
            ]
        )

        shape_builder.SetHookStart(
            self.span / 2.0 + self.wall - self.exterior_concrete_cover + self.lap_twobar_ext_meshes / 2.0, 90, AllplanReinf.HookType.eAnchorage
        )
        shape_builder.SetHookEnd(
            self.span / 2.0 + self.wall - self.exterior_concrete_cover + self.lap_twobar_ext_meshes / 2.0, 90, AllplanReinf.HookType.eAnchorage
        )

        shape_props = ReinforcementShapeProperties(
            self.A1Size,
            self.bending_roller,
            self.steel_grade,
            self.concrete_grade,
            AllplanReinf.BendingShapeType.Freeform,
            self.slab_to_wall_2_bar_ext_mesh_type,
            AllplanReinf.MeshBendingDirection.LongitudinalBars,
        )

        shape = shape_builder.CreateShape(shape_props)

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        result = []
        if shape.IsValid():
            value_list = [(shape, 0)]
            MeshPlacementBuilder.create_mesh_placement_by_points(
                value_list,
                AllplanGeo.Point3D(0, 0, 0),
                AllplanGeo.Point3D(
                    -xAdjustment,
                    self.length + bell_depth + self.cast_in_place_length,
                    0,
                ),
                1,
                self.exterior_concrete_cover,
                self.exterior_concrete_cover,
                result,
            )

        reinforcement.extend(result)

        return reinforcement

    def create_meshes_ext_4_bar(self, x1, y11, y12, xAdjustment):
        reinforcement = []

        bell_depth = 0
        if self.bell_checked and self.skew == 0:
            bell_depth = self.joint_depth

        concrete_cover_props = ConcreteCoverProperties.left_right_bottom(
            self.exterior_concrete_cover,
            self.exterior_concrete_cover,
            self.exterior_concrete_cover,
        )
        # Exterior
        # Top slab
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        model_angles = RotationAngles(-90, 0, 0)

        shape_builder.AddPoints(
            [
                (AllplanGeo.Point2D(-x1, 0), concrete_cover_props.left),
                (AllplanGeo.Point2D(x1, 0), self.top_slab_exterior_concrete_cover),
                (concrete_cover_props.right),
            ]
        )

        shape_props = ReinforcementShapeProperties(
            self.A300Size,
            self.bending_roller,
            self.steel_grade,
            self.concrete_grade,
            AllplanReinf.BendingShapeType.Freeform,
            self.top_slab_ext_mesh_type,
            AllplanReinf.MeshBendingDirection.LongitudinalBars,
        )

        shape = shape_builder.CreateShape(shape_props)

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        result = []
        if shape.IsValid():
            value_list = [(shape, 0)]
            MeshPlacementBuilder.create_mesh_placement_by_points(
                value_list,
                AllplanGeo.Point3D(0, 0, y11),
                AllplanGeo.Point3D(
                    -xAdjustment,
                    self.length + bell_depth + self.cast_in_place_length,
                    y11,
                ),
                1,
                self.exterior_concrete_cover,
                self.exterior_concrete_cover,
                result,
            )

        reinforcement.extend(result)

        # Bottom slab
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        model_angles = RotationAngles(-90, 0, 0)

        shape_builder.AddPoints(
            [
                (AllplanGeo.Point2D(-x1, 0), concrete_cover_props.left),
                (AllplanGeo.Point2D(x1, 0), -concrete_cover_props.bottom),
                (concrete_cover_props.right),
            ]
        )

        shape_props = ReinforcementShapeProperties(
            self.A400Size,
            self.bending_roller,
            self.steel_grade,
            self.concrete_grade,
            AllplanReinf.BendingShapeType.Freeform,
            self.bot_slab_ext_mesh_type,
            AllplanReinf.MeshBendingDirection.LongitudinalBars,
        )

        shape = shape_builder.CreateShape(shape_props)

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        result = []
        if shape.IsValid():
            value_list = [(shape, 0)]
            MeshPlacementBuilder.create_mesh_placement_by_points(
                value_list,
                AllplanGeo.Point3D(0, 0, -y12),
                AllplanGeo.Point3D(
                    -xAdjustment,
                    self.length + bell_depth + self.cast_in_place_length,
                    -y12,
                ),
                1,
                self.exterior_concrete_cover,
                self.exterior_concrete_cover,
                result,
            )

        reinforcement.extend(result)

        # Left wall
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        model_angles = RotationAngles(-90, 0, 0)

        shape_builder.AddPoints(
            [
                (AllplanGeo.Point2D(-x1, -y11), concrete_cover_props.bottom),
                (AllplanGeo.Point2D(-x1, y12), -concrete_cover_props.left),
                (self.top_slab_exterior_concrete_cover),
            ]
        )

        shape_builder.SetHookStart(
            self.hook_length_meshes, -90, AllplanReinf.HookType.eAnchorage
        )
        shape_builder.SetHookEnd(
            self.hook_length_meshes, -90, AllplanReinf.HookType.eAnchorage
        )

        shape_props = ReinforcementShapeProperties(
            self.A1Size,
            self.bending_roller,
            self.steel_grade,
            self.concrete_grade,
            AllplanReinf.BendingShapeType.Freeform,
            self.slab_to_wall_4_bar_ext_mesh_type,
            AllplanReinf.MeshBendingDirection.LongitudinalBars,
        )

        shape = shape_builder.CreateShape(shape_props)

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        result = []
        if shape.IsValid():
            value_list = [(shape, 0)]
            MeshPlacementBuilder.create_mesh_placement_by_points(
                value_list,
                AllplanGeo.Point3D(0, 0, 0),
                AllplanGeo.Point3D(
                    -xAdjustment,
                    self.length + bell_depth + self.cast_in_place_length,
                    0,
                ),
                1,
                self.exterior_concrete_cover,
                self.exterior_concrete_cover,
                result,
            )
        
        reinforcement.extend(result)

        # Right wall
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        model_angles = RotationAngles(-90, 0, 0)

        shape_builder.AddPoints(
            [
                (AllplanGeo.Point2D(x1, -y11), concrete_cover_props.bottom),
                (AllplanGeo.Point2D(x1, y12), concrete_cover_props.left),
                (self.top_slab_exterior_concrete_cover),
            ]
        )

        shape_builder.SetHookStart(
            self.hook_length_meshes, 90, AllplanReinf.HookType.eAnchorage
        )
        shape_builder.SetHookEnd(
            self.hook_length_meshes, 90, AllplanReinf.HookType.eAnchorage
        )

        shape_props = ReinforcementShapeProperties(
            self.A1Size,
            self.bending_roller,
            self.steel_grade,
            self.concrete_grade,
            AllplanReinf.BendingShapeType.Freeform,
            self.slab_to_wall_4_bar_ext_mesh_type,
            AllplanReinf.MeshBendingDirection.LongitudinalBars,
        )

        shape = shape_builder.CreateShape(shape_props)

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        result = []
        if shape.IsValid():
            value_list = [(shape, 0)]
            MeshPlacementBuilder.create_mesh_placement_by_points(
                value_list,
                AllplanGeo.Point3D(0, 0, 0),
                AllplanGeo.Point3D(
                    -xAdjustment,
                    self.length + bell_depth + self.cast_in_place_length,
                    0,
                ),
                1,
                self.exterior_concrete_cover,
                self.exterior_concrete_cover,
                result,
            )

        reinforcement.extend(result)

        return reinforcement

    def create_meshes_ext_8_bar(self, x1, y11, y12, xAdjustment):
        reinforcement = []

        bell_depth = 0
        if self.bell_checked and self.skew == 0:
            bell_depth = self.joint_depth

        concrete_cover_props = ConcreteCoverProperties.left_right_bottom(
            self.exterior_concrete_cover,
            self.exterior_concrete_cover,
            self.exterior_concrete_cover,
        )
        # Top slab
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        model_angles = RotationAngles(-90, 0, 0)

        shape_builder.AddPoints(
            [
                (AllplanGeo.Point2D(-x1, 0), concrete_cover_props.left),
                (AllplanGeo.Point2D(x1, 0), self.top_slab_exterior_concrete_cover),
                (concrete_cover_props.right),
            ]
        )

        shape_props = ReinforcementShapeProperties(
            self.A300Size,
            self.bending_roller,
            self.steel_grade,
            self.concrete_grade,
            AllplanReinf.BendingShapeType.Freeform,
            self.top_slab_ext_mesh_type,
            AllplanReinf.MeshBendingDirection.LongitudinalBars,
        )

        shape = shape_builder.CreateShape(shape_props)

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        result = []
        if shape.IsValid():
            value_list = [(shape, 0)]
            MeshPlacementBuilder.create_mesh_placement_by_points(
                value_list,
                AllplanGeo.Point3D(0, 0, y11),
                AllplanGeo.Point3D(
                    -xAdjustment,
                    self.length + bell_depth + self.cast_in_place_length,
                    y11,
                ),
                1,
                self.exterior_concrete_cover,
                self.exterior_concrete_cover,
                result,
            )

        reinforcement.extend(result)

        # Bottom slab
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        model_angles = RotationAngles(-90, 0, 0)

        shape_builder.AddPoints(
            [
                (AllplanGeo.Point2D(-x1, 0), concrete_cover_props.left),
                (AllplanGeo.Point2D(x1, 0), -concrete_cover_props.bottom),
                (concrete_cover_props.right),
            ]
        )

        shape_props = ReinforcementShapeProperties(
            self.A400Size,
            self.bending_roller,
            self.steel_grade,
            self.concrete_grade,
            AllplanReinf.BendingShapeType.Freeform,
            self.bot_slab_ext_mesh_type,
            AllplanReinf.MeshBendingDirection.LongitudinalBars,
        )

        shape = shape_builder.CreateShape(shape_props)

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        result = []
        if shape.IsValid():
            value_list = [(shape, 0)]
            MeshPlacementBuilder.create_mesh_placement_by_points(
                value_list,
                AllplanGeo.Point3D(0, 0, -y12),
                AllplanGeo.Point3D(
                    -xAdjustment,
                    self.length + bell_depth + self.cast_in_place_length,
                    -y12,
                ),
                1,
                self.exterior_concrete_cover,
                self.exterior_concrete_cover,
                result,
            )

        reinforcement.extend(result)

        # Left wall
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        model_angles = RotationAngles(-90, 0, 0)

        shape_builder.AddPoints(
            [
                (AllplanGeo.Point2D(-x1, -y11), concrete_cover_props.bottom),
                (AllplanGeo.Point2D(-x1, y12), -concrete_cover_props.left),
                (self.top_slab_exterior_concrete_cover),
            ]
        )

        shape_props = ReinforcementShapeProperties(
            self.A1Size,
            self.bending_roller,
            self.steel_grade,
            self.concrete_grade,
            AllplanReinf.BendingShapeType.Freeform,
            self.wall_ext_mesh_type,
            AllplanReinf.MeshBendingDirection.LongitudinalBars,
        )

        shape = shape_builder.CreateShape(shape_props)

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        result = []
        if shape.IsValid():
            value_list = [(shape, 0)]
            MeshPlacementBuilder.create_mesh_placement_by_points(
                value_list,
                AllplanGeo.Point3D(0, 0, 0),
                AllplanGeo.Point3D(
                    -xAdjustment,
                    self.length + bell_depth + self.cast_in_place_length,
                    0,
                ),
                1,
                self.exterior_concrete_cover,
                self.exterior_concrete_cover,
                result,
            )
        
        reinforcement.extend(result)

        # Right wall
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        model_angles = RotationAngles(-90, 0, 0)

        shape_builder.AddPoints(
            [
                (AllplanGeo.Point2D(x1, -y11), concrete_cover_props.bottom),
                (AllplanGeo.Point2D(x1, y12), concrete_cover_props.left),
                (self.top_slab_exterior_concrete_cover),
            ]
        )

        shape_props = ReinforcementShapeProperties(
            self.A1Size,
            self.bending_roller,
            self.steel_grade,
            self.concrete_grade,
            AllplanReinf.BendingShapeType.Freeform,
            self.wall_ext_mesh_type,
            AllplanReinf.MeshBendingDirection.LongitudinalBars,
        )

        shape = shape_builder.CreateShape(shape_props)

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        result = []
        if shape.IsValid():
            value_list = [(shape, 0)]
            MeshPlacementBuilder.create_mesh_placement_by_points(
                value_list,
                AllplanGeo.Point3D(0, 0, 0),
                AllplanGeo.Point3D(
                    -xAdjustment,
                    self.length + bell_depth + self.cast_in_place_length,
                    0,
                ),
                1,
                self.exterior_concrete_cover,
                self.exterior_concrete_cover,
                result,
            )

        reinforcement.extend(result)

        # Corner L-bars
        # Left top
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        model_angles = RotationAngles(90, 0, 0)

        shape_builder.AddPoints(
            [
                (AllplanGeo.Point2D(-x1 + self.lap_horizontal_eightbar_a1_meshes + concrete_cover_props.left, y12 - self.top_slab_exterior_concrete_cover), 0),
                (AllplanGeo.Point2D(-x1 + concrete_cover_props.left, y12 - self.top_slab_exterior_concrete_cover), 0),
                (AllplanGeo.Point2D(-x1 + concrete_cover_props.left, y12 - self.lap_vertical_eightbar_a1_meshes - self.top_slab_exterior_concrete_cover), 0),
                (0),
            ]
        )

        shape_props = ReinforcementShapeProperties(
            self.A1Size,
            self.bending_roller,
            self.steel_grade,
            self.concrete_grade,
            AllplanReinf.BendingShapeType.Freeform,
            self.top_corner_ext_mesh_type,
            AllplanReinf.MeshBendingDirection.LongitudinalBars,
        )

        shape = shape_builder.CreateShape(shape_props)

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        result = []
        if shape.IsValid():
            value_list = [(shape, 0)]
            MeshPlacementBuilder.create_mesh_placement_by_points(
                value_list,
                AllplanGeo.Point3D(0, 0, 0),
                AllplanGeo.Point3D(
                    -xAdjustment,
                    self.length + bell_depth + self.cast_in_place_length,
                    0,
                ),
                1,
                self.exterior_concrete_cover,
                self.exterior_concrete_cover,
                result,
            )

        reinforcement.extend(result)

        # Right top
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        model_angles = RotationAngles(90, 0, 0)

        shape_builder.AddPoints(
            [
                (AllplanGeo.Point2D(x1 - concrete_cover_props.left, y12 - self.lap_vertical_eightbar_a1_meshes - self.top_slab_exterior_concrete_cover), 0),
                (AllplanGeo.Point2D(x1 - concrete_cover_props.left, y12 - self.top_slab_exterior_concrete_cover), 0),
                (AllplanGeo.Point2D(x1 - self.lap_horizontal_eightbar_a1_meshes - concrete_cover_props.left, y12 - self.top_slab_exterior_concrete_cover), 0),
                (0),
            ]
        )

        shape_props = ReinforcementShapeProperties(
            self.A1Size,
            self.bending_roller,
            self.steel_grade,
            self.concrete_grade,
            AllplanReinf.BendingShapeType.Freeform,
            self.top_corner_ext_mesh_type,
            AllplanReinf.MeshBendingDirection.LongitudinalBars,
        )

        shape = shape_builder.CreateShape(shape_props)

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        result = []
        if shape.IsValid():
            value_list = [(shape, 0)]
            MeshPlacementBuilder.create_mesh_placement_by_points(
                value_list,
                AllplanGeo.Point3D(0, 0, 0),
                AllplanGeo.Point3D(
                    -xAdjustment,
                    self.length + bell_depth + self.cast_in_place_length,
                    0,
                ),
                1,
                self.exterior_concrete_cover,
                self.exterior_concrete_cover,
                result,
            )

        reinforcement.extend(result)

        # Left bottom
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        model_angles = RotationAngles(90, 0, 0)

        shape_builder.AddPoints(
            [
                (AllplanGeo.Point2D(-x1 + concrete_cover_props.left, -y12 + self.lap_vertical_eightbar_a1_meshes + concrete_cover_props.bottom), 0),
                (AllplanGeo.Point2D(-x1 + concrete_cover_props.left, -y12 + concrete_cover_props.bottom), 0),
                (AllplanGeo.Point2D(-x1 + self.lap_horizontal_eightbar_a1_meshes + concrete_cover_props.left, -y12 + concrete_cover_props.bottom), 0),
                (0),
            ]
        )

        shape_props = ReinforcementShapeProperties(
            self.A1Size,
            self.bending_roller,
            self.steel_grade,
            self.concrete_grade,
            AllplanReinf.BendingShapeType.Freeform,
            self.bot_corner_ext_mesh_type,
            AllplanReinf.MeshBendingDirection.LongitudinalBars,
        )

        shape = shape_builder.CreateShape(shape_props)

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        result = []
        if shape.IsValid():
            value_list = [(shape, 0)]
            MeshPlacementBuilder.create_mesh_placement_by_points(
                value_list,
                AllplanGeo.Point3D(0, 0, 0),
                AllplanGeo.Point3D(
                    -xAdjustment,
                    self.length + bell_depth + self.cast_in_place_length,
                    0,
                ),
                1,
                self.exterior_concrete_cover,
                self.exterior_concrete_cover,
                result,
            )

        reinforcement.extend(result)

        # Right bottom
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        model_angles = RotationAngles(90, 0, 0)

        shape_builder.AddPoints(
            [
                (AllplanGeo.Point2D(x1 - self.lap_horizontal_eightbar_a1_meshes - concrete_cover_props.right, -y12 + concrete_cover_props.bottom), 0),
                (AllplanGeo.Point2D(x1 - concrete_cover_props.right, -y12 + concrete_cover_props.bottom), 0),
                (AllplanGeo.Point2D(x1 - concrete_cover_props.right, -y12 + self.lap_vertical_eightbar_a1_meshes + concrete_cover_props.bottom), 0),
                (0),
            ]
        )

        shape_props = ReinforcementShapeProperties(
            self.A1Size,
            self.bending_roller,
            self.steel_grade,
            self.concrete_grade,
            AllplanReinf.BendingShapeType.Freeform,
            self.bot_corner_ext_mesh_type,
            AllplanReinf.MeshBendingDirection.LongitudinalBars,
        )

        shape = shape_builder.CreateShape(shape_props)

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        result = []
        if shape.IsValid():
            value_list = [(shape, 0)]
            MeshPlacementBuilder.create_mesh_placement_by_points(
                value_list,
                AllplanGeo.Point3D(0, 0, 0),
                AllplanGeo.Point3D(
                    -xAdjustment,
                    self.length + bell_depth + self.cast_in_place_length,
                    0,
                ),
                1,
                self.exterior_concrete_cover,
                self.exterior_concrete_cover,
                result,
            )

        reinforcement.extend(result)

        return reinforcement

    def create_meshes_int_2_bar(self, x2, y21, y22, xAdjustment):
        reinforcement = []

        # Top slab
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        model_angles = RotationAngles(90, 0, 0)
        concrete_cover_props = ConcreteCoverProperties.left_right_bottom(
            self.interior_concrete_cover,
            self.interior_concrete_cover,
            self.interior_concrete_cover,
        )

        shape_builder.AddPoints(
            [
                (AllplanGeo.Point2D(-x2, -self.lap_twobar_int_meshes / 2.0), 0),
                (AllplanGeo.Point2D(-x2, y21), concrete_cover_props.left),
                (AllplanGeo.Point2D(x2, y21), concrete_cover_props.bottom),
                (AllplanGeo.Point2D(x2, -self.lap_twobar_int_meshes / 2.0), concrete_cover_props.right),
                (0),
            ]
        )

        shape_props = ReinforcementShapeProperties(
            self.A100Size,
            self.bending_roller,
            self.steel_grade,
            self.concrete_grade,
            AllplanReinf.BendingShapeType.Freeform,
            self.wall_top_int_mesh_type,
            AllplanReinf.MeshBendingDirection.LongitudinalBars,
        )

        shape = shape_builder.CreateShape(shape_props)

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        result = []
        if shape.IsValid():
            value_list = [(shape, 0)]
            MeshPlacementBuilder.create_mesh_placement_by_points(
                value_list,
                AllplanGeo.Point3D(0, 0, 0),
                AllplanGeo.Point3D(
                    -xAdjustment, self.length + self.cast_in_place_length, 0
                ),
                1,
                self.exterior_concrete_cover,
                self.exterior_concrete_cover,
                result,
            )

        reinforcement.extend(result)

        # Bottom slab
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        model_angles = RotationAngles(90, 0, 0)
        concrete_cover_props = ConcreteCoverProperties.left_right_bottom(
            self.interior_concrete_cover,
            self.interior_concrete_cover,
            self.interior_concrete_cover,
        )

        shape_builder.AddPoints(
            [
                (AllplanGeo.Point2D(x2, self.lap_twobar_int_meshes / 2.0), 0),
                (AllplanGeo.Point2D(x2, -y21), concrete_cover_props.right),
                (AllplanGeo.Point2D(-x2, -y21), concrete_cover_props.bottom),
                (AllplanGeo.Point2D(-x2, self.lap_twobar_int_meshes / 2.0), concrete_cover_props.left),
                (0),
            ]
        )

        shape_props = ReinforcementShapeProperties(
            self.A100Size,
            self.bending_roller,
            self.steel_grade,
            self.concrete_grade,
            AllplanReinf.BendingShapeType.Freeform,
            self.wall_bot_int_mesh_type,
            AllplanReinf.MeshBendingDirection.LongitudinalBars,
        )

        shape = shape_builder.CreateShape(shape_props)

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        result = []
        if shape.IsValid():
            value_list = [(shape, 0)]
            MeshPlacementBuilder.create_mesh_placement_by_points(
                value_list,
                AllplanGeo.Point3D(0, 0, 0),
                AllplanGeo.Point3D(
                    -xAdjustment, self.length + self.cast_in_place_length, 0
                ),
                1,
                self.exterior_concrete_cover,
                self.exterior_concrete_cover,
                result,
            )

        reinforcement.extend(result)

        return reinforcement

    def create_meshes_int_4_bar(self, x2, y21, y22, xAdjustment):
        reinforcement = []
        # Interior
        concrete_cover_props = ConcreteCoverProperties.left_right_bottom(
            self.interior_concrete_cover,
            self.interior_concrete_cover,
            self.interior_concrete_cover,
        )

        bot_slab_mesh_data = AllplanReinf.ReinforcementShapeBuilder.GetMeshData(
            self.bot_slab_int_mesh_type
        )
        top_slab_mesh_data = AllplanReinf.ReinforcementShapeBuilder.GetMeshData(
            self.top_slab_int_mesh_type
        )
        walls_mesh_data = AllplanReinf.ReinforcementShapeBuilder.GetMeshData(
            self.wall_int_mesh_type
        )

        left_concrete_cover = (
            -concrete_cover_props.left
            - self.interior_lap_meshes
            - walls_mesh_data.DiameterCross
        )
        right_concrete_cover = (
            -concrete_cover_props.right
            - self.interior_lap_meshes
            - walls_mesh_data.DiameterCross
        )
        bottom_concrete_cover = (
            -concrete_cover_props.left
            - self.interior_lap_meshes
            - bot_slab_mesh_data.DiameterCross
        )
        top_concrete_cover = (
            -concrete_cover_props.right
            - self.interior_lap_meshes
            - top_slab_mesh_data.DiameterCross
        )
        # Top slab

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        model_angles = RotationAngles(-90, 0, 0)

        shape_builder.AddPoints(
            [
                (AllplanGeo.Point2D(-x2, 0), left_concrete_cover),
                (AllplanGeo.Point2D(x2, 0), -concrete_cover_props.bottom),
                (right_concrete_cover),
            ]
        )

        shape_props = ReinforcementShapeProperties(
            self.A100Size,
            self.bending_roller,
            self.steel_grade,
            self.concrete_grade,
            AllplanReinf.BendingShapeType.Freeform,
            self.top_slab_int_mesh_type,
            AllplanReinf.MeshBendingDirection.LongitudinalBars,
        )

        shape = shape_builder.CreateShape(shape_props)

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        result = []
        if shape.IsValid():
            value_list = [(shape, 0)]
            MeshPlacementBuilder.create_mesh_placement_by_points(
                value_list,
                AllplanGeo.Point3D(0, 0, y21),
                AllplanGeo.Point3D(
                    -xAdjustment, self.length + self.cast_in_place_length, y21
                ),
                1,
                self.exterior_concrete_cover,
                self.exterior_concrete_cover,
                result,
            )

        reinforcement.extend(result)

        # Bottom slab

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        model_angles = RotationAngles(-90, 0, 0)

        shape_builder.AddPoints(
            [
                (AllplanGeo.Point2D(-x2, 0), left_concrete_cover),
                (AllplanGeo.Point2D(x2, 0), concrete_cover_props.bottom),
                (right_concrete_cover),
            ]
        )

        shape_props = ReinforcementShapeProperties(
            self.A200Size,
            self.bending_roller,
            self.steel_grade,
            self.concrete_grade,
            AllplanReinf.BendingShapeType.Freeform,
            self.bot_slab_int_mesh_type,
            AllplanReinf.MeshBendingDirection.LongitudinalBars,
        )

        shape = shape_builder.CreateShape(shape_props)

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        result = []
        if shape.IsValid():
            value_list = [(shape, 0)]
            MeshPlacementBuilder.create_mesh_placement_by_points(
                value_list,
                AllplanGeo.Point3D(0, 0, -y22),
                AllplanGeo.Point3D(
                    -xAdjustment, self.length + self.cast_in_place_length, -y22
                ),
                1,
                self.exterior_concrete_cover,
                self.exterior_concrete_cover,
                result,
            )

        reinforcement.extend(result)

        # Left wall

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        model_angles = RotationAngles(-90, 0, 0)

        shape_builder.AddPoints(
            [
                (AllplanGeo.Point2D(-x2, -y22), bottom_concrete_cover),
                (AllplanGeo.Point2D(-x2, y21), concrete_cover_props.bottom),
                (top_concrete_cover),
            ]
        )

        shape_props = ReinforcementShapeProperties(
            self.B1Size,
            self.bending_roller,
            self.steel_grade,
            self.concrete_grade,
            AllplanReinf.BendingShapeType.Freeform,
            self.wall_int_mesh_type,
            AllplanReinf.MeshBendingDirection.LongitudinalBars,
        )

        shape = shape_builder.CreateShape(shape_props)

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        result = []
        if shape.IsValid():
            value_list = [(shape, 0)]
            MeshPlacementBuilder.create_mesh_placement_by_points(
                value_list,
                AllplanGeo.Point3D(0, 0, 0),
                AllplanGeo.Point3D(
                    -xAdjustment, self.length + self.cast_in_place_length, 0
                ),
                1,
                self.exterior_concrete_cover,
                self.exterior_concrete_cover,
                result,
            )

        reinforcement.extend(result)

        # Right wall

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        model_angles = RotationAngles(-90, 0, 0)

        shape_builder.AddPoints(
            [
                (AllplanGeo.Point2D(x2, -y22), bottom_concrete_cover),
                (AllplanGeo.Point2D(x2, y21), -concrete_cover_props.bottom),
                (top_concrete_cover),
            ]
        )

        shape_props = ReinforcementShapeProperties(
            self.B1Size,
            self.bending_roller,
            self.steel_grade,
            self.concrete_grade,
            AllplanReinf.BendingShapeType.Freeform,
            self.wall_int_mesh_type,
            AllplanReinf.MeshBendingDirection.LongitudinalBars,
        )

        shape = shape_builder.CreateShape(shape_props)

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        result = []
        if shape.IsValid():
            value_list = [(shape, 0)]
            MeshPlacementBuilder.create_mesh_placement_by_points(
                value_list,
                AllplanGeo.Point3D(0, 0, 0),
                AllplanGeo.Point3D(
                    -xAdjustment, self.length + self.cast_in_place_length, 0
                ),
                1,
                self.exterior_concrete_cover,
                self.exterior_concrete_cover,
                result,
            )

        reinforcement.extend(result)

        return reinforcement

    def create_reinf_bars(
        self, x1, y11, y12, skew_in_degrees, xAdjustment, LAdjustment
    ):
        """
        create reinforcements bars

        Args:
            x1: x value to wall end point
            y11: y value to top slab end point
            y12: y value to the bottom slab end point
            skew_in_degrees: skew in degrees
            xAdjustment: x adjustments in case of the skew
            LAdjustment: L adjustments in case of the skew

        Returns:
            list of reinforcement bars
        """
        reinforcement = []

        bell_depth = 0

        if self.bell_checked and self.skew == 0:
            bell_depth = self.joint_depth

            # ----------------- create additional arguments
        reinf_length = self.length + bell_depth + self.cast_in_place_length

        # ----------------- create the logitudinal bar with hooks
        reinf_com_prop = self.create_reinf_common_prop()

        concrete_cover_props = ConcreteCoverProperties.left_right_bottom(
            self.exterior_concrete_cover,
            self.exterior_concrete_cover,
            self.exterior_concrete_cover,
        )

        top_slab_concrete_cover_props = ConcreteCoverProperties.left_right_bottom(
            self.exterior_concrete_cover,
            self.exterior_concrete_cover,
            self.top_slab_exterior_concrete_cover,
        )

        length_service = AllplanReinf.HookLengthService(
            AllplanReinf.ReinforcementSettings.GetNorm(),
            self.concrete_grade,
            self.steel_grade,
            True,
        )

        hook_length = self.hook_length

        # INTERIOR
        x2 = x1 - self.wall
        y21 = y11 - self.top_slab
        y22 = y12 - self.bottom_slab

        left_concrete_cover = -self.interior_concrete_cover
        right_concrete_cover = -self.interior_concrete_cover
        bottom_concrete_cover = -self.interior_concrete_cover
        top_concrete_cover = -self.interior_concrete_cover

        left_concrete_cover_interior = -self.interior_concrete_cover
        right_concrete_cover_interior = -self.interior_concrete_cover
        bottom_concrete_cover_interior = -self.interior_concrete_cover
        top_concrete_cover_interior = -self.interior_concrete_cover
        if self.exterior_config_mode_rb_bar == 0:
            self.A1Size = self.A1SizeTwoExt
            self.A300Size = self.A1SizeTwoExt
            self.A400Size = self.A1SizeTwoExt
        if self.exterior_config_mode_rb_bar == 2:
            self.A1Size = self.B2SizeEightExt
        if self.interior_config_mode_rb_bar == 0:
            self.B1Size = max(self.A100SizeTwoInt, self.A200SizeTwoInt)
            self.A100Size = self.A100SizeTwoInt
            self.A200Size = self.A200SizeTwoInt

        # exterior
        reinf_A1 = self.__get_A1(
            x1,
            y11,
            y12,
            skew_in_degrees,
            xAdjustment,
            LAdjustment,
            hook_length,
            length_service,
            concrete_cover_props,
            reinf_com_prop,
            reinf_length,
            bell_depth,
            self.A1SizeEightExt,
            self.A1SpacingEightExt,
            self.lap_vertical_eightbar_a1,
            self.lap_horizontal_eightbar_a1,
            self.lap_horizontal_eightbar_a1,
        )
        reinf_A2 = self.__get_A2(
            x1,
            y11,
            y12,
            skew_in_degrees,
            xAdjustment,
            LAdjustment,
            hook_length,
            length_service,
            concrete_cover_props,
            reinf_com_prop,
            reinf_length,
            bell_depth,
            self.A2SizeEightExt,
            self.A2SpacingEightExt,
            self.lap_vertical_eightbar_a2,
            self.lap_horizontal_eightbar_a2,
            self.lap_horizontal_eightbar_a2,
        )
        reinf_B2 = self.__get_B2(
            x1,
            y11,
            y12,
            skew_in_degrees,
            xAdjustment,
            LAdjustment,
            hook_length,
            length_service,
            concrete_cover_props,
            reinf_com_prop,
            reinf_length,
            bell_depth,
            self.B2SizeEightExt,
            self.B2SpacingEightExt,
        )
        reinf_A1_A2_B2_A300_A400 = self.__get_A1_A2_B2_A300_A400(
            x1,
            y11,
            y12,
            skew_in_degrees,
            xAdjustment,
            LAdjustment,
            hook_length,
            length_service,
            concrete_cover_props,
            reinf_com_prop,
            reinf_length,
            bell_depth,
            self.A1SizeTwoExt,
            self.A1SpacingTwoExt,
            self.lap_twobar_ext,
        )
        reinf_A1A2B2_Left = self.__get_A1A2B2_Left(
            x1,
            y11,
            y12,
            skew_in_degrees,
            xAdjustment,
            LAdjustment,
            hook_length,
            length_service,
            concrete_cover_props,
            reinf_com_prop,
            reinf_length,
            bell_depth,
            self.A1Size,
            self.A1Spacing,
        )
        reinf_A1A2B2_Right = self.__get_A1A2B2_Right(
            x1,
            y11,
            y12,
            skew_in_degrees,
            xAdjustment,
            LAdjustment,
            hook_length,
            length_service,
            concrete_cover_props,
            reinf_com_prop,
            reinf_length,
            bell_depth,
            self.A1Size,
            self.A1Spacing,
        )
        reinf_A300 = self.__get_A300(
            x1,
            y11,
            y12,
            skew_in_degrees,
            xAdjustment,
            LAdjustment,
            hook_length,
            length_service,
            top_slab_concrete_cover_props,
            reinf_com_prop,
            reinf_length,
            bell_depth,
            self.A300Size,
            self.A300Spacing,
        )
        reinf_A400 = self.__get_A400(
            x1,
            y11,
            y12,
            skew_in_degrees,
            xAdjustment,
            LAdjustment,
            hook_length,
            length_service,
            concrete_cover_props,
            reinf_com_prop,
            reinf_length,
            bell_depth,
            self.A400Size,
            self.A400Spacing,
        )
        reinf_C1_ext = self.__get_C1_ext(
            x1,
            y11,
            y12,
            skew_in_degrees,
            xAdjustment,
            LAdjustment,
            hook_length,
            length_service,
            concrete_cover_props,
            reinf_com_prop,
            reinf_length,
            bell_depth,
            self.C1Size,
            self.C1Spacing,
        )
        # interior
        concrete_cover_props = ConcreteCoverProperties.left_right_bottom(
            self.interior_concrete_cover,
            self.interior_concrete_cover,
            self.interior_concrete_cover,
        )
        reinf_A100 = self.__get_A100(
            x2,
            y21,
            y22,
            skew_in_degrees,
            xAdjustment,
            LAdjustment,
            hook_length,
            length_service,
            left_concrete_cover_interior,
            right_concrete_cover_interior,
            bottom_concrete_cover_interior,
            top_concrete_cover_interior,
            concrete_cover_props,
            reinf_com_prop,
            reinf_length,
            bell_depth,
            self.A100Size,
            self.A100Spacing,
        )
        reinf_A200 = self.__get_A200(
            x2,
            y21,
            y22,
            skew_in_degrees,
            xAdjustment,
            LAdjustment,
            hook_length,
            length_service,
            left_concrete_cover_interior,
            right_concrete_cover_interior,
            bottom_concrete_cover_interior,
            top_concrete_cover_interior,
            concrete_cover_props,
            reinf_com_prop,
            reinf_length,
            bell_depth,
            self.A200Size,
            self.A200Spacing,
        )
        reinf_A100_B1 = self.__get_A100_B1(
            x2,
            y21,
            y22,
            skew_in_degrees,
            xAdjustment,
            LAdjustment,
            hook_length,
            length_service,
            left_concrete_cover,
            right_concrete_cover,
            bottom_concrete_cover,
            top_concrete_cover,
            concrete_cover_props,
            reinf_com_prop,
            reinf_length,
            bell_depth,
            self.A100SizeTwoInt,
            self.A100SpacingTwoInt,
            self.lap_twobar_int,
        )
        reinf_A200_B1 = self.__get_A200_B1(
            x2,
            y21,
            y22,
            skew_in_degrees,
            xAdjustment,
            LAdjustment,
            hook_length,
            length_service,
            left_concrete_cover,
            right_concrete_cover,
            bottom_concrete_cover,
            top_concrete_cover,
            concrete_cover_props,
            reinf_com_prop,
            reinf_length,
            bell_depth,
            self.A200SizeTwoInt,
            self.A200SpacingTwoInt,
            self.lap_twobar_int,
        )
        reinf_B1 = self.__get_B1(
            x2,
            y21,
            y22,
            skew_in_degrees,
            xAdjustment,
            LAdjustment,
            hook_length,
            length_service,
            left_concrete_cover_interior,
            right_concrete_cover_interior,
            bottom_concrete_cover_interior,
            top_concrete_cover_interior,
            concrete_cover_props,
            reinf_com_prop,
            reinf_length,
            bell_depth,
            self.B1Size,
            self.B1Spacing,
        )
        reinf_C100 = self.__get_C100(
            x2,
            y21,
            y22,
            skew_in_degrees,
            xAdjustment,
            LAdjustment,
            hook_length,
            length_service,
            left_concrete_cover_interior,
            right_concrete_cover_interior,
            bottom_concrete_cover_interior,
            top_concrete_cover_interior,
            concrete_cover_props,
            reinf_com_prop,
            reinf_length,
            bell_depth,
            self.C100Size,
            self.C100Spacing,
        )
        reinf_C200 = self.__get_C200(
            x2,
            y21,
            y22,
            skew_in_degrees,
            xAdjustment,
            LAdjustment,
            hook_length,
            length_service,
            left_concrete_cover_interior,
            right_concrete_cover_interior,
            bottom_concrete_cover_interior,
            top_concrete_cover_interior,
            concrete_cover_props,
            reinf_com_prop,
            reinf_length,
            bell_depth,
            self.C200Size,
            self.C200Spacing,
        )
        reinf_C1_int = self.__get_C1_int(
            x2,
            y21,
            y22,
            skew_in_degrees,
            xAdjustment,
            LAdjustment,
            hook_length,
            length_service,
            left_concrete_cover_interior,
            right_concrete_cover_interior,
            bottom_concrete_cover_interior,
            top_concrete_cover_interior,
            concrete_cover_props,
            reinf_com_prop,
            reinf_length,
            bell_depth,
            self.C1Size,
            self.C1Spacing,
        )

        # exterior 2-bar
        if self.exterior_config_mode_rb_bar == 0:
            reinforcement.extend(reinf_A1_A2_B2_A300_A400)
            reinforcement.extend(reinf_C1_ext)

            self.reinf_A1_A2_B2_A300_A400_pos = reinf_A1_A2_B2_A300_A400[
                0
            ].GetPositionNumber()
            self.reinf_C1_ext_pos = reinf_C1_ext[0].GetPositionNumber()
        # exterior 4-bar
        elif self.exterior_config_mode_rb_bar == 1:
            reinforcement.extend(reinf_A300)
            reinforcement.extend(reinf_A400)
            reinforcement.extend(reinf_A1A2B2_Left)
            reinforcement.extend(reinf_A1A2B2_Right)
            reinforcement.extend(reinf_C1_ext)

            self.reinf_A300_pos = reinf_A300[0].GetPositionNumber()
            self.reinf_A400_pos = reinf_A400[0].GetPositionNumber()
            self.reinf_A1_A2_B2_pos = reinf_A1A2B2_Left[0].GetPositionNumber()
            self.reinf_C1_ext_pos = reinf_C1_ext[0].GetPositionNumber()
        # exterior 8-bar
        elif self.exterior_config_mode_rb_bar == 2:
            reinforcement.extend(reinf_A1)
            reinforcement.extend(reinf_A2)
            reinforcement.extend(reinf_B2)
            reinforcement.extend(reinf_A300)
            reinforcement.extend(reinf_A400)
            reinforcement.extend(reinf_C1_ext)

            self.reinf_A1_pos = reinf_A1[0].GetPositionNumber()
            self.reinf_A2_pos = reinf_A2[0].GetPositionNumber()
            self.reinf_B2_pos = reinf_B2[0].GetPositionNumber()
            self.reinf_A300_pos = reinf_A300[0].GetPositionNumber()
            self.reinf_A400_pos = reinf_A400[0].GetPositionNumber()
            self.reinf_C1_ext_pos = reinf_C1_ext[0].GetPositionNumber()
        # interior 2-bar
        if self.interior_config_mode_rb_bar == 0:
            reinforcement.extend(reinf_A100_B1)
            reinforcement.extend(reinf_A200_B1)
            reinforcement.extend(reinf_C100)
            reinforcement.extend(reinf_C200)
            reinforcement.extend(reinf_C1_int)

            self.reinf_A100_B1_pos = reinf_A100_B1[0].GetPositionNumber()
            self.reinf_A200_B1_pos = reinf_A200_B1[0].GetPositionNumber()
            self.reinf_C100_pos = reinf_C100[0].GetPositionNumber()
            self.reinf_C200_pos = reinf_C200[0].GetPositionNumber()
            self.reinf_C1_pos = reinf_C1_int[0].GetPositionNumber()
        # interior 4-bar
        elif self.interior_config_mode_rb_bar == 1:
            reinforcement.extend(reinf_A100)
            reinforcement.extend(reinf_A200)
            reinforcement.extend(reinf_B1)
            reinforcement.extend(reinf_C1_int)
            reinforcement.extend(reinf_C100)
            reinforcement.extend(reinf_C200)

            self.reinf_A100_pos = reinf_A100[0].GetPositionNumber()
            self.reinf_A200_pos = reinf_A200[0].GetPositionNumber()
            self.reinf_B1_pos = reinf_B1[0].GetPositionNumber()
            self.reinf_C1_pos = reinf_C1_int[0].GetPositionNumber()
            self.reinf_C100_pos = reinf_C100[0].GetPositionNumber()
            self.reinf_C200_pos = reinf_C200[0].GetPositionNumber()
        return reinforcement

    def create_bell(self):
        """
        Create Bell geomerty
        """
        geometry = None

        com_prop = AllplanBaseElements.CommonProperties()
        com_prop.GetGlobalProperties()

        width = self.wall - self.joint_slope - self.joint_width
        slope = self.joint_slope
        length = self.joint_depth

        xAdjustment1 = math.tan(self.skew) * self.length
        # xAdjustment2 = math.tan(self.skew) * self.bell_depth

        x1 = self.span / 2.0 + self.wall
        x2 = self.span / 2.0 + width
        x3 = x2 + slope

        y11 = self.height / 2.0 + self.top_slab
        y12 = self.height / 2.0 + self.bottom_slab
        y2 = self.height / 2.0 + width
        y3 = y2 + slope

        outer1 = AllplanGeo.Polyline3D()
        outer1 += AllplanGeo.Point3D(-x1, 0.0, -y12)
        outer1 += AllplanGeo.Point3D(-x1, 0.0, y11)
        outer1 += AllplanGeo.Point3D(x1, 0.0, y11)
        outer1 += AllplanGeo.Point3D(x1, 0.0, -y12)
        outer1 += outer1.GetStartPoint()

        outer2 = AllplanGeo.Polyline3D(outer1)

        count = outer2.Count()
        for index in range(0, count):
            point = outer2[index]
            # point.X = point.X - xAdjustment2
            point.Y = length
            outer2[index] = point

        outerprofiles = [outer1, outer2]

        inner1 = AllplanGeo.Polyline3D()
        inner1 += AllplanGeo.Point3D(-x2, 0.0, -y2)
        inner1 += AllplanGeo.Point3D(-x2, 0.0, y2)
        inner1 += AllplanGeo.Point3D(x2, 0.0, y2)
        inner1 += AllplanGeo.Point3D(x2, 0.0, -y2)
        inner1 += inner1.GetStartPoint()

        inner2 = AllplanGeo.Polyline3D()
        inner2 += AllplanGeo.Point3D(-x3, length, -y3)
        inner2 += AllplanGeo.Point3D(-x3, length, y3)
        inner2 += AllplanGeo.Point3D(x3, length, y3)
        inner2 += AllplanGeo.Point3D(x3, length, -y3)
        inner2 += inner2.GetStartPoint()

        innerprofiles = [inner1, inner2]

        err, brep = AllplanGeo.CreateLoftedBRep3D(
            outerprofiles, innerprofiles, True, True, False, False
        )
        if not err and brep.IsValid:
            translation = AllplanGeo.Vector3D(-xAdjustment1, self.length, 0)
            matrix = AllplanGeo.Matrix3D()
            matrix.Translate(translation)
            translatedBRep = AllplanGeo.Transform(brep, matrix)
            return translatedBRep
            # geometry = AllplanBasisElements.ModelElement3D(com_prop, translatedBRep)

        return geometry

    def create_spigot(self):
        """
        Create the Spigot geomerty
        """
        geometry = None

        width = self.wall - self.joint_slope
        slope = self.joint_slope
        length = self.joint_depth

        # xAdjustment1 = math.tan(self.skew) * length

        com_prop = AllplanBaseElements.CommonProperties()
        com_prop.GetGlobalProperties()

        # outer
        x1 = self.span / 2.0 + self.wall - self.joint_width
        x2 = x1 - slope
        # inner
        x3 = self.span / 2.0
        x4 = x3 - self.haunch

        # outer top slab
        y11 = self.height / 2.0 + width - self.joint_width / 2.0
        y21 = y11 - slope
        # outer bottom slab
        y12 = self.height / 2.0 + width - self.joint_width / 2.0
        y22 = y12 - slope
        # inner
        y3 = self.height / 2.0
        y4 = y3 - self.haunch

        outer1 = AllplanGeo.Polyline3D()
        outer1 += AllplanGeo.Point3D(-x1, 0.0, -y12)
        outer1 += AllplanGeo.Point3D(-x1, 0.0, y11)
        outer1 += AllplanGeo.Point3D(x1, 0.0, y11)
        outer1 += AllplanGeo.Point3D(x1, 0.0, -y12)
        outer1 += outer1.GetStartPoint()

        outer2 = AllplanGeo.Polyline3D()
        outer2 += AllplanGeo.Point3D(-x2, -length, -y22)
        outer2 += AllplanGeo.Point3D(-x2, -length, y21)
        outer2 += AllplanGeo.Point3D(x2, -length, y21)
        outer2 += AllplanGeo.Point3D(x2, -length, -y22)
        outer2 += outer2.GetStartPoint()

        outerprofiles = [outer1, outer2]

        inner1 = AllplanGeo.Polyline3D()
        inner1 += AllplanGeo.Point3D(-x3, 0.0, -y4)
        inner1 += AllplanGeo.Point3D(-x3, 0.0, y4)
        inner1 += AllplanGeo.Point3D(-x4, 0.0, y3)
        inner1 += AllplanGeo.Point3D(x4, 0.0, y3)
        inner1 += AllplanGeo.Point3D(x3, 0.0, y4)
        inner1 += AllplanGeo.Point3D(x3, 0.0, -y4)
        inner1 += AllplanGeo.Point3D(x4, 0.0, -y3)
        inner1 += AllplanGeo.Point3D(-x4, 0.0, -y3)
        inner1 += inner1.GetStartPoint()

        inner2 = AllplanGeo.Polyline3D(inner1)

        count = inner2.Count()
        for index in range(0, count):
            point = inner2[index]
            # point.X = point.X + xAdjustment2
            point.Y = -length
            inner2[index] = point

        innerprofiles = [inner1, inner2]

        err, brep = AllplanGeo.CreateLoftedBRep3D(
            outerprofiles, innerprofiles, True, True, False, False
        )
        if not err and brep.IsValid:
            return brep
            # geometry = AllplanBasisElements.ModelElement3D(com_prop, brep)

        return geometry

    def create_headwall(self):
        """
        Create the Headwall geomerty
        """
        geometry = None

        width = self.span / 2.0 + self.wall
        height = self.headwall_height
        length = self.headwall_width
        offset_z = self.height / 2.0 + self.top_slab

        xAdjustment1 = math.tan(self.skew) * length
        # ----------------- create the polygon
        base_pol = AllplanGeo.Polygon3D()
        base_pol += AllplanGeo.Point3D(-width, 0, offset_z)
        base_pol += AllplanGeo.Point3D(width, 0, offset_z)
        base_pol += AllplanGeo.Point3D(width, 0, offset_z + height)
        base_pol += AllplanGeo.Point3D(-width, 0, offset_z + height)
        base_pol += AllplanGeo.Point3D(-width, 0, offset_z)

        if not GeometryValidate.is_valid(base_pol):
            return
        # ----------------- create the path
        path = AllplanGeo.Polyline3D()
        path += AllplanGeo.Point3D(0, 0, 0)
        path += AllplanGeo.Point3D(-xAdjustment1, length, 0)
        # ----------------- create the polyhedron
        err, polyhedron = AllplanGeo.CreatePolyhedron(base_pol, path)

        if GeometryValidate.polyhedron(err):
            err, brep = AllplanGeo.CreateBRep3D(polyhedron)
            return brep

        return geometry

    def create_sections_and_views(self):
        """
        Create the associative views
        """

        dim_points_z = AllplanGeo.Point3DList()

        dim_points_z.append(AllplanGeo.Point3D(-self.span / 2, 0, self.bottom_slab))
        dim_points_z.append(
            AllplanGeo.Point3D(-self.span / 2, 0, self.height + self.bottom_slab)
        )

        elevation_points_z = AllplanGeo.Point3DList()

        elevation_points_z.append(AllplanGeo.Point3D())
        elevation_points_z.append(AllplanGeo.Point3D())
        elevation_points_z.append(AllplanGeo.Point3D(0, 0, self.height))

        text_prop = AllplanBasisElements.TextProperties()

        elevation_prop = AllplanBasisElements.DimensionProperties(
            self.document, AllplanBasisElements.Dimensioning.eElevation
        )

        elevation_prop.ElevationBaseOffset = 5000

        # ----------------- label properties

        label_prop = AllplanReinf.ReinforcementLabelProperties()

        label_prop.ShowBarDiameter = True
        label_prop.ShowBarCount = True
        label_prop.ShowBarDistance = True

        # ----------------- initialize the section and view properties

        view_props = AllplanBasisElements.SectionGeneralProperties(True)

        view_format_props = view_props.FormatProperties
        view_filter_props = view_props.FilterProperties
        view_label_props = view_props.LabelingProperties

        # ----------------- section format properties

        view_format_props.IsEliminationOn = True
        view_format_props.EliminationAngle = 22

        # ----------------- labeling properties

        view_label_props.HeadingOn = False

        # ----------------- section drawing files properties

        view_draw_files_props = AllplanBasisElements.SectionDrawingFilesProperties()

        drawing_file_number = AllplanUtility.VecIntList()
        drawing_file_number.append(
            AllplanBaseElements.DrawingFileService.GetActiveFileNumber()
        )

        view_draw_files_props.DrawingNumbers = drawing_file_number

        # ----------------- section filter properties

        view_filter_props.DrawingFilesProperties = view_draw_files_props

        # ----------------- general section properties

        view_props = AllplanBasisElements.SectionGeneralProperties(False)

        view_props.Status = AllplanBasisElements.SectionGeneralProperties.State.Hidden
        view_props.ShowSectionBody = True
        view_props.FormatProperties = view_format_props
        view_props.FilterProperties = view_filter_props
        view_props.LabelingProperties = view_label_props

        # ----------------- Create coords
        # Height coords
        height_coords = AllplanGeo.Point3DList()
        height_coords.append(AllplanGeo.Point3D(0, 0, self.bottom_slab))
        height_coords.append(AllplanGeo.Point3D(0, 0, self.height + self.bottom_slab))
        # Height concrete coords
        height_concrete_coords = AllplanGeo.Point3DList()
        height_concrete_coords.append(AllplanGeo.Point3D(0, 0, 0))
        height_concrete_coords.append(
            AllplanGeo.Point3D(0, 0, self.height + self.bottom_slab + self.top_slab)
        )
        # Span coords
        span_coords = AllplanGeo.Point3DList()
        span_coords.append(AllplanGeo.Point3D(-self.span / 2, 0, 0))
        span_coords.append(AllplanGeo.Point3D(self.span - self.span / 2, 0, 0))
        # Span + concrete coords
        span_concrete_coords = AllplanGeo.Point3DList()
        span_concrete_coords.append(
            AllplanGeo.Point3D(-self.span / 2.0 - self.wall, 0, 0)
        )
        span_concrete_coords.append(
            AllplanGeo.Point3D(self.span / 2.0 + self.wall, 0, 0)
        )
        # Length coords
        length_coords = AllplanGeo.Point3DList()
        length_coords.append(AllplanGeo.Point3D(0, 0, 0))
        length_coords.append(AllplanGeo.Point3D(0, self.length, 0))
        # Wall thickness coords
        wall_coords = AllplanGeo.Point3DList()
        wall_coords.append(AllplanGeo.Point3D(-self.span / 2 - self.wall, 0, 0))
        wall_coords.append(AllplanGeo.Point3D(-self.span / 2, 0, 0))

        # Wall thickness coords
        wall_coords2 = AllplanGeo.Point3DList()
        wall_coords2.append(AllplanGeo.Point3D(self.span / 2, 0, 0))
        wall_coords2.append(AllplanGeo.Point3D(self.span / 2 + self.wall, 0, 0))

        # Top slab coords
        top_slab_coords = AllplanGeo.Point3DList()
        top_slab_coords.append(AllplanGeo.Point3D(0, 0, self.bottom_slab + self.height))
        top_slab_coords.append(
            AllplanGeo.Point3D(0, 0, self.bottom_slab + self.height + self.top_slab)
        )

        # Bot slab coords
        bot_slab_coords = AllplanGeo.Point3DList()
        bot_slab_coords.append(AllplanGeo.Point3D(0, 0, 0))
        bot_slab_coords.append(AllplanGeo.Point3D(0, 0, self.bottom_slab))

        # Horizontal haunch coords
        hor_haunch_coords = AllplanGeo.Point3DList()
        hor_haunch_coords.append(
            AllplanGeo.Point3D(self.span / 2.0 - self.haunch, 0, 0)
        )
        hor_haunch_coords.append(AllplanGeo.Point3D(self.span / 2.0, 0, 0))
        # Vertical haunch coords
        ver_haunch_coords = AllplanGeo.Point3DList()
        ver_haunch_coords.append(
            AllplanGeo.Point3D(0, 0, self.bottom_slab + self.height - self.haunch)
        )
        ver_haunch_coords.append(
            AllplanGeo.Point3D(0, 0, self.bottom_slab + self.height)
        )
        # 2-bar exterior lap coords
        two_bar_ext_coords = AllplanGeo.Point3DList()
        two_bar_ext_coords.append(AllplanGeo.Point3D(-self.lap_twobar_ext / 2.0, 0, 0))
        two_bar_ext_coords.append(AllplanGeo.Point3D(self.lap_twobar_ext / 2.0, 0, 0))
        # 2-bar interior lap coords
        two_bar_int_coords = AllplanGeo.Point3DList()
        two_bar_int_coords.append(
            AllplanGeo.Point3D(
                0, 0, self.bottom_slab + self.height / 2.0 - self.lap_twobar_int / 2.0
            )
        )
        two_bar_int_coords.append(
            AllplanGeo.Point3D(
                0, 0, self.bottom_slab + self.height / 2.0 + self.lap_twobar_int / 2.0
            )
        )
        # ----------------- view elements list
        surface_shift = 200

        view_ele_list = []
        view_ele_list.append(
            self.__create_front_view(
                height_coords,
                height_concrete_coords,
                span_coords,
                span_concrete_coords,
                wall_coords,
                top_slab_coords,
                bot_slab_coords,
                two_bar_ext_coords,
                two_bar_int_coords,
                wall_coords2,
                hor_haunch_coords,
                ver_haunch_coords,
                surface_shift,
                dim_points_z,
                elevation_points_z,
                text_prop,
                elevation_prop,
                label_prop,
                view_props,
            )
        )
        return view_ele_list

    def create_all_views(self, polyhedron, reinf_ele_list, com_prop):
        geometry = []
        main_geometry = AllplanBasisElements.ModelElement3D(com_prop, polyhedron)
        geometry.append(main_geometry)
        geometry.extend(reinf_ele_list)
        return geometry

    def __get_A1A2B2_Left(
        self,
        x1,
        y11,
        y12,
        skew_in_degrees,
        xAdjustment,
        LAdjustment,
        hook_length,
        length_service,
        concrete_cover_props,
        reinf_com_prop,
        reinf_length,
        bell_depth,
        a1_a2_b2_left_size,
        a1_a2_b2_left_spacing,
    ):
        pos_num = self.get_position_number()
        reinf_A1 = []
        model_angles = RotationAngles(90, 0, 0)
        # a1_a2_b2_left_size, a1_a2_b2_left_spacing
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        shape_builder.AddPoints(
            [
                (AllplanGeo.Point2D(-x1, y11), self.top_slab_exterior_concrete_cover),
                (AllplanGeo.Point2D(-x1, -y12), concrete_cover_props.bottom),
                (concrete_cover_props.right),
            ]
        )

        shape_builder.SetHookStart(hook_length, 90, AllplanReinf.HookType.eAnchorage)
        shape_builder.SetHookEnd(hook_length, 90, AllplanReinf.HookType.eAnchorage)

        shape_props = ReinforcementShapeProperties.rebar(
            a1_a2_b2_left_size,
            self.bending_roller,
            self.steel_grade,
            self.concrete_grade,
            AllplanReinf.BendingShapeType.LongitudinalBar,
        )

        shape = shape_builder.CreateShape(shape_props)

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        # additional co_co at the end of placement
        add_end_co_co = self.A1Size / 2.0 + max(self.A400Size, self.A300Size) / 2.0

        if shape.IsValid():
            reinf_A1.append(
                LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                    pos_num,
                    shape,
                    AllplanGeo.Point3D(0, 0, 0),
                    AllplanGeo.Point3D(-xAdjustment, reinf_length, 0),
                    self.exterior_concrete_cover,
                    self.exterior_concrete_cover + add_end_co_co,
                    a1_a2_b2_left_spacing,
                )
            )
        return reinf_A1

    def __get_A1A2B2_Right(
        self,
        x1,
        y11,
        y12,
        skew_in_degrees,
        xAdjustment,
        LAdjustment,
        hook_length,
        length_service,
        concrete_cover_props,
        reinf_com_prop,
        reinf_length,
        bell_depth,
        a1_a2_b2_right_size,
        a1_a2_b2_right_spacing,
    ):
        pos_num = self.get_position_number()
        reinf_A2 = []
        # a1_a2_b2_right_size, a1_a2_b2_right_spacing
        model_angles = RotationAngles(90, 0, 0)

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        shape_builder.AddPoints(
            [
                (AllplanGeo.Point2D(x1, y11), self.top_slab_exterior_concrete_cover),
                (AllplanGeo.Point2D(x1, -y12), -concrete_cover_props.bottom),
                (concrete_cover_props.right),
            ]
        )

        shape_builder.SetHookStart(hook_length, -90, AllplanReinf.HookType.eAnchorage)
        shape_builder.SetHookEnd(hook_length, -90, AllplanReinf.HookType.eAnchorage)

        shape_props = ReinforcementShapeProperties.rebar(
            a1_a2_b2_right_size,
            self.bending_roller,
            self.steel_grade,
            self.concrete_grade,
            AllplanReinf.BendingShapeType.LongitudinalBar,
        )

        shape = shape_builder.CreateShape(shape_props)

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        # additional co_co at the end of placement
        add_end_co_co = self.A1Size / 2.0 + max(self.A400Size, self.A300Size) / 2.0

        if shape.IsValid():
            reinf_A2.append(
                LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                    pos_num,
                    shape,
                    AllplanGeo.Point3D(0, 0, 0),
                    AllplanGeo.Point3D(-xAdjustment, reinf_length, 0),
                    self.exterior_concrete_cover,
                    self.exterior_concrete_cover + add_end_co_co,
                    a1_a2_b2_right_spacing,
                )
            )
        return reinf_A2

    def __get_A100(
        self,
        x2,
        y21,
        y22,
        skew_in_degrees,
        xAdjustment,
        LAdjustment,
        hook_length,
        length_service,
        left_concrete_cover,
        right_concrete_cover,
        bottom_concrete_cover,
        top_concrete_cover,
        concrete_cover_props,
        reinf_com_prop,
        reinf_length,
        bell_depth,
        a100_size,
        a100_spacing,
    ):
        pos_num = self.get_position_number()
        reinf_A100 = []
        model_angles = RotationAngles(-90, 0, 0)
        # a100_size, a100_spacing
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        shape_builder.AddPoints(
            [
                (AllplanGeo.Point2D(-x2, 0), left_concrete_cover - self.interior_lap),
                (AllplanGeo.Point2D(x2, 0), bottom_concrete_cover),
                right_concrete_cover - self.interior_lap,
            ]
        )

        shape_props = ReinforcementShapeProperties.rebar(
            a100_size,
            self.bending_roller,
            self.steel_grade,
            self.concrete_grade,
            AllplanReinf.BendingShapeType.LongitudinalBar,
        )

        shape = shape_builder.CreateShape(shape_props)

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        # additional co_co at the end of placement
        add_end_co_co = max(self.A200Size, self.A100Size) / 2.0 + self.B1Size / 2.0

        if shape.IsValid():
            placement = LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                pos_num,
                shape,
                AllplanGeo.Point3D(0, 0, y21),
                AllplanGeo.Point3D(
                    -xAdjustment, self.length + self.cast_in_place_length, y21
                ),
                self.exterior_concrete_cover,
                self.exterior_concrete_cover + add_end_co_co,
                a100_spacing,
            )
            placement.Move(
                AllplanGeo.Vector3D(0, self.A100Size / 2.0 + self.B1Size / 2.0, 0)
            )
            reinf_A100.append(placement)
        return reinf_A100

    def __get_A200(
        self,
        x2,
        y21,
        y22,
        skew_in_degrees,
        xAdjustment,
        LAdjustment,
        hook_length,
        length_service,
        left_concrete_cover,
        right_concrete_cover,
        bottom_concrete_cover,
        top_concrete_cover,
        concrete_cover_props,
        reinf_com_prop,
        reinf_length,
        bell_depth,
        a200_size,
        a200_spacing,
    ):
        pos_num = self.get_position_number()
        reinf_A200 = []
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()
        # a200_size, a200_spacing
        model_angles = RotationAngles(90, 0, 0)

        shape_builder.AddPoints(
            [
                (AllplanGeo.Point2D(-x2, 0), left_concrete_cover - self.interior_lap),
                (AllplanGeo.Point2D(x2, 0), bottom_concrete_cover),
                right_concrete_cover - self.interior_lap,
            ]
        )

        shape_props = ReinforcementShapeProperties.rebar(
            a200_size,
            self.bending_roller,
            self.steel_grade,
            self.concrete_grade,
            AllplanReinf.BendingShapeType.LongitudinalBar,
        )

        shape = shape_builder.CreateShape(shape_props)

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        # additional co_co at the end of placement
        add_end_co_co = max(self.A200Size, self.A100Size) / 2.0 + self.B1Size / 2.0

        if shape.IsValid():
            placement = LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                pos_num,
                shape,
                AllplanGeo.Point3D(0, 0, -y22),
                AllplanGeo.Point3D(
                    -xAdjustment, self.length + self.cast_in_place_length, -y22
                ),
                self.exterior_concrete_cover,
                self.exterior_concrete_cover + add_end_co_co,
                a200_spacing,
            )
            placement.Move(
                AllplanGeo.Vector3D(0, self.A200Size / 2.0 + self.B1Size / 2.0, 0)
            )
            reinf_A200.append(placement)
        return reinf_A200

    def __get_A300(
        self,
        x1,
        y11,
        y12,
        skew_in_degrees,
        xAdjustment,
        LAdjustment,
        hook_length,
        length_service,
        concrete_cover_props,
        reinf_com_prop,
        reinf_length,
        bell_depth,
        a300_size,
        a300_spacing,
    ):
        pos_num = self.get_position_number()
        reinf_A300 = []
        model_angles = RotationAngles(-90, 0, 0)
        concrete_cover_props = ConcreteCoverProperties.left_right_bottom(
            concrete_cover_props.left,
            concrete_cover_props.right,
            self.top_slab_exterior_concrete_cover,
        )
        # a300_size, a300_spacing
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        shape_builder.AddPoints(
            [
                (AllplanGeo.Point2D(-x1, 0), concrete_cover_props.left),
                (AllplanGeo.Point2D(x1, 0), concrete_cover_props.bottom),
                (concrete_cover_props.right),
            ]
        )

        shape_props = ReinforcementShapeProperties.rebar(
            a300_size,
            self.bending_roller,
            self.steel_grade,
            self.concrete_grade,
            AllplanReinf.BendingShapeType.LongitudinalBar,
        )

        # additional co_co at the end of placement
        add_end_co_co = max(self.A300Size, self.A400Size) / 2.0 + self.A1Size / 2.0
        add_offset_vector = AllplanGeo.Vector3D(
            0, self.A300Size / 2.0 + self.A1Size / 2.0, 0
        )
        if self.exterior_config_mode_rb or self.exterior_config_mode_rb_bar == 2:
            add_end_co_co = (
                max(self.A300Size, self.A400Size) / 2.0
                + max(self.A1SizeEightExt, self.A2SizeEightExt) / 2.0
                + self.B2SizeEightExt / 2.0
            )
            add_offset_vector = AllplanGeo.Vector3D(
                0,
                self.A300Size + self.A1SizeEightExt / 2.0 + self.B2SizeEightExt / 2.0,
                0,
            )

        shape = shape_builder.CreateShape(shape_props)
        if shape.IsValid() is True:
            shape.Rotate(model_angles)
        if shape.IsValid():
            placement = LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                pos_num,
                shape,
                AllplanGeo.Point3D(0, 0, y11),
                AllplanGeo.Point3D(-xAdjustment, reinf_length, y11),
                self.exterior_concrete_cover,
                self.exterior_concrete_cover + add_end_co_co,
                a300_spacing,
            )
            placement.Move(add_offset_vector)
            reinf_A300.append(placement)
        return reinf_A300

    def __get_A400(
        self,
        x1,
        y11,
        y12,
        skew_in_degrees,
        xAdjustment,
        LAdjustment,
        hook_length,
        length_service,
        concrete_cover_props,
        reinf_com_prop,
        reinf_length,
        bell_depth,
        a400_size,
        a400_spacing,
    ):
        pos_num = self.get_position_number()
        reinf_A400 = []
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()
        # a400_size, a400_spacing
        model_angles = RotationAngles(90, 0, 0)

        shape_builder.AddPoints(
            [
                (AllplanGeo.Point2D(-x1, 0), concrete_cover_props.left),
                (AllplanGeo.Point2D(x1, 0), concrete_cover_props.bottom),
                (concrete_cover_props.right),
            ]
        )

        shape_props = ReinforcementShapeProperties.rebar(
            a400_size,
            self.bending_roller,
            self.steel_grade,
            self.concrete_grade,
            AllplanReinf.BendingShapeType.LongitudinalBar,
        )

        shape = shape_builder.CreateShape(shape_props)

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        # additional co_co at the end of placement
        add_end_co_co = max(self.A300Size, self.A400Size) / 2.0 + self.A1Size / 2.0
        add_offset_vector = AllplanGeo.Vector3D(
            0, self.A400Size / 2.0 + self.A1Size / 2.0, 0
        )
        if self.exterior_config_mode_rb or self.exterior_config_mode_rb_bar == 2:
            add_end_co_co = (
                max(self.A300Size, self.A400Size) / 2.0
                + max(self.A1SizeEightExt, self.A2SizeEightExt) / 2.0
                + self.B2SizeEightExt / 2.0
            )
            add_offset_vector = AllplanGeo.Vector3D(
                0,
                self.A400Size + self.A2SizeEightExt / 2.0 + self.B2SizeEightExt / 2.0,
                0,
            )

        if shape.IsValid():
            placement = LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                pos_num,
                shape,
                AllplanGeo.Point3D(0, 0, -y12),
                AllplanGeo.Point3D(-xAdjustment, reinf_length, -y12),
                self.exterior_concrete_cover,
                self.exterior_concrete_cover + add_end_co_co,
                a400_spacing,
            )
            placement.Move(add_offset_vector)
            reinf_A400.append(placement)
        return reinf_A400

    def __get_B1(
        self,
        x2,
        y21,
        y22,
        skew_in_degrees,
        xAdjustment,
        LAdjustment,
        hook_length,
        length_service,
        left_concrete_cover,
        right_concrete_cover,
        bottom_concrete_cover,
        top_concrete_cover,
        concrete_cover_props,
        reinf_com_prop,
        reinf_length,
        bell_depth,
        b1_size,
        b1_spacing,
    ):
        pos_num = self.get_position_number()
        reinf_B1 = []
        model_angles = RotationAngles(90, 0, 0)
        # b1_size, b1_spacing
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        shape_builder.AddPoints(
            [
                (AllplanGeo.Point2D(-x2, y21), left_concrete_cover - self.interior_lap),
                (AllplanGeo.Point2D(-x2, -y22), bottom_concrete_cover),
                right_concrete_cover - self.interior_lap,
            ]
        )

        shape_props = ReinforcementShapeProperties.rebar(
            b1_size,
            self.bending_roller,
            self.steel_grade,
            self.concrete_grade,
            AllplanReinf.BendingShapeType.LongitudinalBar,
        )

        shape = shape_builder.CreateShape(shape_props)

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        # additional co_co at the end of placement
        add_end_co_co = max(self.A200Size, self.A100Size) / 2.0 + self.B1Size / 2.0

        if shape.IsValid():
            placement = LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                pos_num,
                shape,
                AllplanGeo.Point3D(0, 0, 0),
                AllplanGeo.Point3D(
                    -xAdjustment, self.length + self.cast_in_place_length, 0
                ),
                self.exterior_concrete_cover,
                self.exterior_concrete_cover + add_end_co_co,
                b1_spacing,
            )
            reinf_B1.append(placement)

        model_angles = RotationAngles(90, 0, 0)

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        shape_builder.AddPoints(
            [
                (AllplanGeo.Point2D(x2, y21), left_concrete_cover - self.interior_lap),
                (AllplanGeo.Point2D(x2, -y22), -bottom_concrete_cover),
                right_concrete_cover - self.interior_lap,
            ]
        )

        shape_props = ReinforcementShapeProperties.rebar(
            self.B1Size,
            self.bending_roller,
            self.steel_grade,
            self.concrete_grade,
            AllplanReinf.BendingShapeType.LongitudinalBar,
        )

        shape = shape_builder.CreateShape(shape_props)

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        # additional co_co at the end of placement
        add_end_co_co = max(self.A200Size, self.A100Size) / 2.0 + self.B1Size / 2.0

        if shape.IsValid():
            placement = LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                pos_num,
                shape,
                AllplanGeo.Point3D(0, 0, 0),
                AllplanGeo.Point3D(
                    -xAdjustment, self.length + self.cast_in_place_length, 0
                ),
                self.exterior_concrete_cover,
                self.exterior_concrete_cover + add_end_co_co,
                self.B1Spacing,
            )
            reinf_B1.append(placement)

        return reinf_B1

    def __get_C1_ext(
        self,
        x1,
        y11,
        y12,
        skew_in_degrees,
        xAdjustment,
        LAdjustment,
        hook_length,
        length_service,
        concrete_cover_props,
        reinf_com_prop,
        reinf_length,
        bell_depth,
        c1_size,
        c1_spacing,
    ):
        pos_num = self.get_position_number()
        reinf_C1 = []

        add_offset1 = (
            self.bending_roller / 2.0 + 0.5
        ) * self.A1Size  # for top left side
        add_offset2 = add_offset1  # for bottom left side
        add_offset3 = add_offset1  # for top right side
        add_offset4 = add_offset1  # for bottom right side
        if self.exterior_config_mode_rb_bar == 0:
            add_offset1 = (self.bending_roller / 2.0 + 0.5) * self.A1SizeTwoExt
            add_offset2 = add_offset1
            add_offset3 = (self.bending_roller / 2.0 + 0.5) * self.A1SizeTwoExt
            add_offset4 = add_offset3
        elif self.exterior_config_mode_rb_bar == 2:
            add_offset1 = (self.bending_roller / 2.0 + 0.5) * self.A1SizeEightExt
            add_offset2 = (self.bending_roller / 2.0 + 0.5) * self.A2SizeEightExt
            add_offset3 = add_offset1
            add_offset4 = add_offset2

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()
        # c1_size, c1_spacing
        model_angles = RotationAngles(90, 0, 0)

        shape_builder.AddPoints(
            [
                (AllplanGeo.Point2D(0, 0), concrete_cover_props.left),
                (
                    AllplanGeo.Point2D(reinf_length + LAdjustment, 0),
                    concrete_cover_props.bottom,
                ),
                (concrete_cover_props.right),
            ]
        )

        shape_props = ReinforcementShapeProperties.rebar(
            c1_size,
            self.bending_roller,
            self.steel_grade,
            self.concrete_grade,
            AllplanReinf.BendingShapeType.Freeform,
        )

        shape = shape_builder.CreateShape(shape_props)

        if shape.IsValid() is True:
            shape.Rotate(model_angles)
            model_angles = RotationAngles(0, 0, 90 + skew_in_degrees)
            shape.Rotate(model_angles)

        if shape.IsValid():
            reinf_C1.append(
                LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                    pos_num,
                    shape,
                    AllplanGeo.Point3D(
                        -x1,
                        0,
                        -y12
                        + c1_size / 2.0
                        + self.A400Size / 2.0
                        + (self.A400Size / 2.0 - c1_size / 2.0),
                    ),
                    AllplanGeo.Point3D(
                        x1,
                        0,
                        -y12
                        + c1_size / 2.0
                        + self.A400Size / 2.0
                        + (self.A400Size / 2.0 - c1_size / 2.0),
                    ),
                    self.exterior_concrete_cover + add_offset2,
                    self.exterior_concrete_cover + add_offset4,
                    c1_spacing,
                )
            )

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        model_angles = RotationAngles(-90, 0, 0)

        shape_builder.AddPoints(
            [
                (AllplanGeo.Point2D(0, 0), concrete_cover_props.left),
                (
                    AllplanGeo.Point2D(reinf_length + LAdjustment, 0),
                    self.top_slab_exterior_concrete_cover,
                ),
                (concrete_cover_props.right),
            ]
        )

        shape_props = ReinforcementShapeProperties.rebar(
            c1_size,
            self.bending_roller,
            self.steel_grade,
            self.concrete_grade,
            AllplanReinf.BendingShapeType.Freeform,
        )

        shape = shape_builder.CreateShape(shape_props)

        if shape.IsValid() is True:
            shape.Rotate(model_angles)
            model_angles = RotationAngles(0, 0, 90 + skew_in_degrees)
            shape.Rotate(model_angles)

        if shape.IsValid():
            reinf_C1.append(
                LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                    pos_num,
                    shape,
                    AllplanGeo.Point3D(
                        -x1,
                        0,
                        y11
                        - c1_size / 2.0
                        - self.A300Size / 2.0
                        - (self.A300Size / 2.0 - c1_size / 2.0),
                    ),
                    AllplanGeo.Point3D(
                        x1,
                        0,
                        y11
                        - c1_size / 2.0
                        - self.A300Size / 2.0
                        - (self.A300Size / 2.0 - c1_size / 2.0),
                    ),
                    self.exterior_concrete_cover + add_offset1,
                    self.exterior_concrete_cover + add_offset3,
                    c1_spacing,
                )
            )

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        shape_builder.AddPoints(
            [
                (
                    AllplanGeo.Point2D(
                        -x1
                        + c1_size / 2.0
                        + self.A1Size / 2.0
                        + (self.A1Size / 2.0 - c1_size / 2.0),
                        -self.length / 2.0,
                    ),
                    concrete_cover_props.left,
                ),
                (
                    AllplanGeo.Point2D(
                        -x1
                        + c1_size / 2.0
                        + self.A1Size / 2.0
                        + (self.A1Size / 2.0 - c1_size / 2.0)
                        - xAdjustment,
                        self.length / 2.0 + bell_depth + self.cast_in_place_length,
                    ),
                    -concrete_cover_props.bottom,
                ),
                (concrete_cover_props.right),
            ]
        )

        shape_props = ReinforcementShapeProperties.rebar(
            c1_size,
            self.bending_roller,
            self.steel_grade,
            self.concrete_grade,
            AllplanReinf.BendingShapeType.Freeform,
        )

        shape = shape_builder.CreateShape(shape_props)

        if shape.IsValid():
            reinf_C1.append(
                LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                    pos_num,
                    shape,
                    AllplanGeo.Point3D(0, self.length / 2.0, -y12),
                    AllplanGeo.Point3D(0, self.length / 2.0, y11),
                    self.exterior_concrete_cover + add_offset2,
                    self.exterior_concrete_cover + add_offset3,
                    c1_spacing,
                )
            )

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        shape_builder.AddPoints(
            [
                (
                    AllplanGeo.Point2D(
                        x1
                        - c1_size / 2.0
                        - self.A1Size / 2.0
                        - (self.A1Size / 2.0 - c1_size / 2.0),
                        -self.length / 2.0,
                    ),
                    concrete_cover_props.left,
                ),
                (
                    AllplanGeo.Point2D(
                        x1
                        - c1_size / 2.0
                        - self.A1Size / 2.0
                        - (self.A1Size / 2.0 - c1_size / 2.0)
                        - xAdjustment,
                        self.length / 2.0 + bell_depth + self.cast_in_place_length,
                    ),
                    concrete_cover_props.bottom,
                ),
                (concrete_cover_props.right),
            ]
        )

        shape_props = ReinforcementShapeProperties.rebar(
            c1_size,
            self.bending_roller,
            self.steel_grade,
            self.concrete_grade,
            AllplanReinf.BendingShapeType.Freeform,
        )

        shape = shape_builder.CreateShape(shape_props)

        if shape.IsValid():
            reinf_C1.append(
                LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                    pos_num,
                    shape,
                    AllplanGeo.Point3D(0, self.length / 2.0, -y12),
                    AllplanGeo.Point3D(0, self.length / 2.0, y11),
                    self.exterior_concrete_cover + add_offset4,
                    self.exterior_concrete_cover + add_offset1,
                    c1_spacing,
                )
            )

        return reinf_C1

    def __get_C1_int(
        self,
        x2,
        y21,
        y22,
        skew_in_degrees,
        xAdjustment,
        LAdjustment,
        hook_length,
        length_service,
        left_concrete_cover,
        right_concrete_cover,
        bottom_concrete_cover,
        top_concrete_cover,
        concrete_cover_props,
        reinf_com_prop,
        reinf_length,
        bell_depth,
        c1_int_size,
        c1_int_spacing,
    ):
        pos_num = self.get_position_number()
        reinf_C1_int = []
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()
        # c1_int_size, c1_int_spacing
        shape_builder.AddPoints(
            [
                (
                    AllplanGeo.Point2D(
                        -x2
                        - c1_int_size / 2.0
                        - self.B1Size / 2.0
                        - (self.B1Size / 2.0 - c1_int_size / 2.0),
                        -self.length / 2.0,
                    ),
                    self.exterior_concrete_cover,
                ),
                (
                    AllplanGeo.Point2D(
                        -x2
                        - c1_int_size / 2.0
                        - self.B1Size / 2.0
                        - (self.B1Size / 2.0 - c1_int_size / 2.0)
                        - xAdjustment,
                        self.length / 2.0 + self.cast_in_place_length,
                    ),
                    concrete_cover_props.bottom,
                ),
                self.exterior_concrete_cover,
            ]
        )

        shape_props = ReinforcementShapeProperties.rebar(
            c1_int_size,
            self.bending_roller,
            self.steel_grade,
            self.concrete_grade,
            AllplanReinf.BendingShapeType.Freeform,
        )

        shape = shape_builder.CreateShape(shape_props)

        if shape.IsValid():
            reinf_C1_int.append(
                LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                    pos_num,
                    shape,
                    AllplanGeo.Point3D(0, self.length / 2.0, -y22),
                    AllplanGeo.Point3D(0, self.length / 2.0, y21),
                    self.interior_concrete_cover + self.B1Size,
                    self.interior_concrete_cover + self.B1Size,
                    c1_int_spacing,
                )
            )

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        shape_builder.AddPoints(
            [
                (
                    AllplanGeo.Point2D(
                        x2
                        + c1_int_size / 2.0
                        + self.B1Size / 2.0
                        + (self.B1Size / 2.0 - c1_int_size / 2.0),
                        -self.length / 2.0,
                    ),
                    self.exterior_concrete_cover,
                ),
                (
                    AllplanGeo.Point2D(
                        x2
                        + c1_int_size / 2.0
                        + self.B1Size / 2.0
                        + (self.B1Size / 2.0 - c1_int_size / 2.0)
                        - xAdjustment,
                        self.length / 2.0 + self.cast_in_place_length,
                    ),
                    -concrete_cover_props.bottom,
                ),
                self.exterior_concrete_cover,
            ]
        )

        shape_props = ReinforcementShapeProperties.rebar(
            c1_int_size,
            self.bending_roller,
            self.steel_grade,
            self.concrete_grade,
            AllplanReinf.BendingShapeType.Freeform,
        )

        shape = shape_builder.CreateShape(shape_props)

        if shape.IsValid():
            reinf_C1_int.append(
                LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                    pos_num,
                    shape,
                    AllplanGeo.Point3D(0, self.length / 2.0, -y22),
                    AllplanGeo.Point3D(0, self.length / 2.0, y21),
                    self.interior_concrete_cover + self.B1Size,
                    self.interior_concrete_cover + self.B1Size,
                    c1_int_spacing,
                )
            )

        return reinf_C1_int

    def __get_C100(
        self,
        x2,
        y21,
        y22,
        skew_in_degrees,
        xAdjustment,
        LAdjustment,
        hook_length,
        length_service,
        left_concrete_cover,
        right_concrete_cover,
        bottom_concrete_cover,
        top_concrete_cover,
        concrete_cover_props,
        reinf_com_prop,
        reinf_length,
        bell_depth,
        c100_size,
        c100_spacing,
    ):
        pos_num = self.get_position_number()
        reinf_C100 = []
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()
        # c100_size, c100_spacing
        model_angles = RotationAngles(-90, 0, 0)

        shape_builder.AddPoints(
            [
                (AllplanGeo.Point2D(0, 0), self.exterior_concrete_cover),
                (
                    AllplanGeo.Point2D(
                        self.length + LAdjustment + self.cast_in_place_length, 0
                    ),
                    bottom_concrete_cover,
                ),
                self.exterior_concrete_cover,
            ]
        )

        shape_props = ReinforcementShapeProperties.rebar(
            c100_size,
            self.bending_roller,
            self.steel_grade,
            self.concrete_grade,
            AllplanReinf.BendingShapeType.Freeform,
        )

        shape = shape_builder.CreateShape(shape_props)

        if shape.IsValid() is True:
            shape.Rotate(model_angles)
            model_angles = RotationAngles(0, 0, 90 + skew_in_degrees)
            shape.Rotate(model_angles)

        if shape.IsValid():
            reinf_C100.append(
                LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                    pos_num,
                    shape,
                    AllplanGeo.Point3D(
                        -x2,
                        0,
                        y21
                        + c100_size / 2.0
                        + self.A100Size / 2.0
                        + (self.A100Size / 2.0 - c100_size / 2.0),
                    ),
                    AllplanGeo.Point3D(
                        x2,
                        0,
                        y21
                        + c100_size / 2.0
                        + self.A100Size / 2.0
                        + (self.A100Size / 2.0 - c100_size / 2.0),
                    ),
                    self.interior_concrete_cover + self.A100Size,
                    self.interior_concrete_cover + self.A100Size,
                    c100_spacing,
                )
            )
        return reinf_C100

    def __get_C200(
        self,
        x2,
        y21,
        y22,
        skew_in_degrees,
        xAdjustment,
        LAdjustment,
        hook_length,
        length_service,
        left_concrete_cover,
        right_concrete_cover,
        bottom_concrete_cover,
        top_concrete_cover,
        concrete_cover_props,
        reinf_com_prop,
        reinf_length,
        bell_depth,
        c200_size,
        c200_spacing,
    ):
        pos_num = self.get_position_number()
        reinf_C200 = []
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()
        #  c200_size, c200_spacing
        model_angles = RotationAngles(90, 0, 0)

        shape_builder.AddPoints(
            [
                (AllplanGeo.Point2D(0, 0), self.exterior_concrete_cover),
                (
                    AllplanGeo.Point2D(
                        self.length + LAdjustment + self.cast_in_place_length, 0
                    ),
                    bottom_concrete_cover,
                ),
                self.exterior_concrete_cover,
            ]
        )

        shape_props = ReinforcementShapeProperties.rebar(
            c200_size,
            self.bending_roller,
            self.steel_grade,
            self.concrete_grade,
            AllplanReinf.BendingShapeType.Freeform,
        )

        shape = shape_builder.CreateShape(shape_props)

        if shape.IsValid() is True:
            shape.Rotate(model_angles)
            model_angles = RotationAngles(0, 0, 90 + skew_in_degrees)
            shape.Rotate(model_angles)

        if shape.IsValid():
            reinf_C200.append(
                LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                    pos_num,
                    shape,
                    AllplanGeo.Point3D(
                        -x2,
                        0,
                        -y22
                        - c200_size / 2.0
                        - self.A200Size / 2.0
                        - (self.A200Size / 2.0 - c200_size / 2.0),
                    ),
                    AllplanGeo.Point3D(
                        x2,
                        0,
                        -y22
                        - c200_size / 2.0
                        - self.A200Size / 2.0
                        - (self.A200Size / 2.0 - c200_size / 2.0),
                    ),
                    self.interior_concrete_cover - self.A200Size,
                    self.interior_concrete_cover - self.A200Size,
                    c200_spacing,
                )
            )
        return reinf_C200

    def __get_A1_A2_B2_A300_A400(
        self,
        x1,
        y11,
        y12,
        skew_in_degrees,
        xAdjustment,
        LAdjustment,
        hook_length,
        length_service,
        concrete_cover_props,
        reinf_com_prop,
        reinf_length,
        bell_depth,
        a1_a2_b2_a300_a400_size,
        a1_a2_b2_a300_a400_spacing,
        lap,
    ):
        pos_num = self.get_position_number()
        reinf_A1_A2_B2_A300_A400 = []
        model_angles = RotationAngles(90, 0, 0)
        # a1_a2_b2_a300_a400_size, a1_a2_b2_a300_a400_spacing, lap
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        shape_builder.AddPoints(
            [
                (AllplanGeo.Point2D(-x1, y11), self.top_slab_exterior_concrete_cover),
                (AllplanGeo.Point2D(-x1, -y12), concrete_cover_props.bottom),
                (concrete_cover_props.right),
            ]
        )

        shape_builder.SetHookStart(
            self.span / 2.0 + self.wall - self.exterior_concrete_cover + lap / 2.0,
            90,
            AllplanReinf.HookType.eAnchorage,
        )
        shape_builder.SetHookEnd(
            self.span / 2.0 + self.wall - self.exterior_concrete_cover + lap / 2.0,
            90,
            AllplanReinf.HookType.eAnchorage,
        )

        shape_props = ReinforcementShapeProperties.rebar(
            a1_a2_b2_a300_a400_size,
            self.bending_roller,
            self.steel_grade,
            self.concrete_grade,
            AllplanReinf.BendingShapeType.LongitudinalBar,
        )

        shape = shape_builder.CreateShape(shape_props)

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        # additional co_co at the end of placement
        add_end_co_co = a1_a2_b2_a300_a400_size
        add_offset_vector = AllplanGeo.Vector3D(0, a1_a2_b2_a300_a400_size, 0)

        if shape.IsValid():
            placement = LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                pos_num,
                shape,
                AllplanGeo.Point3D(0, 0, 0),
                AllplanGeo.Point3D(-xAdjustment, reinf_length, 0),
                self.exterior_concrete_cover,
                self.exterior_concrete_cover + add_end_co_co,
                a1_a2_b2_a300_a400_spacing,
            )
            placement.Move(add_offset_vector)
            reinf_A1_A2_B2_A300_A400.append(placement)

        model_angles = RotationAngles(90, 0, 0)

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        shape_builder.AddPoints(
            [
                (AllplanGeo.Point2D(x1, y11), self.top_slab_exterior_concrete_cover),
                (AllplanGeo.Point2D(x1, -y12), -concrete_cover_props.bottom),
                (concrete_cover_props.right),
            ]
        )

        shape_builder.SetHookStart(
            self.span / 2.0 + self.wall - self.exterior_concrete_cover + lap / 2.0,
            -90,
            AllplanReinf.HookType.eAnchorage,
        )
        shape_builder.SetHookEnd(
            self.span / 2.0 + self.wall - self.exterior_concrete_cover + lap / 2.0,
            -90,
            AllplanReinf.HookType.eAnchorage,
        )

        shape_props = ReinforcementShapeProperties.rebar(
            a1_a2_b2_a300_a400_size,
            self.bending_roller,
            self.steel_grade,
            self.concrete_grade,
            AllplanReinf.BendingShapeType.LongitudinalBar,
        )

        shape = shape_builder.CreateShape(shape_props)

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        if shape.IsValid():
            reinf_A1_A2_B2_A300_A400.append(
                LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                    pos_num,
                    shape,
                    AllplanGeo.Point3D(0, 0, 0),
                    AllplanGeo.Point3D(-xAdjustment, reinf_length, 0),
                    self.exterior_concrete_cover,
                    self.exterior_concrete_cover + add_end_co_co,
                    a1_a2_b2_a300_a400_spacing,
                )
            )
        return reinf_A1_A2_B2_A300_A400

    def __get_A1(
        self,
        x1,
        y11,
        y12,
        skew_in_degrees,
        xAdjustment,
        LAdjustment,
        hook_length,
        length_service,
        concrete_cover_props,
        reinf_com_prop,
        reinf_length,
        bell_depth,
        a1_size,
        a1_spacing,
        lap_vertical,
        lap_horiz_left_a1,
        lap_horiz_right_a1,
    ):
        pos_num = self.get_position_number()
        reinf_A1 = []
        model_angles = RotationAngles(90, 0, 0)
        # a1_size, a1_spacing, lap_vertical, lap_horiz_left_a1, lap_horiz_right_a1
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()
        
        shape_builder.AddPoints(
            [
                (AllplanGeo.Point2D(-x1, y11), self.top_slab_exterior_concrete_cover),
                # -y12 - change Y
                (
                    AllplanGeo.Point2D(
                        -x1, y11 - lap_vertical - concrete_cover_props.left
                    ),
                    concrete_cover_props.bottom,
                ),
                0,
            ]
        )
        # change X
        shape_builder.SetHookStart(
            lap_horiz_left_a1, 90, AllplanReinf.HookType.eAnchorage
        )

        shape_props = ReinforcementShapeProperties.rebar(
            a1_size,
            self.bending_roller,
            self.steel_grade,
            self.concrete_grade,
            AllplanReinf.BendingShapeType.LongitudinalBar,
        )
        shape = shape_builder.CreateShape(shape_props)

        # additional co_co at the end of placement
        add_end_co_co = (
            max(self.A300Size, self.A400Size) / 2.0
            + max(self.A1SizeEightExt, self.A2SizeEightExt) / 2.0
            + self.B2SizeEightExt / 2.0
        )
        add_offset_vector = AllplanGeo.Vector3D(
            0, self.A300Size / 2.0 + self.B2SizeEightExt / 2.0, 0
        )

        if shape.IsValid() is True:
            shape.Rotate(model_angles)
        if shape.IsValid():
            placement = LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                pos_num,
                shape,
                AllplanGeo.Point3D(0, 0, 0),
                AllplanGeo.Point3D(-xAdjustment, reinf_length, 0),
                self.exterior_concrete_cover,
                self.exterior_concrete_cover + add_end_co_co,
                a1_spacing,
            )
            placement.Move(add_offset_vector)
            reinf_A1.append(placement)

        model_angles = RotationAngles(90, 0, 0)
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()
        shape_builder.AddPoints(
            [
                (
                    AllplanGeo.Point2D(
                        x1, y11 - lap_vertical - concrete_cover_props.right
                    ),
                    0,
                ),
                (AllplanGeo.Point2D(x1, y11), concrete_cover_props.bottom),
                (self.top_slab_exterior_concrete_cover),
            ]
        )

        shape_builder.SetHookEnd(
            lap_horiz_right_a1, 90, AllplanReinf.HookType.eAnchorage
        )

        shape_props = ReinforcementShapeProperties.rebar(
            a1_size,
            self.bending_roller,
            self.steel_grade,
            self.concrete_grade,
            AllplanReinf.BendingShapeType.LongitudinalBar,
        )

        shape = shape_builder.CreateShape(shape_props)

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        if shape.IsValid():
            placement = LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                pos_num,
                shape,
                AllplanGeo.Point3D(0, 0, 0),
                AllplanGeo.Point3D(-xAdjustment, reinf_length, 0),
                self.exterior_concrete_cover,
                self.exterior_concrete_cover + add_end_co_co,
                a1_spacing,
            )
            placement.Move(add_offset_vector)
            reinf_A1.append(placement)

        return reinf_A1

    def __get_A2(
        self,
        x1,
        y11,
        y12,
        skew_in_degrees,
        xAdjustment,
        LAdjustment,
        hook_length,
        length_service,
        concrete_cover_props,
        reinf_com_prop,
        reinf_length,
        bell_depth,
        a2_size,
        a2_spacing,
        lap_vertical,
        lap_horiz_left_a2,
        lap_horiz_right_a2,
    ):
        pos_num = self.get_position_number()
        reinf_A2 = []
        model_angles = RotationAngles(90, 0, 0)
        # a2_size, a2_spacing, lap_vertical, lap_horiz_left_a2, lap_horiz_right_a2
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        shape_builder.AddPoints(
            [
                (
                    AllplanGeo.Point2D(
                        -x1, -y12 + lap_vertical + concrete_cover_props.right
                    ),
                    0,
                ),
                (AllplanGeo.Point2D(-x1, -y12), concrete_cover_props.bottom),
                (concrete_cover_props.right),
            ]
        )
        # change X
        # shape_builder.SetHookStart(self.span/2. + self.wall - self.concrete_cover, 90, AllplanReinf.HookType.eAnchorage)
        shape_builder.SetHookEnd(
            lap_horiz_left_a2, 90, AllplanReinf.HookType.eAnchorage
        )

        shape_props = ReinforcementShapeProperties.rebar(
            a2_size,
            self.bending_roller,
            self.steel_grade,
            self.concrete_grade,
            AllplanReinf.BendingShapeType.LongitudinalBar,
        )

        # additional co_co at the end of placement
        add_end_co_co = (
            max(self.A300Size, self.A400Size) / 2.0
            + max(self.A1SizeEightExt, self.A2SizeEightExt) / 2.0
            + self.B2SizeEightExt / 2.0
        )
        add_offset_vector = AllplanGeo.Vector3D(
            0, self.A400Size / 2.0 + self.B2SizeEightExt / 2.0, 0
        )

        shape = shape_builder.CreateShape(shape_props)

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        if shape.IsValid():
            placement = LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                pos_num,
                shape,
                AllplanGeo.Point3D(0, 0, 0),
                AllplanGeo.Point3D(-xAdjustment, reinf_length, 0),
                self.exterior_concrete_cover,
                self.exterior_concrete_cover + add_end_co_co,
                a2_spacing,
            )
            placement.Move(add_offset_vector)
            reinf_A2.append(placement)

        model_angles = RotationAngles(90, 0, 0)

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        shape_builder.AddPoints(
            [
                (AllplanGeo.Point2D(x1, -y12), concrete_cover_props.left),
                (
                    AllplanGeo.Point2D(
                        x1, -y12 + lap_vertical + concrete_cover_props.left
                    ),
                    concrete_cover_props.bottom,
                ),
                0,
            ]
        )

        shape_builder.SetHookStart(
            lap_horiz_right_a2, 90, AllplanReinf.HookType.eAnchorage
        )
        # shape_builder.SetHookEnd(self.span/2.+self.wall-self.concrete_cover, 90, AllplanReinf.HookType.eAnchorage)

        shape_props = ReinforcementShapeProperties.rebar(
            a2_size,
            self.bending_roller,
            self.steel_grade,
            self.concrete_grade,
            AllplanReinf.BendingShapeType.LongitudinalBar,
        )

        shape = shape_builder.CreateShape(shape_props)

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        if shape.IsValid():
            placement = LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                pos_num,
                shape,
                AllplanGeo.Point3D(0, 0, 0),
                AllplanGeo.Point3D(-xAdjustment, reinf_length, 0),
                self.exterior_concrete_cover,
                self.exterior_concrete_cover + add_end_co_co,
                a2_spacing,
            )
            placement.Move(add_offset_vector)
            reinf_A2.append(placement)
        return reinf_A2

    def __get_B2(
        self,
        x1,
        y11,
        y12,
        skew_in_degrees,
        xAdjustment,
        LAdjustment,
        hook_length,
        length_service,
        concrete_cover_props,
        reinf_com_prop,
        reinf_length,
        bell_depth,
        b2_size,
        b2_spacing,
    ):
        pos_num = self.get_position_number()
        reinf_B2 = []
        model_angles = RotationAngles(90, 0, 0)
        # b2_size, b2_spacing
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        shape_builder.AddPoints(
            [
                (AllplanGeo.Point2D(-x1, y11), self.top_slab_exterior_concrete_cover),
                (AllplanGeo.Point2D(-x1, -y12), concrete_cover_props.bottom),
                (concrete_cover_props.right),
            ]
        )

        shape_props = ReinforcementShapeProperties.rebar(
            b2_size,
            self.bending_roller,
            self.steel_grade,
            self.concrete_grade,
            AllplanReinf.BendingShapeType.LongitudinalBar,
        )

        shape = shape_builder.CreateShape(shape_props)

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        # additional co_co at the end of placement
        add_end_co_co = (
            max(self.A300Size, self.A400Size) / 2.0
            + max(self.A1SizeEightExt, self.A2SizeEightExt) / 2.0
            + self.B2SizeEightExt / 2.0
        )

        if shape.IsValid():
            reinf_B2.append(
                LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                    pos_num,
                    shape,
                    AllplanGeo.Point3D(0, 0, 0),
                    AllplanGeo.Point3D(-xAdjustment, reinf_length, 0),
                    self.exterior_concrete_cover,
                    self.exterior_concrete_cover + add_end_co_co,
                    b2_spacing,
                )
            )

        model_angles = RotationAngles(90, 0, 0)
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()
        shape_builder.AddPoints(
            [
                (AllplanGeo.Point2D(x1, y11), self.top_slab_exterior_concrete_cover),
                (AllplanGeo.Point2D(x1, -y12), -concrete_cover_props.bottom),
                (concrete_cover_props.right),
            ]
        )
        shape_props = ReinforcementShapeProperties.rebar(
            b2_size,
            self.bending_roller,
            self.steel_grade,
            self.concrete_grade,
            AllplanReinf.BendingShapeType.LongitudinalBar,
        )
        shape = shape_builder.CreateShape(shape_props)

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        # additional co_co at the end of placement
        add_end_co_co = (
            max(self.A300Size, self.A400Size) / 2.0
            + max(self.A1SizeEightExt, self.A2SizeEightExt) / 2.0
            + self.B2SizeEightExt / 2.0
        )

        if shape.IsValid():
            reinf_B2.append(
                LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                    pos_num,
                    shape,
                    AllplanGeo.Point3D(0, 0, 0),
                    AllplanGeo.Point3D(-xAdjustment, reinf_length, 0),
                    self.exterior_concrete_cover,
                    self.exterior_concrete_cover + add_end_co_co,
                    b2_spacing,
                )
            )
        return reinf_B2

    def __get_A100_B1(
        self,
        x2,
        y21,
        y22,
        skew_in_degrees,
        xAdjustment,
        LAdjustment,
        hook_length,
        length_service,
        left_concrete_cover,
        right_concrete_cover,
        bottom_concrete_cover,
        top_concrete_cover,
        concrete_cover_props,
        reinf_com_prop,
        reinf_length,
        bell_depth,
        a100_b1_size,
        a100_b1_spacing,
        lap,
    ):
        pos_num = self.get_position_number()
        reinf_A100_B1 = []
        model_angles = RotationAngles(-90, 0, 0)
        # a100_b1_size, a100_b1_spacing, lap
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        add_co_co = 0
        if self.A100SizeTwoInt < self.A200SizeTwoInt:
            add_co_co = self.A200SizeTwoInt - self.A100SizeTwoInt

        shape_builder.AddPoints(
            [
                (
                    AllplanGeo.Point2D(-x2, 0),
                    left_concrete_cover - a100_b1_size - add_co_co,
                ),
                (AllplanGeo.Point2D(x2, 0), -concrete_cover_props.bottom),
                (right_concrete_cover - a100_b1_size - add_co_co),
            ]
        )

        shape_builder.SetHookStart(
            self.height / 2.0 + self.interior_concrete_cover + a100_b1_size + lap / 2.0,
            90,
            AllplanReinf.HookType.eAnchorage,
        )
        shape_builder.SetHookEnd(
            self.height / 2.0 + self.interior_concrete_cover + a100_b1_size + lap / 2.0,
            90,
            AllplanReinf.HookType.eAnchorage,
        )

        shape_props = ReinforcementShapeProperties.rebar(
            a100_b1_size,
            self.bending_roller,
            self.steel_grade,
            self.concrete_grade,
            AllplanReinf.BendingShapeType.LongitudinalBar,
        )

        shape = shape_builder.CreateShape(shape_props)

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        # additional co_co at the end of placement
        add_end_co_co = self.A200SizeTwoInt / 2.0 + self.A100SizeTwoInt / 2.0

        if shape.IsValid():
            reinf_A100_B1.append(
                LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                    pos_num,
                    shape,
                    AllplanGeo.Point3D(0, 0, y21),
                    AllplanGeo.Point3D(
                        -xAdjustment, self.length + self.cast_in_place_length, y21
                    ),
                    self.exterior_concrete_cover,
                    self.exterior_concrete_cover + add_end_co_co,
                    a100_b1_spacing,
                )
            )
        return reinf_A100_B1

    def __get_A200_B1(
        self,
        x2,
        y21,
        y22,
        skew_in_degrees,
        xAdjustment,
        LAdjustment,
        hook_length,
        length_service,
        left_concrete_cover,
        right_concrete_cover,
        bottom_concrete_cover,
        top_concrete_cover,
        concrete_cover_props,
        reinf_com_prop,
        reinf_length,
        bell_depth,
        a200_b1_size,
        a200_b1_spacing,
        lap,
    ):
        pos_num = self.get_position_number()
        reinf_A200_B1 = []
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()
        # a200_b1_size, a200_b1_spacing, lap
        model_angles = RotationAngles(90, 0, 0)

        add_co_co = 0
        if self.A200SizeTwoInt < self.A100SizeTwoInt:
            add_co_co = self.A100SizeTwoInt - self.A200SizeTwoInt

        shape_builder.AddPoints(
            [
                (
                    AllplanGeo.Point2D(-x2, 0),
                    left_concrete_cover - a200_b1_size - add_co_co,
                ),
                (AllplanGeo.Point2D(x2, 0), -concrete_cover_props.bottom),
                (right_concrete_cover - a200_b1_size - add_co_co),
            ]
        )

        shape_builder.SetHookStart(
            self.height / 2.0 + self.interior_concrete_cover + a200_b1_size + lap / 2.0,
            90,
            AllplanReinf.HookType.eAnchorage,
        )
        shape_builder.SetHookEnd(
            self.height / 2.0 + self.interior_concrete_cover + a200_b1_size + lap / 2.0,
            90,
            AllplanReinf.HookType.eAnchorage,
        )

        shape_props = ReinforcementShapeProperties.rebar(
            a200_b1_size,
            self.bending_roller,
            self.steel_grade,
            self.concrete_grade,
            AllplanReinf.BendingShapeType.LongitudinalBar,
        )

        shape = shape_builder.CreateShape(shape_props)

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        # additional co_co at the end of placement
        add_end_co_co = self.A200SizeTwoInt / 2.0 + self.A100SizeTwoInt / 2.0

        if shape.IsValid():
            reinforcement = (
                LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                    pos_num,
                    shape,
                    AllplanGeo.Point3D(0, 0, -y22),
                    AllplanGeo.Point3D(
                        -xAdjustment, self.length + self.cast_in_place_length, -y22
                    ),
                    self.exterior_concrete_cover,
                    self.exterior_concrete_cover + add_end_co_co,
                    a200_b1_spacing,
                )
            )
            reinforcement.Move(
                AllplanGeo.Vector3D(
                    0, self.A200SizeTwoInt / 2.0 + self.A100SizeTwoInt / 2.0, 0
                )
            )  # add offset by Y axis
            reinf_A200_B1.append(reinforcement)
        return reinf_A200_B1

    def __create_front_view(
        self,
        height_coords,
        height_concrete_coords,
        span_coords,
        span_concrete_coords,
        wall_coords,
        top_slab_coords,
        bot_slab_coords,
        two_bar_ext_coords,
        two_bar_int_coords,
        wall_coords2,
        hor_haunch_coords,
        ver_haunch_coords,
        surface_shift,
        dim_points_z,
        elevation_points_z,
        text_prop,
        elevation_prop,
        label_prop,
        view_props,
    ):
        front_shift = 2000
        label_list = []
        # view_label = AllplanBasisElements.TextElement(self.common_prop, text_prop, "Front view",
        #                                              AllplanGeo.Point2D(-name_x,
        #                                                                 -front_shift + self.top_slab + name_y))
        # Heigth label
        dimensionPoint = AllplanGeo.Vector2D(
            -self.span / 2 - self.wall - surface_shift, 0
        )
        placementVector = AllplanGeo.Vector2D(0, 1)
        height_label = AllplanBasisElements.DimensionLineElement(
            height_coords, dimensionPoint, placementVector, self.dim_prop
        )
        label_list.append(height_label)
        # Heigth concrete label
        dimensionPoint = AllplanGeo.Vector2D(
            -self.span / 2 - self.wall - 2 * surface_shift, 0
        )
        placementVector = AllplanGeo.Vector2D(0, 1)
        height_concrete_label = AllplanBasisElements.DimensionLineElement(
            height_concrete_coords, dimensionPoint, placementVector, self.dim_prop
        )
        label_list.append(height_concrete_label)
        # Span label
        dimensionPoint = AllplanGeo.Vector2D(
            -1, self.bottom_slab + self.height + self.top_slab + surface_shift
        )
        if self.headwall_checked:
            dimensionPoint = dimensionPoint + AllplanGeo.Vector2D(
                0, self.headwall_height
            )
        placementVector = AllplanGeo.Vector2D(1, 0)
        span_label = AllplanBasisElements.DimensionLineElement(
            span_coords, dimensionPoint, placementVector, self.dim_prop
        )
        label_list.append(span_label)
        # Span label
        dimensionPoint = AllplanGeo.Vector2D(
            -1, self.bottom_slab + self.height + self.top_slab + 2 * surface_shift
        )
        if self.headwall_checked:
            dimensionPoint = dimensionPoint + AllplanGeo.Vector2D(
                0, self.headwall_height
            )
        placementVector = AllplanGeo.Vector2D(1, 0)
        span_concrete_label = AllplanBasisElements.DimensionLineElement(
            span_concrete_coords, dimensionPoint, placementVector, self.dim_prop
        )
        label_list.append(span_concrete_label)
        # Wall label
        dimensionPoint = AllplanGeo.Vector2D(
            -1, self.bottom_slab + self.height + self.top_slab + surface_shift
        )
        if self.headwall_checked:
            dimensionPoint = dimensionPoint + AllplanGeo.Vector2D(
                0, self.headwall_height
            )
        placementVector = AllplanGeo.Vector2D(1, 0)
        self.dim_prop.TextLocation = (
            AllplanBasisElements.TextLocation.eBASIS_DIM_TOP_CENTER
        )
        wall_label = AllplanBasisElements.DimensionLineElement(
            wall_coords, dimensionPoint, placementVector, self.dim_prop
        )
        label_list.append(wall_label)
        # Wall label 2
        wall_label2 = AllplanBasisElements.DimensionLineElement(
            wall_coords2, dimensionPoint, placementVector, self.dim_prop
        )
        label_list.append(wall_label2)
        # Top slab label
        dimensionPoint = AllplanGeo.Vector2D(
            -self.span / 2 - self.wall - surface_shift, -1
        )
        placementVector = AllplanGeo.Vector2D(0, 1)
        top_slab_label = AllplanBasisElements.DimensionLineElement(
            top_slab_coords, dimensionPoint, placementVector, self.dim_prop
        )
        label_list.append(top_slab_label)
        # Bot slab label
        dimensionPoint = AllplanGeo.Vector2D(
            -self.span / 2 - self.wall - surface_shift, -1
        )
        placementVector = AllplanGeo.Vector2D(0, 1)
        bot_slab_label = AllplanBasisElements.DimensionLineElement(
            bot_slab_coords, dimensionPoint, placementVector, self.dim_prop
        )
        label_list.append(bot_slab_label)
        # Horizontal haunch label
        dimensionPoint = AllplanGeo.Vector2D(
            -1, self.bottom_slab + self.height - self.haunch
        )
        placementVector = AllplanGeo.Vector2D(1, 0)
        hor_haunch_label = AllplanBasisElements.DimensionLineElement(
            hor_haunch_coords, dimensionPoint, placementVector, self.dim_prop
        )
        label_list.append(hor_haunch_label)
        # Vertical haunch label
        self.dim_prop.TextLocation = (
            AllplanBasisElements.TextLocation.eBASIS_DIM_TOP_CENTER
        )
        dimensionPoint = AllplanGeo.Vector2D(self.span / 2.0 - self.haunch, -1)
        placementVector = AllplanGeo.Vector2D(0, 1)
        ver_haunch_label = AllplanBasisElements.DimensionLineElement(
            ver_haunch_coords, dimensionPoint, placementVector, self.dim_prop
        )
        label_list.append(ver_haunch_label)
        # Lap labels
        print("self.config_mode_rb", self.interior_config_mode_rb)
        if self.exterior_config_mode_rb or self.exterior_config_mode_rb_bar == 0:
            dimensionPoint = AllplanGeo.Vector2D(-1, -surface_shift)
            placementVector = AllplanGeo.Vector2D(1, 0)
            two_bar_ext_label = AllplanBasisElements.DimensionLineElement(
                two_bar_ext_coords, dimensionPoint, placementVector, self.dim_prop
            )
            label_list.append(two_bar_ext_label)
        if self.interior_config_mode_rb or self.interior_config_mode_rb_bar == 0:
            dimensionPoint = AllplanGeo.Vector2D(
                -self.span / 2.0 - self.wall - surface_shift / 3.0, -1
            )
            placementVector = AllplanGeo.Vector2D(0, 1)
            two_bar_int_label = AllplanBasisElements.DimensionLineElement(
                two_bar_int_coords, dimensionPoint, placementVector, self.dim_prop
            )
            label_list.append(two_bar_int_label)

        # ---------------- reinforcement labels
        labels = self.create_reinforcement_labels()
        view_ele = AllplanBasisElements.ViewSectionElement()

        front_view_place_pnt = AllplanGeo.Point2D(
            -self.span / 2.0 - self.wall,
            -self.height - self.top_slab - self.bottom_slab - front_shift,
        )

        view_props.PlacementPoint = front_view_place_pnt
        view_props.PlacementPointType = (
            AllplanBasisElements.SectionGeneralProperties.PlacementPointPosition.TopLeft
        )

        view_ele.GeneralSectionProperties = view_props
        view_ele.ViewMatrix = RotationAngles(-90, 0, 0).get_rotation_matrix()
        # view_ele.TextElements = [view_label]
        view_ele.DimensionElements = label_list
        view_ele.ReinforcementLabels = labels

        return view_ele

    def create_reinforcement_labels(self):
        labels = AllplanReinf.ReinforcementLabelList()

        # Reinforcement
        # ----------------- global label point
        label_prop = AllplanReinf.ReinforcementLabelProperties()
        label_prop.ShowPositionNumber = False
        label_prop.ShowBarDiameter = True
        label_prop.ShowBarDistance = True
        label_prop.ShowBarCount = False
        label_prop.ShowBendingShape = False
        label_prop.ShowBarPlace = True
        label_prop.ShowBarLength = False
        label_prop.ShowSteelGrade = False
        label_prop.ShowPositionAtEnd = True

        # A1
        if self.reinf_A1_pos:
            reinf_label = AllplanReinf.ReinforcementLabel(
                AllplanReinf.Bar,
                AllplanReinf.LabelWithPointer,
                self.reinf_A1_pos,
                label_prop,
                1,
                0.4,
                AllplanGeo.Vector2D(self.wall + 200, -self.top_slab - 200),
                AllplanGeo.Angle(),
            )
            reinf_label.SetAdditionalText("A1")
            labels.append(reinf_label)
        # A2
        if self.reinf_A2_pos:
            reinf_label = AllplanReinf.ReinforcementLabel(
                AllplanReinf.Bar,
                AllplanReinf.LabelWithPointer,
                self.reinf_A2_pos,
                label_prop,
                1,
                0.4,
                AllplanGeo.Vector2D(self.wall + 200, self.bottom_slab + 300),
                AllplanGeo.Angle(),
            )
            reinf_label.SetAdditionalText("A2")
            labels.append(reinf_label)
        # B2
        if self.reinf_B2_pos:
            reinf_label = AllplanReinf.ReinforcementLabel(
                AllplanReinf.Bar,
                AllplanReinf.LabelWithPointer,
                self.reinf_B2_pos,
                label_prop,
                1,
                0.4,
                AllplanGeo.Vector2D(self.wall + 200, -100),
                AllplanGeo.Angle(),
            )
            reinf_label.SetAdditionalText("B2")
            labels.append(reinf_label)
        # A1_A2_B2_A300_A400
        if self.reinf_A1_A2_B2_A300_A400_pos:
            reinf_label = AllplanReinf.ReinforcementLabel(
                AllplanReinf.Bar,
                AllplanReinf.LabelWithPointer,
                self.reinf_A1_A2_B2_A300_A400_pos,
                label_prop,
                1,
                0.4,
                AllplanGeo.Vector2D(200, -self.top_slab - 200),
                AllplanGeo.Angle(),
            )
            reinf_label.SetAdditionalText("A1, A2, B2, A300, A400")
            labels.append(reinf_label)
        # A1_A2_B2
        if self.reinf_A1_A2_B2_pos:
            reinf_label = AllplanReinf.ReinforcementLabel(
                AllplanReinf.Bar,
                AllplanReinf.LabelWithPointer,
                self.reinf_A1_A2_B2_pos,
                label_prop,
                2,
                0.4,
                AllplanGeo.Vector2D(self.wall + 200, -300),
                AllplanGeo.Angle(),
            )
            reinf_label.SetAdditionalText("A1, A2, B2")
            labels.append(reinf_label)
        # A300
        if self.reinf_A300_pos:
            reinf_label = AllplanReinf.ReinforcementLabel(
                AllplanReinf.Bar,
                AllplanReinf.LabelWithPointer,
                self.reinf_A300_pos,
                label_prop,
                1,
                0.3,
                AllplanGeo.Vector2D(200, -self.top_slab - 300),
                AllplanGeo.Angle(),
            )
            reinf_label.SetAdditionalText("A300")
            labels.append(reinf_label)
        # A400
        if self.reinf_A400_pos:
            reinf_label = AllplanReinf.ReinforcementLabel(
                AllplanReinf.Bar,
                AllplanReinf.LabelWithPointer,
                self.reinf_A400_pos,
                label_prop,
                1,
                0.3,
                AllplanGeo.Vector2D(200, self.bottom_slab + 500),
                AllplanGeo.Angle(),
            )
            reinf_label.SetAdditionalText("A400")
            labels.append(reinf_label)
        # C1 ext
        # if self.reinf_C1_ext_pos:
        #     reinf_label = AllplanReinf.ReinforcementLabel(AllplanReinf.Bar, AllplanReinf.LabelWithPointer , self.reinf_C1_ext_pos, label_prop,
        #                                          1, 0., AllplanGeo.Vector2D(self.wall + 200, 0), AllplanGeo.Angle())
        #     reinf_label.SetAdditionalText("C1")
        #     labels.append(reinf_label)
        # A100
        if self.reinf_A100_pos:
            reinf_label = AllplanReinf.ReinforcementLabel(
                AllplanReinf.Bar,
                AllplanReinf.LabelWithPointer,
                self.reinf_A100_pos,
                label_prop,
                1,
                0.7,
                AllplanGeo.Vector2D(200, -self.top_slab - 300),
                AllplanGeo.Angle(),
            )
            reinf_label.SetAdditionalText("A100")
            labels.append(reinf_label)
        # A200
        if self.reinf_A200_pos:
            reinf_label = AllplanReinf.ReinforcementLabel(
                AllplanReinf.Bar,
                AllplanReinf.LabelWithPointer,
                self.reinf_A200_pos,
                label_prop,
                1,
                0.7,
                AllplanGeo.Vector2D(200, self.bottom_slab + 500),
                AllplanGeo.Angle(),
            )
            reinf_label.SetAdditionalText("A200")
            labels.append(reinf_label)
        # A100_B1
        if self.reinf_A100_B1_pos:
            reinf_label = AllplanReinf.ReinforcementLabel(
                AllplanReinf.Bar,
                AllplanReinf.LabelWithPointer,
                self.reinf_A100_B1_pos,
                label_prop,
                2,
                0.7,
                AllplanGeo.Vector2D(200, -self.top_slab - 300),
                AllplanGeo.Angle(),
            )
            reinf_label.SetAdditionalText("A100,B1")
            labels.append(reinf_label)
        # A200_B1
        if self.reinf_A200_B1_pos:
            reinf_label = AllplanReinf.ReinforcementLabel(
                AllplanReinf.Bar,
                AllplanReinf.LabelWithPointer,
                self.reinf_A200_B1_pos,
                label_prop,
                2,
                0.7,
                AllplanGeo.Vector2D(200, self.bottom_slab + 500),
                AllplanGeo.Angle(),
            )
            reinf_label.SetAdditionalText("A200,B1")
            labels.append(reinf_label)
        # B1
        if self.reinf_B1_pos:
            reinf_label = AllplanReinf.ReinforcementLabel(
                AllplanReinf.Bar,
                AllplanReinf.LabelWithPointer,
                self.reinf_B1_pos,
                label_prop,
                1,
                0.5,
                AllplanGeo.Vector2D(self.wall + 200, -200),
                AllplanGeo.Angle(),
            )
            reinf_label.SetAdditionalText("B1")
            labels.append(reinf_label)
        # C100
        # if self.reinf_C100_pos:
        #     reinf_label = AllplanReinf.ReinforcementLabel(AllplanReinf.Bar, AllplanReinf.LabelWithPointer, self.reinf_C100_pos, label_prop,
        #                                          1, 0.4, AllplanGeo.Vector2D(400, -self.top_slab - 300), AllplanGeo.Angle())
        #     reinf_label.SetAdditionalText("C100")
        #     labels.append(reinf_label)
        # C200
        # if self.reinf_C200_pos:
        #     reinf_label = AllplanReinf.ReinforcementLabel(AllplanReinf.Bar, AllplanReinf.LabelWithPointer, self.reinf_C200_pos, label_prop,
        #                                          1, 0.4, AllplanGeo.Vector2D(400, self.bottom_slab + 500), AllplanGeo.Angle())
        #     reinf_label.SetAdditionalText("C200")
        #     labels.append(reinf_label)
        # C1 int
        # if self.reinf_C1_int_pos:
        #     reinf_label = AllplanReinf.ReinforcementLabel(AllplanReinf.Bar, AllplanReinf.LabelWithPointer, self.reinf_C1_int_pos, label_prop,
        #                                          1, 0.4, AllplanGeo.Vector2D(self.wall + 200, -500), AllplanGeo.Angle())
        #     reinf_label.SetAdditionalText("C1")
        #     labels.append(reinf_label)

        return labels


def on_control_event(build_ele, event_id):
    APP_name = "Box culvert"

    if event_id == 1000:

        print("update requested")

        if build_ele.FileName.value == "Select file":
            from tkinter import filedialog

            root = tk.Tk()
            root.withdraw()
            file_path = filedialog.askopenfilename(
                defaultextension=".aec",
                filetypes=[("aec file", "*.aec"), ("All files", "*.*")],
            )
            build_ele.FileName.value = file_path

        import configparser

        config = configparser.ConfigParser()
        config.read(build_ele.FileName.value)

        # print('build_ele.Span.value: ' + build_ele.Span.value)
        # print('config["Geometry"]["Span"]: ' + config["Geometry"]["Span"])
        # print('build_ele.Span.value: ' + build_ele.Span.value)

        build_ele.Span.value = float(config["Geometry"]["Span"]) * 25.4
        build_ele.Length.value = float(config["Geometry"]["Length"]) * 25.4
        build_ele.Height.value = float(config["Geometry"]["Height"]) * 25.4
        build_ele.TopSlab.value = float(config["Geometry"]["TopSlabThickness"]) * 25.4
        build_ele.BottomSlab.value = (
            float(config["Geometry"]["BottomSlabThickness"]) * 25.4
        )
        build_ele.Wall.value = float(config["Geometry"]["WallThickness"]) * 25.4
        build_ele.Haunch.value = float(config["Geometry"]["Haunch"]) * 25.4

        build_ele.A100Size.value = float(config["A100"]["Size"])
        build_ele.A100Spacing.value = float(config["A100"]["Spacing"]) * 25.4
        build_ele.A200Size.value = float(config["A200"]["Size"])
        build_ele.A200Spacing.value = float(config["A200"]["Spacing"]) * 25.4
        build_ele.A300Size.value = float(config["A300"]["Size"])
        build_ele.A300Spacing.value = float(config["A300"]["Spacing"]) * 25.4
        build_ele.A400Size.value = float(config["A400"]["Size"])
        build_ele.A400Spacing.value = float(config["A400"]["Spacing"]) * 25.4
        build_ele.A1Size.value = float(config["A1"]["Size"])
        build_ele.A1Spacing.value = float(config["A1"]["Spacing"]) * 25.4
        build_ele.A2Size.value = float(config["A2"]["Size"])
        build_ele.A2Spacing.value = float(config["A2"]["Spacing"]) * 25.4
        build_ele.B1Size.value = float(config["B1"]["Size"])
        build_ele.B1Spacing.value = float(config["B1"]["Spacing"]) * 25.4
        build_ele.B2Size.value = float(config["B2"]["Size"])
        build_ele.B2Spacing.value = float(config["B2"]["Spacing"]) * 25.4
        build_ele.C1Size.value = float(config["C1"]["Size"])
        build_ele.C1Spacing.value = float(config["C1"]["Spacing"]) * 25.4
        build_ele.C100Size.value = float(config["C100"]["Size"])
        build_ele.C100Spacing.value = float(config["C100"]["Spacing"]) * 25.4
        build_ele.C200Size.value = float(config["C200"]["Size"])
        build_ele.C200Spacing.value = float(config["C200"]["Spacing"]) * 25.4

        print("update complete")
        return True

    elif event_id == 2000:

        print("save requested")

        if build_ele.FileName.value == "Select file":
            from tkinter import filedialog

            root = tk.Tk()
            root.withdraw()
            # file_path = filedialog.askopenfilename(defaultextension='.aec', filetypes=[('aec file','*.aec'), ('All files','*.*')])
            file_path = filedialog.asksaveasfilename(
                defaultextension=".aec",
                filetypes=[("aec file", "*.aec"), ("All files", "*.*")],
            )
            build_ele.FileName.value = file_path

        import configparser

        config = configparser.ConfigParser()
        config["Geometry"] = {
            "Span": build_ele.Span.value / 25.4,
            "Length": build_ele.Length.value / 25.4,
            "Height": build_ele.Height.value / 25.4,
            "TopSlabThickness": build_ele.Slab.value / 25.4,
            "BottomSlabThickness": build_ele.BottomSlab.value / 25.4,
            "WallThickness": build_ele.Wall.value / 25.4,
            "Haunch": build_ele.Haunch.value / 25.4,
        }

        config["A100"] = {
            "Size": build_ele.A100Size.value,
            "Spacing": build_ele.A100Spacing.value / 25.4,
        }
        config["A200"] = {
            "Size": build_ele.A200Size.value,
            "Spacing": build_ele.A200Spacing.value / 25.4,
        }
        config["A300"] = {
            "Size": build_ele.A300Size.value,
            "Spacing": build_ele.A300Spacing.value / 25.4,
        }
        config["A400"] = {
            "Size": build_ele.A400Size.value,
            "Spacing": build_ele.A400Spacing.value / 25.4,
        }
        config["A1"] = {
            "Size": build_ele.A1Size.value,
            "Spacing": build_ele.A1Spacing.value / 25.4,
        }
        config["A2"] = {
            "Size": build_ele.A2Size.value,
            "Spacing": build_ele.A2Spacing.value / 25.4,
        }
        config["B1"] = {
            "Size": build_ele.B1Size.value,
            "Spacing": build_ele.B1Spacing.value / 25.4,
        }
        config["B2"] = {
            "Size": build_ele.B2Size.value,
            "Spacing": build_ele.B2Spacing.value / 25.4,
        }
        config["C1"] = {
            "Size": build_ele.C1Size.value,
            "Spacing": build_ele.C1Spacing.value / 25.4,
        }
        config["C100"] = {
            "Size": build_ele.C100Size.value,
            "Spacing": build_ele.C100Spacing.value / 25.4,
        }
        config["C200"] = {
            "Size": build_ele.C200Size.value,
            "Spacing": build_ele.C200Spacing.value / 25.4,
        }

        with open(build_ele.FileName.value, "w") as configfile:
            config.write(configfile)

        return True

    elif event_id == 3000:

        print("file selection requested")

        # create and show open file dialog
        from tkinter import filedialog

        root = tk.Tk()
        root.withdraw()
        file_path = filedialog.askopenfilename(
            defaultextension=".aec",
            filetypes=[("aec file", "*.aec"), ("All files", "*.*")],
        )

        if file_path.lower().endswith((".aec")):
            build_ele.FileName.value = file_path

    elif event_id == 4000:
        print("event fired: ", event_id)
        webbrowser.open(box_culvert_youtube)  # noqa: F405
        return True
    elif event_id == 5000:
        print("event fired: ", event_id)
        webbrowser.open(
            "mailto:"
            + email_address  # noqa: F405
            + "?subject="
            + email_subject  # noqa: F405
            + APP_name  # noqa: F405
            + " "
            + box_culvert_version  # noqa: F405
            + "&body="
            + email_body  # noqa: F405
        )
        return True

    else:
        print("unknown event id ", event_id)

    return False
