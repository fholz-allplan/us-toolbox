"""
Script for Beam_Geo_Cantilever.py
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

import StdReinfShapeBuilder.GeneralReinfShapeBuilder as GeneralShapeBuilder
import StdReinfShapeBuilder.LinearBarPlacementBuilder as LinearBarBuilder
import StdReinfShapeBuilder.CorbelReinfShapeBuilder as CorbelShapeBuilder

from StdReinfShapeBuilder.ConcreteCoverProperties import ConcreteCoverProperties
from StdReinfShapeBuilder.ReinforcementShapeProperties import ReinforcementShapeProperties
from StdReinfShapeBuilder.RotationAngles import RotationAngles
from StdReinfShapeBuilder.BarShapePlacementUtil import BarShapePlacementUtil

from  .PP_Interpret_Basics import Select_Basics

print('Load Beam_Geo_Cantilever.py')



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
    element = cantilever_geo(doc)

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

    element = cantilever_geo(doc)

    return create_element(build_ele_list, build_ele_composite, doc)


class cantilever_geo():
    """
    Definition of class cantilever_geo
    """

    def __init__(self, doc):
        """
        Initialisation of class cantilever_geo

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
        #print('Create the cantilever_geo')

        if self.import_parameter_list(build_ele_list) == False:
            return (self.m_model_ele_list, self.m_handle_list)

        if self.create_geometry() == False:
            return (self.m_model_ele_list, self.m_handle_list)
#
        build_ele_list_indx = 2
        if build_ele_list[build_ele_list_indx].WithReinforcement.value:        

            if self.create_reinforcement_stirrup_candilever(build_ele_list) == False:
                return [] 
                
            if self.create_reinforcement_longbar_hooks_new(build_ele_list) == False:
                return [] 
#
        #Transformation
        if Select_Basics.transform_model(self) == False:
            return (self.m_model_ele_list, self.m_handle_list)

        if len(self.m_model_ele_list)  and  self.create_handle_body() == False:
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
        self.length                = build_ele.Length.value
        self.width                 = build_ele.Width.value

        #------------------ assign the style parameter
        self.editor                = build_ele.__Editor__.value
        self.editor2cantilever     = build_ele.__Editor2Cantilever__.value
        self.interpreter           = build_ele.__Interpreter__.value        

        if self.editor2cantilever == True:
            if self.rot_z ==   0:
                self.local_refpkt_y = - self.width / 2.
            if self.rot_z == 180:
                self.local_refpkt_x = self.length
                self.local_refpkt_y = self.width / 2.


        #------------------ assign the additional geometrie parameter-cantilever - left- right     
        self.cantilever_width      = build_ele.CantileverWidth.value
        self.cantilever_height     = build_ele.CantileverHeight.value
        self.cantilever_red_front  = build_ele.CantileverReduction_Front.value
        self.cantilever_red_back   = build_ele.CantileverReduction_Back.value

        #------------------ calculate the geometrie parameter
        self.abs_refpkt_x          = self.local_refpkt_x + self.offset_refpkt_x
        self.abs_refpkt_y          = self.local_refpkt_y + self.offset_refpkt_y
        self.abs_refpkt_z          = self.local_refpkt_z + self.offset_refpkt_z

        #------------------ assign the location movement: manufacture <--> cursor
        self.ref_pnt_x             = 0
        self.ref_pnt_y             = self.cantilever_width
        self.ref_pnt_z             = 0


        #------------------ assign the style parameter
        Select_Basics.import_design_values(self, build_ele_list) 

        build_ele = build_ele_list[2]

        self.concrete_cover        = build_ele.ConcreteCover.value
        self.bending_roller        = build_ele.BendingRoller.value
        self.concrete_grade        = build_ele.ConcreteGrade.value
        self.steel_grade           = build_ele.SteelGrade.value


        #Beam: Stirrup area 1
        self.diameter_stir_1       = build_ele.Diameter_Stir_1.value
        self.distance_stir_1       = build_ele.Distance_Stir_1.value

        #LongidutionalBar
        self.dist_longbar          = build_ele.Distance_LongBar.value
        self.diameter_longbar      = build_ele.Diameter_LongBar.value
        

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

        #Cantilever-Polygon
        cantilever1  = AllplanGeo.Polygon3D()
        cantilever1 += AllplanGeo.Point3D(0, 0, 0)
        cantilever1 += AllplanGeo.Point3D(0,self.cantilever_width, 0)
        cantilever1 += AllplanGeo.Point3D(0,self.cantilever_width,self.cantilever_height)
        cantilever1 += AllplanGeo.Point3D(0,0,self.cantilever_height)
        cantilever1 += AllplanGeo.Point3D(0, 0, 0)

        if not GeometryValidate.is_valid(cantilever1):
            return False

        #Cantilever-Polygon
        ofs_x = self.length + self.cantilever_red_front + self.cantilever_red_back        
        cantilever2  = AllplanGeo.Polygon3D()
        cantilever2 += AllplanGeo.Point3D(ofs_x, 0, 0)
        cantilever2 += AllplanGeo.Point3D(ofs_x, self.cantilever_width, 0)
        cantilever2 += AllplanGeo.Point3D(ofs_x, self.cantilever_width,self.cantilever_height)
        cantilever2 += AllplanGeo.Point3D(ofs_x, 0, self.cantilever_height)
        cantilever2 += AllplanGeo.Point3D(ofs_x, 0, 0)
        
        if not GeometryValidate.is_valid(cantilever2):
            return False
            
        #set the properties
        com_prop = Select_Basics.create_com_prop(self)
 
        #move the polyhedron-parts in the correct position and create the final polyhedron
        err, polyhedron1 = AllplanGeo.CreatePolyhedron(cantilever1, cantilever2)
        
        #set the startpoints
        polyhedron1 = AllplanGeo.Move( polyhedron1, AllplanGeo.Vector3D(- self.cantilever_red_front, 0, 0) )
    
        if not GeometryValidate.is_valid(polyhedron1):                                
           return False
           
        self.m_model_ele_list.append(AllplanBasisElements.ModelElement3D(com_prop, polyhedron1))

        return True


    def create_handle_body(self) :
        """
        Create the element handles
        """
    
        polyhedron = self.m_model_ele_list[0].GetGeometryObject()

        #------------------ Create the handles
        #cantilever-ref-point
        handle_cor_z =   HandleProperties("Handle_z",
                                            polyhedron[5],                                                                                                                                                                  
                                            polyhedron[5] - AllplanGeo.Point3D(0,0,self.offset_refpkt_z),                                                                                                                         
                                            [("Offset_RefPkt_Z", HandleDirection.z_dir),], 
                                            HandleDirection.z_dir, True, 1.0)
        self.m_handle_list.append(handle_cor_z)

        return

 
    def create_reinforcement_stirrup_candilever(self,build_ele_list) :
        """
        Create reinforcement elements_stirrups
        Local shape --> "true"

        Args:
            build_ele:  the building element.
        """
        #set values
        stir_width  = self.cantilever_width + self.width
        stir_height = self.cantilever_height       
                 
        concrete_cover_props = ConcreteCoverProperties.all(self.concrete_cover)

        model_angles = RotationAngles(0,0,90)

        shapes = []

        shape_props = ReinforcementShapeProperties.rebar(self.diameter_stir_1, self.bending_roller, self.steel_grade, -1, AllplanReinf.BendingShapeType.Stirrup)

        shape = GeneralShapeBuilder.create_stirrup(stir_width, stir_height,
                                                   model_angles,
                                                   shape_props,
                                                   concrete_cover_props,
                                                   AllplanReinf.StirrupType.Normal)

        shape.Rotate(RotationAngles(0, 90, 0))
        
        shapes.append(shape)

        #----------------- set the longbar placement shape with the real world coordinates
        global_shape = AllplanReinf.BendingShape(shape)

        self.placement_util = BarShapePlacementUtil()

        self.placement_util.add_shape(0, global_shape);
        
        #----------------- set the longbar placement shape with the real world coordinates

        #get the polyhedron
        polyhedron1 = self.m_model_ele_list[0].GetGeometryObject()

        
        for i in range(len(shapes)):
            if shapes[i].IsValid():
                    self.m_model_ele_list.append(
                                    LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(self.start_bar_pos, shapes[i],
                                                                                     AllplanGeo.Point3D( - self.cantilever_red_front, 0, 0),
                                                                                     AllplanGeo.Point3D( + self.length  + self.cantilever_red_back, 0, 0),                                                                                 
                                                                                     self.concrete_cover, self.concrete_cover,self.distance_stir_1,
                                                                                     LinearBarBuilder.StartEndPlacementRule.AdditionalCover,
                                                                                     True))

        return True
       
       
    def create_reinforcement_longbar_hooks_new(self,build_ele_list):
        """
        Create reinforcement elements_longitutional bars
        Local shape --> "true"

        Args:
            build_ele:  the building element.
        """

        concrete_cover_props = ConcreteCoverProperties.left_right(self.concrete_cover,self.concrete_cover)

        shapes = []

        shape_props = ReinforcementShapeProperties.rebar(self.diameter_longbar, self.bending_roller, self.steel_grade, -1,
                                                         AllplanReinf.BendingShapeType.LongitudinalBar)
                                                         
        bar_length = abs(( - self.cantilever_red_front)-(self.length  + self.cantilever_red_back))
        
        
        shape = GeneralShapeBuilder.create_longitudinal_shape_with_hooks(bar_length, 
                                                                         RotationAngles(0,0,0),
                                                                         shape_props,
                                                                         concrete_cover_props,-1,-1)
                                                                       
        #move the shape to the correct position
        shape.Move(AllplanGeo.Vector3D( - self.cantilever_red_front,0, 0))

        shapes.append(shape)

        global_angles = RotationAngles(0, 90, 0)

        for iside in range(2,6): 
        
            shape_cover_line_local, placement_cover_left, placement_cover_right = \
                self.placement_util.get_placement_at_shape_side(0, iside, 0.1, True, self.diameter_longbar,
                                                                global_angles.change_rotation() )


            shape_cover_line3d = AllplanGeo.Transform(AllplanGeo.Line3D(shape_cover_line_local),
                                                      global_angles.get_rotation_matrix())

            placement = LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(self.start_bar_pos, shapes[0],
                                                                                     shape_cover_line3d.StartPoint,
                                                                                     shape_cover_line3d.EndPoint,
                                                                                     placement_cover_left, placement_cover_right,
                                                                                     self.dist_longbar)

            self.m_model_ele_list.append(placement) 

        return

        
        
       


