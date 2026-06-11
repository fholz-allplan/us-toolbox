# Initial development – Allbau Software GmbH, http://www.allplan-tools.de
print("Loading ColumnBars.py")
import math
import webbrowser
from .part_version import *

import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_Reinforcement as AllplanReinf
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_Utility as AllplanUtil
from BuildingElementListService import BuildingElementListService

import AllbauLibrary.StdReinfShapeBuilder.GeneralReinfShapeBuilder as GeneralShapeBuilder
import AllbauLibrary.StdReinfShapeBuilder.LinearBarPlacementBuilder as LinearBarBuilder
import AllbauLibrary.StdReinfShapeBuilder.BeamReinfShapeBuilder as ColumnBuilder

import GeometryValidate as GeometryValidate

from AllbauLibrary.StdReinfShapeBuilder.ConcreteCoverProperties import ConcreteCoverProperties
from AllbauLibrary.StdReinfShapeBuilder.ReinforcementShapeProperties import ReinforcementShapeProperties
from AllbauLibrary.StdReinfShapeBuilder.RotationAngles import RotationAngles
from AllbauLibrary.StdReinfShapeBuilder.BarShapePlacementUtil import BarShapePlacementUtil

from HandleDirection import HandleDirection
from HandleProperties import HandleProperties
from PythonPart import View2D3D, PythonPart

from AllbauLibrary.ModularConstructionSystem.PP_Interpret_Basics import PP_Interpret_Util, Select_Basics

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
    
    
    APP_name = 'Columns bars'
    
    if event_id == 1000:
        print("event fired: ", event_id)
        webbrowser.open(column_bars_youtube)
        return True
    elif event_id == 2000:
        print("event fired: ", event_id)
        webbrowser.open('mailto:' + email_address + '?subject=' + email_subject + APP_name + ' ' + column_bars_version + '&body=' + email_body)
        return True
    else:
        print("unknown event id ", event_id)

    return False

# Method for element creation
def create_element(build_ele, doc):
    """
    Creation of element

    Args:
        build_ele:  the building elements
        doc:             input document

    Returns:
            tuple  with created elements, handles and (optional) reinforcement.
    """

    # Delete unused arguments
    del doc
    
    Column_bars = ColumnBars(build_ele)

    return Column_bars.create()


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


class ColumnBars:
    def __init__(self, build_ele):
        """
        Initialisation of class ColumnBars

        Args:
            build_ele_list:  the building element list
        """
        self.model_ele_list      = []
        self.reinf_ele_list      = []
        self.handle_list         = []
        self.build_ele      = build_ele

        self.IsPP                = build_ele.isPP.value
        self.hide_3d_body        = build_ele.Hide3DBody.value
            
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

        # Attribute fields

        self.release_id                     = self.build_ele.ReleaseIdString.value
        self.release_desc                   = self.build_ele.ReleaseDescriptionString.value

        # Body Fields
        self.width               = build_ele.ColumnWidth.value
        self.length               = build_ele.ColumnDepth.value
        self.height              = build_ele.ColumnHeight.value

        #Reference point 
        self.refpoint               = build_ele.RefPoint.value


        if self.refpoint == 5:       #center-center
            self.ref_pnt_x                  = self.length / 2
            self.ref_pnt_y                  = self.width / 2
            self.ref_pnt_z                  = 0

        elif self.refpoint ==  1:    #top-left
            self.ref_pnt_x                  = 0
            self.ref_pnt_y                  = self.width
            self.ref_pnt_z                  = 0
        elif self.refpoint ==  2:    #top-center
            self.ref_pnt_x                  = self.length / 2
            self.ref_pnt_y                  = self.width
            self.ref_pnt_z                  = 0
        elif self.refpoint ==  3:    #top-right
            self.ref_pnt_x                  = self.length
            self.ref_pnt_y                  = self.width
            self.ref_pnt_z                  = 0
        elif self.refpoint ==  4:    #center-left
            self.ref_pnt_x                  = 0
            self.ref_pnt_y                  = self.width / 2
            self.ref_pnt_z                  = 0
        elif self.refpoint ==  6:    #center-right
            self.ref_pnt_x                  = self.length
            self.ref_pnt_y                  = self.width / 2
            self.ref_pnt_z                  = 0
        elif self.refpoint ==  7:    #bottom-left
            self.ref_pnt_x                  = 0
            self.ref_pnt_y                  = 0
            self.ref_pnt_z                  = 0
        elif self.refpoint ==  8:    #bottom-center
            self.ref_pnt_x                  = self.length / 2
            self.ref_pnt_y                  = 0
            self.ref_pnt_z                  = 0
        elif self.refpoint ==  9:    #bottom-right
            self.ref_pnt_x                  = self.length 
            self.ref_pnt_y                  = 0
            self.ref_pnt_z                  = 0
        else:                        #center-center
            self.ref_pnt_x                  = self.length / 2
            self.ref_pnt_y                  = self.width / 2
            self.ref_pnt_z                  = 0

        self.ref_pnt_assembling_x           = self.length / 2
        self.ref_pnt_assembling_y           = self.width / 2
        self.ref_pnt_assembling_z           = 0

        self.rot_x                  = build_ele.Angle_x.value
        self.rot_y                  = build_ele.Angle_y.value
        self.rot_z                  = build_ele.Angle_z.value

        #------------------ assign the location parameter - local (reference for the local parts in the column)
        self.local_refpkt_x         = build_ele.Local_RefPkt_X.value    
        self.local_refpkt_y         = build_ele.Local_RefPkt_Y.value   
        self.local_refpkt_z         = build_ele.Local_RefPkt_Z.value

        #------------------ assign the location parameter - local (offset from the local reference of the local parts of the column)(Exzentrizität)
        self.offset_refpkt_x        = build_ele.Offset_RefPkt_X.value
        self.offset_refpkt_y        = build_ele.Offset_RefPkt_Y.value
        self.offset_refpkt_z        = build_ele.Offset_RefPkt_Z.value

        self.abs_refpkt_x               = self.local_refpkt_x + self.offset_refpkt_x
        self.abs_refpkt_y               = self.local_refpkt_y + self.offset_refpkt_y
        self.abs_refpkt_z               = self.local_refpkt_z + self.offset_refpkt_z

        # Material fields

        self.volume                         = build_ele.Volume.value
        self.surface                        = build_ele.Surface.value
        self.density                        = build_ele.Density.value
        build_ele.Weight.value              = self.density * self.volume

        self.viewgravitypoint               = build_ele.ViewGravityPoint.value
        self.symbolsize                     = build_ele.SymbolSize.value
        
        # Reinf fields

        self.concret_grade    = build_ele.GeneralReinfConcreteGrade.value
        self.steel_grade      = build_ele.GeneralReinfSteelGrade.value
        self.bending_roller   = build_ele.GeneralReinfBendingRoller.value

        # General Stirrup fields
        self.hook_angle_stir  = build_ele.HookAngleStir.value
        self.hook_length_stir = build_ele.HookLengthStir.value

        # ConcreteCover_Stirrup-Front-Back-Left-Right
        self.concrete_cover_front         = build_ele.ConcreteCoverFront.value
        self.concrete_cover_back          = build_ele.ConcreteCoverBack.value
        self.concrete_cover_left          = build_ele.ConcreteCoverLeft.value
        self.concrete_cover_right         = build_ele.ConcreteCoverRight.value
        
        # ConcreteCover_Stirrup-Top-Bottom
        self.concrete_cover_top           = build_ele.ConcreteCoverTop.value
        self.concrete_cover_bottom        = build_ele.ConcreteCoverBottom.value
        
        # Column-Bottom: Stirrup area 1
        self.length_stir_1          = build_ele.Length_Stir_1.value
        self.diameter_stir_1        = build_ele.Diameter_Stir_1.value
        self.distance_stir_1        = build_ele.Distance_Stir_1.value
        
        # Stirrup area II+III
        self.use_stirrup_areaIII    = build_ele.Use_Stirrup_AreaIII.value
        
        # Stirrup area III
        self.length_stir_3          = build_ele.Length_Stir_3.value
        self.diameter_stir_3        = build_ele.Diameter_Stir_3.value
        self.distance_stir_3        = build_ele.Distance_Stir_3.value
        
        # Stirrup area II
        build_ele.Length_Stir_2.value = self.height - self.length_stir_1  - self.length_stir_3 - self.concrete_cover_top - self.concrete_cover_bottom
        self.length_stir_2          = build_ele.Length_Stir_2.value
        self.diameter_stir_2        = build_ele.Diameter_Stir_2.value
        self.distance_stir_2        = build_ele.Distance_Stir_2.value
                
        ## - longbar
        # longbar areas
        self.use_longbar_area_piece = build_ele.Use_LongBar_Area_Piece.value
        
        for i in range (1,self.use_longbar_area_piece + 1):
            #Overlapping - top - bottom
            exec("self.overlapping_longbar_top" + str(int(i)) + " = build_ele.Overlapping_LongBar_Top" + str(int(i)) + ".value")
            exec("self.overlapping_longbar_bottom" + str(int(i)) + " = build_ele.Overlapping_LongBar_Bottom" + str(int(i)) + ".value")

            # Corner bars shape
            exec("self.longbar_shape_top_corner" + str(int(i)) + " = build_ele.ShapeTopCorner_" + str(int(i)) + ".value")
            #Cranking - top --> 0-straight / 1-cranked / 2-curved
            exec("self.cranked_length_corner" + str(int(i)) + " = build_ele.Cranked_LengthCorner_" + str(int(i)) + ".value")
            exec("self.cranked_width_corner" + str(int(i)) + " = build_ele.Cranked_WidthCorner_" + str(int(i)) + ".value")
            exec("self.cranked_length_top_corner" + str(int(i)) + " = build_ele.Cranked_Length_TopCorner_" + str(int(i)) + ".value")
            #welded - top
            exec("self.hook_angle_stir_t_corner" + str(int(i)) + " = build_ele.HookAngleStirTCorner_" + str(int(i)) + ".value")
            exec("self.hook_length_stir_t_corner" + str(int(i)) + " = build_ele.HookLengthStirTCorner_" + str(int(i)) + ".value")
            #shape - bottom --> 0-straight / 2-curved
            exec("self.longbar_shape_bottom_corner" + str(int(i)) + " = build_ele.ShapeBottomCorner_" + str(int(i)) + ".value")
            #welded - bottom
            exec("self.hook_angle_stir_b_corner" + str(int(i)) + " = build_ele.HookAngleStirBCorner_" + str(int(i)) + ".value")
            exec("self.hook_length_stir_b_corner" + str(int(i)) + " = build_ele.HookLengthStirBCorner_" + str(int(i)) + ".value")
        
        self.longbar_area_1          = build_ele.Longbar_Area_1.value

        self.longbar_area_3          = build_ele.Longbar_Area_3.value
        self.longbar_area_4          = build_ele.Longbar_Area_4.value
        self.longbar_area_5          = build_ele.Longbar_Area_5.value

        #define Longbar area 
        if self.use_longbar_area_piece == 1:
           build_ele.Longbar_Area_1.value = self.height
           self.longbar_area_1          = build_ele.Longbar_Area_1.value
        if self.use_longbar_area_piece == 2:  
           build_ele.Longbar_Area_2.value = self.height - self.longbar_area_1
        if self.use_longbar_area_piece == 3:  
           build_ele.Longbar_Area_2.value = self.height - self.longbar_area_1 - self.longbar_area_3
        if self.use_longbar_area_piece == 4:  
           build_ele.Longbar_Area_2.value = self.height - self.longbar_area_1 - self.longbar_area_3 - self.longbar_area_4
        if self.use_longbar_area_piece == 5:  
           build_ele.Longbar_Area_2.value = self.height - self.longbar_area_1 - self.longbar_area_3 - self.longbar_area_4 - self.longbar_area_5

        self.longbar_area_2         = build_ele.Longbar_Area_2.value
        
        #LongidutionalBar - corner bars
        self.diameter_longbar_corner    = build_ele.Diameter_LongBar_Corner.value

        #Longbars-L
        self.use_longbars_l           = build_ele.Use_Longbars_L.value

        if self.use_longbars_l:
            for i in range (1,self.use_longbar_area_piece + 1):
                exec("self.longbar_shape_top_on_length" + str(int(i)) + " = build_ele.ShapeTopOn_Length_" + str(int(i)) + ".value")
                #Cranking - top --> 0-straight / 1-cranked / 2-curved
                exec("self.cranked_length_on_length" + str(int(i)) + " = build_ele.Cranked_LengthOn_Length_" + str(int(i)) + ".value")
                exec("self.cranked_width_on_length" + str(int(i)) + " = build_ele.Cranked_WidthOn_Length_" + str(int(i)) + ".value")
                exec("self.cranked_length_top_on_length" + str(int(i)) + " = build_ele.Cranked_Length_TopOn_Length_" + str(int(i)) + ".value")
                #welded - top
                exec("self.hook_angle_stir_t_on_length" + str(int(i)) + " = build_ele.HookAngleStirTOn_Length_" + str(int(i)) + ".value")
                exec("self.hook_length_stir_t_on_length" + str(int(i)) + " = build_ele.HookLengthStirTOn_Length_" + str(int(i)) + ".value")
                #shape - bottom --> 0-straight / 2-curved
                exec("self.longbar_shape_bottom_on_length" + str(int(i)) + " = build_ele.ShapeBottomOn_Length_" + str(int(i)) + ".value")
                #welded - bottom
                exec("self.hook_angle_stir_b_on_length" + str(int(i)) + " = build_ele.HookAngleStirBOn_Length_" + str(int(i)) + ".value")
                exec("self.hook_length_stir_b_on_length" + str(int(i)) + " = build_ele.HookLengthStirBOn_Length_" + str(int(i)) + ".value")


        #LongidutionalBar
        self.count_longbar_l          = build_ele.CountLongBar_L.value + 2  
        self.diameter_longbar_l       = build_ele.Diameter_LongBar_L.value

        #Longbars_W
        self.use_longbars_w           = build_ele.Use_Longbars_W.value
        
        if self.use_longbars_w:
            for i in range (1,self.use_longbar_area_piece + 1):
                exec("self.longbar_shape_top_on_width" + str(int(i)) + " = build_ele.ShapeTopOn_Width_" + str(int(i)) + ".value")
                #Cranking - top --> 0-straight / 1-cranked / 2-curved
                exec("self.cranked_length_on_width" + str(int(i)) + " = build_ele.Cranked_LengthOn_Width_" + str(int(i)) + ".value")
                exec("self.cranked_width_on_width" + str(int(i)) + " = build_ele.Cranked_WidthOn_Width_" + str(int(i)) + ".value")
                exec("self.cranked_length_top_on_width" + str(int(i)) + " = build_ele.Cranked_Length_TopOn_Width_" + str(int(i)) + ".value")
                #welded - top
                exec("self.hook_angle_stir_t_on_width" + str(int(i)) + " = build_ele.HookAngleStirTOn_Width_" + str(int(i)) + ".value")
                exec("self.hook_length_stir_t_on_width" + str(int(i)) + " = build_ele.HookLengthStirTOn_Width_" + str(int(i)) + ".value")
                #shape - bottom --> 0-straight / 2-curved
                exec("self.longbar_shape_bottom_on_width" + str(int(i)) + " = build_ele.ShapeBottomOn_Width_" + str(int(i)) + ".value")
                #welded - bottom
                exec("self.hook_angle_stir_b_on_width" + str(int(i)) + " = build_ele.HookAngleStirBOn_Width_" + str(int(i)) + ".value")
                exec("self.hook_length_stir_b_on_width" + str(int(i)) + " = build_ele.HookLengthStirBOn_Width_" + str(int(i)) + ".value")

        #LongidutionalBar
        self.count_longbar_w          = build_ele.CountLongBar_W.value + 2  
        self.diameter_longbar_w       = build_ele.Diameter_LongBar_W.value

        #Hook-Stirrups
        self.use_hook_stirrup_l      = build_ele.Use_Hook_Stirrup_L.value
        self.use_hook_stirrup_w      = build_ele.Use_Hook_Stirrup_W.value

        self.offest_hook_stirrup_l      = build_ele.Offest_Hook_Stirrup_L.value
        self.dist_hook_stirrup_l        = build_ele.Dist_Hook_Stirrup_L.value
        self.diameter_hook_stirrup_l        = build_ele.Diameter_Hook_Stirrup_L.value
        self.use_l                      = build_ele.UseL.value
        self.hook_angle_stir_l_start    = build_ele.HookAngleStir_L_Start.value
        self.hook_angle_stir_l_end      = build_ele.HookAngleStir_L_End.value

        self.offest_hook_stirrup_w      = build_ele.Offest_Hook_Stirrup_W.value
        self.dist_hook_stirrup_w        = build_ele.Dist_Hook_Stirrup_W.value
        self.diameter_hook_stirrup_w        = build_ele.Diameter_Hook_Stirrup_W.value
        self.use_w                      = build_ele.UseW.value
        self.hook_angle_stir_w_start    = build_ele.HookAngleStir_W_Start.value
        self.hook_angle_stir_w_end      = build_ele.HookAngleStir_W_End.value

        #reinforcement_layer
        self.layer_long_corner      = build_ele.Layer_Long_Corner.value
        self.layer_long_lateral_l   = build_ele.Layer_Long_Lateral_L.value
        self.layer_long_lateral_w   = build_ele.Layer_Long_Lateral_W.value
        self.layer_stir             = build_ele.Layer_Stir.value

    def create(self):
        """
        Create the elements

        Args:

        Returns:
            tuple  with created elements and handles.
        """
        print('Creating ColumnBars')
        AllplanBaseElements.CloseElementPreview()

        self.model_ele_list.extend(self.create_geometry())
        
        self.handle_list.extend(self.create_handles())

        self.reinf_ele_list.extend(self.create_reinforcements())
        


        self.calculate_volume_and_surface(self.polyhed)
        
        self.transform_elements(self.model_ele_list)  
        self.transform_elements(self.reinf_ele_list)
        self.create_modeling()

        if self.IsPP:
            self.create_python_part()
        else:
            if self.hide_3d_body:
                self.model_ele_list = self.reinf_ele_list
            else:
                self.model_ele_list.extend(self.reinf_ele_list)
            
        return (self.model_ele_list, self.handle_list)
    
    def create_geometry(self):
        """
        Create geometry of Column
        
        Args:
        
        Returns:
            geometry
        """
        geometry = []

        #------------------ create the geometry - column in global-point [0,0,0]
        #Bottom-Polygon
        traverse1  = AllplanGeo.Polygon3D()
        traverse1 += AllplanGeo.Point3D(0, 0, 0)
        traverse1 += AllplanGeo.Point3D(self.length, 0, 0)
        traverse1 += AllplanGeo.Point3D(self.length, self.width, 0)
        traverse1 += AllplanGeo.Point3D(0, self.width, 0)
        traverse1 += AllplanGeo.Point3D(0, 0, 0)

        if not GeometryValidate.is_valid(traverse1):
            return False

        #Top-Polygon
        traverse2  = AllplanGeo.Polygon3D()
        traverse2 += AllplanGeo.Point3D(0, 0, self.height)
        traverse2 += AllplanGeo.Point3D(self.length , 0, self.height)
        traverse2 += AllplanGeo.Point3D(self.length , self.width , self.height)
        traverse2 += AllplanGeo.Point3D(0, self.width , self.height)
        traverse2 += AllplanGeo.Point3D(0, 0, self.height)

        if not GeometryValidate.is_valid(traverse2):
            return False

        #create the final polyhedron
        _err, polyhedron = AllplanGeo.CreatePolyhedron(traverse1, traverse2)
        self.polyhed = polyhedron
        geometry.append(AllplanBasisElements.ModelElement3D(self.com_prop, polyhedron))

        return geometry

    def calculate_volume_and_surface(self, polyhed):
        err, volume, surface, GravityPoint = AllplanGeo.CalcMass(polyhed)

        if err:
            self.build_ele.Volume.value = 0.0
            self.build_ele.Surface.value = 0.0
        else:
            self.build_ele.Volume.value = volume/28316846.592
            self.build_ele.Surface.value = surface/92903.04

    def create_modeling(self):
        """
        create the actual modeltype

        Args:         
        """ 
        # ----centre_of_gravity
        if self.viewgravitypoint == True:

            self.x_value_gp = self.y_value_gp = self.z_value_gp = 0.

            GravityPoint = AllplanGeo.Point3D()
            GravityPoint = PP_Interpret_Util.gravity_point(self.polyhed)
            self.build_ele.X_Value_GP.value = GravityPoint.X  
            self.build_ele.Y_Value_GP.value = GravityPoint.Y
            self.build_ele.Z_Value_GP.value = GravityPoint.Z 

            gravity_coord_ele_list = PP_Interpret_Util.symbol_3D_Line(self, GravityPoint)
        #surf_prop = AllplanBasisElements.TextureDefinition(np.float32(self.surface)) 
        elem_fill = AllplanBasisElements.ModelElement3D(self.com_prop, self.polyhed)

        if self.viewgravitypoint == True:
            self.views = [View2D3D ([elem_fill, gravity_coord_ele_list[0], gravity_coord_ele_list[1], gravity_coord_ele_list[2]])]
        else:
            self.views = [View2D3D ([elem_fill])]

    def create_reinforcements(self):
        """
        Create the reinforcements
        
        Args:
        
        Returns:
            reinforcement list
        """
        reinforcement = []

        reinforcement.extend(self.create_stirrups())
        reinforcement.extend(self.create_long_rebars())

        return reinforcement

    def create_stirrups(self):
        """
        Create the stirrups
        
        Args:
        
        Returns:
            stirrups list
        """
        stirrups = []
      
        concrete_cover_props = ConcreteCoverProperties(self.concrete_cover_left, self.concrete_cover_right, self.concrete_cover_back, self.concrete_cover_front)

        shapes = []

        shape_props = ReinforcementShapeProperties.rebar(self.diameter_stir_1, self.bending_roller, self.steel_grade, -1, AllplanReinf.BendingShapeType.ColumnStirrup)
        
        if abs(self.hook_angle_stir) != 180:
            shape = GeneralShapeBuilder.create_stirrup_with_user_hooks(self.length, self.width,
                                                    RotationAngles(0,0,0),
                                                    shape_props,
                                                    concrete_cover_props,
                                                    AllplanReinf.StirrupType.Normal,
                                                    self.hook_length_stir,
                                                    self.hook_angle_stir,
                                                    self.hook_length_stir,
                                                    self.hook_angle_stir)
        else:
            shape = GeneralShapeBuilder.create_stirrup_with_user_hooks(self.length, self.width,
                                                    RotationAngles(0,0,0),
                                                    shape_props,
                                                    concrete_cover_props,
                                                    AllplanReinf.StirrupType.Normal,
                                                    self.hook_length_stir,
                                                    -self.hook_angle_stir,
                                                    self.hook_length_stir,
                                                    self.hook_angle_stir)
        
        
        shape.Move(AllplanGeo.Vector3D(self.length/2, self.width/2, 0))
        shapes.append(shape)

        shape_props = ReinforcementShapeProperties.rebar(self.diameter_stir_2, self.bending_roller, self.steel_grade, -1, AllplanReinf.BendingShapeType.ColumnStirrup)

        if abs(self.hook_angle_stir) != 180:
            shape = GeneralShapeBuilder.create_stirrup_with_user_hooks(self.length, self.width,
                                                    RotationAngles(0,0,0),
                                                    shape_props,
                                                    concrete_cover_props,
                                                    AllplanReinf.StirrupType.Normal,
                                                    self.hook_length_stir,
                                                    self.hook_angle_stir,
                                                    self.hook_length_stir,
                                                    self.hook_angle_stir)
        else:
            shape = GeneralShapeBuilder.create_stirrup_with_user_hooks(self.length, self.width,
                                                    RotationAngles(0,0,0),
                                                    shape_props,
                                                    concrete_cover_props,
                                                    AllplanReinf.StirrupType.Normal,
                                                    self.hook_length_stir,
                                                    -self.hook_angle_stir,
                                                    self.hook_length_stir,
                                                    self.hook_angle_stir)

        shape.Move(AllplanGeo.Vector3D(self.length/2, self.width/2, 0))

        shapes.append(shape)

        shape_props = ReinforcementShapeProperties.rebar(self.diameter_stir_3, self.bending_roller, self.steel_grade, -1,AllplanReinf.BendingShapeType.ColumnStirrup)
        ReinforcementShapeProperties

        if abs(self.hook_angle_stir) != 180:
            shape = GeneralShapeBuilder.create_stirrup_with_user_hooks(self.length, self.width,
                                                    RotationAngles(0,0,0),
                                                    shape_props,
                                                    concrete_cover_props,
                                                    AllplanReinf.StirrupType.Normal,
                                                    self.hook_length_stir,
                                                    self.hook_angle_stir,
                                                    self.hook_length_stir,
                                                    self.hook_angle_stir)
        else:
            shape = GeneralShapeBuilder.create_stirrup_with_user_hooks(self.length, self.width,
                                                    RotationAngles(0,0,0),
                                                    shape_props,
                                                    concrete_cover_props,
                                                    AllplanReinf.StirrupType.Normal,
                                                    self.hook_length_stir,
                                                    -self.hook_angle_stir,
                                                    self.hook_length_stir,
                                                    self.hook_angle_stir)

        shape.Move(AllplanGeo.Vector3D(self.length/2, self.width/2, 0))

        shapes.append(shape)

        if self.use_stirrup_areaIII == True:
            value_list = [(self.length_stir_1, self.distance_stir_1, self.diameter_stir_1),
                          (0, self.distance_stir_2, self.diameter_stir_2),
                          (self.length_stir_3, self.distance_stir_3, self.diameter_stir_3)
                         ]

            place_points = LinearBarBuilder.calculate_length_of_regions(value_list,
                                                                        AllplanGeo.Point3D(-self.length/2, -self.width/2, 0),
                                                                        AllplanGeo.Point3D(-self.length/2, -self.width/2, self.height),
                                                                        self.concrete_cover_bottom,
                                                                        self.concrete_cover_top)

            for i in range(len(shapes)):
                if shapes[i].IsValid():
                    stirrups.append(
                        LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(1, shapes[i],
                                                                                     place_points[i][0],
                                                                                     place_points[i][1],
                                                                                     0, 0,
                                                                                     value_list[i][1]))

                    create_com_prop_layer_reinf(stirrups, self.layer_stir)


        else:
            stirrups.append(
                            LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(1, shapes[0],
                                                                                AllplanGeo.Point3D(-self.length/2, -self.width/2, 0),
                                                                                AllplanGeo.Point3D(-self.length/2, -self.width/2, self.height),
                                                                                self.concrete_cover_bottom,
                                                                                self.concrete_cover_top, 
                                                                                self.distance_stir_1))
            create_com_prop_layer_reinf(stirrups, self.layer_stir)

        #----------------- set the longbar placement shape with the real world coordinates
        self.set_global_shape()

        return stirrups

    def set_global_shape(self):
        concrete_cover_props = ConcreteCoverProperties(self.concrete_cover_left, self.concrete_cover_right, self.concrete_cover_back, self.concrete_cover_front)
        if self.use_stirrup_areaIII:
            shape_props = ReinforcementShapeProperties.rebar(
                            max(self.diameter_stir_1, self.diameter_stir_2, self.diameter_stir_3),
                            self.bending_roller, 
                            self.steel_grade, 
                            -1, 
                            AllplanReinf.BendingShapeType.ColumnStirrup)
        else:
            shape_props = ReinforcementShapeProperties.rebar(self.diameter_stir_1, self.bending_roller, self.steel_grade, -1,
                            AllplanReinf.BendingShapeType.ColumnStirrup)

        shape = GeneralShapeBuilder.create_stirrup(self.length, self.width,
                                                    RotationAngles(0,0,0),
                                                    shape_props,
                                                    concrete_cover_props,
                                                    AllplanReinf.StirrupType.Normal)
        shape.Move(AllplanGeo.Vector3D(self.length/2, self.width/2, 0))

        global_shape = AllplanReinf.BendingShape(shape)
        global_shape.Move(AllplanGeo.Vector3D(-self.length/2, -self.width/2, 0))
        self.placement_util = BarShapePlacementUtil()
        self.placement_util.add_shape(0, global_shape)

    def create_long_rebars(self):
        """
        Create the longitudinal rebars
        
        Args:
        
        Returns:
            longitudinal rebars list
        """
        long_rebars = []

        #global values
        concrete_cover_props = ConcreteCoverProperties.all(0)

        #calculate the first corner-bar
        #corner bars(nr.in shape: 2,3,4,5)
        ref_pnt = AllplanGeo.Point3D()

        #Values for bars
        offset_bl1 = 0
        placement_shape_props = ReinforcementShapeProperties.rebar(self.diameter_longbar_corner, self.bending_roller, self.steel_grade, -1,
                                                                    AllplanReinf.BendingShapeType.LongitudinalBar)

        # longbar areas
        for idx_lb in range (1, self.use_longbar_area_piece + 1):

            #concrete cover: bottom-top-middle not
            concrete_cover_props = ConcreteCoverProperties.left_right(0., 0.)
            if idx_lb == 1:
                concrete_cover_props = ConcreteCoverProperties.left_right(self.concrete_cover_bottom, 0.)
            if idx_lb == self.use_longbar_area_piece:
                concrete_cover_props = ConcreteCoverProperties.left_right(0., self.concrete_cover_top)
            if self.use_longbar_area_piece == 1:
                concrete_cover_props = ConcreteCoverProperties.left_right(self.concrete_cover_bottom, self.concrete_cover_top)

           # corner_bars
            range_start = 2
            range_end = 6
            for i_corner in range(range_start,range_end):
                ref_pnt = self.placement_util.get_placement_in_corner(0, i_corner-1, self.diameter_longbar_corner,RotationAngles(0, 0, 0))

                # alle Kombinationen hier möglich
                if i_corner == 2:
                    cranked_angle = - 135.
                if i_corner == 3:
                    cranked_angle = 135.
                if i_corner == 4:
                    cranked_angle =  45.
                if i_corner == 5:
                    cranked_angle = -45.
                model_angles = RotationAngles(0, -90, - cranked_angle)
                placement_shape = ColumnBuilder.create_longitudinal_shape_with_user_hooks_anchorage_cranced(
                                                eval("self.longbar_shape_top_corner" + str(int(idx_lb))),
                                                eval("self.longbar_shape_bottom_corner" + str(int(idx_lb))),
                                                eval("self.longbar_area_" + str(int(idx_lb))),
                                                AllplanGeo.Point3D(ref_pnt.X, ref_pnt.Y, offset_bl1),
                                                model_angles,
                                                placement_shape_props,
                                                concrete_cover_props,
                                                eval("self.cranked_length_corner" + str(int(idx_lb))),
                                                eval("self.cranked_width_corner" + str(int(idx_lb))),
                                                eval("self.cranked_length_top_corner" + str(int(idx_lb))),
                                                eval("self.hook_length_stir_b_corner" + str(int(idx_lb))),
                                                eval("self.hook_length_stir_t_corner" + str(int(idx_lb))),
                                                eval("self.hook_angle_stir_b_corner" + str(int(idx_lb))),
                                                eval("self.hook_angle_stir_t_corner" + str(int(idx_lb))),
                                                -1,-1,
                                                eval("self.overlapping_longbar_bottom" + str(int(idx_lb))),
                                                eval("self.overlapping_longbar_top" + str(int(idx_lb)))
                                                )            

                #corner bar
                placement = AllplanReinf.BarPlacement(1, 1, 
                                                      AllplanGeo.Vector3D(), 
                                                      ref_pnt,
                                                      ref_pnt, 
                                                      placement_shape)

                long_rebars.append(placement)
                create_com_prop_layer_reinf(long_rebars, self.layer_long_corner)

            # Longbars_L
            if self.use_longbars_l:
                # save placement_line for S-hooks/hook_stirrups
                self.shape_cover_line3d_l = AllplanGeo.Line3DList()

                # global values
                concrete_cover_props = ConcreteCoverProperties.all(0)
                # concrete cover: bottom-top-middle not
                concrete_cover_props = ConcreteCoverProperties.left_right(0., 0.)
                if idx_lb == 1:
                    concrete_cover_props = ConcreteCoverProperties.left_right(self.concrete_cover_bottom, 0.)
                if idx_lb == self.use_longbar_area_piece:
                    concrete_cover_props = ConcreteCoverProperties.left_right(0., self.concrete_cover_top)
                if self.use_longbar_area_piece == 1:
                    concrete_cover_props = ConcreteCoverProperties.left_right(self.concrete_cover_bottom, self.concrete_cover_top)

                # global values
                shape_props = ReinforcementShapeProperties.rebar(self.diameter_longbar_l, self.bending_roller, self.steel_grade, -1,
                                                                 AllplanReinf.BendingShapeType.LongitudinalBar)

                # corner_bars     
                range_start = 3
                range_end = 6
                range_step = 2   
                # vertical bars between the corner bars
                for iside in range(range_start,range_end,range_step): 
              
                    if iside == 3:
                        cranked_angle = 180.
                    if iside == 5:
                        cranked_angle = 0.

                    model_angles = RotationAngles(0, -90., - cranked_angle)

                    shape = ColumnBuilder.create_longitudinal_shape_with_user_hooks_anchorage_cranced(
                                                    eval("self.longbar_shape_top_on_length" + str(int(idx_lb))),
                                                    eval("self.longbar_shape_bottom_on_length" + str(int(idx_lb))),
                                                    eval("self.longbar_area_" + str(int(idx_lb))),
                                                    AllplanGeo.Point3D(),
                                                    model_angles,
                                                    shape_props,
                                                    concrete_cover_props,
                                                    eval("self.cranked_length_on_length" + str(int(idx_lb))),
                                                    eval("self.cranked_width_on_length" + str(int(idx_lb))),
                                                    eval("self.cranked_length_top_on_length" + str(int(idx_lb))),
                                                    eval("self.hook_length_stir_b_on_length" + str(int(idx_lb))),
                                                    eval("self.hook_length_stir_t_on_length" + str(int(idx_lb))),
                                                    eval("self.hook_angle_stir_b_on_length" + str(int(idx_lb))),
                                                    eval("self.hook_angle_stir_t_on_length" + str(int(idx_lb))),
                                                    -1,-1,
                                                    eval("self.overlapping_longbar_bottom" + str(int(idx_lb))),
                                                    eval("self.overlapping_longbar_top" + str(int(idx_lb)))
                                                    )

                    shape_cover_line, _, _ = \
                        self.placement_util.get_placement_at_shape_side(0, iside-1, 0.1, True, self.diameter_longbar_l,
                                                                        RotationAngles(0, 0, 0))

                    shape_cover_line3d = AllplanGeo.Line3D(shape_cover_line)

                    del placement
                    placement = LinearBarBuilder.create_linear_bar_placement_from_to_by_count(1, shape,
                                                                                              shape_cover_line3d.StartPoint,
                                                                                              shape_cover_line3d.EndPoint,
                                                                                              0., 0.,
                                                                                              self.count_longbar_l,True, 1, 1)

                    long_rebars.append(placement) 

                    create_com_prop_layer_reinf(long_rebars, self.layer_long_lateral_l)

                    #save placement_line for hook_stirrups
                    self.shape_cover_line3d_l.append(shape_cover_line3d)

                # Hook-stirrups
                if self.use_longbars_l and self.use_hook_stirrup_l:

                    concrete_cover_props = ConcreteCoverProperties(self.concrete_cover_front,self.concrete_cover_back,self.concrete_cover_left, self.concrete_cover_right)

                    shape_props = ReinforcementShapeProperties.rebar(self.diameter_hook_stirrup_l, self.bending_roller, self.steel_grade,
                                                                     -1, AllplanReinf.BendingShapeType.SHook)

                    #y-direction
                    model_angles = RotationAngles(0, 0., 90.)

                    start_pnt = AllplanGeo.Line3D()
                    start_pnt = self.shape_cover_line3d_l[0]
                    start_pnt.StartPoint = self.shape_cover_line3d_l[0].GetStartPoint()
                    start_pnt.EndPoint = self.shape_cover_line3d_l[0].GetEndPoint()

                    dist_vec = AllplanGeo.Vector3D(AllplanGeo.Point3D(start_pnt.StartPoint), AllplanGeo.Point3D(start_pnt.EndPoint))
                    place_length = dist_vec.GetLength() - self.diameter_longbar_w 

                    bar_distance = place_length if self.count_longbar_l == 1 else place_length / (self.count_longbar_l - 2 + 1)

                    dist_vec.Normalize(-(bar_distance))

                    # offset_hook_stir --> depends on bending_roller + diameter
                    offset_hook_stir = self.set_offset_stirrup(self.diameter_stir_1, 1)

                    dist_vec1 = AllplanGeo.Vector3D(AllplanGeo.Point3D(start_pnt.StartPoint), AllplanGeo.Point3D(start_pnt.EndPoint))
                    dist_vec1.Normalize(-(bar_distance + offset_hook_stir))

                    for icount_x in range (self.count_longbar_l - 2 ):
                        shape = GeneralShapeBuilder.create_hook_stirrup(self.width, 
                                                                        model_angles,
                                                                        shape_props,
                                                                        concrete_cover_props,
                                                                        0.,
                                                                        self.hook_angle_stir_l_start[icount_x], self.hook_angle_stir_l_end[icount_x])

                        if icount_x == 0:
                            shape.Move(AllplanGeo.Vector3D(dist_vec1))
                        else:
                            shape.Move(AllplanGeo.Vector3D(dist_vec1))
                            for imove in range (icount_x):
                                shape.Move(AllplanGeo.Vector3D(dist_vec))

                        if self.use_l[icount_x]:
                            long_rebars.append(
                                    LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(1, shape,
                                                                                                 AllplanGeo.Point3D(0, 0, self.offest_hook_stirrup_l),
                                                                                                 AllplanGeo.Point3D(0, 0, self.height ),
                                                                                                 self.concrete_cover_bottom,
                                                                                                 self.concrete_cover_top, 
                                                                                                 self.dist_hook_stirrup_l))

                            create_com_prop_layer_reinf(long_rebars, self.layer_stir)

            # Longbars_W
            if self.use_longbars_w:
                #save placement_line for S-hooks/hook_stirrups
                self.shape_cover_line3d_w = AllplanGeo.Line3DList()

                #global values
                concrete_cover_props = ConcreteCoverProperties.all(0)
                #concrete cover: bottom-top-middle not
                concrete_cover_props = ConcreteCoverProperties.left_right(0., 0.)
                if idx_lb == 1:
                    concrete_cover_props = ConcreteCoverProperties.left_right(self.concrete_cover_bottom, 0.)
                if idx_lb == self.use_longbar_area_piece:
                    concrete_cover_props = ConcreteCoverProperties.left_right(0., self.concrete_cover_top)
                if self.use_longbar_area_piece == 1:
                    concrete_cover_props = ConcreteCoverProperties.left_right(self.concrete_cover_bottom, self.concrete_cover_top)
   
                #global values
                shape_props = ReinforcementShapeProperties.rebar(self.diameter_longbar_w, self.bending_roller, self.steel_grade, -1,
                                                                 AllplanReinf.BendingShapeType.LongitudinalBar)

                # corner_bars 
                range_start = 4
                range_end = 7
                range_step = 2
                    # vertical bars between the corner bars
                for iside in range(range_start,range_end,range_step):

                    if iside == 4:
                        cranked_angle = 90. 
                    if iside == 6:
                        cranked_angle = 270.

                    model_angles = RotationAngles(0, -90., - cranked_angle)

                    shape = ColumnBuilder.create_longitudinal_shape_with_user_hooks_anchorage_cranced(
                                                    eval("self.longbar_shape_top_on_width" + str(int(idx_lb))),
                                                    eval("self.longbar_shape_bottom_on_width" + str(int(idx_lb))),
                                                    eval("self.longbar_area_" + str(int(idx_lb))),
                                                    AllplanGeo.Point3D(),
                                                    model_angles,
                                                    shape_props,
                                                    concrete_cover_props,
                                                    eval("self.cranked_length_on_width" + str(int(idx_lb))),
                                                    eval("self.cranked_width_on_width" + str(int(idx_lb))),
                                                    eval("self.cranked_length_top_on_width" + str(int(idx_lb))),
                                                    eval("self.hook_length_stir_b_on_width" + str(int(idx_lb))),
                                                    eval("self.hook_length_stir_t_on_width" + str(int(idx_lb))),
                                                    eval("self.hook_angle_stir_b_on_width" + str(int(idx_lb))),
                                                    eval("self.hook_angle_stir_t_on_width" + str(int(idx_lb))),
                                                    -1,-1,
                                                    eval("self.overlapping_longbar_bottom" + str(int(idx_lb))),
                                                    eval("self.overlapping_longbar_top" + str(int(idx_lb)))
                                                    ) 
                                        
                    shape_cover_line, _, _ = \
                        self.placement_util.get_placement_at_shape_side(0, iside-1, 0.1, True, self.diameter_longbar_w,
                                                                        RotationAngles(0, 0, 0))
                    shape_cover_line3d = AllplanGeo.Line3D(shape_cover_line)

                    del placement
                    placement = LinearBarBuilder.create_linear_bar_placement_from_to_by_count(1, shape,
                                                                                              shape_cover_line3d.StartPoint,
                                                                                              shape_cover_line3d.EndPoint,
                                                                                              0., 0.,
                                                                                              self.count_longbar_w,True, 1 , 1)

                    long_rebars.append(placement) 

                    create_com_prop_layer_reinf(long_rebars, self.layer_long_lateral_w)

                    #save placement_line for hook_stirrups
                    self.shape_cover_line3d_w.append(shape_cover_line3d)

                # Hook-stirrups
                if self.use_longbars_w and self.use_hook_stirrup_w:

                    concrete_cover_props = ConcreteCoverProperties(self.concrete_cover_left, self.concrete_cover_right, self.concrete_cover_back, self.concrete_cover_front)

                    shape_props = ReinforcementShapeProperties.rebar(self.diameter_hook_stirrup_w, self.bending_roller, self.steel_grade,
                                                                     -1, AllplanReinf.BendingShapeType.SHook)

                    #x-direction
                    model_angles = RotationAngles(0, 0, 0)

                    start_pnt = AllplanGeo.Line3D()
                    start_pnt = self.shape_cover_line3d_w[0]
                    start_pnt.StartPoint = self.shape_cover_line3d_w[0].GetStartPoint()
                    start_pnt.EndPoint = self.shape_cover_line3d_w[0].GetEndPoint()

                    dist_vec = AllplanGeo.Vector3D(AllplanGeo.Point3D(start_pnt.StartPoint), AllplanGeo.Point3D(start_pnt.EndPoint))
                    place_length = dist_vec.GetLength() - self.diameter_longbar_w 

                    bar_distance = place_length if self.count_longbar_w == 1 else place_length / (self.count_longbar_w - 2 + 1)

                    dist_vec.Normalize(-(bar_distance))

                    # offset_hook_stir --> depends on bending_roller + diameter
                    offset_hook_stir = self.set_offset_stirrup(self.diameter_stir_1 ,-1) 

                    dist_vec1 = AllplanGeo.Vector3D(AllplanGeo.Point3D(start_pnt.StartPoint), AllplanGeo.Point3D(start_pnt.EndPoint))
                    dist_vec1.Normalize(-(bar_distance + offset_hook_stir))

                    for icount_x in range (self.count_longbar_w - 2 ):
                        shape = GeneralShapeBuilder.create_hook_stirrup(self.length, 
                                                                        model_angles,
                                                                        shape_props,
                                                                        concrete_cover_props,
                                                                        0.,
                                                                        self.hook_angle_stir_w_start[icount_x], self.hook_angle_stir_w_end[icount_x]
                                                                        )
                
                        if icount_x == 0:
                            shape.Move(AllplanGeo.Vector3D(dist_vec1))
                        else:
                            shape.Move(AllplanGeo.Vector3D(dist_vec1))
                            for imove in range (icount_x):
                                shape.Move(AllplanGeo.Vector3D(dist_vec))

                        if self.use_w[icount_x]:
                            long_rebars.append(
                                    LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(1, shape,
                                                                                                 AllplanGeo.Point3D(0,0,self.offest_hook_stirrup_w),
                                                                                                 AllplanGeo.Point3D(0,0, self.height ),
                                                                                                 self.concrete_cover_bottom,
                                                                                                 self.concrete_cover_top, 
                                                                                                 self.dist_hook_stirrup_w))

                        create_com_prop_layer_reinf(long_rebars, self.layer_stir)

        return long_rebars

    def set_offset_stirrup(self, diameter, swich = 1):
        #depends on  bending_roller + diameter
        # offset_hook_stir --> depends on bending_roller + diameter
        if diameter < 20:
            offset_hook_stir = + (diameter  + self.concrete_cover_left) + (diameter * 4. / 2. + diameter / 2.) * swich
        elif diameter >= 20:
            offset_hook_stir = + (diameter  + self.concrete_cover_left) + (diameter * 7. / 2. + diameter / 2.) * swich

        return offset_hook_stir

    def create_handles(self):
        """
        Handles creation method
        
        Args:
        
        Returns:
            Handles list
        """
        handle_list = []
        polyhedron = self.model_ele_list[0].GetGeometryObject()
        #------------------ Create the handles
        
        #column-top
        handlepoint = AllplanGeo.Point3D(polyhedron[2])  
        handlepoint.X = 0.

        handlerefpoint = AllplanGeo.Point3D(polyhedron[3])  
        handlerefpoint.X = 0.

        handle_z = HandleProperties("Handle_z",
                                          handlepoint,
                                          handlerefpoint,
                                          [("ColumnHeight", HandleDirection.z_dir),], 
                                          HandleDirection.z_dir, True, 1.0)

        #transform the handle
        handlemat3D = AllplanGeo.Matrix3D()
        handlemat3D.Translate(AllplanGeo.Vector3D(self.abs_refpkt_x ,self.abs_refpkt_y  ,self.abs_refpkt_z ))
        HandleProperties.transform(handle_z , handlemat3D)

        handle_list.append(handle_z)
               
        #handle in x-direction
        #fixpointposition
        if self.refpoint == 1:      #top-left                                                         
            ref_point_handel_x = self.length - self.ref_pnt_x
            ref_point_handel_y = self.width - self.ref_pnt_y
            ref_point_handel_x_dir = ref_point_handel_x  - self.length
            ref_point_handel_dir = - 1
            fact_handle = 1.0 

        elif self.refpoint == 2:    #top-center                                              
            ref_point_handel_x = self.length - self.ref_pnt_x
            ref_point_handel_y = self.width - self.ref_pnt_y
            ref_point_handel_x_dir = ref_point_handel_x - self.ref_pnt_x
            ref_point_handel_dir = 1
            fact_handle = 2.0 

        elif self.refpoint == 3:    #top-right                                               
            ref_point_handel_x = - self.ref_pnt_x
            ref_point_handel_y = self.width - self.ref_pnt_y
            ref_point_handel_x_dir = ref_point_handel_x +  self.length
            ref_point_handel_dir = - 1
            fact_handle = 1.0 

        elif self.refpoint == 4:    #center-left                                           
            ref_point_handel_x =  self.length - self.ref_pnt_x
            ref_point_handel_y =  - self.ref_pnt_y
            ref_point_handel_x_dir = ref_point_handel_x  - self.length
            ref_point_handel_dir = - 1
            fact_handle = 1.0

        elif self.refpoint == 5:    #center-center  
            ref_point_handel_x =  self.length - self.ref_pnt_x
            ref_point_handel_y =  - self.ref_pnt_y                                                   
            ref_point_handel_x_dir = ref_point_handel_x - self.ref_pnt_x
            ref_point_handel_dir = 1
            fact_handle = 2.0

        elif self.refpoint == 6:    #center-right                                            
            ref_point_handel_x =  - self.ref_pnt_x
            ref_point_handel_y = - self.ref_pnt_y
            ref_point_handel_x_dir = ref_point_handel_x +  self.length
            ref_point_handel_dir = - 1
            fact_handle = 1.0

        elif self.refpoint == 7:    #bottom-left                                           
            ref_point_handel_x =  + self.length - self.ref_pnt_x
            ref_point_handel_y =  - self.ref_pnt_y
            ref_point_handel_x_dir = ref_point_handel_x  - self.length
            ref_point_handel_dir = - 1
            fact_handle = 1.0

        elif self.refpoint == 8:    #bottom-center                                          
            ref_point_handel_x =  + self.length - self.ref_pnt_x
            ref_point_handel_y =  - self.ref_pnt_y
            ref_point_handel_x_dir = ref_point_handel_x - self.ref_pnt_x
            ref_point_handel_dir = 1
            fact_handle = 2.0

        elif self.refpoint == 9:    #bottom-right                                           
            ref_point_handel_x =  - self.ref_pnt_x
            ref_point_handel_y =  - self.ref_pnt_y
            ref_point_handel_x_dir = ref_point_handel_x +  self.length
            ref_point_handel_dir = - 1
            fact_handle = 1.0

        else:                       #default:center-center
            ref_point_handel_x =  + self.length - self.ref_pnt_x
            ref_point_handel_y =  - self.ref_pnt_y
            ref_point_handel_x_dir = ref_point_handel_x - self.ref_pnt_x
            ref_point_handel_dir = 1
            fact_handle = 2.0

        ref_point_handel_z = self.ref_pnt_assembling_z - self.ref_pnt_z

        # handle: x-direction:length              
        handle_column_len      =   HandleProperties("Handle_len",
                                                   AllplanGeo.Point3D(ref_point_handel_x, ref_point_handel_y, ref_point_handel_z),                                           
                                                   AllplanGeo.Point3D(ref_point_handel_x_dir * ref_point_handel_dir , ref_point_handel_y, ref_point_handel_z),                                                                               
                                                   [("ColumnDepth", HandleDirection.point_dir)], 
                                                   HandleDirection.point_dir, True, fact_handle)

        #transform the handle
        handlemat3D = AllplanGeo.Matrix3D()

        #rotaton
        rot_angles = RotationAngles(self.rot_x,self.rot_y,self.rot_z)
        handle_column_len.transform(rot_angles.get_rotation_matrix())
        
        #translation
        handlemat3D.Translate(AllplanGeo.Vector3D(self.abs_refpkt_x ,self.abs_refpkt_y  ,self.abs_refpkt_z ))
        HandleProperties.transform(handle_column_len , handlemat3D)

        handle_list.append(handle_column_len)

        

        #handle in y-direction
        #fixpointposition
        if self.refpoint == 1:      #top-left                                                         
            ref_point_handel_x = - self.ref_pnt_x
            ref_point_handel_y =  - self.ref_pnt_y
            ref_point_handel_y_dir = ref_point_handel_y + self.width
            ref_point_handel_dir = - 1
            fact_handle = 1.0 

        elif self.refpoint == 2:    #top-center                                              
            ref_point_handel_x = - self.ref_pnt_x
            ref_point_handel_y =  - self.ref_pnt_y
            ref_point_handel_y_dir = ref_point_handel_y + self.width
            ref_point_handel_dir = - 1
            fact_handle = 1.0 

        elif self.refpoint == 3:    #top-right                                               
            ref_point_handel_x = - self.ref_pnt_x + self.length
            ref_point_handel_y =  - self.ref_pnt_y
            ref_point_handel_y_dir = ref_point_handel_y +  self.width
            ref_point_handel_dir = - 1
            fact_handle = 1.0 

        elif self.refpoint == 4:    #center-left                                           
            ref_point_handel_x = - self.ref_pnt_x
            ref_point_handel_y =   self.ref_pnt_y                                                   
            ref_point_handel_y_dir = self.ref_pnt_y  - self.width / 2
            ref_point_handel_dir = 1
            fact_handle = 2.0

        elif self.refpoint == 5:    #center-center  
            ref_point_handel_x = - self.ref_pnt_x
            ref_point_handel_y =   self.ref_pnt_y                                                   
            ref_point_handel_y_dir = self.ref_pnt_y  - self.width / 2
            ref_point_handel_dir = 1
            fact_handle = 2.0

        elif self.refpoint == 6:    #center-right                                            
            ref_point_handel_x = - self.ref_pnt_x + self.length
            ref_point_handel_y =   self.ref_pnt_y                                                   
            ref_point_handel_y_dir = self.ref_pnt_y  - self.width / 2
            ref_point_handel_dir = 1
            fact_handle = 2.0

        elif self.refpoint == 7:    #bottom-left                                           
            ref_point_handel_x = - self.ref_pnt_x
            ref_point_handel_y =  self.width  - self.ref_pnt_y                                                   
            ref_point_handel_y_dir = self.ref_pnt_y
            ref_point_handel_dir = 1
            fact_handle = 1.0

        elif self.refpoint == 8:    #bottom-center                                          
            ref_point_handel_x = - self.ref_pnt_x
            ref_point_handel_y =  self.width  - self.ref_pnt_y                                                   
            ref_point_handel_y_dir = self.ref_pnt_y
            ref_point_handel_dir = 1
            fact_handle = 1.0

        elif self.refpoint == 9:    #bottom-right                                           
            ref_point_handel_x = - self.ref_pnt_x + self.length
            ref_point_handel_y =  self.width  - self.ref_pnt_y                                                    
            ref_point_handel_y_dir = self.ref_pnt_y
            ref_point_handel_dir = 1
            fact_handle = 1.0

        else:                       #default:center-center
            ref_point_handel_x = - self.ref_pnt_x
            ref_point_handel_y =   self.ref_pnt_y                                                   
            ref_point_handel_y_dir = self.ref_pnt_y  - self.width / 2
            ref_point_handel_dir = 1
            fact_handle = 2.0

        ref_point_handel_z = self.ref_pnt_assembling_z - self.ref_pnt_z


        # handle: y-direction:with              
        handle_beam_with_l      =   HandleProperties("Handle_with_l",
                                                     AllplanGeo.Point3D(ref_point_handel_x, ref_point_handel_y, ref_point_handel_z),                                           
                                                     AllplanGeo.Point3D(ref_point_handel_x, ref_point_handel_y_dir * ref_point_handel_dir, ref_point_handel_z),                                                                               
                                                     [("ColumnWidth", HandleDirection.point_dir)], 
                                                     HandleDirection.point_dir, True, fact_handle)


        #transform the handle
        handlemat3D = AllplanGeo.Matrix3D()

        #rotaton
        rot_angles = RotationAngles(self.rot_x,self.rot_y,self.rot_z)
        handle_beam_with_l.transform(rot_angles.get_rotation_matrix())

        #translation
        handlemat3D.Translate(AllplanGeo.Vector3D(self.abs_refpkt_x ,self.abs_refpkt_y  ,self.abs_refpkt_z ))
        HandleProperties.transform(handle_beam_with_l , handlemat3D)

        handle_list.append(handle_beam_with_l)



        #handle in z-direction
        #fixpointposition                                               
        ref_point_handel_x = 0
        ref_point_handel_y = 0
        ref_point_handel_z = self.ref_pnt_assembling_z - self.ref_pnt_z + self.height                                                    
        ref_point_handel_z_dir = ref_point_handel_z - self.height 

        # handle. z-direction:height              
        handle_col_z  =  HandleProperties("Handle_z",
                                          AllplanGeo.Point3D(ref_point_handel_x, ref_point_handel_y, ref_point_handel_z),                                           
                                          AllplanGeo.Point3D(ref_point_handel_x, ref_point_handel_y, ref_point_handel_z_dir),                                                                               
                                          [("ColumnHeight", HandleDirection.point_dir)], 
                                          HandleDirection.point_dir, True, 1.0)

        #transform the handle
        handlemat3D = AllplanGeo.Matrix3D()

        #rotaton
        rot_angles = RotationAngles(self.rot_x,self.rot_y,self.rot_z)
        handle_col_z.transform(rot_angles.get_rotation_matrix())

        #translation
        handlemat3D.Translate(AllplanGeo.Vector3D(self.abs_refpkt_x ,self.abs_refpkt_y  ,self.abs_refpkt_z ))
        HandleProperties.transform(handle_col_z , handlemat3D)

        handle_list.append(handle_col_z)


        #handle in rotaton: gamma
        #fixpointposition
        if self.refpoint == 1:      #top-left                                                         
            ref_point_handel_x = self.length
            ref_point_handel_y = - self.width / 2
            ref_point_handel_x_dir = 0
            ref_point_handel_y_dir = 0

        elif self.refpoint == 2:    #top-center                                              
            ref_point_handel_x = self.length / 2
            ref_point_handel_y = - self.width / 2
            ref_point_handel_x_dir = 0
            ref_point_handel_y_dir = 0

        elif self.refpoint == 3:    #top-right                                               
            ref_point_handel_x = - self.length
            ref_point_handel_y = - self.width / 2
            ref_point_handel_x_dir = 0
            ref_point_handel_y_dir = 0

        elif self.refpoint == 4:    #center-left                                           
            ref_point_handel_x = self.length
            ref_point_handel_y = 0                                                 
            ref_point_handel_x_dir = 0
            ref_point_handel_y_dir = 0

        elif self.refpoint == 5:    #center-center  
            ref_point_handel_x = self.length / 2
            ref_point_handel_y = 0                                                
            ref_point_handel_x_dir = - self.length / 2
            ref_point_handel_y_dir = 0 

        elif self.refpoint == 6:    #center-right                                            
            ref_point_handel_x = - self.length
            ref_point_handel_y = 0
            ref_point_handel_x_dir = 0
            ref_point_handel_y_dir = 0 

        elif self.refpoint == 7:    #bottom-left                                           
            ref_point_handel_x = self.length
            ref_point_handel_y = self.width / 2                                                 
            ref_point_handel_x_dir = 0
            ref_point_handel_y_dir = 0 

        elif self.refpoint == 8:    #bottom-center                                          
            ref_point_handel_x = self.length / 2
            ref_point_handel_y = self.width / 2 
            ref_point_handel_x_dir =  0
            ref_point_handel_y_dir = 0 

        elif self.refpoint == 9:    #bottom-right                                           
            ref_point_handel_x = -self.length
            ref_point_handel_y = self.width / 2 
            ref_point_handel_x_dir = 0
            ref_point_handel_y_dir = 0 

        else:                       #default:center-center
            ref_point_handel_x =  self.length / 2
            ref_point_handel_y =  0                                                
            ref_point_handel_x_dir = - self.length / 2
            ref_point_handel_y_dir = 0 

 
        ref_point_handel_z = 0                                                           
        ref_point_handel_z_dir = ref_point_handel_z

        # handle: rotation-gamma              
        handle_column_gamma  =  HandleProperties("Handle_rot",
                                                 AllplanGeo.Point3D(ref_point_handel_x, ref_point_handel_y, ref_point_handel_z),                                           
                                                 AllplanGeo.Point3D(ref_point_handel_x_dir,ref_point_handel_y_dir, ref_point_handel_z_dir),                                                                               
                                                 [("Angle_z", HandleDirection.angle)], 
                                                 HandleDirection.angle)

        #transform the handle
        handlemat3D = AllplanGeo.Matrix3D()

        #rotaton
        rot_angles = RotationAngles(self.rot_x,self.rot_y,self.rot_z)
        handle_column_gamma.transform(rot_angles.get_rotation_matrix())

        #translation
        handlemat3D.Translate(AllplanGeo.Vector3D(self.abs_refpkt_x ,self.abs_refpkt_y  ,self.abs_refpkt_z))
        HandleProperties.transform(handle_column_gamma , handlemat3D)

        handle_list.append(handle_column_gamma)
        
        return handle_list

    def transform_elements(self, elements):
        """
        Transform the model to the correct position
        (local move, rotation, global move)
        """

        # model: move to the referenzpoint (local)
        AllplanBaseElements.ElementTransform(AllplanGeo.Vector3D(
                                             - self.ref_pnt_x,
                                             - self.ref_pnt_y,
                                             - self.ref_pnt_z),
                                             0,
                                             0,
                                             0,
                                             elements)  
                       
        # model: rotate around the referenzpoint
        AllplanBaseElements.ElementTransform(AllplanGeo.Vector3D(),
                                             self.rot_x,
                                             self.rot_y,
                                             self.rot_z,
                                             elements)     
           
        # model: final move to the placement point (global)
        AllplanBaseElements.ElementTransform(AllplanGeo.Vector3D(
                                             self.abs_refpkt_x,
                                             self.abs_refpkt_y,
                                             self.abs_refpkt_z),
                                             0,
                                             0,
                                             0,
                                             elements)  
                                     

    def create_attributes(self):
        attr_list = []
        attr_list.append(AllplanBaseElements.AttributeString(18115, self.release_id))
        attr_list.append(AllplanBaseElements.AttributeString(18116, self.release_desc))

        return attr_list


    def create_python_part(self):
        """
        PythonPart with attributes creation method
        
        Args:
        
        Returns:
            Model elements list
        """
        # Views were being created in create_modeling() function
        #views = [View2D3D(self.model_ele_list)]

        attr_list = self.create_attributes()

        pythonpart = PythonPart(str(self.__class__.__name__),
                                parameter_list  = self.build_ele.get_params_list(),
                                hash_value      = self.build_ele.get_hash(),
                                python_file     = self.build_ele.pyp_file_name,
                                views           = self.views,
                                reinforcement   = self.reinf_ele_list,
                                attribute_list  = attr_list)

        self.model_ele_list = pythonpart.create()

        return pythonpart


def create_com_prop_layer_reinf(reinf_ele_list, layer):
    """
    set CommonProperties (reinforcement layer) for last placement in reinf_ele_list

    Args:
        reinf_ele_list: list of reinforcements
        layer:  the reinforcement layer
        
    """ 
    com_prop = AllplanBaseElements.CommonProperties()
    com_prop.GetGlobalProperties()
    com_prop.Layer    = layer

    return reinf_ele_list[-1].SetCommonProperties(com_prop)