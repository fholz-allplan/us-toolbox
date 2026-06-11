"""
Script for the FlightStair.py
"""

import NemAll_Python_Geometry as AllplanGeo
import GeometryValidate as GeometryValidate
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_Reinforcement as AllplanReinf
import NemAll_Python_AllplanSettings as AllplanSettings
import math

import StdReinfShapeBuilder.StairsReinfShapeBuilder as StairsShapeBuilder
from StdReinfShapeBuilder.ConcreteCoverProperties import ConcreteCoverProperties

from StdReinfShapeBuilder.ReinforcementShapeProperties import ReinforcementShapeProperties
from StdReinfShapeBuilder.LinearBarPlacementBuilder import create_linear_bar_placement_from_to_by_count
from StdReinfShapeBuilder.LinearBarPlacementBuilder import create_linear_bar_placement_from_to_by_dist
from StdReinfShapeBuilder.LinearBarPlacementBuilder import StartEndPlacementRule
from StdReinfShapeBuilder.BarShapePlacementUtil import BarShapePlacementUtil
from StdReinfShapeBuilder.RotationAngles import RotationAngles
from StdReinfShapeBuilder.ConcreteCoverProperties import ConcreteCoverProperties

from StdReinfShapeBuilder.BarShapePlacementUtil import BarShapePlacementUtil
import StdReinfShapeBuilder.MeshPlacementBuilder as MeshPlacementBuilder

from HandleDirection import HandleDirection
from HandleProperties import HandleProperties

from  .PP_Interpret_Basics import Select_Basics

from  . StairsReinfShapeBuilder_MCS import StairsShapeBuilder_MCS

print('Load FlightStair.py')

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


def create_element(build_ele_list, build_ele_composite, doc):
    """
    Create the element

    Args:
        build_ele:  the building element with the table data.
        doc:        Input document
    """

    element = flightstair_geo(doc)

    return element.create(build_ele_list, build_ele_composite)


def move_handle(build_ele_list,build_ele_composite, handle_prop, input_pnt, doc):
    """
    Modify the element geometry by handles

    Args:
        build_ele:  the building element.
        handle_prop handle properties
        input_pnt:  input point
        doc:        input document
    """
    build_ele_list[handle_prop.build_ele_index_list[0]].change_property(handle_prop, input_pnt)

    element = flightstair_geo(doc)

    return create_element(build_ele_list, build_ele_composite, doc)



class flightstair_geo() :
    """
    Implementation of the flightstair class
    """

    def __init__(self, doc):
        """
        Initialisation of class flightstair_geo

        Args:
            doc: Input document
        """
        self.geo_points       = []
        self.m_model_ele_list = []
        self.m_handle_list    = []
        self.document         = doc
        self.landing_left_length         = 1000
        self.landing_right_length        = 1000

    def create(self, build_ele_list, build_ele_composite) : 
        """
        Create the geometry and the reinforcement
        """

        if self.import_parameter_list(build_ele_list) == False:
            return (self.m_model_ele_list, self.m_handle_list) 
              
        if self.create_geometry(build_ele_list) == False:
            return (self.m_model_ele_list, self.m_handle_list)
            
        build_ele_list_indx = 2
        if build_ele_list[build_ele_list_indx].WithReinforcement.value:          
            if self.create_reinforcement(build_ele_list) == False:
                return[]
                       
        #Transformation
        if Select_Basics.transform_model(self) == False:
            return (self.m_model_ele_list, self.m_handle_list) 

        return (self.m_model_ele_list, self.m_handle_list)


    def import_parameter_list(self, build_ele_list):
        """
        import all parameters from the pallete

        Args:
            build_ele:  the building element.
        """        
        self.is_imperial_unit   = AllplanSettings.ImperialUnitService.IsImperialUnit()
        self.getlengthunit      = AllplanSettings.GetLengthUnit()

        #------------------ assign the imperial unit parameter
        self.alloc_imperial_unit_values_stair_areas(build_ele_list)

        #------------------ assign the geometry parameter        
        Select_Basics.import_geometry_values(self, build_ele_list) 
        
        build_ele = build_ele_list[0]

        #------------------ assign the geometrie parameter 
        self.landing_left_length     = build_ele.LandingLeftLength.value
        self.landing_left_thickness  = build_ele.LandingLeftThickness.value
        self.landing_right_length    = build_ele.LandingRightLength.value
        self.landing_right_thickness = build_ele.LandingRightThickness.value

        self.support_left_length     = build_ele.SupportLeftLength.value
        self.support_left_height     = build_ele.SupportLeftHeight.value
        self.support_right_length    = build_ele.SupportRightLength.value
        self.support_right_height    = build_ele.SupportRightHeight.value

        self.flightstair_thickness   = build_ele.FlightStairThickness.value
        self.flightstair_width       = build_ele.FlightStairWidth.value
        self.step_count              = build_ele.StepCount.value
        self.step_width              = build_ele.StepWidth.value
        
        self.step_height             = build_ele.StepHeight.value
        self.step_height_f           = build_ele.StepHeight_F.value
        self.step_height_l           = build_ele.StepHeight_L.value

        self.flightstair_length      = build_ele.Flightstair_Length.value


        #------------------ rules
        #step_size rule
        build_ele_list[0].Rule_StepSize_Value.value = self.step_width + 2 * self.step_height
        #step_size rule
        build_ele_list[0].Rule_Safety_Value.value = self.step_width + self.step_height
        #step_size rule
        build_ele_list[0].Rule_Comfort_Value.value = self.step_width - self.step_height

        #------------------ type of support (left/right)
        self.supporttype_left        = build_ele.Supporttype_Left.value   
        self.supporttype_right       = build_ele.Supporttype_Right.value 

        if self.supporttype_left == 0 or self.supporttype_left == 2:
            self.support_left_length = 0.
            self.support_left_height = 0.

        if self.supporttype_right == 0 or self.supporttype_right == 2:
            self.support_right_length = 0.
            self.support_right_height = 0.
            

        # use substructure under the left landing
        self.substructure            = build_ele.Substructure.value 
        self.substructureheight      = build_ele.SubstructureHeight.value 
        self.substructurewidth       = build_ele.SubstructureWidth.value 
        
        # use addlandingleft
        self.addlandingleft            = build_ele.AddLandingLeft.value 
        self.addlandingleftlengthleft  = build_ele.AddLandingLeftLengthLeft.value 
        self.addlandingleftlengthright = build_ele.AddLandingLeftLengthRight.value 
        
        # use addlandingright
        self.addlandingright            = build_ele.AddLandingRight.value 
        self.addlandingrightlengthleft  = build_ele.AddLandingRightLengthLeft.value 
        self.addlandingrightlengthright = build_ele.AddLandingRightLengthRight.value 
        
        # minimize error on the left side: no substructure 
        if self.supporttype_left > 0:
            self.substructure = False
            build_ele_list[0].Substructure.value = False
            
        #use pointsupport?
        if self.supporttype_left == 0 :
            self.addlandingleftpointsupport = build_ele.AddLandingLeftPointSupport.value 
            # use supporttype = 0 - point support
            if self.addlandingleftpointsupport == True:
                self.psupportleftlength      = build_ele.PSupportLeftLength.value 
                self.psupportleftwidth       = build_ele.PSupportLeftWidth.value 
                self.psupportleftheight      = build_ele.PSupportLeftHeight.value 
                self.psupportleftoffsetxl    = build_ele.PSupportLeftOffsetXL.value 
                self.psupportleftoffsetxr    = build_ele.PSupportLeftOffsetXR.value
                self.psupportleftoffsetzuk   = build_ele.PSupportLeftOffsetZUK.value         
      
        # use supporttype = 2 - point support
        if self.supporttype_left == 2:
            self.psupportleftlength      = build_ele.PSupportLeftLength.value 
            self.psupportleftwidth       = build_ele.PSupportLeftWidth.value 
            self.psupportleftheight      = build_ele.PSupportLeftHeight.value 
            self.psupportleftoffsetxl    = build_ele.PSupportLeftOffsetXL.value
            self.psupportleftoffsetxr    = build_ele.PSupportLeftOffsetXR.value             
            self.psupportleftoffsetzuk   = build_ele.PSupportLeftOffsetZUK.value 
            

        #use pointsupport?
        if self.supporttype_right == 0 :
            self.addlandingrightpointsupport = build_ele.AddLandingRightPointSupport.value 
            # use supporttype = 0 - point support
            if self.addlandingrightpointsupport == True:
                self.psupportrightlength      = build_ele.PSupportRightLength.value 
                self.psupportrightwidth       = build_ele.PSupportRightWidth.value 
                self.psupportrightheight      = build_ele.PSupportRightHeight.value 
                self.psupportrightoffsetxl    = build_ele.PSupportRightOffsetXL.value 
                self.psupportrightoffsetxr    = build_ele.PSupportRightOffsetXR.value                 
                self.psupportrightoffsetzuk   = build_ele.PSupportRightOffsetZUK.value
            

        if self.supporttype_right == 2:
            self.psupportrightlength      = build_ele.PSupportRightLength.value 
            self.psupportrightwidth       = build_ele.PSupportRightWidth.value 
            self.psupportrightheight      = build_ele.PSupportRightHeight.value 
            self.psupportrightoffsetxl    = build_ele.PSupportRightOffsetXL.value 
            self.psupportrightoffsetxr    = build_ele.PSupportRightOffsetXR.value             
            self.psupportrightoffsetzuk   = build_ele.PSupportRightOffsetZUK.value

        # landing-left side: corbel or support
        # corbel landing-left: left side 
        self.addlandingleftcorbelleft     = build_ele.AddLandingLeftCorbelLeft.value  
        if self.addlandingleftcorbelleft  == True:
            self.addlandingleftcorbelleftheight     = build_ele.AddLandingLeftCorbelLeftHeight.value 
            self.addlandingleftcorbelleftwidth      = build_ele.AddLandingLeftCorbelLeftWidth.value 
             
        # corbel landing-left: right side   
        self.addlandingleftcorbelright     = build_ele.AddLandingLeftCorbelRight.value  
        if self.addlandingleftcorbelright  == True:
            self.addlandingleftcorbelrightheight    = build_ele.AddLandingLeftCorbelRightHeight.value 
            self.addlandingleftcorbelrightwidth     = build_ele.AddLandingLeftCorbelRightWidth.value 
        
        # support landing-left: left side 
        self.addlandingleftsupportleft     = build_ele.AddLandingLeftSupportLeft.value  
        if self.addlandingleftsupportleft  == True: 

            self.addlandingleftsupportlefttopuse          = build_ele.AddLandingLeftSupportLeftTopUse.value  
            if self.addlandingleftsupportlefttopuse  == True:
                self.addlandingleftsupportleftlengthtop    = build_ele.AddLandingLeftSupportLeftLengthTop.value 
                self.addlandingleftsupportleftheighttop    = build_ele.AddLandingLeftSupportLeftHeightTop.value 
                self.addlandingleftsupportleftwidthtop     = build_ele.AddLandingLeftSupportLeftWidthTop.value 
                self.addlandingleftsupportleftoffsettop    = build_ele.AddLandingLeftSupportLeftOffsetTop.value 

            self.addlandingleftsupportleftbottomuse          = build_ele.AddLandingLeftSupportLeftBottomUse.value  
            if self.addlandingleftsupportleftbottomuse  == True:
                self.addlandingleftsupportleftlengthbottom = build_ele.AddLandingLeftSupportLeftLengthBottom.value 
                self.addlandingleftsupportleftheightbottom = build_ele.AddLandingLeftSupportLeftHeightBottom.value 
                self.addlandingleftsupportleftwidthbottom  = build_ele.AddLandingLeftSupportLeftWidthBottom.value 
                self.addlandingleftsupportleftoffsetbottom = build_ele.AddLandingLeftSupportLeftOffsetBottom.value    
                                      
        # support landing-left: right side            
        self.addlandingleftsupportright     = build_ele.AddLandingLeftSupportRight.value  
        if self.addlandingleftsupportright  == True:

            self.addlandingleftsupportrighttopuse          = build_ele.AddLandingLeftSupportRightTopUse.value  
            if self.addlandingleftsupportrighttopuse  == True:
                self.addlandingleftsupportrightlengthtop   = build_ele.AddLandingLeftSupportRightLengthTop.value 
                self.addlandingleftsupportrightheighttop   = build_ele.AddLandingLeftSupportRightHeightTop.value 
                self.addlandingleftsupportrightwidthtop    = build_ele.AddLandingLeftSupportRightWidthTop.value 
                self.addlandingleftsupportrightoffsettop   = build_ele.AddLandingLeftSupportRightOffsetTop.value 

            self.addlandingleftsupportrightbottomuse          = build_ele.AddLandingLeftSupportRightBottomUse.value  
            if self.addlandingleftsupportrightbottomuse  == True:
                self.addlandingleftsupportrightlengthbottom = build_ele.AddLandingLeftSupportRightLengthBottom.value 
                self.addlandingleftsupportrightheightbottom = build_ele.AddLandingLeftSupportRightHeightBottom.value 
                self.addlandingleftsupportrightwidthbottom  = build_ele.AddLandingLeftSupportRightWidthBottom.value 
                self.addlandingleftsupportrightoffsetbottom = build_ele.AddLandingLeftSupportRightOffsetBottom.value 


        # landing-right side: corbel or support
        # corbel landing-right: left side         
        self.addlandingrightcorbelleft     = build_ele.AddLandingRightCorbelLeft.value  
        if self.addlandingrightcorbelleft  == True:
            self.addlandingrightcorbelleftheight    = build_ele.AddLandingRightCorbelLeftHeight.value 
            self.addlandingrightcorbelleftwidth     = build_ele.AddLandingRightCorbelLeftWidth.value 
        
        # corbel landing-right: right side 
        self.addlandingrightcorbelright     = build_ele.AddLandingRightCorbelRight.value  
        if self.addlandingrightcorbelright  == True:
            self.addlandingrightcorbelrightheight   = build_ele.AddLandingRightCorbelRightHeight.value 
            self.addlandingrightcorbelrightwidth    = build_ele.AddLandingRightCorbelRightWidth.value 
 
        # support landing-right: left side 
        self.addlandingrightsupportleft     = build_ele.AddLandingRightSupportLeft.value  
        if self.addlandingrightsupportleft  == True:

            self.addlandingrightsupportlefttopuse          = build_ele.AddLandingRightSupportLeftTopUse.value  
            if self.addlandingrightsupportlefttopuse  == True:
                self.addlandingrightsupportleftlengthtop   = build_ele.AddLandingRightSupportLeftLengthTop.value 
                self.addlandingrightsupportleftheighttop   = build_ele.AddLandingRightSupportLeftHeightTop.value 
                self.addlandingrightsupportleftwidthtop    = build_ele.AddLandingRightSupportLeftWidthTop.value 
                self.addlandingrightsupportleftoffsettop   = build_ele.AddLandingRightSupportLeftOffsetTop.value 

            self.addlandingrightsupportleftbottomuse          = build_ele.AddLandingRightSupportLeftBottomUse.value  
            if self.addlandingrightsupportleftbottomuse  == True:
                self.addlandingrightsupportleftlengthbottom = build_ele.AddLandingRightSupportLeftLengthBottom.value 
                self.addlandingrightsupportleftheightbottom = build_ele.AddLandingRightSupportLeftHeightBottom.value 
                self.addlandingrightsupportleftwidthbottom  = build_ele.AddLandingRightSupportLeftWidthBottom.value 
                self.addlandingrightsupportleftoffsetbottom = build_ele.AddLandingRightSupportLeftOffsetBottom.value    
                    
        # support landing-right: right side  
        self.addlandingrightsupportright     = build_ele.AddLandingRightSupportRight.value  
        if self.addlandingrightsupportright  == True:

            self.addlandingrightsupportrighttopuse          = build_ele.AddLandingRightSupportRightTopUse.value  
            if self.addlandingrightsupportrighttopuse  == True:
                self.addlandingrightsupportrightlengthtop  = build_ele.AddLandingRightSupportRightLengthTop.value 
                self.addlandingrightsupportrightheighttop  = build_ele.AddLandingRightSupportRightHeightTop.value 
                self.addlandingrightsupportrightwidthtop   = build_ele.AddLandingRightSupportRightWidthTop.value 
                self.addlandingrightsupportrightoffsettop  = build_ele.AddLandingRightSupportRightOffsetTop.value 

            self.addlandingrightsupportrightbottomuse          = build_ele.AddLandingRightSupportRightBottomUse.value  
            if self.addlandingrightsupportrightbottomuse  == True:
                self.addlandingrightsupportrightlengthbottom = build_ele.AddLandingRightSupportRightLengthBottom.value 
                self.addlandingrightsupportrightheightbottom = build_ele.AddLandingRightSupportRightHeightBottom.value 
                self.addlandingrightsupportrightwidthbottom  = build_ele.AddLandingRightSupportRightWidthBottom.value 
                self.addlandingrightsupportrightoffsetbottom = build_ele.AddLandingRightSupportRightOffsetBottom.value 

        # if linesuppoort or pointsupport == True --> left+right no support / corbel
        if self.supporttype_left == 1 or self.supporttype_left == 2:
            self.addlandingleftcorbelleft    = False
            self.addlandingleftcorbelright   = False  
            self.addlandingleftsupportleft   = False      
            self.addlandingleftsupportright  = False
        if self.supporttype_right == 1 or self.supporttype_right == 2:
            self.addlandingrightcorbelleft   = False
            self.addlandingrightcorbelright  = False  
            self.addlandingrightsupportleft  = False      
            self.addlandingrightsupportright = False            

         
        #------------------ assign the style parameter
        self.editor                 = build_ele.__Editor__.value
        self.interpreter            = build_ele.__Interpreter__.value
        self.ffreinforcement        = build_ele.__FFReinforcement__.value  
      
        self.refpoint               = build_ele.RefPoint.value 

        #------------------ calculate the geometrie parameter
        self.abs_refpkt_x           = self.local_refpkt_x + self.offset_refpkt_x
        self.abs_refpkt_y           = self.local_refpkt_y + self.offset_refpkt_y
        self.abs_refpkt_z           = self.local_refpkt_z + self.offset_refpkt_z

        #------------------ assign the location movement: manufacture <--> cursor
        self.ref_pnt_change         = build_ele.Change_Refpoint.value   #not more active

        #------------------ assign the bench geometry parameter  
        self.bench_offset_refpkt_x  = build_ele.Bench_Offset_RefPkt_X.value
        self.bench_offset_refpkt_y  = build_ele.Bench_Offset_RefPkt_Y.value
        self.bench_offset_refpkt_z  = build_ele.Bench_Offset_RefPkt_Z.value

        self.ref_pnt_x              = 0
        self.ref_pnt_y              = self.flightstair_width
        self.ref_pnt_z              = 0

        if  self.ref_pnt_change == 1:   #not more active
            self.ref_pnt_y          = 0

        if self.ffreinforcement:
            # FF-reinforcement
            if self.refpoint == 1:       #top-left
                self.ref_pnt_x                  = 0
                self.ref_pnt_y                  = self.flightstair_width
                self.ref_pnt_z                  = 0

            elif self.refpoint ==  2:    #top-center
                pass

            elif self.refpoint ==  3:    #top-right
                self.ref_pnt_x                  = 0
                self.ref_pnt_y                  = 0
                self.ref_pnt_z                  = 0

            elif self.refpoint ==  4:    #center-left
                pass

            elif self.refpoint ==  5:    #center-center
                pass

            elif self.refpoint ==  6:    #center-right
                pass

            elif self.refpoint ==  7:    #bottom-left
                self.ref_pnt_x                  = 0
                self.ref_pnt_y                  = self.flightstair_width
                self.ref_pnt_z                  = - self.landing_left_thickness

            elif self.refpoint ==  8:    #bottom-center
                pass

            elif self.refpoint ==  9:    #bottom-right
                self.ref_pnt_x                  = 0
                self.ref_pnt_y                  = 0
                self.ref_pnt_z                  = - self.landing_left_thickness

            # Fixpoint-handling
            self.ref_pnt_x = self.ref_pnt_x + self.bench_offset_refpkt_x
            self.ref_pnt_y = self.ref_pnt_y + self.bench_offset_refpkt_y
            self.ref_pnt_z = self.ref_pnt_z + self.bench_offset_refpkt_z

        #------------------ assign the style parameter
        Select_Basics.import_design_values(self, build_ele_list) 
        
        #values for the reinforcement
        build_ele = build_ele_list[2]
        self.steel_grade             = build_ele.SteelGrade.value
        self.bending_roller          = build_ele.BendingRoller.value
        self.concrete_grade          = build_ele.ConcreteGrade.value
        self.concretecovertop        = build_ele.ConcreteCoverTop.value
        self.concretecoverbottom     = build_ele.ConcreteCoverBottom.value
        self.layer_bar               = build_ele.Layer_Bar.value
        self.layer_mesh              = build_ele.Layer_Mesh.value

        #not allowed reinforcement shapes disablen   
        build_ele = build_ele_list[3]

        #not an linesupport,then no reinforcament shape: 7,15,21,22
        if self.supporttype_left != 1:
            build_ele_list[2].Shape7.value = 0
            build_ele_list[3].Shape7.value = 0 
            build_ele_list[2].Shape21.value = 0
            build_ele_list[3].Shape21.value = 0             
            
        if self.supporttype_right != 1:
            build_ele_list[2].Shape15.value = 0
            build_ele_list[3].Shape15.value = 0   
            build_ele_list[2].Shape22.value = 0
            build_ele_list[3].Shape22.value = 0  
            
        #no substructure, then no reinforcement shape: 1,2,3,6,8,9,10,11,14,17,19,21
        if self.substructure == True:        
            build_ele_list[2].Shape1.value = 0
            build_ele_list[3].Shape1.value = 0 
            build_ele_list[2].Shape2.value = 0
            build_ele_list[3].Shape2.value = 0 
            build_ele_list[2].Shape3.value = 0
            build_ele_list[3].Shape3.value = 0 
            build_ele_list[2].Shape6.value = 0
            build_ele_list[3].Shape6.value = 0 
            build_ele_list[2].Shape8.value = 0
            build_ele_list[3].Shape8.value = 0 
            build_ele_list[2].Shape9.value = 0
            build_ele_list[3].Shape9.value = 0 
            build_ele_list[2].Shape10.value = 0
            build_ele_list[3].Shape10.value = 0 
            build_ele_list[2].Shape11.value = 0
            build_ele_list[3].Shape11.value = 0 
            build_ele_list[2].Shape14.value = 0
            build_ele_list[3].Shape14.value = 0 
            build_ele_list[2].Shape17.value = 0
            build_ele_list[3].Shape17.value = 0 
            build_ele_list[2].Shape19.value = 0
            build_ele_list[3].Shape19.value = 0 
            build_ele_list[2].Shape21.value = 0
            build_ele_list[3].Shape21.value = 0            
              
        #------------------ assign the geometric parameter
        if self.editor == True or self.interpreter == True:
            self.start_bar_pos = 1
        else:
            self.start_bar_pos = 1


    def alloc_imperial_unit_values_stair_areas(self,build_ele_list):
        """
        allocation unit values

        """              
        self.is_imperial_unit   = AllplanSettings.ImperialUnitService.IsImperialUnit()
        self.getlengthunit      = AllplanSettings.GetLengthUnit()

        local_str_table, global_str_table = build_ele_list[0].get_string_tables()

        if self.is_imperial_unit == True:

            text_id_list = [2132,2133,2134,2135,2136,2137,2138]
            if AllplanSettings.GetLengthUnit() == AllplanSettings.eFeets: 
                build_ele_list[0].SurfaceUnitStairArea.value = Select_Basics.get_choice_by_value(2133, local_str_table, global_str_table, text_id_list)

            if AllplanSettings.GetLengthUnit() == AllplanSettings.eFeetsAndInchesDecimal: 
                build_ele_list[0].SurfaceUnitStairArea.value = Select_Basics.get_choice_by_value(2133, local_str_table, global_str_table, text_id_list)

            if AllplanSettings.GetLengthUnit() == AllplanSettings.eFeetsAndInchesExact: 
                build_ele_list[0].SurfaceUnitStairArea.value = Select_Basics.get_choice_by_value(2133, local_str_table, global_str_table, text_id_list)

            if AllplanSettings.GetLengthUnit() == AllplanSettings.eFeetsAndInchesFractional: 
                build_ele_list[0].SurfaceUnitStairArea.value = Select_Basics.get_choice_by_value(2133, local_str_table, global_str_table, text_id_list)

            if AllplanSettings.GetLengthUnit() == AllplanSettings.eInchesDecimal: 
                build_ele_list[0].SurfaceUnitStairArea.value = Select_Basics.get_choice_by_value(2137, local_str_table, global_str_table, text_id_list)

            if AllplanSettings.GetLengthUnit() == AllplanSettings.eInchesExact: 
                build_ele_list[0].SurfaceUnitStairArea.value = Select_Basics.get_choice_by_value(2137, local_str_table, global_str_table, text_id_list)

            if AllplanSettings.GetLengthUnit() == AllplanSettings.eInchesFractional: 
                build_ele_list[0].SurfaceUnitStairArea.value = Select_Basics.get_choice_by_value(2137, local_str_table, global_str_table, text_id_list)
  
        else:

            text_id_list = [2139,2140,2141,2142,2143,2144,2145,2146,2147,2148,2149,2150]
            if AllplanSettings.GetLengthUnit() == AllplanSettings.eKilometers: 
                build_ele_list[0].SurfaceUnitStairArea.value = Select_Basics.get_choice_by_value(2144, local_str_table, global_str_table, text_id_list)

            elif AllplanSettings.GetLengthUnit() == AllplanSettings.eMeters: 
                build_ele_list[0].SurfaceUnitStairArea.value = Select_Basics.get_choice_by_value(2140, local_str_table, global_str_table, text_id_list)

            elif AllplanSettings.GetLengthUnit() == AllplanSettings.eDecimeters: 
                build_ele_list[0].SurfaceUnitStairArea.value = Select_Basics.get_choice_by_value(2146, local_str_table, global_str_table, text_id_list)

            elif AllplanSettings.GetLengthUnit() == AllplanSettings.eCentimeters: 
                build_ele_list[0].SurfaceUnitStairArea.value = Select_Basics.get_choice_by_value(2148, local_str_table, global_str_table, text_id_list)

            elif AllplanSettings.GetLengthUnit() == AllplanSettings.eMillimeters: 
                build_ele_list[0].SurfaceUnitStairArea.value = Select_Basics.get_choice_by_value(2150, local_str_table, global_str_table, text_id_list)

            else: 
                print("Wrong Unit")


    def create_geometry(self, build_ele_list) :
        """
        Create the geometry
        """

        if self.step_count == 0:
            return False
            
        #step_size 
        step_size = AllplanGeo.Point2D(self.step_width, self.step_height)

        #------------------ calcuate the points on top
        pnt_top_1 = AllplanGeo.Point2D(0, 0)
        pnt_top_2 = AllplanGeo.Point2D(self.landing_left_length, 0)

        if self.step_count == 1:
            pnt_top_3 = pnt_top_2 + AllplanGeo.Point2D(self.step_width,self.step_height)
        else:
            pnt_top_3 = pnt_top_2 + AllplanGeo.Point2D(self.step_count * self.step_width,
                                                     ((self.step_count - 2) * self.step_height + self.step_height_f + self.step_height_l ))                                           
                                                     
        pnt_top_4 = AllplanGeo.Point2D(pnt_top_3) + AllplanGeo.Point2D(self.landing_right_length - self.step_width, 0)

        if pnt_top_3 == pnt_top_4:
            pnt_top_4.X = pnt_top_4.X + 0.01

        #------------------ calcuate the supportpoints (left,right)
        pnt_sup_left_1 = pnt_top_1 - AllplanGeo.Point2D(0, self.support_left_height)
        pnt_sup_left_2 = pnt_sup_left_1 + AllplanGeo.Point2D(self.support_left_length, 0)

        pnt_sup_right_1 = pnt_top_4  - AllplanGeo.Point2D(0, self.support_right_height)
        pnt_sup_right_2 = pnt_sup_right_1 - AllplanGeo.Point2D(self.support_right_length, 0)


        #------------------ calcuate the points on bottom
        pnt_bot_1 = pnt_top_1 + AllplanGeo.Point2D(self.support_left_length, -self.landing_left_thickness) 

        if self.step_count > 1:
            if self.supporttype_left == 0 and self.substructure == True:
                pnt_bot_1 = pnt_top_1 + AllplanGeo.Point2D(0, -self.landing_left_thickness - self.substructureheight)


        pnt_bot_4 = pnt_top_4 + AllplanGeo.Point2D(-self.support_right_length, -self.landing_right_thickness)

        err, line1 = AllplanGeo.Offset(-self.landing_left_thickness,
                                       AllplanGeo.Line2D(pnt_top_1, pnt_top_2))
        if not GeometryValidate.offset(err):
            return False


        if self.step_count > 1:
            if self.substructure == True:
                err, line1 = AllplanGeo.Offset(-self.landing_left_thickness - self.substructureheight,
                                               AllplanGeo.Line2D(pnt_top_1, pnt_top_2))
                if not GeometryValidate.offset(err):
                    return False


        pnt = AllplanGeo.Point2D()
        pnt.X = pnt_top_2.X                           
        pnt.Y = pnt_top_2.Y - 1000
        err, line4 = AllplanGeo.Offset(-self.landing_left_length + self. substructurewidth,
                                        AllplanGeo.Line2D(pnt_top_2, pnt))
        if not GeometryValidate.offset(err):
            return False

        if self.step_count < 3:
 #       if self.step_count == 1:
            err, line2 = AllplanGeo.Offset(-self.flightstair_thickness, AllplanGeo.Line2D(pnt_top_2, pnt_top_3))
            if not GeometryValidate.offset(err):
                return False

            result, pnt_bot_2 = AllplanGeo.IntersectionCalculusEx(line1, line2)
            if not GeometryValidate.intersection(result):
                return False
        else:
            #save second to last step for calculation thickness
            pnt_hlp3 = pnt_top_3 - AllplanGeo.Point2D(step_size.X, self.step_height_l)                
            pnt_hlp2 = pnt_top_2 + AllplanGeo.Point2D(step_size.X, self.step_height_f) 

            err, line2 = AllplanGeo.Offset(-self.flightstair_thickness, AllplanGeo.Line2D(pnt_hlp2, pnt_hlp3))
            if not GeometryValidate.offset(err):
                return False

            result, pnt_bot_2 = AllplanGeo.IntersectionCalculusEx(line1, line2)
            if not GeometryValidate.intersection(result):
                return False

            if self.supporttype_left == 0 and self.substructure == True:
                result, pnt_bot_2 = AllplanGeo.IntersectionCalculusEx(line1, line4)
                if not GeometryValidate.intersection(result):
                    return False

                result, pnt_bot_21 = AllplanGeo.IntersectionCalculusEx(line2, line4)
                if not GeometryValidate.intersection(result):
                    return False

        err, line3 = AllplanGeo.Offset(-self.landing_right_thickness,
                                        AllplanGeo.Line2D(pnt_top_3, pnt_top_4))
        if not GeometryValidate.offset(err):
            return False
        result, pnt_bot_3 = AllplanGeo.IntersectionCalculusEx(line2, line3)
        if not GeometryValidate.intersection(result):
            return False

        #----------------- Check the intersection point
        result, help_pnt = AllplanGeo.IntersectionCalculusEx(line2,
                                                                AllplanGeo.Line2D(pnt_sup_right_2,
                                                                                pnt_bot_4))
        if not GeometryValidate.intersection(result):
            return False

        if help_pnt.X < pnt_bot_3.X:
            pnt_bot_3 = help_pnt


        #------------------ calculate the flightstair polygon
        flightstair_pol = AllplanGeo.Polygon2D()

        flightstair_pol += pnt_top_1

        #exist support left?
        if pnt_sup_left_1 != pnt_top_1:
            flightstair_pol += pnt_sup_left_1
            flightstair_pol += pnt_sup_left_2

        if self.supporttype_left == 0 and self.substructure == True:
            flightstair_pol += pnt_bot_1

        flightstair_pol += pnt_bot_1

        flightstair_pol += pnt_bot_2

        if self.supporttype_left == 0 and self.substructure == True:
            flightstair_pol += pnt_bot_21

        flightstair_pol += pnt_bot_3

        flightstair_pol += pnt_bot_4

        #exist support right?
        if pnt_sup_right_1 != pnt_top_4:
            flightstair_pol += pnt_sup_right_2
            flightstair_pol += pnt_sup_right_1

        flightstair_pol += pnt_top_4


        #------------------ steps      
        #
        pnt = pnt_top_3 - AllplanGeo.Point2D(step_size.X, 0)
        flightstair_pol += pnt
        
        #        
        pnt = pnt - AllplanGeo.Point2D(0, self.step_height_l)        
        flightstair_pol += pnt
              
        #        
        for _ in range(self.step_count - 1):
        #     
            pnt.X -= step_size.X
            flightstair_pol += pnt
            
            pnt.Y -= step_size.Y
            flightstair_pol += pnt
    
        flightstair_pol += pnt_top_2
        flightstair_pol += pnt_top_1

        #------------------ Create the polyhedron

        path = AllplanGeo.Polyline3D()
        path += AllplanGeo.Point3D(0, 0, 0)
        path += AllplanGeo.Point3D(0, self.flightstair_width, 0)

        err, polyhedron = AllplanGeo.CreatePolyhedron(flightstair_pol, AllplanGeo.Point2D(), path)

        if not GeometryValidate.polyhedron(err):
            return False

        #set the properties
        com_prop = Select_Basics.create_com_prop(self)
        
        # pointsupport - left
        if self.supporttype_left == 2 or (self.supporttype_left == 0 and self.addlandingleftpointsupport == True):
            point1s = AllplanGeo.Point3D(0, 0, 0) 
            point2s = AllplanGeo.Point3D(self.psupportleftlength, self.psupportleftwidth , self.psupportleftheight)

            x_pnt   =  -self.psupportleftlength
            y_pnt_l = self.flightstair_width - self.psupportleftwidth - self.psupportleftoffsetxl 
            z_pnt   = - self.landing_left_thickness + self.psupportleftoffsetzuk

            polyhedronsupporttype_left_1 = AllplanGeo.Polyhedron3D.CreateCuboid(point1s, point2s)
            polyhedronsupporttype_left_1 = AllplanGeo.Move( polyhedronsupporttype_left_1, AllplanGeo.Vector3D(x_pnt, y_pnt_l, z_pnt))
            err, polyhedron = AllplanGeo.MakeUnion(polyhedron, polyhedronsupporttype_left_1)

            x_pnt   =  -self.psupportleftlength
            y_pnt_r = self.psupportleftoffsetxr
            z_pnt   = - self.landing_left_thickness + self.psupportleftoffsetzuk

            polyhedronsupporttype_left_2 = AllplanGeo.Polyhedron3D.CreateCuboid(point1s, point2s)
            polyhedronsupporttype_left_2 = AllplanGeo.Move( polyhedronsupporttype_left_2, AllplanGeo.Vector3D(x_pnt, y_pnt_r, z_pnt))
            err, polyhedron = AllplanGeo.MakeUnion(polyhedron, polyhedronsupporttype_left_2)



        # pointsupport - right
        if self.supporttype_right == 2 or (self.supporttype_right == 0 and self.addlandingrightpointsupport == True):
            point1e = AllplanGeo.Point3D(0, 0, 0) 
            point2e = AllplanGeo.Point3D(self.psupportrightlength, self.psupportrightwidth, self.psupportrightheight)

            x_pnt   = self.landing_left_length + self.landing_right_length + ( self.step_count * self.step_width ) - self.step_width
            y_pnt_l = self.flightstair_width - self.psupportrightwidth - self.psupportrightoffsetxr 

            if self.step_count == 1:
                z_pnt   = self.step_height - self.landing_right_thickness + self.psupportrightoffsetzuk
            else:
                z_pnt   = ((self.step_count - 2) * self.step_height + self.step_height_f + self.step_height_l) - self.landing_right_thickness + self.psupportrightoffsetzuk

            polyhedronsupporttype_right_1 = AllplanGeo.Polyhedron3D.CreateCuboid(point1e, point2e)
            polyhedronsupporttype_right_1 = AllplanGeo.Move( polyhedronsupporttype_right_1, AllplanGeo.Vector3D(x_pnt, y_pnt_l, z_pnt))
            err, polyhedron = AllplanGeo.MakeUnion(polyhedron, polyhedronsupporttype_right_1)

            x_pnt   = self.landing_left_length + self.landing_right_length + ( self.step_count * self.step_width ) - self.step_width
            y_pnt_r = self.psupportrightoffsetxl

            if self.step_count == 1:
                z_pnt   = self.step_height - self.landing_right_thickness + self.psupportrightoffsetzuk
            else:
                z_pnt   = ((self.step_count - 2) * self.step_height + self.step_height_f + self.step_height_l) - self.landing_right_thickness + self.psupportrightoffsetzuk

            polyhedronsupporttype_right_2 = AllplanGeo.Polyhedron3D.CreateCuboid(point1e, point2e)
            polyhedronsupporttype_right_2 = AllplanGeo.Move( polyhedronsupporttype_right_2, AllplanGeo.Vector3D(x_pnt, y_pnt_r, z_pnt))
            err, polyhedron = AllplanGeo.MakeUnion(polyhedron, polyhedronsupporttype_right_2)

        # podestal - increase step in?
        if self.supporttype_left == 0 and self.addlandingleft == True:   
            if self.addlandingleftlengthleft > 0.:
                point1e = AllplanGeo.Point3D(0, 0, 0) 
                point2e = AllplanGeo.Point3D(self.landing_left_length, self.addlandingleftlengthleft, self.landing_left_thickness)
                
                x_pnt = 0
                y_pnt = self.flightstair_width
                z_pnt = - self.landing_left_thickness

                polyhedronaddlandingleft = AllplanGeo.Polyhedron3D.CreateCuboid(point1e, point2e)
                polyhedronaddlandingleft = AllplanGeo.Move( polyhedronaddlandingleft, AllplanGeo.Vector3D(x_pnt, y_pnt, z_pnt))
                err, polyhedron = AllplanGeo.MakeUnion(polyhedron, polyhedronaddlandingleft)  
                
            if self.addlandingleftlengthleft < 0.:
                point1e = AllplanGeo.Point3D(0, 0, 0) 
                point2e = AllplanGeo.Point3D(self.landing_left_length, self.addlandingleftlengthleft * (-1), self.landing_left_thickness)
                
                x_pnt = 0
                y_pnt = self.flightstair_width + self.addlandingleftlengthleft 
                z_pnt = - self.landing_left_thickness
                
                polyhedronaddlandingleft = AllplanGeo.Polyhedron3D.CreateCuboid(point1e, point2e)
                polyhedronaddlandingleft = AllplanGeo.Move( polyhedronaddlandingleft, AllplanGeo.Vector3D(x_pnt, y_pnt, z_pnt))
                err, polyhedron = AllplanGeo.MakeSubtraction(polyhedron, polyhedronaddlandingleft)  

                
            if self.addlandingleftlengthright > 0.:
                point1e = AllplanGeo.Point3D(0, 0, 0) 
                point2e = AllplanGeo.Point3D(self.landing_left_length, self.addlandingleftlengthright, self.landing_left_thickness)
                
                x_pnt = 0
                y_pnt = - self.addlandingleftlengthright
                z_pnt = - self.landing_left_thickness

                polyhedronaddlandingright = AllplanGeo.Polyhedron3D.CreateCuboid(point1e, point2e)
                polyhedronaddlandingright = AllplanGeo.Move( polyhedronaddlandingright, AllplanGeo.Vector3D(x_pnt, y_pnt, z_pnt))
                err, polyhedron = AllplanGeo.MakeUnion(polyhedron, polyhedronaddlandingright) 
                
            if self.addlandingleftlengthright < 0.:
                point1e = AllplanGeo.Point3D(0, 0, 0) 
                point2e = AllplanGeo.Point3D(self.landing_left_length, self.addlandingleftlengthright * (-1), self.landing_left_thickness)
                
                x_pnt = 0
                y_pnt = 0
                z_pnt = - self.landing_left_thickness
                
                polyhedronaddlandingright = AllplanGeo.Polyhedron3D.CreateCuboid(point1e, point2e)
                polyhedronaddlandingright = AllplanGeo.Move( polyhedronaddlandingright, AllplanGeo.Vector3D(x_pnt, y_pnt, z_pnt))
                err, polyhedron = AllplanGeo.MakeSubtraction(polyhedron, polyhedronaddlandingright)  
         
        # landing-left side (step-in): corbel or support
        # corbel landing-left: left side  
        if self.addlandingleftcorbelleft  == True:
            point1e = AllplanGeo.Point3D(0, 0, 0) 
            point2e = AllplanGeo.Point3D(self.landing_left_length, self.addlandingleftcorbelleftwidth, self.addlandingleftcorbelleftheight)               
            x_pnt = 0

            y_pnt = self.flightstair_width 
            if self.addlandingleft == 1:
                y_pnt = y_pnt + self.addlandingleftlengthleft

            z_pnt = - self.addlandingleftcorbelleftheight 
            
            polyhedroncorbel = AllplanGeo.Polyhedron3D.CreateCuboid(point1e, point2e)
            polyhedroncorbel = AllplanGeo.Move( polyhedroncorbel, AllplanGeo.Vector3D(x_pnt, y_pnt, z_pnt))
            err, polyhedron = AllplanGeo.MakeUnion(polyhedron, polyhedroncorbel)
                    
                
        # corbel landing-left: right side   
        if self.addlandingleftcorbelright  == True:
            point1e = AllplanGeo.Point3D(0, 0, 0) 
            point2e = AllplanGeo.Point3D(self.landing_left_length, self.addlandingleftcorbelrightwidth, self.addlandingleftcorbelrightheight)

            x_pnt = 0

            y_pnt = - self.addlandingleftcorbelrightwidth
            if self.addlandingleft == 1:
                y_pnt = y_pnt - self.addlandingleftlengthright

            z_pnt = - self.addlandingleftcorbelrightheight
            
            polyhedroncorbel = AllplanGeo.Polyhedron3D.CreateCuboid(point1e, point2e)
            polyhedroncorbel = AllplanGeo.Move( polyhedroncorbel, AllplanGeo.Vector3D(x_pnt, y_pnt, z_pnt))
            err, polyhedron = AllplanGeo.MakeUnion(polyhedron, polyhedroncorbel)
            
 
        # support landing-left: left side 
        if self.addlandingleftsupportleft  == True:

            #top
            if self.addlandingleftsupportlefttopuse  == True:
                point1e = AllplanGeo.Point3D(0, 0, 0) 
                point2e = AllplanGeo.Point3D(self.addlandingleftsupportleftlengthtop, self.addlandingleftsupportleftwidthtop, self.addlandingleftsupportleftheighttop)

                x_pnt = self.addlandingleftsupportleftoffsettop 

                y_pnt = self.flightstair_width - self.addlandingleftsupportleftwidthtop
                if self.addlandingleft == 1:
                    y_pnt = y_pnt + self.addlandingleftlengthleft

                z_pnt = - self.addlandingleftsupportleftheighttop
            
                polyhedroncorbel = AllplanGeo.Polyhedron3D.CreateCuboid(point1e, point2e)
                polyhedroncorbel = AllplanGeo.Move( polyhedroncorbel, AllplanGeo.Vector3D(x_pnt, y_pnt, z_pnt))
                err, polyhedron = AllplanGeo.MakeSubtraction(polyhedron, polyhedroncorbel)

            #bottom
            if self.addlandingleftsupportleftbottomuse  == True:
                point1e = AllplanGeo.Point3D(0, 0, 0) 
                point2e = AllplanGeo.Point3D(self.addlandingleftsupportleftlengthbottom, self.addlandingleftsupportleftwidthbottom, self.addlandingleftsupportleftheightbottom)

                x_pnt = self.addlandingleftsupportleftoffsetbottom

                y_pnt = self.flightstair_width - self.addlandingleftsupportleftwidthbottom
                if self.addlandingleft == 1:
                    y_pnt = y_pnt + self.addlandingleftlengthleft

                z_pnt =  - self.landing_left_thickness
            
                polyhedroncorbel = AllplanGeo.Polyhedron3D.CreateCuboid(point1e, point2e)
                polyhedroncorbel = AllplanGeo.Move( polyhedroncorbel, AllplanGeo.Vector3D(x_pnt, y_pnt, z_pnt))
                err, polyhedron = AllplanGeo.MakeSubtraction(polyhedron, polyhedroncorbel)
                       
        # support landing-left: right side         
        if self.addlandingleftsupportright  == True:

            #top
            if self.addlandingleftsupportrighttopuse  == True:
                point1e = AllplanGeo.Point3D(0, 0, 0) 
                point2e = AllplanGeo.Point3D(self.addlandingleftsupportrightlengthtop, self.addlandingleftsupportrightwidthtop, self.addlandingleftsupportrightheighttop)
            
                x_pnt = self.addlandingleftsupportrightoffsettop

                y_pnt = 0
                if self.addlandingleft == 1:
                    y_pnt = y_pnt - self.addlandingleftlengthright

                z_pnt =  - self.addlandingleftsupportrightheighttop
                        
                polyhedroncorbel = AllplanGeo.Polyhedron3D.CreateCuboid(point1e, point2e)
                polyhedroncorbel = AllplanGeo.Move( polyhedroncorbel, AllplanGeo.Vector3D(x_pnt, y_pnt, z_pnt))
                err, polyhedron = AllplanGeo.MakeSubtraction(polyhedron, polyhedroncorbel)

            #bottom
            if self.addlandingleftsupportrightbottomuse  == True:
                point1e = AllplanGeo.Point3D(0, 0, 0) 
                point2e = AllplanGeo.Point3D(self.addlandingleftsupportrightlengthbottom, self.addlandingleftsupportrightwidthbottom, self.addlandingleftsupportrightheightbottom)
            
                x_pnt = self.addlandingleftsupportrightoffsetbottom

                y_pnt = 0
                if self.addlandingleft == 1:
                    y_pnt = y_pnt - self.addlandingleftlengthright

                z_pnt =  - self.landing_left_thickness
                        
                polyhedroncorbel = AllplanGeo.Polyhedron3D.CreateCuboid(point1e, point2e)
                polyhedroncorbel = AllplanGeo.Move( polyhedroncorbel, AllplanGeo.Vector3D(x_pnt, y_pnt, z_pnt))
                err, polyhedron = AllplanGeo.MakeSubtraction(polyhedron, polyhedroncorbel)
                
                                  
        # podestal - increase step out?
        if self.supporttype_right == 0 and self.addlandingright == True:   
            if self.addlandingrightlengthleft > 0.:
                point1e = AllplanGeo.Point3D(0, 0, 0) 
                point2e = AllplanGeo.Point3D(self.landing_right_length, self.addlandingrightlengthleft, self.landing_right_thickness)

                x_pnt = self.landing_left_length + ( self.step_count * self.step_width ) - self.step_width
                y_pnt = self.flightstair_width

                if self.step_count == 1:
                    z_pnt = self.step_height - self.landing_right_thickness 
                else:
                    z_pnt = ( (self.step_count - 2) * self.step_height + self.step_height_f + self.step_height_l) - self.landing_right_thickness 

                polyhedronaddlandingleft = AllplanGeo.Polyhedron3D.CreateCuboid(point1e, point2e)              
                polyhedronaddlandingleft = AllplanGeo.Move( polyhedronaddlandingleft, AllplanGeo.Vector3D(x_pnt, y_pnt, z_pnt))             
                err, polyhedron = AllplanGeo.MakeUnion(polyhedron, polyhedronaddlandingleft)  
                
            if self.addlandingrightlengthleft < 0.:
                point1e = AllplanGeo.Point3D(0, 0, 0) 
                point2e = AllplanGeo.Point3D(self.landing_right_length, self.addlandingrightlengthleft * (-1), self.landing_right_thickness)
                
                x_pnt = self.landing_left_length + ( self.step_count * self.step_width ) - self.step_width
                y_pnt = self.flightstair_width + self.addlandingrightlengthleft 

                if self.step_count == 1:
                    z_pnt = self.step_height- self.landing_right_thickness 
                else:
                    z_pnt = ( (self.step_count - 2) * self.step_height + self.step_height_f + self.step_height_l) - self.landing_right_thickness 

                polyhedronaddlandingleft = AllplanGeo.Polyhedron3D.CreateCuboid(point1e, point2e)
                polyhedronaddlandingleft = AllplanGeo.Move( polyhedronaddlandingleft, AllplanGeo.Vector3D(x_pnt, y_pnt, z_pnt))
                err, polyhedron = AllplanGeo.MakeSubtraction(polyhedron, polyhedronaddlandingleft)  

            if self.addlandingrightlengthright > 0.:
                point1e = AllplanGeo.Point3D(0, 0, 0) 
                point2e = AllplanGeo.Point3D(self.landing_right_length, self.addlandingrightlengthright, self.landing_right_thickness)
                
                x_pnt = self.landing_left_length + ( self.step_count * self.step_width ) - self.step_width
                y_pnt = - self.addlandingrightlengthright

                if self.step_count == 1:
                    z_pnt = self.step_height - self.landing_right_thickness 
                else:
                    z_pnt = ( (self.step_count - 2) * self.step_height + self.step_height_f + self.step_height_l) - self.landing_right_thickness 

                polyhedronaddlandingright = AllplanGeo.Polyhedron3D.CreateCuboid(point1e, point2e)
                polyhedronaddlandingright = AllplanGeo.Move( polyhedronaddlandingright, AllplanGeo.Vector3D(x_pnt, y_pnt, z_pnt))
                err, polyhedron = AllplanGeo.MakeUnion(polyhedron, polyhedronaddlandingright)  
                
            if self.addlandingrightlengthright < 0.:
                point1e = AllplanGeo.Point3D(0, 0, 0) 
                point2e = AllplanGeo.Point3D(self.landing_right_length, self.addlandingrightlengthright * (-1), self.landing_right_thickness)
                
                x_pnt = self.landing_left_length + ( self.step_count * self.step_width ) - self.step_width
                y_pnt = 0

                if self.step_count == 1:
                    z_pnt = self.step_height - self.landing_right_thickness 
                else:
                    z_pnt = ( (self.step_count - 2) * self.step_height + self.step_height_f + self.step_height_l) - self.landing_right_thickness 

                polyhedronaddlandingright = AllplanGeo.Polyhedron3D.CreateCuboid(point1e, point2e)
                polyhedronaddlandingright = AllplanGeo.Move( polyhedronaddlandingright, AllplanGeo.Vector3D(x_pnt, y_pnt, z_pnt))
                err, polyhedron = AllplanGeo.MakeSubtraction(polyhedron, polyhedronaddlandingright)  

                
        # landing-right side (step-out): corbel or support
        # corbel landing-right: left side 
        if self.addlandingrightcorbelleft  == True:
            point1e = AllplanGeo.Point3D(0, 0, 0) 
            point2e = AllplanGeo.Point3D(self.landing_right_length, self.addlandingrightcorbelleftwidth, self.addlandingrightcorbelleftheight)            
               
            x_pnt = self.landing_left_length + ( self.step_count * self.step_width ) - self.step_width

            y_pnt = self.flightstair_width 
            if self.addlandingright == 1:
                y_pnt = y_pnt + self.addlandingrightlengthleft

            if self.step_count == 1:
                z_pnt = self.step_height - self.addlandingrightcorbelleftheight 
            else:
                z_pnt = ( (self.step_count - 2) * self.step_height + self.step_height_f + self.step_height_l) - self.addlandingrightcorbelleftheight 

            polyhedroncorbel = AllplanGeo.Polyhedron3D.CreateCuboid(point1e, point2e)
            polyhedroncorbel = AllplanGeo.Move( polyhedroncorbel, AllplanGeo.Vector3D(x_pnt, y_pnt, z_pnt))
            err, polyhedron = AllplanGeo.MakeUnion(polyhedron, polyhedroncorbel)
           
           
        #corbel landing-right: right side 
        if self.addlandingrightcorbelright  == True:
            point1e = AllplanGeo.Point3D(0, 0, 0) 
            point2e = AllplanGeo.Point3D(self.landing_right_length, self.addlandingrightcorbelrightwidth, self.addlandingrightcorbelrightheight)
   
            x_pnt = self.landing_left_length + ( self.step_count * self.step_width ) - self.step_width
            
            y_pnt = - self.addlandingrightcorbelrightwidth 
            if self.addlandingright == 1:
                y_pnt = y_pnt - self.addlandingrightlengthright   

            if self.step_count == 1:
                z_pnt = self.step_height - self.addlandingrightcorbelrightheight 
            else:
                z_pnt = ( (self.step_count - 2) * self.step_height + self.step_height_f + self.step_height_l) - self.addlandingrightcorbelrightheight             
            
            polyhedroncorbel = AllplanGeo.Polyhedron3D.CreateCuboid(point1e, point2e)
            polyhedroncorbel = AllplanGeo.Move( polyhedroncorbel, AllplanGeo.Vector3D(x_pnt, y_pnt, z_pnt))
            err, polyhedron = AllplanGeo.MakeUnion(polyhedron, polyhedroncorbel)
  
        # support landing-right: left side 
        if self.addlandingrightsupportleft  == True:

            #top
            if self.addlandingrightsupportlefttopuse  == True:
                point1e = AllplanGeo.Point3D(0, 0, 0) 
                point2e = AllplanGeo.Point3D(self.addlandingrightsupportleftlengthtop, self.addlandingrightsupportleftwidthtop, self.addlandingrightsupportleftheighttop)
              
                x_pnt = self.landing_left_length + ( self.step_count * self.step_width ) - self.step_width + self.landing_right_length - self.addlandingrightsupportleftoffsettop - self.addlandingrightsupportleftlengthtop

                y_pnt = self.flightstair_width - self.addlandingrightsupportleftwidthtop
                if self.addlandingright == 1:
                    y_pnt = y_pnt + self.addlandingrightlengthleft

                if self.step_count == 1:
                    z_pnt = self.step_height - self.addlandingrightsupportleftheighttop 
                else:
                    z_pnt = ( (self.step_count - 2) * self.step_height + self.step_height_f + self.step_height_l) - self.addlandingrightsupportleftheighttop 
           
                polyhedroncorbel = AllplanGeo.Polyhedron3D.CreateCuboid(point1e, point2e)
                polyhedroncorbel = AllplanGeo.Move( polyhedroncorbel, AllplanGeo.Vector3D(x_pnt, y_pnt, z_pnt))
                err, polyhedron = AllplanGeo.MakeSubtraction(polyhedron, polyhedroncorbel)

            #bottom
            if self.addlandingrightsupportleftbottomuse  == True:
                point1e = AllplanGeo.Point3D(0, 0, 0) 
                point2e = AllplanGeo.Point3D(self.addlandingrightsupportleftlengthbottom, self.addlandingrightsupportleftwidthbottom, self.addlandingrightsupportleftheightbottom)
              
                x_pnt = self.landing_left_length + ( self.step_count * self.step_width ) - self.step_width + self.landing_right_length - self.addlandingrightsupportleftoffsetbottom - self.addlandingrightsupportleftlengthbottom

                y_pnt = self.flightstair_width - self.addlandingrightsupportleftwidthbottom
                if self.addlandingright == 1:
                    y_pnt = y_pnt + self.addlandingrightlengthleft

                if self.step_count == 1:
                    z_pnt = self.step_height - self.landing_right_thickness 
                else:
                    z_pnt = ( (self.step_count - 2) * self.step_height + self.step_height_f + self.step_height_l) - self.landing_right_thickness 
           
                polyhedroncorbel = AllplanGeo.Polyhedron3D.CreateCuboid(point1e, point2e)
                polyhedroncorbel = AllplanGeo.Move( polyhedroncorbel, AllplanGeo.Vector3D(x_pnt, y_pnt, z_pnt))
                err, polyhedron = AllplanGeo.MakeSubtraction(polyhedron, polyhedroncorbel)
                 
  
        # support landing-right: right side
        if self.addlandingrightsupportright  == True:    
            
            #top
            if self.addlandingrightsupportrighttopuse  == True:                
                point1e = AllplanGeo.Point3D(0, 0, 0) 
                point2e = AllplanGeo.Point3D(self.addlandingrightsupportrightlengthtop, self.addlandingrightsupportrightwidthtop, self.addlandingrightsupportrightheighttop)
            
                x_pnt = self.landing_left_length + ( self.step_count * self.step_width ) - self.step_width + self.landing_right_length - self.addlandingrightsupportrightoffsettop - self.addlandingrightsupportrightlengthtop

                y_pnt = 0
                if self.addlandingright == 1:
                    y_pnt = y_pnt - self.addlandingrightlengthright

                if self.step_count == 1:
                    z_pnt = self.step_height - self.addlandingrightsupportrightheighttop 
                else:
                    z_pnt = ( (self.step_count - 2) * self.step_height + self.step_height_f + self.step_height_l) - self.addlandingrightsupportrightheighttop 
            
                polyhedroncorbel = AllplanGeo.Polyhedron3D.CreateCuboid(point1e, point2e)
                polyhedroncorbel = AllplanGeo.Move( polyhedroncorbel, AllplanGeo.Vector3D(x_pnt, y_pnt, z_pnt))
                err, polyhedron = AllplanGeo.MakeSubtraction(polyhedron, polyhedroncorbel)
  
            #bottom
            if self.addlandingrightsupportrightbottomuse  == True:
                point1e = AllplanGeo.Point3D(0, 0, 0) 
                point2e = AllplanGeo.Point3D(self.addlandingrightsupportrightlengthbottom, self.addlandingrightsupportrightwidthbottom, self.addlandingrightsupportrightheightbottom)
            
                x_pnt = self.landing_left_length + ( self.step_count * self.step_width ) - self.step_width + self.landing_right_length - self.addlandingrightsupportrightoffsetbottom - self.addlandingrightsupportrightlengthbottom

                y_pnt = 0
                if self.addlandingright == 1:
                    y_pnt = y_pnt - self.addlandingrightlengthright

                if self.step_count == 1:
                    z_pnt = self.step_height - self.landing_right_thickness 
                else:
                    z_pnt = ( (self.step_count - 2) * self.step_height + self.step_height_f + self.step_height_l) - self.landing_right_thickness 
            
                polyhedroncorbel = AllplanGeo.Polyhedron3D.CreateCuboid(point1e, point2e)
                polyhedroncorbel = AllplanGeo.Move( polyhedroncorbel, AllplanGeo.Vector3D(x_pnt, y_pnt, z_pnt))
                err, polyhedron = AllplanGeo.MakeSubtraction(polyhedron, polyhedroncorbel)

        self.m_model_ele_list = [AllplanBasisElements.ModelElement3D(com_prop, polyhedron)]

        #stair slope angle
        diff_pkt = pnt_bot_3 - pnt_bot_2

        if diff_pkt.X < 0.1: diff_pkt.X = 0.1
        stair_angle_diff = (diff_pkt.Y / diff_pkt.X) 
        stair_angle = math.degrees( math.atan(stair_angle_diff) )
        build_ele_list[0].Flightstair_Angle.value = stair_angle

        """
           The geometry expansion must get the following lines
                                           L10
                                |--------------------
                            L12 |L11            L8  |L9
                            -----                ----
                            |                    |L7
                                    /-------------
                                   /     L6
                                  /
                                 /
                  L0     |--    /L5
              -----------|     /
           L1 | L2            /
              ----           /
                 |L3        /
                 ----------/
                     L4
        """
        
        #----------------- Sides for the reinforcement calculation

        self.geo_points = [pnt_top_2, 
                           pnt_top_1, 
                           pnt_sup_left_1, 
                           pnt_sup_left_2,
                           pnt_bot_1, 
                           pnt_bot_2,
                           pnt_bot_3, 
                           pnt_bot_4,
                           pnt_sup_right_2, 
                           pnt_sup_right_1, 
                           pnt_top_4,
                           pnt_top_3 - AllplanGeo.Point2D(step_size.X, 0),
                           pnt_top_3 - AllplanGeo.Point2D(step_size.X, 0) - \
                           AllplanGeo.Point2D(0, self.step_height_l)]

        if self.supporttype_left == 0 and self.substructure == True:
            self.geo_points[5] = pnt_bot_21

        
        # calculation for areas: stinger
        self.area_polygon = AllplanGeo.Polygon2DList()
        self.area_polygon = self.geo_points 

        hlp_pnt = AllplanGeo.Point2D()
        hlp_pnt = self.area_polygon[12] + AllplanGeo.Point2D()

        for isteps in range (1,self.step_count):
            hlp_pnt = hlp_pnt + AllplanGeo.Point2D()
            hlp_pnt.X = hlp_pnt.X - self.step_width 
            self.area_polygon.append(hlp_pnt)
            
            hlp_pnt = hlp_pnt + AllplanGeo.Point2D()
            hlp_pnt.Y = hlp_pnt.Y - self.step_height
            self.area_polygon.append(hlp_pnt)
          
        area_stinger = 0.
        for index in range(0, len(self.area_polygon) -1 ):
           area_stinger = area_stinger + self.area_polygon[index].Y * (self.area_polygon[index - 1].X - self.area_polygon[index + 1].X)

#        area_stinger = area_stinger / 2.
        build_ele_list[0].AreaStinger.value = area_stinger 

        #landing - left
        landig_left_area =  ( pnt_top_2.X - pnt_top_1.X ) * self.flightstair_width
        build_ele_list[0].LandigLeftArea.value = landig_left_area

        #landing - right
        landig_right_area =  ( pnt_top_4.X - ( pnt_top_3.X - step_size.X )) * self.flightstair_width
        build_ele_list[0].LandigRightArea.value = landig_right_area

        #bottom side
        bottom_side_area =( ( pnt_bot_2.X - pnt_bot_1.X ) + ( pnt_bot_4.X - pnt_bot_3.X ) + math.sqrt( (pnt_bot_3.X - pnt_bot_2.X) ** 2 + (pnt_bot_3.Y - pnt_bot_2.Y) ** 2 ) ) * self.flightstair_width
        build_ele_list[0].BottomSideArea.value = bottom_side_area

        #tread
        tread_area = self.step_width * ( self.step_count - 1) * self.flightstair_width
        build_ele_list[0].TreadArea.value = tread_area         

        #riser
        riser_area = ( self.step_height_f + self.step_height_l + ( self.step_count - 2) * self.step_height ) * self.flightstair_width
        build_ele_list[0].RiserArea.value = riser_area           

                        
        """
        Create the element handles
        """
        #Stair_LandingLeftLength_Handle
        #allowed refpoint_position
        if self.refpoint == 1:      #top-left                                                         
            ref_point_handle_x = pnt_top_2.X              
            ref_point_handle_y = - self.flightstair_width  
            ref_point_handle_z = pnt_top_2.Y              
 
            ref_point_handle_t_x = 0                     
            ref_point_handle_t_y = ref_point_handle_y      
            ref_point_handle_t_z = ref_point_handle_z    

            fact_handle = 1.0

        elif self.refpoint == 2:    #top-center                                              
            pass

        elif self.refpoint == 3:    #top-right                                              
            ref_point_handle_x = pnt_top_2.X
            ref_point_handle_y = self.flightstair_width
            ref_point_handle_z = pnt_top_2.Y 

            ref_point_handle_t_x = 0
            ref_point_handle_t_y = ref_point_handle_y
            ref_point_handle_t_z = ref_point_handle_z

            fact_handle = 1.0 

        elif self.refpoint == 4:    #center-left                                              
            pass

        elif self.refpoint == 5:    #center-center  
            pass

        elif self.refpoint == 6:    #center-right                                            
            pass

        elif self.refpoint == 7:    #bottom-left                                           
            ref_point_handle_x = pnt_top_2.X
            ref_point_handle_y = - self.flightstair_width
            ref_point_handle_z = self.landing_left_thickness

            ref_point_handle_t_x = 0
            ref_point_handle_t_y = ref_point_handle_y
            ref_point_handle_t_z = ref_point_handle_z

            fact_handle = 1.0 

        elif self.refpoint == 8:    #bottom-center                                          
            pass

        elif self.refpoint == 9:    #bottom-right                                           
            ref_point_handle_x = pnt_top_2.X
            ref_point_handle_y = self.flightstair_width
            ref_point_handle_z = self.landing_left_thickness 

            ref_point_handle_t_x = 0
            ref_point_handle_t_y = ref_point_handle_y
            ref_point_handle_t_z = ref_point_handle_z

            fact_handle = 1.0 
        else:                       #default:top-left
            ref_point_handle_x = pnt_top_2.X
            ref_point_handle_y = - self.flightstair_width
            ref_point_handle_z = pnt_top_2.Y 

            fact_handle = 1.0 

            ref_point_handle_t_x = 0
            ref_point_handle_t_y = ref_point_handle_y
            ref_point_handle_t_z = ref_point_handle_z


                     
        handle_tmp = HandleProperties("Stair_LandingLeftLength_Handle",
                                       AllplanGeo.Point3D(ref_point_handle_x , ref_point_handle_y, ref_point_handle_z), 
                                       AllplanGeo.Point3D(ref_point_handle_t_x, ref_point_handle_t_y,  ref_point_handle_t_z),
                                       [("LandingLeftLength", HandleDirection.point_dir)],
                                       HandleDirection.point_dir, True, fact_handle)   
                                
        handle_tmp = Select_Basics.transform_handle_refpoint(self, handle_tmp)

        self.m_handle_list.append(handle_tmp)
     

        #Stair_Run_Length_Handle
        #allowed refpoint_position
        if self.refpoint == 1:      #top-left                                                         
            ref_point_handle_x = pnt_top_3.X - self.step_width
            ref_point_handle_y = - self.flightstair_width
            ref_point_handle_z = pnt_top_3.Y 

            ref_point_handle_t_x = pnt_top_2.X
            ref_point_handle_t_y = - self.flightstair_width
            ref_point_handle_t_z = pnt_top_2.Y

            fact_handle = 1.0

        elif self.refpoint == 2:    #top-center                                              
            pass

        elif self.refpoint == 3:    #top-right                                              
            ref_point_handle_x = pnt_top_3.X - self.step_width
            ref_point_handle_y = self.flightstair_width
            ref_point_handle_z = pnt_top_3.Y 

            ref_point_handle_t_x = pnt_top_2.X
            ref_point_handle_t_y = self.flightstair_width
            ref_point_handle_t_z = pnt_top_2.Y

            fact_handle = 1.0

        elif self.refpoint == 4:    #center-left                                              
            pass

        elif self.refpoint == 5:    #center-center  
            pass

        elif self.refpoint == 6:    #center-right                                            
            pass

        elif self.refpoint == 7:    #bottom-left                                           
            ref_point_handle_x = pnt_top_3.X - self.step_width
            ref_point_handle_y = - self.flightstair_width
            ref_point_handle_z = pnt_top_3.Y + self.landing_left_thickness

            ref_point_handle_t_x = pnt_top_2.X
            ref_point_handle_t_y = - self.flightstair_width
            ref_point_handle_t_z = pnt_top_2.Y + self.landing_left_thickness

            fact_handle = 1.0

        elif self.refpoint == 8:    #bottom-center                                          
            pass

        elif self.refpoint == 9:    #bottom-right                                           
            ref_point_handle_x = pnt_top_3.X - self.step_width
            ref_point_handle_y = self.flightstair_width
            ref_point_handle_z = pnt_top_3.Y + self.landing_left_thickness

            ref_point_handle_t_x = pnt_top_2.X
            ref_point_handle_t_y = self.flightstair_width
            ref_point_handle_t_z = pnt_top_2.Y + self.landing_left_thickness

            fact_handle = 1.0

        else:                       #default:top-left
            ref_point_handle_x = pnt_top_3.X - self.step_width
            ref_point_handle_y = - self.flightstair_width
            ref_point_handle_z = pnt_top_3.Y 

            ref_point_handle_t_x = pnt_top_2.X
            ref_point_handle_t_y = - self.flightstair_width
            ref_point_handle_t_z = pnt_top_2.Y

            fact_handle = 1.0


        if self.step_count > 1: 
            handle_tmp = HandleProperties("Stair_Run_Length_Handle",
                                           AllplanGeo.Point3D(ref_point_handle_x, ref_point_handle_y, ref_point_handle_z), 
                                           AllplanGeo.Point3D(ref_point_handle_t_x, ref_point_handle_t_y,  ref_point_handle_t_z),
                                           [],
                                           HandleDirection.xz_dir)       

            handle_tmp = Select_Basics.transform_handle_refpoint(self, handle_tmp)

            self.m_handle_list.append(handle_tmp)  


        #Stair_LandingRightLength_Handle
        #allowed refpoint_position
        if self.refpoint == 1:      #top-left                                                         
            ref_point_handle_x = pnt_top_4.X 
            ref_point_handle_y = - self.flightstair_width
            ref_point_handle_z = pnt_top_4.Y

            ref_point_handle_t_x = pnt_top_3.X - step_size.X
            ref_point_handle_t_y = - self.flightstair_width
            ref_point_handle_t_z = pnt_top_3.Y

            fact_handle = 1.0

        elif self.refpoint == 2:    #top-center                                              
            pass

        elif self.refpoint == 3:    #top-right                                              
            ref_point_handle_x = pnt_top_4.X
            ref_point_handle_y = self.flightstair_width
            ref_point_handle_z = pnt_top_4.Y

            ref_point_handle_t_x = pnt_top_3.X - step_size.X
            ref_point_handle_t_y = self.flightstair_width
            ref_point_handle_t_z = pnt_top_3.Y

            fact_handle = 1.0

        elif self.refpoint == 4:    #center-left                                              
            pass

        elif self.refpoint == 5:    #center-center  
            pass

        elif self.refpoint == 6:    #center-right                                            
            pass

        elif self.refpoint == 7:    #bottom-left                                           
            ref_point_handle_x = pnt_top_4.X 
            ref_point_handle_y = - self.flightstair_width
            ref_point_handle_z = pnt_top_4.Y + self.landing_right_thickness

            ref_point_handle_t_x = pnt_top_3.X - step_size.X
            ref_point_handle_t_y = - self.flightstair_width
            ref_point_handle_t_z = pnt_top_3.Y + self.landing_right_thickness

            fact_handle = 1.0

        elif self.refpoint == 8:    #bottom-center                                          
            pass

        elif self.refpoint == 9:    #bottom-right                                           
            ref_point_handle_x = pnt_top_4.X 
            ref_point_handle_y = self.flightstair_width
            ref_point_handle_z = pnt_top_4.Y + self.landing_right_thickness

            ref_point_handle_t_x = pnt_top_3.X - step_size.X
            ref_point_handle_t_y = self.flightstair_width
            ref_point_handle_t_z = pnt_top_3.Y + self.landing_right_thickness

            fact_handle = 1.0

        else:                       #default:top-left
            ref_point_handle_x = pnt_top_4.X 
            ref_point_handle_y = - self.flightstair_width
            ref_point_handle_z = pnt_top_4.Y

            ref_point_handle_t_x = pnt_top_3.X - step_size.X
            ref_point_handle_t_y = - self.flightstair_width
            ref_point_handle_t_z = pnt_top_3.Y

            fact_handle = 1.0
               
        handle_tmp = HandleProperties("Stair_LandingRightLength_Handle",
                                       AllplanGeo.Point3D(ref_point_handle_x, ref_point_handle_y, ref_point_handle_z), 
                                       AllplanGeo.Point3D(ref_point_handle_t_x, ref_point_handle_t_y, ref_point_handle_t_z),
                                       [("LandingRightLength", HandleDirection.point_dir)],
                                       HandleDirection.point_dir, True, fact_handle)   
                                       
        handle_tmp = Select_Basics.transform_handle_refpoint(self, handle_tmp)

        self.m_handle_list.append(handle_tmp)
  

        #Stairs_Width_Handle
        #allowed refpoint_position
        if self.refpoint == 1:      #top-left                                                         
            ref_point_handle_x = (pnt_top_3.X - step_size.X + pnt_top_4.X) / 2
            ref_point_handle_y = - self.flightstair_width
            ref_point_handle_z = (pnt_top_3.Y + pnt_top_4.Y) / 2 

            ref_point_handle_t_x = (pnt_top_3.X - step_size.X + pnt_top_4.X) / 2
            ref_point_handle_t_y = 0.
            ref_point_handle_t_z = (pnt_top_3.Y + pnt_top_4.Y) / 2 

            fact_handle = 1.0

        elif self.refpoint == 2:    #top-center                                              
            pass

        elif self.refpoint == 3:    #top-right                                              
            ref_point_handle_x = (pnt_top_3.X - step_size.X + pnt_top_4.X) / 2
            ref_point_handle_y = self.flightstair_width
            ref_point_handle_z = (pnt_top_3.Y + pnt_top_4.Y) / 2 

            ref_point_handle_t_x = (pnt_top_3.X - step_size.X + pnt_top_4.X) / 2
            ref_point_handle_t_y = 0.
            ref_point_handle_t_z = (pnt_top_3.Y + pnt_top_4.Y) / 2 

            fact_handle = 1.0 

        elif self.refpoint == 4:    #center-left                                              
            pass

        elif self.refpoint == 5:    #center-center  
            pass

        elif self.refpoint == 6:    #center-right                                            
            pass

        elif self.refpoint == 7:    #bottom-left                                           
            ref_point_handle_x = (pnt_top_3.X - step_size.X + pnt_top_4.X) / 2
            ref_point_handle_y = - self.flightstair_width
            ref_point_handle_z = (pnt_top_3.Y + pnt_top_4.Y) / 2 + self.landing_right_thickness

            ref_point_handle_t_x = (pnt_top_3.X - step_size.X + pnt_top_4.X) / 2
            ref_point_handle_t_y = 0.
            ref_point_handle_t_z = (pnt_top_3.Y + pnt_top_4.Y) / 2 + self.landing_right_thickness

            fact_handle = 1.0

        elif self.refpoint == 8:    #bottom-center                                          
            pass

        elif self.refpoint == 9:    #bottom-right                                           
            ref_point_handle_x = (pnt_top_3.X - step_size.X + pnt_top_4.X) / 2
            ref_point_handle_y = self.flightstair_width
            ref_point_handle_z = (pnt_top_3.Y + pnt_top_4.Y) / 2 + self.landing_right_thickness

            ref_point_handle_t_x = (pnt_top_3.X - step_size.X + pnt_top_4.X) / 2
            ref_point_handle_t_y = 0.
            ref_point_handle_t_z = (pnt_top_3.Y + pnt_top_4.Y) / 2 + self.landing_right_thickness

            fact_handle = 1.0

        else:                       #default:top-left
            ref_point_handle_x = (pnt_top_3.X - step_size.X + pnt_top_4.X) / 2
            ref_point_handle_y = - self.flightstair_width
            ref_point_handle_z = (pnt_top_3.Y + pnt_top_4.Y) / 2 

            ref_point_handle_t_x = (pnt_top_3.X - step_size.X + pnt_top_4.X) / 2
            ref_point_handle_t_y = 0.
            ref_point_handle_t_z = (pnt_top_3.Y + pnt_top_4.Y) / 2 

            fact_handle = 1.0
               
        handle_tmp = HandleProperties("Stairs_Width_Handle",
                                       AllplanGeo.Point3D(ref_point_handle_x, ref_point_handle_y, ref_point_handle_z), 
                                       AllplanGeo.Point3D(ref_point_handle_t_x, ref_point_handle_t_y, ref_point_handle_t_z),
                                       [("FlightStairWidth", HandleDirection.point_dir)],
                                       HandleDirection.point_dir, True, fact_handle)   

        handle_tmp = Select_Basics.transform_handle_refpoint(self, handle_tmp)

        self.m_handle_list.append(handle_tmp)


        #Stairs_Flight_Handle
        #allowed refpoint_position
        if self.refpoint == 1:      #top-left                                                         
            ref_point_handle_x = pnt_top_2.X
            ref_point_handle_y = 0
            ref_point_handle_z = 0

            ref_point_handle_t_x =  0
            ref_point_handle_t_y = 0
            ref_point_handle_t_z = 0

            fact_handle = 1.0

        elif self.refpoint == 2:    #top-center                                              
            pass

        elif self.refpoint == 3:    #top-right                                              
            ref_point_handle_x = pnt_top_2.X
            ref_point_handle_y = 0
            ref_point_handle_z = 0

            ref_point_handle_t_x =  0
            ref_point_handle_t_y = 0
            ref_point_handle_t_z = 0
            fact_handle = 1.0 

        elif self.refpoint == 4:    #center-left                                              
            pass

        elif self.refpoint == 5:    #center-center  
            pass

        elif self.refpoint == 6:    #center-right                                            
            pass

        elif self.refpoint == 7:    #bottom-left                                           
            ref_point_handle_x = pnt_top_2.X
            ref_point_handle_y = 0
            ref_point_handle_z = self.landing_left_thickness

            ref_point_handle_t_x =  0
            ref_point_handle_t_y = 0
            ref_point_handle_t_z = self.landing_left_thickness

            fact_handle = 1.0

        elif self.refpoint == 8:    #bottom-center                                          
            pass

        elif self.refpoint == 9:    #bottom-right                                           
            ref_point_handle_x = pnt_top_2.X
            ref_point_handle_y = 0
            ref_point_handle_z = self.landing_left_thickness

            ref_point_handle_t_x =  0
            ref_point_handle_t_y = 0
            ref_point_handle_t_z = self.landing_left_thickness

            fact_handle = 1.0

        else:                       #default:top-left
            ref_point_handle_x = (pnt_top_3.X - step_size.X + pnt_top_4.X) / 2
            ref_point_handle_y = - self.flightstair_width
            ref_point_handle_z = (pnt_top_3.Y + pnt_top_4.Y) / 2 

            ref_point_handle_t_x = (pnt_top_3.X - step_size.X + pnt_top_4.X) / 2
            ref_point_handle_t_y = 0.
            ref_point_handle_t_z = (pnt_top_3.Y + pnt_top_4.Y) / 2 

            fact_handle = 1.0
             
        handle_tmp = HandleProperties("Stairs_Flight_Handle",
                                       AllplanGeo.Point3D(ref_point_handle_x, ref_point_handle_y, ref_point_handle_z), 
                                       AllplanGeo.Point3D(ref_point_handle_t_x, ref_point_handle_t_y, ref_point_handle_t_z),
                                       [],
                                       HandleDirection.point_dir, True, fact_handle)   
                                    
        handle_tmp = Select_Basics.transform_handle_refpoint(self, handle_tmp)

        self.m_handle_list.append(handle_tmp)


        #handle in rotaton: gamma
        #fixpointposition
        if self.refpoint == 1:      #top-left                                                         
            ref_point_handle_x = pnt_top_4.X
            ref_point_handle_y = 0
            ref_point_handle_z = pnt_top_4.Y

            ref_point_handle_t_x = 0
            ref_point_handle_t_y = 0 
            ref_point_handle_t_z = pnt_top_4.Y

        elif self.refpoint == 2:    #top-center                                              
            pass

        elif self.refpoint == 3:    #top-right                                               
            ref_point_handle_x = pnt_top_4.X
            ref_point_handle_y = 0.
            ref_point_handle_z = pnt_top_4.Y

            ref_point_handle_t_x = 0
            ref_point_handle_t_y = 0.
            ref_point_handle_t_z = pnt_top_4.Y

        elif self.refpoint == 4:    #center-left                                           
            pass

        elif self.refpoint == 5:    #center-center  
            pass

        elif self.refpoint == 6:    #center-right                                            
            pass

        elif self.refpoint == 7:    #bottom-left                                           
            ref_point_handle_x = pnt_top_4.X
            ref_point_handle_y = 0
            ref_point_handle_z = pnt_top_4.Y + self.landing_right_thickness

            ref_point_handle_t_x = 0
            ref_point_handle_t_y = 0 
            ref_point_handle_t_z = pnt_top_4.Y + self.landing_right_thickness

        elif self.refpoint == 8:    #bottom-center                                          
            pass

        elif self.refpoint == 9:    #bottom-right                                           
            ref_point_handle_x = pnt_top_4.X
            ref_point_handle_y = 0.
            ref_point_handle_z = pnt_top_4.Y + self.landing_right_thickness

            ref_point_handle_t_x = 0
            ref_point_handle_t_y = 0.
            ref_point_handle_t_z = pnt_top_4.Y + self.landing_right_thickness

        else:                       #default:top-left 
            ref_point_handle_x = pnt_top_4.X
            ref_point_handle_y = 0
            ref_point_handle_z = pnt_top_4.Y

            ref_point_handle_t_x = 0
            ref_point_handle_t_y = 0 
            ref_point_handle_t_z = pnt_top_4.Y

        ref_point_handle_t_x = ref_point_handle_t_x + self.bench_offset_refpkt_x
        ref_point_handle_t_y = ref_point_handle_t_y + self.bench_offset_refpkt_y
        ref_point_handle_t_z = ref_point_handle_t_z + self.bench_offset_refpkt_z

        # handle: rotation-gamma              
        handle_tmp  =  HandleProperties("Handle_rot",
                                         AllplanGeo.Point3D(ref_point_handle_x, ref_point_handle_y, ref_point_handle_z),                                           
                                         AllplanGeo.Point3D(ref_point_handle_t_x,ref_point_handle_t_y, ref_point_handle_t_z),                                                                               
                                         [("Angle_z", HandleDirection.angle)], 
                                         HandleDirection.angle)

        handle_tmp = Select_Basics.transform_handle_refpoint(self, handle_tmp)

        self.m_handle_list.append(handle_tmp)

        return True



    def create_reinforcement(self, build_ele_list):
        """
        Create the reinforcement
        """

        stairs_width = self.flightstair_width
        steel_grade = self.steel_grade

        build_ele = build_ele_list[2]        
        param_dict = build_ele.get_parameter_dict()

        param_dict["points"] = self.geo_points
  
        position = 1
        bending_roller = 4

        concrete_cover_props = ConcreteCoverProperties.top_bottom(build_ele.ConcreteCoverTop.value,
                                                                  build_ele.ConcreteCoverBottom.value)


        #----------------- Create the reinforcement elements

        reinf_def_list = build_ele.get_reinforcement_definition_list()
        shape_place_util = BarShapePlacementUtil()

        param_dict["ShapePlaceUtil"] = shape_place_util

        for reinf_def in reinf_def_list:
            reinf_def.set_parameter_dictionary(param_dict)
            condition = reinf_def.get_attribute("Condition","True")

            if condition.find("is_shape_created") != -1:
                condition = condition.replace("is_shape_created","ShapePlaceUtil.is_shape_created")

            if condition.find("side_length") != -1:
                condition = condition.replace("side_length","ShapePlaceUtil.get_side_length")

            if not eval(condition, param_dict):
                reinf_def.set_parameter_dictionary(None)
                continue

            shape_name = reinf_def.get_attribute("ShapeName")
            diameter   = reinf_def.get_value("Diameter")
            distance   = reinf_def.get_value("Distance")
            count      = reinf_def.get_value("Count")
            reinf_id   = int(reinf_def.get_attribute("ReinfID", 0))
            mesh_type  = reinf_def.get_value("MeshType", "")

            #modification reinforcement shapes
            strfind = "_MCS"
            if shape_name.find(strfind) > 0:
                shape_name = shape_name.rstrip(strfind)

                shape_call = getattr(StairsShapeBuilder_MCS, "create_" + shape_name)

            else:
                shape_call = getattr(StairsShapeBuilder, "create_" + shape_name)

            reinf_type = reinf_def.get_value("ReinfType", 1)

            if reinf_type == 1:
                mesh_type = ""


            #----------------- Create the cross bars

            if shape_name == "cross_bar":
                concrete_cover_shape_start_end = reinf_def.get_value("ShapeCoverStartEnd")

                shape_props = ReinforcementShapeProperties.rebar(diameter, bending_roller, steel_grade, -1,
                                                                 AllplanReinf.BendingShapeType.LongitudinalBar)

                shape = shape_call(stairs_width, RotationAngles(0, 0, 0), shape_props,
                                   concrete_cover_shape_start_end)

                if shape.IsValid() is False:
                    reinf_def.set_parameter_dictionary(None)
                    continue

                placement_line_local, placement_cover_left, placement_cover_right = \
                    shape_place_util.get_placement(reinf_def, param_dict, diameter, RotationAngles(-90, 0, 0))

                start_place = placement_line_local.StartPoint
                end_place   = placement_line_local.EndPoint

                placement = reinf_def.get_attribute("Placement", "")

                if placement.find("in_corner") != -1:
                    start_pnt = AllplanGeo.Point3D(start_place.X, 0, start_place.Y)

                    shape.Move(AllplanGeo.Vector3D(start_pnt))
                    
                    self.m_model_ele_list.append(
                        AllplanReinf.BarPlacement(position, 1,
                                                  AllplanGeo.Vector3D(), start_pnt, start_pnt,
                                                  shape))

                elif count:
                    remove_count_start = reinf_def.get_value("RemoveCountStart")
                    remove_count_end   = reinf_def.get_value("RemoveCountEnd")

                    self.m_model_ele_list.append(create_linear_bar_placement_from_to_by_count(
                        position,
                        shape,
                        AllplanGeo.Point3D(start_place.X, 0, start_place.Y),
                        AllplanGeo.Point3D(end_place.X, 0, end_place.Y),
                        placement_cover_left,
                        placement_cover_right,
                        count,
                        True,
                        remove_count_start,
                        remove_count_end))

                else:
                    distance_rule = StartEndPlacementRule.AdditionalCover

                    distance_rule_str = reinf_def.get_attribute("DistanceRule", "")

                    if distance_rule_str == "AdaptDistance":
                        distance_rule = StartEndPlacementRule.AdaptDistance
                    if distance_rule_str == "AdditionalCoverLeft":
                        distance_rule = StartEndPlacementRule.AdditionalCoverLeft
                    if distance_rule_str == "AdditionalCoverRight":
                        distance_rule = StartEndPlacementRule.AdditionalCoverRight

                    if reinf_def.get_attribute("PlacementCoverLeft"):
                        placement_cover_left_in = reinf_def.get_value("PlacementCoverLeft")
                        if placement_cover_left < placement_cover_left_in:
                            placement_cover_left = placement_cover_left_in

                    if reinf_def.get_attribute("PlacementCoverRight"):
                        placement_cover_right_in = reinf_def.get_value("PlacementCoverRight")
                        if placement_cover_right < placement_cover_right_in:
                            placement_cover_right = placement_cover_right_in
                           
                    self.m_model_ele_list.append(create_linear_bar_placement_from_to_by_dist(
                        position,
                        shape,
                        AllplanGeo.Point3D(start_place.X, 0, start_place.Y),
                        AllplanGeo.Point3D(end_place.X, 0, end_place.Y),
                        placement_cover_left,
                        placement_cover_right,
                        distance,
                        distance_rule))


            #----------------- Create the shapes

            else:
                side_length_start     = reinf_def.get_value("SideLengthStart")
                side_length_end       = reinf_def.get_value("SideLengthEnd")
                placement_cover_left  = reinf_def.get_value("PlacementCoverLeft")
                placement_cover_right = reinf_def.get_value("PlacementCoverRight")

                shape_props = ReinforcementShapeProperties(diameter, self.bending_roller, steel_grade, -1,
                                                           AllplanReinf.BendingShapeType.Freeform,
                                                           mesh_type,
                                                           AllplanReinf.MeshBendingDirection.LongitudinalBars)


                if shape_name  == "stairs_shape_type_0_12_6_7" or           \
                   shape_name  == "stairs_shape_type_0_12_6_7_8_10_11" or   \
                   shape_name  == "stairs_shape_type_4_5_0_12" or           \
                   shape_name  == "stairs_shape_type_5_6_12_0" or           \
                   shape_name  == "stairs_shape_type_8_9_10_11_12_0" or     \
                   shape_name  == "stairs_shape_type_10_11_12_0" or         \
                   shape_name  == "stairs_shape_type_10_11_12_0_5_4" or     \
                   shape_name  == "stairs_shape_type_10_11_12_0_03_04" or   \
                   shape_name  == "stairs_shape_type_12_0" or               \
                   shape_name  == "stairs_shape_type_12_0_5_6" or           \
                   shape_name  == "stairs_shape_type_cross_top_10_11_0_1":

                   shape = shape_call(self.geo_points,RotationAngles(90, 0, 0),
                                      shape_props, concrete_cover_props,
                                      side_length_start, side_length_end,
                                      self.step_height_f, self.step_height_l, self.step_height, self.step_width)

                else:
                    shape = shape_call(self.geo_points,RotationAngles(90, 0, 0),
                                       shape_props, concrete_cover_props,
                                       side_length_start, side_length_end)

                if shape.IsValid() is True:
                    shape_place_util.add_shape(reinf_id, shape)

                if shape_name  == "stairs_shape_type_cross_bottom_4_5_6_7" :  #use only the shape - shape for dist.bars - bottom
                    pass

                elif shape_name  == "stairs_shape_type_cross_top_10_11_0_1" : #use only the shape - shape for dist.bars - top
                    pass

                else:
                    if reinf_type == 1: # bar

                        if count:
                        
                            self.m_model_ele_list.append(create_linear_bar_placement_from_to_by_count(
                                position,
                                shape,
                                AllplanGeo.Point3D(),
                                AllplanGeo.Point3D(0, stairs_width, 0),
                                placement_cover_left, placement_cover_right,
                                count))
                        else:
                            self.m_model_ele_list.append(create_linear_bar_placement_from_to_by_dist(
                                position, shape,
                                AllplanGeo.Point3D(),
                                AllplanGeo.Point3D(0, stairs_width, 0),
                                placement_cover_left, placement_cover_right,
                                distance))

                        com_prop = AllplanBaseElements.CommonProperties()
                        com_prop.GetGlobalProperties()
                        com_prop.Layer    = self.layer_bar
                        self.m_model_ele_list[-1].SetCommonProperties(com_prop)

                    else: #mesh
                        MeshPlacementBuilder.create_mesh_placement_by_points([(shape, 0)],
                                                                                AllplanGeo.Point3D(),
                                                                                AllplanGeo.Point3D(0, stairs_width, 0),
                                                                                position,
                                                                                placement_cover_left,
                                                                                placement_cover_left,
                                                                                self.m_model_ele_list)
                                                                             
                        com_prop = AllplanBaseElements.CommonProperties()
                        com_prop.GetGlobalProperties()
                        com_prop.Layer    = self.layer_mesh
                        self.m_model_ele_list[-1].SetCommonProperties(com_prop)

                    position += 1

            reinf_def.set_parameter_dictionary(None)
 
        return






 
