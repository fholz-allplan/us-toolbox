# Initial development – Allbau Software GmbH, http://www.allplan-tools.de

"""
Script for PrecastColumn_Head.py
"""
import math
import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_Reinforcement as AllplanReinf
import GeometryValidate as GeometryValidate
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_Utility as AllplanUtil

import AllbauLibrary.StdReinfShapeBuilder.GeneralReinfShapeBuilder as GeneralShapeBuilder
import AllbauLibrary.StdReinfShapeBuilder.LinearBarPlacementBuilder as LinearBarBuilder

import GeometryValidate as GeometryValidate

from AllbauLibrary.StdReinfShapeBuilder.ConcreteCoverProperties import ConcreteCoverProperties
from AllbauLibrary.StdReinfShapeBuilder.ReinforcementShapeProperties import ReinforcementShapeProperties
from AllbauLibrary.StdReinfShapeBuilder.RotationAngles import RotationAngles
from AllbauLibrary.StdReinfShapeBuilder.BarShapePlacementUtil import BarShapePlacementUtil

print('Load PrecastColumn_Head.py')

class PrecastColumn_Head:
    """
    Definition of class PrecastColumn_Head
    """
    def __init__(self, build_ele, column):
        """
        Initialisation of class head_geo

        Args:
            doc: Input document
        """
        self.geometry       = None
        self.reinforcements = []

        self.model_ele_list = []
        self.handle_list = []
        
        self.build_ele = build_ele
        
        self.column_head_type           = build_ele.ColumnHeadType.value
        self.z_angle                    = build_ele.AngleZ.value
        self.height_head                = build_ele.HeightHead.value
        self.column_width               = column.width
        self.column_length              = column.length
        self.column_height              = column.height
        self.column_left_slope          = column.left_slope
        self.column_right_slope         = column.right_slope
        self.height_start               = self.column_height - self.height_head

        # Reinforcement fields
        #General Values fields
        self.general_steel_grade                = build_ele.ReinfSteelGrade.value
        self.general_concrete_grade             = build_ele.ReinfConcreteGrade.value
        self.general_bending_roller             = build_ele.ReinfBendingRoller.value

        self.stirrup_diameter                   = build_ele.StirrupDiameter.value
        self.stirrup_spacing                    = build_ele.StirrupSpacing.value
        self.stirrup_hook_start_length          = build_ele.StirrupHookStartLength.value
        self.stirrup_hook_start_angle           = build_ele.StirrupHookStartAngle.value
        self.stirrup_hook_end_length            = build_ele.StirrupHookEndLength.value
        self.stirrup_hook_end_angle             = build_ele.StirrupHookEndAngle.value

        self.stirrup_concrete_cover_top         = column.stirrup_concrete_cover_top
        self.stirrup_concrete_cover_bottom      = column.stirrup_concrete_cover_bottom
        self.stirrup_concrete_cover_front       = column.stirrup_concrete_cover_front
        self.stirrup_concrete_cover_back        = column.stirrup_concrete_cover_back
        self.stirrup_concrete_cover_left        = column.stirrup_concrete_cover_left
        self.stirrup_concrete_cover_right       = column.stirrup_concrete_cover_right
        
        self.corner_rebar_diameter              = build_ele.CornerRebarDiameter.value
        self.corner_rebar_concrete_cover_bottom = build_ele.CornerRebarConcreteCoverBottom.value
        self.corner_rebar_concrete_cover_top    = build_ele.CornerRebarConcreteCoverTop.value
        
        self.width_rebars_count                 = build_ele.WidthRebarCount.value
        self.width_diameter                     = build_ele.WidthRebarDiameter.value
        self.width_concrete_cover_bottom        = build_ele.WidthRebarConcreteCoverBottom.value
        self.width_concrete_cover_top           = build_ele.WidthRebarConcreteCoverTop.value

        self.length_rebars_count                = build_ele.LengthRebarCount.value
        self.length_diameter                    = build_ele.LengthRebarDiameter.value
        self.length_concrete_cover_bottom       = build_ele.LengthRebarConcreteCoverBottom.value
        self.length_concrete_cover_top          = build_ele.LengthRebarConcreteCoverTop.value

        #------------------ assign the haunch parameter
        self.include_haunch             = build_ele.IncludeHaunch.value
        self.haunch_height              = 0
        self.haunch_width               = 0
        self.haunch_length              = 0

        if self.include_haunch == True:
            self.haunch_height          = build_ele.HaunchHeight.value
            self.haunch_width           = build_ele.HaunchWidth.value
            self.haunch_length          = build_ele.HaunchLength.value

            self.haunch_basis_is_column = build_ele.HaunchBasisIsColumn.value
            
        #Facade
        if  self.column_head_type == "Facade":
            self.offset_head            = build_ele.OffsetHead.value 

        #Girder
        if  self.column_head_type == "Girder":
            self.height_girder_1       = build_ele.HeightGirder1.value 
            self.width_girder_1        = build_ele.WidthGirder1.value 

            self.girderbothsided       = build_ele.GirderBothSided.value 
            if  self.girderbothsided == True:
                self.height_girder_2   = build_ele.HeightGirder2.value 
                self.width_girder_2    = build_ele.WidthGirder2.value 

        #Niche
        if  self.column_head_type == "Niche":
            self.height_niche_1         = build_ele.HeightNiche1.value 
            self.width_niche_1          = build_ele.WidthNiche1.value 
            self.depth_niche_1          = build_ele.DepthNiche1.value 

            self.nichebothsided         = build_ele.NicheBothSided.value 
            self.height_niche_2         = build_ele.HeightNiche2.value 
            self.width_niche_2         = build_ele.WidthNiche2.value 
            self.depth_niche_2         = build_ele.DepthNiche2.value 

        #Fork
        if  self.column_head_type == "Fork":
            self.height_fork_1           = build_ele.HeightFork1.value 
            self.width_fork_1            = build_ele.WidthFork1.value 

            self.fork_right_angeled      = build_ele.ForkRightAngeled.value 
            self.height_fork_2          = build_ele.HeightFork2.value 
            self.width_fork_2           = build_ele.WidthFork2.value
            
        #------------------ calculate the fasade geometrie parameter
        self.abs_refpkt_x_head          = self.column_width / 2. #self.local_refpkt_x + self.offset_refpkt_x
        self.abs_refpkt_y_head          = self.column_length / 2. #self.local_refpkt_y + self.offset_refpkt_y
        self.abs_refpkt_z_head          = self.column_height - self.height_head - self.haunch_height #self.local_refpkt_z + self.offset_refpkt_z   

        #facade
        if  self.column_head_type == "Facade":
            #------------------ assign the location movement: manufacture <--> cursor: fasade
            #subtraction body
            if self.z_angle == 0:
                self.ref_pnt_x_head_sub           = -self.column_width / 2 - self.haunch_width  
                self.ref_pnt_y_head_sub           = self.column_length / 2

            if self.z_angle == 90:
                self.ref_pnt_x_head_sub           = -self.column_length / 2 - self.haunch_length
                self.ref_pnt_y_head_sub           = self.column_width / 2  

            if self.z_angle == 180:
                self.ref_pnt_x_head_sub           = -self.column_width / 2  - self.haunch_width
                self.ref_pnt_y_head_sub           = self.column_length / 2

            if self.z_angle == 270:
                self.ref_pnt_x_head_sub           = -self.column_length / 2 - self.haunch_length
                self.ref_pnt_y_head_sub           = self.column_width / 2 

            self.ref_pnt_z_head_sub               = 0
            if self.include_haunch == 1:
                self.ref_pnt_z_head_sub           = self.haunch_height

            #head body
            self.ref_pnt_x_head                   = self.column_width / 2
            self.ref_pnt_y_head                   = self.column_length / 2

            self.ref_pnt_z_head                   = 0
            if self.include_haunch == 1:
                self.ref_pnt_z_head               = self.haunch_height


        #girder
        if  self.column_head_type == "Girder":
            #------------------ assign the location movement: manufacture <--> cursor: binder
            #subtraction body
            if self.z_angle == 0:
                self.ref_pnt_x_head_sub           = -self.column_width/ 2 - self.haunch_width  
                self.ref_pnt_y_head_sub           = self.column_length / 2

                self.ref_pnt_x_head_subr          = -self.column_width/ 2 - self.haunch_width  
                self.ref_pnt_y_head_subr          = self.column_length / 2


            if self.z_angle == 90:
                self.ref_pnt_x_head_sub           = -self.column_length / 2 - self.haunch_length
                self.ref_pnt_y_head_sub           = self.column_width/ 2  

                self.ref_pnt_x_head_subr          = -self.column_length / 2 - self.haunch_length
                self.ref_pnt_y_head_subr          = self.column_width/ 2


            if self.z_angle == 180:
                self.ref_pnt_x_head_sub           = -self.column_width/ 2  - self.haunch_width
                self.ref_pnt_y_head_sub           = self.column_length / 2

                self.ref_pnt_x_head_subr          = -self.column_width/ 2  - self.haunch_width
                self.ref_pnt_y_head_subr          = self.column_length / 2


            if self.z_angle == 270:
                self.ref_pnt_x_head_sub           = -self.column_length / 2 - self.haunch_length
                self.ref_pnt_y_head_sub           = self.column_width/ 2 

                self.ref_pnt_x_head_subr          = -self.column_length / 2 - self.haunch_length
                self.ref_pnt_y_head_subr          = self.column_width/ 2


            self.ref_pnt_z_head_sub               = 0
            if self.include_haunch == 1:
                self.ref_pnt_z_head_sub           = self.haunch_height

            #head body
            self.ref_pnt_x_head                   = self.column_width / 2
            self.ref_pnt_y_head                   = self.column_length / 2

            self.ref_pnt_z_head                   = 0
            if self.include_haunch ==1:
                self.ref_pnt_z_head               = self.haunch_height

        #niche
        if  self.column_head_type == "Niche":
            #------------------ assign the location movement: manufacture <--> cursor: niche
            #subtraction body
            if self.z_angle == 0:
                self.ref_pnt_x_head_sub           = -self.column_width / 2 - self.haunch_width  
                self.ref_pnt_y_head_sub           = 0 + self.width_niche_1 / 2

                self.ref_pnt_x_head_subr          = -self.column_width / 2 - self.haunch_width  
                self.ref_pnt_y_head_subr          = 0 + self.width_niche_2 / 2


            if self.z_angle == 90:
                self.ref_pnt_x_head_sub           = -self.column_length / 2 - self.haunch_length
                self.ref_pnt_y_head_sub           = 0 + self.width_niche_1 / 2

                self.ref_pnt_x_head_subr          = -self.column_length / 2 - self.haunch_length
                self.ref_pnt_y_head_subr          = 0 + self.width_niche_2 / 2


            if self.z_angle == 180:
                self.ref_pnt_x_head_sub           = -self.column_width/ 2  - self.haunch_width
                self.ref_pnt_y_head_sub           = 0 + self.width_niche_1 / 2

                self.ref_pnt_x_head_subr          = -self.column_width/ 2  - self.haunch_width
                self.ref_pnt_y_head_subr          = 0 + self.width_niche_2 / 2


            if self.z_angle == 270:
                self.ref_pnt_x_head_sub           = -self.column_length / 2 - self.haunch_length
                self.ref_pnt_y_head_sub           = 0 + self.width_niche_1 / 2

                self.ref_pnt_x_head_subr          = -self.column_length / 2 - self.haunch_length
                self.ref_pnt_y_head_subr          = 0 + self.width_niche_2 / 2


            self.ref_pnt_z_head_sub               = 0
            if self.include_haunch == 1:
                self.ref_pnt_z_head_sub           = self.haunch_height

            #head body
            self.ref_pnt_x_head                   = self.column_width / 2
            self.ref_pnt_y_head                   = self.column_length / 2

            self.ref_pnt_z_head                   = 0
            if self.include_haunch ==1:
                self.ref_pnt_z_head               = self.haunch_height

        #fork
        if  self.column_head_type == "Fork":
            #------------------ assign the location movement: manufacture <--> cursor: fork
            #subtraction body_I
            if self.z_angle == 0:
                self.ref_pnt_x_head_sub           = -self.column_width / 2 - self.haunch_width  
                self.ref_pnt_y_head_sub           = 0 + self.width_fork_1 / 2

            if self.z_angle == 90:
                self.ref_pnt_x_head_sub           = -self.column_length / 2 - self.haunch_length
                self.ref_pnt_y_head_sub           = 0 + self.width_fork_1 / 2

            if self.z_angle == 180:
                self.ref_pnt_x_head_sub           = -self.column_width/ 2 - self.haunch_width
                self.ref_pnt_y_head_sub           = 0 + self.width_fork_1 / 2

            if self.z_angle == 270:
                self.ref_pnt_x_head_sub           = -self.column_length / 2 - self.haunch_length
                self.ref_pnt_y_head_sub           = 0 + self.width_fork_1 / 2

            if self.fork_right_angeled == True:
                #subtraction body_II
                if self.z_angle == 0:
                    self.ref_pnt_x_head_sub_II         = -self.column_length / 2 - self.haunch_length  
                    self.ref_pnt_y_head_sub_II         =  0 + self.width_fork_2 / 2

                if self.z_angle == 90:
                    self.ref_pnt_x_head_sub_II         = -self.column_width / 2 - self.haunch_width
                    self.ref_pnt_y_head_sub_II         = 0 + self.width_fork_2 / 2

                if self.z_angle == 180:
                    self.ref_pnt_x_head_sub_II         = -self.column_length/ 2 - self.haunch_length
                    self.ref_pnt_y_head_sub_II         = 0 + self.width_fork_2 / 2

                if self.z_angle == 270:
                    self.ref_pnt_x_head_sub_II         = -self.column_width / 2 - self.haunch_width 
                    self.ref_pnt_y_head_sub_II         = 0 + self.width_fork_2 / 2

            self.ref_pnt_z_head_sub               = 0
            if self.include_haunch == 1:
                self.ref_pnt_z_head_sub           = self.haunch_height

            #head body
            self.ref_pnt_x_head                   = self.column_width / 2
            self.ref_pnt_y_head                   = self.column_length / 2

            self.ref_pnt_z_head                   = 0
            if self.include_haunch ==1:
                self.ref_pnt_z_head               = self.haunch_height

    def create_reinforcement(self):
        """
        Create the elements reinforcements

        Returns:
            reinforcements list.
        """
        reinforcement = []

        stirrups, stirrups_shape_list, shape_start = self.create_stirrups()
        reinforcement.extend(stirrups)

        long_rebars = self.create_long_rebars(stirrups_shape_list, shape_start)
        reinforcement.extend(long_rebars)

        return reinforcement

    def create_long_rebars(self, stirrups_shape_list, shape_start):
        """
        Create the long rebars

        Returns:
            list of longitudinal rebars
        """
        reinforcement = []

        corner_rebars = []
        long_width_rebars = []
        long_length_rebars = []

        i = 0
        for shape in stirrups_shape_list:
            bar_placement_util = BarShapePlacementUtil()
            bar_placement_util.add_shape(0, shape)
            corner_rebars = self.create_long_corner_rebars(bar_placement_util)
            reinforcement.extend(corner_rebars)
            if self.width_rebars_count > 0:
                if not (i == 2 and (self.z_angle == 0 or self.z_angle == 180)):
                    width_rebars = self.create_long_width_rebars(bar_placement_util)
                    reinforcement.extend(width_rebars)
            if self.length_rebars_count > 0:
                if not (i == 2 and (self.z_angle == 90 or self.z_angle == 270)):
                    length_rebars = self.create_long_length_rebars(bar_placement_util)
                    reinforcement.extend(length_rebars)
            i += 1
        return reinforcement

    def create_long_corner_rebars(self, bar_placement_util):
        """
        Create the long rebars in the corners

        Returns:
            list of longitudinal corner rebars
        """
        reinforcement = []
        shape_props_corner = ReinforcementShapeProperties.rebar(self.corner_rebar_diameter, 
                                                        -1,
                                                        self.general_steel_grade, 
                                                        self.general_concrete_grade,
                                                        AllplanReinf.BendingShapeType.LongitudinalBar)
        i = 1
        # top_right corner
        res_pnt = bar_placement_util.get_placement_in_corner(0, i + 1, self.corner_rebar_diameter, RotationAngles(0, 0, 0))
        top_right_pnt = res_pnt

        # top_left corner
        res_pnt = bar_placement_util.get_placement_in_corner(0, i + 2, self.corner_rebar_diameter, RotationAngles(0, 0, 0))
        top_left_pnt = res_pnt

        # bottom_left corner
        res_pnt = bar_placement_util.get_placement_in_corner(0, i + 3, self.corner_rebar_diameter, RotationAngles(0, 0, 0))
        bottom_left_pnt = res_pnt

        # bottom_right corner
        res_pnt = bar_placement_util.get_placement_in_corner(0, i + 4, self.corner_rebar_diameter, RotationAngles(0, 0, 0))
        bottom_right_pnt = res_pnt

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        shape_builder.AddPoints([(AllplanGeo.Point2D(0, 0), self.corner_rebar_concrete_cover_bottom),
                                    (AllplanGeo.Point2D(0, self.height_head), 0),
                                    (self.corner_rebar_concrete_cover_top)])

        shape = shape_builder.CreateShape(shape_props_corner)
        shape.Rotate(RotationAngles(90, 0, 0))
        #Top right
        reinf = AllplanReinf.BarPlacement(1, 1, AllplanGeo.Vector3D(), AllplanGeo.Point3D(), AllplanGeo.Point3D(), shape)
        transform_profile = AllplanGeo.Matrix3D()
        transform_profile.Translate(AllplanGeo.Vector3D(top_right_pnt.X, top_right_pnt.Y, self.height_start))
        reinf.Transform(transform_profile)  
        reinforcement.append(reinf)
        #Top left
        reinf = AllplanReinf.BarPlacement(1, 1, AllplanGeo.Vector3D(), AllplanGeo.Point3D(), AllplanGeo.Point3D(), shape)
        transform_profile = AllplanGeo.Matrix3D()
        transform_profile.Translate(AllplanGeo.Vector3D(top_left_pnt.X, top_left_pnt.Y, self.height_start))
        reinf.Transform(transform_profile)  
        reinforcement.append(reinf)
        #bottom Left
        reinf = AllplanReinf.BarPlacement(1, 1, AllplanGeo.Vector3D(), AllplanGeo.Point3D(), AllplanGeo.Point3D(), shape)
        transform_profile = AllplanGeo.Matrix3D()
        transform_profile.Translate(AllplanGeo.Vector3D(bottom_left_pnt.X, bottom_left_pnt.Y, self.height_start))
        reinf.Transform(transform_profile)  
        reinforcement.append(reinf)
        #Bottom right
        reinf = AllplanReinf.BarPlacement(1, 1, AllplanGeo.Vector3D(), AllplanGeo.Point3D(), AllplanGeo.Point3D(), shape)
        transform_profile = AllplanGeo.Matrix3D()
        transform_profile.Translate(AllplanGeo.Vector3D(bottom_right_pnt.X, bottom_right_pnt.Y, self.height_start))
        reinf.Transform(transform_profile)  
        reinforcement.append(reinf)
        
        return reinforcement

    def create_long_width_rebars(self, bar_placement_util):
        """
        Create the long rebars on length

        Returns:
            list of longitudinal rebars on length
        """
        reinforcement = []
        shape_props  = ReinforcementShapeProperties.rebar(self.width_diameter, 
                                                        -1,
                                                        self.general_steel_grade, 
                                                        self.general_concrete_grade,
                                                        AllplanReinf.BendingShapeType.LongitudinalBar)

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        shape_builder.AddPoints([(AllplanGeo.Point2D(0, self.height_start), self.width_concrete_cover_bottom),
                                        (AllplanGeo.Point2D(0, self.column_height), 0),
                                        (self.width_concrete_cover_top)])

        shape = shape_builder.CreateShape(shape_props)
        shape.Rotate(RotationAngles(90, 0, 0))

        i = 1
        if self.stirrup_hook_start_angle > 90 or self.stirrup_hook_start_angle < -90\
            or (self.stirrup_hook_start_angle == 0 and self.column_left_slope and self.column_head_type == "Facade"):
            i += 1
        #Top Side
        shape_cover_line, _, _ = \
            bar_placement_util.get_placement_at_shape_side(0, i + 1, 0.1, True, self.width_diameter,
                                                            RotationAngles(0, 0, 0))
        
        shape_cover_line3d = AllplanGeo.Line3D(shape_cover_line)
        placement = LinearBarBuilder.create_linear_bar_placement_from_to_by_count(1, shape,
                                                                                    shape_cover_line3d.StartPoint,
                                                                                    shape_cover_line3d.EndPoint,
                                                                                    self.width_diameter / 2., self.width_diameter / 2.,
                                                                                    self.width_rebars_count + 2,True, 1, 1)
        reinforcement.append(placement)
        #Bottom Side
        shape_cover_line, _, _ = \
            bar_placement_util.get_placement_at_shape_side(0, i + 3, 0.1, True, self.width_diameter,
                                                            RotationAngles(0, 0, 0))
        shape_cover_line3d = AllplanGeo.Line3D(shape_cover_line)
        placement = LinearBarBuilder.create_linear_bar_placement_from_to_by_count(1, shape,
                                                                                    shape_cover_line3d.StartPoint,
                                                                                    shape_cover_line3d.EndPoint,
                                                                                    self.width_diameter / 2., self.width_diameter / 2.,
                                                                                    self.width_rebars_count + 2,True, 1, 1)
        reinforcement.append(placement)
        
        return reinforcement

    def create_long_length_rebars(self, bar_placement_util):
        """
        Create the long rebars on length

        Returns:
            list of longitudinal rebars on length
        """
        reinforcement = []
        shape_props = ReinforcementShapeProperties.rebar(self.length_diameter, 
                                                        -1,
                                                        self.general_steel_grade, 
                                                        self.general_concrete_grade,
                                                        AllplanReinf.BendingShapeType.LongitudinalBar)
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        shape_builder.AddPoints([(AllplanGeo.Point2D(0, self.height_start), self.length_concrete_cover_bottom),
                                        (AllplanGeo.Point2D(0, self.column_height), 0),
                                        (self.length_concrete_cover_top)])

        shape = shape_builder.CreateShape(shape_props)
        shape.Rotate(RotationAngles(90, 0, 0))
        
        i = 1
        if self.stirrup_hook_start_angle > 90 or self.stirrup_hook_start_angle < -90\
            or (self.stirrup_hook_start_angle == 0 and self.column_left_slope and self.column_head_type == "Facade"):
            i += 1
        #left Side
        shape_cover_line, _, _ = \
            bar_placement_util.get_placement_at_shape_side(0, i + 2, 0.1, True, self.length_diameter,
                                                            RotationAngles(0, 0, 0))
        
        shape_cover_line3d = AllplanGeo.Line3D(shape_cover_line)
        placement = LinearBarBuilder.create_linear_bar_placement_from_to_by_count(1, shape,
                                                                                    shape_cover_line3d.StartPoint,
                                                                                    shape_cover_line3d.EndPoint,
                                                                                    self.length_diameter / 2., self.length_diameter / 2.,
                                                                                    self.length_rebars_count + 2,True, 1, 1)
        reinforcement.append(placement)
        #right Side
        shape_cover_line, _, _ = \
            bar_placement_util.get_placement_at_shape_side(0, i + 4, 0.1, True, self.length_diameter,
                                                            RotationAngles(0, 0, 0))
        
        shape_cover_line3d = AllplanGeo.Line3D(shape_cover_line)
        placement = LinearBarBuilder.create_linear_bar_placement_from_to_by_count(1, shape,
                                                                                    shape_cover_line3d.StartPoint,
                                                                                    shape_cover_line3d.EndPoint,
                                                                                    self.length_diameter / 2., self.length_diameter / 2.,
                                                                                    self.length_rebars_count + 2,True, 1, 1)
        reinforcement.append(placement)

        return reinforcement

    def create_stirrups(self):
        """
        Create the stirrups

        Returns:
            list of stirrups. 
        """
        stirrup_reinforcements = []
        shape_start = None
        long_shape = None
        shape_list = []
        hook_start_length     = self.stirrup_hook_start_length
        hook_start_angle      = self.stirrup_hook_start_angle
        hook_end_length     = self.stirrup_hook_end_length 
        hook_end_angle      = self.stirrup_hook_end_angle
        stirrup_type    = AllplanReinf.StirrupType.Normal
        rotation_angles = RotationAngles(0, 0, 0)

        element1_height = 0
        element2_height = 0

        shape_props = ReinforcementShapeProperties.rebar(self.stirrup_diameter, self.general_bending_roller, self.general_steel_grade,
                                                         self.general_concrete_grade, AllplanReinf.BendingShapeType.ColumnStirrup)

        concrete_cover_props = ConcreteCoverProperties(self.stirrup_concrete_cover_left, self.stirrup_concrete_cover_right,
                                                       self.stirrup_concrete_cover_back, self.stirrup_concrete_cover_front)

        # Get shapes

        if self.column_head_type == "Facade": #facade
            reinf, shape_list, shape_start = self.create_stirrups_facade(shape_props, concrete_cover_props, hook_start_length, hook_start_angle, hook_end_length, hook_end_angle)
            stirrup_reinforcements.append(reinf)

        if self.column_head_type == "Girder": #girder
            shape_list, element1_height, element2_height = self.create_stirrups_girder(shape_props, concrete_cover_props, hook_start_length, hook_start_angle, hook_end_length, hook_end_angle)
            
        if self.column_head_type == "Niche": #niche
            shape_list, long_shape, element1_height, element2_height = self.create_stirrups_niche(shape_props, concrete_cover_props, hook_start_length, hook_start_angle, hook_end_length, hook_end_angle)

        if self.column_head_type == "Fork": #gab-fork bearing
            shape_list, element1_height, element2_height = self.create_stirrups_fork(shape_props, concrete_cover_props, hook_start_length, hook_start_angle, hook_end_length, hook_end_angle)

        # Place shapes
        i = 0
        placement_start = self.column_height - max(element1_height, element2_height)
        for shape in shape_list:
            if self.column_head_type != "Facade":
                if shape == None:
                    continue
                if shape.IsValid():
                    if i == 2:
                        stirrup_reinforcements.append(
                            LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(1, shape,
                                                                                     AllplanGeo.Point3D(0, 0, placement_start + self.stirrup_diameter),
                                                                                     AllplanGeo.Point3D(0, 0, self.column_height + self.stirrup_diameter),
                                                                                     0, self.stirrup_concrete_cover_top,
                                                                                     self.stirrup_spacing))
                    else:
                        stirrup_reinforcements.append(
                            LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(1, shape,
                                                                                     AllplanGeo.Point3D(0, 0, placement_start),
                                                                                     AllplanGeo.Point3D(0, 0, self.column_height),
                                                                                     0, self.stirrup_concrete_cover_top,
                                                                                     self.stirrup_spacing))
            else:
                # If Facade
                pass
            i += 1

        if long_shape:
            stirrup_reinforcements.append(
                LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(1, long_shape,
                                                                                AllplanGeo.Point3D(0, 0, placement_start + self.stirrup_diameter),
                                                                                AllplanGeo.Point3D(0, 0, self.column_height + self.stirrup_diameter),
                                                                                0, self.stirrup_concrete_cover_top,
                                                                                self.stirrup_spacing))



        return stirrup_reinforcements, shape_list, shape_start

    def set_hooks(self, shape_builder, hook_start_length, hook_start_angle, hook_end_length, hook_end_angle):
        if hook_start_length > 0 :
            shape_builder.SetHookStart(hook_start_length, hook_start_angle, AllplanReinf.HookType.eStirrup)
        if hook_end_length > 0:
            shape_builder.SetHookEnd(hook_end_length, hook_end_angle, AllplanReinf.HookType.eStirrup)
        return

    def create_stirrups_girder(self, shape_props, concrete_cover_props, hook_start_length, hook_start_angle, hook_end_length, hook_end_angle):
        """
        Create the stirrups for Girder type

        Returns:
            list of stirrup shapes. 
        """
        shape_list = []
        stirrup_type    = AllplanReinf.StirrupType.Normal
        element1_height = 0
        element2_height = 0

        offset_1 = self.width_girder_1
        offset_2 = 0
        if self.girderbothsided:
            offset_2 = self.width_girder_2

        element1_height = self.height_girder_1
        if self.girderbothsided:
            element2_height = self.height_girder_2
            
        start_width_offset = 0
        end_width_offset = 0
        start_length_offset = 0
        end_length_offset = 0
        left_slope_offset_1 = 0
        left_slope_offset_2 = 0
        right_slope_offset_1 = 0
        right_slope_offset_2 = 0
        if self.z_angle == 0:
            end_width_offset = offset_1
            if self.girderbothsided:
                start_width_offset = offset_2
        if self.z_angle == 90:
            end_length_offset = offset_1
            if self.girderbothsided:
                start_length_offset = offset_2
            left_slope_offset_1 = self.column_left_slope * offset_1 / self.column_length
            left_slope_offset_2 = self.column_left_slope * offset_2 / self.column_length
            right_slope_offset_1 = self.column_right_slope * offset_1 / self.column_length
            right_slope_offset_2 = self.column_right_slope * offset_2 / self.column_length
        if self.z_angle == 180:
            start_width_offset = offset_1
            if self.girderbothsided:
                end_width_offset = offset_2
        if self.z_angle == 270:
            start_length_offset = offset_1
            if self.girderbothsided:
                end_length_offset = offset_2
            left_slope_offset_1 = self.column_left_slope * offset_2 / self.column_length
            left_slope_offset_2 = self.column_left_slope * offset_1 / self.column_length
            right_slope_offset_1 = self.column_right_slope * offset_2 / self.column_length
            right_slope_offset_2 = self.column_right_slope * offset_1 / self.column_length

        #points calculation
        bottom_left_pnt = AllplanGeo.Point2D(start_width_offset + left_slope_offset_1, start_length_offset)
        bottom_right_pnt = AllplanGeo.Point2D(self.column_width - end_width_offset - right_slope_offset_1, start_length_offset)
        top_left_pnt = AllplanGeo.Point2D(start_width_offset + self.column_left_slope - left_slope_offset_2, self.column_length - end_length_offset)
        top_right_pnt = AllplanGeo.Point2D(self.column_width - self.column_right_slope - end_width_offset + right_slope_offset_2, self.column_length - end_length_offset)

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()
        
        shape_builder.AddPoints([
                                    (top_right_pnt, concrete_cover_props.top), #self.stirrup_concrete_cover_back
                                    (top_left_pnt, concrete_cover_props.top), #self.stirrup_concrete_cover_back
                                    (bottom_left_pnt, concrete_cover_props.left), #self.stirrup_concrete_cover_left
                                    (bottom_right_pnt, concrete_cover_props.bottom), #self.stirrup_concrete_cover_front
                                    (top_right_pnt, concrete_cover_props.right), #self.stirrup_concrete_cover_right
                                    (concrete_cover_props.top) #self.stirrup_concrete_cover_back
                                    ])

        self.set_hooks(shape_builder, hook_start_length, hook_start_angle, hook_end_length, hook_end_angle)

        shape = shape_builder.CreateStirrup(shape_props,
                                            stirrup_type)

        shape_list.append(shape)

        return shape_list, element1_height, element2_height

    def create_stirrups_niche(self, shape_props, concrete_cover_props, hook_start_length, hook_start_angle, hook_end_length, hook_end_angle):
        """
        Create the stirrups for Niche type

        Returns:
            list of stirrup shapes. 
        """
        shape_list = []
        long_shape = None
        stirrup_type    = AllplanReinf.StirrupType.Normal
        element1_height = 0
        element2_height = 0

        element1_height = self.height_niche_1
        width = self.width_niche_1
        depth_niche_1 = self.depth_niche_1
        depth_niche_2 = 0
        if self.nichebothsided:
            depth_niche_2 = self.depth_niche_2
            element2_height = self.height_niche_2
            width = max(self.width_niche_1, self.width_niche_2)

        # First side shape
        start_width_offset = 0
        end_width_offset = 0
        start_length_offset = 0
        end_length_offset = 0
        left_slope_offset = 0
        right_slope_offset = 0
        if self.z_angle == 0 or self.z_angle == 180:
            end_length_offset = self.column_length / 2. + width / 2.
            left_slope_offset = self.column_left_slope * (self.column_length / 2. - width / 2.) / self.column_length 
            right_slope_offset = self.column_right_slope * (self.column_length / 2. - width / 2.) / self.column_length 
        if self.z_angle == 90 or self.z_angle == 270:
            end_width_offset = self.column_width / 2. + width / 2.
            left_slope_offset = self.column_left_slope

        #points calculation
        bottom_left_pnt = AllplanGeo.Point2D(start_width_offset, start_length_offset)
        bottom_right_pnt = AllplanGeo.Point2D(self.column_width - end_width_offset, start_length_offset)
        top_left_pnt = AllplanGeo.Point2D(start_width_offset + left_slope_offset, self.column_length - end_length_offset)
        top_right_pnt = AllplanGeo.Point2D(self.column_width - right_slope_offset - end_width_offset, self.column_length - end_length_offset)

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()
        
        shape_builder.AddPoints([
                                    (top_right_pnt, concrete_cover_props.top), #self.stirrup_concrete_cover_back
                                    (top_left_pnt, concrete_cover_props.top), #self.stirrup_concrete_cover_back
                                    (bottom_left_pnt, concrete_cover_props.left), #self.stirrup_concrete_cover_left
                                    (bottom_right_pnt, concrete_cover_props.bottom), #self.stirrup_concrete_cover_front
                                    (top_right_pnt, concrete_cover_props.right), #self.stirrup_concrete_cover_right
                                    (concrete_cover_props.top) #self.stirrup_concrete_cover_back
                                    ])

        self.set_hooks(shape_builder, hook_start_length, hook_start_angle, hook_end_length, hook_end_angle)

        shape = shape_builder.CreateStirrup(shape_props,
                                            stirrup_type)

        shape_list.append(shape)

        # Second side shape
        start_width_offset = 0
        end_width_offset = 0
        start_length_offset = 0
        end_length_offset = 0
        left_slope_offset_1 = 0
        left_slope_offset_2 = 0
        right_slope_offset_1 = 0
        right_slope_offset_2 = 0
        if self.z_angle == 0 or self.z_angle == 180:
            start_length_offset = self.column_length / 2. + width / 2.
            left_slope_offset_1 = self.column_left_slope * (self.column_length / 2. - width / 2.) / self.column_length 
            right_slope_offset_1 = self.column_right_slope - self.column_right_slope * (self.column_length / 2. - width / 2.) / self.column_length 
            left_slope_offset_2 = self.column_left_slope
            right_slope_offset_2 = self.column_right_slope
        if self.z_angle == 90 or self.z_angle == 270:
            start_width_offset = self.column_width / 2. + width / 2.
            right_slope_offset_2 = self.column_right_slope

        #points calculation
        bottom_left_pnt = AllplanGeo.Point2D(start_width_offset + left_slope_offset_2 - left_slope_offset_1, start_length_offset)
        bottom_right_pnt = AllplanGeo.Point2D(self.column_width - end_width_offset - right_slope_offset_1, start_length_offset)
        top_left_pnt = AllplanGeo.Point2D(start_width_offset + left_slope_offset_2, self.column_length - end_length_offset)
        top_right_pnt = AllplanGeo.Point2D(self.column_width - right_slope_offset_2 - end_width_offset, self.column_length - end_length_offset)

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()
        
        shape_builder.AddPoints([
                                    (top_right_pnt, concrete_cover_props.top), #self.stirrup_concrete_cover_back
                                    (top_left_pnt, concrete_cover_props.top), #self.stirrup_concrete_cover_back
                                    (bottom_left_pnt, concrete_cover_props.left), #self.stirrup_concrete_cover_left
                                    (bottom_right_pnt, concrete_cover_props.bottom), #self.stirrup_concrete_cover_front
                                    (top_right_pnt, concrete_cover_props.right), #self.stirrup_concrete_cover_right
                                    (concrete_cover_props.top) #self.stirrup_concrete_cover_back
                                    ])

        self.set_hooks(shape_builder, hook_start_length, hook_start_angle, hook_end_length, hook_end_angle)

        shape = shape_builder.CreateStirrup(shape_props,
                                            stirrup_type)

        shape_list.append(shape)

        # Shape between niches
        can_fit             = True
        full_stirrup_shape  = False
        start_width_offset  = 0
        end_width_offset    = 0
        start_length_offset = 0
        end_length_offset   = 0
        if self.z_angle == 0:
            start_width_offset = depth_niche_2
            end_width_offset = depth_niche_1
        if self.z_angle == 90:
            start_length_offset = depth_niche_2
            end_length_offset = depth_niche_1
        if self.z_angle == 180:
            start_width_offset = depth_niche_1
            end_width_offset = depth_niche_2
        if self.z_angle == 270:
            start_length_offset = depth_niche_1
            end_length_offset = depth_niche_2

        # Check if stirrup bar can fit between niches(on width)
        if self.z_angle == 0 or self.z_angle == 180:
            free_distance = self.column_width - (self.stirrup_concrete_cover_left + self.stirrup_concrete_cover_right + start_width_offset + end_width_offset)
            if free_distance < self.stirrup_diameter:
                can_fit = False
            else:
                # Check if full stirrup shape can fit between niches
                bend_radius = (self.general_bending_roller / 2. + 0.5) * self.stirrup_diameter
                bend_diameter = bend_radius * 2
                if free_distance > self.stirrup_diameter + bend_diameter + 10:
                    full_stirrup_shape = True
                        
        # Check if stirrup bar can fit between niches(on length)
        if self.z_angle == 90 or self.z_angle == 270:
            free_distance = self.column_length - (self.stirrup_concrete_cover_front + self.stirrup_concrete_cover_back + start_length_offset + end_length_offset)
            if free_distance < self.stirrup_diameter:
                can_fit = False
            else:
                # Check if full stirrup shape can fit between niches
                bend_radius = (self.general_bending_roller / 2. + 0.5) * self.stirrup_diameter
                bend_diameter = bend_radius * 2
                if free_distance > self.stirrup_diameter + bend_diameter + 10:
                    full_stirrup_shape = True

        if can_fit:
            left_slope_offset_1 = 0
            left_slope_offset_2 = 0
            right_slope_offset_1 = 0
            right_slope_offset_2 = 0
            if self.z_angle == 0:
                if not self.nichebothsided:
                    left_slope_offset_2 = self.column_left_slope
            if self.z_angle == 90:
                left_slope_offset_1 = self.column_left_slope * depth_niche_2 / self.column_length 
                left_slope_offset_2 = self.column_left_slope - self.column_left_slope * depth_niche_1 / self.column_length 
                right_slope_offset_1 = self.column_right_slope * depth_niche_2 / self.column_length 
                right_slope_offset_2 = self.column_right_slope - self.column_right_slope * depth_niche_1 / self.column_length 
            if self.z_angle == 270:
                left_slope_offset_1 = self.column_left_slope * depth_niche_1 / self.column_length 
                left_slope_offset_2 = self.column_left_slope - self.column_left_slope * depth_niche_2 / self.column_length 
                right_slope_offset_1 = self.column_right_slope * depth_niche_1 / self.column_length 
                right_slope_offset_2 = self.column_right_slope - self.column_right_slope * depth_niche_2 / self.column_length 
            if self.z_angle == 180:
                if not self.nichebothsided:
                    right_slope_offset_2 = self.column_right_slope
                
            if full_stirrup_shape:
                #points calculation
                bottom_left_pnt = AllplanGeo.Point2D(start_width_offset + left_slope_offset_1, start_length_offset)
                bottom_right_pnt = AllplanGeo.Point2D(self.column_width - end_width_offset - right_slope_offset_1, start_length_offset)
                top_left_pnt = AllplanGeo.Point2D(start_width_offset + left_slope_offset_2, self.column_length - end_length_offset)
                top_right_pnt = AllplanGeo.Point2D(self.column_width - end_width_offset - right_slope_offset_2, self.column_length - end_length_offset)

                shape_builder = AllplanReinf.ReinforcementShapeBuilder()
        
                shape_builder.AddPoints([
                                            (top_right_pnt, concrete_cover_props.top), #self.stirrup_concrete_cover_back
                                            (top_left_pnt, concrete_cover_props.top), #self.stirrup_concrete_cover_back
                                            (bottom_left_pnt, concrete_cover_props.left), #self.stirrup_concrete_cover_left
                                            (bottom_right_pnt, concrete_cover_props.bottom), #self.stirrup_concrete_cover_front
                                            (top_right_pnt, concrete_cover_props.right), #self.stirrup_concrete_cover_right
                                            (concrete_cover_props.top) #self.stirrup_concrete_cover_back
                                            ])

                if hook_start_length > 0 :
                    shape_builder.SetHookStart(hook_start_length, hook_start_angle, AllplanReinf.HookType.eStirrup)
                if hook_end_length > 0:
                    shape_builder.SetHookEnd(hook_end_length, hook_end_angle, AllplanReinf.HookType.eStirrup)

                shape = shape_builder.CreateStirrup(shape_props,
                                                    stirrup_type)

                shape_list.append(shape)
            else:
                # Longitudinal rebar shape
                shape_props_long = ReinforcementShapeProperties.rebar(self.stirrup_diameter, 
                                                                -1,
                                                                self.general_steel_grade, 
                                                                self.general_concrete_grade,
                                                                AllplanReinf.BendingShapeType.LongitudinalBar)
                #points calculation
                bottom_left_pnt = AllplanGeo.Point2D(start_width_offset + left_slope_offset_1, start_length_offset)
                bottom_right_pnt = AllplanGeo.Point2D(self.column_width - end_width_offset - right_slope_offset_1, start_length_offset)
                top_left_pnt = AllplanGeo.Point2D(start_width_offset + left_slope_offset_2, self.column_length - end_length_offset)
                top_right_pnt = AllplanGeo.Point2D(self.column_width - end_width_offset - right_slope_offset_2, self.column_length - end_length_offset)

                start_concrete_cover = 0
                end_concrete_cover = 0
                side_concrete_cover = 0
                first_pnt = bottom_left_pnt
                if self.z_angle == 0 or self.z_angle == 180:
                    second_pnt = top_left_pnt
                    start_concrete_cover = self.stirrup_concrete_cover_front
                    end_concrete_cover = self.stirrup_concrete_cover_back
                    side_concrete_cover = -self.stirrup_concrete_cover_left
                if self.z_angle == 90 or self.z_angle == 270:
                    second_pnt = bottom_right_pnt
                    start_concrete_cover = self.stirrup_concrete_cover_left
                    end_concrete_cover = self.stirrup_concrete_cover_right
                    side_concrete_cover = self.stirrup_concrete_cover_front
                shape_builder = AllplanReinf.ReinforcementShapeBuilder()

                shape_builder.AddPoints([(first_pnt, start_concrete_cover),
                                            (second_pnt, side_concrete_cover),
                                            (end_concrete_cover)])

                shape = shape_builder.CreateShape(shape_props_long)

                long_shape = shape

        return shape_list, long_shape, element1_height, element2_height

    def create_stirrups_fork(self, shape_props, concrete_cover_props, hook_start_length, hook_start_angle, hook_end_length, hook_end_angle):
        """
        Create the stirrups for Fork type

        Returns:
            list of stirrup shapes. 
        """
        shape_list = []
        stirrup_type    = AllplanReinf.StirrupType.Normal
        element1_height = 0
        element2_height = 0

        width = self.width_fork_1
        element1_height = self.height_fork_1
        if self.fork_right_angeled:
            element2_height = self.height_fork_2
            
        # First shape
        start_width_offset = 0
        end_width_offset = 0
        start_length_offset = 0
        end_length_offset = 0
        left_slope_offset = 0
        right_slope_offset = 0
        if self.z_angle == 0 or self.z_angle == 180:
            end_length_offset = self.column_length / 2. + width / 2.
            left_slope_offset = self.column_left_slope * (self.column_length / 2. - width / 2.) / self.column_length 
            right_slope_offset = self.column_right_slope * (self.column_length / 2. - width / 2.) / self.column_length 
        if self.z_angle == 90 or self.z_angle == 270:
            end_width_offset = self.column_width / 2. + width / 2.
            left_slope_offset = self.column_left_slope

        #points calculation
        bottom_left_pnt = AllplanGeo.Point2D(start_width_offset, start_length_offset)
        bottom_right_pnt = AllplanGeo.Point2D(self.column_width - end_width_offset, start_length_offset)
        top_left_pnt = AllplanGeo.Point2D(start_width_offset + left_slope_offset, self.column_length - end_length_offset)
        top_right_pnt = AllplanGeo.Point2D(self.column_width - right_slope_offset - end_width_offset, self.column_length - end_length_offset)

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()
        
        shape_builder.AddPoints([
                                    (top_right_pnt, concrete_cover_props.top), #self.stirrup_concrete_cover_back
                                    (top_left_pnt, concrete_cover_props.top), #self.stirrup_concrete_cover_back
                                    (bottom_left_pnt, concrete_cover_props.left), #self.stirrup_concrete_cover_left
                                    (bottom_right_pnt, concrete_cover_props.bottom), #self.stirrup_concrete_cover_front
                                    (top_right_pnt, concrete_cover_props.right), #self.stirrup_concrete_cover_right
                                    (concrete_cover_props.top) #self.stirrup_concrete_cover_back
                                    ])

        self.set_hooks(shape_builder, hook_start_length, hook_start_angle, hook_end_length, hook_end_angle)

        shape = shape_builder.CreateStirrup(shape_props,
                                            stirrup_type)

        shape_list.append(shape)

        #Second shape
        start_width_offset = 0
        end_width_offset = 0
        start_length_offset = 0
        end_length_offset = 0
        left_slope_offset_1 = 0
        left_slope_offset_2 = 0
        right_slope_offset_1 = 0
        right_slope_offset_2 = 0
        if self.z_angle == 0 or self.z_angle == 180:
            start_length_offset = self.column_length / 2. + width / 2.
            left_slope_offset_1 = self.column_left_slope * (self.column_length / 2. - width / 2.) / self.column_length 
            right_slope_offset_1 = self.column_right_slope - self.column_right_slope * (self.column_length / 2. - width / 2.) / self.column_length 
            left_slope_offset_2 = self.column_left_slope
            right_slope_offset_2 = self.column_right_slope
        if self.z_angle == 90 or self.z_angle == 270:
            start_width_offset = self.column_width / 2. + width / 2.
            right_slope_offset_2 = self.column_right_slope

        #points calculation
        bottom_left_pnt = AllplanGeo.Point2D(start_width_offset + left_slope_offset_2 - left_slope_offset_1, start_length_offset)
        bottom_right_pnt = AllplanGeo.Point2D(self.column_width - end_width_offset - right_slope_offset_1, start_length_offset)
        top_left_pnt = AllplanGeo.Point2D(start_width_offset + left_slope_offset_2, self.column_length - end_length_offset)
        top_right_pnt = AllplanGeo.Point2D(self.column_width - right_slope_offset_2 - end_width_offset, self.column_length - end_length_offset)

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()
        
        shape_builder.AddPoints([
                                    (top_right_pnt, concrete_cover_props.top), #self.stirrup_concrete_cover_back
                                    (top_left_pnt, concrete_cover_props.top), #self.stirrup_concrete_cover_back
                                    (bottom_left_pnt, concrete_cover_props.left), #self.stirrup_concrete_cover_left
                                    (bottom_right_pnt, concrete_cover_props.bottom), #self.stirrup_concrete_cover_front
                                    (top_right_pnt, concrete_cover_props.right), #self.stirrup_concrete_cover_right
                                    (concrete_cover_props.top) #self.stirrup_concrete_cover_back
                                    ])

        self.set_hooks(shape_builder, hook_start_length, hook_start_angle, hook_end_length, hook_end_angle)

        shape = shape_builder.CreateStirrup(shape_props,
                                            stirrup_type)

        shape_list.append(shape)

        return shape_list, element1_height, element2_height

    def create_stirrups_facade(self, shape_props, concrete_cover_props, hook_start_length, hook_start_angle, hook_end_length, hook_end_angle):
        """
        Create the stirrups for Facade type

        Returns:
            list of stirrups. 
        """
        concrete_cover_array = [concrete_cover_props.bottom,
                                concrete_cover_props.right,
                                concrete_cover_props.top,
                                concrete_cover_props.left]
        diameter             = shape_props.diameter
        bar_distance         = self.stirrup_spacing

        place_length = self.height_head - diameter - self.stirrup_concrete_cover_top - self.stirrup_concrete_cover_bottom
        count = int(place_length / bar_distance)
        if (place_length - count * bar_distance) > bar_distance - 1:
            count += 1

        #cutting column head by top and bottom planes (in places of future top and bottom stirrups) to get their points
        offset_top = self.stirrup_concrete_cover_top + diameter / 2.
        cut_plane = AllplanGeo.Plane3D(AllplanGeo.Point3D(0, 0, self.column_height - offset_top), AllplanGeo.Vector3D(0, 0, 1))
        _, _, cutted_head = AllplanGeo.CutPolyhedronWithPlane(self.geometry, cut_plane)
        
        cut_plane = AllplanGeo.Move(cut_plane, AllplanGeo.Vector3D(0, 0, -bar_distance*count))
        _, cutted_head, _ = AllplanGeo.CutPolyhedronWithPlane(cutted_head, cut_plane)

        #get top and bottom stirrup points
        bottom_face = top_face = None
        for i in range(cutted_head.GetFacesCount()):
            err, normal = cutted_head.GetNormalVectorOfFace(i)
            face = cutted_head.GetFace(i)
            if math.isclose(normal.Z, 1.):
                bottom_face = face
            if math.isclose(normal.Z, -1.):
                top_face = face

        top_edges = top_face.GetEdges()
        bottom_edges = bottom_face.GetEdges()

        top_vertices = []
        bottom_vertices = []

        for edge in top_edges:
            err, startVertex, endVertex = cutted_head.GetEdgeVertices(edge)
            top_vertices.append(startVertex)
        if self.calc_area(top_vertices) > 0: #make clockwise
            top_vertices.reverse()

        for edge in bottom_edges:
            err, startVertex, endVertex = cutted_head.GetEdgeVertices(edge)
            bottom_vertices.append(startVertex)
        if self.calc_area(bottom_vertices) > 0: #make clockwise
            bottom_vertices.reverse()

        top_vertices = self.sort_from_left_bottom_point(top_vertices)
        bottom_vertices = self.sort_from_left_bottom_point(bottom_vertices)

        #top shape
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()
        for i in range(len(top_vertices) - 1):
            shape_builder.AddSide(top_vertices[i], top_vertices[i + 1], concrete_cover_array[i], 0)
        shape_builder.AddSide(top_vertices[-1], top_vertices[0], concrete_cover_array[-1], 0)
        self.set_hooks(shape_builder, hook_start_length, hook_start_angle, hook_end_length, hook_end_angle)

        shape_top = shape_builder.CreateStirrup(shape_props, AllplanReinf.StirrupType.Normal)

        
        #bottom shape
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()
        for i in range(len(bottom_vertices) - 1):
            shape_builder.AddSide(bottom_vertices[i], bottom_vertices[i + 1], concrete_cover_array[i], 0)
        shape_builder.AddSide(bottom_vertices[-1], bottom_vertices[0], concrete_cover_array[-1], 0)
        self.set_hooks(shape_builder, hook_start_length, hook_start_angle, hook_end_length, hook_end_angle)

        shape_bottom = shape_builder.CreateStirrup(shape_props, AllplanReinf.StirrupType.Normal)


        return AllplanReinf.BarPlacement(1, count + 1, shape_bottom, shape_top), [shape_top], shape_bottom

    def calc_area(self, poly):
        area = 0.0

        n = len(poly) - 1
        for i in range(0, n):
            area += (poly[i].Y - poly[i + 1].Y) * (poly[i].X + poly[i + 1].X)

        area += (poly[n].Y - poly[0].Y) * (poly[n].X + poly[0].X)
        area /= 2.0

        return area

    def sort_from_left_bottom_point(self, poly):
        min_point_index = 0
        for i in range(len(poly)):
            if ((poly[i].X < poly[min_point_index].X or math.isclose(poly[i].X, poly[min_point_index].X, abs_tol=1e-09)) and 
                (poly[i].Y < poly[min_point_index].Y or math.isclose(poly[i].Y, poly[min_point_index].Y, abs_tol=1e-09))):
                min_point_index = i

        new_poly = poly[min_point_index:] + poly[:min_point_index]

        return new_poly
    
    def create_geometry(self):
        """
        Create geometry of Precast Column Head

        Returns:
            tuple  with created elements and handles.
        """

        #head of the column
        if self.column_head_type == "Facade": #facade
            if self.offset_head > 0:
                if self.create_geometry_facade() == False:
                    return self.geometry

        if self.column_head_type == "Girder": #girder
            if self.width_girder_1 > 0 and self.height_girder_1 > 0:
                if self.create_geometry_girder() == False:
                    return self.geometry

        if self.column_head_type == "Niche": #niche
            if self.width_niche_1 > 0 and self.depth_niche_1 > 0 and self.height_niche_1 > 0:
                if self.create_geometry_niche() == False:
                    return self.geometry

        if self.column_head_type == "Fork": #gab-fork bearing
            if self.height_fork_1 > 0 and self.width_fork_1 > 0:
                if self.create_geometry_fork() == False:
                    return self.geometry

        return self.geometry

    def create_geometry_haunch(self):
        """        
        Create the element haunch

        Args:
            polyhedron:  the building polyhedron.
        """        

        #------------------ create the geometry - haunch
        #Bottom-Polygon
        if self.haunch_basis_is_column == True:
            traverse1  = AllplanGeo.Polygon3D()
            traverse1 += AllplanGeo.Point3D(0, 0, 0)
            traverse1 += AllplanGeo.Point3D(self.column_width, 0, 0)
            traverse1 += AllplanGeo.Point3D(self.column_width - self.column_right_slope, self.column_length, 0)
            traverse1 += AllplanGeo.Point3D(self.column_left_slope,  self.column_length, 0)
            traverse1 += AllplanGeo.Point3D(0, 0, 0)
        else:
            traverse1  = AllplanGeo.Polygon3D()
            traverse1 += AllplanGeo.Point3D(- self.haunch_width,                    - self.haunch_length, 0)
            traverse1 += AllplanGeo.Point3D(self.column_width + self.haunch_width,  - self.haunch_length, 0 )
            traverse1 += AllplanGeo.Point3D(self.column_width + self.haunch_width - self.column_right_slope,  self.column_length + self.haunch_length,0 )
            traverse1 += AllplanGeo.Point3D(self.column_left_slope - self.haunch_width,                    self.column_length + self.haunch_length, 0 )
            traverse1 += AllplanGeo.Point3D(- self.haunch_width,                    - self.haunch_length, 0)
        
        if not GeometryValidate.is_valid(traverse1):
            return False

        #Top-Polygon
        traverse2  = AllplanGeo.Polygon3D()
        traverse2 += AllplanGeo.Point3D(- self.haunch_width, - self.haunch_length, self.haunch_height)
        traverse2 += AllplanGeo.Point3D(self.column_width + self.haunch_width, - self.haunch_length, self.haunch_height )
        traverse2 += AllplanGeo.Point3D(self.column_width + self.haunch_width - self.column_right_slope,  self.column_length + self.haunch_length, self.haunch_height )
        traverse2 += AllplanGeo.Point3D(self.column_left_slope - self.haunch_width,  self.column_length + self.haunch_length, self.haunch_height )
        traverse2 += AllplanGeo.Point3D(- self.haunch_width, - self.haunch_length, self.haunch_height)
        
        if not GeometryValidate.is_valid(traverse2):
            return False

        #create the polyhedron-parts in the correct position and create the final polyhedron
        err, polyhedron_hunch = AllplanGeo.CreatePolyhedron(traverse1, traverse2)
        
        #move the polyhedron-parts in the correct position and create the final polyhedron
        polyhedron_hunch = AllplanGeo.Move( polyhedron_hunch, AllplanGeo.Vector3D(- self.ref_pnt_x_head + self.abs_refpkt_x_head, - self.ref_pnt_y_head + self.abs_refpkt_y_head,  self.abs_refpkt_z_head ) )

        return (polyhedron_hunch)

    def create_geometry_facade(self):
        """
        Create the element geometries

        Args:
            build_ele:  the building element.
        """

        #
        #------------------ create the geometry - facade
        #
        #subtraction polyhedron
        #
        #Front-Polygon
        slope_offset = 0
        if self.z_angle == 180:
            slope_offset = -self.column_left_slope
        traverse1  = AllplanGeo.Polygon3D()
        traverse1 += AllplanGeo.Point3D(slope_offset, 0, 0)
        traverse1 += AllplanGeo.Point3D(slope_offset - self.offset_head, 0, self.height_head)
        traverse1 += AllplanGeo.Point3D(slope_offset, 0, self.height_head)
        traverse1 += AllplanGeo.Point3D(slope_offset, 0, 0)

        if self.include_haunch: #haunch
            traverse1  = AllplanGeo.Polygon3D()
            traverse1 += AllplanGeo.Point3D(0,  - self.haunch_length, 0)
            traverse1 += AllplanGeo.Point3D(- self.offset_head,  - self.haunch_length, self.height_head)
            traverse1 += AllplanGeo.Point3D(0, - self.haunch_length, self.height_head)
            traverse1 += AllplanGeo.Point3D(0,  - self.haunch_length, 0)
        if not GeometryValidate.is_valid(traverse1):
            return False

        #End-Polygon
        length = self.column_length
        slope_offset = 0
        if self.z_angle == 0:
            slope_offset = -self.column_right_slope
        if self.z_angle == 90:
            length = self.column_width
        if self.z_angle == 270:
            length = self.column_width
        traverse2  = AllplanGeo.Polygon3D()
        traverse2 += AllplanGeo.Point3D(slope_offset, length, 0)
        traverse2 += AllplanGeo.Point3D(slope_offset - self.offset_head, length, self.height_head)
        traverse2 += AllplanGeo.Point3D(slope_offset, length,  self.height_head)
        traverse2 += AllplanGeo.Point3D(slope_offset, length, 0)

        if self.include_haunch: #haunch
            traverse2  = AllplanGeo.Polygon3D()
            traverse2 += AllplanGeo.Point3D(0, length + self.haunch_length, 0)
            traverse2 += AllplanGeo.Point3D(- self.offset_head, length + self.haunch_length, self.height_head)
            traverse2 += AllplanGeo.Point3D(0, length + self.haunch_length,  self.height_head)
            traverse2 += AllplanGeo.Point3D(0, length + self.haunch_length, 0)
                            
        if not GeometryValidate.is_valid(traverse2):
            return False

        #create the polyhedron-parts in the correct position and create the subtraction polyhedron
        err, polyhedron = AllplanGeo.CreatePolyhedron(traverse1, traverse2)
        
        #rotate the polyhedron-parts in the correct position and create the final polyhedron
        angle_z = AllplanGeo.Angle()
        angle_z.Deg = self.z_angle 
        rot_mat = AllplanGeo.Matrix3D()
        rot_mat.SetRotation(AllplanGeo.Line3D(AllplanGeo.Point3D(self.ref_pnt_x_head_sub  , self.ref_pnt_y_head_sub , self.ref_pnt_z_head_sub   ), AllplanGeo.Point3D(self.ref_pnt_x_head_sub , self.ref_pnt_y_head_sub ,  self.ref_pnt_z_head_sub   + 1000)), angle_z )
        polyhedron = AllplanGeo.Transform(polyhedron, rot_mat)
        
        if not GeometryValidate.is_valid(polyhedron):
           return False

        #move the polyhedron-parts in the correct position and create the final polyhedron
        polyhedron = AllplanGeo.Move( polyhedron, AllplanGeo.Vector3D(- self.ref_pnt_x_head_sub + self.abs_refpkt_x_head  , - self.ref_pnt_y_head_sub  + self.abs_refpkt_y_head  ,  self.ref_pnt_z_head_sub  + self.abs_refpkt_z_head   ) )

        #
        #minuend polyhedron
        #
        #create the polyhedron-parts in the correct position and create the minuend polyhedron
        #Front-Polygon
        traverse3  = AllplanGeo.Polygon3D()
        traverse3 += AllplanGeo.Point3D(0, 0, 0)
        traverse3 += AllplanGeo.Point3D(self.column_width, 0, 0)
        traverse3 += AllplanGeo.Point3D(self.column_width - self.column_right_slope, self.column_length, 0)
        traverse3 += AllplanGeo.Point3D(self.column_left_slope, self.column_length, 0)
        traverse3 += AllplanGeo.Point3D(0, 0, 0)

        if self.include_haunch: #haunch
            traverse3  = AllplanGeo.Polygon3D()
            traverse3 += AllplanGeo.Point3D(- self.haunch_width, - self.haunch_length, 0)
            traverse3 += AllplanGeo.Point3D(self.column_width + self.haunch_width,  - self.haunch_length, 0)
            traverse3 += AllplanGeo.Point3D(self.column_width + self.haunch_width, self.column_length + self.haunch_length, 0)
            traverse3 += AllplanGeo.Point3D(- self.haunch_width, self.column_length + self.haunch_length, 0)
            traverse3 += AllplanGeo.Point3D(- self.haunch_width, - self.haunch_length, 0)

        if not GeometryValidate.is_valid(traverse3):
            return False

        #End-Polygon
        traverse4  = AllplanGeo.Polygon3D()
        traverse4 += AllplanGeo.Point3D(0, 0, self.height_head)
        traverse4 += AllplanGeo.Point3D(self.column_width , 0, self.height_head)
        traverse4 += AllplanGeo.Point3D(self.column_width - self.column_right_slope, self.column_length , self.height_head)
        traverse4 += AllplanGeo.Point3D(self.column_left_slope, self.column_length , self.height_head)
        traverse4 += AllplanGeo.Point3D(0, 0, self.height_head)

        if self.include_haunch: #haunch
            traverse4  = AllplanGeo.Polygon3D()
            traverse4 += AllplanGeo.Point3D(- self.haunch_width, - self.haunch_length, self.height_head)
            traverse4 += AllplanGeo.Point3D(self.column_width + self.haunch_width,  - self.haunch_length, self.height_head)
            traverse4 += AllplanGeo.Point3D(self.column_width + self.haunch_width, self.column_length + self.haunch_length , self.height_head)
            traverse4 += AllplanGeo.Point3D(- self.haunch_width, self.column_length + self.haunch_length, self.height_head)
            traverse4 += AllplanGeo.Point3D(- self.haunch_width, - self.haunch_length, self.height_head)

        if not GeometryValidate.is_valid(traverse4):
            return False

        err, polyhedron_minued = AllplanGeo.CreatePolyhedron(traverse3, traverse4)

        #move the polyhedron-parts in the correct position and create the final polyhedron
        polyhedron_minued = AllplanGeo.Move( polyhedron_minued, AllplanGeo.Vector3D(- self.ref_pnt_x_head + self.abs_refpkt_x_head , - self.ref_pnt_y_head  + self.abs_refpkt_y_head  ,  self.ref_pnt_z_head  + self.abs_refpkt_z_head   ) )

        #------------------ create the geometry - haunch
        if self.include_haunch:
            polyhedron_hunch = self.create_geometry_haunch()
            err, polyhedron_minued = AllplanGeo.MakeUnion(polyhedron_hunch,polyhedron_minued)

        err, polyhed = AllplanGeo.MakeSubtraction(polyhedron_minued,polyhedron)

        self.geometry = polyhed

        return True

    def create_geometry_girder(self):
        """
        Create the element geometries

        Args:
            build_ele:  the building element.
        """
        #
        #minuend polyhedron
        #
        #create the polyhedron-parts in the correct position and create the minuend polyhedron
        #Front-Polygon
        traverse3  = AllplanGeo.Polygon3D()
        traverse3 += AllplanGeo.Point3D(0, 0, 0)
        traverse3 += AllplanGeo.Point3D(self.column_width, 0, 0)
        traverse3 += AllplanGeo.Point3D(self.column_width - self.column_right_slope, self.column_length, 0)
        traverse3 += AllplanGeo.Point3D(self.column_left_slope, self.column_length, 0)
        traverse3 += AllplanGeo.Point3D(0, 0, 0)

        if self.include_haunch: #haunch
            traverse3  = AllplanGeo.Polygon3D()
            traverse3 += AllplanGeo.Point3D(- self.haunch_width, - self.haunch_length, 0)
            traverse3 += AllplanGeo.Point3D(self.column_width + self.haunch_width,  - self.haunch_length, 0)
            traverse3 += AllplanGeo.Point3D(self.column_width + self.haunch_width - self.column_right_slope, self.column_length+ self.haunch_length, 0)
            traverse3 += AllplanGeo.Point3D(self.column_left_slope - self.haunch_width, self.column_length+ self.haunch_length, 0)
            traverse3 += AllplanGeo.Point3D(- self.haunch_width, - self.haunch_length, 0)

        if not GeometryValidate.is_valid(traverse3):
            return False

        #End-Polygon
        traverse4  = AllplanGeo.Polygon3D()
        traverse4 += AllplanGeo.Point3D(0, 0, self.height_head)
        traverse4 += AllplanGeo.Point3D(self.column_width , 0, self.height_head)
        traverse4 += AllplanGeo.Point3D(self.column_width - self.column_right_slope, self.column_length , self.height_head)
        traverse4 += AllplanGeo.Point3D(self.column_left_slope, self.column_length , self.height_head)
        traverse4 += AllplanGeo.Point3D(0, 0, self.height_head)

        if self.include_haunch: #haunch
            traverse4  = AllplanGeo.Polygon3D()
            traverse4 += AllplanGeo.Point3D(- self.haunch_width, - self.haunch_length, self.height_head)
            traverse4 += AllplanGeo.Point3D(self.column_width + self.haunch_width,  - self.haunch_length, self.height_head)
            traverse4 += AllplanGeo.Point3D(self.column_width + self.haunch_width - self.column_right_slope, self.column_length + self.haunch_length , self.height_head)
            traverse4 += AllplanGeo.Point3D(self.column_left_slope- self.haunch_width, self.column_length + self.haunch_length, self.height_head)
            traverse4 += AllplanGeo.Point3D(- self.haunch_width, - self.haunch_length, self.height_head)

        if not GeometryValidate.is_valid(traverse4):
            return False

        err, polyhedron_minued = AllplanGeo.CreatePolyhedron(traverse3, traverse4)

        #move the polyhedron-parts in the correct position and create the final polyhedron
        polyhedron_minued = AllplanGeo.Move( polyhedron_minued, AllplanGeo.Vector3D(- self.ref_pnt_x_head + self.abs_refpkt_x_head , - self.ref_pnt_y_head  + self.abs_refpkt_y_head  ,  self.ref_pnt_z_head  + self.abs_refpkt_z_head   ) )

        #
        #subtraction polyhedron I
        #
        #Front-Polygon
        dy_off = 0  # in Ermangelung von CutPlanes
        dz_off = self.height_head - self.height_girder_1
        slope_offset = 0
        if self.z_angle == 180:
            slope_offset = -self.column_left_slope
        traverse1  = AllplanGeo.Polygon3D()
        traverse1 += AllplanGeo.Point3D(slope_offset, dy_off, dz_off)
        traverse1 += AllplanGeo.Point3D(slope_offset - self.width_girder_1, dy_off, dz_off)
        traverse1 += AllplanGeo.Point3D(slope_offset - self.width_girder_1, dy_off, self.height_girder_1 + dz_off)
        traverse1 += AllplanGeo.Point3D(slope_offset, dy_off, self.height_girder_1 + dz_off)
        traverse1 += AllplanGeo.Point3D(slope_offset, dy_off, dz_off)

        if not GeometryValidate.is_valid(traverse1):
            return False

        #End-Polygon
        length = self.column_length
        if self.z_angle == 90:
            length = self.column_width
        if self.z_angle == 270:
            length = self.column_width
        dy_off = 0
        slope_offset = 0
        if self.z_angle == 0:
            slope_offset = -self.column_right_slope
        traverse2  = AllplanGeo.Polygon3D()
        traverse2 += AllplanGeo.Point3D(slope_offset, length + dy_off, dz_off)
        traverse2 += AllplanGeo.Point3D(slope_offset - self.width_girder_1, length + dy_off, dz_off)
        traverse2 += AllplanGeo.Point3D(slope_offset - self.width_girder_1, length + dy_off, self.height_girder_1 + dz_off)
        traverse2 += AllplanGeo.Point3D(slope_offset, length + dy_off, self.height_girder_1 + dz_off)
        traverse2 += AllplanGeo.Point3D(slope_offset, length + dy_off, dz_off)
                            
        if not GeometryValidate.is_valid(traverse2):
            return False

        #create the polyhedron-parts in the correct position and create the subtraction polyhedron
        err, polyhedron = AllplanGeo.CreatePolyhedron(traverse1, traverse2)
        
        #rotate the polyhedron-parts in the correct position and create the final polyhedron
        angle_z = AllplanGeo.Angle()
        angle_z.Deg = self.z_angle 
        rot_mat = AllplanGeo.Matrix3D()
        rot_mat.SetRotation(AllplanGeo.Line3D(AllplanGeo.Point3D(self.ref_pnt_x_head_sub  , self.ref_pnt_y_head_sub , self.ref_pnt_z_head_sub   ), AllplanGeo.Point3D(self.ref_pnt_x_head_sub , self.ref_pnt_y_head_sub ,  self.ref_pnt_z_head_sub   + 1000)), angle_z )
        polyhedron = AllplanGeo.Transform(polyhedron, rot_mat)
        
        if not GeometryValidate.is_valid(polyhedron):
           return False

        #move the polyhedron-parts in the correct position and create the final polyhedron
        polyhedron = AllplanGeo.Move( polyhedron, AllplanGeo.Vector3D(- self.ref_pnt_x_head_sub + self.abs_refpkt_x_head  , - self.ref_pnt_y_head_sub  + self.abs_refpkt_y_head  ,  self.ref_pnt_z_head_sub  + self.abs_refpkt_z_head   ) )
        
        err, polyhed = AllplanGeo.MakeSubtraction(polyhedron_minued,polyhedron)

        if self.girderbothsided == True and self.width_girder_2 > 0 and self.height_girder_2 > 0:
            #
            #subtraction polyhedron II
            #
            #Front-Polygon
            dy_off = 0  # in Ermangelung von CutPlanes
            dz_off = self.height_head - self.height_girder_2
            slope_offset = 0
            if self.z_angle == 0:
                slope_offset = -self.column_left_slope
            traverse1  = AllplanGeo.Polygon3D()
            traverse1 += AllplanGeo.Point3D(slope_offset, dy_off, dz_off)
            traverse1 += AllplanGeo.Point3D(slope_offset - self.width_girder_2, dy_off, dz_off)
            traverse1 += AllplanGeo.Point3D(slope_offset - self.width_girder_2, dy_off, self.height_girder_2 + dz_off)
            traverse1 += AllplanGeo.Point3D(slope_offset, dy_off, self.height_girder_2 + dz_off)
            traverse1 += AllplanGeo.Point3D(slope_offset, dy_off, dz_off)

            if not GeometryValidate.is_valid(traverse1):
                return False

            #End-Polygon
            slope_offset = 0
            dy_off = 0
            if self.z_angle == 180:
                slope_offset = -self.column_right_slope
            length = self.column_length
            if self.z_angle == 90:
                length = self.column_width
            if self.z_angle == 270:
                length = self.column_width
            traverse2  = AllplanGeo.Polygon3D()
            traverse2 += AllplanGeo.Point3D(slope_offset, length + dy_off, dz_off)
            traverse2 += AllplanGeo.Point3D(slope_offset - self.width_girder_2, length + dy_off, dz_off)
            traverse2 += AllplanGeo.Point3D(slope_offset - self.width_girder_2, length + dy_off, self.height_girder_2 + dz_off)
            traverse2 += AllplanGeo.Point3D(slope_offset, length + dy_off, self.height_girder_2 + dz_off)
            traverse2 += AllplanGeo.Point3D(slope_offset, length + dy_off, dz_off)
                            
            if not GeometryValidate.is_valid(traverse2):
                return False

            #create the polyhedron-parts in the correct position and create the subtraction polyhedron
            err, polyhedronII = AllplanGeo.CreatePolyhedron(traverse1, traverse2)
        
            #rotate the polyhedron-parts in the correct position and create the final polyhedron
            angle_z = AllplanGeo.Angle()
            angle_z.Deg = self.z_angle + 180.
            rot_mat = AllplanGeo.Matrix3D()
            rot_mat.SetRotation(AllplanGeo.Line3D(AllplanGeo.Point3D(self.ref_pnt_x_head_subr  , self.ref_pnt_y_head_subr , self.ref_pnt_z_head_sub   ), AllplanGeo.Point3D(self.ref_pnt_x_head_subr , self.ref_pnt_y_head_subr ,  self.ref_pnt_z_head_sub   + 1000)), angle_z )
            polyhedronII = AllplanGeo.Transform(polyhedronII, rot_mat)
        
            if not GeometryValidate.is_valid(polyhedronII):
               return False

            #move the polyhedron-parts in the correct position and create the final polyhedron
            polyhedronII = AllplanGeo.Move( polyhedronII, AllplanGeo.Vector3D( -self.ref_pnt_x_head_subr + self.abs_refpkt_x_head  ,  -self.ref_pnt_y_head_subr  + self.abs_refpkt_y_head  ,  self.ref_pnt_z_head_sub  + self.abs_refpkt_z_head   ) )
            
            err, polyhed = AllplanGeo.MakeSubtraction(polyhed,polyhedronII)

        #------------------ create the geometry - haunch
        if self.include_haunch:
            polyhedron_hunch = self.create_geometry_haunch()
            err, polyhed = AllplanGeo.MakeUnion(polyhedron_hunch,polyhed)
           
        self.geometry = polyhed

        return True

    def create_geometry_niche(self):
        """
        Create the element geometries

        Args:
            build_ele:  the building element.
        """
        #
        #minuend polyhedron
        #
        #create the polyhedron-parts in the correct position and create the minuend polyhedron
        #Front-Polygon
        traverse3  = AllplanGeo.Polygon3D()
        traverse3 += AllplanGeo.Point3D(0, 0, 0)
        traverse3 += AllplanGeo.Point3D(self.column_width, 0, 0)
        traverse3 += AllplanGeo.Point3D(self.column_width - self.column_right_slope, self.column_length, 0)
        traverse3 += AllplanGeo.Point3D(self.column_left_slope, self.column_length, 0)
        traverse3 += AllplanGeo.Point3D(0, 0, 0)

        if self.include_haunch: #haunch
            traverse3  = AllplanGeo.Polygon3D()
            traverse3 += AllplanGeo.Point3D(- self.haunch_width, - self.haunch_length, 0)
            traverse3 += AllplanGeo.Point3D(self.column_width + self.haunch_width,  - self.haunch_length, 0)
            traverse3 += AllplanGeo.Point3D(self.column_width + self.haunch_width, self.column_length + self.haunch_length, 0)
            traverse3 += AllplanGeo.Point3D(- self.haunch_width, self.column_length + self.haunch_length, 0)
            traverse3 += AllplanGeo.Point3D(- self.haunch_width, - self.haunch_length, 0)

        if not GeometryValidate.is_valid(traverse3):
            return False

        #End-Polygon
        traverse4  = AllplanGeo.Polygon3D()
        traverse4 += AllplanGeo.Point3D(0, 0, self.height_head)
        traverse4 += AllplanGeo.Point3D(self.column_width , 0, self.height_head)
        traverse4 += AllplanGeo.Point3D(self.column_width - self.column_right_slope, self.column_length , self.height_head)
        traverse4 += AllplanGeo.Point3D(self.column_left_slope, self.column_length , self.height_head)
        traverse4 += AllplanGeo.Point3D(0, 0, self.height_head)

        if self.include_haunch: #haunch
            traverse4  = AllplanGeo.Polygon3D()
            traverse4 += AllplanGeo.Point3D(- self.haunch_width, - self.haunch_length, self.height_head)
            traverse4 += AllplanGeo.Point3D(self.column_width + self.haunch_width,  - self.haunch_length, self.height_head)
            traverse4 += AllplanGeo.Point3D(self.column_width + self.haunch_width, self.column_length + self.haunch_length , self.height_head)
            traverse4 += AllplanGeo.Point3D(- self.haunch_width, self.column_length + self.haunch_length, self.height_head)
            traverse4 += AllplanGeo.Point3D(- self.haunch_width, - self.haunch_length, self.height_head)

        if not GeometryValidate.is_valid(traverse4):
            return False

        err, polyhedron_minued = AllplanGeo.CreatePolyhedron(traverse3, traverse4)

        #move the polyhedron-parts in the correct position and create the final polyhedron
        polyhedron_minued = AllplanGeo.Move( polyhedron_minued, AllplanGeo.Vector3D(- self.ref_pnt_x_head + self.abs_refpkt_x_head , - self.ref_pnt_y_head  + self.abs_refpkt_y_head  ,  self.ref_pnt_z_head  + self.abs_refpkt_z_head   ) )

        #
        #subtraction polyhedron I
        #
        #Front-Polygon
        dz_off = self.height_head - self.height_niche_1
        traverse1  = AllplanGeo.Polygon3D()
        traverse1 += AllplanGeo.Point3D(0, 0, dz_off)
        traverse1 += AllplanGeo.Point3D(0, 0, self.height_niche_1 + dz_off)
        traverse1 += AllplanGeo.Point3D(0, self.width_niche_1, self.height_niche_1 + dz_off)
        traverse1 += AllplanGeo.Point3D(0, self.width_niche_1, dz_off)
        traverse1 += AllplanGeo.Point3D(0, 0, dz_off)

        if not GeometryValidate.is_valid(traverse1):
            return False

        #End-Polygon
        traverse2  = AllplanGeo.Polygon3D()
        traverse2 += AllplanGeo.Point3D(-self.depth_niche_1, 0, dz_off)
        traverse2 += AllplanGeo.Point3D(-self.depth_niche_1, 0, self.height_niche_1 + dz_off)
        traverse2 += AllplanGeo.Point3D(-self.depth_niche_1, self.width_niche_1, self.height_niche_1 + dz_off)
        traverse2 += AllplanGeo.Point3D(-self.depth_niche_1, self.width_niche_1, dz_off)
        traverse2 += AllplanGeo.Point3D(-self.depth_niche_1, 0, dz_off)
                            
        if not GeometryValidate.is_valid(traverse2):
            return False

        #create the polyhedron-parts in the correct position and create the subtraction polyhedron
        err, polyhedron = AllplanGeo.CreatePolyhedron(traverse1, traverse2)

         #rotate the polyhedron-parts in the correct position and create the final polyhedron
        angle_z = AllplanGeo.Angle()
        angle_z.Deg = self.z_angle 
        rot_mat = AllplanGeo.Matrix3D()
        rot_mat.SetRotation(AllplanGeo.Line3D(AllplanGeo.Point3D(self.ref_pnt_x_head_sub  , self.ref_pnt_y_head_sub , self.ref_pnt_z_head_sub   ), AllplanGeo.Point3D(self.ref_pnt_x_head_sub , self.ref_pnt_y_head_sub ,  self.ref_pnt_z_head_sub   + 1000)), angle_z )
        polyhedron = AllplanGeo.Transform(polyhedron, rot_mat)
        
        if not GeometryValidate.is_valid(polyhedron):
           return False

        #move the polyhedron-parts in the correct position and create the final polyhedron
        polyhedron = AllplanGeo.Move( polyhedron, AllplanGeo.Vector3D(- self.ref_pnt_x_head_sub + self.abs_refpkt_x_head  , - self.ref_pnt_y_head_sub  + self.abs_refpkt_y_head  ,  self.ref_pnt_z_head_sub  + self.abs_refpkt_z_head   ) )
        
        err, polyhed = AllplanGeo.MakeSubtraction(polyhedron_minued,polyhedron)

        if  self.nichebothsided == True and self.width_niche_2 > 0 and self.depth_niche_2 > 0 and self.height_niche_2 > 0:
            #
            #subtraction polyhedron II
            #
            #Front-Polygon
            dz_off = self.height_head - self.height_niche_2
            traverse1  = AllplanGeo.Polygon3D()
            traverse1 += AllplanGeo.Point3D(0, 0, dz_off)
            traverse1 += AllplanGeo.Point3D(0, 0, self.height_niche_2 + dz_off)
            traverse1 += AllplanGeo.Point3D(0, self.width_niche_2, self.height_niche_2 + dz_off)
            traverse1 += AllplanGeo.Point3D(0, self.width_niche_2, dz_off)
            traverse1 += AllplanGeo.Point3D(0, 0, dz_off)

            if not GeometryValidate.is_valid(traverse1):
                return False

            #End-Polygon

            traverse2  = AllplanGeo.Polygon3D()
            traverse2 += AllplanGeo.Point3D(-self.depth_niche_2, 0, dz_off)
            traverse2 += AllplanGeo.Point3D(-self.depth_niche_2, 0, self.height_niche_2 + dz_off)
            traverse2 += AllplanGeo.Point3D(-self.depth_niche_2, self.width_niche_2, self.height_niche_2 + dz_off)
            traverse2 += AllplanGeo.Point3D(-self.depth_niche_2, self.width_niche_2, dz_off)
            traverse2 += AllplanGeo.Point3D(-self.depth_niche_2, 0, dz_off)
                            
            if not GeometryValidate.is_valid(traverse2):
                return False

            #create the polyhedron-parts in the correct position and create the subtraction polyhedron
            err, polyhedronII = AllplanGeo.CreatePolyhedron(traverse1, traverse2)
        
            #rotate the polyhedron-parts in the correct position and create the final polyhedron
            angle_z = AllplanGeo.Angle()
            angle_z.Deg = self.z_angle + 180.
            rot_mat = AllplanGeo.Matrix3D()
            rot_mat.SetRotation(AllplanGeo.Line3D(AllplanGeo.Point3D(self.ref_pnt_x_head_subr  , self.ref_pnt_y_head_subr , self.ref_pnt_z_head_sub   ), AllplanGeo.Point3D(self.ref_pnt_x_head_subr , self.ref_pnt_y_head_subr ,  self.ref_pnt_z_head_sub   + 1000)), angle_z )
            polyhedronII = AllplanGeo.Transform(polyhedronII, rot_mat)
        
            if not GeometryValidate.is_valid(polyhedronII):
               return False

            #move the polyhedron-parts in the correct position and create the final polyhedron
            polyhedronII = AllplanGeo.Move( polyhedronII, AllplanGeo.Vector3D( -self.ref_pnt_x_head_subr + self.abs_refpkt_x_head  ,  -self.ref_pnt_y_head_subr  + self.abs_refpkt_y_head  ,  self.ref_pnt_z_head_sub  + self.abs_refpkt_z_head   ) )
            
            err, polyhed = AllplanGeo.MakeSubtraction(polyhed,polyhedronII)

        #------------------ create the geometry - haunch
        if self.include_haunch:
            polyhedron_hunch = self.create_geometry_haunch()
            err, polyhed = AllplanGeo.MakeUnion(polyhedron_hunch,polyhed)
            
        self.geometry = polyhed

        return True

    def create_geometry_fork(self):
        """
        Create the element geometries

        Args:
            build_ele:  the building element.
        """
        #minuend polyhedron 
        #create the polyhedron-parts in the correct position and create the minuend polyhedron
        #Front-Polygon
        traverse3  = AllplanGeo.Polygon3D()
        traverse3 += AllplanGeo.Point3D(0, 0, 0)
        traverse3 += AllplanGeo.Point3D(self.column_width, 0, 0)
        traverse3 += AllplanGeo.Point3D(self.column_width - self.column_right_slope, self.column_length, 0)
        traverse3 += AllplanGeo.Point3D(self.column_left_slope, self.column_length, 0)
        traverse3 += AllplanGeo.Point3D(0, 0, 0)

        if self.include_haunch: #haunch
            traverse3  = AllplanGeo.Polygon3D()
            traverse3 += AllplanGeo.Point3D(- self.haunch_width, - self.haunch_length, 0)
            traverse3 += AllplanGeo.Point3D(self.column_width + self.haunch_width,  - self.haunch_length, 0)
            traverse3 += AllplanGeo.Point3D(self.column_width + self.haunch_width, self.column_length + self.haunch_length, 0)
            traverse3 += AllplanGeo.Point3D(- self.haunch_width, self.column_length + self.haunch_length, 0)
            traverse3 += AllplanGeo.Point3D(- self.haunch_width, - self.haunch_length, 0)

        if not GeometryValidate.is_valid(traverse3):
            return False

        #End-Polygon
        traverse4  = AllplanGeo.Polygon3D()
        traverse4 += AllplanGeo.Point3D(0, 0, self.height_head)
        traverse4 += AllplanGeo.Point3D(self.column_width , 0, self.height_head)
        traverse4 += AllplanGeo.Point3D(self.column_width - self.column_right_slope, self.column_length , self.height_head)
        traverse4 += AllplanGeo.Point3D(self.column_left_slope, self.column_length , self.height_head)
        traverse4 += AllplanGeo.Point3D(0, 0, self.height_head)

        if self.include_haunch: #haunch
            traverse4  = AllplanGeo.Polygon3D()
            traverse4 += AllplanGeo.Point3D(- self.haunch_width, - self.haunch_length, self.height_head)
            traverse4 += AllplanGeo.Point3D(self.column_width + self.haunch_width,  - self.haunch_length, self.height_head)
            traverse4 += AllplanGeo.Point3D(self.column_width + self.haunch_width, self.column_length + self.haunch_length , self.height_head)
            traverse4 += AllplanGeo.Point3D(- self.haunch_width, self.column_length + self.haunch_length, self.height_head)
            traverse4 += AllplanGeo.Point3D(- self.haunch_width, - self.haunch_length, self.height_head)

        if not GeometryValidate.is_valid(traverse4):
            return False

        err, polyhedron_minued = AllplanGeo.CreatePolyhedron(traverse3, traverse4)

        #move the polyhedron-parts in the correct position and create the final polyhedron
        polyhedron_minued = AllplanGeo.Move( polyhedron_minued, AllplanGeo.Vector3D(- self.ref_pnt_x_head + self.abs_refpkt_x_head , - self.ref_pnt_y_head  + self.abs_refpkt_y_head  ,  self.ref_pnt_z_head  + self.abs_refpkt_z_head   ) )
        
        #
        #subtraction polyhedron I
        #
        #Front-Polygon

        if self.z_angle ==   0: dx_off = self.column_width + self.haunch_width + self.haunch_width
        if self.z_angle ==  90: dx_off = self.column_length + self.haunch_length + self.haunch_length
        if self.z_angle == 180: dx_off = self.column_width + self.haunch_width + self.haunch_width
        if self.z_angle == 270: dx_off = self.column_length + self.haunch_length + self.haunch_length

        dz_off = self.height_head - self.height_fork_1
        traverse1  = AllplanGeo.Polygon3D()
        traverse1 += AllplanGeo.Point3D(0, 0, dz_off)
        traverse1 += AllplanGeo.Point3D(0, 0, self.height_fork_1 + dz_off)
        traverse1 += AllplanGeo.Point3D(0, self.width_fork_1, self.height_fork_1 + dz_off)
        traverse1 += AllplanGeo.Point3D(0, self.width_fork_1, dz_off)
        traverse1 += AllplanGeo.Point3D(0, 0, dz_off)

        if not GeometryValidate.is_valid(traverse1):
            return False

        #End-Polygon
        traverse2  = AllplanGeo.Polygon3D()
        traverse2 += AllplanGeo.Point3D(- dx_off, 0, dz_off)
        traverse2 += AllplanGeo.Point3D(- dx_off, 0, self.height_fork_1 + dz_off)
        traverse2 += AllplanGeo.Point3D(- dx_off, self.width_fork_1, self.height_fork_1 + dz_off)
        traverse2 += AllplanGeo.Point3D(- dx_off, self.width_fork_1, dz_off)
        traverse2 += AllplanGeo.Point3D(- dx_off, 0, dz_off)
                            
        if not GeometryValidate.is_valid(traverse2):
            return False

        #create the polyhedron-parts in the correct position and create the subtraction polyhedron
        err, polyhedron = AllplanGeo.CreatePolyhedron(traverse1, traverse2)

        #rotate the polyhedron-parts in the correct position and create the final polyhedron
        angle_z = AllplanGeo.Angle()
        angle_z.Deg = self.z_angle 
        rot_mat = AllplanGeo.Matrix3D()
        rot_mat.SetRotation(AllplanGeo.Line3D(AllplanGeo.Point3D(self.ref_pnt_x_head_sub  , self.ref_pnt_y_head_sub , self.ref_pnt_z_head_sub   ), AllplanGeo.Point3D(self.ref_pnt_x_head_sub , self.ref_pnt_y_head_sub ,  self.ref_pnt_z_head_sub   + 1000)), angle_z )
        polyhedron = AllplanGeo.Transform(polyhedron, rot_mat)
        
        if not GeometryValidate.is_valid(polyhedron):
           return False

        #move the polyhedron-parts in the correct position and create the final polyhedron
        polyhedron = AllplanGeo.Move( polyhedron, AllplanGeo.Vector3D(- self.ref_pnt_x_head_sub + self.abs_refpkt_x_head  , - self.ref_pnt_y_head_sub  + self.abs_refpkt_y_head  ,  self.ref_pnt_z_head_sub  + self.abs_refpkt_z_head   ) )

        err, polyhed = AllplanGeo.MakeSubtraction(polyhedron_minued,polyhedron)

        
        if self.fork_right_angeled == True and self.height_fork_2 > 0 and self.width_fork_2 > 0:
            #
            #subtraction polyhedron II
            #
            #Front-Polygon
            
            if self.z_angle ==   0: dx_off = self.column_length + self.haunch_length + self.haunch_length
            if self.z_angle ==  90: dx_off = self.column_width + self.haunch_width + self.haunch_width
            if self.z_angle == 180: dx_off = self.column_length + self.haunch_length + self.haunch_length
            if self.z_angle == 270: dx_off = self.column_width + self.haunch_width + self.haunch_width

            dz_off = self.height_head - self.height_fork_2
            traverse1  = AllplanGeo.Polygon3D()
            traverse1 += AllplanGeo.Point3D(0, 0, dz_off)
            traverse1 += AllplanGeo.Point3D(0, 0, self.height_fork_2 + dz_off)
            traverse1 += AllplanGeo.Point3D(0, self.width_fork_2, self.height_fork_2 + dz_off)
            traverse1 += AllplanGeo.Point3D(0, self.width_fork_2, dz_off)
            traverse1 += AllplanGeo.Point3D(0, 0, dz_off)

            if not GeometryValidate.is_valid(traverse1):
                return False

            #End-Polygon
            traverse2  = AllplanGeo.Polygon3D()
            traverse2 += AllplanGeo.Point3D(- dx_off, 0, dz_off)
            traverse2 += AllplanGeo.Point3D(- dx_off, 0, self.height_fork_2 + dz_off)
            traverse2 += AllplanGeo.Point3D(- dx_off, self.width_fork_2, self.height_fork_2 + dz_off)
            traverse2 += AllplanGeo.Point3D(- dx_off, self.width_fork_2, dz_off)
            traverse2 += AllplanGeo.Point3D(- dx_off, 0, dz_off)
                            
            if not GeometryValidate.is_valid(traverse2):
                return False

            #create the polyhedron-parts in the correct position and create the subtraction polyhedron
            err, polyhedron = AllplanGeo.CreatePolyhedron(traverse1, traverse2)

            #rotate the polyhedron-parts in the correct position and create the final polyhedron
            angle_z = AllplanGeo.Angle()
            angle_z.Deg = self.z_angle + 90.
            rot_mat = AllplanGeo.Matrix3D()
            rot_mat.SetRotation(AllplanGeo.Line3D(AllplanGeo.Point3D(self.ref_pnt_x_head_sub_II  , self.ref_pnt_y_head_sub_II , self.ref_pnt_z_head_sub   ), AllplanGeo.Point3D(self.ref_pnt_x_head_sub_II , self.ref_pnt_y_head_sub_II ,  self.ref_pnt_z_head_sub + 1000)), angle_z )
            polyhedron = AllplanGeo.Transform(polyhedron, rot_mat)
        
            if not GeometryValidate.is_valid(polyhedron):
               return False

            #move the polyhedron-parts in the correct position and create the final polyhedron
            polyhedron = AllplanGeo.Move( polyhedron, AllplanGeo.Vector3D(- self.ref_pnt_x_head_sub_II + self.abs_refpkt_x_head  , - self.ref_pnt_y_head_sub_II  + self.abs_refpkt_y_head  ,  self.ref_pnt_z_head_sub  + self.abs_refpkt_z_head   ) )

            err, polyhed = AllplanGeo.MakeSubtraction(polyhed,polyhedron)

        #------------------ create the geometry - haunch
        if self.include_haunch:
            polyhedron_hunch = self.create_geometry_haunch()
            err, polyhed = AllplanGeo.MakeUnion(polyhedron_hunch,polyhed)
        
        self.geometry = polyhed

        return True


