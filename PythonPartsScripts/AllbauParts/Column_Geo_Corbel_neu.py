# Initial development – Allbau Software GmbH, http://www.allplan-tools.de

"""
Script for Column_Geo_Corbel.py
"""
import math

import NemAll_Python_Geometry as AllplanGeo
import GeometryValidate as GeometryValidate
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_Reinforcement as AllplanReinf
import NemAll_Python_Utility as AllplanUtil 

from PythonPart import View2D3D, PythonPart
from BuildingElementListService import BuildingElementListService
from HandleDirection import HandleDirection
from HandleProperties import HandleProperties

import AllbauLibrary.StdReinfShapeBuilder.GeneralReinfShapeBuilder as GeneralShapeBuilder
import AllbauLibrary.StdReinfShapeBuilder.LinearBarPlacementBuilder as LinearBarBuilder
import AllbauLibrary.StdReinfShapeBuilder.CorbelReinfShapeBuilder as CorbelShapeBuilder

from AllbauLibrary.StdReinfShapeBuilder.ConcreteCoverProperties import ConcreteCoverProperties
from AllbauLibrary.StdReinfShapeBuilder.ReinforcementShapeProperties import ReinforcementShapeProperties
from AllbauLibrary.StdReinfShapeBuilder.RotationAngles import RotationAngles
from AllbauLibrary.StdReinfShapeBuilder.BarShapePlacementUtil import BarShapePlacementUtil

from  ModularConstructionSystem.PP_Interpret_Basics import Select_Basics

print('Load Column_Geo_Corbel_neu.py')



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
    element = corbel_geo(doc)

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

    element = corbel_geo(doc)

    return create_element(build_ele_list, build_ele_composite, doc)


class corbel_geo():
    """
    Definition of class corbel_geo
    """

    def __init__(self, doc):
        """
        Initialisation of class corbel_geo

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
        #print('Create the Column_Geo_Corbel')

        if self.import_parameter_list(build_ele_list) == False:
            return (self.m_model_ele_list, self.m_handle_list)

        #corbel only on one side from the column
        if self.corbeltype == 1:
            if self.create_geometry() == False:
                return (self.m_model_ele_list, self.m_handle_list)

            build_ele_list_indx = 2
            if build_ele_list[build_ele_list_indx].WithReinforcement.value:
            
                if self.cb_reinf_main_direct == True:
                    #first top loop 
                    if self.create_reinforcement_loops(build_ele_list) == False:
                        return []  

                if self.cb_reinf_main_indirect == True:
                    #first top loop 
                    if self.create_reinforcement_diagonal_loops(build_ele_list) == False:
                        return []  

                #Stegschlaufen horizontal
                if self.create_reinforcement_stirrup(build_ele_list) == False:
                    return [] 
                #Montagebügel konstruktiv, vertikal  
                if self.create_mounting_stirrup(build_ele_list) == False:
                    return []      
                #Montagebügel konstruktiv, vertikal in Kragrichtung   
                if self.create_structural_mounting_stirrup(build_ele_list) == False:
                    return [] 

                       
        #corbel on more sides from the column
        else:
            if self.create_geometry_by_sweep() == False:
                return (self.m_model_ele_list, self.m_handle_list)

        if self.interpreter == True:
            self.create_handle_body()

        if self.ffreinforcement:
            if self.create_handle_body_ffreinf() == False :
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
        self.length                 = build_ele.Length.value
        self.width                  = build_ele.Width.value
        self.thickness              = build_ele.Thickness.value
        self.haunchheight           = build_ele.HaunchHeight.value
        self.length_sic_corb        = self.length
        self.width_sic_corb         = self.width

        #------------------ assign the style parameter
        self.editor                 = build_ele.__Editor__.value
        self.interpreter            = build_ele.__Interpreter__.value
        self.ffreinforcement        = build_ele.__FFReinforcement__.value 

        self.refpoint               = build_ele.RefPoint.value     
                
        if self.editor == True:       
            self.local_refPkt_z_e   = build_ele.Local_RefPkt_Z_E.value
            self.local_refpkt_z     = self.local_refPkt_z_e

        #------------------ calculate the geometrie parameter
        self.abs_refpkt_x           = self.local_refpkt_x + self.offset_refpkt_x
        self.abs_refpkt_y           = self.local_refpkt_y + self.offset_refpkt_y
        self.abs_refpkt_z           = self.local_refpkt_z + self.offset_refpkt_z

        #------------------- calculate the depending geometrie parameter
        self.height_from            = self.abs_refpkt_z - self.thickness 
        self.height_to              = self.height_from + self.thickness     

        if self.editor == True:    
            self.angle_z_e          = build_ele.Angle_z_E.value
            self.rot_z              = self.angle_z_e

        #width from the column for the corbel 
        self.widthcolumn            = build_ele.WidthColumn.value 

        if self.editor == True: 
            self.widthcolumn_e      = build_ele.WidthColumn_E.value
            self.widthcolumn        = self.widthcolumn_e

        if self.widthcolumn == True:
            build_ele.Offset_RefPkt_X.value = 0
            build_ele.Offset_RefPkt_Y.value = 0

        #------------------ assign the corbel shape parameter 
        local_str_table, global_str_table = build_ele.get_string_tables()
        text_id_list = [1026,1027,1028,1029]

        local_number = build_ele.Corb_Type.value + 1025
        self.columncorbelname       = Select_Basics.get_choice_by_value(local_number, local_str_table, global_str_table, text_id_list)

        if len(self.columncorbelname) > 0:
            build_ele_list[0].CorbelType.value = self.columncorbelname
            self.corbeltype = build_ele.Corb_Type.value

 #       #------------------ assign the style parameter
        self.parent                 = build_ele.__Parent__.value

        if self.corbeltype == 2 or self.corbeltype == 3:
            self.startpoint = build_ele.StartPoint.value
            self.endpoint   = build_ele.EndPoint.value

        #------------------ assign the style parameter
        Select_Basics.import_design_values(self, build_ele_list) 
      
        build_ele = build_ele_list[2]

        self.concrete_cover         = build_ele.ConcreteCover.value
        self.concrete_grade         = build_ele.ConcreteGrade.value
        self.steel_grade            = build_ele.SteelGrade.value

        #Corbel-Reinforcement: visibility
        self.cb_reinf_main_direct   = build_ele.CB_Reinf_Main_Direct.value
        self.cb_reinf_main_indirect = build_ele.CB_Reinf_Main_Indirect.value

        #Corbel-MainReinforcement-direct: loops
        self.loop_pices             = build_ele.Loop_Pices.value   
        self.distance_between_loops = build_ele.Distance_Between_Loops.value            
        self.loop_pices_level       = build_ele.Loop_Pices_Level.value   
        self.width_loop             = build_ele.Width_Loop.value 
        self.distance_loops         = build_ele.Distance_Loops.value
        self.space_loops            = build_ele.Space_Loops.value
        self.bardiameter_loop       = build_ele.BarDiameter_Loop.value
        self.anchorage_length_loop  = build_ele.Anchorage_Length_Loop.value

        self.br_loop = []
        for idx in range(1,5):
             self.br_loop.append(eval("build_ele.BendingRoller_Loop" "%1s" %idx +".value"))

        #Corbel-MainReinforcement-indirect: perpendiculary loops
        #angel between top-corbel-surface and reinforcement
        self.angle_diagonal_bar             = build_ele.Angle_Diagonal_Bar.value

        #distance between internal corner and reinforcement (perpendicular)
        self.gap_angle_diagonal_bar         = build_ele.Gap_Angle_Diagonal_Bar.value

        #width from the perpendicular bar
        self.width_diagonal_bar             = build_ele.Width_Diagonal_Bar.value

        # reinforcement-length on the back-side of the column
        self.anchorage_length_column        = build_ele.Anchorage_Length_Column.value

        # distance between reinforcement and back-side of the column
        self.anchorage_length_gap_column    = build_ele.Anchorage_Length_Gap_Column.value

        self.bardiameter_diagonal_bar       = build_ele.BarDiameter_Diagonal_Bar.value

        self.br_diagonal = []
        for idx in range(1,5):
             self.br_diagonal.append(eval("build_ele.BendingRoller_Diagonal_Bar" "%1s" %idx +".value"))

        #------------------ assign the depending geometrie parameter
        self.column_length          = build_ele.Column_Length.value
        self.column_width           = build_ele.Column_Width.value  
        
        #width from the column for the corbel 
        if self.corbeltype == 1:
            if self.widthcolumn == True:
                if self.rot_z == 0.0 :
                    self.width = self.column_width
                if self.rot_z == 90.0 :
                    self.width = self.column_length
                if self.rot_z == 180.0 :
                    self.width = self.column_width
                if self.rot_z == 270.0 :     
                    self.width = self.column_length

        else:   #reinitialize the original value
            self.length = self.length_sic_corb
            self.width  = self.width_sic_corb 

            if self.corbeltype == 2:
                if self.rot_z == 0.0 :
                    self.width        = self.column_width
                    self.column_end_2 = self.column_length
                if self.rot_z == 90.0 :
                    self.width        = self.column_length
                    self.column_end_2 = self.column_width
                if self.rot_z == 180.0 :
                    self.width        = self.column_width
                    self.column_end_2 = self.column_length
                if self.rot_z == 270.0 :     
                    self.width        = self.column_length
                    self.column_end_2 = self.column_width

            if self.corbeltype == 3:
                if self.rot_z == 0.0 :
                    self.width        = self.column_width
                    self.column_end_2 = self.column_length
                    self.column_end_3 = self.column_length
                if self.rot_z == 90.0 :
                    self.width        = self.column_length
                    self.column_end_2 = self.column_width
                    self.column_end_3 = self.column_width
                if self.rot_z == 180.0 :
                    self.width        = self.column_width
                    self.column_end_2 = self.column_length
                    self.column_end_3 = self.column_length
                if self.rot_z == 270.0 :     
                    self.width        = self.column_length
                    self.column_end_2 = self.column_width
                    self.column_end_3 = self.column_width

            if self.corbeltype == 4:
                if self.rot_z == 0.0 :
                    self.width = self.column_width
                    self.column_end_2= self.column_length
                    self.column_end_3 = self.column_length
                if self.rot_z == 90.0 :
                    self.width = self.column_length
                    self.column_end_2= self.column_width
                    self.column_end_3 = self.column_width
                if self.rot_z == 180.0 :
                    self.width = self.column_width
                    self.column_end_2= self.column_length
                    self.column_end_3 = self.column_length
                if self.rot_z == 270.0 :     
                    self.width = self.column_length
                    self.column_end_2= self.column_width
                    self.column_end_3 = self.column_width


        #------------------ assign the location movement: manufacture <--> cursor
        self.ref_pnt_x              = 0
        self.ref_pnt_y              = self.width / 2
        self.ref_pnt_z              = self.thickness

        if self.ffreinforcement:
            # FF-reinforcement
            if self.refpoint == 2:       #top-center
                self.ref_pnt_x                  = 0
                self.ref_pnt_y                  = self.width / 2.
                self.ref_pnt_z                  = self.thickness
            elif self.refpoint ==  1:    #top-left
                self.ref_pnt_x                  = 0
                self.ref_pnt_y                  = self.width
                self.ref_pnt_z                  = self.thickness
            elif self.refpoint ==  2:    #top-center
                self.ref_pnt_x                  = 0
                self.ref_pnt_y                  = self.width / 2.
                self.ref_pnt_z                  = self.thickness
            elif self.refpoint ==  3:    #top-right
                self.ref_pnt_x                  = 0
                self.ref_pnt_y                  = 0
                self.ref_pnt_z                  = self.thickness
            elif self.refpoint ==  4:    #center-left
                pass
            elif self.refpoint ==  5:    #center-center
                pass

            elif self.refpoint ==  6:    #center-right
                pass

            elif self.refpoint ==  7:    #bottom-left
                pass

            elif self.refpoint ==  9:    #bottom-richt
                pass

            else:                        #top-center
                self.ref_pnt_x                  = 0
                self.ref_pnt_y                  = self.width / 2.
                self.ref_pnt_z                  = self.thickness


            self.ref_pnt_assembling_x           = 0
            self.ref_pnt_assembling_y           = self.width / 2.
            self.ref_pnt_assembling_z           = 0        
                
        #Corbel-Reinforcement: stirrups-horizontal
        self.distance_stir_hor      = build_ele.Distance_Stir_Hor.value           
        self.bardiameter_stir_hor   = build_ele.BarDiameter_Stir_Hor.value
        self.bendingroller_stir_hor = build_ele.BendingRoller_Stir_Hor.value

        #Corbel-Reinforcement: stirrups-vertical
        self.distance_stir_ver      = build_ele.Distance_Stir_Ver.value        
        self.bardiameter_stir_ver   = build_ele.BarDiameter_Stir_Ver.value
        self.bendingroller_stir_ver = build_ele.BendingRoller_Stir_Ver.value

        #Corbel-Reinforcement: stirrups-vertical-structural 
        self.sidelength_start_mountstir   = build_ele.SideLengthStartMountStir.value
        self.sidelength_end_mountstir     = build_ele.SideLengthEndMountStir.value             
        self.bardiameter_stir_ver_struc   = build_ele.BarDiameter_Stir_Ver_Structural.value

        self.br_stir_ver_struc = []
        for idx in range(1,4):
             self.br_stir_ver_struc.append(eval("build_ele.BendingRoller_Stir_Ver_Structural" "%1s" %idx +".value"))

        #reinforcement_layer
        self.layer_direct               = build_ele.Layer_Direct.value
        self.layer_indirect             = build_ele.Layer_Indirect.value
        self.layer_stir_hor             = build_ele.Layer_Stir_Hor.value
        self.layer_stir_ver             = build_ele.Layer_Stir_Ver.value
        self.layer_stir_ver_mount       = build_ele.Layer_Stir_Ver_Mount.value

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

        #------------------ create the geometry - column
        #Bottom-Polygon
        traverse1  = AllplanGeo.Polygon3D()
        traverse1 += AllplanGeo.Point3D(0, 0, 0)
        traverse1 += AllplanGeo.Point3D(self.length , 0, self.haunchheight)
        traverse1 += AllplanGeo.Point3D(self.length ,  0, self.thickness)
        traverse1 += AllplanGeo.Point3D(0, 0 , self.thickness)
        traverse1 += AllplanGeo.Point3D(0, 0, 0)
        
        if not GeometryValidate.is_valid(traverse1):
            return False

        #Top-Polygon
        traverse2  = AllplanGeo.Polygon3D()
        traverse2 += AllplanGeo.Point3D(0, self.width, 0)
        traverse2 += AllplanGeo.Point3D(self.length , self.width, self.haunchheight)
        traverse2 += AllplanGeo.Point3D(self.length ,  self.width, self.thickness)
        traverse2 += AllplanGeo.Point3D(0, self.width , self.thickness)
        traverse2 += AllplanGeo.Point3D(0, self.width, 0)
        
        if not GeometryValidate.is_valid(traverse2):
            return False

        #set the properties
        com_prop = Select_Basics.create_com_prop(self) 
 
        #create the polyhedron-parts in the correct position and create the final polyhedron
        err, polyhedron = AllplanGeo.CreatePolyhedron(traverse1, traverse2)
                    
        self.m_model_ele_list.append(AllplanBasisElements.ModelElement3D(com_prop, polyhedron))

        return True

    def create_cutted_geometry(self, left_clipping, right_clipping):
        """
        Create the element geometry if cutted by another corbel

        Args:
            left_clipping:  left corbel clipping
            right_clipping:  right corbel clipping
        """

        #------------------ create the geometry - column
        #Bottom-Polygon
        traverse1  = AllplanGeo.Polygon3D()
        traverse1 += AllplanGeo.Point3D(0, -right_clipping, 0)
        traverse1 += AllplanGeo.Point3D(self.length , 0, self.haunchheight)
        traverse1 += AllplanGeo.Point3D(self.length ,  0, self.thickness)
        traverse1 += AllplanGeo.Point3D(0, -right_clipping , self.thickness)
        traverse1 += AllplanGeo.Point3D(0, -right_clipping, 0)
        
        if not GeometryValidate.is_valid(traverse1):
            return False

        #Top-Polygon
        traverse2  = AllplanGeo.Polygon3D()
        traverse2 += AllplanGeo.Point3D(0, self.width + left_clipping, 0)
        traverse2 += AllplanGeo.Point3D(self.length , self.width, self.haunchheight)
        traverse2 += AllplanGeo.Point3D(self.length ,  self.width, self.thickness)
        traverse2 += AllplanGeo.Point3D(0, self.width + left_clipping, self.thickness)
        traverse2 += AllplanGeo.Point3D(0, self.width + left_clipping, 0)
        
        if not GeometryValidate.is_valid(traverse2):
            return False

        #set the properties
        com_prop = Select_Basics.create_com_prop(self) 
 
        #create the polyhedron-parts in the correct position and create the final polyhedron
        err, polyhedron = AllplanGeo.CreatePolyhedron(traverse1, traverse2)
                    
        self.m_model_ele_list.append(AllplanBasisElements.ModelElement3D(com_prop, polyhedron))

        return True

       
    def create_geometry_by_sweep(self):
        """
        Create console polyhedron from profiles and path

        Args:
            build_ele:  the building element.
        """


        path = AllplanGeo.Polyline3D()

        test = 1     # mit Start-Endpunktoffset!
        if test == 0:# ohne Start-Endpunkten; Konsole so breit/lang wie Stütze
            #----------------- create the path
            #corbel 2 sides
            path += AllplanGeo.Point3D(0 ,
                                       0 ,
                                       self.height_to)

            path += AllplanGeo.Point3D(0,
                                       self.width,
                                       self.height_to)

            path += AllplanGeo.Point3D(-self.column_end_2,
                                       self.width,
                                       self.height_to)

            #corbel 3 sides
            if self.corbeltype > 2:
                path += AllplanGeo.Point3D(-self.column_end_3,
                                            0,
                                             self.height_to)
            #corbel 4 sides
            if self.corbeltype > 3:
                path += AllplanGeo.Point3D(0,
                                           0,
                                           self.height_to)

        elif test == 1:
            #neu - mit Start- Endpunkten 
            # Typ II
            if self.corbeltype == 2:
                diffsp_x = 0.
                diffsp_y = 0.
                diffep_x = 0.
                diffep_y = 0.

                diffsp_y = self.startpoint  #y
                diffep_x = self.endpoint    #x

            # Typ III
            if self.corbeltype == 3:
                diffsp_x = 0.
                diffsp_y = 0.
                diffep_x = 0.
                diffep_y = 0.
                diffsp_y = self.startpoint  #y
                diffep_y = self.endpoint    #y

            # Typ VI
            if self.corbeltype == 4:
                self.startpoint = 0.


            #----------------- create the path
            #corbel 2 sides
            if self.corbeltype == 2:
                path += AllplanGeo.Point3D(0,
                                           0 + diffsp_y,
                                           self.height_to)

                path += AllplanGeo.Point3D(0,
                                           self.width,
                                           self.height_to)

                path += AllplanGeo.Point3D(-self.column_end_2 + diffep_x,
                                           self.width,
                                           self.height_to)
                
            #corbel 3 sides
            if self.corbeltype == 3:
                path += AllplanGeo.Point3D(0,
                                           0 + diffsp_y,
                                           self.height_to)

                path += AllplanGeo.Point3D(0,
                                           self.width,
                                           self.height_to)

                path += AllplanGeo.Point3D(-self.column_end_2,
                                           self.width,
                                           self.height_to)

                path += AllplanGeo.Point3D(-self.column_end_2 ,
                                           diffep_y,
                                           self.height_to)

            #corbel 4 sides
            elif self.corbeltype == 4:
                path += AllplanGeo.Point3D(0 ,
                                           0 ,
                                           self.height_to)

                path += AllplanGeo.Point3D(0,
                                           self.width,
                                           self.height_to)

                path += AllplanGeo.Point3D(-self.column_end_2,
                                           self.width,
                                           self.height_to)

                path += AllplanGeo.Point3D(-self.column_end_3,
                                           0,
                                           self.height_to)

                path += AllplanGeo.Point3D(0,
                                           0,
                                           self.height_to)


        vector = AllplanGeo.Vector3D()
       
        #set the properties
        com_prop = Select_Basics.create_com_prop(self)

        #------------------ create the geometry - column
        
        #Bottom-Polygon
        traverse1  = AllplanGeo.Polyline3D()
        traverse1 += AllplanGeo.Point3D(0, self.startpoint, 0)
        traverse1 += AllplanGeo.Point3D(self.length , self.startpoint, self.haunchheight)
        traverse1 += AllplanGeo.Point3D(self.length ,  self.startpoint, self.thickness)
        traverse1 += AllplanGeo.Point3D(0, self.startpoint , self.thickness)
        traverse1 += AllplanGeo.Point3D(0, self.startpoint, 0)

        if not GeometryValidate.is_valid(traverse1):
            return False

        objlist = AllplanGeo.Polyline3DList()
        objlist.append(traverse1)

        #----------------- create the polyhedron
        err, polyhedron = AllplanGeo.CreateSweptPolyhedron3D(objlist, path, True, True, vector)

        if not GeometryValidate.polyhedron(err):
            self.m_model_ele_list.append(AllplanBasisElements.ModelElement3D(com_prop, path))
            return

        self.m_model_ele_list.append(AllplanBasisElements.ModelElement3D(com_prop, polyhedron))


        return

               

        if self.widthcolumn == True:         
            # model: final move to the placement point (global)(Offsets are global values! eg.ecentricity)
            AllplanBaseElements.ElementTransform(AllplanGeo.Vector3D(
                                                 - self.offset_refpkt_x,
                                                 - self.offset_refpkt_y,
                                                 - self.offset_refpkt_z),
                                                 0,
                                                 0,
                                                 0,
                                                 self.m_model_ele_list)         
         
    def create_handle_body(self) :
        """
        Create the element handles
        """

        #------------------ Create the handles
        #corbel-ref-point
        handle_cor_z =   HandleProperties("Handle_z",
                                          AllplanGeo.Point3D(self.local_refpkt_x, self.local_refpkt_y, self.local_refpkt_z + self.offset_refpkt_z),                                           
                                          AllplanGeo.Point3D(self.local_refpkt_x, self.local_refpkt_y, 0),                                                                               
                                          [("Local_RefPkt_Z", HandleDirection.z_dir),], 
                                          HandleDirection.z_dir, True, 1.0)
        self.m_handle_list.append(handle_cor_z)

        return

    def create_handle_body_ffreinf(self) :
        """
        Create the element handles for FF-Replacement

        Args:
            build_ele:  the building element.
        """
        #handles worked with global offsets
        #------------------ Create the handles
        #handle in x-direction
        #fixpointposition
        if self.refpoint == 1:      #top-left                                                         
            ref_point_handel_x = self.length
            ref_point_handel_y = self.width - self.ref_pnt_y
            ref_point_handel_x_dir = 0
            ref_point_handel_dir = - 1
            fact_handle = 1.0 

        elif self.refpoint == 2:    #top-center                                                                     
            ref_point_handel_x = self.length
            ref_point_handel_y = self.width - self.ref_pnt_y
            ref_point_handel_x_dir = 0
            ref_point_handel_dir = - 1
            fact_handle = 1.0 

        elif self.refpoint == 3:    #top-right                                               
            ref_point_handel_x = self.length
            ref_point_handel_y = self.width - self.ref_pnt_y
            ref_point_handel_x_dir = 0
            ref_point_handel_dir = - 1
            fact_handle = 1.0 

        elif self.refpoint == 4:    #center-left                                           
            pass
        elif self.refpoint == 5:    #center-center  
            pass
        elif self.refpoint == 6:    #center-right                                            
            pass
        elif self.refpoint == 7:    #bottom-left                                           
            pass
        elif self.refpoint == 8:    #bottom-center                                          
            pass
        elif self.refpoint == 9:    #bottom-right                                           
            pass
        else:                       #default:center-center                  
            ref_point_handel_x = self.length
            ref_point_handel_y = self.width - self.ref_pnt_y
            ref_point_handel_x_dir = 0
            ref_point_handel_dir = - 1
            fact_handle = 1.0 

        ref_point_handel_z = 0
        # handle: x-direction:length              
        handle_corbel_len      =   HandleProperties("Handle_len",
                                                     AllplanGeo.Point3D(ref_point_handel_x, ref_point_handel_y, ref_point_handel_z),                                           
                                                     AllplanGeo.Point3D(ref_point_handel_x_dir * ref_point_handel_dir , ref_point_handel_y, ref_point_handel_z),                                                                               
                                                     [("Length", HandleDirection.point_dir)], 
                                                     HandleDirection.point_dir, True, fact_handle)

        #transform the handle
        handlemat3D = AllplanGeo.Matrix3D()

        #rotaton
        rot_angles = RotationAngles(self.rot_x,self.rot_y,self.rot_z)
        handle_corbel_len.transform(rot_angles.get_rotation_matrix())

        #translation
        handlemat3D.Translate(AllplanGeo.Vector3D(self.abs_refpkt_x ,self.abs_refpkt_y  ,self.abs_refpkt_z ))
        HandleProperties.transform(handle_corbel_len , handlemat3D)

        self.m_handle_list.append(handle_corbel_len)


        #handle in z-direction - thickness
        #fixpointposition                                               
        ref_point_handel_x = 0
        ref_point_handel_y = self.width - self.ref_pnt_y
        ref_point_handel_z = -self.thickness                                                  
        ref_point_handel_z_dir = 0 

        # handle. z-direction:height              
        handle_corbel_z_heigth  =  HandleProperties("Handle_z_heigth",
                                                    AllplanGeo.Point3D(ref_point_handel_x, ref_point_handel_y, ref_point_handel_z),                                           
                                                    AllplanGeo.Point3D(ref_point_handel_x, ref_point_handel_y, ref_point_handel_z_dir),                                                                               
                                                    [("Thickness", HandleDirection.point_dir)], 
                                                    HandleDirection.point_dir, True, 1.0)


        #transform the handle
        handlemat3D = AllplanGeo.Matrix3D()

        #rotaton
        rot_angles = RotationAngles(self.rot_x,self.rot_y,self.rot_z)
        handle_corbel_z_heigth.transform(rot_angles.get_rotation_matrix())

        #translation
        handlemat3D.Translate(AllplanGeo.Vector3D(self.abs_refpkt_x ,self.abs_refpkt_y  ,self.abs_refpkt_z ))
        HandleProperties.transform(handle_corbel_z_heigth , handlemat3D)

        self.m_handle_list.append(handle_corbel_z_heigth)


        #handle in z-direction - voute
        #fixpointposition                                               
        ref_point_handel_x = self.length
        ref_point_handel_y = self.width - self.ref_pnt_y
        ref_point_handel_z = -self.thickness + self.haunchheight                                                  
        ref_point_handel_z_dir = - self.thickness 

        # handle. z-direction:height              
        handle_corbel_z_voute  =  HandleProperties("Handle_z_voute",
                                                    AllplanGeo.Point3D(ref_point_handel_x, ref_point_handel_y, ref_point_handel_z),                                           
                                                    AllplanGeo.Point3D(ref_point_handel_x, ref_point_handel_y, ref_point_handel_z_dir),                                                                               
                                                    [("HaunchHeight", HandleDirection.point_dir)], 
                                                    HandleDirection.point_dir, True, 1.0)


        #transform the handle
        handlemat3D = AllplanGeo.Matrix3D()

        #rotaton
        rot_angles = RotationAngles(self.rot_x,self.rot_y,self.rot_z)
        handle_corbel_z_voute.transform(rot_angles.get_rotation_matrix())

        #translation
        handlemat3D.Translate(AllplanGeo.Vector3D(self.abs_refpkt_x ,self.abs_refpkt_y  ,self.abs_refpkt_z ))
        HandleProperties.transform(handle_corbel_z_voute , handlemat3D)

        self.m_handle_list.append(handle_corbel_z_voute)



        #handle in z-direction
        #fixpointposition                                               
        ref_point_handel_x = 0
        ref_point_handel_y = 0
        ref_point_handel_z = self.ref_pnt_assembling_z                                                   
        ref_point_handel_z_dir = ref_point_handel_z - self.local_refpkt_z 

        # handle. z-direction:height              
        handle_corbel_z  =  HandleProperties("Handle_z",
                                             AllplanGeo.Point3D(ref_point_handel_x, ref_point_handel_y, ref_point_handel_z),                                           
                                             AllplanGeo.Point3D(ref_point_handel_x, ref_point_handel_y, ref_point_handel_z_dir),                                                                               
                                             [("Local_RefPkt_Z", HandleDirection.point_dir)], 
                                             HandleDirection.point_dir, True, 1.0)


        #transform the handle
        handlemat3D = AllplanGeo.Matrix3D()

        #rotaton
        rot_angles = RotationAngles(self.rot_x,self.rot_y,self.rot_z)
        handle_corbel_z.transform(rot_angles.get_rotation_matrix())

        #translation
        handlemat3D.Translate(AllplanGeo.Vector3D(self.abs_refpkt_x ,self.abs_refpkt_y  ,self.abs_refpkt_z ))
        HandleProperties.transform(handle_corbel_z , handlemat3D)

        self.m_handle_list.append(handle_corbel_z)




    def create_reinforcement_loops(self,build_ele_list) :
        """
        Create reinforcement corbel_loops: direct reinforcement
        >> oberste Schlaufe - horizontal <<
        Local shape --> "true"

        Args:
            build_ele:  the building element.

        """

        shape_props = ReinforcementShapeProperties.rebar(self.bardiameter_loop, 4.0, self.steel_grade, -1, AllplanReinf.BendingShapeType.Freeform) 

        #self.real_dim = self.width
        self.real_dim = self.column_length 
        if self.rot_z == 0. : 
            self.real_dim = self.column_length
        if self.rot_z == 90. :  
            self.real_dim = self.column_width
        if self.rot_z == 180. : 
            self.real_dim = self.column_length
        if self.rot_z == 270. :  
            self.real_dim = self.column_width

        # set the loop-width
        if self.parent == True and self.width_loop == 0.: 
            self.width_loop = self.width

        build_ele_list[2].Width_Loop.value = self.width_loop #place the modified value in the palette

        self.width_loop = self.width_loop + self.concrete_cover_sides.left + self.concrete_cover_sides.right

        #first top loop - horizontal
        if self.loop_pices_level == 1:
            shape = column_corbel_shape_type3_main(self, self.real_dim, self.width_loop,
                                              self.length, self.thickness,
                                              self.anchorage_length_loop, self.br_loop,
                                              shape_props, self.concrete_cover_sides, self.loop_pices_level )            
        else:
        # calculate the width from one loop
            self.width_loop_more = (self.width_loop - self.concrete_cover_sides.right - self.concrete_cover_sides.left - (self.loop_pices_level - 1) * self.space_loops) / self.loop_pices_level 

            shape = column_corbel_shape_type3(self, self.real_dim, self.width_loop_more,
                                              self.length, self.thickness,
                                              self.anchorage_length_loop,self.br_loop,
                                              RotationAngles(90, 0, 0),
                                              shape_props, self.concrete_cover_sides, self.loop_pices_level )     
            # move the shape into the correct position
            if shape.IsValid() == True:
                shape.Move(AllplanGeo.Vector3D(0. , self.concrete_cover_sides.right + self.bardiameter_loop /2., 0 ))
            print(shape)
            #check for intersection with geometry
             

        # create the placement
        if self.loop_pices_level == 1:
            self.m_model_ele_list.append(
                AllplanReinf.BarPlacement(self.start_bar_pos, 1, 
                                            AllplanGeo.Vector3D(0, 0, 0), 
                                            AllplanGeo.Point3D(0, 0, 0),
                                            AllplanGeo.Point3D(0, 0, 0), 
                                            shape))
            Select_Basics.create_com_prop_layer(self, self.layer_direct)
        else:
            self.m_model_ele_list.append(
                    AllplanReinf.BarPlacement(self.start_bar_pos, self.loop_pices_level, 
                                            AllplanGeo.Vector3D(0, self.width_loop_more + self.space_loops ,0), 
                                            AllplanGeo.Point3D(0, 0, 0),
                                            AllplanGeo.Point3D(0, 0, 0), 
                                            shape))
            Select_Basics.create_com_prop_layer(self, self.layer_direct)


        #second top loop - horizontal
        if self.loop_pices > 1:
            for i_loops in range(2,self.loop_pices + 1):

                self.real_dim = self.real_dim - self.distance_between_loops

                if self.loop_pices_level == 1:
                    shape = column_corbel_shape_type3_main(self, self.real_dim, self.width_loop,
                                                      self.length, self.thickness,
                                                      self.anchorage_length_loop, self.br_loop,
                                                      shape_props, self.concrete_cover_sides, self.loop_pices_level )                  
                                    
                else:

                # calculate the width from one loop
                    self.width_loop_more = (self.width_loop - self.concrete_cover_sides.right - self.concrete_cover_sides.left - (self.loop_pices_level - 1) * self.space_loops) / self.loop_pices_level 

                    shape = column_corbel_shape_type3(self, self.real_dim, self.width_loop_more,
                                                      self.length, self.thickness,
                                                      self.anchorage_length_loop,self.br_loop,
                                                      RotationAngles(90, 0, 0),
                                                      shape_props, self.concrete_cover_sides, self.loop_pices_level )
                    if shape.IsValid() == True:
                        shape.Move(AllplanGeo.Vector3D(0. , self.concrete_cover_sides.right + self.bardiameter_loop /2., 0 ))                  



                # move the shape into the correct position
                if shape.IsValid() == True:
                    shape.Move(AllplanGeo.Vector3D(0. , 0., - self.distance_between_loops * (i_loops -1) ))


                # create the placement
                if self.loop_pices_level == 1:
                    self.m_model_ele_list.append(
                        AllplanReinf.BarPlacement(self.start_bar_pos, 1, 
                                                    AllplanGeo.Vector3D(0, 0, 0), 
                                                    AllplanGeo.Point3D(0, 0, 0),
                                                    AllplanGeo.Point3D(0, 0, 0), 
                                                    shape))
                    Select_Basics.create_com_prop_layer(self, self.layer_direct)

                else:
                    self.m_model_ele_list.append(
                            AllplanReinf.BarPlacement(self.start_bar_pos, self.loop_pices_level, 
                                                    AllplanGeo.Vector3D(0, self.width_loop_more + self.space_loops ,0), 
                                                    AllplanGeo.Point3D(0, 0, 0),
                                                    AllplanGeo.Point3D(0, 0, 0), 
                                                    shape))
                    Select_Basics.create_com_prop_layer(self, self.layer_direct)
 
                    
    def create_reinforcement_diagonal_loops(self,build_ele_list) :
        """
        Create reinforcement corbel_loops: indirect reinforcement
        >> diagonal pull reinforcement <<
        Local shape --> "true"

        Args:
            build_ele:  the building element.

        """
        #calculate some geometry values

        # reinforment (start - end )helppoints(relativ) in the internal corner
        self.real_dim = self.column_length 
        if self.rot_z == 0. : 
            self.real_dim = self.column_length
        if self.rot_z == 90. :  
            self.real_dim = self.column_width
        if self.rot_z == 180. : 
            self.real_dim = self.column_length
        if self.rot_z == 270. :  
            self.real_dim = self.column_width

        sp = AllplanGeo.Point2D()     
        ep = AllplanGeo.Point2D() 

        sp.X = math.sin(self.angle_diagonal_bar* math.pi /180.) * (self.gap_angle_diagonal_bar + self.bardiameter_diagonal_bar/2)          
        sp.Y = math.cos(self.angle_diagonal_bar* math.pi /180.) * (self.gap_angle_diagonal_bar + self.bardiameter_diagonal_bar/2)    
        ep.X =  self.real_dim - self.anchorage_length_gap_column - sp.X
        ep.Y =  math.tan(self.angle_diagonal_bar* math.pi /180.) * ep.X                    
         
        # case: haunchheight-line (start - end )helppoints(relativ)
        hhsp = AllplanGeo.Point2D()  
        hhep = AllplanGeo.Point2D()  

        hhsp.X = 0.
        hhsp.Y = self.thickness   
        hhep.X = self.length
        hhep.Y = self.thickness - self.haunchheight                   
        
        #abslout values: refer to corbel[0,0,0]
        sp.X = - sp.X 
        sp.Y = - sp.Y    
        ep.X = - ep.X + sp.X + self.bardiameter_diagonal_bar/2
        ep.Y = ep.Y + sp.Y  

        hhsp.X = hhsp.X
        hhsp.Y = - hhsp.Y 
        hhep.X = hhep.X
        hhep.Y = - hhep.Y

        hlp = (hhep.X - hhsp.X )

        if hlp == 0. : hlp=1

        wtan = (hhep.Y - hhsp.Y) / hlp

        hhsp1 = AllplanGeo.Point2D()  
        hhep1 = AllplanGeo.Point2D()

        dx1= math.sin(wtan) * (self.concrete_cover + self.bardiameter_diagonal_bar / 2. )       
        dy1= math.cos(wtan) * (self.concrete_cover + self.bardiameter_diagonal_bar / 2. )

        #new point
        hhsp1.X = hhsp.X - dx1
        hhsp1.Y = hhsp.Y + dy1
        hhep1.X = hhep.X - dx1
        hhep1.Y = hhep.Y + dy1 

        hl1 = AllplanGeo.Line2D(sp,ep)
        hl2 = AllplanGeo.Line2D(hhsp1,hhep1)

        result = AllplanGeo.IntersectionCalculusEx(hl1,hl2)
 
        #case: take the vertical end-line from the corbel and not the haunchheight-line
        if result[1].X > self.length:
            hhsp1.X = self.length - self.concrete_cover - self.bardiameter_diagonal_bar / 2.
            hhsp1.Y = 0
            hhep1.X = self.length - self.concrete_cover - self.bardiameter_diagonal_bar / 2.
            hhep1.Y = self.thickness

            hl2 = AllplanGeo.Line2D(hhsp1,hhep1)

            result = AllplanGeo.IntersectionCalculusEx(hl1,hl2)
                                                    
        concrete_cover_props = ConcreteCoverProperties.all(self.concrete_cover)

        shape_props = ReinforcementShapeProperties.rebar(self.bardiameter_diagonal_bar, 4.0, self.steel_grade, -1, AllplanReinf.BendingShapeType.Stirrup)

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        #shape without self.concrete_cover
        shape_builder.AddPoints([(AllplanGeo.Point2D(ep.X, self.anchorage_length_column + ep.Y),  0),
                                 (AllplanGeo.Point2D(ep.X,  ep.Y), 0),
                                 (AllplanGeo.Point2D(result[1].X, result[1].Y), 0),
                                 0])

        shape = shape_builder.CreateShape(shape_props)

        model_angles = RotationAngles(90,0,0)

        if shape.IsValid() == True:

            # set the loop-width
            if self.parent == True and self.width_diagonal_bar == 0.: 
                self.width_diagonal_bar = self.width
                build_ele_list[2].Width_Diagonal_Bar.value = self.width_diagonal_bar #place the modified value in the palette

            shape.Rotate(model_angles)

            place_pnt = AllplanGeo.Point3D(0.,self.width / 2. - (self.width_diagonal_bar - shape_props.diameter) /2., self.thickness)

            shape.Move(AllplanGeo.Vector3D(place_pnt))

            shape_pol = shape.GetShapePolyline()

            shape_pol1 = AllplanGeo.Move(shape_pol,
                                         AllplanGeo.Vector3D(0, self.width_diagonal_bar - shape_props.diameter, 0))

            for i in range(2, -1, -1):
                shape_pol += shape_pol1[i]
            shape.SetShapePolyline(shape_pol)

            bending_roller_vec = AllplanUtil.VecDoubleList()
            bending_roller_vec.append(self.br_diagonal[0])      
            bending_roller_vec.append(self.br_diagonal[1])
            bending_roller_vec.append(self.br_diagonal[2])
            bending_roller_vec.append(self.br_diagonal[3])

            shape.SetBendingRoller(bending_roller_vec)


        self.m_model_ele_list.append(
            AllplanReinf.BarPlacement(self.start_bar_pos, 1, 
                                        AllplanGeo.Vector3D(0, 0, 0), 
                                        AllplanGeo.Point3D(0, 0, 0),
                                        AllplanGeo.Point3D(0, 0, 0), 
                                        shape))
        Select_Basics.create_com_prop_layer(self, self.layer_indirect)


    def create_reinforcement_stirrup(self,build_ele_list) :
        """
        Create reinforcement elements_stirrups: horizontal stirrups in the corbel
        >> Stegschlaufen - horizontal <<
        Local shape --> "true"

        Args:
            build_ele:  the building element.
        """
                            
        concrete_cover_props = ConcreteCoverProperties(self.concrete_cover_sides.left, self.concrete_cover_sides.right,
                                                       self.concrete_cover_sides.front, self.concrete_cover_sides.back)

        shape_props = ReinforcementShapeProperties.rebar(self.bardiameter_stir_hor, self.bendingroller_stir_hor, self.steel_grade, -1, AllplanReinf.BendingShapeType.Stirrup)

        hook_start_angle=0.
        hook_end_angle=0.
        hook_start_length=90.
        hook_end_length=90.  

        left_angle = math.atan(self.left_slope / self.real_column_length)
        right_angle = math.atan(self.right_slope / self.real_column_length)
        clip_offset1 = 0
        clip_offset2 = 0

        column_dimx = self.width
        column_dimy = self.length  

        if self.rot_z == 0. : 
            column_dimx = self.column_length + self.length
            column_dimy = self.width
               
        if self.rot_z == 90. :  
            column_dimx = self.column_width + self.length
            column_dimy = self.width

        if self.rot_z == 180. : 
            column_dimx = self.column_length + self.length
            column_dimy = self.width 
            
        if self.rot_z == 270. :  
            column_dimx = self.column_width + self.length
            column_dimy = self.width
            
        point0 = None
        point1 = AllplanGeo.Point2D(0, self.left_slope)
        point2 = AllplanGeo.Point2D(self.column_length, 0)
        point3 = AllplanGeo.Point2D(column_dimx, 0)
        point4 = AllplanGeo.Point2D(column_dimx, self.width)
        point5 = AllplanGeo.Point2D(self.column_length, self.width)
        point6 = AllplanGeo.Point2D(0, self.width - self.right_slope)
        point7 = None
        
        if self.side_type == "Left" and self.right_slope:
            if math.tan(right_angle) != 0:
                 clip_offset1 = (self.left_clipping * math.cos(left_angle)) * math.tan(right_angle)
                 clip_offset2 = (self.right_clipping * math.cos(left_angle)) * math.tan(right_angle)
            point1 = AllplanGeo.Point2D(self.right_slope - clip_offset2, 0)
            point6 = AllplanGeo.Point2D(clip_offset1, self.width)
        if self.side_type == "Right" and self.left_slope:
            if math.tan(left_angle) != 0:
                 clip_offset1 = (self.left_clipping * math.cos(right_angle)) * math.tan(left_angle)
                 clip_offset2 = (self.right_clipping * math.cos(right_angle)) * math.tan(left_angle)
            point1 = AllplanGeo.Point2D(clip_offset1, 0)
            point6 = AllplanGeo.Point2D(self.left_slope - clip_offset2, self.width)
        
        if self.side_type == "Left" and self.left_slope:
            rot_angle = AllplanGeo.Angle(left_angle)
            point1 = AllplanGeo.Point2D(0, 0)
            point1 = AllplanGeo.Rotate(point1, point2, rot_angle)
            dir_vec = AllplanGeo.Vector2D(point2, point1)

            clip_offset1 = self.left_clipping * math.sin(left_angle)
            clip_offset2 = self.right_clipping * math.sin(left_angle)
            if math.tan(right_angle) != 0:
                 clip_offset1 = clip_offset1 + (self.left_clipping * math.cos(left_angle)) * math.tan(right_angle)
                 clip_offset2 = clip_offset2 + (self.right_clipping * math.cos(left_angle)) * math.tan(right_angle)

            dir_vec.Normalize(self.column_length - self.left_slope - self.right_slope + clip_offset2)
            point1 = point2 + dir_vec
            dir_vec.Normalize(self.column_length - clip_offset1)
            point6 = point5 + dir_vec

            if self.combined_corbels:
                dir_vec.Normalize(self.right_width)
                point0 = point1 + dir_vec
                point0 = AllplanGeo.Rotate(point0, point1, rot_angle)
                point7 = point6 + dir_vec
                point7 = AllplanGeo.Rotate(point7, point6, rot_angle)
            
        if self.side_type == "Right" and self.right_slope:
            rot_angle = AllplanGeo.Angle(-right_angle)
            point1 = AllplanGeo.Point2D(0, 0)
            point1 = AllplanGeo.Rotate(point1, point2, rot_angle)
            dir_vec = AllplanGeo.Vector2D(point2, point1)
            clip_offset1 = self.left_clipping * math.sin(right_angle)
            clip_offset2 = self.right_clipping * math.sin(right_angle)
            if math.tan(left_angle) != 0:
                 clip_offset1 = clip_offset1 + (self.left_clipping * math.cos(right_angle)) * math.tan(left_angle)
                 clip_offset2 = clip_offset2 + (self.right_clipping * math.cos(right_angle)) * math.tan(left_angle)

            dir_vec.Normalize(self.column_length - clip_offset1)
            point1 = point2 + dir_vec
            dir_vec.Normalize(self.column_length - self.left_slope - self.right_slope + clip_offset2)
            point6 = point5 + dir_vec

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()
        
        if point0 and point7:
            shape_builder.AddPoints([
                                        (point1, concrete_cover_props.right),
                                        (point2, concrete_cover_props.right),
                                        (point3, concrete_cover_props.right),
                                        (point4, concrete_cover_props.top),
                                        (point5, concrete_cover_props.left),
                                        (point6, concrete_cover_props.left),
                                        (point7, concrete_cover_props.left),
                                        (point0, concrete_cover_props.top),
                                        (point1, concrete_cover_props.bottom),
                                        (concrete_cover_props.top)
                                        ])
        else:
            shape_builder.AddPoints([
                                        (point1, concrete_cover_props.right),
                                        (point2, concrete_cover_props.right),
                                        (point3, concrete_cover_props.right),
                                        (point4, concrete_cover_props.top),
                                        (point5, concrete_cover_props.left),
                                        (point6, concrete_cover_props.left),
                                        (point1, concrete_cover_props.bottom),
                                        (concrete_cover_props.top)
                                        ])
        shape_builder.SetHookStart(hook_start_length, hook_start_angle, AllplanReinf.HookType.eStirrup)
        shape_builder.SetHookEnd(hook_end_length, hook_end_angle, AllplanReinf.HookType.eStirrup)

        shape = shape_builder.CreateStirrup(shape_props, AllplanReinf.StirrupType.Normal)

             
        self.m_model_ele_list.append(
            LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                            self.start_bar_pos, shape, AllplanGeo.Point3D(- (column_dimx - self.length), 0, self.ref_pnt_z),
                            AllplanGeo.Point3D(- (column_dimx - self.length), 0,  self.haunchheight),
                            self.concrete_cover_sides.top, self.concrete_cover_sides.bottom, self.distance_stir_hor))

        Select_Basics.create_com_prop_layer(self, self.layer_stir_hor)

        return True
        
  
    def create_mounting_stirrup(self,build_ele_list) :    
        """
        Create reinforcement elements_stirrups: vertical stirrups in the corbel
        >> Montagebügel konstruktiv - vertikal <<
        Local shape --> "true"

        Args:
            build_ele:  the building element.
        """             
                      
        concrete_cover_props = ConcreteCoverProperties(self.concrete_cover_sides.bottom, self.concrete_cover_sides.top,
                                                       self.concrete_cover_sides.left, self.concrete_cover_sides.right)

        shape_props = ReinforcementShapeProperties.rebar(self.bardiameter_stir_ver, self.bendingroller_stir_ver, self.steel_grade, -1, AllplanReinf.BendingShapeType.Stirrup)

        #piece number of stirrups
        ianz_mountstirr = divmod(self.length - self.concrete_cover_sides.front - self.concrete_cover_sides.back - self.bardiameter_stir_ver / 2, self.distance_stir_ver)
 
        #mittige Verteilung der Bügel in Konsole-Kragrichtung
        concrete_cover_start = (self.length  - ((ianz_mountstirr[0] - 1 )* self.distance_stir_ver + self.bardiameter_stir_ver ) )/ 2. + self.bardiameter_stir_ver / 2
    
        #mounting stirrups - vertical
        corbel_dim_x  = self.thickness 
        corbel_dim_y  = self.width - (2 * self.bardiameter_stir_hor)

        place_pnt = AllplanGeo.Point3D(concrete_cover_start ,  self.bardiameter_stir_hor, 0)
           
        corbel_dim_x_dist =  self.haunchheight / (int(ianz_mountstirr[0]) + 1 )


        for i in range(0,int(ianz_mountstirr[0])):

            corbel_dim_x = corbel_dim_x - corbel_dim_x_dist 

            shape = GeneralShapeBuilder.create_stirrup(corbel_dim_x , corbel_dim_y,
                                                        RotationAngles(0,0,0),
                                                        shape_props,
                                                        concrete_cover_props,
                                                        stirrup_type=AllplanReinf.StirrupType.Normal)

            shape.Move(AllplanGeo.Vector3D(self.thickness - corbel_dim_x, 0,0))

            if shape.IsValid() == True:

                shape.Rotate(RotationAngles(0, -90, 0))
                  
                shape.Move(AllplanGeo.Vector3D(place_pnt))

                self.m_model_ele_list.append(
                    AllplanReinf.BarPlacement(self.start_bar_pos, 1, 
                                                AllplanGeo.Vector3D(0, 0, 0), 
                                                AllplanGeo.Point3D(0, 0, 0),
                                                AllplanGeo.Point3D(0, 0, 0), 
                                                shape))

                Select_Basics.create_com_prop_layer(self, self.layer_stir_ver)

                place_pnt.X = place_pnt.X + self.distance_stir_ver               
                   
        return True
        
        
    def create_structural_mounting_stirrup(self,build_ele_list) :
        """
        Create reinforcement elements_stirrups: max 2 vertical stirrups in the corbel
        >> Montagebügel konstruktiv - vertikal <<
        Local shape --> "true"

        Args:
            build_ele:  the building element.
        """

        shape_props = ReinforcementShapeProperties.rebar(self.bardiameter_stir_ver_struc, 4.0, self.steel_grade, -1, AllplanReinf.BendingShapeType.Freeform)

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        if self.rot_z == 0. : 
            self.real_dim = self.column_length
        if self.rot_z == 90. : 
            self.real_dim = self.column_width 
        if self.rot_z == 180. :
            self.real_dim = self.column_length 
        if self.rot_z == 270. :
            self.real_dim = self.column_width 

        self.real_dim= self.real_dim - 2 * self.bardiameter_stir_hor


        # helppoints - referenced to column(0,0,0)
        if self.haunchheight == 0.0 :
            hp1_x = 0 - self.sidelength_end_mountstir
            hp1_y = 0 + self.thickness - self.bardiameter_stir_ver  

        else:
            hp1_x = - self.sidelength_end_mountstir 
            hp1_y =  (self.sidelength_end_mountstir * self.haunchheight / self.length) + self.thickness - self.bardiameter_stir_ver

        shape_builder.AddPoints([(AllplanGeo.Point2D( - self.real_dim ,- hp1_y - self.sidelength_start_mountstir), 0),
                                 (AllplanGeo.Point2D( - self.real_dim, 0), -self.concrete_cover_sides.back),
                                 (AllplanGeo.Point2D( self.length, 0), -self.concrete_cover_sides.top),
                                 (AllplanGeo.Point2D( self.length, -(self.thickness - self.haunchheight - 2 * self.bardiameter_stir_ver) ), -self.concrete_cover_sides.front),
                                 (AllplanGeo.Point2D( hp1_x, -( hp1_y - self.bardiameter_stir_ver)), -self.concrete_cover_sides.bottom),
                                 (self.concrete_cover_sides.top)])

        shape = shape_builder.CreateShape(shape_props)

        bending_roller_vec = AllplanUtil.VecDoubleList()
        bending_roller_vec.append(self.br_stir_ver_struc[0])     
        bending_roller_vec.append(self.br_stir_ver_struc[1])
        bending_roller_vec.append(self.br_stir_ver_struc[2])

        shape.SetBendingRoller(bending_roller_vec)


        if shape.IsValid() == True:
           
            shape.Rotate(RotationAngles(90, 0 , 0))

            shape1 = AllplanReinf.BendingShape(shape)

            place_pnt = AllplanGeo.Point3D(- self.bardiameter_stir_hor, self.concrete_cover_sides.right + self.bardiameter_stir_hor + self.bardiameter_stir_ver + self.bardiameter_stir_ver_struc / 2., self.thickness)

            shape1.Move(AllplanGeo.Vector3D(place_pnt)) 
            shape2 = AllplanReinf.BendingShape(shape1)
            shape2.Move(AllplanGeo.Vector3D(0, self.width - self.concrete_cover_sides.left - self.concrete_cover_sides.right - 2 * self.bardiameter_stir_hor - 2 * self.bardiameter_stir_ver - self.bardiameter_stir_ver_struc, 0)) 

            if self.left_slope or self.right_slope:
                shape1 = self.check_structural_mounting_stirrup_w_geometry(shape1)
                shape2 = self.check_structural_mounting_stirrup_w_geometry(shape2)
            
            # first structural iron
            self.m_model_ele_list.append(
                AllplanReinf.BarPlacement(self.start_bar_pos, 1, 
                                            AllplanGeo.Vector3D(0, 0, 0), 
                                            AllplanGeo.Point3D(0, 0, 0),
                                            AllplanGeo.Point3D(0, 0, 0), 
                                            shape1))  

            Select_Basics.create_com_prop_layer(self, self.layer_stir_ver_mount)
             
            
            # second structural iron
            self.m_model_ele_list.append(
                AllplanReinf.BarPlacement(self.start_bar_pos, 1, 
                                            AllplanGeo.Vector3D(0, 0, 0), 
                                            AllplanGeo.Point3D(0, 0, 0),
                                            AllplanGeo.Point3D(0, 0, 0), 
                                            shape2))  
             
            Select_Basics.create_com_prop_layer(self, self.layer_stir_ver_mount)

        return

    def check_structural_mounting_stirrup_w_geometry(self, shape):
        """
        Check mouting stirrup for collision with geometry

        Args:
            build_ele:  the building element.
        """
        shape_pol = shape.GetShapePolyline()
        shape_pol_modified = AllplanGeo.Polyline3D(shape_pol)
        shape_pol_modified = shape_pol_modified * self.placement_mat

        offset = 0

        # Get needed line from shape
        shape_line = AllplanGeo.Line2D(AllplanGeo.Point2D(shape_pol_modified[2]), AllplanGeo.Point2D(shape_pol_modified[1]))

        # Create geometry 2D contour
        left_slope = self.real_left_slope
        right_slope = self.real_right_slope

        geometry_polyline = AllplanGeo.Polyline2D()
        if self.side_type == "Left":
            geometry_polyline += AllplanGeo.Point2D(0,
                                           0)
            geometry_polyline += AllplanGeo.Point2D(self.real_column_width,
                                           0)
            geometry_polyline += AllplanGeo.Point2D(self.real_column_width - right_slope,
                                           self.real_column_length)
        if self.side_type == "Right":
            geometry_polyline += AllplanGeo.Point2D(left_slope,
                                           self.real_column_length)
            geometry_polyline += AllplanGeo.Point2D(0,
                                           0)
            geometry_polyline += AllplanGeo.Point2D(self.real_column_width,
                                           0)
        if self.side_type == "Bottom":
            geometry_polyline += AllplanGeo.Point2D(0,
                                           0)
            geometry_polyline += AllplanGeo.Point2D(left_slope,
                                           self.real_column_length)
            geometry_polyline += AllplanGeo.Point2D(self.real_column_width - right_slope,
                                           self.real_column_length)
            geometry_polyline += AllplanGeo.Point2D(self.real_column_width,
                                           0)

        i = 0 
        for line in geometry_polyline.GetLines():
            concrete_cover_line = line
            if self.side_type == "Left":
                if i == 0 :
                    _, concrete_cover_line = AllplanGeo.Offset(self.stirrup_concrete_cover.front + self.bardiameter_stir_ver_struc / 2., line)
                if i == 1 :
                    _, concrete_cover_line = AllplanGeo.Offset(self.stirrup_concrete_cover.right + self.bardiameter_stir_ver_struc / 2., line)
            if self.side_type == "Right":
                if i == 0 :
                    _, concrete_cover_line = AllplanGeo.Offset(self.stirrup_concrete_cover.left + self.bardiameter_stir_ver_struc / 2., line)
                if i == 1 :
                    _, concrete_cover_line = AllplanGeo.Offset(self.stirrup_concrete_cover.front + self.bardiameter_stir_ver_struc / 2., line)
            if self.side_type == "Bottom":
                if i == 0 :
                    _, concrete_cover_line = AllplanGeo.Offset(-(self.stirrup_concrete_cover.left + self.bardiameter_stir_ver_struc / 2.), line)
                if i == 1 :
                    _, concrete_cover_line = AllplanGeo.Offset(-(self.stirrup_concrete_cover.back + self.bardiameter_stir_ver_struc / 2.), line)
                if i == 2 :
                    _, concrete_cover_line = AllplanGeo.Offset(-(self.stirrup_concrete_cover.right + self.bardiameter_stir_ver_struc / 2.), line)

            err, intersect_pnt = AllplanGeo.IntersectionCalculus(concrete_cover_line, shape_line)
            if err:
                offset_dist = intersect_pnt.GetDistance(shape_line.GetEndPoint())
                if offset_dist > offset:
                    offset = offset_dist
            i += 1

        if offset:
            offset_vec = AllplanGeo.Vector3D(shape_pol[1], shape_pol[2])
            offset_vec.Normalize(offset)
            shape_pol[0] = shape_pol[0] + offset_vec
            shape_pol[1] = shape_pol[1] + offset_vec
            shape.SetShapePolyline(shape_pol)

        return shape
                      
          
def create_stirrup_with_hooks(length, width,
                    model_angles,
                    shape_props,
                    concrete_cover_props,
                    stirrup_type=AllplanReinf.StirrupType.Normal,
                    start_hook_angle=0.,
                    start_hook_length=0.,
                    end_hook_angle=0., 
                    end_hook_length=0.):
                  

    """
    Create a stirrup

    Return: Bar shape of the stirrup in world coordinates

    Parameter:  length                      Length of the geometry side
                width                       Width of the geometry side
                model_angles                Angles for the local to global shape transformation
                shape_props                 Shape properties
                concrete_cover_props        Concrete cover at the sides
                stirrup_type                Type of the stirrup

                    start_hook_angle, start_hook_length,
                    end_hook_angle, end_hook_length):
    """

    shape_builder = AllplanReinf.ReinforcementShapeBuilder()

    shape_builder.AddPoints([
                            (AllplanGeo.Point2D(0, 0), concrete_cover_props.left),
                            (AllplanGeo.Point2D(length, 0), concrete_cover_props.right),
                            (AllplanGeo.Point2D(length, width), concrete_cover_props.top),
                            (AllplanGeo.Point2D(0, width), concrete_cover_props.left),
                            (AllplanGeo.Point2D(0, 0), concrete_cover_props.bottom),
                            (concrete_cover_props.top)
                            ])



    if stirrup_type == AllplanReinf.StirrupType.Torsion:
        shape_builder.AddPoint(AllplanGeo.Point2D(0, width), concrete_cover_props.top, 0)

    shape = shape_builder.CreateStirrup(shape_props,
                                        stirrup_type)


    #----------------- Rotate the shape in the model

    if shape.IsValid() == True:
        shape.Rotate(model_angles)

    return shape



def column_corbel_shape_type3_main(corbel_elem, column_width_param, column_thickness, corbel_width, corbel_top,
                                anchorage_length, br_list,
                                shape_props, concrete_cover_sides, loop_pices_level):
    """
    Create the shape for the corbel type 3: Loops

    Return: Bar shape of the corbel in world coordinates

    Parameter:  corbel_elem         Corbel element object
                column_width        Column width
                column_thickness    Column thickness
                corbel_width        Corbel width
                corbel_top          Top position (z) of the corbel
                anchorage_length    Anchorage length in the Column
                br_list             bendingroller list
                shape_props         Shape properties
                concrete_cover_sides      Concrete cover at the shape sides
                loop_pices_level    pices of loops
    """
    left_angle = math.atan(corbel_elem.left_slope / corbel_elem.real_column_length)
    right_angle = math.atan(corbel_elem.right_slope / corbel_elem.real_column_length)
    clip_offset1 = 0
    clip_offset2 = 0
    distance_between_loops = 0
    column_width = column_width_param
    if corbel_elem.side_type == "Bottom" and column_width != corbel_elem.real_column_length:
        distance_between_loops = corbel_elem.real_column_length - column_width

    shape_builder = AllplanReinf.ReinforcementShapeBuilder()

    point1 = AllplanGeo.Point2D(0, corbel_elem.left_slope - distance_between_loops * math.sin(left_angle))
    point2 = AllplanGeo.Point2D(column_width, 0)
    point3 = AllplanGeo.Point2D(column_width + corbel_width, 0)
    point4 = AllplanGeo.Point2D(column_width + corbel_width, column_thickness)
    point5 = AllplanGeo.Point2D(column_width, column_thickness)
    point6 = AllplanGeo.Point2D(0, column_thickness - corbel_elem.right_slope + distance_between_loops * math.sin(right_angle))

    if corbel_elem.side_type == "Left" and corbel_elem.right_slope:
        if math.tan(right_angle) != 0:
                clip_offset1 = (corbel_elem.left_clipping * math.cos(left_angle)) * math.tan(right_angle)
                clip_offset2 = (corbel_elem.right_clipping * math.cos(left_angle)) * math.tan(right_angle)
        point1 = AllplanGeo.Point2D(corbel_elem.right_slope - clip_offset2, 0)
        point6 = AllplanGeo.Point2D(clip_offset1, column_thickness)
    if corbel_elem.side_type == "Right" and corbel_elem.left_slope:
        if math.tan(left_angle) != 0:
                clip_offset1 = (corbel_elem.left_clipping * math.cos(right_angle)) * math.tan(left_angle)
                clip_offset2 = (corbel_elem.right_clipping * math.cos(right_angle)) * math.tan(left_angle)
        point1 = AllplanGeo.Point2D(clip_offset1, 0)
        point6 = AllplanGeo.Point2D(corbel_elem.left_slope - clip_offset2, column_thickness)
        
    if corbel_elem.side_type == "Left" and corbel_elem.left_slope:
        rot_angle = AllplanGeo.Angle(left_angle)
        point1 = AllplanGeo.Point2D(0, 0)
        point1 = AllplanGeo.Rotate(point1, point2, rot_angle)
        dir_vec = AllplanGeo.Vector2D(point2, point1)

        clip_offset1 = corbel_elem.left_clipping * math.sin(left_angle)
        clip_offset2 = corbel_elem.right_clipping * math.sin(left_angle)
        if math.tan(right_angle) != 0:
                clip_offset1 = clip_offset1 + (corbel_elem.left_clipping * math.cos(left_angle)) * math.tan(right_angle)
                clip_offset2 = clip_offset2 + (corbel_elem.right_clipping * math.cos(left_angle)) * math.tan(right_angle)

        dir_vec.Normalize(column_width - corbel_elem.left_slope - corbel_elem.right_slope + clip_offset2)
        point1 = point2 + dir_vec
        dir_vec.Normalize(column_width - clip_offset1)
        point6 = point5 + dir_vec
            
    if corbel_elem.side_type == "Right" and corbel_elem.right_slope:
        rot_angle = AllplanGeo.Angle(-right_angle)
        point1 = AllplanGeo.Point2D(0, 0)
        point1 = AllplanGeo.Rotate(point1, point2, rot_angle)
        dir_vec = AllplanGeo.Vector2D(point2, point1)
        clip_offset1 = corbel_elem.left_clipping * math.sin(right_angle)
        clip_offset2 = corbel_elem.right_clipping * math.sin(right_angle)
        if math.tan(left_angle) != 0:
                clip_offset1 = clip_offset1 + (corbel_elem.left_clipping * math.cos(right_angle)) * math.tan(left_angle)
                clip_offset2 = clip_offset2 + (corbel_elem.right_clipping * math.cos(right_angle)) * math.tan(left_angle)

        dir_vec.Normalize(column_width - clip_offset1)
        point1 = point2 + dir_vec
        dir_vec.Normalize(column_width - corbel_elem.left_slope - corbel_elem.right_slope + clip_offset2)
        point6 = point5 + dir_vec

    shape_builder.AddPoints([
                                (point6, concrete_cover_sides.right),
                                (point1, concrete_cover_sides.back),
                                (point2, concrete_cover_sides.right),
                                (point3, concrete_cover_sides.right),
                                (point4, concrete_cover_sides.front),
                                (point5, concrete_cover_sides.left),
                                (point6, concrete_cover_sides.left),
                                (point1, concrete_cover_sides.back),
                                (concrete_cover_sides.right)
                                ])

    shape = shape_builder.CreateShape(shape_props)

    shape.Move(AllplanGeo.Vector3D(-column_width, 0, corbel_top - concrete_cover_sides.top - shape_props.diameter / 2.))

    if shape.IsValid() == True:
        shape_pol = shape.GetShapePolyline()
        shape_pol.Remove(0)
        shape_pol.RemoveLastPoint()
        shape_pol.Insert(shape_pol.GetStartPoint() + AllplanGeo.Vector3D(0, 0, - anchorage_length), 0)
        shape_pol += shape_pol.GetLastPoint() + AllplanGeo.Vector3D(0, 0, - anchorage_length)

        shape.SetShapePolyline(shape_pol)

        print(shape)

        bending_roller_vec = AllplanUtil.VecDoubleList()
        bending_roller_vec.append(br_list[0])      
        bending_roller_vec.append(br_list[1])
        bending_roller_vec.append(br_list[2])
        bending_roller_vec.append(br_list[3])

        shape.SetBendingRoller(bending_roller_vec)

    return shape

def column_corbel_shape_type3(corbel_elem, column_width, column_thickness, corbel_width, corbel_top,
                                anchorage_length,br_list,
                                model_angles,
                                shape_props, concrete_cover_sides, loop_pices_level):
    """
    Create the shape for the corbel type 3: Loops

    Return: Bar shape of the corbel in world coordinates

    Parameter:  corbel_elem         Corbel element object
                column_width        Column width
                column_thickness    Column thickness
                corbel_width        Corbel width
                corbel_top          Top position (z) of the corbel
                anchorage_length    Anchorage length in the Column
                br_list             bendingroller list
                model_angles        Angles for the local to global shape transformation
                shape_props         Shape properties
                concrete_cover_sides      Concrete cover at the shape sides
                loop_pices_level    pices of loops
    """

    left_angle = math.atan(corbel_elem.left_slope / corbel_elem.real_column_length)
    right_angle = math.atan(corbel_elem.right_slope / corbel_elem.real_column_length)

    shape_builder = AllplanReinf.ReinforcementShapeBuilder()

    shape_builder.AddPoints([(AllplanGeo.Point2D(0., - anchorage_length), 0),
                             (AllplanGeo.Point2D(0., 0.), -concrete_cover_sides.back),
                             (AllplanGeo.Point2D(column_width, 0.), -concrete_cover_sides.top),
                             (AllplanGeo.Point2D(column_width + corbel_width, 0.), -concrete_cover_sides.top),
                             (concrete_cover_sides.front + shape_props.diameter / 2)])

    shape_builder.SetSideLengthStart(anchorage_length)

    shape = shape_builder.CreateShape(shape_props)

    shape.Move(AllplanGeo.Vector3D(-column_width, corbel_top, 0.))

    if shape.IsValid() == True:
        shape.Rotate(model_angles)

        shape_pol = shape.GetShapePolyline()
        if loop_pices_level == 1:
            shape_pol1 = AllplanGeo.Move(shape_pol, AllplanGeo.Vector3D(0, column_thickness - concrete_cover_sides.left - concrete_cover_sides.right - shape_props.diameter, 0))
        else: 
            shape_pol1 = AllplanGeo.Move(shape_pol, AllplanGeo.Vector3D(0, column_thickness  - shape_props.diameter, 0))
            
        for i in range(3, -1, -1):
            shape_pol += shape_pol1[i]

        shape.SetShapePolyline(shape_pol)

        bending_roller_vec = AllplanUtil.VecDoubleList()
        bending_roller_vec.append(br_list[0])      
        bending_roller_vec.append(br_list[1])
        bending_roller_vec.append(br_list[2])
        bending_roller_vec.append(br_list[3])

        shape.SetBendingRoller(bending_roller_vec)

    return shape


class ConcreteCover:
    def __init__(self, left, right, front, back, top, bottom):
        self.left   = left
        self.right  = right
        self.front  = front
        self.back   = back
        self.top    = top
        self.bottom = bottom
