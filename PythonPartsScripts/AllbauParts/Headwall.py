#  Initial development – Allbau Software GmbH, http://www.allplan-tools.de
"""
Script for the creation of Headwall
"""

import math
import webbrowser
from .part_version import *

import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_Reinforcement as AllplanReinf
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_IFW_ElementAdapter as AllplanElementAdapter
import NemAll_Python_IFW_Input as AllplanIFW
import NemAll_Python_Utility as AllplanUtil
from BuildingElementListService import BuildingElementListService

import StdReinfShapeBuilder.GeneralReinfShapeBuilder as GeneralShapeBuilder
import StdReinfShapeBuilder.LinearBarPlacementBuilder as LinearBarBuilder

import GeometryValidate as GeometryValidate

from StdReinfShapeBuilder.ConcreteCoverProperties import ConcreteCoverProperties
from StdReinfShapeBuilder.ReinforcementShapeProperties import ReinforcementShapeProperties
from StdReinfShapeBuilder.RotationAngles import RotationAngles

from HandleDirection import HandleDirection
from HandleProperties import HandleProperties
from PythonPart import View2D3D, PythonPart

from .PolygonBarPlacementHelper import PolygonBarPlacementHelper, BarOrientation
from .Headwall_View import HeadwallView
from .InchesHelper import feet_inches_to_mm


# Method for checking the supported versions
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

# button presses   
def on_control_event(build_ele, event_id):
    print ("============================================")
    print ("on_control_event called, eventId: ", event_id)
    print ("============================================")
    
    APP_name = 'Headwall'
    
    if event_id == 1000:
        print("event fired: ", event_id)
        webbrowser.open(headwall_youtube)
        return True
    elif event_id == 2000:
        print("event fired: ", event_id)
        webbrowser.open('mailto:' + email_address + '?subject=' + email_subject + APP_name + ' ' + headwall_version + '&body=' + email_body)
        return True
    else:
        print("unknown event id ", event_id)

    return False

# Method for element creation
def create_element(build_ele, doc):
    """
    Creation of element

    Args:
        build_ele: the building element.
        doc:       input document

    Returns:
            tuple  with created elements, handles and (optional) reinforcement.
    """

    headwall = Headwall(build_ele, doc)

    return headwall.create()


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


class Headwall:
    """
    Definition of class Headwall
    """
    def __init__(self, build_ele, doc):
        """
        Initialisation of class Headwall

        Args:
            build_ele: the building element
        """
        self.doc                    = doc
        self.model_ele_list         = []
        self.reinf_ele_list         = []
        self.view_ele_list          = []
        self.handle_list            = []
        self.build_ele              = build_ele

        self.is_PP                  = build_ele.isPP.value
        self.include_view           = build_ele.CreateView.value
        self.include_reinforcement  = build_ele.IncludeReinf.value

        # Main geometry fields
        self.height             = build_ele.Height.value
        self.back_wall_width    = build_ele.BackWallWidth.value
        self.slab_width         = build_ele.SlabWidth.value
        self.floor_length       = build_ele.FloorLength.value
        self.slab_thickness     = build_ele.SlabThickness.value
        self.wall_thickness     = build_ele.WallThickness.value
        self.slope_length       = build_ele.SlopeLength.value
        self.slope_height       = build_ele.SlopeHeight.value
        self.apron_height       = build_ele.ApronHeight.value
        self.apron_thickness    = build_ele.ApronThickness.value

        # Hole fields
        self.pipe_side_diameter     = build_ele.PipeSideDiameter.value
        self.stream_side_diameter   = build_ele.StreamSideDiameter.value
        self.hole_up                = build_ele.HoleUp.value
        self.is_stepped             = build_ele.Stepped.value
        self.step_depth             = build_ele.StepDepth.value

        # Reinforcement fields
        # General Settings
        self.concrete_grade = build_ele.ReinfConcreteGrade.value
        self.steel_grade    = build_ele.ReinfSteelGrade.value
        self.bending_roller = build_ele.ReinfBendingRoller.value
        # wall rebars
        self.wall_diameter                 = build_ele.WallRebarDiameter.value
        self.wall_spacing                  = build_ele.WallRebarSpacing.value
        self.wall_concrete_cover_wing_wall = build_ele.WallRebarConcreteCoverToWingWall.value
        self.wall_concrete_cover_back_wall = build_ele.WallRebarConcreteCoverToBackWall.value
        self.wall_concrete_cover           = build_ele.WallRebarConcreteCoverEdge.value
        # back wall rebars
        self.back_wall_diameter                 = build_ele.BackWallRebarDiameter.value
        self.back_wall_concrete_cover_top       = build_ele.BackWallRebarConcreteCoverTop.value
        self.back_wall_concrete_cover_bottom    = build_ele.BackWallRebarConcreteCoverBottom.value
        self.back_wall_concrete_cover_edge      = build_ele.BackWallRebarConcreteCoverEdge.value
        self.back_wall_concrete_cover_to_hole   = build_ele.BackWallRebarConcreteCoverToHole.value
        self.back_wall_spacing_hor_top_str      = build_ele.BackWallSpacingHorizontalTop.value
        self.back_wall_spacing_hor_bot_str      = build_ele.BackWallSpacingHorizontalBottom.value
        self.back_wall_spacing_ver_str          = build_ele.BackWallSpacingVertical.value

        self.right_vertical_back_wall_end_point = AllplanGeo.Point3D(self.back_wall_width / 2., 0, 0)

        # slab rebars
        self.slab_diameter              = build_ele.SlabRebarDiameter.value
        self.slab_spacing               = build_ele.SlabRebarSpacing.value
        self.slab_concrete_cover_bottom = build_ele.SlabRebarConcreteCoverBottom.value
        self.slab_concrete_cover_floor  = build_ele.SlabRebarConcreteCoverFloor.value
        self.slab_concrete_cover        = build_ele.SlabRebarConcreteCoverInside.value
        # corner rebars
        self.corner_concrete_cover_start= build_ele.CornerRebarConcreteCoverStart.value
        self.corner_concrete_cover_end  = build_ele.CornerRebarConcreteCoverEnd.value
        self.corner_concrete_cover_top  = build_ele.SlabRebarConcreteCoverFloor.value
        self.corner_diameter            = build_ele.CornerRebarDiameter.value
        self.corner_spacing             = build_ele.CornerRebarSpacing.value
        self.corner_length_in_wall      = build_ele.CornerRebarLengthInWall.value
        self.corner_length_in_slab      = build_ele.CornerRebarLengthInSlab.value
        # corner rebars back wall
        self.corner_back_wall_concrete_cover_start  = (build_ele.CornerRebarBackWallConcreteCoverStart.value + build_ele.StreamSideDiameter.value / 2.)
        self.corner_back_wall_concrete_cover_end    = build_ele.CornerRebarBackWallConcreteCoverEnd.value
        self.corner_back_wall_concrete_cover_top    = build_ele.SlabRebarConcreteCoverFloor.value
        self.corner_back_wall_concrete_cover_to_hole= build_ele.CornerRebarConcreteCoverHole.value
        self.corner_back_wall_diameter              = build_ele.CornerRebarBackWallDiameter.value
        self.corner_back_wall_spacing               = build_ele.CornerRebarBackWallSpacing.value
        self.corner_back_wall_length_in_wall        = build_ele.CornerRebarBackWallLengthInWall.value
        self.corner_back_wall_length_in_slab        = build_ele.CornerRebarBackWallLengthInSlab.value

        # cross rebars back wall
        self.cross_top_placement                         = build_ele.CrossTopPlacement.value
        self.cross_bottom_placement                      = build_ele.CrossBottomPlacement.value
        self.cross_back_wall_diameter                    = build_ele.CrossRebarDiameter.value
        self.cross_back_wall_concrete_cover_to_hole      = build_ele.CrossRebarConcreteCoverHole.value
        self.cross_back_wall_concrete_cover_to_back_wall = build_ele.CrossRebarConcreteCoverToBackWall.value
        self.cross_hook_length_in_wall                   = build_ele.CrossRebarHookLengthInWall.value
        self.cross_distance_between_ends                 = build_ele.CrossRebarDistanceBetweenEnds.value
        
        # style_props
        self.com_prop = AllplanBaseElements.CommonProperties()
        if build_ele.UseGlobalProperties.value == 1:
            self.com_prop.GetGlobalProperties()
        else:
            self.com_prop.Color             = build_ele.Color.value
            self.com_prop.ColorByLayer      = build_ele.ColorByLayer.value
            self.com_prop.Pen               = build_ele.Pen.value
            self.com_prop.PenByLayer        = build_ele.PenByLayer.value
            self.com_prop.Stroke            = build_ele.Stroke.value
            self.com_prop.StrokeByLayer     = build_ele.StrokeByLayer.value
            self.com_prop.Layer             = build_ele.Layer.value
            self.com_prop.use_global_props  = build_ele.UseGlobalProperties.value

        # View fields
        self.view_to_drawing_file   = True # build_ele.ViewToDrawingFile.value
        self.view_to_drawing_file_number = 10 # build_ele.ViewToDrawingFileNumber.value

        self.plan_view_base_point   = build_ele.PlanViewBasePnt.value
        self.front_view_base_point  = build_ele.FrontViewBasePnt.value
        self.side_view_base_point   = build_ele.SideViewBasePnt.value

        self.plan_view_label_offset     = build_ele.PlanViewLabelOffset.value
        self.front_view_label_offset    = build_ele.FrontViewLabelOffset.value
        self.side_view_label_offset     = build_ele.SideViewLabelOffset.value

        self.plan_view_dim_offset_data  = {
            "floor_length"              : build_ele.PlanFloorLengthDim.value,
            "slab_width"                : build_ele.PlanSlabWidthDim.value,
            "back_wall_width"           : build_ele.PlanBackWallWidthDim.value,
            "pp_front_width"            : build_ele.PlanPPFrontWidthDim.value,
            "pp_back_width"             : build_ele.PlanPPBackWidthDim.value,
            "slope_length"              : build_ele.PlanSlopeLengthDim.value,
            "wall_wo_slope_length"      : build_ele.PlanWallLengthWOSlopeDim.value,
            "wall_thickness"            : build_ele.PlanWallThicknessDim.value,
            "slab_bar_spacing"          : build_ele.PlanSlabBarSpacingDim.value,
            "wall_bar_spacing"          : build_ele.PlanWallBarSpacingDim.value
            }
        self.front_view_dim_offset_data  = {
            "height"                    : build_ele.FrontHeightDim.value,
            "slope_height"              : build_ele.FrontSlopeHeightDim.value,
            "wall_height_wo_slope"      : build_ele.FrontWallHeightWOSlopeDim.value,
            "apron_free_height"         : build_ele.FrontApronFreeHeightDim.value,
            "slab_width"                : build_ele.FrontSlabWidthDim.value
            }
        self.side_view_dim_offset_data  = {
            "height"                    : build_ele.SideHeightDim.value,
            "slab_thickness"            : build_ele.SideSlabThicknessDim.value,
            "apron_height"              : build_ele.SideApronHeightDim.value,
            "slab_to_slope_dim"         : build_ele.SideSlabToSlopeDim.value,
            "apron_thickness"           : build_ele.SideApronThicknessDim.value,
            "back_wall_thickness"       : build_ele.SideBackWallThicknessDim.value,
            "slab_bar_spacing"          : build_ele.SideSlabBarSpacingDim.value,
            "wall_bar_spacing"          : build_ele.SideWallBarSpacingDim.value
            }

        # reinf label fields
        self.reinf_label_options = {
            "show_pos_number": build_ele.ReinfLabelShowPositionNumber.value,
            "show_diameter": build_ele.ReinfLabelShowDiameter.value,
            "show_steel_grade": build_ele.ReinfLabelShowSteelGrade.value,
            "show_distance": build_ele.ReinfLabelShowDistance.value,
            "show_benging_shape": build_ele.ReinfLabelShowBendingShape.value
            }

        self.labeled_side_wall_bar_number          = None
        self.labeled_back_wall_bar_number          = None
        self.labeled_slab_bar_number               = None
        self.labeled_corner_bar_number             = None
        self.labeled_corner_back_wall_bar_number   = None
        self.labeled_cross_bar1_number             = None
        self.labeled_cross_bar2_number             = None

        self.create_side_wall_bar_label         = build_ele.CreateSideWallBarLabel.value
        self.create_back_wall_bar_label         = build_ele.CreateBackWallBarLabel.value
        self.create_slab_bar_label              = build_ele.CreateSlabBarLabel.value
        self.create_corner_bar_label            = build_ele.CreateCornerBarLabel.value
        self.create_corner_back_wall_bar_label  = build_ele.CreateCornerBackWallBarLabel.value
        self.create_cross_bar_label             = build_ele.CreateCrossBarLabel.value
        
        self.side_wall_bar_label_offset         = build_ele.WallBarLabelOffset.value
        self.back_wall_bar_label_offset         = build_ele.BackWallBarLabelOffset.value
        self.slab_bar_label_offset              = build_ele.SlabBarLabelOffset.value
        self.corner_bar_label_offset            = build_ele.CornerBarLabelOffset.value
        self.corner_back_wall_bar_label_offset  = build_ele.CornerBackWallBarLabelOffset.value
        self.cross_bar_label_offset             = build_ele.CrossBarLabelOffset.value
        # Additional crutch for text document with all the values being rewrited if nothing else is changed
        build_ele.HiddenValue.value += 1


    def create(self):
        """
        Create the elements

        Args:

        Returns:
            tuple  with created elements and handles.
        """
        self.model_ele_list.extend(self.create_geometry())
        if self.include_reinforcement:
            self.get_reinforcement_positions()
            self.reinf_ele_list.extend(self.create_reinforcement())

        if self.is_PP:
            self.create_python_part()
        else:
            self.model_ele_list.extend(self.reinf_ele_list)
            
        if self.create_view():
            self.model_ele_list.extend(self.view_ele_list)
        
        return (self.model_ele_list, self.handle_list)

    def create_geometry(self):
        """
        Create geometry of headwall
        
        Args:
        
        Returns:
            geometry
        """
        geometry = []
        is_stepped = self.is_stepped

        #------------------Walls--------------------
        additional_length = 0
        a = self.floor_length - self.wall_thickness
        b = (self.slab_width - self.back_wall_width) / 2
        betta = math.atan(b / a)
        
        alpha = (math.pi/2 - betta) / 2
        additional_length = math.tan(alpha) * self.wall_thickness
        
        #wall polygon
        start_point = AllplanGeo.Point3D(-self.slab_width / 2., 0, 0)
        end_point = AllplanGeo.Point3D(-self.back_wall_width / 2., self.floor_length - self.wall_thickness, 0)

        add_vec = AllplanGeo.Vector3D(start_point, end_point)
        length = add_vec.GetLength()
        add_vec.Normalize(additional_length)

        wall_base_pol = AllplanGeo.Polygon3D()
        wall_base_pol += AllplanGeo.Point3D(0, 0, 0)
        if self.slope_height != 0. and self.slope_length != 0.:
            wall_base_pol += AllplanGeo.Point3D(0, 0, self.height - self.slope_height)
            wall_base_pol += AllplanGeo.Point3D(0, self.slope_length, self.height)
        else:
            wall_base_pol += AllplanGeo.Point3D(0, 0.00000001, self.height)
            wall_base_pol += AllplanGeo.Point3D(0, 0, self.height-0.00000001)
        wall_base_pol += AllplanGeo.Point3D(0, length + additional_length, self.height)
        wall_base_pol += AllplanGeo.Point3D(0, length + additional_length, 0)
        wall_base_pol += AllplanGeo.Point3D(0, 0, 0)
        
        self.wall_betta_angle = betta
        wall_matrix = RotationAngles(0, 0, -math.degrees(self.wall_betta_angle)).get_rotation_matrix()
        wall_matrix.Translate(AllplanGeo.Vector3D(-self.slab_width / 2., 0, 0))
        left_wall_poly = AllplanGeo.Transform(wall_base_pol, wall_matrix)
        
        _err, wall_normal = left_wall_poly.GetPlane()
        wall_normal = wall_normal.GetVector()
        wall_normal.Normalize(self.wall_thickness)

        wall_path = AllplanGeo.Polyline3D()
        wall_path += start_point
        wall_path += start_point + wall_normal

        _err, left_wall = AllplanGeo.CreatePolyhedron(left_wall_poly, wall_path)
        self.left_wall = left_wall

        self.wall_normal = wall_normal
        self.left_wall_poly = left_wall_poly
        #right wall
        mirror_plane = AllplanGeo.Plane3D(AllplanGeo.Point3D(), AllplanGeo.Vector3D(1, 0, 0))
        right_wall = AllplanGeo.Mirror(self.left_wall, mirror_plane)
        self.right_wall = right_wall
        

        #------------------Slab--------------------
        base_pol = AllplanGeo.Polygon3D()
        base_pol += AllplanGeo.Point3D(-self.slab_width / 2., 0, 0)
        base_pol += AllplanGeo.Point3D(-self.back_wall_width / 2., self.floor_length - self.wall_thickness, 0)
        base_pol += AllplanGeo.Point3D(self.back_wall_width / 2., self.floor_length - self.wall_thickness, 0)
        base_pol += AllplanGeo.Point3D(self.slab_width / 2., 0, 0)
        base_pol += AllplanGeo.Point3D(-self.slab_width / 2., 0, 0)

        path = AllplanGeo.Polyline3D()
        path += AllplanGeo.Point3D(0, 0, 0)
        path += AllplanGeo.Point3D(0, 0, self.slab_thickness)

        _err, slab = AllplanGeo.CreatePolyhedron(base_pol, path)
        self.slab = slab


        #-------------------Apron-------------------
        point1 = AllplanGeo.Point3D(-self.slab_width / 2., 0, 0)
        point2 = AllplanGeo.Transform(AllplanGeo.Point3D(-self.wall_thickness, 0, 0), wall_matrix)

        axis1 = AllplanGeo.Axis3D(AllplanGeo.Point3D(0, self.apron_thickness, 0), AllplanGeo.Vector3D(-1, 0, 0))
        axis2 = AllplanGeo.Axis3D(point2, add_vec)
        _err, point3 = AllplanGeo.IntersectionCalculus(axis1, axis2)
        
        apron_base_pol = AllplanGeo.Polygon3D()
        apron_base_pol += point1
        apron_base_pol += point2
        apron_base_pol += point3
        apron_base_pol += AllplanGeo.Mirror(point3, mirror_plane)
        apron_base_pol += AllplanGeo.Mirror(point2, mirror_plane)
        apron_base_pol += AllplanGeo.Mirror(point1, mirror_plane)
        apron_base_pol += point1

        apron_path = AllplanGeo.Polyline3D()
        apron_path += AllplanGeo.Point3D(0, 0, 0)
        apron_path += AllplanGeo.Point3D(0, 0, -self.apron_height + self.slab_thickness)

        _err, apron = AllplanGeo.CreatePolyhedron(apron_base_pol, apron_path)
        
        back_wall = AllplanGeo.Polyhedron3D.CreateCuboid(AllplanGeo.Point3D(-self.back_wall_width / 2. - additional_length, self.floor_length - self.wall_thickness, 0),
                                                         AllplanGeo.Point3D(self.back_wall_width / 2. + additional_length, self.floor_length, self.height))
        
        self.back_wall = back_wall
        _err, back_wall = AllplanGeo.CreateBRep3D(back_wall)

        self.hole = self.create_hole(is_stepped)
        if self.hole:
            _err, back_wall = AllplanGeo.MakeSubtraction(back_wall, self.hole)
        
        #Connect all geometry elements into one geo_body
        _err, slab = AllplanGeo.CreateBRep3D(slab)
        _err, left_wall = AllplanGeo.CreateBRep3D(left_wall)
        _err, right_wall = AllplanGeo.CreateBRep3D(right_wall)
        _err, apron = AllplanGeo.CreateBRep3D(apron)
        geo_body = slab
        _err, geo_body = AllplanGeo.MakeUnion(geo_body, left_wall)
        _err, geo_body = AllplanGeo.MakeUnion(geo_body, right_wall)
        _err, geo_body = AllplanGeo.MakeUnion(geo_body, apron)
        _err, geo_body = AllplanGeo.MakeUnion(geo_body, back_wall)

        if not _err and geo_body.IsValid():
            _, polyhedron = AllplanGeo.CreatePolyhedron(geo_body, AllplanGeo.ApproximationSettings(
                AllplanGeo.eApproximationSettingsType.ASET_BREP_TESSELATION, 0.5))
            main_geometry = AllplanBasisElements.ModelElement3D(self.com_prop, polyhedron)

            geometry.append(main_geometry)
        # geometry.append(AllplanBasisElements.ModelElement3D(self.com_prop, geo_body))
        # For calculating length between rebars that are in reinforcement labels
        self.build_ele.CornerRebarLength.value = self.build_ele.SlabRebarSpacing.value / math.cos(self.wall_betta_angle)
        self.build_ele.SlabRebarLength.value = self.build_ele.SlabRebarSpacing.value / math.cos(self.wall_betta_angle)

        return geometry

    def create_hole(self, is_stepped):
        """
        Create geometry of hole in headwall
        
        Args:
            is_stepped: true if hole is stepped
        
        Returns:
            hole geometry
        """
        geometry = None

        wall_thickness          = self.wall_thickness
        pipe_side_diameter      = self.pipe_side_diameter
        stream_side_diameter    = self.stream_side_diameter
        step_depth              = self.step_depth
        hole_up                 = self.hole_up
        
        center = AllplanGeo.Point3D(0, self.floor_length, self.slab_thickness + hole_up + stream_side_diameter / 2.)
        self.hole_center = center
        axis = AllplanGeo.AxisPlacement3D(center, AllplanGeo.Vector3D(1, 0, 0), AllplanGeo.Vector3D(0, -1, 0))

        if is_stepped:
            outer_cyl = AllplanGeo.BRep3D.CreateCylinder(axis, pipe_side_diameter / 2., step_depth, True, True)
            inner_cyl = AllplanGeo.BRep3D.CreateCylinder(axis, stream_side_diameter / 2., wall_thickness, True, True)
            err, stepped_hole = AllplanGeo.MakeUnion(outer_cyl, inner_cyl)
            if err == AllplanGeo.eOK:
                geometry = stepped_hole
        else:
            apex     = wall_thickness
            major    = pipe_side_diameter / 2.
            minor    = stream_side_diameter / 2.
            apex_point  = AllplanGeo.Point3D(0, 0, apex)

            cone = AllplanGeo.Cone3D(axis, major, minor, apex_point)
            cone = AllplanGeo.BRep3D.CreateCone(cone)
            geometry = cone

        return geometry

    def create_reinforcement(self):
        """
        Create reinforcements for headwall
        
        Args:
        
        Returns:
            list of reinforcements
        """
        reinforcement = []

        reinforcement.extend(self.create_long_rebars())
        reinforcement.extend(self.create_cross_rebars())

        return reinforcement

    def create_cross_rebars(self):
        """
        Create cross reinforcements for headwall
        
        Args:
        
        Returns:
            list of cross reinforcements
        """
        reinforcement = []

        reinforcement.extend(self.create_cross_back_wall_rebars())

        return reinforcement

    def create_cross_back_wall_rebars(self):
        reinforcement = []

        matrix = AllplanGeo.Matrix3D()
        matrix.Reflection(AllplanGeo.Plane3D(AllplanGeo.Point3D(), AllplanGeo.Vector3D(1, 0, 0)))

        top_shape_polyline = self.create_top_cross_bar_shape_polyline()
        if self.cross_top_placement:
            left_bar_placement = self.create_top_cross_bar_placement(top_shape_polyline)
            reinforcement.append(left_bar_placement)
            reinforcement[-1].SetPositionNumber(self.labeled_cross_bar1_number)

            right_bar_placement = self.create_top_cross_bar_placement(top_shape_polyline)
            right_bar_placement.Transform(matrix)
            reinforcement.append(right_bar_placement)
            reinforcement[-1].SetPositionNumber(self.labeled_cross_bar1_number)

        if self.cross_bottom_placement:
            bottom_shape_polyline = self.create_bottom_cross_bar_shape_polyline(top_shape_polyline)
            left_bar_placement = self.create_top_cross_bar_placement(bottom_shape_polyline)
            reinforcement.append(left_bar_placement)
            reinforcement[-1].SetPositionNumber(self.labeled_cross_bar2_number)
            
            right_bar_placement = self.create_top_cross_bar_placement(bottom_shape_polyline)
            right_bar_placement.Transform(matrix)
            reinforcement.append(right_bar_placement)
            reinforcement[-1].SetPositionNumber(self.labeled_cross_bar2_number)
            
        return reinforcement

    def create_top_cross_bar_shape_polyline(self):
        y = self.floor_length - self.wall_thickness + self.cross_back_wall_concrete_cover_to_back_wall + self.cross_back_wall_diameter/2.
        z = self.slab_thickness + self.hole_up + self.stream_side_diameter / 2.
        circle_center_point = AllplanGeo.Point3D(0, y, z)
        circle_radius = get_inner_radius_of_cone(self.hole, circle_center_point)

        x = self.right_vertical_back_wall_end_point.X + 25.4
        z = self.height - self.back_wall_concrete_cover_top
        start_bar_point = AllplanGeo.Point3D(x, y, z)

        # calc direction vector from start point to next
        vec = AllplanGeo.Vector3D(circle_center_point, start_bar_point)
        dist = vec.GetLength()
        angle = math.acos(circle_radius / dist)

        axis = AllplanGeo.Axis3D(circle_center_point, AllplanGeo.Vector3D(0, 1, 0))
        new_vec = AllplanGeo.Rotate(vec, axis, AllplanGeo.Angle(-angle))
        new_vec.Normalize(circle_radius + self.cross_back_wall_concrete_cover_to_hole + self.cross_back_wall_diameter/2.)
        second_point = circle_center_point + new_vec

        bar_direction = AllplanGeo.Vector3D(start_bar_point, second_point)
        bar_axis = AllplanGeo.Axis3D(start_bar_point, bar_direction)

        # calc intermediate bar point
        wall_normal = self.wall_normal
        wall_normal.Normalize(self.wall_concrete_cover_wing_wall + self.cross_back_wall_diameter/2.)
        moved_wall_poly = AllplanGeo.Move(self.left_wall_poly, wall_normal)
        _, moved_wall_plane = moved_wall_poly.GetPlane()
        _, intermediate_bar_point = AllplanGeo.IntersectionCalculus(bar_axis, moved_wall_plane, 0.001)

        # choose point
        z = self.slab_thickness - self.corner_back_wall_concrete_cover_top - self.cross_back_wall_diameter/2.
        slab_plane = AllplanGeo.Plane3D(AllplanGeo.Point3D(0, 0, z), AllplanGeo.Vector3D(0, 0, 1))
        _, intersection_point = AllplanGeo.IntersectionCalculus(bar_axis, slab_plane, 0.001)
        if intermediate_bar_point.Z < intersection_point.Z:
            intermediate_bar_point = intersection_point
        
        # move intermediate bar point by hook length in local wall coordinates
        translation_matrix = moved_wall_plane.GetTransformationMatrix()
        translation_matrix.GaussInvert()
        local_original_point = intermediate_bar_point * translation_matrix

        move_vec = AllplanGeo.Vector3D(1, 0, 0)
        move_vec.Normalize(self.cross_hook_length_in_wall)
        local_end_bar_point = local_original_point + move_vec
        
        to_global_matrix = moved_wall_plane.GetTransformationMatrix()
        end_bar_point = local_end_bar_point * to_global_matrix

        # create cross bar shape polyline
        shape_pol = AllplanGeo.Polyline3D()
        shape_pol += start_bar_point
        shape_pol += intermediate_bar_point
        shape_pol += end_bar_point

        return shape_pol

    def create_bottom_cross_bar_shape_polyline(self, top_shape_polyline):
        start_bar_point = top_shape_polyline.GetPoint(2) + AllplanGeo.Vector3D(0, 0, -self.cross_distance_between_ends - self.cross_back_wall_diameter)
        intermediate_bar_point = top_shape_polyline.GetPoint(1) + AllplanGeo.Vector3D(0, 0, -self.cross_distance_between_ends - self.cross_back_wall_diameter)

        #calc end bar point
        y = self.floor_length - self.wall_thickness + self.cross_back_wall_concrete_cover_to_back_wall + self.cross_back_wall_diameter/2.
        z = self.slab_thickness + self.hole_up + self.stream_side_diameter / 2.
        circle_center_point = AllplanGeo.Point3D(0, y, z)
        circle_radius = get_inner_radius_of_cone(self.hole, circle_center_point)
        
        # calc direction vector from intermediate point to end
        vec = AllplanGeo.Vector3D(circle_center_point, intermediate_bar_point)
        dist = vec.GetLength()
        angle = math.acos(circle_radius / dist)

        axis = AllplanGeo.Axis3D(circle_center_point, AllplanGeo.Vector3D(0, 1, 0))
        new_vec = AllplanGeo.Rotate(vec, axis, AllplanGeo.Angle(-angle))
        new_vec.Normalize(circle_radius + self.cross_back_wall_concrete_cover_to_hole + self.cross_back_wall_diameter/2.)
        second_point = circle_center_point + new_vec

        bar_direction = AllplanGeo.Vector3D(intermediate_bar_point, second_point)
        bar_axis = AllplanGeo.Axis3D(intermediate_bar_point, bar_direction)

        # calc end bar point
        slab_plane = AllplanGeo.Plane3D(AllplanGeo.Point3D(0, 0, self.slab_thickness), AllplanGeo.Vector3D(0, 0, 1))
        _, end_bar_point = AllplanGeo.IntersectionCalculus(bar_axis, slab_plane, 0.001)

        # choose point
        wall_normal = self.wall_normal
        wall_normal.Normalize(self.wall_concrete_cover_wing_wall + self.cross_back_wall_diameter/2.)
        moved_wall_poly = AllplanGeo.Move(self.left_wall_poly, wall_normal)
        mirror_plane = AllplanGeo.Plane3D(AllplanGeo.Point3D(), AllplanGeo.Vector3D(1, 0, 0))
        moved_wall_poly = AllplanGeo.Mirror(moved_wall_poly, mirror_plane)

        _, moved_wall_plane = moved_wall_poly.GetPlane()
        _, intersection_point = AllplanGeo.IntersectionCalculus(bar_axis, moved_wall_plane, 0.001)
        if end_bar_point.Z < intersection_point.Z:
            end_bar_point = intersection_point

        # create cross bar shape polyline
        shape_pol = AllplanGeo.Polyline3D()
        shape_pol += start_bar_point
        shape_pol += intermediate_bar_point
        shape_pol += end_bar_point

        return shape_pol

    def create_top_cross_bar_placement(self, shape_pol):
        br_list = AllplanUtil.VecDoubleList()
        br_list[:] = [4]

        shape = AllplanReinf.BendingShape(shape_pol, br_list, self.cross_back_wall_diameter,
                                          self.steel_grade, self.concrete_grade,
                                          AllplanReinf.BendingShapeType.LongitudinalBar)

        placement = AllplanReinf.BarPlacement(1, 1, 
                                              AllplanGeo.Vector3D(), 
                                              AllplanGeo.Point3D(),
                                              AllplanGeo.Point3D(), 
                                              shape)
        return placement

    def create_long_rebars(self):
        """
        Create longitudinal reinforcements for headwall
        
        Args:
        
        Returns:
            list of longitudinal reinforcements
        """
        reinforcement = []
        reinforcement.extend(self.create_long_slab_rebars())
        reinforcement.extend(self.create_long_wall_rebars())
        reinforcement.extend(self.create_long_back_wall_rebars())
        reinforcement.extend(self.create_long_corner_rebars(self.create_left_long_corner_rebars))
        reinforcement[-1].SetPositionNumber(self.labeled_corner_bar_number)
        reinforcement.extend(self.create_long_corner_rebars_back_wall_hole())
        reinforcement.extend(self.create_long_corner_rebars(self.create_back_wall_left_rebars))
        reinforcement[-1].SetPositionNumber(self.labeled_corner_back_wall_bar_number)
        return reinforcement

    def create_long_slab_rebars(self):
        """
        Create longitudinal slab reinforcements for headwall
        
        Args:
        
        Returns:
            list of reinforcements
        """
        reinforcement = []
        
        helper = PolygonBarPlacementHelper()
        slab_bottom_polygon = self.get_slab_bottom_polygon()
        slab_long_move_vector = AllplanGeo.Vector3D(0, 0, 1)
        slab_long_move_vector.Normalize(self.slab_thickness - self.slab_concrete_cover_floor - self.slab_diameter / 2)
        slab_long_polygon = AllplanGeo.Move(slab_bottom_polygon, slab_long_move_vector)
        

        slab_long_move_vector.Normalize(-self.slab_diameter)
        slab_cross_polygon = AllplanGeo.Move(slab_long_polygon, slab_long_move_vector)

        bend_length = self.apron_height - self.slab_concrete_cover_floor - self.slab_concrete_cover_bottom - self.slab_diameter / 2.
        if self.apron_height == self.slab_thickness:
            bend_length = 0.
        print("slab spacing", self.slab_spacing)
        reinforcement.extend(helper.create_polygon_bar_placement(slab_long_polygon, BarOrientation.Vertical, self.slab_spacing, self.slab_diameter,
                                                                 self.slab_concrete_cover, self.steel_grade, self.concrete_grade, 1, 4, bend_length, True))
        self.slab_cross_bar_placement_start = reinforcement[(math.ceil(len(reinforcement)/2) - 1)]
        reinforcement.extend(helper.create_polygon_bar_placement(slab_cross_polygon, BarOrientation.Horizontal, self.slab_spacing, self.slab_diameter,
                                                                 self.slab_concrete_cover, self.steel_grade, self.concrete_grade, self.labeled_slab_bar_number, 0., 0.))
        test_reinf = reinforcement[-1]

        # offset from slab front to to first horizontal slab rebar
        rebar_offset = self.corner_diameter + self.slab_diameter / 2
        self.corner_concrete_cover_start = test_reinf.GetBendingShape().GetShapePolyline()[0].Y - rebar_offset
        self.corner_concrete_cover_end = self.floor_length - test_reinf.GetEndBendingShape().GetShapePolyline()[0].Y - rebar_offset

        if not self.apron_height == self.slab_thickness:
            z_max = self.slab_thickness - self.slab_concrete_cover_floor - self.slab_diameter
            z_min = -self.apron_height + self.slab_thickness + self.slab_concrete_cover_bottom
            reinforcement.extend(helper.create_apron_additional_bar_placement(slab_bottom_polygon, z_max, z_min, self.slab_spacing, self.slab_diameter, self.slab_concrete_cover, self.steel_grade, self.concrete_grade))

        return reinforcement

    def create_long_wall_rebars(self):
        """
        Create longitudinal wall reinforcements for headwall
        
        Args:
        
        Returns:
            list of reinforcements
        """
        reinforcement = []
        helper = PolygonBarPlacementHelper()

        #left wall 
        #move polygons inside the wall
        poly_long_move_vector = self.wall_normal
        poly_long_move_vector.Normalize(self.wall_concrete_cover_wing_wall + self.wall_diameter/2.)
        poly_long = AllplanGeo.Move(self.left_wall_poly, poly_long_move_vector)
        
        poly_long_move_vector.Normalize(self.wall_diameter)
        poly_cross = AllplanGeo.Move(poly_long, poly_long_move_vector)

        #create reinf
        print("wall spacing", self.wall_spacing)
        reinforcement.extend(helper.create_polygon_bar_placement(poly_long, BarOrientation.Vertical, self.wall_spacing, self.wall_diameter, self.wall_concrete_cover, self.steel_grade, self.concrete_grade))
        reinforcement.extend(helper.create_polygon_bar_placement(poly_cross, BarOrientation.Horizontal, self.wall_spacing, self.wall_diameter, self.wall_concrete_cover, self.steel_grade, self.concrete_grade))
        self.left_wall_horizontal_bar_placement_start = reinforcement[-1]

        #right wall 
        mirror_plane = AllplanGeo.Plane3D(AllplanGeo.Point3D(), AllplanGeo.Vector3D(1, 0, 0))
        poly_long = AllplanGeo.Mirror(poly_long, mirror_plane)
        poly_cross = AllplanGeo.Mirror(poly_cross, mirror_plane)
        #create reinf
        reinforcement.extend(helper.create_polygon_bar_placement(poly_long, BarOrientation.Vertical, self.wall_spacing, self.wall_diameter, self.wall_concrete_cover, self.steel_grade, self.concrete_grade))
        self.right_wall_vertical_bar_placement_start = reinforcement[-2]
        reinforcement.extend(helper.create_polygon_bar_placement(poly_cross, BarOrientation.Horizontal, self.wall_spacing, self.wall_diameter, self.wall_concrete_cover, self.steel_grade, self.concrete_grade))
        reinforcement[-1].SetPositionNumber(self.labeled_side_wall_bar_number)

        return reinforcement

    def create_long_back_wall_rebars(self):
        """
        Create longitudinal back wall reinforcements for headwall
        
        Returns:
            list of long back wall reinforcements
        """
        reinforcement = []
        reinforcement.extend(self.create_long_back_wall_horizontal_rebars())
        if(len(reinforcement) > 0):
            reinforcement[-1].SetPositionNumber(self.labeled_back_wall_bar_number)
        reinforcement.extend(self.create_long_back_wall_vertical_rebars())
        return reinforcement

    def create_long_back_wall_horizontal_rebars(self):
        """
        Create horizontal longitudinal back wall reinforcements for headwall
        
        Returns:
            list of long back wall reinforcements
        """
        reinforcement = []

        wall_offset_along_x = self.wall_thickness / math.sin(math.pi/2 - self.wall_betta_angle) - (self.wall_concrete_cover_back_wall + self.back_wall_diameter / 2.)  / math.tan(math.pi/2 - self.wall_betta_angle)
        concrete_cover_edge = self.back_wall_concrete_cover_edge / math.sin(math.pi/2 - self.wall_betta_angle) - wall_offset_along_x
        
        # Parse string spacing
        spacing_data_top = parse_spacing_string(self.back_wall_spacing_hor_top_str)
        spacing_data_bot = parse_spacing_string(self.back_wall_spacing_hor_bot_str)
        # Get length from sides to hole
        place_top_rebars = True
        place_bottom_rebars = True
        top_length = 0 # Free length at top
        bot_length = 0 # Free length at bottom
        inner_circle_radius = get_inner_radius_of_cone(self.hole, AllplanGeo.Point3D(0, self.floor_length - self.wall_thickness + self.wall_concrete_cover_back_wall + self.back_wall_diameter, self.slab_thickness + self.hole_up + self.stream_side_diameter / 2.))
        if self.is_stepped:
            inner_circle_radius = self.pipe_side_diameter / 2.
        top_length = self.height - self.back_wall_concrete_cover_top - (self.slab_thickness + self.hole_up + self.stream_side_diameter / 2. + inner_circle_radius + self.back_wall_concrete_cover_to_hole)
        bot_length = self.slab_thickness + self.hole_up + self.stream_side_diameter / 2. - inner_circle_radius - self.back_wall_concrete_cover_to_hole - self.back_wall_concrete_cover_bottom
        if top_length < self.back_wall_diameter:
            place_top_rebars = False
        if bot_length < self.back_wall_diameter:
            place_bottom_rebars = False
        # Get Shape
        bar_length = self.back_wall_width
        shape_props = ReinforcementShapeProperties.rebar(self.back_wall_diameter, -1, self.steel_grade,
                                                         self.concrete_grade, AllplanReinf.BendingShapeType.LongitudinalBar)
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()
        shape_builder.AddPoints([(AllplanGeo.Point2D(0, 0), concrete_cover_edge),
                                 (AllplanGeo.Point2D(bar_length, 0), self.wall_concrete_cover_back_wall),
                                 concrete_cover_edge])

        shape = shape_builder.CreateShape(shape_props)
        # Check values(spacing w/ length) - remove those which exceed length
        if place_top_rebars:
            total_placement_length = 0
            for i in range(len(spacing_data_top)):
                total_placement_length += spacing_data_top[i][0] * spacing_data_top[i][1]
                if total_placement_length > top_length:
                    print("Warning: spacing data for horizontal top back wall long rebars exceeds free length")
                    count = spacing_data_top[i][0]
                    spacing = spacing_data_top[i][1]
                    for _j in range(count):
                        count -= 1
                        total_placement_length -= spacing
                        if total_placement_length < top_length:
                            break
                    if count > 0:
                        spacing_data_top[i] = (count, spacing)
                        del spacing_data_top[(i+1):]
                    else:
                        del spacing_data_top[i:]
                    break
        if place_bottom_rebars:
            total_placement_length = 0
            for i in range(len(spacing_data_bot)):
                total_placement_length += spacing_data_bot[i][0] * spacing_data_bot[i][1]
                if total_placement_length > bot_length:
                    print("Warning: spacing data for horizontal top back wall long rebars exceeds free length")
                    count = spacing_data_bot[i][0]
                    spacing = spacing_data_bot[i][1]
                    for _j in range(count):
                        count -= 1
                        total_placement_length -= spacing
                        if total_placement_length < bot_length:
                            break
                    if count > 0:
                        spacing_data_bot[i] = (count, spacing)
                        del spacing_data_bot[(i+1):]
                    else:
                        del spacing_data_bot[i:]
                    break
        # Place shape in for cycle per zone
        if place_top_rebars:
            z_offset = self.back_wall_concrete_cover_top
            for i in range(len(spacing_data_top)):
                count = spacing_data_top[i][0]
                spacing = spacing_data_top[i][1]
                zone_length = count * spacing
                if i != 0:
                    z_offset += spacing
                    zone_length -= spacing
                else:
                    count += 1
                placement_pnt_start = AllplanGeo.Point3D(-self.back_wall_width / 2., self.floor_length - self.wall_thickness, self.height - z_offset)
                placement_pnt_end = placement_pnt_start + AllplanGeo.Vector3D(0, 0, -zone_length)
                reinforcement.append(LinearBarBuilder.create_linear_bar_placement_from_by_dist_count(1, shape, placement_pnt_start, placement_pnt_end, 0, spacing, count))
                z_offset += zone_length

        if place_bottom_rebars:
            z_offset = self.back_wall_concrete_cover_bottom
            for i in range(len(spacing_data_bot)):
                count = spacing_data_bot[i][0]
                spacing = spacing_data_bot[i][1]
                zone_length = count * spacing
                if i != 0:
                    z_offset += spacing
                    zone_length -= spacing
                else:
                    count += 1
                placement_pnt_start = AllplanGeo.Point3D(-self.back_wall_width / 2., self.floor_length - self.wall_thickness, z_offset)
                placement_pnt_end = placement_pnt_start + AllplanGeo.Vector3D(0, 0, zone_length)
                reinforcement.append(LinearBarBuilder.create_linear_bar_placement_from_by_dist_count(1, shape, placement_pnt_start, placement_pnt_end, 0, spacing, count))
                z_offset += zone_length
        
        return reinforcement

    def create_long_back_wall_vertical_rebars(self):
        """
        Create vertical longitudinal back wall reinforcements for headwall
        
        Returns:
            list of long back wall reinforcements
        """
        reinforcement = []

        wall_offset_along_x = self.wall_thickness / math.sin(math.pi/2 - self.wall_betta_angle) - (self.wall_concrete_cover_back_wall + self.back_wall_diameter * 3 / 2) / math.tan(math.pi/2 - self.wall_betta_angle)
        concrete_cover_edge = self.back_wall_concrete_cover_edge / math.sin(math.pi/2 - self.wall_betta_angle) - wall_offset_along_x
        
        # Parse string spacing
        spacing_data = parse_spacing_string(self.back_wall_spacing_ver_str)
        # Get length from sides to hole
        place_rebars = True
        free_length = 0
        inner_circle_radius = get_inner_radius_of_cone(self.hole, AllplanGeo.Point3D(0, self.floor_length - self.wall_thickness + self.wall_concrete_cover_back_wall + self.back_wall_diameter, self.slab_thickness + self.hole_up + self.stream_side_diameter / 2.))
        if self.is_stepped:
            inner_circle_radius = self.pipe_side_diameter / 2.
        free_length = self.back_wall_width / 2. - concrete_cover_edge - inner_circle_radius - self.back_wall_concrete_cover_to_hole
        if free_length < self.back_wall_diameter:
            place_rebars = False
        # Get Shape
        bar_length = self.height
        shape_props = ReinforcementShapeProperties.rebar(self.back_wall_diameter, -1, self.steel_grade,
                                                         self.concrete_grade, AllplanReinf.BendingShapeType.LongitudinalBar)
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()
        shape_builder.AddPoints([(AllplanGeo.Point2D(0, 0), self.back_wall_concrete_cover_bottom),
                                 (AllplanGeo.Point2D(0, bar_length), 0.),
                                 self.back_wall_concrete_cover_top])
        
        shape = shape_builder.CreateShape(shape_props)
        shape.Rotate(RotationAngles(90, 0, 0))
        # Check values(spacing w/ length) - remove those which exceed length
        if place_rebars:
            total_placement_length = 0
            for i in range(len(spacing_data)):
                total_placement_length += spacing_data[i][0] * spacing_data[i][1]
                if total_placement_length > free_length:
                    print("Warning: spacing data for vertical back wall long rebars exceeds free length")
                    count = spacing_data[i][0]
                    spacing = spacing_data[i][1]
                    for _j in range(count):
                        count -= 1
                        total_placement_length -= spacing
                        if total_placement_length < free_length:
                            break
                    if count > 0:
                        spacing_data[i] = (count, spacing)
                        del spacing_data[(i+1):]
                    else:
                        del spacing_data[i:]
                    break
        # Place shape in for cycle per zone
        if place_rebars:
            x_offset = concrete_cover_edge
            for i in range(len(spacing_data)):
                count = spacing_data[i][0]
                spacing = spacing_data[i][1]
                zone_length = count * spacing
                if i != 0:
                    x_offset += spacing
                    zone_length -= spacing
                else:
                    count += 1
                bar_diameter_offset = self.back_wall_diameter if self.wall_concrete_cover_back_wall == 0 else self.back_wall_diameter * 3 / 2

                #Left placement
                placement_pnt_start = AllplanGeo.Point3D(-self.back_wall_width / 2. + x_offset, self.floor_length - self.wall_thickness + self.wall_concrete_cover_back_wall + bar_diameter_offset, 0)
                placement_pnt_end = placement_pnt_start + AllplanGeo.Vector3D(zone_length, 0, 0)
                reinforcement.append(LinearBarBuilder.create_linear_bar_placement_from_by_dist_count(1, shape, placement_pnt_start, placement_pnt_end, 0, spacing, count))

                #Right placement
                placement_pnt_start = AllplanGeo.Point3D(self.back_wall_width / 2. - x_offset, self.floor_length - self.wall_thickness + self.wall_concrete_cover_back_wall + bar_diameter_offset, 0)
                placement_pnt_end = placement_pnt_start + AllplanGeo.Vector3D(-zone_length, 0, 0)
                right_placement = LinearBarBuilder.create_linear_bar_placement_from_by_dist_count(1, shape, placement_pnt_start, placement_pnt_end, 0, spacing, count)
                reinforcement.append(right_placement)
                self.right_vertical_back_wall_end_point = right_placement.GetEndPoint()

                x_offset += zone_length
        
        return reinforcement

    def get_slab_bottom_polygon(self):
        _err, polyhedron = AllplanGeo.MakeUnion(self.slab, self.left_wall)
        _err, polyhedron = AllplanGeo.MakeUnion(polyhedron, self.right_wall)
        _err, polyhedron = AllplanGeo.MakeUnion(polyhedron, self.back_wall)

        #get bottom polyhedron points
        bottom_face = None
        for i in range(polyhedron.GetFacesCount()):
            _err, normal = polyhedron.GetNormalVectorOfFace(i)
            face = polyhedron.GetFace(i)
            if math.isclose(normal.Z, 1.):
                bottom_face = face

        bottom_edges = bottom_face.GetEdges()
        bottom_vertices = []
        for edge in bottom_edges:
            _err, startVertex, _endVertex = polyhedron.GetEdgeVertices(edge)
            bottom_vertices.append(startVertex)
        slab_bottom_polygon = AllplanGeo.Polygon3D()
        for vertex in bottom_vertices:
            slab_bottom_polygon += vertex
            
        slab_bottom_polygon += bottom_vertices[0]
        return slab_bottom_polygon

    def create_long_corner_rebars_back_wall_hole(self):
        """
        Create corner rebars back wall reinforcements for headwall
        
        Returns:
            list of corner back wall reinforcements
        """
        helper = PolygonBarPlacementHelper()
        vertices_list_back_wall = self.back_wall.GetVertices()
        end_coords_3d = vertices_list_back_wall[0]        
        start_coords_3d = vertices_list_back_wall[3]
        start_coords_3d.X = ((end_coords_3d.X + start_coords_3d.X) / 2.)
        z_coord = self.slab_thickness - self.corner_back_wall_concrete_cover_top - self.corner_back_wall_diameter / 2.
        x1_point = start_coords_3d.X
        x1_point -= (self.corner_back_wall_concrete_cover_start + self.corner_back_wall_diameter / 2.)
        x2_point = start_coords_3d.X
        x2_point -= (self.corner_back_wall_concrete_cover_start + self.corner_back_wall_diameter / 2. + (self.pipe_side_diameter-self.stream_side_diameter) / 2. + self.corner_back_wall_concrete_cover_to_hole)
        concrete_cover = self.wall_thickness - self.wall_concrete_cover_back_wall - self.back_wall_diameter * 1.5 - self.corner_back_wall_diameter / 2.
        y1_point = start_coords_3d.Y
        y1_point -= (concrete_cover + self.corner_back_wall_diameter / 2.)
        y2_point = end_coords_3d.Y
        y2_point -= (concrete_cover + self.corner_back_wall_diameter / 2.)
        start_bended_point = AllplanGeo.Point3D(x1_point, y1_point, z_coord)
        end_bended_point = AllplanGeo.Point3D(x2_point, y2_point, z_coord)

        count = int((math.fabs(end_bended_point.X - start_bended_point.X)) / self.corner_back_wall_spacing)

        # Making circle
        inner_circle_radius = get_inner_radius_of_cone(self.hole, AllplanGeo.Point3D(0, self.floor_length - self.wall_thickness + self.wall_concrete_cover_back_wall + self.back_wall_diameter, self.slab_thickness + self.hole_up + self.stream_side_diameter / 2.))

        reinforcement_left = []
        reinforcement_right = []
        for i in range(count):
            reinforcement_left.append(helper.create_bended_bar_back_wall_hole_placement(start_bended_point, end_bended_point, self.corner_back_wall_spacing, i, self.hole_center, self.pipe_side_diameter, self.stream_side_diameter, self.wall_thickness, 
                                                                        self.corner_back_wall_length_in_wall, self.corner_back_wall_length_in_slab, self.corner_back_wall_concrete_cover_to_hole, self.corner_back_wall_diameter, self.steel_grade, self.concrete_grade, inner_circle_radius))
            reinforcement_right.append(helper.create_bended_bar_back_wall_hole_placement(start_bended_point, end_bended_point, self.corner_back_wall_spacing, i, self.hole_center, self.pipe_side_diameter, self.stream_side_diameter, self.wall_thickness, 
                                                                        self.corner_back_wall_length_in_wall, self.corner_back_wall_length_in_slab, self.corner_back_wall_concrete_cover_to_hole, self.corner_back_wall_diameter, self.steel_grade, self.concrete_grade, inner_circle_radius))
            start_bended_point.X -= self.corner_back_wall_spacing

        self.corner_back_wall_concrete_cover_start += self.corner_back_wall_spacing * count
        matrix = AllplanGeo.Matrix3D()
        matrix.Reflection(AllplanGeo.Plane3D(AllplanGeo.Point3D(), AllplanGeo.Vector3D(1, 0, 0)))
        for reinf_right in reinforcement_right:
            reinf_right.Transform(matrix)
        
        reinforcement = reinforcement_left + reinforcement_right
        return reinforcement

    def create_long_corner_rebars(self, rebars_func):
        """
        Create longitudinal corner reinforcements for headwall
        
        Args:
        
        Returns:
            list of reinforcements
        """
        reinforcement = []
        left_bar_placement = rebars_func()

        matrix = AllplanGeo.Matrix3D()
        matrix.Reflection(AllplanGeo.Plane3D(AllplanGeo.Point3D(), AllplanGeo.Vector3D(1, 0, 0)))
        right_bar_placement = rebars_func()
        right_bar_placement.Transform(matrix)

        reinforcement.append(left_bar_placement)
        reinforcement.append(right_bar_placement)

        return reinforcement
    
    # Creating corner rebars for left wing wall
    def create_left_long_corner_rebars(self):
        helper = PolygonBarPlacementHelper()
        z_coord = self.slab_thickness - self.corner_concrete_cover_top - self.corner_diameter / 2. - self.slab_diameter
        concrete_cover = self.wall_concrete_cover_wing_wall
        spacing = self.corner_spacing / math.cos(self.wall_betta_angle)

        left_bar_placement = helper.create_bended_bar_placement(self.left_wall_poly, self.floor_length, self.corner_concrete_cover_start, self.corner_concrete_cover_end, concrete_cover,
                                                                spacing, self.corner_diameter, self.steel_grade, self.concrete_grade, self.corner_length_in_wall, self.corner_length_in_slab, z_coord)
        return left_bar_placement
    
    # Creating corner rebars for back wall
    def create_back_wall_left_rebars(self):
        helper = PolygonBarPlacementHelper()
        z_coord = self.slab_thickness - self.corner_back_wall_concrete_cover_top - self.slab_diameter / 2.
        concrete_cover = self.wall_thickness - self.wall_concrete_cover_back_wall - self.back_wall_diameter * 1.5 - self.corner_back_wall_diameter / 2. 
        vertices_list_back_wall = self.back_wall.GetVertices()
        end_coords_3d = vertices_list_back_wall[0]        
        start_coords_3d = vertices_list_back_wall[3]
        start_coords_3d.X = ((end_coords_3d.X + start_coords_3d.X) / 2.)
        left_bar_placement_back_wall = helper.create_bended_bar_back_wall_placement(self.corner_back_wall_concrete_cover_start, self.corner_back_wall_concrete_cover_end, concrete_cover,
                                                                                    self.corner_back_wall_spacing, self.corner_back_wall_diameter, self.steel_grade, self.concrete_grade, 
                                                                                    self.corner_back_wall_length_in_wall, self.corner_back_wall_length_in_slab, start_coords_3d, end_coords_3d, z_coord)
        return left_bar_placement_back_wall

    def get_reinforcement_positions(self):
        """
        Method for rebar position calculation for later labeling
        """
        start_free_pos = AllplanReinf.ReinforcementUtil.GetNextBarPositionNumber(self.doc)

        pos_var = start_free_pos

        pos_var += 4 
        self.labeled_slab_bar_number               = pos_var

        pos_var += 1
        self.labeled_side_wall_bar_number          = pos_var

        pos_var += 1 
        self.labeled_back_wall_bar_number          = pos_var

        pos_var += 1 
        self.labeled_corner_bar_number             = pos_var

        pos_var += 1
        self.labeled_corner_back_wall_bar_number   = pos_var

        if self.cross_top_placement:
            pos_var += 1 
            self.labeled_cross_bar1_number             = pos_var 
            
        if self.cross_bottom_placement:
            pos_var += 1 
            self.labeled_cross_bar2_number             = pos_var 

    def create_view(self):
        """
        Add associative section to view elements list.
        
        Returns:
            bool - True if view is created, False if not
        """
        if self.include_view:
            headwall_view = HeadwallView(self)
            self.view_ele_list.extend(headwall_view.view_ele_list)
            return True
        else:
            return False

    def create_python_part(self):
        """
        PythonPart with attributes creation method
        
        Args:
        
        Returns:
            Model elements list
        """

        views = [View2D3D(self.model_ele_list)]

        pythonpart = PythonPart(str(self.__class__.__name__),
                                parameter_list=self.build_ele.get_params_list(),
                                hash_value=self.build_ele.get_hash(),
                                python_file=self.build_ele.pyp_file_name,
                                views=views,
                                reinforcement=self.reinf_ele_list)

        self.model_ele_list = pythonpart.create()

        return pythonpart
    
def get_inner_radius_of_cone(hole, ray_point):
        """
        Method for parsing 

        Args:
            hole - BRep of hole,
            ray_point - center point of the inner circle

        Returns:
            radius of inner circle of cone
        """
        rez = 0
        ray_vector = AllplanGeo.Vector3D(0, 0, 1)
        _err, intersection_data = AllplanGeo.IntersectRayBRep(ray_point, ray_vector, hole, False)

        rez = ray_point.GetDistance(intersection_data.IntersectionPoint)
        return rez

    
def parse_spacing_string(spacing_inch_str):
        """
        Method for parsing 

        Returns:
            list of tuple - zones(count,spacing)
        """
        str_spacing = feet_inches_to_mm(spacing_inch_str)
        template = []
        items = str_spacing.split(',')
        for item in items:
            if '*' in item:
                start = int(item[0 : item.find("*")])
                end = float(item[item.find("*") + 1:])
                template.append((start, end))
            else:
                template.append((1, float(item)))
            
        #create result array
        rez = []
        for temp in template:
            rez.append((temp[0],temp[1]))

        return rez