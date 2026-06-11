"""
Script for Beam_Geo_Body.py
"""

import NemAll_Python_Geometry as AllplanGeo
import GeometryValidate as GeometryValidate
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_Reinforcement as AllplanReinf

from PythonPart import View2D3D, PythonPart
from BuildingElementListService import BuildingElementListService
from HandleDirection import HandleDirection
from HandleProperties import HandleProperties
from HandleService import HandleService

import StdReinfShapeBuilder.GeneralReinfShapeBuilder as GeneralShapeBuilder
import StdReinfShapeBuilder.LinearBarPlacementBuilder as LinearBarBuilder
import StdReinfShapeBuilder.WallCornerReinfShapeBuilder as WallCornerBuilder

from StdReinfShapeBuilder.ConcreteCoverProperties import ConcreteCoverProperties
from StdReinfShapeBuilder.ReinforcementShapeProperties import ReinforcementShapeProperties
from StdReinfShapeBuilder.RotationAngles import RotationAngles
from StdReinfShapeBuilder.BarShapePlacementUtil import BarShapePlacementUtil

from  .PP_Interpret_Basics import Select_Basics

print('Load Beam_Geo_Body.py')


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
    Creation of Volume

    Args:
        build_ele_list:  the building elements
        doc:             input document
    """
    element = beam_geo(doc)

    return element.create(build_ele_list, build_ele_composite)



def move_handle(build_ele_list, build_ele_composite, handle_prop, input_pnt, doc):
    """
    Handler for move handle

    Args:
        build_ele_list:  the building element list
        handle:          selected handle.
        dist_pnt:        distance to original place.
        prop_names:      corresponding properties.
        doc:             input document
    """

    build_ele_list[handle_prop.build_ele_index_list[0]].change_property(handle_prop, input_pnt)

    element = beam_geo(doc)

    return create_element(build_ele_list, build_ele_composite, doc)


class beam_geo():
    """
    Definition of class column_geo
    """

    def __init__(self, doc):
        """
        Initialisation of class column_geo

        Args:
            doc: Input document
        """
        self.m_model_ele_list = []
        self.m_handle_list = []
        self.document = doc


    def create(self, build_ele_list, build_ele_composite):
        """
        Create the elements

        Args:
            build_ele:  the building element.

        Returns:
            tuple  with created elements, handles and reinforcement.
        """
        #print('Create the beam_geo_body')
        
        if self.import_parameter_list(build_ele_list) == False:
            return (self.m_model_ele_list, self.m_handle_list)

        if self.create_geometry() == False:
            return (self.m_model_ele_list, self.m_handle_list)

        build_ele_list_indx = 2    
        if build_ele_list[build_ele_list_indx].WithReinforcement.value:
            if self.create_reinforcement_stirrup(build_ele_list) == False:
                return []
              
            if self.withsupportstart:
                if self.create_reinforcement_head_start(build_ele_list) == False:
                    return []   

            if self.withsupportend:
                if self.create_reinforcement_head_end(build_ele_list) == False:
                    return []   

            if self.create_reinforcement_longbar_hooks_new(build_ele_list) == False:
                return []  

        if self.ffreinforcement:
            if self.create_handle_body() == False :
               return (self.m_model_ele_list, self.m_handle_list)

            if Select_Basics.transform_handle(self) == False:
                return (self.m_model_ele_list, self.m_handle_list)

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
        #------------------ assign the geometry parameter        
        Select_Basics.import_geometry_values(self, build_ele_list) 

        build_ele = build_ele_list[0]

        #------------------ assign the geometrie parameter 
        self.length                     = build_ele.Length.value
        self.width                      = build_ele.Width.value
        self.height                     = build_ele.Height.value

        #------------------ assign the additional geometrie parameter-support - start - end
        self.withsupportstart           = build_ele.WithSupportStart.value
        self.support_start_length       = build_ele.Support_Start_Length.value
        self.support_start_height       = build_ele.Support_Start_Height.value

        self.withsupportend             = build_ele.WithSupportEnd.value
        self.support_end_length         = build_ele.Support_End_Length.value
        self.support_end_height         = build_ele.Support_End_Height.value

        #------------------ assign the style parameter
        self.editor                     = build_ele.__Editor__.value
        self.interpreter                = build_ele.__Interpreter__.value
        self.ffreinforcement            = build_ele.__FFReinforcement__.value 
          
        self.refpoint                   = build_ele.RefPoint.value     

        #------------------ calculate the geometrie parameter
        self.abs_refpkt_x               = self.local_refpkt_x + self.offset_refpkt_x
        self.abs_refpkt_y               = self.local_refpkt_y + self.offset_refpkt_y
        self.abs_refpkt_z               = self.local_refpkt_z + self.offset_refpkt_z

        #------------------ assign the location movement: manufacture <--> cursor
        self.ref_pnt_x                  = 0
        self.ref_pnt_y                  = self.width / 2.
        self.ref_pnt_z                  = 0


        if self.ffreinforcement:
            # FF-reinforcement
            if self.refpoint == 8:       #bottom-center
                self.ref_pnt_x                  = 0
                self.ref_pnt_y                  = self.width / 2.
                self.ref_pnt_z                  = 0
            elif self.refpoint ==  1:    #top-left
                self.ref_pnt_x                  = 0
                self.ref_pnt_y                  = self.width
                self.ref_pnt_z                  = self.height
            elif self.refpoint ==  2:    #top-center
                self.ref_pnt_x                  = 0
                self.ref_pnt_y                  = self.width / 2.
                self.ref_pnt_z                  = self.height
            elif self.refpoint ==  3:    #top-right
                self.ref_pnt_x                  = 0
                self.ref_pnt_y                  = 0
                self.ref_pnt_z                  = self.height
            elif self.refpoint ==  4:    #center-left
                self.ref_pnt_x                  = 0
                self.ref_pnt_y                  = self.width
                self.ref_pnt_z                  = self.height / 2.
            elif self.refpoint ==  5:    #center-center
                self.ref_pnt_x                  = 0
                self.ref_pnt_y                  = self.width / 2.
                self.ref_pnt_z                  = self.height / 2.
            elif self.refpoint ==  6:    #center-right
                self.ref_pnt_x                  = 0
                self.ref_pnt_y                  = 0
                self.ref_pnt_z                  = self.height / 2.
            elif self.refpoint ==  7:    #bottom-left
                self.ref_pnt_x                  = 0
                self.ref_pnt_y                  = self.width
                self.ref_pnt_z                  = 0
            elif self.refpoint ==  9:    #bottom-richt
                self.ref_pnt_x                  = 0
                self.ref_pnt_y                  = 0
                self.ref_pnt_z                  = 0
            else:                        #bottom-center
                self.ref_pnt_x                  = 0 
                self.ref_pnt_y                  = self.width /2.
                self.ref_pnt_z                  = 0

            self.ref_pnt_assembling_x           = 0
            self.ref_pnt_assembling_y           = self.width / 2.
            self.ref_pnt_assembling_z           = 0

        #------------------ assign the style parameter
        Select_Basics.import_design_values(self, build_ele_list) 
        
        build_ele = build_ele_list[2]             
        self.bending_roller             = build_ele.BendingRoller.value
        self.concrete_grade             = build_ele.ConcreteGrade.value
        self.steel_grade                = build_ele.SteelGrade.value
        
        # use head reinforcement alone
        self.use_head_reinf_alone       = build_ele.Use_Head_Reinf_Alone.value

        #Stirrup area 1
        self.length_stir_1              = build_ele.Length_Stir_1.value
        self.diameter_stir_1            = build_ele.Diameter_Stir_1.value
        self.distance_stir_1            = build_ele.Distance_Stir_1.value

        #Stirrup area II+III
        self.use_stirrup_areaIII        = build_ele.Use_Stirrup_AreaIII.value

        #Stirrup area III
        self.length_stir_3              = build_ele.Length_Stir_3.value
        self.diameter_stir_3            = build_ele.Diameter_Stir_3.value
        self.distance_stir_3            = build_ele.Distance_Stir_3.value

        #Stirrup area II
        build_ele_list[2].Length_Stir_2.value = self.length - self.length_stir_1  - self.length_stir_3
        self.length_stir_2              = build_ele.Length_Stir_2.value
        self.diameter_stir_2            = build_ele.Diameter_Stir_2.value
        self.distance_stir_2            = build_ele.Distance_Stir_2.value

        #ConcreteCover_Stirrup-Left-Right-Bottom-Top
        self.concretecoverbottom        = build_ele.ConcreteCoverBottom.value
        self.concretecovertop           = build_ele.ConcreteCoverTop.value
        self.concretecoverleft          = build_ele.ConcreteCoverLeft.value
        self.concretecoverright         = build_ele.ConcreteCoverRight.value

        #ConcreteCover_Stirrup-Start-End
        self.concretecoverstartstir     = build_ele.ConcreteCoverStartStir.value
        self.concretecoverendstir       = build_ele.ConcreteCoverEndStir.value

        #LongidutionalBar
        #LongBar-Bottom Level I
        self.countlevbot1              = build_ele.CountLevBot1.value
        self.dialonglevbot1            = build_ele.DiaLongLevBot1.value

        #LongBar-Bottom Level II
        self.use_longlevbot2           = build_ele.Use_LongLevBot2.value

        self.countlevbot2              = build_ele.CountLevBot2.value
        self.dialonglevbot2            = build_ele.DiaLongLevBot2.value
        self.distlevbot1_2             = build_ele.DistLevBot1_2.value

        #ConcreteCover_Bottom-Start-End Level I + II
        self.concretecoverstartbot     = build_ele.ConcreteCoverStartBot.value
        self.concretccoverendbot       = build_ele.ConcreteCoverEndBot.value

        #LongBar-Top Level I
        self.countlevtop1              = build_ele.CountLevTop1.value
        self.dialonglevtop1            = build_ele.DiaLongLevTop1.value

        #LongBar-Top Level II
        self.use_longlevtop2           = build_ele.Use_LongLevTop2.value

        self.countlevtop2              = build_ele.CountLevTop2.value
        self.dialonglevtop2            = build_ele.DiaLongLevTop2.value
        self.distlevtop1_2             = build_ele.DistLevTop1_2.value

        #Top-Start-End Level I + II
        self.concretecoverstarttop     = build_ele.ConcreteCoverStartTop.value
        self.concretcoverendtop        = build_ele.ConcreteCoverEndTop.value

        #LongBar-Lateral
        self.countlat                  = build_ele.CountLat.value
        self.dialonglat                = build_ele.DiaLongLat.value

        self.distlat1auto              = build_ele.DistLat1Auto.value

        self.distlat1                  = build_ele.DistLat1.value
        self.distlat1stirrup           = build_ele.DistLat1Stirrup.value


        #values for the head-reinforcement:left-right
        #left
        #stirrups
        self.stirrup_head_start_diameter                     =build_ele.Stirrup_Head_Start_Diameter.value
        self.stirrup_head_start_distance                     =build_ele.Stirrup_Head_Start_Distance.value

        #slip_in_bracket - horizontal
        self.slip_in_bracket_head_start_hor_diameter         =build_ele.Slip_In_Bracket_Head_Start_Hor_Diameter.value
        self.slip_in_bracket_head_start_hor_distance         =build_ele.Slip_In_Bracket_Head_Start_Hor_Distance.value
        self.slip_in_bracket_head_start_hor_length           =build_ele.Slip_In_Bracket_Head_Start_Hor_Length.value

        #slip_in_bracket - vertical
        self.slip_in_bracket_head_start_ver_diameter         =build_ele.Slip_In_Bracket_Head_Start_Ver_Diameter.value
        self.slip_in_bracket_head_start_ver_piece            =build_ele.Slip_In_Bracket_Head_Start_Ver_Piece.value
        self.slip_in_bracket_head_start_ver_length_top       =build_ele.Slip_In_Bracket_Head_Start_Ver_Length_Top.value
        self.slip_in_bracket_head_start_ver_length_bottom    =build_ele.Slip_In_Bracket_Head_Start_Ver_Length_Bottom.value

        #oncrete cover
        self.concretecoverheadleftbottom                    =build_ele.ConcreteCoverHeadLeftBottom.value
        self.concretecoverheadlefttop                       =build_ele.ConcreteCoverHeadLeftTop.value
        self.concretecoverheadleftleft                      =build_ele.ConcreteCoverHeadLeftLeft.value
        self.concretecoverheadleftright                     =build_ele.ConcreteCoverHeadLeftRight.value
        self.concretecoverheadleftstart                     =build_ele.ConcreteCoverHeadLeftStart.value

        #right
        #stirrups
        self.stirrup_head_end_diameter                    =build_ele.Stirrup_Head_End_Diameter.value
        self.stirrup_head_end_distance                    =build_ele.Stirrup_Head_End_Distance.value

        #slip_in_bracket - horizontal
        self.slip_in_bracket_head_end_hor_diameter        =build_ele.Slip_In_Bracket_Head_End_Hor_Diameter.value
        self.slip_in_bracket_head_end_hor_distance        =build_ele.Slip_In_Bracket_Head_End_Hor_Distance.value
        self.slip_in_bracket_head_end_hor_length          =build_ele.Slip_In_Bracket_Head_End_Hor_Length.value

        #slip_in_bracket - vertical
        self.slip_in_bracket_head_end_ver_diameter        =build_ele.Slip_In_Bracket_Head_End_Ver_Diameter.value
        self.slip_in_bracket_head_end_ver_piece           =build_ele.Slip_In_Bracket_Head_End_Ver_Piece.value
        self.slip_in_bracket_head_end_ver_length_top      =build_ele.Slip_In_Bracket_Head_End_Ver_Length_Top.value
        self.slip_in_bracket_head_end_ver_length_bottom   =build_ele.Slip_In_Bracket_Head_End_Ver_Length_Bottom.value

        #oncrete cover
        self.concretecoverheadrightbottom                 =build_ele.ConcreteCoverHeadRightBottom.value
        self.concretecoverheadrighttop                    =build_ele.ConcreteCoverHeadRightTop.value
        self.concretecoverheadrightleft                   =build_ele.ConcreteCoverHeadRightLeft.value
        self.concretecoverheadrightright                  =build_ele.ConcreteCoverHeadRightRight.value
        self.concretecoverheadrightstart                  =build_ele.ConcreteCoverHeadRightStart.value

        #reinforcement_layer
        self.layer_stir                                   = build_ele.Layer_Stir.value
        self.layer_long_bottom                            = build_ele.Layer_Long_Bottom.value
        self.layer_long_top                               = build_ele.Layer_Long_Top.value
        self.layer_long_lateral                           = build_ele.Layer_Long_Lateral.value
        self.layer_head_start                             = build_ele.Layer_Head_Start.value
        self.layer_head_end                               = build_ele.Layer_Head_End.value

        #------------------ assign the geometric parameter
        if self.editor == True or self.interpreter == True:
            self.start_bar_pos = 1
        else:
            self.start_bar_pos = 1
            

        
    def create_geometry(self):
        """
        Create the element geometries

        Args:
            build_ele:  the building element.
        """


        #------------------ create the geometry - beam in global-point [0,0,0]
        #Front-Polygon
        traverse1  = AllplanGeo.Polygon3D()
        traverse1 += AllplanGeo.Point3D(0, 0, 0)
        traverse1 += AllplanGeo.Point3D(0, self.width, 0)
        traverse1 += AllplanGeo.Point3D(0, self.width, self.height)
        traverse1 += AllplanGeo.Point3D(0, 0, self.height)
        traverse1 += AllplanGeo.Point3D(0, 0, 0)

        if not GeometryValidate.is_valid(traverse1):
            return False

        #End-Polygon
        traverse2  = AllplanGeo.Polygon3D()
        traverse2 += AllplanGeo.Point3D(self.length, 0, 0)
        traverse2 += AllplanGeo.Point3D(self.length, self.width, 0)
        traverse2 += AllplanGeo.Point3D(self.length, self.width, self.height)
        traverse2 += AllplanGeo.Point3D(self.length, 0, self.height)
        traverse2 += AllplanGeo.Point3D(self.length, 0, 0)

        if not GeometryValidate.is_valid(traverse2):
            return False


        #support ?
        if self.withsupportstart:
            #support-left
            point1s = AllplanGeo.Point3D(0, 0, 0) 
            point2s = AllplanGeo.Point3D(self.support_start_length, self.width, self.support_start_height)

        if self.withsupportend:
            #support-left
            point1e = AllplanGeo.Point3D(0, 0, 0) 
            point2e = AllplanGeo.Point3D(self.support_end_length, self.width, self.support_end_height)
            
        #set the properties
        com_prop = Select_Basics.create_com_prop(self)  
        
        #move the polyhedron-parts in the correct position and create the final polyhedron
        err, polyhedron = AllplanGeo.CreatePolyhedron(traverse1, traverse2)
#        
        if not GeometryValidate.is_valid(polyhedron):                                
           return False

        #move the polyhedron-parts in the correct position and create the final polyhedron
        if self.withsupportstart:
            polyhedronsupportstart = AllplanGeo.Polyhedron3D.CreateCuboid(point1s, point2s)
            polyhedronsupportstart = AllplanGeo.Move( polyhedronsupportstart, AllplanGeo.Vector3D(0, 0, 0) )

#---------- Make subtraction of polyhedrons
            err, polyhedron = AllplanGeo.MakeSubtraction(polyhedron, polyhedronsupportstart)

        if self.withsupportend:
            polyhedronsupportend = AllplanGeo.Polyhedron3D.CreateCuboid(point1e, point2e)
            polyhedronsupportend = AllplanGeo.Move( polyhedronsupportend, AllplanGeo.Vector3D(0 + self.length - self. support_end_length,0, 0) )

#---------- Make subtraction of polyhedrons
            err, polyhedron = AllplanGeo.MakeSubtraction(polyhedron, polyhedronsupportend)

        self.m_model_ele_list.append(AllplanBasisElements.ModelElement3D(com_prop, polyhedron))        

        return True


    def create_handle_body(self) :
        """
        Create the element handles
        """
        #handles must be changed by using global offsets
        #------------------ Create the handles
        handle_beam_gamma    =   HandleProperties("Handle_rot",
                                                   AllplanGeo.Point3D(self.abs_refpkt_x + self.ref_pnt_assembling_x + self.length - self.ref_pnt_x, self.abs_refpkt_y + self.ref_pnt_assembling_y - self.ref_pnt_y,                   self.abs_refpkt_z + self.ref_pnt_assembling_z - self.ref_pnt_z),
                                                   AllplanGeo.Point3D(self.abs_refpkt_x                                           - self.ref_pnt_x, self.abs_refpkt_y                             - self.ref_pnt_y + self.width / 2. ,self.abs_refpkt_z                             - self.ref_pnt_z),
                                                   [("Angle_z",HandleDirection.angle)], HandleDirection.angle)

        self.m_handle_list.append(handle_beam_gamma)


        handle_beam_z        =   HandleProperties("Handle_z",
                                                   AllplanGeo.Point3D(self.abs_refpkt_x, self.abs_refpkt_y, self.abs_refpkt_z),                                           
                                                   AllplanGeo.Point3D(self.abs_refpkt_x, self.abs_refpkt_y, 0),                                                                               
                                                   [("Local_RefPkt_Z", HandleDirection.z_dir)], 
                                                   HandleDirection.z_dir, True, 1.0)

        self.m_handle_list.append(handle_beam_z)

        handle_beam_len      =   HandleProperties("Handle_len",
                                                   AllplanGeo.Point3D(self.abs_refpkt_x + self.ref_pnt_assembling_x + self.length - self.ref_pnt_x, self.abs_refpkt_y + self.ref_pnt_assembling_y - self.ref_pnt_y, self.abs_refpkt_z + self.ref_pnt_assembling_z + self.height - self.ref_pnt_z),                                           
                                                   AllplanGeo.Point3D(self.abs_refpkt_x + self.ref_pnt_assembling_x               - self.ref_pnt_x, self.abs_refpkt_y + self.ref_pnt_assembling_y - self.ref_pnt_y, self.abs_refpkt_z + self.ref_pnt_assembling_z + self.height - self.ref_pnt_z),                                                                               
                                                   [("Length", HandleDirection.point_dir)], 
                                                   HandleDirection.point_dir, True, 1.0)

        self.m_handle_list.append(handle_beam_len)

        #ref_point
        ref_point_handel_x = self.abs_refpkt_x + self.ref_pnt_assembling_x - self.ref_pnt_x
        ref_point_handel_y = self.abs_refpkt_y + self.ref_pnt_assembling_y - self.ref_pnt_y
        ref_point_handel_z = self.abs_refpkt_z + self.ref_pnt_assembling_z - self.ref_pnt_z
        
        ref_point_handel_dir = 1
        if self.refpoint == 1 or self.refpoint == 4 or self.refpoint == 7:  #left
            ref_point_handel_dir = -1

        fact_handle = 1.0
        if self.refpoint == 2 or self.refpoint == 5 or self.refpoint == 8:  #center
            fact_handle = 2.0

        handle_beam_with_l   =   HandleProperties("Handle_with_l",
                                                    AllplanGeo.Point3D(ref_point_handel_x + self.length, ref_point_handel_y + (self.width / 2.) * ref_point_handel_dir , ref_point_handel_z + self.height),                                           
                                                    AllplanGeo.Point3D(ref_point_handel_x + self.length, self.abs_refpkt_y                                             , ref_point_handel_z + self.height),                                                                               
                                                    [("Width", HandleDirection.point_dir)], 
                                                    HandleDirection.point_dir, True, fact_handle)

        self.m_handle_list.append(handle_beam_with_l)


        handle_beam_height  =   HandleProperties("Handle_height",
                                                    AllplanGeo.Point3D(self.abs_refpkt_x, self.abs_refpkt_y, self.abs_refpkt_z + self.height),                                           
                                                    AllplanGeo.Point3D(self.abs_refpkt_x, self.abs_refpkt_y, self.abs_refpkt_z ),                                                                               
                                                    [("Height", HandleDirection.z_dir)], 
                                                    HandleDirection.z_dir, True, 1.0)

        self.m_handle_list.append(handle_beam_height)


        return


    def create_reinforcement_stirrup(self,build_ele_list) :
        """
        Create reinforcement elements_stirrups
        Local shape --> "true"

        Args:
            build_ele:  the building element.
        """

        #use head reinforcement alone
        if self.use_head_reinf_alone == True:
            return True 
                      
        concrete_cover_props = ConcreteCoverProperties(self.concretecoverright,self.concretecoverleft,self.concretecovertop,self.concretecoverbottom)

        model_angles = RotationAngles(0,0,90)

        shapes = []

        shape_props = ReinforcementShapeProperties.rebar(self.diameter_stir_1, self.bending_roller, self.steel_grade, -1, AllplanReinf.BendingShapeType.Stirrup)

        shape = GeneralShapeBuilder.create_stirrup(self.width, self.height,
                                                   model_angles,
                                                   shape_props,
                                                   concrete_cover_props,
                                                   AllplanReinf.StirrupType.Normal)

        shape.Rotate(RotationAngles(0, 90, 0))

        #support ?
        offset_x_s = 0
        offset_x_e = 0

        if self.withsupportstart:
            #support-left
            offset_x_s = self.support_start_length

        if self.withsupportend:
            #support-right
            offset_x_e =  self.support_end_length

        shapes.append(shape)

        #----------------- set the longbar placement shape with the real world coordinates

        global_shape = AllplanReinf.BendingShape(shape)

        self.placement_util = BarShapePlacementUtil()

        self.placement_util.add_shape(0, global_shape)

        shape_props = ReinforcementShapeProperties.rebar(self.diameter_stir_2, self.bending_roller, self.steel_grade, -1, AllplanReinf.BendingShapeType.Stirrup)

        shape = GeneralShapeBuilder.create_stirrup(self.width, self.height,
                                                   model_angles,
                                                   shape_props,
                                                   concrete_cover_props,
                                                   AllplanReinf.StirrupType.Normal)

        shape.Rotate(RotationAngles(0, 90, 0))

        shapes.append(shape)

        shape_props = ReinforcementShapeProperties.rebar(self.diameter_stir_3, self.bending_roller, self.steel_grade, -1, AllplanReinf.BendingShapeType.Stirrup)


        shape = GeneralShapeBuilder.create_stirrup(self.width, self.height,
                                                   model_angles,
                                                   shape_props,
                                                   concrete_cover_props,
                                                   AllplanReinf.StirrupType.Normal)

        shape.Rotate(RotationAngles(0, 90, 0))

        shapes.append(shape)

        if self.use_stirrup_areaIII == True:
            value_list = [(self.length_stir_1, self.distance_stir_1, self.diameter_stir_1),
                          (0, self.distance_stir_2, self.diameter_stir_2),
                          (self.length_stir_3, self.distance_stir_3, self.diameter_stir_3)
                         ]

            place_points = LinearBarBuilder.calculate_length_of_regions(value_list,
                                                                        AllplanGeo.Point3D(offset_x_s, 0, 0),
                                                                        AllplanGeo.Point3D(self.length - offset_x_e, 0 , 0),
                                                                        self.concretecoverstartstir,
                                                                        self.concretecoverendstir)
            for i in range(len(shapes)):
                if shapes[i].IsValid():
                    self.m_model_ele_list.append(
                                    LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(self.start_bar_pos, shapes[i],
                                                                                     place_points[i][0],
                                                                                     place_points[i][1],
                                                                                     0, 0,
                                                                                     value_list[i][1]))
                Select_Basics.create_com_prop_layer(self, self.layer_stir)

        else:
            self.m_model_ele_list.append(
                            LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(self.start_bar_pos, shapes[0],
                                                                                AllplanGeo.Point3D(offset_x_s, 0, 0),
                                                                                AllplanGeo.Point3D(self.length - offset_x_e, 0 , 0),
                                                                                self.concretecoverstartstir,
                                                                                self.concretecoverendstir, 
                                                                                self.distance_stir_1))

            Select_Basics.create_com_prop_layer(self, self.layer_stir)

        return True


    def create_reinforcement_longbar_hooks_new(self,build_ele_list):
        """
        Create reinforcement elements_longitutional bars
        Local shape --> "true"

        Args:
            build_ele:  the building element.
        """
        #use head reinforcement alone
        if self.use_head_reinf_alone == True:
            return True 

        #support ?
        offset_x_s = 0
        offset_x_e = 0

        if self.withsupportstart:
            #support-start
            offset_x_s = self.support_start_length

        if self.withsupportend:
            #support-right
            offset_x_e =  self.support_end_length


        #LongBar - Bottom - Level - basics
        shapes = []

        concrete_cover_props = ConcreteCoverProperties.left_right(self.concretecoverstartbot,self.concretccoverendbot)

        #LongBar - Bottom - Level I
        shape_props = ReinforcementShapeProperties.rebar(self.dialonglevbot1, self.bending_roller, self.steel_grade, -1,
                                                         AllplanReinf.BendingShapeType.LongitudinalBar)

        shape = GeneralShapeBuilder.create_longitudinal_shape_with_hooks(self.length - offset_x_s - offset_x_e, 
                                                                         RotationAngles(0,0,0),
                                                                         shape_props,
                                                                         concrete_cover_props,-1,-1)
        shape.Move(AllplanGeo.Vector3D(offset_x_s , 0, 0))

        shapes.append(shape)

        global_angles = RotationAngles(0, 90, 0)

        for iside in range(4,5): 
            shape_cover_line_local, placement_cover_left, placement_cover_right = \
                self.placement_util.get_placement_at_shape_side(0, iside, 0.1, True, self.dialonglevbot1,
                                                                global_angles.change_rotation() )

            shape_cover_line3d_bot_lev_I = AllplanGeo.Transform(AllplanGeo.Line3D(shape_cover_line_local),
                                                      global_angles.get_rotation_matrix())

            placement = LinearBarBuilder.create_linear_bar_placement_from_to_by_count(self.start_bar_pos, shapes[0],
                                                                                     shape_cover_line3d_bot_lev_I.StartPoint,
                                                                                     shape_cover_line3d_bot_lev_I.EndPoint,
                                                                                     placement_cover_left, placement_cover_right,
                                                                                     self.countlevbot1)
            self.m_model_ele_list.append(placement)
             
            Select_Basics.create_com_prop_layer(self, self.layer_long_bottom)


        #LongBar - Bottom - Level II
        if self.use_longlevbot2 == True:
            shape_props = ReinforcementShapeProperties.rebar(self.dialonglevbot2, self.bending_roller, self.steel_grade, -1,
                                                             AllplanReinf.BendingShapeType.LongitudinalBar)

            shape = GeneralShapeBuilder.create_longitudinal_shape_with_hooks(self.length - offset_x_s - offset_x_e, 
                                                                             RotationAngles(0,0,0),
                                                                             shape_props,
                                                                             concrete_cover_props,-1,-1)

            shape.Move(AllplanGeo.Vector3D(offset_x_s , 0, self.distlevbot1_2))

            shapes.append(shape)

            global_angles = RotationAngles(0, 90, 0)

            for iside in range(4,5): 

                shape_cover_line_local, placement_cover_left, placement_cover_right = \
                    self.placement_util.get_placement_in_side_corners(0, iside, self.dialonglevbot2,
                                                                    global_angles.change_rotation() )

                shape_cover_line3d_bot_lev_II = AllplanGeo.Transform(AllplanGeo.Line3D(shape_cover_line_local),
                                                          global_angles.get_rotation_matrix())

                placement = LinearBarBuilder.create_linear_bar_placement_from_to_by_count(self.start_bar_pos, shapes[1],
                                                                                         shape_cover_line3d_bot_lev_II.StartPoint,
                                                                                         shape_cover_line3d_bot_lev_II.EndPoint,
                                                                                         placement_cover_left, placement_cover_right,
                                                                                         self.countlevbot2)

            self.m_model_ele_list.append(placement) 

            Select_Basics.create_com_prop_layer(self, self.layer_long_bottom)


        #LongBar - Top - Level - basics
        shapes = []

        concrete_cover_props = ConcreteCoverProperties.left_right(self.concretecoverstarttop,self.concretcoverendtop)

        #LongBar - Top - Level I
        shape_props = ReinforcementShapeProperties.rebar(self.dialonglevtop1, self.bending_roller, self.steel_grade, -1,
                                                         AllplanReinf.BendingShapeType.LongitudinalBar)

        shape = GeneralShapeBuilder.create_longitudinal_shape_with_hooks(self.length , 
                                                                         RotationAngles(0,0,0),
                                                                         shape_props,
                                                                         concrete_cover_props,-1,-1)

        shapes.append(shape)

        global_angles = RotationAngles(0, 90, 0)
            
        for iside in range(2,3): 
            shape_cover_line_local, placement_cover_left, placement_cover_right = \
                self.placement_util.get_placement_at_shape_side(0, iside, 0.1, True, self.dialonglevtop1,
                                                                global_angles.change_rotation() )

            shape_cover_line3d_top_lev_I = AllplanGeo.Transform(AllplanGeo.Line3D(shape_cover_line_local),
                                                      global_angles.get_rotation_matrix())

            placement = LinearBarBuilder.create_linear_bar_placement_from_to_by_count(self.start_bar_pos, shapes[0],
                                                                                     shape_cover_line3d_top_lev_I.StartPoint,
                                                                                     shape_cover_line3d_top_lev_I.EndPoint,
                                                                                     placement_cover_left, placement_cover_right,
                                                                                     self.countlevtop1)
            self.m_model_ele_list.append(placement) 

            Select_Basics.create_com_prop_layer(self, self.layer_long_top)


        #LongBar - Top - Level II
        if self.use_longlevtop2 == True:
            shape_props = ReinforcementShapeProperties.rebar(self.dialonglevtop2, self.bending_roller, self.steel_grade, -1,
                                                             AllplanReinf.BendingShapeType.LongitudinalBar)

            shape = GeneralShapeBuilder.create_longitudinal_shape_with_hooks(self.length , 
                                                                             RotationAngles(0,0,0),
                                                                             shape_props,
                                                                             concrete_cover_props,-1,-1)

            shape.Move(AllplanGeo.Vector3D(0 , 0, - self.distlevtop1_2))

            shapes.append(shape)

            global_angles = RotationAngles(0, 90, 0)

            for iside in range(2,3): 

                shape_cover_line_local, placement_cover_left, placement_cover_right = \
                    self.placement_util.get_placement_in_side_corners(0, iside, self.dialonglevtop2,
                                                                    global_angles.change_rotation() )

                shape_cover_line3d_top_lev_II = AllplanGeo.Transform(AllplanGeo.Line3D(shape_cover_line_local),
                                                          global_angles.get_rotation_matrix())

                placement = LinearBarBuilder.create_linear_bar_placement_from_to_by_count(self.start_bar_pos, shapes[1],
                                                                                         shape_cover_line3d_top_lev_II.StartPoint,
                                                                                         shape_cover_line3d_top_lev_II.EndPoint,
                                                                                         placement_cover_left, placement_cover_right,
                                                                                         self.countlevtop2)

            self.m_model_ele_list.append(placement) 

            Select_Basics.create_com_prop_layer(self, self.layer_long_top)

 
        #LongBar - Lateral - left - right - basics
        if self.countlat > 0:
            shapes = []

           # ConcreteCoverProperties.bottom = self.concretcoverlateralbottom

            shape_props = ReinforcementShapeProperties.rebar(self.dialonglat, self.bending_roller, self.steel_grade, -1,
                                                             AllplanReinf.BendingShapeType.LongitudinalBar)

            shape = GeneralShapeBuilder.create_longitudinal_shape_with_hooks(self.length - offset_x_s - offset_x_e , 
                                                                             RotationAngles(0,0,0),
                                                                             shape_props,
                                                                             concrete_cover_props,-1,-1)
            
            shape.Move(AllplanGeo.Vector3D(offset_x_s , 0, 0))

            shapes.append(shape)

            global_angles = RotationAngles(0, 90, 0)
            
            #LongBar - Lateral - right
            shapes.append(shape)

            global_angles = RotationAngles(0, 90, 0)

            for iside in range(3,6,2): 

                shape_cover_line_local, __, __ = \
                    self.placement_util.get_placement_at_shape_side(0, iside, 0.1, True, self.dialonglat,
                                                                    global_angles.change_rotation() )
                shape_cover_line3d_lateral = AllplanGeo.Transform(AllplanGeo.Line3D(shape_cover_line_local),
                                                          global_angles.get_rotation_matrix())

                if iside == 5:
                    from_point      = shape_cover_line3d_lateral.StartPoint
                    to_point        = shape_cover_line3d_lateral.EndPoint

                    if self.use_longlevbot2 == True:
                        from_point        = AllplanGeo.Point3D(shape_cover_line3d_lateral.StartPoint.X, shape_cover_line3d_lateral.StartPoint.Y, shape_cover_line3d_lateral.StartPoint.Z + self.distlevtop1_2)

                    if self.use_longlevtop2 == True:
                         to_point = AllplanGeo.Point3D(shape_cover_line3d_lateral.EndPoint.X, shape_cover_line3d_lateral.EndPoint.Y, shape_cover_line3d_lateral.EndPoint.Z - self.distlevbot1_2)


                elif iside == 3:
                    from_point      = shape_cover_line3d_lateral.EndPoint
                    to_point        = shape_cover_line3d_lateral.StartPoint

                    if self.use_longlevbot2 == True:
                         from_point = AllplanGeo.Point3D(shape_cover_line3d_lateral.EndPoint.X, shape_cover_line3d_lateral.EndPoint.Y, shape_cover_line3d_lateral.EndPoint.Z + self.distlevbot1_2)

                    if self.use_longlevtop2 == True:
                        to_point        = AllplanGeo.Point3D(shape_cover_line3d_lateral.StartPoint.X, shape_cover_line3d_lateral.StartPoint.Y, shape_cover_line3d_lateral.StartPoint.Z - self.distlevtop1_2)

                direction_point = from_point + AllplanGeo.Point3D(0,0,1000.)

                if self.distlat1auto == False:
                    placement = LinearBarBuilder.create_linear_bar_placement_from_by_dist_count(self.start_bar_pos, shapes[1],
                                                                                                from_point, direction_point,
                                                                                                self.distlat1stirrup, self.distlat1, self.countlat)
                else:
                    placement = LinearBarBuilder.create_linear_bar_placement_from_to_by_count(self.start_bar_pos, shapes[1],
                                                                                              from_point,
                                                                                              to_point,
                                                                                              0, 
                                                                                              0, 
                                                                                              self.countlat + 2,True,1,1)

                self.m_model_ele_list.append(placement)

                Select_Basics.create_com_prop_layer(self, self.layer_long_lateral)

        return True
        

        #reinforcement for the beam head-start
    def create_reinforcement_head_start(self,build_ele_list):
        """
        Create reinforcement elements_longitutional bars
        Local shape --> "true"

        Args:
            build_ele:  the building element.
        """

        #start head reinforcement (left)
        #closed stirrups - vertical
        concrete_cover_props = ConcreteCoverProperties(self.concretecoverheadleftright,self.concretecoverheadleftleft,self.concretecoverheadlefttop,self.concretecoverheadleftbottom)

        model_angles = RotationAngles(0,0,90)

        shapes = []

        shape_props = ReinforcementShapeProperties.rebar(self.stirrup_head_start_diameter, self.bending_roller, self.steel_grade, -1, AllplanReinf.BendingShapeType.Stirrup)

        shape = GeneralShapeBuilder.create_stirrup(self.width, self.height - self.support_start_height, 
                                                   model_angles,
                                                   shape_props,
                                                   concrete_cover_props,
                                                   AllplanReinf.StirrupType.Normal)

        shape.Rotate(RotationAngles(0, 90, 0))

        shapes.append(shape)

        for i in range(len(shapes)):
            if shapes[i].IsValid():
                    self.m_model_ele_list.append(LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(self.start_bar_pos, shapes[i],
                                                 AllplanGeo.Point3D(0, 0, self.support_start_height),
                                                 AllplanGeo.Point3D(self.support_start_length, 0, self.support_start_height), 
                                                 self.concretecoverheadleftstart, 0,self.stirrup_head_start_distance,
                                                 LinearBarBuilder.StartEndPlacementRule.AdditionalCover,
                                                 True))

                    Select_Basics.create_com_prop_layer(self, self.layer_head_start)


        #horizontal slip_in_brackets      
        model_angles = RotationAngles(0, 0 ,- 90)
        shape_props = ReinforcementShapeProperties.rebar(self.slip_in_bracket_head_start_hor_diameter, self.bending_roller, self.steel_grade, -1, AllplanReinf.BendingShapeType.OpenStirrup)

        concrete_cover_props = ConcreteCoverProperties(self.concretecoverheadleftleft, self.concretecoverheadleftright,0.,self.concretecoverheadleftstart)
                          
        start_hook = end_hook = -1 

        shape = GeneralShapeBuilder.create_open_stirrup(self.width - self.stirrup_head_start_diameter * 2, self.slip_in_bracket_head_start_hor_length + self.support_start_length , 
                                                        model_angles,
                                                        shape_props,
                                                        concrete_cover_props,
                                                        start_hook,
                                                        end_hook,
                                                        AllplanGeo.Angle(),
                                                        AllplanGeo.Angle())

        shapes.append(shape)

        placement_start_point   = AllplanGeo.Point3D(0, self.width - self.stirrup_head_start_diameter, self.support_start_height + self.slip_in_bracket_head_start_hor_diameter)
        placement_end_point     = AllplanGeo.Point3D(0, self.width - self.stirrup_head_start_diameter, self.height- self.slip_in_bracket_head_start_hor_diameter)

        if shape.IsValid():
            self.m_model_ele_list.append (LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                                          self.start_bar_pos, shape,
                                          placement_start_point,
                                          placement_end_point,
                                          self.concretecoverheadleftbottom,
                                          self.concretecoverheadlefttop,
                                          self.slip_in_bracket_head_start_hor_distance))  

            Select_Basics.create_com_prop_layer(self, self.layer_head_start)


        #vertical slip_in_brackets # Geometrie von der Seite
        #
        start_pnt   = self.slip_in_bracket_head_start_ver_length_top  + self.support_start_length - self.concretecoverheadleftstart - self.slip_in_bracket_head_start_ver_diameter / 2.# unten
        thickness1  = self.height - self.support_start_height - self.concretecoverheadleftbottom - self.concretecoverheadlefttop - 2  * self.stirrup_head_start_diameter - 1 * self.slip_in_bracket_head_start_ver_diameter
        end_pnt     = self.slip_in_bracket_head_start_ver_length_bottom  + self.support_start_length - self.concretecoverheadleftstart  - self.slip_in_bracket_head_start_ver_diameter / 2.# oben

        length1    = 1000
        length2    = 1000
        thickness2 = 2000
        angle1     = 0
        angle2     = 90
        rot_angle = AllplanGeo.Angle()

        rot_angle.SetDeg(angle1)
        bottom_line1 = AllplanGeo.Line2D(AllplanGeo.Point2D(), AllplanGeo.Point2D(length1, 0))
        bottom_line1 = AllplanGeo.Rotate(bottom_line1, rot_angle)
        err, top_line1 = AllplanGeo.Offset(thickness1, bottom_line1)
        top_line1.Reverse()

        bottom_line2 = AllplanGeo.Line2D(AllplanGeo.Point2D(length2, 0), AllplanGeo.Point2D())
        rot_angle.SetDeg(angle2)
        bottom_line2 = AllplanGeo.Rotate(bottom_line2, rot_angle)
        err, top_line2 = AllplanGeo.Offset(thickness2, bottom_line2)
        top_line2.Reverse()

        intersect, pnt = AllplanGeo.IntersectionCalculusEx(top_line1, top_line2)
        top_line1.EndPoint = pnt
        top_line2.StartPoint = pnt

        #shape-rotation
        toModelAngleX = 90
        toModelAngleY = 0 
        toModelAngleZ = 0


        shape_props = ReinforcementShapeProperties.rebar(self.slip_in_bracket_head_start_ver_diameter, self.bending_roller, self.steel_grade, -1, AllplanReinf.BendingShapeType.Stirrup)

        concrete_cover_props = ConcreteCoverProperties(0, 0 ,0 ,self.concretecoverheadleftstart + self.slip_in_bracket_head_start_hor_diameter)

        shape = WallCornerBuilder.create_link_shape_in_wall1(bottom_line1,
                                                             top_line1,
                                                             bottom_line2,
                                                             top_line2,
                                                             shape_props,
                                                             concrete_cover_props,
                                                             start_pnt,
                                                             end_pnt)

        #Rotate the shape to the model
        shape.Rotate(RotationAngles(toModelAngleX, toModelAngleY, toModelAngleZ))

        shape.Move(AllplanGeo.Vector3D(0 , 0, self.concretecoverheadleftbottom + self.slip_in_bracket_head_start_ver_diameter /2.))

        shapes.append(shape)

        if shape.IsValid():
            self.m_model_ele_list.append(LinearBarBuilder.create_linear_bar_placement_from_to_by_count(
                                         self.start_bar_pos,
                                         shape,
                                         AllplanGeo.Point3D(0,  + self.stirrup_head_start_diameter + self.slip_in_bracket_head_start_hor_diameter, self.support_start_height + self.stirrup_head_start_diameter),
                                         AllplanGeo.Point3D(0,   self.width  - self.stirrup_head_start_diameter - self.slip_in_bracket_head_start_hor_diameter, self.support_start_height + self.stirrup_head_start_diameter),
                                         self.concretecoverheadleftright,
                                         self.concretecoverheadleftleft,
                                         self.slip_in_bracket_head_start_ver_piece,True))

            Select_Basics.create_com_prop_layer(self, self.layer_head_start)

        return True


        #reinforcement for the beam head-end
    def create_reinforcement_head_end(self,build_ele_list):
        """
        Create reinforcement elements_longitutional bars
        Local shape --> "true"

        Args:
            build_ele:  the building element.
        """

        #start head reinforcement (left)
        #closed stirrups - vertical
        concrete_cover_props = ConcreteCoverProperties(self.concretecoverheadrightleft, self.concretecoverheadrightright, self.concretecoverheadrighttop, self.concretecoverheadrightbottom)

        model_angles = RotationAngles(0,0,90)

        shapes = []

        shape_props = ReinforcementShapeProperties.rebar(self.stirrup_head_end_diameter, self.bending_roller, self.steel_grade, -1, AllplanReinf.BendingShapeType.Stirrup)

        shape = GeneralShapeBuilder.create_stirrup(self.width, self.height - self.support_end_height, 
                                                   model_angles,
                                                   shape_props,
                                                   concrete_cover_props,
                                                   AllplanReinf.StirrupType.Normal)

        shape.Rotate(RotationAngles(0, 90, 0))

        shapes.append(shape)

        for i in range(len(shapes)):
            if shapes[i].IsValid():
                    self.m_model_ele_list.append(LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(self.start_bar_pos, shapes[i],
                                                 AllplanGeo.Point3D(self.length,  0, self.support_end_height),
                                                 AllplanGeo.Point3D(self.length - self.support_end_length  ,  0, self.support_end_height),                                                                                                                                
                                                 self.concretecoverheadrightstart, 0,self.stirrup_head_end_distance,
                                                 LinearBarBuilder.StartEndPlacementRule.AdditionalCover,
                                                 True))

                    Select_Basics.create_com_prop_layer(self, self.layer_head_end)


        #horizontal slip_in_brackets      
        model_angles = RotationAngles(0, 0 , 90)
        shape_props = ReinforcementShapeProperties.rebar(self.slip_in_bracket_head_end_hor_diameter, self.bending_roller, self.steel_grade, -1, AllplanReinf.BendingShapeType.OpenStirrup)

        concrete_cover_props = ConcreteCoverProperties(self.concretecoverheadrightleft, self.concretecoverheadrightright,0.,self.concretecoverheadrightstart)
                                  
        start_hook = end_hook = -1
        

        shape = GeneralShapeBuilder.create_open_stirrup(self.width - self.stirrup_head_end_diameter * 2, self.slip_in_bracket_head_end_hor_length + self.support_end_length , 
                                                        model_angles,
                                                        shape_props,
                                                        concrete_cover_props,
                                                        start_hook,
                                                        end_hook,
                                                        AllplanGeo.Angle(),
                                                        AllplanGeo.Angle())

        shapes.append(shape)

        placement_start_point   = AllplanGeo.Point3D(self.length, self.stirrup_head_end_diameter, self.support_end_height + self.slip_in_bracket_head_end_hor_diameter)
        placement_end_point     = AllplanGeo.Point3D(self.length, self.stirrup_head_end_diameter, self.height - self.slip_in_bracket_head_end_hor_diameter)

        if shape.IsValid():
            self.m_model_ele_list.append (LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                                          self.start_bar_pos, shape,
                                          placement_start_point,
                                          placement_end_point,
                                          self.concretecoverheadrightbottom,
                                          self.concretecoverheadrighttop,
                                          self.slip_in_bracket_head_end_hor_distance))  

            Select_Basics.create_com_prop_layer(self, self.layer_head_end)

        #vertical slip_in_brackets 
        #
        start_pnt   = self.slip_in_bracket_head_end_ver_length_top  + self.support_end_length - self.concretecoverheadrightstart - self.slip_in_bracket_head_end_ver_diameter / 2.# unten
        thickness1  = self.height - self.support_end_height - self.concretecoverheadrightbottom - self.concretecoverheadrighttop  - 2  * self.stirrup_head_end_diameter - 1 * self.slip_in_bracket_head_end_ver_diameter
        end_pnt     = self.slip_in_bracket_head_end_ver_length_bottom + self.support_end_length - self.concretecoverheadrightstart  - self.slip_in_bracket_head_end_ver_diameter / 2.# oben 

        length1    = 1000
        length2    = 1000
        thickness2 = 2000
        angle1     = 0
        angle2     = 90
        rot_angle = AllplanGeo.Angle()

        rot_angle.SetDeg(angle1)
        bottom_line1 = AllplanGeo.Line2D(AllplanGeo.Point2D(), AllplanGeo.Point2D(length1, 0))
        bottom_line1 = AllplanGeo.Rotate(bottom_line1, rot_angle)
        err, top_line1 = AllplanGeo.Offset(thickness1, bottom_line1)
        top_line1.Reverse()

        bottom_line2 = AllplanGeo.Line2D(AllplanGeo.Point2D(length2, 0), AllplanGeo.Point2D())
        rot_angle.SetDeg(angle2)
        bottom_line2 = AllplanGeo.Rotate(bottom_line2, rot_angle)
        err, top_line2 = AllplanGeo.Offset(thickness2, bottom_line2)
        top_line2.Reverse()

        intersect, pnt = AllplanGeo.IntersectionCalculusEx(top_line1, top_line2)
        top_line1.EndPoint = pnt
        top_line2.StartPoint = pnt

        #shape-rotation
        toModelAngleX = 90
        toModelAngleY = 0 
        toModelAngleZ = 180


        shape_props = ReinforcementShapeProperties.rebar(self.slip_in_bracket_head_end_ver_diameter, self.bending_roller, self.steel_grade, -1, AllplanReinf.BendingShapeType.Stirrup)

        concrete_cover_props = ConcreteCoverProperties(0, 0 ,0 ,self.concretecoverheadrightstart + self.slip_in_bracket_head_end_hor_diameter)

        shape = WallCornerBuilder.create_link_shape_in_wall1(bottom_line1,
                                                             top_line1,
                                                             bottom_line2,
                                                             top_line2,
                                                             shape_props,
                                                             concrete_cover_props,
                                                             start_pnt,
                                                             end_pnt)

        #Rotate the shape to the model
        shape.Rotate(RotationAngles(toModelAngleX, toModelAngleY, toModelAngleZ))

        shape.Move(AllplanGeo.Vector3D(0 , 0, self.concretecoverheadrightbottom + self.slip_in_bracket_head_end_ver_diameter /2.))

        shapes.append(shape)

        if shape.IsValid():
            self.m_model_ele_list.append(LinearBarBuilder.create_linear_bar_placement_from_to_by_count(
                                         self.start_bar_pos,
                                         shape,
                                         AllplanGeo.Point3D(self.length, 0 + self.stirrup_head_end_diameter + self.slip_in_bracket_head_end_hor_diameter, self.support_end_height + self.stirrup_head_end_diameter),
                                         AllplanGeo.Point3D(self.length,   self.width  - self.stirrup_head_end_diameter - self.slip_in_bracket_head_end_hor_diameter, self.support_end_height + self.stirrup_head_end_diameter),
                                         self.concretecoverheadrightright,
                                         self.concretecoverheadrightleft,
                                         self.slip_in_bracket_head_end_ver_piece,True))

            Select_Basics.create_com_prop_layer(self, self.layer_head_end)

        return True