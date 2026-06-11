#  Initial development – Allbau Software GmbH, http://www.allplan-tools.de
"""
Script for the creation of Wingwall
"""

from .WingwallGeometryHelper import calculate_distance_between_points_2D, calculate_distance_between_points_3D, convert_to_vector3D, convert_to_point2D, convert_to_point3D, get_furthest_point_to_point_2D
from .WingwallReinforcementHelper import create_cutted_longitudinal_linear_placements_align_center, create_cutted_lshaped_linear_placements_align_from_start, create_longitudinal_linear_placements_align_center_by_polygon

from .WingwallViews import WingwallView
from .WingwallReinforcements import WingwallReinforcement
from .WingwallProfiles import WingwallProfile

from math import sin, cos, tan, hypot, sqrt, ceil, atan
import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_Utility as AllplanUtil
from HandleProperties import HandleProperties
from HandleDirection import HandleDirection
from PythonPart import View2D3D, PythonPart
import NemAll_Python_Reinforcement as AllplanReinf
import StdReinfShapeBuilder.GeneralReinfShapeBuilder as GeneralShapeBuilder
import StdReinfShapeBuilder.LinearBarPlacementBuilder as LinearBarBuilder
from StdReinfShapeBuilder.ConcreteCoverProperties import ConcreteCoverProperties
from StdReinfShapeBuilder.ReinforcementShapeProperties import ReinforcementShapeProperties
from StdReinfShapeBuilder.RotationAngles import RotationAngles
from AllbauLibrary.ModularConstructionSystem.PP_Interpret_Basics import PP_Interpret_Util
from .WingwallGeometryHelper import get_bounding_box

def check_allplan_version(build_ele, version):
    # Delete unused arguments
    del build_ele
    del version

    # Support all versions
    return True

def create_element(build_ele, doc):

    wingwall = Wingwall(build_ele, doc)

    return wingwall.create()

def move_handle(build_ele, handle_prop, input_pnt, doc):

    build_ele.change_property(handle_prop, input_pnt)

    return create_element(build_ele, doc)

class Wingwall:
    """
    Definition of class Wingwall
    """
    def __init__(self, build_ele, doc):
        """
        Constructor

        Args:
            wingwall : Wingwall - Ref to caller
        """
        self.model_ele_list = []
        self.build_ele = build_ele
        self.doc = doc

        self.geo_body = None
        self.stem_direction = AllplanGeo.Vector2D(0, -1)
        self.stem_perpendicular_direction = AllplanGeo.Vector2D(1, 0)
        self.wingwall_direction = None
        self.wingwall_perpendicular_direction = None
        self.footer_key_points = None
        self.wall_key_points = None
        self.wingwall_oz_angle = None
        self.wingwall_coping_perpendicular_direction = None
        self.footer_wingwall_right_distance = None
        self.footer_wingwall_left_distance = None
        self.footer_wingwall_top_distance = None
        self.footer_wingwall_bottom_distance = None

        # ----------------- modelling
        self.density = build_ele.Density.value
        self.is_view_gravity_point_enabled = build_ele.IsViewGravityPointEnabled.value
        self.symbolsize = build_ele.SymbolSize.value

        # ----------------- reinforcement common
        self.__current_reinforcement_position = AllplanReinf.ReinforcementUtil.GetNextBarPositionNumber(self.doc)
        self.reinforcement_positions = dict()

        self.is_reinforcement_included = self.build_ele.IsReinforcementIncluded.value
        self.is_stem_wall_footer_longitudinal_reinforcement_included = self.build_ele.IsStemwallFooterLongitudinalReinforcementIncluded.value
        self.is_wingwall_footer_longitudinal_reinforcement_included = self.build_ele.IsWingwallFooterLongitudinalReinforcementIncluded.value
        self.is_stem_wall_L_shaped_front_reinforcement_included = self.build_ele.IsStemwallLShapedFrontReinforcementIncluded.value
        self.is_stem_wall_L_shaped_front_back_bars_different = self.build_ele.IsStemwallLShapedFrontBackBarsDifferent.value
        self.is_stem_wall_L_shaped_back_reinforcement_included = self.build_ele.IsStemwallLShapedBackReinforcementIncluded.value   if self.is_stem_wall_L_shaped_front_back_bars_different else self.is_stem_wall_L_shaped_front_reinforcement_included
        self.is_wingwall_L_shaped_front_reinforcement_included = self.build_ele.IsWingwallLShapedFrontReinforcementIncluded.value
        self.is_wingwall_L_shaped_front_back_bars_different = self.build_ele.IsWingwallLShapedFrontBackBarsDifferent.value
        self.is_wingwall_L_shaped_back_reinforcement_included = self.build_ele.IsWingwallLShapedBackReinforcementIncluded.value    if self.is_wingwall_L_shaped_front_back_bars_different else self.is_wingwall_L_shaped_front_reinforcement_included
        self.is_stem_wall_longitudinal_front_reinforcement_included = self.build_ele.IsStemwallLongitudinalFrontReinforcementIncluded.value
        self.is_stem_wall_longitudinal_front_back_bars_different = self.build_ele.IsStemwallLongitudinalFrontBackBarsDifferent.value
        self.is_stem_wall_longitudinal_back_reinforcement_included = self.build_ele.IsStemwallLongitudinalBackReinforcementIncluded.value  if self.is_stem_wall_longitudinal_front_back_bars_different else self.is_stem_wall_longitudinal_front_reinforcement_included
        self.is_wingwall_longitudinal_front_reinforcement_included = self.build_ele.IsWingwallLongitudinalFrontReinforcementIncluded.value
        self.is_wingwall_longitudinal_front_back_bars_different = self.build_ele.IsWingwallLongitudinalFrontBackBarsDifferent.value
        self.is_wingwall_longitudinal_back_reinforcement_included = self.build_ele.IsWingwallLongitudinalBackReinforcementIncluded.value   if self.is_wingwall_longitudinal_front_back_bars_different else self.is_wingwall_longitudinal_front_reinforcement_included
        self.is_stem_wall_coping_stirrup_reinforcement_included = self.build_ele.IsStemwallCopingStirrupReinforcementIncluded.value
        self.is_wingwall_coping_stirrup_reinforcement_included = self.build_ele.IsWingwallCopingStirrupReinforcementIncluded.value
        self.is_stem_wall_coping_longitudinal_reinforcement_included = self.build_ele.IsStemwallCopingLongitudinalReinforcementIncluded.value
        self.is_wingwall_coping_longitudinal_reinforcement_included = self.build_ele.IsWingwallCopingLongitudinalReinforcementIncluded.value

        # ----------------- common
        self.save_as_value  = build_ele.SaveAsRadioGroup.value
        self.CP_Layer = build_ele.Layer.value
        self.CP_Pen = build_ele.Pen.value
        self.CP_PenByLayer = build_ele.PenByLayer.value
        self.CP_Stroke = build_ele.Stroke.value
        self.CP_StrokeByLayer = build_ele.StrokeByLayer.value
        self.CP_Color = build_ele.Color.value
        self.CP_ColorByLayer = build_ele.ColorByLayer.value
        self.CP_UseGlobalProperties = build_ele.UseGlobalProperties.value

        # ----------------- geometry
        self.wall_thickness = build_ele.WallThickness.value
        self.wall_height = build_ele.WallHeight.value
        self.wall_height_end = build_ele.WallHeightEnd.value
        self.stem_wall_length = build_ele.StemWallLength.value
        self.wingwall_stem_length = build_ele.WingwallStemLength.value
        self.wingwall_length = build_ele.WingwallLength.value
        self.skew_wingwall_angle = build_ele.SkewWingwall.value
        self.wall_coping_overhang = build_ele.WallCopingOverhang.value
        self.wall_coping_height = build_ele.WallCopingHeight.value
        self.wall_stem_footer_width = build_ele.WallStemFooterWidth.value
        self.wingwall_footer_width = build_ele.WingwallFooterWidth.value
        self.front_stem_footer_width = build_ele.FrontStemFooterWidth.value
        self.front_wingwall_footer_width = build_ele.FrontWingwallFooterWidth.value
        self.footer_depth = build_ele.FooterDepth.value
        self.keyed_construction_joint_width = build_ele.KeyedConstructionJointWidth.value
        self.keyed_construction_joint_height = build_ele.KeyedConstructionJointHeight.value

        self.__calculate_reinforcement_positions()

    @property
    def common_props(self):
        """
        Returns:
            AllplanBaseElements.CommonProperties - generate base common properties
        """
        com_prop = AllplanBaseElements.CommonProperties()

        if self.CP_UseGlobalProperties == 1:
            com_prop.GetGlobalProperties()
        else:
            com_prop.Layer            = self.CP_Layer
            com_prop.Pen              = self.CP_Pen
            com_prop.PenByLayer       = self.CP_PenByLayer
            com_prop.Stroke           = self.CP_Stroke
            com_prop.StrokeByLayer    = self.CP_StrokeByLayer
            com_prop.Color            = self.CP_Color
            com_prop.ColorByLayer     = self.CP_ColorByLayer

        return com_prop

    @property
    def bounding_box(self):
        """
        Returns wingwall bounding box
        """

        return get_bounding_box(self.geo_body)

    def create(self):
        """
        Create the PP elements

        Args:

        Returns:
            tuple with created elements and handles.
        """

        # ----------------- create geometry
        footer_body = self.__create_footer()
        wingwall_body = self.__create_wingwall()
        keyed_construction_joint_body = self.__create_keyed_construction_joint()

        # ----------------- subtract keyed_construction_joint_body from wingwall_body
        error, wingwall_body_without_keyed_construction_joint_body = AllplanGeo.MakeSubtraction(wingwall_body, keyed_construction_joint_body)

        # ----------------- union footer_body and keyed_construction_joint_body
        error, footer_and_keyed_construction_joint_body = AllplanGeo.MakeUnion(footer_body, keyed_construction_joint_body)

        # ----------------- preparing of model elements
        wingwall_without_keyed_construction_element_3D = AllplanBasisElements.ModelElement3D(self.common_props, wingwall_body_without_keyed_construction_joint_body)
        footer_and_keyed_construction_joint_element_3D = AllplanBasisElements.ModelElement3D(self.common_props, footer_and_keyed_construction_joint_body)

        # ----------------- calculate modelling values
        error, self.geo_body = AllplanGeo.MakeUnion(wingwall_body_without_keyed_construction_joint_body, footer_and_keyed_construction_joint_body)
        self.__calculate_modelling_values(self.geo_body)

        # ----------------- calculate gravity point
        if self.is_view_gravity_point_enabled:
            gravity_coord_ele_list = self.__create_gravity_point(self.geo_body)
            views = [View2D3D([gravity_coord_ele_list[0], gravity_coord_ele_list[1], gravity_coord_ele_list[2], wingwall_without_keyed_construction_element_3D, footer_and_keyed_construction_joint_element_3D])]
        else:
            views = [View2D3D([wingwall_without_keyed_construction_element_3D, footer_and_keyed_construction_joint_element_3D])]

        if self.save_as_value == 1: #PythonPart
            pythonpart = PythonPart ("Wingwall",
                                    parameter_list = self.build_ele.get_params_list(),
                                    hash_value = self.build_ele.get_hash(),
                                    reinforcement = self.__create_reinforcement(),
                                    python_file = self.build_ele.pyp_file_name,
                                    views = views,
                                    attribute_list = self.__create_attributes())

            self.model_ele_list = pythonpart.create()

        else: #3D Body
            # ----------------- gravity point
            if self.is_view_gravity_point_enabled:
                self.model_ele_list.append(gravity_coord_ele_list[0])
                self.model_ele_list.append(gravity_coord_ele_list[1])
                self.model_ele_list.append(gravity_coord_ele_list[2])

            # ----------------- geometry
            self.model_ele_list.append(wingwall_without_keyed_construction_element_3D)
            self.model_ele_list.append(footer_and_keyed_construction_joint_element_3D)

            # ----------------- reinforcement
            self.model_ele_list.extend(self.__create_reinforcement())

        # ----------------- views
        self.model_ele_list.extend(self.__create_view())

        # ----------------- return model_ele_list, handle_list tuple
        return (self.model_ele_list, self.__create_handles())

    def __calculate_reinforcement_positions(self):
        """
        Method for rebar position calculation for later labeling
        """

        start_free_position = AllplanReinf.ReinforcementUtil.GetNextBarPositionNumber(self.doc)

        self.stem_wall_footer_longitudinal_bars_position = start_free_position
        self.stem_wall_L_shaped_bars_position = start_free_position + 1
        self.stem_wall_longitudinal_bars_position = start_free_position + 2
        self.stem_wall_coping_stirrup_bars_position = start_free_position + 3
        self.stem_wall_coping_longitudinal_bars_position = start_free_position + 4

        self.wingwall_coping_stirrup_bars_position = start_free_position + 5
        self.wingwall_coping_stirrup_bars_position_last = start_free_position + 6

        self.wingwall_coping_longitudinal_bars_position = start_free_position + 7
        self.wingwall_coping_longitudinal_bars_position_last = start_free_position + 8

        self.wingwall_footer_longitudinal_bars_position = start_free_position + 9
        self.wingwall_footer_longitudinal_bars_position_last = start_free_position + 10

        self.wingwall_L_shaped_bars_position = start_free_position + 11
        self.wingwall_L_shaped_bars_position_first = start_free_position + 12

        self.wingwall_longitudinal_bars_position = start_free_position + 13
        self.wingwall_longitudinal_bars_position_first = start_free_position + 14

    def __calculate_modelling_values(self, polyhedron):
        error, volume, surface, _ = AllplanGeo.CalcMass(polyhedron)

        if error:
            self.build_ele.Volume.value = 0.0
            self.build_ele.Surface.value = 0.0
        else:
            self.build_ele.Volume.value = volume / 28316846.592
            self.build_ele.Surface.value = surface / 92903.04
            self.build_ele.Weight.value = self.density * self.build_ele.Volume.value

    def __create_gravity_point(self, polyhedron):
        """
        create the gravity point list
        """
        gravity_point = PP_Interpret_Util.gravity_point(polyhedron)

        if gravity_point != 0:
            self.build_ele.GravityPointX.value = gravity_point.X
            self.build_ele.GravityPointY.value = gravity_point.Y
            self.build_ele.GravityPointZ.value = gravity_point.Z

            return PP_Interpret_Util.symbol_3D_Line(self, gravity_point)
        else:
            return None

    def __create_attributes(self):
        """
        Create attributes list
        """
        attr_list = []

        attr_list.append(AllplanBaseElements.AttributeString(498, 'Wingwall'))                              #Name
        attr_list.append(AllplanBaseElements.AttributeString(684, self.build_ele.IFC_ObjectType.value))     #IfcObjectType
        attr_list.append(AllplanBaseElements.AttributeString(1444, self.build_ele.IFC_ObjectSubType.value)) #IfcObjectSubType
        attr_list.append(AllplanBaseElements.AttributeString(507, self.build_ele.IFC_Name.value))           #IfcName
        attr_list.append(AllplanBaseElements.AttributeString(508, self.build_ele.IFC_Material.value))       #IfcMaterial
        attr_list.append(AllplanBaseElements.AttributeDouble(223, self.build_ele.Volume.value))             #Volume
        attr_list.append(AllplanBaseElements.AttributeDouble(721, self.build_ele.Weight.value))             #Weight
        attr_list.append(AllplanBaseElements.AttributeDouble(722, self.build_ele.Surface.value))            #Surface
        attr_list.append(AllplanBaseElements.AttributeDouble(897, self.density))                            #Density

        return attr_list

    def __create_reinforcement(self):
        """
        Add reinforcement section to reinforcement elements list.
        """
        reinforcement = WingwallReinforcement(self)
        reinforcement.create_reinforcement()
        return reinforcement.reinf_ele_list

    def __create_view(self):
        """
        Add associative section to view elements list.
        """
        view = WingwallView(self)
        view.create_view()
        return view.view_ele_list

    def __create_wingwall(self):
        """
        Returns:
            AllplanGeo.Polyhedron3D - wingwall 3D body
        """

        #Calculate length projection
        straightWallPartPath = AllplanGeo.Polyline3D()
        straightWallPartPath += AllplanGeo.Point3D(0, 0, self.footer_depth)
        straightWallPartPath += AllplanGeo.Point3D(0, -self.stem_wall_length, self.footer_depth)
        straightWallPartPath += AllplanGeo.Point3D(0 + self.wingwall_stem_length * cos(AllplanGeo.Angle.DegToRad(self.skew_wingwall_angle)),
                                                   -self.stem_wall_length - self.wingwall_stem_length * sin(AllplanGeo.Angle.DegToRad(self.skew_wingwall_angle)),
                                                   self.footer_depth)

        #Generate straight wing wall geo body
        straightWallPartGeoError, straightWallPartGeo = AllplanGeo.CreatePolyhedron(WingwallProfile.get_main_profile_3D(AllplanGeo.Point3D(0, 0, self.footer_depth), self, self.wall_height), straightWallPartPath)

        #Generate wing wall part
        wingWallPartRefPointStart = AllplanGeo.Point3D(straightWallPartPath.GetLastPoint().X,
                                                       straightWallPartPath.GetLastPoint().Y,
                                                       straightWallPartPath.GetLastPoint().Z)
        wingWallPartRefPointMiddle = AllplanGeo.Point3D(wingWallPartRefPointStart.X,
                                                        wingWallPartRefPointStart.Y - self.wingwall_length + self.wingwall_stem_length,
                                                        wingWallPartRefPointStart.Z)
        wingWallPartRefPointEnd = AllplanGeo.Point3D(wingWallPartRefPointStart.X,
                                                     wingWallPartRefPointStart.Y - self.wingwall_length + self.wingwall_stem_length - self.wall_coping_overhang,
                                                     wingWallPartRefPointStart.Z)

        #Calculate slope OZ value
        try:
            slopeValueOZ = self.wall_coping_overhang * ((self.wall_height - self.wall_height_end) / (self.wingwall_length - self.wingwall_stem_length))
        except ZeroDivisionError:
            slopeValueOZ = 0

        #Save wingwall OZ angle
        try:
            self.wingwall_oz_angle = AllplanGeo.Angle.RadToDeg(atan((self.wall_height - self.wall_height_end) / (self.wingwall_length - self.wingwall_stem_length)))
        except ZeroDivisionError:
            self.wingwall_oz_angle = 0

        #Generate wing wall part geo body
        wingwall_part_geo_error, wingwall_part_geo = AllplanGeo.CreatePolyhedron(WingwallProfile.get_main_profile_3D(wingWallPartRefPointStart, self, self.wall_height),
                                                                            WingwallProfile.get_main_profile_3D(wingWallPartRefPointMiddle, self, self.wall_height_end))

        #Generate wing wall overhang part geo body
        wingwall_overhang_part_geo_error, wingwall_overhang_part_geo = AllplanGeo.CreatePolyhedron(WingwallProfile.get_coping_overhang_profile_3D(AllplanGeo.Point3D(wingWallPartRefPointMiddle.X, wingWallPartRefPointMiddle.Y,  self.footer_depth + self.wall_height_end - self.wall_coping_height), self, self.wall_coping_height),
                                                                                            WingwallProfile.get_coping_overhang_profile_3D(AllplanGeo.Point3D(wingWallPartRefPointEnd.X, wingWallPartRefPointEnd.Y,  self.footer_depth + self.wall_height_end - self.wall_coping_height), self, self.wall_coping_height - slopeValueOZ))

        #Union wing wall geo body + wing wall overhang geo body
        union_wingwall_part_geo_error, union_wingwall_part_geo = AllplanGeo.MakeUnion(wingwall_part_geo, wingwall_overhang_part_geo)

        #Rotate union wing wall geo body
        rotation_axis = AllplanGeo.Axis3D(AllplanGeo.Line3D(wingWallPartRefPointStart, AllplanGeo.Point3D(wingWallPartRefPointStart.X,
                                                                                                         wingWallPartRefPointStart.Y,
                                                                                                         wingWallPartRefPointStart.Z + self.wall_height)))

        union_wingwall_part_geo_rotated = AllplanGeo.Rotate(union_wingwall_part_geo, rotation_axis, AllplanGeo.Angle(AllplanGeo.Angle.DegToRad(90 - self.skew_wingwall_angle)))

        #Union straight wall part + wing wall part
        error, result = AllplanGeo.MakeUnion(straightWallPartGeo, union_wingwall_part_geo_rotated)

        #Save points to dictionary
        self.wall_key_points = dict()
        self.wall_key_points['Left_Start'] = convert_to_point2D(straightWallPartPath[0])
        self.wall_key_points['Left_Stem_Start'] = convert_to_point2D(straightWallPartPath[1])
        self.wall_key_points['Left_Stem_End'] = convert_to_point2D(straightWallPartPath[2])
        self.wall_key_points['Left_End'] = AllplanGeo.Point2D(0 + self.wingwall_length * sin(AllplanGeo.Angle.DegToRad(90 - self.skew_wingwall_angle)),
                                                               -self.stem_wall_length - self.wingwall_length * cos(AllplanGeo.Angle.DegToRad(90 - self.skew_wingwall_angle)))

        self.wall_key_points['Right_Start'] = self.wall_key_points['Left_Start'] + self.stem_perpendicular_direction * self.wall_thickness
        self.wall_key_points['Right_Stem_Start'] = self.wall_key_points['Left_Stem_Start'] - self.stem_direction * (self.wall_thickness * tan(AllplanGeo.Angle.DegToRad((90 - self.skew_wingwall_angle) / 2))) + self.stem_perpendicular_direction * self.wall_thickness
        self.wall_key_points['Right_Stem_End'] = self.wall_key_points['Left_Stem_End'] + self.wingwall_perpendicular_direction * self.wall_thickness
        self.wall_key_points['Right_End'] = self.wall_key_points['Left_End'] + self.wingwall_perpendicular_direction * self.wall_thickness
        self.wall_key_points['Right_Coping_Overhang_End'] = self.wall_key_points['Right_End'] - self.wingwall_direction * self.wall_coping_overhang

        self.wall_key_points['Left_Coping_Start'] = self.wall_key_points['Left_Start'] - self.stem_perpendicular_direction * self.wall_coping_overhang
        self.wall_key_points['Left_Coping_Stem_Start'] = self.wall_key_points['Left_Stem_Start'] + self.stem_direction * (self.wall_coping_overhang * tan(AllplanGeo.Angle.DegToRad((90 - self.skew_wingwall_angle) / 2))) - self.stem_perpendicular_direction * self.wall_coping_overhang
        self.wall_key_points['Left_Coping_Stem_End'] = self.wall_key_points['Left_Stem_End'] - self.wingwall_perpendicular_direction * self.wall_coping_overhang
        self.wall_key_points['Left_Coping_End'] = self.wall_key_points['Left_End'] - self.wingwall_perpendicular_direction * self.wall_coping_overhang
        self.wall_key_points['Left_Coping_Overhang_End'] = self.wall_key_points['Left_Coping_End'] - self.wingwall_direction * self.wall_coping_overhang

        #Calculate key joint points
        self.wall_key_points['KeyedJoint_Left_Start'] = self.wall_key_points['Left_Start'] + self.stem_perpendicular_direction * (self.wall_thickness / 2.0 - self.keyed_construction_joint_width / 2.0)
        self.wall_key_points['KeyedJoint_Left_End'] = self.wall_key_points['Left_End'] + self.wingwall_perpendicular_direction * (self.wall_thickness / 2.0 - self.keyed_construction_joint_width / 2.0)
        self.wall_key_points['KeyedJoint_Left_Center'] = AllplanGeo.IntersectionCalculus(AllplanGeo.Line2D(self.wall_key_points['KeyedJoint_Left_Start'], self.stem_direction),
                                                                                         AllplanGeo.Line2D(self.wall_key_points['KeyedJoint_Left_End'], self.wingwall_direction))[1]

        self.wall_key_points['KeyedJoint_Right_Start'] = self.wall_key_points['Right_Start'] - self.stem_perpendicular_direction * (self.wall_thickness / 2.0 - self.keyed_construction_joint_width / 2.0)
        self.wall_key_points['KeyedJoint_Right_End'] = self.wall_key_points['Right_End'] - self.wingwall_perpendicular_direction * (self.wall_thickness / 2.0 - self.keyed_construction_joint_width / 2.0)
        self.wall_key_points['KeyedJoint_Right_Center'] = AllplanGeo.IntersectionCalculus(AllplanGeo.Line2D(self.wall_key_points['KeyedJoint_Right_Start'], self.stem_direction),
                                                                                         AllplanGeo.Line2D(self.wall_key_points['KeyedJoint_Right_End'], self.wingwall_direction))[1]

        #Calculate __wingwallCopingPerpendicularDirection
        wingwallCopingHypotenuse = cos(AllplanGeo.Angle.DegToRad(self.wingwall_oz_angle)) * self.wall_coping_height
        wingwallCopingBCatet = wingwallCopingHypotenuse * sin(AllplanGeo.Angle.DegToRad(self.wingwall_oz_angle))
        wingwallCopingBottomPoint = AllplanGeo.Point3D(self.wall_key_points['Left_Coping_Stem_End'].X, self.wall_key_points['Left_Coping_Stem_End'].Y, self.footer_depth + self.wall_height - self.wall_coping_height)
        wingwallCopingTopPoint = AllplanGeo.Point3D(wingwallCopingBottomPoint.X,
                                                    wingwallCopingBottomPoint.Y,
                                                    self.footer_depth + self.wall_height)

        wingwallCopingAnglePoint = AllplanGeo.Point3D(wingwallCopingTopPoint.X + wingwallCopingBCatet * sin(AllplanGeo.Angle.DegToRad(90 - self.skew_wingwall_angle)),
                                                      wingwallCopingTopPoint.Y - wingwallCopingBCatet * cos(AllplanGeo.Angle.DegToRad(90 - self.skew_wingwall_angle)),
                                                      wingwallCopingBottomPoint.Z + wingwallCopingHypotenuse * cos(AllplanGeo.Angle.DegToRad(self.wingwall_oz_angle)))

        self.wingwall_coping_perpendicular_direction = AllplanGeo.Vector3D(wingwallCopingBottomPoint, wingwallCopingAnglePoint)
        self.wingwall_coping_perpendicular_direction.Normalize()

        return result

    def __create_footer(self):
        """
        Returns:
            AllplanGeo.Polyhedron3D - footer 3D body
        """

        #Calculate footer left axis points
        leftAxisPnt1 = AllplanGeo.Point2D(0, 0)
        leftAxisPnt2 = AllplanGeo.Point2D(0, -self.stem_wall_length)
        leftAxisPnt3 = AllplanGeo.Point2D(0 + self.wingwall_length * sin(AllplanGeo.Angle.DegToRad(90 - self.skew_wingwall_angle)),
                                          -self.stem_wall_length - self.wingwall_length * cos(AllplanGeo.Angle.DegToRad(90 - self.skew_wingwall_angle)))
        #Calculate wingwall direction
        self.wingwall_direction = AllplanGeo.Vector2D(leftAxisPnt3, leftAxisPnt2)
        self.wingwall_direction.Normalize()

        #Calculate footer left contour points
        footerContourLeftStartPnt = AllplanGeo.Point2D(leftAxisPnt1.X - self.front_stem_footer_width, 0)
        footerContourLeftEndPnt = AllplanGeo.Point2D(leftAxisPnt3.X - self.front_wingwall_footer_width * cos(AllplanGeo.Angle.DegToRad(90 - self.skew_wingwall_angle)),
                                                     leftAxisPnt3.Y - self.front_wingwall_footer_width * sin(AllplanGeo.Angle.DegToRad(90 - self.skew_wingwall_angle)))
        footerContourLeftMiddlePnt = AllplanGeo.IntersectionCalculus(AllplanGeo.Line2D(footerContourLeftStartPnt, self.stem_direction), AllplanGeo.Line2D(footerContourLeftEndPnt, self.wingwall_direction))[1]

        #Calculate footer right contour points
        footerContourRightStartPnt = AllplanGeo.Point2D(footerContourLeftStartPnt.X + self.wall_stem_footer_width, 0)
        footerContourRightEndPnt = AllplanGeo.Point2D(footerContourLeftEndPnt.X + self.wingwall_footer_width * cos(AllplanGeo.Angle.DegToRad(90 - self.skew_wingwall_angle)),
                                                        footerContourLeftEndPnt.Y + self.wingwall_footer_width * sin(AllplanGeo.Angle.DegToRad(90 - self.skew_wingwall_angle)))
        footerContourRightMiddlePnt = AllplanGeo.IntersectionCalculus(AllplanGeo.Line2D(footerContourRightStartPnt, self.stem_direction), AllplanGeo.Line2D(footerContourRightEndPnt, self.wingwall_direction))[1]

        if footerContourLeftMiddlePnt.Y >= footerContourLeftStartPnt.Y:
            footerContourLeftMiddlePnt = AllplanGeo.IntersectionCalculus(
                AllplanGeo.Line2D(footerContourLeftStartPnt,  AllplanGeo.Vector2D(footerContourLeftStartPnt, footerContourRightStartPnt)),
                AllplanGeo.Line2D(footerContourRightStartPnt, AllplanGeo.Vector2D(footerContourRightStartPnt, footerContourLeftStartPnt)))[1]

        if footerContourRightMiddlePnt.Y >= footerContourRightStartPnt.Y:
            footerContourRightMiddlePnt = AllplanGeo.IntersectionCalculus(
                AllplanGeo.Line2D(footerContourRightStartPnt,  AllplanGeo.Vector2D(footerContourLeftEndPnt, footerContourRightEndPnt)),
                AllplanGeo.Line2D(footerContourRightEndPnt, self.wingwall_direction))[1]

        if footerContourRightMiddlePnt.Y <= footerContourRightEndPnt.Y:
            footerContourRightMiddlePnt = AllplanGeo.IntersectionCalculus(
                AllplanGeo.Line2D(footerContourLeftEndPnt,  AllplanGeo.Vector2D(footerContourLeftEndPnt, footerContourRightEndPnt)),
                AllplanGeo.Line2D(footerContourRightEndPnt, self.wingwall_direction))[1]


        #Create of footer profile 2D
        footerProfile2D = AllplanGeo.Polygon2D()
        footerProfile2D += footerContourLeftStartPnt
        footerProfile2D += footerContourRightStartPnt
        footerProfile2D += footerContourRightMiddlePnt
        footerProfile2D += footerContourRightEndPnt
        footerProfile2D += footerContourLeftEndPnt
        footerProfile2D += footerContourLeftMiddlePnt
        footerProfile2D += footerContourLeftStartPnt

        #Calculate footer OZ path
        footerPath = AllplanGeo.Polyline3D()
        footerPath += AllplanGeo.Point3D(0, 0, 0)
        footerPath += AllplanGeo.Point3D(0, 0, self.footer_depth)

        #Generate footer polyhedron
        error, result = AllplanGeo.CreatePolyhedron(footerProfile2D, AllplanGeo.Point2D(0, 0), footerPath)

        #Calculate wingwall direction
        self.wingwall_perpendicular_direction = AllplanGeo.Vector2D(footerContourLeftEndPnt, footerContourRightEndPnt)
        self.wingwall_perpendicular_direction.Normalize()

        #Save points to dictionary
        self.footer_key_points = dict()
        self.footer_key_points['Left_Start'] = footerContourLeftStartPnt
        self.footer_key_points['Left_Middle'] = footerContourLeftMiddlePnt
        self.footer_key_points['Left_End'] = footerContourLeftEndPnt
        self.footer_key_points['Right_Start'] = footerContourRightStartPnt
        self.footer_key_points['Right_Middle'] = footerContourRightMiddlePnt
        self.footer_key_points['Right_End'] = footerContourRightEndPnt



        #Calculate intersection point of right stem line footer polygon
        intersection_res, intersection_points = AllplanGeo.IntersectionCalculus(AllplanGeo.Line2D(self.footer_key_points['Left_Middle'], self.wingwall_perpendicular_direction * 999999999.0),
                                                                                self.get_footer_polygon_2D())

        self.footer_key_points['Right_Stem_Wingwall_Intersection'] = get_furthest_point_to_point_2D(intersection_points, self.footer_key_points['Left_Middle'])

        #Calculate intersection point of left stem line and footer polygon
        intersection_res, intersection_points = AllplanGeo.IntersectionCalculus(AllplanGeo.Line2D(self.footer_key_points['Right_Middle'], self.wingwall_perpendicular_direction * -999999999.0),
                                                                                self.get_footer_polygon_2D())

        self.footer_key_points['Left_Stem_Wingwall_Intersection'] = get_furthest_point_to_point_2D(intersection_points, self.footer_key_points['Right_Middle'])

        #Calculate wingwall part distance
        self.footer_wingwall_right_distance = calculate_distance_between_points_2D(self.footer_key_points['Right_Middle'], self.footer_key_points['Right_End'])
        self.footer_wingwall_left_distance = calculate_distance_between_points_2D(self.footer_key_points['Left_Middle'], self.footer_key_points['Left_End'])

        if self.footer_key_points['Right_Stem_Wingwall_Intersection'].Y == 0 and self.skew_wingwall_angle > 45.0:
            self.footer_wingwall_top_distance = calculate_distance_between_points_2D(self.footer_key_points['Left_Middle'], self.footer_key_points['Right_Start'])
        else:
            self.footer_wingwall_top_distance = calculate_distance_between_points_2D(self.footer_key_points['Left_Middle'], self.footer_key_points['Right_Stem_Wingwall_Intersection'])
        self.footer_wingwall_bottom_distance = calculate_distance_between_points_2D(self.footer_key_points['Left_End'], self.footer_key_points['Right_End'])

        return result

    def __create_keyed_construction_joint(self):
        """
        Returns:
            AllplanGeo.Polyhedron3D - keyed construction joint 3D body
        """

        #Create of footer profile 2D
        key_joint_profile_2D = AllplanGeo.Polygon2D()

        if self.skew_wingwall_angle == 90:
            key_joint_profile_2D += self.wall_key_points['KeyedJoint_Left_Center']
            key_joint_profile_2D += self.wall_key_points['KeyedJoint_Left_End']
            key_joint_profile_2D += self.wall_key_points['KeyedJoint_Right_End']
            key_joint_profile_2D += self.wall_key_points['KeyedJoint_Right_Center']
            key_joint_profile_2D += self.wall_key_points['KeyedJoint_Left_Center']
        else:
            key_joint_profile_2D += self.wall_key_points['KeyedJoint_Left_Start']
            key_joint_profile_2D += self.wall_key_points['KeyedJoint_Left_Center']
            key_joint_profile_2D += self.wall_key_points['KeyedJoint_Left_End']
            key_joint_profile_2D += self.wall_key_points['KeyedJoint_Right_End']
            key_joint_profile_2D += self.wall_key_points['KeyedJoint_Right_Center']
            key_joint_profile_2D += self.wall_key_points['KeyedJoint_Right_Start']
            key_joint_profile_2D += self.wall_key_points['KeyedJoint_Left_Start']

        #Calculate footer OZ path
        key_joint_path = AllplanGeo.Polyline3D()
        key_joint_path += AllplanGeo.Point3D(0, 0, self.footer_depth)
        key_joint_path += AllplanGeo.Point3D(0, 0, self.footer_depth + self.keyed_construction_joint_height)

        #Generate footer polyhedron
        error, result = AllplanGeo.CreatePolyhedron(key_joint_profile_2D, AllplanGeo.Point2D(0, 0), key_joint_path)

        return result

    def __create_handles(self):
        """
        Returns:
            HandleProperties list - list of PP handles
        """
        handle_list = [
                    HandleProperties("WingWallStemWallLengthHandle",
                                    AllplanGeo.Point3D(0, -self.stem_wall_length, self.footer_depth),  # handle pnt
                                    AllplanGeo.Point3D(0, 0, self.footer_depth),  # ref pnt
                                    [("StemWallLength", HandleDirection.y_dir)],
                                    HandleDirection.y_dir,
                                    distance_factor=1
                                    ),

                    HandleProperties("WingWallLengthHandle",
                                    AllplanGeo.Point3D(0 + sin(AllplanGeo.Angle.DegToRad(90 - self.skew_wingwall_angle)) * (self.wingwall_length),
                                                       -self.stem_wall_length - cos(AllplanGeo.Angle.DegToRad(90 - self.skew_wingwall_angle)) * (self.wingwall_length),
                                                        self.footer_depth),  # handle pnt
                                    AllplanGeo.Point3D(0, -self.stem_wall_length, self.footer_depth),  # ref pnt
                                    [("WingwallLength", HandleDirection.point_dir)],
                                    HandleDirection.point_dir,
                                    distance_factor=1
                                    ),
                       ]

        return handle_list

    def get_wingwall_footer_polygon_2D(self):

        footer_polygon_2D = AllplanGeo.Polygon2D()

        if self.skew_wingwall_angle == 90:
            footer_polygon_2D += self.footer_key_points['Left_End']
            footer_polygon_2D += self.footer_key_points['Left_Middle']
            footer_polygon_2D += self.footer_key_points['Right_Middle']
            footer_polygon_2D += self.footer_key_points['Right_End']
            footer_polygon_2D += self.footer_key_points['Left_End']
        else:
            if self.footer_wingwall_left_distance > self.footer_wingwall_right_distance:
                footer_polygon_2D += self.footer_key_points['Left_End']
                footer_polygon_2D += self.footer_key_points['Left_Middle']


                if self.footer_key_points['Left_Middle'].Y != self.footer_key_points['Right_Stem_Wingwall_Intersection'].Y:
                    footer_polygon_2D += self.footer_key_points['Right_Stem_Wingwall_Intersection']

                if self.footer_key_points['Right_Stem_Wingwall_Intersection'].X < self.footer_key_points['Right_Start'].X:
                    footer_polygon_2D += self.footer_key_points['Right_Start']

                if self.footer_key_points['Right_Middle'] != self.footer_key_points['Right_End']:
                    footer_polygon_2D += self.footer_key_points['Right_Middle']

                footer_polygon_2D += self.footer_key_points['Right_End']
                footer_polygon_2D += self.footer_key_points['Left_End']
            else:
                footer_polygon_2D += self.footer_key_points['Left_End']
                footer_polygon_2D += self.footer_key_points['Left_Middle']
                footer_polygon_2D += self.footer_key_points['Left_Stem_Wingwall_Intersection']
                footer_polygon_2D += self.footer_key_points['Right_Middle']
                footer_polygon_2D += self.footer_key_points['Right_End']
                footer_polygon_2D += self.footer_key_points['Left_End']

        return footer_polygon_2D

    def get_footer_polygon_2D(self):
        """
        Returns:
            AllplanGeo.Polygon2D - footer polygon with concrete cover side inner padding
        """
        #Generate polygon
        footer_polygon_2D = AllplanGeo.Polygon2D()
        footer_polygon_2D += self.footer_key_points['Left_Start']
        footer_polygon_2D += self.footer_key_points['Right_Start']
        footer_polygon_2D += self.footer_key_points['Right_Middle']
        footer_polygon_2D += self.footer_key_points['Right_End']
        footer_polygon_2D += self.footer_key_points['Left_End']
        footer_polygon_2D += self.footer_key_points['Left_Middle']
        footer_polygon_2D += self.footer_key_points['Left_Start']

        return footer_polygon_2D
