
import math

import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements

import StdReinfShapeBuilder.ProfileReinfShapeBuilder as ProfileShapeBuilder

import NemAll_Python_Reinforcement as AllplanReinf
import StdReinfShapeBuilder.GeneralReinfShapeBuilder as GeneralShapeBuilder
import StdReinfShapeBuilder.LinearBarPlacementBuilder as LinearBarBuilder
import StdReinfShapeBuilder.MeshPlacementBuilder as MeshPlacementBuilder
from StdReinfShapeBuilder.ConcreteCoverProperties import ConcreteCoverProperties
from StdReinfShapeBuilder.ReinforcementShapeProperties import ReinforcementShapeProperties
from StdReinfShapeBuilder.RotationAngles import RotationAngles
from PythonPart import View2D3D, PythonPart

from ..Manhole.ManholeFunc import *
from ..Manhole.Holes import *
from ..Manhole.ManholePart_AssoView import AssoView
from ..Manhole.ManholeEnums import ePartConnectionType


class ManholePart:
    """Base class for manhole parts classes"""

    def __init__(self, doc, manhole, base_pnt, height, with_reinf=True):
        """
        Constructor
        
        doc:        NemAll_Python_IFW_ElementAdapter.DocumentAdapter - input document
        manhole:    Manhole - ref to parent object
        base_pnt:   NemAll_Python_Geometry.Point3D - bottom center point for manhole part
        height:     float - height of manhole part
        """

        self.model_ele_list = []
        self.reinf_ele_list = []
        self.doc = doc
        self.manhole = manhole

        # Geometry fields
        self.center = base_pnt
        self.height = height
        self.diameter = manhole.lower_diameter
        self.wall_thickness = manhole.wall_thickness
        self.with_reinf = with_reinf

        # Style fields
        self.com_prop = manhole.com_prop
        self.com_prop_axis = AllplanBaseElements.CommonProperties()
        self.com_prop_axis.HelpConstruction = True

        # Reinf Data
        self.step_ver = 100  # <- Default value even if no reinforcement
        if self.with_reinf:
            self.d_ver = self.manhole.build_ele.dVer.value
            self.step_ver = self.manhole.build_ele.StepVer.value
            self.d_hor = self.manhole.build_ele.dHor.value
            self.step_hor = self.manhole.build_ele.StepHor.value
            self.steel_grade = self.manhole.build_ele.SteelGrade.value
            self.concrete_grade = self.manhole.build_ele.ConcrGrade.value

            self.cover = self.manhole.build_ele.Cover.value
            self.cover_tor_start = self.manhole.build_ele.BarCoverStart.value
            self.cover_tor_end = self.manhole.build_ele.BarCoverEnd.value
            self.cover_bot = self.manhole.build_ele.CoverBot.value  # Rings Placement cover
            self.cover_top = self.manhole.build_ele.CoverTop.value  # Rings Placement cover
            self.min_bar_len = 100  # <-- TODO This mock is minimal clear bar length
            self.basic_vert_shape = None

            if self.manhole.reinf_mode == 1:
                # self.mesh_group = self.manhole.build_ele.ReinfMeshGroup1.value
                self.mesh_type = self.manhole.build_ele.ReinfMeshType1.value
                self.mesh_bending_dir = self.manhole.build_ele.MeshBendingDir.value

        self.body_geo = None
        self.holes = []

        # views
        self.views = []

    def create(self):
        """
        Main creation method
        """
        body_ele = self.create_body()
        self.model_ele_list.append(body_ele)
        if self.with_reinf and self.manhole.reinf_mode == 0:
            self.create_reinforcement()
        if self.with_reinf and self.manhole.reinf_mode == 1:
            self.create_mesh_reinforcement()

    def create_joint(self, asBody = True):
        """
        Joint geometry creation
        :param asBody:      bool -  creation mode
        :return:            BRep3D body if asBody is True, else BRep3D surface
        """

        joint_profile = self.prepare_joint_profile()
        axis_line = AllplanGeo.Line3D(self.center, self.center + AllplanGeo.Vector3D(0, 0, self.height))
        axis = AllplanGeo.Axis3D(axis_line)
        err, tooth_down = AllplanGeo.CreateRevolvedBRep3D(joint_profile, axis, AllplanGeo.Angle(2*math.pi), asBody, 0)
        return tooth_down

    def create_joint_surf(self):
        """
        Create joint surface (for joint visibility during hidden lines calculation)
        :return:        NemAll_Python_Geometry.Brep3D - surface of joint
        """
        joint_width_bot = self.wall_thickness - self.manhole.joint_length - self.manhole.joint_slope

        poly = AllplanGeo.Polyline3D()
        if self.manhole.joint_type == ePartConnectionType.INT:
            poly += AllplanGeo.Point3D(self.diameter*0.5, 0, self.center.Z + self.height)
            poly += AllplanGeo.Point3D(self.diameter * 0.5 + self.manhole.joint_length, 0, self.center.Z + self.height)
            poly += AllplanGeo.Point3D(self.diameter * 0.5 + self.manhole.joint_length + self.manhole.joint_slope,
                                       0,
                                       self.center.Z + self.height - self.manhole.joint_depth)
            poly += AllplanGeo.Point3D(self.diameter*0.5 + self.wall_thickness, 0,
                                       self.center.Z + self.height - self.manhole.joint_depth)
        elif self.manhole.joint_type == ePartConnectionType.EXT:
            poly += AllplanGeo.Point3D(self.diameter*0.5, 0, self.center.Z + self.height - self.manhole.joint_depth)
            poly += AllplanGeo.Point3D(self.diameter * 0.5 + joint_width_bot, 0,
                                       self.center.Z + self.height - self.manhole.joint_depth)
            poly += AllplanGeo.Point3D(self.diameter * 0.5 + joint_width_bot + self.manhole.joint_slope, 0,
                                       self.center.Z + self.height)
            poly += AllplanGeo.Point3D(self.diameter * 0.5 + self.wall_thickness, 0, self.center.Z + self.height )

        else:
            poly += AllplanGeo.Point3D(self.diameter * 0.5, 0, self.center.Z + self.height - self.manhole.joint_depth)
            poly += AllplanGeo.Point3D(self.diameter * 0.5 + self.manhole.joint_length, 0,
                                       self.center.Z + self.height - self.manhole.joint_depth)
            poly += AllplanGeo.Point3D(self.diameter * 0.5 + self.manhole.joint_length + self.manhole.joint_slope, 0,
                                       self.center.Z + self.height)

            dx = self.wall_thickness - 2* self.manhole.joint_slope - 2*self.manhole.joint_length

            poly += AllplanGeo.Point3D(self.diameter * 0.5 + self.manhole.joint_length + self.manhole.joint_slope +dx, 0,
                                       self.center.Z + self.height)

            poly += AllplanGeo.Point3D((self.diameter * 0.5 + self.manhole.joint_length + self.manhole.joint_slope
                                        + dx + self.manhole.joint_slope),
                                       0,
                                       self.center.Z + self.height- self.manhole.joint_depth)
            poly += AllplanGeo.Point3D(self.diameter * 0.5 + self.wall_thickness,0,
                                       self.center.Z + self.height- self.manhole.joint_depth)

        axis_line = AllplanGeo.Line3D(self.center, self.center + AllplanGeo.Vector3D(0, 0, self.height))
        axis = AllplanGeo.Axis3D(axis_line)
        err, tooth_down = AllplanGeo.CreateRevolvedBRep3D([poly], axis, AllplanGeo.Angle(2*math.pi), False, 0)

        return tooth_down

    def create_pp(self, matrix=AllplanGeo.Matrix3D(), return_pp=True):
        """
        Object creation as PythonPart
        :param matrix:      NemAll_Python_Geometry.Matrix3D - object transformation matrix
        :param return_pp:   bool - creation mode
        :return:            PythonPart object if return_pp is true
        """
        views = [View2D3D(self.model_ele_list)]

        pythonpart = PythonPart(str(self.__class__.__name__),
                                parameter_list=self.manhole.build_ele.get_params_list(),
                                hash_value=self.manhole.build_ele.get_hash(),
                                python_file=self.manhole.build_ele.pyp_file_name,
                                reinforcement=self.reinf_ele_list,
                                matrix=matrix,
                                views=views)
        if return_pp:
            return pythonpart

        self.model_ele_list = pythonpart.create()
    
    def create_body(self, show_axis=True):
        """
        Method for concrete body creation
        :param show_axis:   bool - if true will create part axis as construction line
        :return:            NemAll_Python_BasisElements.ModelElement3D - concrete body
        """
        if show_axis:
            self.draw_axis_system()

        tube = self.create_tube()

        tooth_down = self.create_joint()

        #  Top joint
        err, self.body_geo = AllplanGeo.MakeSubtraction(tube, tooth_down)
        if err != AllplanGeo.eOK:
            return

        #  Bottom joint 
        tooth_down = AllplanGeo.Move(tooth_down, AllplanGeo.Vector3D(0, 0, -self.height))

        err, self.body_geo = AllplanGeo.MakeUnion(self.body_geo, tooth_down)
        if err != AllplanGeo.eOK:
            return

        # Add surf  for correct section calculation
        # tooth_down_surf = self.create_joint_surf()
        # self.model_ele_list.append(AllplanBasisElements.ModelElement3D(self.com_prop, tooth_down_surf))

        #  Holes
        self.add_holes()

        if self.manhole.convert_to_solid:
            _, self.body_geo = AllplanGeo.CreatePolyhedron(self.body_geo, AllplanGeo.ApproximationSettings(
                AllplanGeo.eApproximationSettingsType.ASET_BREP_TESSELATION, self.manhole.approximation))

        
        return AllplanBasisElements.ModelElement3D(self.com_prop, self.body_geo)

    def add_holes(self):
        """
        Checking whether a hole should be added to a part
        :return:
        """
        for hole in self.manhole.holes_list:
            try:
                # assert isinstance(hole, RoundHole)
                neg_volume = hole.geometry_object
                if AllplanGeo.Intersecting(self.body_geo, neg_volume):
                    err, self.body_geo = AllplanGeo.MakeSubtraction(self.body_geo, neg_volume)
                    self.holes.append(hole)
            except WrongParameterException as exc:
                print(exc.msg)
                print(f"Hole object:\n{hole}was not created!")
                continue

    def create_reinforcement(self):
        """
        Method for Reinforcement creation

        """
        if self.has_holes:
            self.reinf_ele_list += self.create_holed_cyl_reinf()
            self.reinf_ele_list += self.create_holed_rot_placement()
            return

        # basic cylinder shell reinforcement
        self.create_cyl_reinf()
        self.reinf_ele_list += self.create_rot_placement()

    def create_mesh_reinforcement(self):

        bend_dir = AllplanReinf.MeshBendingDirection.LongitudinalBars
        # if self.mesh_bending_dir == 'Cross':
        #     bend_dir = AllplanReinf.MeshBendingDirection.CrossBars

        shape = self.manhole.get_basic_mesh_shape(self.mesh_type, bend_dir)

        if shape.IsValid():
            value_list = [(shape, 0)]
            placement_list = []

            placement_start_point = self.center
            placement_end_point = self.center + AllplanGeo.Vector3D(0, 0, self.height - self.manhole.joint_depth)

            MeshPlacementBuilder.create_mesh_placement_by_points(value_list,
                                                                 placement_start_point,
                                                                 placement_end_point,
                                                                 get_position_number(self.doc),
                                                                 self.cover,
                                                                 self.cover,
                                                                 placement_list)

            self.reinf_ele_list.extend(placement_list)

    def draw_axis_system(self):
        """
        Creation of help axis

        """
        axis_line = AllplanGeo.Line3D(self.center, self.center + AllplanGeo.Vector3D(0, 0, self.height))
        self.model_ele_list.append(AllplanBasisElements.ModelElement3D(self.com_prop_axis, axis_line))
        
    def __repr__(self):
        """
        General object info
        """
        description = '<%s>\n' \
                      % (self.__class__.__name__,)

        return description

    def create_tube(self):
        """
        Creation of 3d tube
        :return:        NemAll_Python_Geometry.BRep3D objects - geometry object
        """
        return create_tube(self.center, self.diameter, self.height, self.wall_thickness)

    def prepare_joint_profile(self, isClosed=True):
        """
        Creates joint basic Polylines
        :param isClosed:        creation mode. If true result polylines are closed
        :return:                list - list of NemAll_Python_Geometry.Polyline3D objects
        """

        joint_width_bot = self.wall_thickness - self.manhole.joint_length - self.manhole.joint_slope
        joint_width_top = self.wall_thickness - self.manhole.joint_length

        poly = AllplanGeo.Polyline3D()
        profiles = []
        z_position = self.center.Z + self.height - self.manhole.joint_depth
        if self.manhole.joint_type == ePartConnectionType.INT:
            poly += AllplanGeo.Point3D(0, 0, 0)
            poly += AllplanGeo.Point3D(joint_width_bot, 0, 0)
            poly += AllplanGeo.Point3D(joint_width_bot, 0, self.manhole.joint_depth)
            poly += AllplanGeo.Point3D(joint_width_bot-joint_width_top, 0, self.manhole.joint_depth)
            if isClosed:
                poly += AllplanGeo.Point3D(0, 0, 0)
            # move to final position
            poly = AllplanGeo.Move(
                poly,
                AllplanGeo.Vector3D(0.5*self.diameter + self.manhole.joint_length + self.manhole.joint_slope,
                                    0,
                                    z_position)
            )

            profiles.append(poly)

        elif self.manhole.joint_type == ePartConnectionType.EXT:
            poly += AllplanGeo.Point3D(0, 0, 0)
            poly += AllplanGeo.Point3D(joint_width_bot, 0, 0)
            poly += AllplanGeo.Point3D(joint_width_top, 0,  self.manhole.joint_depth)
            poly += AllplanGeo.Point3D(0, 0,  self.manhole.joint_depth)
            if isClosed:
                poly += AllplanGeo.Point3D(0, 0, 0)
            # move to final position
            poly = AllplanGeo.Move(
                poly,
                AllplanGeo.Vector3D(self.diameter*0.5,
                                    0,
                                    z_position)
            )

            profiles.append(poly)

        else:
            # Symmetry
            poly += AllplanGeo.Point3D(0, 0, 0)
            poly += AllplanGeo.Point3D(self.manhole.joint_length, 0, 0)
            poly += AllplanGeo.Point3D(self.manhole.joint_length + self.manhole.joint_slope,
                                       0,
                                       self.manhole.joint_depth)
            poly += AllplanGeo.Point3D(0, 0, self.manhole.joint_depth)
            if isClosed:
                poly += AllplanGeo.Point3D(0, 0, 0)

            mir_plane = AllplanGeo.Plane3D(AllplanGeo.Point3D(self.wall_thickness*0.5, 0, 0),
                                           AllplanGeo.Vector3D(-1, 0, 0))
            poly2 = AllplanGeo.Mirror(poly, mir_plane)

            profiles.extend([poly, poly2])

            for i in range(len(profiles)):
                profiles[i] = AllplanGeo.Move(profiles[i],
                                              AllplanGeo.Vector3D(self.diameter * 0.5,
                                                                  0,
                                                                  z_position)
                                              )

        return profiles

    def create_cyl_reinf(self):
        """
        cylinder shell reinforcement with horizontal rings
        :return:
        """
        self.reinf_ele_list += self.__create_circular_placement()  # Horizontal Bars

    def __prepare_bar_split_data(self):
        """
        Helper method of arc splitting calculation
        :return:        arc,      - NemAll_Python_Geometry.Arc3D object
                        split_cnt - int count of splitting points
        """
        start_angle = AllplanGeo.Angle.DegToRad(0)
        end_angle = AllplanGeo.Angle.DegToRad(360)
        delta_angle = AllplanGeo.Angle.DegToRad(360)

        d = self.diameter + 2 * self.cover + self.d_ver

        # arc split count
        p_cnt = int(0.5 * delta_angle * d / self.step_hor) + 1

        arc = AllplanGeo.Arc3D(AllplanGeo.Point3D(0, 0, self.center.Z),
                               d * 0.5,
                               d * 0.5,
                               start_angle,
                               end_angle,
                               True)
        return arc, p_cnt

    def create_rot_placement(self, ext_start=None):
        """
        Simple rotational placement if no holes in manhole part
        :param ext_start:       float - extension of reinforcement shape at bottom point
        :return:                NemAll_Python_Reinforcement.BarPlacement - rotational placement.
        """

        line = AllplanGeo.Line3D(AllplanGeo.Point3D(),
                                 AllplanGeo.Point3D(0, 0, self.height - self.manhole.joint_depth))
        shape = self.__create_linear_shape_from_3dline(line, ext_start)
        rot_angle = AllplanGeo.Angle()

        bar_cnt = int(math.pi * self.diameter // self.step_ver) + 1
        rot_angle.Deg = 360.0 / bar_cnt
        rot_axis = AllplanGeo.Line3D(AllplanGeo.Point3D(0, 0, self.center.Z),
                                     AllplanGeo.Point3D(0, 0, self.center.Z + self.diameter))
        rot_placement = AllplanReinf.BarPlacement(get_position_number(self.doc), bar_cnt, rot_axis, rot_angle, shape)
        transz = 0 if ext_start is None else -ext_start
        rot_placement.Move(AllplanGeo.Vector3D(0, 0, self.center.Z + transz))

        return [rot_placement]

    def __create_linear_shape_from_3dline(self, input_line3d, ext_start=None):
        """
        Method creates linear bar shape from given line
        :param input_line3d:   NemAll_Python_Geometry.Line3D
        :param ext_start:      float - extension of reinforcement shape at bottom point
        :return:               NemAll_Python_Reinforcement.BendingShape
        """
        assert isinstance(input_line3d, AllplanGeo.Line3D)
        bar_line = AllplanGeo.Line3D(input_line3d)
        if ext_start:
            bar_line.TrimStart(-ext_start)

        shape_props = ReinforcementShapeProperties.rebar(self.d_ver,
                                                         5,
                                                         self.steel_grade,
                                                         self.concrete_grade,
                                                         AllplanReinf.BendingShapeType.LongitudinalBar)

        bar_len = bar_line.GetVector().GetLength()
        model_angles = RotationAngles(0, -90, 0)
        cov_props = ConcreteCoverProperties.left_right_bottom(self.cover_tor_start,
                                                              self.cover_tor_end,
                                                              0.5*self.diameter + self.cover)
        shape = GeneralShapeBuilder.create_longitudinal_shape_with_hooks(bar_len,
                                                                         model_angles,
                                                                         shape_props,
                                                                         cov_props,
                                                                         -1,
                                                                         -1)
        return shape

    def create_holed_cyl_reinf(self):
        """
        Method for creating reinforcing bars in the case of holes in the cylinder walls

        :return:
        """
        # get distance between reinforcement bars
        fact_bar_dist = self.__calc_fact_bar_dist()

        # list for calculated reinforcement placements
        placement_order = []

        # data struct for reinforcement placements
        # placement_dict = {'type': 'basic',    <-- arc profile: 'basic' is standard ring shape
        #                   'bars_count': 0,    <-- bar_count in the placement
        #                   'start_height': 0}  <-- height of axis line of the first bar in the placement

        # Placement height of the first reinforcement ring
        cur_h = self.center.Z + self.cover_bot + self.d_hor*0.5
        while cur_h < self.center.Z + self.height - self.manhole.joint_depth:

            # For accurate calculation we have to find intersection of actual reinforcement bar axis
            # and BRep hole volume
            actual_reinf_ring_diameter = self.diameter + 2*self.cover + 2*self.d_ver + self.d_hor
            brep_circle = self.__get_closed_circle_brep(cur_h, actual_reinf_ring_diameter)

            # Search intersection with holes
            res, surf = self.__search_intersections(brep_circle)

            if not res:
                # self.model_ele_list.append(AllplanBasisElements.ModelElement3D(self.com_prop, brep_circle))
                if not placement_order or placement_order[-1]['type'] != 'basic':
                    placement_dict = {'type': 'basic',
                                      'bars_count': 1,
                                      'start_height': cur_h}
                    placement_order.append(placement_dict)
                else:
                    placement_order[-1]['bars_count'] += 1

                cur_h += fact_bar_dist
                continue

            # If one or more intersections are found - extract arcs from subtracted BRep
            cuted_arcs = self.__search_arc_edge(surf)
            placement_dict = {'type': cuted_arcs,
                              'bars_count': 1,
                              'start_height': cur_h}
            placement_order.append(placement_dict)

            cur_h += fact_bar_dist
        # End while
        reinforcement = []
        for pl_dict in placement_order:
            if pl_dict['type'] == 'basic':
                start_h = pl_dict['start_height'] - 0.5*self.d_hor
                end_h = start_h + (pl_dict['bars_count'] - 1)*fact_bar_dist + self.d_hor +1

                placement = \
                    LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                        get_position_number(self.doc),
                        self.manhole.get_basic_reinf_ring_shape(),
                        AllplanGeo.Point3D(0, 0, start_h),
                        AllplanGeo.Point3D(0, 0, end_h),
                        0,
                        0,
                        fact_bar_dist,
                        start_end_rule=LinearBarBuilder.StartEndPlacementRule.AdditionalCoverRight)
                reinforcement.append(placement)

            # if cuted arc shape needed
            else:
                for profil in self.create_ring_profile(pl_dict['type']):
                    shape = self.create_cut_arc_shape(profil)
                    placement = self.__create_separate_placement(shape, pl_dict['start_height'])
                    if placement:
                        reinforcement.append(placement)

        return reinforcement

    def create_holed_rot_placement(self, ext_start=None):
        """
        rotational placement in the case of holes in the cylinder walls
        :param ext_start:       float - extension of reinforcement shape at bottom point
        :return:                list - list of NemAll_Python_Reinforcement.BarPlacement objects
        """
        # prepare data for reinforcement coordinates search
        arc, p_cnt = self.__prepare_bar_split_data()

        # get bar placement points and angles
        points, angles = split_arc3d_by_count(arc, p_cnt, 0.0)

        # Create holes geometry
        holes_geo = AllplanGeo.BRep3DList()
        try:
            for hole in self.holes_generator(self.manhole.holes_cover):
                holes_geo.append(hole)
        except WrongParameterException:
            print('bad_hole_geometry')

        if ext_start:
            add_cover = -ext_start
        else:
            add_cover = 0

        reinforcement = []
        for point, angle in zip(points, angles):

            divpointline = AllplanGeo.Line3D(point.X, point.Y, point.Z, point.X, point.Y + self.d_ver, point.Z)

            matrix = AllplanGeo.Matrix3D()
            matrix.Rotation(AllplanGeo.Line3D(AllplanGeo.Point3D(point.X, point.Y, point.Z),
                                              AllplanGeo.Point3D(point.X, point.Y, point.Z + 1000)),
                            angle)

            divpointline = AllplanGeo.Transform(divpointline, matrix)
            divpointline = AllplanGeo.Move(divpointline, AllplanGeo.Vector3D(0, 0, self.cover_tor_start))
            # Search intersections of bar plane and hole geometry
            # Prepare bar plane
            err, brep = BRep_by_base_and_height(
                divpointline,
                self.height - self.manhole.joint_depth - self.cover_tor_end - self.cover_tor_start)

            # Check current bar on intersecting width hole

            for hole_brep in holes_geo:
                if AllplanGeo.Intersecting(hole_brep, brep):
                    #  if at least one intersection exists - get intersection object
                    err, inters_result = AllplanGeo.MakeSubtraction(brep, holes_geo)

                    # search all possible vertical lines which X, Y coordinates are equal
                    # to current bar placement X, Y coordinates and
                    # create reinforcement from lines

                    for line in extract_vert_lines_by_coords(inters_result, point.X, point.Y):
                        if round(line.GetEndPoint().Z, 6) == round(self.center.Z + self.cover_tor_start, 6):
                            reinforcement.extend(
                                    self.create_reinf_from_line(line, 0, add_cover, self.min_bar_len))
                        elif round(line.GetStartPoint().Z, 6) == round(self.center.Z + self.cover_tor_start, 6):
                            reinforcement.extend(
                                    self.create_reinf_from_line(line, 0, add_cover, self.min_bar_len))
                        else:
                            reinforcement.extend(
                                    self.create_reinf_from_line(line, 0, 0, self.min_bar_len))
                    break

            else:  # If no intersections - add whole length line
                line = AllplanGeo.Line3D(point.X, point.Y, point.Z,
                                         point.X, point.Y, point.Z + (self.height - self.manhole.joint_depth))
                if ext_start:
                    line.TrimStart(-ext_start)
                reinforcement.extend(self.create_reinf_from_line(line,
                                                                 self.cover_tor_start,
                                                                 self.cover_tor_end,
                                                                 self.min_bar_len))

        return reinforcement

    def create_reinf_from_line(self, line, cover_bot, cover_top, min_bar_len=90, shape_type = AllplanReinf.BendingShapeType.Freeform):
        """
        Creation of reinforcement placement from given line and trimming parameters
        :param line:            NemAll_Python_Geometry.Line3D - axis of reinforcement bar
        :param cover_bot:       float - trim distance from bottom
        :param cover_top:       float - trim distance from top
        :param shape_type:      NemAll_Python_Reinforcement.BendingShapeType - shape type for repairing bug in 2021 Allplan
        :param min_bar_len:     float - min possible bar length
        :return:                list - list of NemAll_Python_Reinforcement.BarPlacement objects
        """
        profile = AllplanGeo.Polyline3D()
        bendling_roller_list = AllplanUtil.VecDoubleList()
        reinforcement = []

        if line.GetVector().GetLength() < cover_bot + cover_top:
            return reinforcement

        # Swapping top, bot z coordinates
        if line.GetStartPoint().Z > line.GetEndPoint().Z:
            line.GetStartPoint().Z, line.GetEndPoint().Z = line.GetEndPoint().Z, line.GetStartPoint().Z

        line.TrimStart(cover_bot)
        line.TrimEnd(cover_top)

        if line.GetVector().GetLength() < min_bar_len:
            return reinforcement

        profile += line
        shape = self.get_shape_from_line(line, self.d_ver, shape_type)

        reinforcement.append(AllplanReinf.BarPlacement(get_position_number(self.doc), 1, AllplanGeo.Vector3D(), AllplanGeo.Point3D(),
                                                       AllplanGeo.Point3D(), shape))
        return reinforcement

    def get_shape_from_line(self, line, d, bend_type = AllplanReinf.BendingShapeType.LongitudinalBar):
        """
        Method creates bar shape from given line and bar diameter
        :return:        NemAll_Python_Reinforcement.BendingShape - bending shape
        """
        profile = AllplanGeo.Polyline3D()
        bendling_roller_list = AllplanUtil.VecDoubleList()

        profile += line
        brf = get_bending_roller(self.steel_grade, d)
        for _ in range(profile.Count()):
            bendling_roller_list.append(brf)

        shape = AllplanReinf.BendingShape(profile,
                                          bendling_roller_list,
                                          d,
                                          self.steel_grade,
                                          self.concrete_grade,
                                          bend_type)
        return shape

    def create_ring_profile(self, arcs_list):
        """
        Calculation of profiles for cut reinforcement rings from given arcs list
        :param arcs_list:       list - list with NemAll_Python_Geometry.Arc3D objects
        :return:                iterator - NemAll_Python_Geometry.Polyline3D objects
        """
        for arc3D in arcs_list:
            assert isinstance(arc3D, AllplanGeo.Arc3D)
            arc = AllplanGeo.Arc2D(
                AllplanGeo.Point2D(),       # center
                arc3D.GetMinorRadius(),     # minor
                arc3D.GetMajorRadius(),     # major
                0,                          # rotation angle
                AllplanGeo.Angle.Get(arc3D.GetStartAngle()),      # start angle
                AllplanGeo.Angle.Get(arc3D.GetEndAngle()),      # delta angle
                arc3D.IsCounterClockwise()  # counterclockwise
            )

            path = AllplanGeo.Path2D()
            path += arc

            circumference = 2*AllplanGeo.Angle.Get(arc3D.GetDeltaAngle()) * arc3D.GetMinorRadius()

            division = AllplanGeo.DivisionPoints(path,
                                                 4*circumference/AllplanGeo.Angle.GetDeg(arc3D.GetDeltaAngle()),
                                                 2)  # <-- tolerance

            points = division.GetPoints()

            profil = AllplanGeo.Polyline3D()
            profil += AllplanGeo.Point3D(arc.GetStartPoint().X, arc.GetStartPoint().Y, 0.0)
            for i in range(len(points)-1):
                profil += AllplanGeo.Point3D(points[i].X, points[i].Y, 0.0)
            profil += AllplanGeo.Point3D(arc.GetEndPoint().X, arc.GetEndPoint().Y, 0.0)

            yield profil

    def create_cut_arc_shape(self, profil):
        """
        Creates bar shape from given profile (NemAll_Python_Geometry.Polyline3D).
        :param profil:      NemAll_Python_Geometry.Polyline3D - profile for bending shape creation.
        :return:            NemAll_Python_Reinforcement.BendingShape - created shape from given profile.
        """
        shape_props = ReinforcementShapeProperties.rebar(self.d_hor,
                                                         get_bending_roller(self.steel_grade, self.d_hor),
                                                         self.steel_grade,
                                                         self.concrete_grade,
                                                         AllplanReinf.BendingShapeType.CircleStirrup)
        # define shape
        shape = ProfileShapeBuilder.create_profile_stirrup(profil,
                                                           AllplanGeo.Matrix3D(),
                                                           shape_props,
                                                           0,  # For accuracy set cover to zero
                                                           AllplanReinf.StirrupType.FullCircle)

        return shape

    def __create_separate_placement(self, shape, height):
        """
        Helper method for single placement of circular bar
        :param shape:       NemAll_Python_Reinforcement.BendingShape - shape for placement
        :param height:      float - height of placement
        :return:            NemAll_Python_Reinforcement.BarPlacement - bar placement
        """
        start_h = height - 0.5*self.d_hor
        end_h = start_h + self.d_hor + 1
        if shape.IsValid():
            return \
                LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                    get_position_number(self.doc),
                    shape,
                    AllplanGeo.Point3D(0, 0, start_h),
                    AllplanGeo.Point3D(0, 0, end_h),
                    0,
                    0,
                    self.d_hor + 1,
                    start_end_rule=LinearBarBuilder.StartEndPlacementRule.AdditionalCoverRight)

    def __create_circular_placement(self):
        """
        Helper method for linear placement of basic circular bar
        :return: NemAll_Python_Reinforcement.BarPlacement - bar placement
        """
        shape = self.manhole.get_basic_reinf_ring_shape()

        placement_start_point = self.center
        placement_end_point = self.center + AllplanGeo.Vector3D(0, 0, self.height - self.manhole.joint_depth)

        reinforcement = []
        if shape.IsValid():
            placement = \
                LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                    get_position_number(self.doc),
                    shape,
                    placement_start_point,
                    placement_end_point,
                    self.cover_bot,
                    self.cover_top,
                    self.step_hor,
                    start_end_rule=LinearBarBuilder.StartEndPlacementRule.AdaptDistance)

            reinforcement.append(placement)
        return reinforcement

    def __calc_fact_bar_dist(self):
        """
        The method returns the actual distance between bars calculated
        by analogy with the method of placement 'create_linear_bar_placement_from_to_by_dist'
        :return:        float - actual bar distance value
        """
        clear_pl_lenght = self.height - self.cover_bot - self.cover_top - self.manhole.joint_depth - self.d_hor
        if clear_pl_lenght % self.step_hor != 0:
            bar_interval_count = clear_pl_lenght//self.step_hor + 1
        else:
            bar_interval_count = clear_pl_lenght // self.step_hor

        if bar_interval_count > 0:
            fact_dist = clear_pl_lenght / bar_interval_count
            return fact_dist

    def __get_closed_circle_brep(self, center_h, d):
        """
        Helper method returns a BRep circle at the specified height with the specified diameter
        :param center_h:  double - height of circle center,
        :param d:         double - circle diameter.
        :return:          NemAll_Python_Geometry.BRep3D - planar circle.
        """
        # ------------------------ closed arc brep
        center = AllplanGeo.Point3D(0., 0., center_h)
        curve = AllplanGeo.Arc3D(center, 0.5*d, 0.5*d, 0., 2 * math.pi)

        err, brep = AllplanGeo.CreatePlanarBRep3D(curve)
        if err == AllplanGeo.eOK:
            return brep

    def __search_intersections(self, surf):
        """
        The method searches for all possible intersections of profile rings with holes.

        :param surf:       NemAll_Python_Geometry.BRep3D - planar circle.
        :return:           bool - intersection_result,
                           NemAll_Python_Geometry.BRep3D - planar BRep3D surface.
        """
        intersection_result = False

        # prepare structure for intersecting breps
        negative_breps = AllplanGeo.BRep3DList()

        # search all possible intersections
        try:
            for brep in self.holes_generator(self.manhole.holes_cover):
                #  if not intersect --> continue search
                if not AllplanGeo.Intersecting(surf, brep):
                    continue
                #  if intersection found add brep to list
                negative_breps.append(brep)
        except WrongParameterException as exc:
            print('EXCEPTION OCCURS: ' + exc.msg)

        if len(negative_breps) > 0:
            intersection_result = True
            err, surf = AllplanGeo.MakeSubtraction(surf, negative_breps)

        return intersection_result, surf

    def holes_generator(self, cover=None):
        """
        Generator method extracts geometry from Hole object.
        :param cover:       float - if cover is not None generator returns clear geo for reinforcement cut.
        :return:            iterator - NemAll_Python_Geometry.BRep3D objects.
        """
        if not cover:
            for hole in self.holes:
                yield hole.geometry_object
        else:
            for hole in self.holes:
                yield hole.get_hole_geo_with_cover(cover)

    def __search_arc_edge(self, brep):
        """
        Method returns a list of arcs for given planar BRep3D.
        :param brep:    NemAll_Python_Geometry.BRep3D - planar BRep3D geometry.
        :return:        list - list of NemAll_Python_Geometry.Arc3d objects or empty list if no arcs found.
        """

        arcs_list = []
        assert isinstance(brep, AllplanGeo.BRep3D)
        for face in range(brep.GetFaceCount()):
            err, face_boundary_curves = brep.GetFaceBoundaryCurves(face)
            if err == AllplanGeo.eOK:
                for i in range(len(face_boundary_curves)):
                    path_obj = face_boundary_curves[i]
                    # print(path_obj)
                    arcs_list += self.__get_arc_from_path(path_obj)
        return arcs_list

    def __get_arc_from_path(self, path_obj):
        """
        Helper method extracts a 3D arcs from a path object.
        :param path_obj:        NemAll_Python_Geometry.Path3D - object.
        :return:                list - list of NemAll_Python_Geometry.Arc3d objects or empty list if no arcs found.
        """
        assert isinstance(path_obj, AllplanGeo.Path3D)
        arcs_list = []
        for i in range(path_obj.Count()):
            # if geo is not an arc - skip
            geo = path_obj.GetElement(i)
            if not isinstance(geo, AllplanGeo.Arc3D):
                continue

            # if arc - add to results
            arcs_list.append(geo)

        return arcs_list

    def create_view(self, base_pnt):
        """
        Add associative section to view elements list.
        :param base_pnt:        NemAll_Python_Geometry.Point2D - Base point for section.
        :return:                float - asso view height coordinate in 2D.
        """
        asso = AssoView(self, base_pnt)
        sec, top_coord = asso.get_asso()
        self.views.append(sec)

        return top_coord + self.manhole.joint_depth

    def get_section_body(self):
        """
        Section body creation
        :return:        NemAll_Python_Geometry.Polyhedron3D - box - section body.
        """
        dist = self.sect_dist_parameter()
        return AllplanGeo.Polyhedron3D.CreateCuboid(
            AllplanGeo.Point3D(-dist, 0, self.center.Z),
            AllplanGeo.Point3D(dist, 0.5*dist, self.center.Z + self.height)
        )

    def get_clipping_path(self, sec_depth=None):
        """
        Clipping path creation
        :return:         NemAll_Python_Geometry.Polyline2D - clipping path.
        """
        dist = self.sect_dist_parameter()
        if sec_depth is None:
            sec_depth = dist
        section_path = AllplanGeo.Polyline2D()
        section_path += AllplanGeo.Point2D(-dist, 0)
        section_path += AllplanGeo.Point2D(dist, 0)
        section_path += AllplanGeo.Point2D(dist, sec_depth)
        section_path += AllplanGeo.Point2D(-dist, sec_depth)
        section_path += AllplanGeo.Point2D(-dist, 0)

        return section_path

    def get_min_max_level(self):
        """
        Get min and max Z coordinate of the part
        :return:        float - min Z coordinate,
                        float - max Z coordinate.
        """
        min = self.center.Z - self.manhole.joint_depth
        max = self.center.Z + self.height
        return min, max

    def sect_dist_parameter(self):
        """
        Get section half widt
        :return:        float - section half width for part.
        """
        return 0.5*self.diameter + self.wall_thickness + 100

    def get_width(self):
        """
        Get full width of the part
        :return:        float - full width of the part.
        """
        return self.diameter + 2*self.wall_thickness

    def get_dim_points_z(self):
        """
        Creation of dimension points list for the part's vertical dimension chain
        :return:        NemAll_Python_Geometry.Point3DList() - list of dimension points
        """
        dim_points_z = AllplanGeo.Point3DList()

        dim_points_z.append(AllplanGeo.Point3D(-0.5*self.diameter - self.wall_thickness,
                                               self.center.Y,
                                               self.center.Z))
        dim_points_z.append(AllplanGeo.Point3D(-0.5*self.diameter - self.wall_thickness,
                                               self.center.Y,
                                               self.center.Z + self.height))

        return dim_points_z

    def get_dim_points_x(self):
        """
        Creation of dimension points list for the part's horizontal dimension chain
        :return:        NemAll_Python_Geometry.Point3DList() - list of dimension points
        """
        dim_points_x = AllplanGeo.Point3DList()

        base_z = self.center.Z - self.manhole.joint_depth
        dim_points_x.append(AllplanGeo.Point3D(-0.5*self.diameter - self.wall_thickness,
                                               self.center.Y,
                                               base_z))
        dim_points_x.append(AllplanGeo.Point3D(-0.5 * self.diameter,
                                               self.center.Y,
                                               base_z))
        dim_points_x.append(AllplanGeo.Point3D(0.5 * self.diameter,
                                               self.center.Y,
                                               base_z))
        dim_points_x.append(AllplanGeo.Point3D(0.5*self.diameter + self.wall_thickness,
                                               self.center.Y,
                                               base_z))

        return dim_points_x

    @property
    def has_holes(self):
        if len(self.holes) > 0:
            return True
        else:
            return False


class ManholeRiser(ManholePart): 

    def __init__(self, doc, manhole, base_pnt, height, with_reinf=True):
        """
        Constructor
        
        doc:        NemAll_Python_IFW_ElementAdapter.DocumentAdapter - input document
        manhole:    Manhole - ref to parent object
        base_pnt:   NemAll_Python_Geometry.Point3D - bottom center point for manhole part
        height:     float - height of manhole part
        """
        super().__init__(doc, manhole, base_pnt, height, with_reinf)

    def create_view(self, base_pnt):
        """
        Add associative section to view elements list.
        :param base_pnt:        NemAll_Python_Geometry.Point2D - Base point for section.
        :return:                float - asso view height coordinate in 2D.
        """
        top_coord = super().create_view(base_pnt)
        return top_coord

    def __repr__(self):
        """
        General object info
        """
        description = '<%s>\n' \
                      '   diameter                = %s\n' \
                      '   height                  = %s\n' \
                      '   wall_thickness          = %s\n' \
                      '   holes                   = %s\n' \
                      % (self.__class__.__name__,
                         self.diameter,
                         self.height,
                         self.wall_thickness,
                         self.holes)

        return description

    def create_pp(self, matrix=AllplanGeo.Matrix3D(), return_pp=True):
        """
        Object creation as PythonPart
        :param matrix:      NemAll_Python_Geometry.Matrix3D - object transformation matrix
        :param return_pp:   bool - creation mode
        :return:            PythonPart object if return_pp is true
        """
        views = [View2D3D(self.model_ele_list)]

        pythonpart = PythonPart(str(self.__class__.__name__),
                                parameter_list=self.manhole.build_ele.get_params_list(),
                                hash_value=self.manhole.build_ele.get_hash(),
                                python_file=self.manhole.build_ele.pyp_file_name,
                                reinforcement=self.reinf_ele_list,
                                matrix=matrix,
                                views=views)
        if return_pp:
            return pythonpart

        self.model_ele_list = pythonpart.create()


class ManholeRing(ManholePart): 

    def __init__(self, doc,  manhole, base_pnt, height, with_reinf=True):
        """
        Constructor
        
        doc:        NemAll_Python_IFW_ElementAdapter.DocumentAdapter - input document
        manhole:    Manhole - ref to parent object
        base_pnt:   NemAll_Python_Geometry.Point3D - bottom center point for manhole part
        height:     float - height of manhole part
        """
        super().__init__(doc,  manhole, base_pnt, height, with_reinf)
        self.upper_diameter = manhole.upper_diameter

        if manhole.cone_type == 'Eccentric':
            self.center = self.center + \
                          AllplanGeo.Vector3D(self.center.X - (0.5*self.diameter - 0.5*self.upper_diameter), 0, 0)

    def create_body(self, show_axis=True):
        """
        Method for concrete body creation
        :param show_axis:   bool - if true will create part axis as construction line
        :return:            NemAll_Python_BasisElements.ModelElement3D - concrete body
        """
        if show_axis:
            self.draw_axis_system()
        tube = create_tube(self.center, self.upper_diameter, self.height, self.wall_thickness)
        
        if self.manhole.convert_to_solid:
            _, tube = AllplanGeo.CreatePolyhedron(tube, AllplanGeo.ApproximationSettings(
                AllplanGeo.eApproximationSettingsType.ASET_BREP_TESSELATION, self.manhole.approximation))
        return AllplanBasisElements.ModelElement3D(self.com_prop, tube)

    def __repr__(self):
        """
        General object info
        """
        description = '<%s>\n' \
                      '   upper_diameter          = %s\n' \
                      '   height                  = %s\n' \
                      '   wall_thickness          = %s\n' \
                      % (self.__class__.__name__,
                         self.upper_diameter,
                         self.height,
                         self.wall_thickness,
                         )

        return description

    def create_reinforcement(self):
        """
        Method for Reinforcement creation

        """
        pass

    def create_mesh_reinforcement(self):
        """
        Method for Reinforcement creation

        """
        pass

    def create_view(self, base_pnt):
        """
        Add associative section to view elements list.
        :param base_pnt:        NemAll_Python_Geometry.Point2D - Base point for section.
        :return:                float - asso view height coordinate in 2D.
        """
        top_coord = super().create_view(base_pnt)
        return top_coord

    def get_min_max_level(self):
        """
        Get min and max Z coordinate of the part
        :return:        float - min Z coordinate,
                        float - max Z coordinate.
        """
        min = self.center.Z
        max = self.center.Z + self.height
        return min, max

    def get_dim_points_x(self):
        """
        Creation of dimension points list for the part's horizontal dimension chain
        :return:        NemAll_Python_Geometry.Point3DList() - list of dimension points
        """
        dim_points_x = AllplanGeo.Point3DList()

        dim_points_x.append(AllplanGeo.Point3D(-0.5*self.diameter - self.wall_thickness,
                                               self.center.Y,
                                               self.center.Z))
        dim_points_x.append(AllplanGeo.Point3D(-0.5 * self.diameter,
                                               self.center.Y,
                                               self.center.Z))
        dim_points_x.append(AllplanGeo.Point3D(-0.5*self.diameter + self.upper_diameter,
                                               self.center.Y,
                                               self.center.Z))
        dim_points_x.append(AllplanGeo.Point3D(-0.5*self.diameter + self.upper_diameter + self.wall_thickness,
                                               self.center.Y,
                                               self.center.Z))

        return dim_points_x


class ManholeFoundation(ManholePart): 

    def __init__(self, doc, manhole, base_pnt, height,  with_reinf=True):
        """
        Constructor

        doc:        NemAll_Python_IFW_ElementAdapter.DocumentAdapter - input document
        manhole:    Manhole - ref to parent object
        base_pnt:   NemAll_Python_Geometry.Point3D - bottom center point for manhole part
        height:     float - height of manhole part
        """
        super().__init__(doc, manhole, base_pnt, height, with_reinf)

        self.slab_height = manhole.slab_height
        self.slab_ext_len = manhole.slab_extension

        if with_reinf:
            self.step_f = self.manhole.build_ele.StepFoundation.value
            self.cover_tor_f = self.manhole.build_ele.TorCoverFoundation.value
            self.d = self.manhole.build_ele.dFoundation.value
            self.cover_pl = self.manhole.build_ele.PlacementCover.value

            if self.manhole.reinf_mode == 1:
                self.foundation_mesh_type = self.manhole.build_ele.FoundationMeshType1.value

    def create_body(self, show_axis=True):
        """
        Method for concrete body creation
        :param show_axis:   bool - if true will create part axis as construction line
        :return:            NemAll_Python_BasisElements.ModelElement3D - concrete body
        """
        if show_axis:
            self.draw_axis_system()

        tube = self.create_tube()

        # Foundation
        slab = create_cylinder(self.center + AllplanGeo.Vector3D(0, 0, -self.slab_height),
                               self.diameter + 2*self.wall_thickness + 2*self.slab_ext_len,
                               self.slab_height)

        err, self.body_geo = AllplanGeo.MakeUnion(tube, slab)
        if err != AllplanGeo.eOK:
            return

        # Top joint
        tooth_down = self.create_joint()

        err, self.body_geo = AllplanGeo.MakeSubtraction(self.body_geo, tooth_down)
        if err != AllplanGeo.eOK:
            return

        # Add surf  for correct section calculation
        # tooth_down_surf = self.create_joint_surf()
        # self.model_ele_list.append(AllplanBasisElements.ModelElement3D(self.com_prop, tooth_down_surf))

        #  Holes
        self.add_holes()
        
        
        if self.manhole.convert_to_solid:
            _, self.body_geo = AllplanGeo.CreatePolyhedron(self.body_geo, AllplanGeo.ApproximationSettings(
                AllplanGeo.eApproximationSettingsType.ASET_BREP_TESSELATION, self.manhole.approximation))

        return AllplanBasisElements.ModelElement3D(self.com_prop, self.body_geo)

    def __repr__(self):
        """
        General object info
        """
        description = '<%s>\n' \
                      '   diameter                = %s\n' \
                      '   height                  = %s\n' \
                      '   wall_thickness          = %s\n' \
                      '   slab_height             = %s\n' \
                      '   slab_ext_len            = %s\n' \
                      '   holes                   = %s\n' \
                      % (self.__class__.__name__,
                         self.diameter,
                         self.height,
                         self.wall_thickness,
                         self.slab_height,
                         self.slab_ext_len,
                         self.holes)

        return description

    def create_reinforcement(self):

        """
        Method for Reinforcement creation

        """
        self.create_foundation_placement()
        if self.has_holes:
            self.reinf_ele_list += self.create_holed_cyl_reinf()
            self.reinf_ele_list += self.create_holed_rot_placement(self.slab_height)
            return

        # basic cylinder shell reinforcement
        self.create_cyl_reinf()
        self.reinf_ele_list += self.create_rot_placement(self.slab_height)  # <-- isOk
        self.create_foundation_placement()

    def create_mesh_reinforcement(self):

        super().create_mesh_reinforcement()

        _r = 0.5*self.diameter + self.wall_thickness + self.slab_ext_len - self.cover_tor_f
        cut_arc = AllplanGeo.Arc3D(
                AllplanGeo.Point3D(),  # center
                _r,  # minor
                _r,  # major
                0,  # start angle
                2 * math.pi,  # delta angle
                True)  # counterclockwise

        profile = create_reinf_ring_profile(cut_arc, 18)
        mesh_pgon = AllplanGeo.Polygon3D()

        for i in range(profile.Count()):
            mesh_pgon += profile[i]

        mesh_data = AllplanReinf.ReinforcementShapeBuilder.GetMeshData(
            self.foundation_mesh_type
        )

        poly_mesh = AllplanReinf.PlaneMeshPlacement(
            1,
            mesh_data,
            2*_r,
            2*_r,
            mesh_pgon
        )

        poly_mesh.Move(AllplanGeo.Vector3D(0, 0, -self.cover_pl))

        self.reinf_ele_list.append(poly_mesh)

    def create_foundation_placement(self):
        """
        Create Bar Placement bounded by foundation circle

        :return:
        """
        r = 0.5*self.diameter + self.wall_thickness + self.slab_ext_len - self.cover_tor_f
        bound_arc = AllplanGeo.Arc3D(AllplanGeo.Point3D(), r, r, 0, 2 * math.pi)
        placement_cover = (2*r - (2*r//self.step_f + 1)*self.step_f)*0.5

        matrix = AllplanGeo.Matrix3D()
        matrix.Rotation(AllplanGeo.Line3D(AllplanGeo.Point3D(), AllplanGeo.Vector3D(0, 0, 1000)),
                        AllplanGeo.Angle(math.pi * 0.5))
        matrix.Translate(AllplanGeo.Vector3D(0, 0, -self.d))

        cur_x = -r + placement_cover + self.step_f
        while cur_x < r:

            line = AllplanGeo.Line3D(AllplanGeo.Point3D(cur_x, -r, 0),
                                     AllplanGeo.Point3D(cur_x, r, 0))

            res, inters_vec = AllplanGeo.IntersectionCalculus(line, bound_arc, 1)


            if res:
                line.SetStartPoint(inters_vec[0])
                line.SetEndPoint(inters_vec[1])

                line = AllplanGeo.Move(line, AllplanGeo.Vector3D(0, 0, -self.cover_pl - 0.5*self.d))
                line2 = AllplanGeo.Transform(line, matrix)

                shape = self.get_shape_from_line(line, self.d)
                shape2 = self.get_shape_from_line(line2, self.d)

                placement = AllplanReinf.BarPlacement(get_position_number(self.doc), 1, AllplanGeo.Vector3D(), AllplanGeo.Point3D(),
                                                      AllplanGeo.Point3D(), shape)
                placement2 = AllplanReinf.BarPlacement(get_position_number(self.doc), 1, AllplanGeo.Vector3D(), AllplanGeo.Point3D(),
                                                      AllplanGeo.Point3D(), shape2)

                self.reinf_ele_list.extend([placement, placement2])

            cur_x += self.step_f

        self.add_full_reinf_ring()

    def get_shape_from_line(self, line, d, bend_type = AllplanReinf.BendingShapeType.Freeform):
        """
        Method creates bar shape from given line and bar diameter
        :return:        NemAll_Python_Reinforcement.BendingShape - bending shape
        """
        profile = AllplanGeo.Polyline3D()
        bendling_roller_list = AllplanUtil.VecDoubleList()

        profile += line
        brf = get_bending_roller(self.steel_grade, d)
        for _ in range(profile.Count()):
            bendling_roller_list.append(brf)

        shape = AllplanReinf.BendingShape(profile,
                                          bendling_roller_list,
                                          d,
                                          self.steel_grade,
                                          self.concrete_grade,
                                          bend_type)
        return shape

    def create_view(self, base_pnt):
        """
        Add associative section to view elements list.
        :param base_pnt:        NemAll_Python_Geometry.Point2D - Base point for section.
        :return:                float - asso view height coordinate in 2D.
        """
        top_coord = super().create_view(base_pnt)
        return top_coord

    def get_min_max_level(self):
        """
        Get min and max Z coordinate of the part
        :return:        float - min Z coordinate,
                        float - max Z coordinate.
        """
        min = self.center.Z - self.slab_height
        max = self.center.Z + self.height
        return min, max

    def get_width(self):
        """
        Get full width of the part
        :return:        float - full width of the part.
        """
        return self.diameter + 2*self.wall_thickness + 2*self.slab_ext_len

    def sect_dist_parameter(self):
        """
        Get section half widt
        :return:        float - section half width for part.
        """
        return 0.5 * self.diameter + self.wall_thickness + 100 + self.slab_ext_len

    def get_dim_points_z(self):
        """
        Creation of dimension points list for the part's vertical dimension chain
        :return:        NemAll_Python_Geometry.Point3DList() - list of dimension points
        """
        dim_points_z = AllplanGeo.Point3DList()

        x_base = -0.5*self.diameter - self.wall_thickness - self.slab_ext_len
        dim_points_z.append(AllplanGeo.Point3D(x_base,
                                               self.center.Y,
                                               self.center.Z))
        dim_points_z.append(AllplanGeo.Point3D(x_base,
                                               self.center.Y,
                                               self.center.Z + self.height))
        dim_points_z.append(AllplanGeo.Point3D(x_base,
                                               self.center.Y,
                                               self.center.Z - self.slab_height))
        return dim_points_z

    def get_dim_points_x(self):
        """
        Creation of dimension points list for the part's horizontal dimension chain
        :return:        NemAll_Python_Geometry.Point3DList() - list of dimension points
        """
        dim_points_x = AllplanGeo.Point3DList()

        z_base = self.center.Z - self.slab_height
        dim_points_x.append(AllplanGeo.Point3D(-0.5*self.diameter - self.wall_thickness,
                                               self.center.Y,
                                               z_base))
        dim_points_x.append(AllplanGeo.Point3D(-0.5 * self.diameter,
                                               self.center.Y,
                                               z_base))
        dim_points_x.append(AllplanGeo.Point3D(0.5 * self.diameter,
                                               self.center.Y,
                                               z_base))
        dim_points_x.append(AllplanGeo.Point3D(0.5*self.diameter + self.wall_thickness,
                                               self.center.Y,
                                               z_base))
        if self.slab_ext_len > 0:
            dim_points_x.append(AllplanGeo.Point3D(-0.5 * self.diameter - self.wall_thickness - self.slab_ext_len,
                                                   self.center.Y,
                                                   z_base))
            dim_points_x.append(AllplanGeo.Point3D(0.5 * self.diameter + self.wall_thickness + self.slab_ext_len,
                                                   self.center.Y,
                                                   z_base))

        return dim_points_x

    def add_full_reinf_ring(self):
        """Method adds one full reinforcement ring to foundation slab"""
        placement = AllplanReinf.BarPlacement(get_position_number(self.doc), 1, AllplanGeo.Vector3D(), AllplanGeo.Point3D(),
                                              AllplanGeo.Point3D(), self.manhole.get_basic_reinf_ring_shape())
        placement.Move(AllplanGeo.Vector3D(0, 0, -self.cover_pl + 0.5*self.d_hor))
        self.reinf_ele_list.append(placement)


class ManholeCone(ManholePart):

    def __init__(self, doc, manhole, base_pnt, height, with_reinf=True):
        """
        Constructor

        doc:        NemAll_Python_IFW_ElementAdapter.DocumentAdapter - input document
        manhole:    Manhole - ref to parent object
        base_pnt:   NemAll_Python_Geometry.Point3D - bottom center point for manhole part
        height:     float - height of manhole part
        """
        super().__init__(doc, manhole, base_pnt, height, with_reinf)

        self.upper_diameter = manhole.upper_diameter
        self.lip_thickness = manhole.cone_lip_thickness
        self.cone_type = manhole.cone_type
        self.apex = None
        self._reinf_mesh_height = self.height - self.manhole.joint_depth

    def create_body(self, show_axis=True):
        """
        Method for concrete body creation
        :param show_axis:   bool - if true will create part axis as construction line
        :return:            NemAll_Python_BasisElements.ModelElement3D - concrete body
        """
        if show_axis:
            self.draw_axis_system()

        if self.diameter == self.upper_diameter:
            cone = create_tube(self.center, self.diameter, self.height, self.wall_thickness)

        else:
            if self.cone_type == 'Eccentric':
                self.apex = self.center + AllplanGeo.Vector3D(self.center.X - (0.5*self.diameter - 0.5*self.upper_diameter),
                                                         0,
                                                         self.height)
            else:
                self.apex = self.center + AllplanGeo.Vector3D(0, 0, self.height)

            cone, self._reinf_mesh_height = build_cone_equal_thickness(self.center,
                                                                       self.diameter,
                                                                       self.upper_diameter,
                                                                       self.height,
                                                                       self.wall_thickness,
                                                                       self.lip_thickness,
                                                                       self.apex,)

        #  Bottom joint
        tooth_down = self.create_joint()

        tooth_down = AllplanGeo.Move(tooth_down, AllplanGeo.Vector3D(0, 0, -self.height))

        err, body = AllplanGeo.MakeUnion(cone, tooth_down)

        if err == AllplanGeo.eOK:            
            if self.manhole.convert_to_solid:
                _, body = AllplanGeo.CreatePolyhedron(body, AllplanGeo.ApproximationSettings(
                    AllplanGeo.eApproximationSettingsType.ASET_BREP_TESSELATION, self.manhole.approximation))
            return AllplanBasisElements.ModelElement3D(self.com_prop, body)

    def __repr__(self):
        """
        General object info
        """
        description = '<%s>\n' \
                      '   diameter                = %s\n' \
                      '   height                  = %s\n' \
                      '   upper_diameter          = %s\n' \
                      '   wall_thickness          = %s\n' \
                      '   cone_type               = %s\n' \
                      '   holes                   = %s\n' \
                      % (self.__class__.__name__,
                         self.diameter,
                         self.height,
                         self.upper_diameter,
                         self.wall_thickness,
                         self.cone_type,
                         self.holes)

        return description

    def create_reinforcement(self):
        """
        Method for Reinforcement creation

        """
        # basic cylinder shell reinforcement
        self.create_cone_ring_reinf()
        self.create_cone_sides_reinf()

    def create_mesh_reinforcement(self):

        bend_dir = AllplanReinf.MeshBendingDirection.LongitudinalBars
        # if self.mesh_bending_dir == 'Cross':
        #     bend_dir = AllplanReinf.MeshBendingDirection.CrossBars

        shape = self.manhole.get_basic_mesh_shape(self.mesh_type, bend_dir)

        if shape.IsValid():
            value_list = [(shape, 0)]
            placement_list = []

            placement_start_point = self.center
            placement_end_point = self.center + AllplanGeo.Vector3D(0, 0, self._reinf_mesh_height)

            MeshPlacementBuilder.create_mesh_placement_by_points(value_list,
                                                                 placement_start_point,
                                                                 placement_end_point,
                                                                 1,
                                                                 self.cover,
                                                                 self.cover,
                                                                 placement_list)

            self.reinf_ele_list.extend(placement_list)

    def create_cone_ring_reinf(self):
        """
        Creation of polygonal placement of reinforcement rings
        :return:
        """
        # Prepare calculation parameters
        outer_arcs, inner_arcs, _ = calc_BRep_arcs2(self.center,
                                                    self.diameter,
                                                    self.upper_diameter,
                                                    self.height,
                                                    self.wall_thickness,
                                                    self.lip_thickness,
                                                    self.apex)
        del outer_arcs

        cone_part_h = inner_arcs[1].Center.Z - self.center.Z
        gradient_radius = (0.5*self.diameter - 0.5*self.upper_diameter) / cone_part_h
        gradient_x = (self.center.X - self.apex.X) / cone_part_h

        apex_delta = self.center.X + self.apex.X
        side_line = AllplanGeo.Line3D(AllplanGeo.Point3D(self.diameter*0.5, 0, self.center.Z),
                                      AllplanGeo.Point3D(apex_delta + self.upper_diameter*0.5,
                                                         0,
                                                         inner_arcs[1].Center.Z))

        alpha = 0.5*math.pi - (math.pi - calc_angle(side_line).Get())
        rad_ext = (self.cover + self.d_ver) / math.cos(alpha) + 0.5*self.d_hor / math.cos(alpha)

        # Prepare arcs for bar profile calculation
        ref_level = self.cover_bot + 0.5 * self.d_hor
        arc1 = self.get_arc_by_level(ref_level, rad_ext, gradient_x, gradient_radius)
        overlap_arc1 = get_overlap_arc(arc1, self.manhole.build_ele.Overlap.value)

        ref_level = self.apex.Z - (self.apex.Z-inner_arcs[1].Center.Z) - self.center.Z - self.cover_top - 0.5*self.d_hor
        arc2 = self.get_arc_by_level(ref_level, rad_ext, gradient_x, gradient_radius)
        overlap_arc2 = get_overlap_arc(arc2, self.manhole.build_ele.Overlap.value)

        # Prepare Shape properties
        shape_props = ReinforcementShapeProperties.rebar(self.d_hor,
                                                         get_bending_roller(self.steel_grade, self.d_hor),
                                                         self.steel_grade,
                                                         self.concrete_grade,
                                                         AllplanReinf.BendingShapeType.CircleStirrup)
        shapes = []
        for arc, ov_arc in zip([arc1, arc2], [overlap_arc1, overlap_arc2]):
            profile = create_reinf_ring_profile(arc, 36, ov_arc)
            shapes.append(ProfileShapeBuilder.create_profile_stirrup(profile,
                                                                     AllplanGeo.Matrix3D(),
                                                                     shape_props,
                                                                     0,  # For accuracy set cover to zero
                                                                     AllplanReinf.StirrupType.FullCircle))

        bar_cnt = int((cone_part_h - self.cover_bot - self.cover_top)//self.step_hor) + 1
        # Create polygonal placement
        self.reinf_ele_list.append(AllplanReinf.BarPlacement(get_position_number(self.doc), bar_cnt, shapes[0], shapes[1]))

    def create_cone_sides_reinf(self):
        """
        creation of reinforcing bars along generatrices of the conical surface

        :return:
        """
        outer_arcs, inner_arcs, _ = calc_BRep_arcs2(self.center,
                                                    self.diameter,
                                                    self.upper_diameter,
                                                    self.height,
                                                    self.wall_thickness,
                                                    self.lip_thickness,
                                                    self.apex)
        del outer_arcs

        # Split count
        delta_angle = AllplanGeo.Angle.DegToRad(360)
        d = self.diameter

        # arc split distance
        p_cnt = int(0.5 * delta_angle * d / self.step_hor) + 1

        inner_arcs[0].SetMinorRadius(0.5 * d)
        inner_arcs[0].SetMajorRadius(0.5 * d)

        d2 = self.upper_diameter
        inner_arcs[1].SetMinorRadius(0.5 * d2)
        inner_arcs[1].SetMajorRadius(0.5 * d2)

        points1, angles1 = split_arc3d_by_count(inner_arcs[0], p_cnt, 0.)
        points2, angles2 = split_arc3d_by_count(inner_arcs[1], p_cnt, 0.)

        # Planes of bar cover at start and end
        bot_cover_plane = AllplanGeo.Plane3D(AllplanGeo.Point3D(self.center.X,
                                                                self.center.Y,
                                                                self.center.Z + self.cover_tor_start),
                                             AllplanGeo.Vector3D(0, 0, 1000))

        top_cover_plane = AllplanGeo.Plane3D(AllplanGeo.Point3D(self.apex.X,
                                                                self.apex.Y,
                                                                inner_arcs[1].Center.Z),
                                             AllplanGeo.Vector3D(0, 0, 1000))

        # Search each vector for bar cover translation
        vec_list = []
        for point, angle in zip(points1, angles1):

            divpointline = AllplanGeo.Line3D(point.X, point.Y - 20, point.Z, point.X, point.Y + 20, point.Z)
            matrix = AllplanGeo.Matrix3D()
            coerce_angle = AllplanGeo.Angle(angle.Get() + math.pi * 0.5)
            matrix.Rotation(AllplanGeo.Line3D(AllplanGeo.Point3D(point.X, point.Y, point.Z),
                                              AllplanGeo.Point3D(point.X, point.Y, point.Z + 1000)),
                            coerce_angle)

            divpointline = AllplanGeo.Transform(divpointline, matrix)
            vec_list.append(divpointline.GetVector())

        # Prepare axis line for bar
        for i in range(len(points1)):
            line = AllplanGeo.Line3D(points1[i], points2[i])

            # Get Normal vector for translation of axis
            side_vec = line.GetVector()
            normal_vec = side_vec.Normal(vec_list[i])
            normal_vec = normal_vec * ((self.cover + self.d_ver*0.5)/normal_vec.GetLength())

            # Move bar axis to correct position
            line = AllplanGeo.Move(line, normal_vec)

            # Cut bar axis by bot cover and top cover
            line.TrimStart(0)
            line.TrimEnd(0)

            res, pnt_list = AllplanGeo.IntersectionCalculus(bot_cover_plane, line, 0)
            if res:
                line.SetStartPoint(pnt_list[0])

            res, pnt_list = AllplanGeo.IntersectionCalculus(top_cover_plane, line, 0)
            if res:
                line.SetEndPoint(pnt_list[0])

            # Create separate placement from bar axis line
            self.reinf_ele_list.extend(self.create_reinf_from_line(line, 0, 0, 100, AllplanReinf.BendingShapeType.Freeform))

    def get_arc_by_level(self, ref_level, rad_ext, gradient_x, gradient_radius):
        """
        Method returns Arc3D at the given height of the cone
        :param ref_level:           float - center height
        :param rad_ext:             float - radius extension (for shape with cover)
        :param gradient_x:          float - gradient of x for eccentric cone
        :param gradient_radius:     float - gradient of radius
        :return:
        """

        arc_radius = 0.5 * self.diameter - ref_level * gradient_radius

        total_right_radius_len = arc_radius + rad_ext

        delta_x = 0  # <-- For Concentric cone
        total_diameter = 2 * arc_radius + 2 * rad_ext

        if self.cone_type == 'Eccentric':
            total_diameter = 2 * arc_radius + rad_ext + self.cover + self.d_ver + 0.5 * self.d_hor
            delta_x = - ref_level * gradient_x

        diam_line = AllplanGeo.Line3D(
            AllplanGeo.Point3D(delta_x + total_right_radius_len, 0, self.center.Z + ref_level),
            AllplanGeo.Vector3D(-total_diameter, 0, 0))

        new_arc_center = diam_line.GetCenterPoint()

        return AllplanGeo.Arc3D(new_arc_center, 0.5 * total_diameter, 0.5 * total_diameter, 0, 2 * math.pi)

    def create_view(self, base_pnt):
        """
        Add associative section to view elements list.
        :param base_pnt:        NemAll_Python_Geometry.Point2D - Base point for section.
        :return:                float - asso view height coordinate in 2D.
        """
        top_coord = super().create_view(base_pnt)
        return top_coord - self.manhole.joint_depth

    def get_min_max_level(self):
        """
        Get min and max Z coordinate of the part
        :return:        float - min Z coordinate,
                        float - max Z coordinate.
        """
        min = self.center.Z - self.manhole.joint_depth
        max = self.center.Z + self.height
        return min, max

