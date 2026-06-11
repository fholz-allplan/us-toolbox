"""
Script for Column_Geo_Body.py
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

from StdReinfShapeBuilder.ConcreteCoverProperties import ConcreteCoverProperties
from StdReinfShapeBuilder.ReinforcementShapeProperties import ReinforcementShapeProperties
from StdReinfShapeBuilder.RotationAngles import RotationAngles
from StdReinfShapeBuilder.BarShapePlacementUtil import BarShapePlacementUtil

import StdReinfShapeBuilder.BarPlacementUtil as BarUtil

from  .PP_Interpret_Basics import Select_Basics

print('Load Column_Geo_Body.py')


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
    element = column_geo(doc)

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
    
    element = column_geo(doc)

    return create_element(build_ele_list, build_ele_composite, doc)



class column_geo():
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

        self.startpoint = []
        self.coverpoint = []


    def create(self, build_ele_list, build_ele_composite):
        """
        Create the elements

        Args:
            build_ele:  the building element.

        Returns:
            tuple  with created elements, handles and reinforcement.
        """
        #print('Create the column_geo_body')
        
        if self.import_parameter_list(build_ele_list) == False:
            return (self.m_model_ele_list, self.m_handle_list)

        if self.create_geometry() == False:
            return (self.m_model_ele_list, self.m_handle_list)

        build_ele_list_indx = 2
        if build_ele_list[build_ele_list_indx].WithReinforcement.value:  

            if self.create_reinforcement_stirrup_mod(build_ele_list) == False:
                return []  
               
            if self.create_reinforcement_longbar_hooks_new_mod(build_ele_list) == False:
                return [] 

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
        self.height                 = build_ele.Height.value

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
        self.ref_pnt_x              = self.length / 2
        self.ref_pnt_y              = self.width / 2
        self.ref_pnt_z              = 0

        if self.ffreinforcement:
            # FF-reinforcement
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

        #------------------ assign the style parameter
        Select_Basics.import_design_values(self, build_ele_list) 

        build_ele = build_ele_list[2]

        self.bending_roller         = build_ele.BendingRoller.value
        self.concrete_grade         = build_ele.ConcreteGrade.value
        self.steel_grade            = build_ele.SteelGrade.value

        #Column-Bottom: Stirrup area 1
        self.length_stir_1          = build_ele.Length_Stir_1.value
        self.diameter_stir_1        = build_ele.Diameter_Stir_1.value
        self.distance_stir_1        = build_ele.Distance_Stir_1.value

        #Stirrup area II+III
        self.use_stirrup_areaIII    = build_ele.Use_Stirrup_AreaIII.value

        #Stirrup area III
        self.length_stir_3          = build_ele.Length_Stir_3.value
        self.diameter_stir_3        = build_ele.Diameter_Stir_3.value
        self.distance_stir_3        = build_ele.Distance_Stir_3.value

        #Stirrup area II
        build_ele_list[2].Length_Stir_2.value = self.height - self.length_stir_1  - self.length_stir_3
        self.length_stir_2          = build_ele.Length_Stir_2.value
        self.diameter_stir_2        = build_ele.Diameter_Stir_2.value
        self.distance_stir_2        = build_ele.Distance_Stir_2.value

        #ConcreteCover_Stirrup-Front-Bacck-Left-Right
        self.concretecoverfront         = build_ele.ConcreteCoverFront.value
        self.concretecoverback          = build_ele.ConcreteCoverBack.value
        self.concretecoverleft          = build_ele.ConcreteCoverLeft.value
        self.concretecoverright         = build_ele.ConcreteCoverRight.value

        #ConcreteCover_Stirrup-Top-Bottom
        self.concretecovertop           = build_ele.ConcreteCoverTop.value
        self.concretecoverbottom        = build_ele.ConcreteCoverBottom.value

        #LongidutionalBar - corner bars
        self.number_corner_bars         = build_ele.Number_Corner_Bars.value
        self.gab_corner_bars            = build_ele.Gab_Corner_Bars.value
        self.diameter_longbar_corner    = build_ele.Diameter_LongBar_Corner.value
        self.overlapping_longbar_corner = build_ele.Overlapping_LongBar_Corner.value

        #ConcreteCover_corner bars - top - bottom
        self.concretecovertoplongcorner     = build_ele.ConcreteCoverTopLongCorner.value
        self.concretecoverbottomlongcorner  = build_ele.ConcreteCoverBottomLongCorner.value

        #Longbars-L
        self.use_longbars_l           = build_ele.Use_Longbars_L.value

        #LongidutionalBar
        self.count_longbar_l          = build_ele.CountLongBar_L.value + 2  
        self.diameter_longbar_l       = build_ele.Diameter_LongBar_L.value
        self.overlapping_longbar_l    = build_ele.Overlapping_LongBar_L.value

        #ConcreteCover_long bars - top - bottom
        self.concretecovertoplonglaterall         = build_ele.ConcreteCoverTopLongLateralL.value
        self.concretecoverbottomlonglaterall      = build_ele.ConcreteCoverBottomLongLateralL.value

        #Longbars_W
        self.use_longbars_w           = build_ele.Use_Longbars_W.value
        #LongidutionalBar
        self.count_longbar_w          = build_ele.CountLongBar_W.value + 2  
        self.diameter_longbar_w       = build_ele.Diameter_LongBar_W.value
        self.overlapping_longbar_w    = build_ele.Overlapping_LongBar_W.value

        #ConcreteCover_long bars - top - bottom
        self.concretecovertoplonglateralw        = build_ele.ConcreteCoverTopLongLateralW.value
        self.concretecoverbottomlonglateralw     = build_ele.ConcreteCoverBottomLongLateralW.value

        #reinforcement_layer
        self.layer_stir             = build_ele.Layer_Stir.value
        self.layer_long_corner      = build_ele.Layer_Long_Corner.value
        self.layer_long_lateral_l   = build_ele.Layer_Long_Lateral_L.value
        self.layer_long_lateral_w   = build_ele.Layer_Long_Lateral_W.value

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

        #set the properties
        com_prop = Select_Basics.create_com_prop(self)  

        #create the final polyhedron
        err, polyhedron = AllplanGeo.CreatePolyhedron(traverse1, traverse2)

        self.m_model_ele_list.append(AllplanBasisElements.ModelElement3D(com_prop, polyhedron))

        return True


    def create_handle_body(self) :
        """
        Create the element handles

        Args:
            build_ele:  the building element.
        """

        polyhedron = self.m_model_ele_list[0].GetGeometryObject()
        #------------------ Create the handles

        #column-top
        handlepoint = AllplanGeo.Point3D(polyhedron[2])  
        handlepoint.X = 0.

        handlerefpoint = AllplanGeo.Point3D(polyhedron[3])  
        handlerefpoint.X = 0.

        handle_col_z =   HandleProperties("Handle_z",
                                          handlepoint,
                                          handlerefpoint,
                                          [("Height", HandleDirection.z_dir),], 
                                          HandleDirection.z_dir, True, 1.0)

        #transform the handle
        handlemat3D = AllplanGeo.Matrix3D()
        handlemat3D.Translate(AllplanGeo.Vector3D(self.abs_refpkt_x,self.abs_refpkt_y,self.abs_refpkt_z))
        HandleProperties.transform(handle_col_z , handlemat3D)

        self.m_handle_list.append(handle_col_z)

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
                                                   [("Length", HandleDirection.point_dir)], 
                                                   HandleDirection.point_dir, True, fact_handle)

        #transform the handle
        handlemat3D = AllplanGeo.Matrix3D()

        #rotaton
        rot_angles = RotationAngles(self.rot_x,self.rot_y,self.rot_z)
        handle_column_len.transform(rot_angles.get_rotation_matrix())

        #translation
        handlemat3D.Translate(AllplanGeo.Vector3D(self.abs_refpkt_x ,self.abs_refpkt_y  ,self.abs_refpkt_z ))
        HandleProperties.transform(handle_column_len , handlemat3D)

        self.m_handle_list.append(handle_column_len)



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
                                                     [("Width", HandleDirection.point_dir)], 
                                                     HandleDirection.point_dir, True, fact_handle)


        #transform the handle
        handlemat3D = AllplanGeo.Matrix3D()

        #rotaton
        rot_angles = RotationAngles(self.rot_x,self.rot_y,self.rot_z)
        handle_beam_with_l.transform(rot_angles.get_rotation_matrix())

        #translation
        handlemat3D.Translate(AllplanGeo.Vector3D(self.abs_refpkt_x ,self.abs_refpkt_y  ,self.abs_refpkt_z ))
        HandleProperties.transform(handle_beam_with_l , handlemat3D)

        self.m_handle_list.append(handle_beam_with_l)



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
                                          [("Height", HandleDirection.point_dir)], 
                                          HandleDirection.point_dir, True, 1.0)

        #transform the handle
        handlemat3D = AllplanGeo.Matrix3D()

        #rotaton
        rot_angles = RotationAngles(self.rot_x,self.rot_y,self.rot_z)
        handle_col_z.transform(rot_angles.get_rotation_matrix())

        #translation
        handlemat3D.Translate(AllplanGeo.Vector3D(self.abs_refpkt_x ,self.abs_refpkt_y  ,self.abs_refpkt_z ))
        HandleProperties.transform(handle_col_z , handlemat3D)

        self.m_handle_list.append(handle_col_z)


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
        handlemat3D.Translate(AllplanGeo.Vector3D(self.abs_refpkt_x ,self.abs_refpkt_y  ,self.abs_refpkt_z ))
        HandleProperties.transform(handle_column_gamma , handlemat3D)

        self.m_handle_list.append(handle_column_gamma)



    def create_reinforcement_stirrup_mod(self,build_ele_list) :
        """
        Create reinforcement elements_stirrups
        Local shape --> "true"

        Args:
            build_ele:  the building element.
        """          
        concrete_cover_props = ConcreteCoverProperties(self.concretecoverleft, self.concretecoverright, self.concretecoverback, self.concretecoverfront)

        shapes = []

        shape_props = ReinforcementShapeProperties.rebar(self.diameter_stir_1, self.bending_roller, self.steel_grade, -1, AllplanReinf.BendingShapeType.ColumnStirrup)

        shape = GeneralShapeBuilder.create_stirrup(self.length, self.width,
                                                   RotationAngles(0,0,0),
                                                   shape_props,
                                                   concrete_cover_props,
                                                   AllplanReinf.StirrupType.Normal)
        

        shape.Move(AllplanGeo.Vector3D(self.length/2, self.width/2, 0))
        shapes.append(shape)

        #----------------- set the longbar placement shape with the real world coordinates

        global_shape = AllplanReinf.BendingShape(shape)

        global_shape.Move(AllplanGeo.Vector3D(-self.length/2, -self.width/2, 0))

        self.placement_util = BarShapePlacementUtil()

        self.placement_util.add_shape(0, global_shape)

        shape_props = ReinforcementShapeProperties.rebar(self.diameter_stir_2, self.bending_roller, self.steel_grade, -1, AllplanReinf.BendingShapeType.ColumnStirrup)

        shape = GeneralShapeBuilder.create_stirrup(self.length, self.width,
                                                   RotationAngles(0,0,0),
                                                   shape_props,
                                                   concrete_cover_props,
                                                   AllplanReinf.StirrupType.Normal)

        shape.Move(AllplanGeo.Vector3D(self.length/2, self.width/2, 0))

        shapes.append(shape)

        shape_props = ReinforcementShapeProperties.rebar(self.diameter_stir_3, self.bending_roller, self.steel_grade, -1,AllplanReinf.BendingShapeType.ColumnStirrup)
        ReinforcementShapeProperties

        shape = GeneralShapeBuilder.create_stirrup(self.length, self.width,
                                                   RotationAngles(0,0,0),
                                                   shape_props,
                                                   concrete_cover_props,
                                                   AllplanReinf.StirrupType.Normal)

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
                                                                        self.concretecoverbottom,
                                                                        self.concretecovertop)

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
                                                                                AllplanGeo.Point3D(-self.length/2, -self.width/2, 0),
                                                                                AllplanGeo.Point3D(-self.length/2, -self.width/2, self.height),
                                                                                self.concretecoverbottom,
                                                                                self.concretecovertop, 
                                                                                self.distance_stir_1))
            Select_Basics.create_com_prop_layer(self, self.layer_stir)


        return True


    def create_reinforcement_longbar_hooks_new_mod(self,build_ele_list):
        """
        Create reinforcement elements_longitutional bars
        Local shape --> "true"

        Args:
            build_ele:  the building element.
        """

        #global values
        concrete_cover_props = ConcreteCoverProperties.all(0)
        concrete_cover_props = ConcreteCoverProperties.left_right(self.concretecoverbottomlongcorner, self.concretecovertoplongcorner)

        shapes = []

        #calculate the first corner-bar
        #corner bars(nr.in shape: 2,3,4,5)
        ref_pnt = AllplanGeo.Point3D()

        placement_shape_props = ReinforcementShapeProperties.rebar(self.diameter_longbar_corner, self.bending_roller, self.steel_grade, -1,
                                                                    AllplanReinf.BendingShapeType.LongitudinalBar)

       #calculation from the translation of the corner-bars (pices>1) in x/y-direction depends on the body-site
        for iside in range(3,7): 
            shape_cover_line, placement_cover_left, placement_cover_right = \
                self.placement_util.get_placement_at_shape_side(0, iside-1, 0.1, True, self.diameter_longbar_corner,
                                                                RotationAngles(0, 0, 0))
            if iside == 3: # save y-value
                self.coverpoint.append(shape_cover_line.StartPoint.Y)
            if iside == 4: # save x-value
                self.coverpoint.append(shape_cover_line.StartPoint.X)
            if iside == 5: # save y-value
                self.coverpoint.append(shape_cover_line.StartPoint.Y)
            if iside == 6: # save x-value
                self.coverpoint.append(shape_cover_line.StartPoint.X)


       # corner_bars
        for i_corner in range(2,6):
            ref_pnt = self.placement_util.get_placement_in_corner(0, i_corner-1, self.diameter_longbar_corner,RotationAngles(0, 0, 0))

            placement_shape = GeneralShapeBuilder.create_longitudinal_shape_with_hooks(self.height + self.overlapping_longbar_corner, 
                                                                                         RotationAngles(0,-90,0),
                                                                                         placement_shape_props,
                                                                                         concrete_cover_props,-1,-1)

            # save startpoints:
            self.startpoint.append(ref_pnt.X)   #corner-bar
            self.startpoint.append(ref_pnt.Y)
            self.startpoint.append(ref_pnt.X)   #first bar
            self.startpoint.append(ref_pnt.Y)
            self.startpoint.append(ref_pnt.X)   #second bar
            self.startpoint.append(ref_pnt.Y)

            placement_shape.Move(AllplanGeo.Vector3D(ref_pnt))

            shapes.append(placement_shape)

            #first corner bar
            placement = AllplanReinf.BarPlacement(self.start_bar_pos, 1, 
                                                    AllplanGeo.Vector3D(), 
                                                    ref_pnt,
                                                    ref_pnt, 
                                                    placement_shape)

            self.m_model_ele_list.append(placement)

            Select_Basics.create_com_prop_layer(self, self.layer_long_corner)

        
            #more as one corner bar:
            # 1.corner - nr: 2
            if self.number_corner_bars >= 2:

                if i_corner == 2:

                    placement_shape.Move(AllplanGeo.Vector3D(- self.gab_corner_bars,- ref_pnt.Y + self.coverpoint[0], 0.))

                    placement = AllplanReinf.BarPlacement(self.start_bar_pos, 1, 
                                                            AllplanGeo.Vector3D(), 
                                                            ref_pnt,
                                                            ref_pnt, 
                                                            placement_shape)
                                    
                    self.m_model_ele_list.append(placement)

                    Select_Basics.create_com_prop_layer(self, self.layer_long_corner)

                    self.startpoint[5-1] = self.startpoint[5-1] - self.gab_corner_bars


            if self.number_corner_bars == 3:

                if i_corner == 2:

                    placement_shape.Move(AllplanGeo.Vector3D(self.gab_corner_bars + (- ref_pnt.X + self.coverpoint[3]), - self.gab_corner_bars, 0.))

                    placement = AllplanReinf.BarPlacement(self.start_bar_pos, 1, 
                                                            AllplanGeo.Vector3D(), 
                                                            ref_pnt,
                                                            ref_pnt, 
                                                            placement_shape)
                                    
                    self.m_model_ele_list.append(placement)

                    Select_Basics.create_com_prop_layer(self, self.layer_long_corner)

                    self.startpoint[4-1] = self.startpoint[4-1] - self.gab_corner_bars



            if self.number_corner_bars == 5:

                if i_corner == 2:

                    placement_shape.Move(AllplanGeo.Vector3D(- self.gab_corner_bars, 0., 0.))

                    placement = AllplanReinf.BarPlacement(self.start_bar_pos, 1, 
                                                            AllplanGeo.Vector3D(), 
                                                            ref_pnt,
                                                            ref_pnt, 
                                                            placement_shape)
                                    
                    self.m_model_ele_list.append(placement)

                    Select_Basics.create_com_prop_layer(self, self.layer_long_corner)

                    self.startpoint[5-1] = self.startpoint[5-1] - self.gab_corner_bars


                    placement_shape.Move(AllplanGeo.Vector3D(2 * self.gab_corner_bars + (- ref_pnt.X + self.coverpoint[3]),  - self.gab_corner_bars, 0.))

                    placement = AllplanReinf.BarPlacement(self.start_bar_pos, 1, 
                                                            AllplanGeo.Vector3D(), 
                                                            ref_pnt,
                                                            ref_pnt, 
                                                            placement_shape)
                                    
                    self.m_model_ele_list.append(placement)

                    Select_Basics.create_com_prop_layer(self, self.layer_long_corner)

                    self.startpoint[4-1] = self.startpoint[4-1] - self.gab_corner_bars

                    placement_shape.Move(AllplanGeo.Vector3D(0,  - self.gab_corner_bars, 0.))

                    placement = AllplanReinf.BarPlacement(self.start_bar_pos, 1, 
                                                            AllplanGeo.Vector3D(), 
                                                            ref_pnt,
                                                            ref_pnt, 
                                                            placement_shape)
                                    
                    self.m_model_ele_list.append(placement)

                    Select_Basics.create_com_prop_layer(self, self.layer_long_corner)

                    self.startpoint[4-1] = self.startpoint[4-1] - self.gab_corner_bars


            # 2.corner - nr: 3
            if self.number_corner_bars >= 2:

                if i_corner == 3:

                    placement_shape.Move(AllplanGeo.Vector3D(+ self.gab_corner_bars, - ref_pnt.Y + self.coverpoint[0], 0.))

                    placement = AllplanReinf.BarPlacement(self.start_bar_pos, 1, 
                                                            AllplanGeo.Vector3D(), 
                                                            ref_pnt,
                                                            ref_pnt, 
                                                            placement_shape)
                                    
                    self.m_model_ele_list.append(placement)

                    Select_Basics.create_com_prop_layer(self, self.layer_long_corner)

                    self.startpoint[9-1] = self.startpoint[9-1] + self.gab_corner_bars


            if self.number_corner_bars == 3:

                if i_corner == 3:

                    placement_shape.Move(AllplanGeo.Vector3D(- self.gab_corner_bars - (ref_pnt.X - self.coverpoint[1]), - self.gab_corner_bars, 0.))

                    placement = AllplanReinf.BarPlacement(self.start_bar_pos, 1, 
                                                            AllplanGeo.Vector3D(), 
                                                            ref_pnt,
                                                            ref_pnt, 
                                                            placement_shape)
                                    
                    self.m_model_ele_list.append(placement)

                    Select_Basics.create_com_prop_layer(self, self.layer_long_corner)

                    self.startpoint[12-1] = self.startpoint[12-1] - self.gab_corner_bars



            if self.number_corner_bars == 5:

                if i_corner == 3:

                    placement_shape.Move(AllplanGeo.Vector3D(+ self.gab_corner_bars, 0., 0.))

                    placement = AllplanReinf.BarPlacement(self.start_bar_pos, 1, 
                                                            AllplanGeo.Vector3D(), 
                                                            ref_pnt,
                                                            ref_pnt, 
                                                            placement_shape)
                                    
                    self.m_model_ele_list.append(placement)

                    Select_Basics.create_com_prop_layer(self, self.layer_long_corner)

                    self.startpoint[9-1] = self.startpoint[9-1] + self.gab_corner_bars

                    placement_shape.Move(AllplanGeo.Vector3D(- (2 * self.gab_corner_bars) + (- ref_pnt.X + self.coverpoint[1]),  - self.gab_corner_bars, 0.))

                    placement = AllplanReinf.BarPlacement(self.start_bar_pos, 1, 
                                                            AllplanGeo.Vector3D(), 
                                                            ref_pnt,
                                                            ref_pnt, 
                                                            placement_shape)
                                    
                    self.m_model_ele_list.append(placement)

                    Select_Basics.create_com_prop_layer(self, self.layer_long_corner)

                    self.startpoint[12-1] = self.startpoint[12-1] - self.gab_corner_bars

                    placement_shape.Move(AllplanGeo.Vector3D(0,  - self.gab_corner_bars, 0.))

                    placement = AllplanReinf.BarPlacement(self.start_bar_pos, 1, 
                                                            AllplanGeo.Vector3D(), 
                                                            ref_pnt,
                                                            ref_pnt, 
                                                            placement_shape)
                                    
                    self.m_model_ele_list.append(placement)

                    Select_Basics.create_com_prop_layer(self, self.layer_long_corner)

                    self.startpoint[12-1] = self.startpoint[12-1] - self.gab_corner_bars

             # 3.corner - nr: 4
            if self.number_corner_bars >= 2:

                if i_corner == 4:

                    placement_shape.Move(AllplanGeo.Vector3D(+ self.gab_corner_bars,- ref_pnt.Y + self.coverpoint[2], 0.))

                    placement = AllplanReinf.BarPlacement(self.start_bar_pos, 1, 
                                                            AllplanGeo.Vector3D(), 
                                                            ref_pnt,
                                                            ref_pnt, 
                                                            placement_shape)
                                    
                    self.m_model_ele_list.append(placement)

                    Select_Basics.create_com_prop_layer(self, self.layer_long_corner)

                    self.startpoint[17-1] = self.startpoint[17-1] + self.gab_corner_bars


            if self.number_corner_bars == 3:

                if i_corner == 4:

                    placement_shape.Move(AllplanGeo.Vector3D(-self.gab_corner_bars + ( - ref_pnt.X + self.coverpoint[1]), + self.gab_corner_bars, 0.))

                    placement = AllplanReinf.BarPlacement(self.start_bar_pos, 1, 
                                                            AllplanGeo.Vector3D(), 
                                                            ref_pnt,
                                                            ref_pnt, 
                                                            placement_shape)
                                    
                    self.m_model_ele_list.append(placement)

                    Select_Basics.create_com_prop_layer(self, self.layer_long_corner)

                    self.startpoint[16-1] = self.startpoint[16-1] + self.gab_corner_bars



            if self.number_corner_bars == 5:

                if i_corner == 4:

                    placement_shape.Move(AllplanGeo.Vector3D(+ self.gab_corner_bars, 0., 0.))

                    placement = AllplanReinf.BarPlacement(self.start_bar_pos, 1, 
                                                            AllplanGeo.Vector3D(), 
                                                            ref_pnt,
                                                            ref_pnt, 
                                                            placement_shape)
                                    
                    self.m_model_ele_list.append(placement)

                    Select_Basics.create_com_prop_layer(self, self.layer_long_corner)

                    self.startpoint[17-1] = self.startpoint[17-1] + self.gab_corner_bars

                    placement_shape.Move(AllplanGeo.Vector3D(- (2 * self.gab_corner_bars) + (- ref_pnt.X + self.coverpoint[1]),  + self.gab_corner_bars, 0.))

                    placement = AllplanReinf.BarPlacement(self.start_bar_pos, 1, 
                                                            AllplanGeo.Vector3D(), 
                                                            ref_pnt,
                                                            ref_pnt, 
                                                            placement_shape)
                                    
                    self.m_model_ele_list.append(placement)

                    Select_Basics.create_com_prop_layer(self, self.layer_long_corner)

                    self.startpoint[16-1] = self.startpoint[16-1] + self.gab_corner_bars

                    placement_shape.Move(AllplanGeo.Vector3D(0,  + self.gab_corner_bars, 0.))

                    placement = AllplanReinf.BarPlacement(self.start_bar_pos, 1, 
                                                            AllplanGeo.Vector3D(), 
                                                            ref_pnt,
                                                            ref_pnt, 
                                                            placement_shape)
                                    
                    self.m_model_ele_list.append(placement)

                    Select_Basics.create_com_prop_layer(self, self.layer_long_corner)

                    self.startpoint[16-1] = self.startpoint[16-1] + self.gab_corner_bars


            # 4.corner - nr: 5
            if self.number_corner_bars >= 2:

                if i_corner == 5:

                    placement_shape.Move(AllplanGeo.Vector3D(- self.gab_corner_bars,- ref_pnt.Y + self.coverpoint[2], 0.))

                    placement = AllplanReinf.BarPlacement(self.start_bar_pos, 1, 
                                                            AllplanGeo.Vector3D(), 
                                                            ref_pnt,
                                                            ref_pnt, 
                                                            placement_shape)
                                    
                    self.m_model_ele_list.append(placement)

                    Select_Basics.create_com_prop_layer(self, self.layer_long_corner)

                    self.startpoint[21-1] = self.startpoint[21-1] - self.gab_corner_bars


            if self.number_corner_bars == 3:

                if i_corner == 5:

                    placement_shape.Move(AllplanGeo.Vector3D(self.gab_corner_bars + (- ref_pnt.X + self.coverpoint[3]), + self.gab_corner_bars, 0.))

                    placement = AllplanReinf.BarPlacement(self.start_bar_pos, 1, 
                                                            AllplanGeo.Vector3D(), 
                                                            ref_pnt,
                                                            ref_pnt, 
                                                            placement_shape)
                                    
                    self.m_model_ele_list.append(placement)

                    Select_Basics.create_com_prop_layer(self, self.layer_long_corner)

                    self.startpoint[24-1] = self.startpoint[24-1] + self.gab_corner_bars



            if self.number_corner_bars == 5:

                if i_corner == 5:

                    placement_shape.Move(AllplanGeo.Vector3D(- self.gab_corner_bars, 0., 0.))

                    placement = AllplanReinf.BarPlacement(self.start_bar_pos, 1, 
                                                            AllplanGeo.Vector3D(), 
                                                            ref_pnt,
                                                            ref_pnt, 
                                                            placement_shape)
                                    
                    self.m_model_ele_list.append(placement)

                    Select_Basics.create_com_prop_layer(self, self.layer_long_corner)

                    self.startpoint[21-1] = self.startpoint[21-1] - self.gab_corner_bars


                    placement_shape.Move(AllplanGeo.Vector3D(2 * self.gab_corner_bars + (- ref_pnt.X + self.coverpoint[3]),  + self.gab_corner_bars, 0.))

                    placement = AllplanReinf.BarPlacement(self.start_bar_pos, 1, 
                                                            AllplanGeo.Vector3D(), 
                                                            ref_pnt,
                                                            ref_pnt, 
                                                            placement_shape)
                                    
                    self.m_model_ele_list.append(placement)

                    Select_Basics.create_com_prop_layer(self, self.layer_long_corner)

                    self.startpoint[24-1] = self.startpoint[24-1] + self.gab_corner_bars

                    placement_shape.Move(AllplanGeo.Vector3D(0,  + self.gab_corner_bars, 0.))

                    placement = AllplanReinf.BarPlacement(self.start_bar_pos, 1, 
                                                            AllplanGeo.Vector3D(), 
                                                            ref_pnt,
                                                            ref_pnt, 
                                                            placement_shape)
                                    
                    self.m_model_ele_list.append(placement)

                    Select_Basics.create_com_prop_layer(self, self.layer_long_corner)

                    self.startpoint[24-1] = self.startpoint[24-1] + self.gab_corner_bars




        # Longbars_L
        if self.use_longbars_l:
            #global values
            concrete_cover_props = ConcreteCoverProperties.all(0)
            concrete_cover_props = ConcreteCoverProperties.left_right(self.concretecoverbottomlonglaterall, self.concretecovertoplonglaterall)

            #global values
            shape_props = ReinforcementShapeProperties.rebar(self.diameter_longbar_l, self.bending_roller, self.steel_grade, -1,
                                                             AllplanReinf.BendingShapeType.LongitudinalBar)

            # vertical bars between the corner bars
            for iside in range(3,7,2): 
 
                shape = GeneralShapeBuilder.create_longitudinal_shape_with_hooks(self.height + self.overlapping_longbar_l, 
                                                                                 RotationAngles(0,-90,0),
                                                                                 shape_props,
                                                                                 concrete_cover_props,-1,-1)

                shapes.append(shape)

                shape_cover_line, placement_cover_left, placement_cover_right = \
                    self.placement_util.get_placement_at_shape_side(0, iside-1, 0.1, True, self.diameter_longbar_l,
                                                                    RotationAngles(0, 0, 0))


                # calculation for the star-end-points of the cover-line
                if iside == 3:
                    shape_cover_line.SetStartPoint(AllplanGeo.Point2D(self.startpoint[5-1], shape_cover_line.StartPoint.Y))
                    shape_cover_line.SetEndPoint(AllplanGeo.Point2D(self.startpoint[9-1], shape_cover_line.EndPoint.Y))
                if iside == 5:
                    shape_cover_line.SetStartPoint(AllplanGeo.Point2D(self.startpoint[17-1], shape_cover_line.StartPoint.Y))
                    shape_cover_line.SetEndPoint(AllplanGeo.Point2D( self.startpoint[21-1], shape_cover_line.EndPoint.Y))

                shape_cover_line3d = AllplanGeo.Line3D(shape_cover_line)

                placement = LinearBarBuilder.create_linear_bar_placement_from_to_by_count(self.start_bar_pos, shape,
                                                                                          shape_cover_line3d.StartPoint,
                                                                                          shape_cover_line3d.EndPoint,
                                                                                          0., 0.,
                                                                                          self.count_longbar_l,True, 1 ,1)

                self.m_model_ele_list.append(placement) 

                Select_Basics.create_com_prop_layer(self, self.layer_long_lateral_l)


        # Longbars_W
        if self.use_longbars_w:
            #global values
            concrete_cover_props = ConcreteCoverProperties.all(0)
            concrete_cover_props = ConcreteCoverProperties.left_right(self.concretecoverbottomlonglateralw, self.concretecovertoplonglateralw)

                 
            #global values
            shape_props = ReinforcementShapeProperties.rebar(self.diameter_longbar_w, self.bending_roller, self.steel_grade, -1,
                                                             AllplanReinf.BendingShapeType.LongitudinalBar)

            # vertical bars between the corner bars
            for iside in range(4,7,2): 
 
                shape = GeneralShapeBuilder.create_longitudinal_shape_with_hooks(self.height + self.overlapping_longbar_w, 
                                                                                 RotationAngles(0,-90,0),
                                                                                 shape_props,
                                                                                 concrete_cover_props,-1,-1)

                shapes.append(shape)

                shape_cover_line, placement_cover_left, placement_cover_right = \
                    self.placement_util.get_placement_at_shape_side(0, iside-1, 0.1, True, self.diameter_longbar_w,
                                                                    RotationAngles(0, 0, 0))


                # calculation for the star-end-points of the cover-line
                if iside == 4:
                    shape_cover_line.SetStartPoint(AllplanGeo.Point2D(shape_cover_line.StartPoint.X, self.startpoint[12-1]))
                    shape_cover_line.SetEndPoint(AllplanGeo.Point2D(shape_cover_line.EndPoint.X, self.startpoint[16-1]))
                if iside == 6:
                    shape_cover_line.SetStartPoint(AllplanGeo.Point2D(shape_cover_line.StartPoint.X, self.startpoint[24-1]))
                    shape_cover_line.SetEndPoint(AllplanGeo.Point2D(shape_cover_line.EndPoint.X, self.startpoint[4-1]))

                shape_cover_line3d = AllplanGeo.Line3D(shape_cover_line)

                placement = LinearBarBuilder.create_linear_bar_placement_from_to_by_count(self.start_bar_pos, shape,
                                                                                          shape_cover_line3d.StartPoint,
                                                                                          shape_cover_line3d.EndPoint,
                                                                                          0., 0.,
                                                                                          self.count_longbar_w,True, 1 ,1)

                self.m_model_ele_list.append(placement) 

                Select_Basics.create_com_prop_layer(self, self.layer_long_lateral_w)

        return



