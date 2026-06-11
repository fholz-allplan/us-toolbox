"""
Script for Column_Geo_Found.py
"""

import NemAll_Python_Geometry as AllplanGeo
#import NemAll_Python_IFW_Input as AllplanIFW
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

from  .PP_Interpret_Basics import Select_Basics

print('Load Column_Geo_Found.py')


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
    element = found_geo(doc)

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

    element = found_geo(doc)

    return create_element(build_ele_list, build_ele_composite, doc)


class found_geo():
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
        #print('Create the column_geo_foundation')

        if self.import_parameter_list(build_ele_list) == False:
            return (self.m_model_ele_list, self.m_handle_list)

        if self.create_geometry() == False:
            return (self.m_model_ele_list, self.m_handle_list)

        build_ele_list_indx = 2
        if build_ele_list[build_ele_list_indx].WithReinforcement.value:
            if self.create_reinf_found(build_ele_list) == False:
                return (self.m_model_ele_list, self.m_handle_list)

        #Transformation
        if Select_Basics.transform_model(self) == False:
            return (self.m_model_ele_list, self.m_handle_list)

        #self.transform_handle()
                                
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

        #------------------ assign the style parameter
        self.editor                 = build_ele.__Editor__.value
        self.interpreter            = build_ele.__Interpreter__.value        

        #------------------ calculate the geometrie parameter
        self.abs_refpkt_x           = self.local_refpkt_x + self.offset_refpkt_x
        self.abs_refpkt_y           = self.local_refpkt_y + self.offset_refpkt_y
        self.abs_refpkt_z           = self.local_refpkt_z + self.offset_refpkt_z

        #------------------ assign the location movement: manufacture <--> cursor
        self.ref_pnt_x              = self.length / 2
        self.ref_pnt_y              = self.width / 2
        self.ref_pnt_z              = 0
        #------------------- calculate the geometrie parameter
        self.height_from            = self.local_refpkt_z
        self.height_to              = self.height_from - self.thickness

        #------------------ assign the style parameter
        Select_Basics.import_design_values(self, build_ele_list) 
        
        #------------------ assign the material parameter
        
        build_ele = build_ele_list[2]
        self.concrete_cover         = build_ele.ConcreteCover.value
        self.bending_roller         = build_ele.BendingRoller.value
        self.concrete_grade         = build_ele.ConcreteGrade.value
        self.steel_grade            = build_ele.SteelGrade.value


        #cColumn-Bottom: Stirrup area 1
        self.length_stir_1          = build_ele.Length_Stir_1.value
        self.diameter_stir_1        = build_ele.Diameter_Stir_1.value
        self.distance_stir_1        = build_ele.Distance_Stir_1.value

        #Column-Bottom: Stirrup area 2
        self.length_stir_2          = build_ele.Length_Stir_2.value
        self.diameter_stir_2        = build_ele.Diameter_Stir_2.value
        self.distance_stir_2        = build_ele.Distance_Stir_2.value

        #Column-Bottom: Stirrup area 3
        self.length_stir_3          = build_ele.Length_Stir_3.value
        self.diameter_stir_3        = build_ele.Diameter_Stir_3.value
        self.distance_stir_3        = build_ele.Distance_Stir_3.value

        #Overlapping
        self.overlapping_longbar    = build_ele.Overlapping_LongBar.value

        #------------------ stirrup: placement II/III
        self.checkboxvbII_III       = build_ele.CheckBoxVBII_III.value

        #------------------ assign the geometric parameter
        if self.editor == True or self.interpreter == True:
            self.start_bar_pos = 1
        else:
            self.start_bar_pos = 1


    def create_geometry(self):
        """
        Create the element geometries
        """

        #------------------ create the geometry - column
        #Bottom-Polygon
        traverse1  = AllplanGeo.Polygon3D()
        traverse1 += AllplanGeo.Point3D(0, 0, 0)
        traverse1 += AllplanGeo.Point3D(self.length , 0, 0)
        traverse1 += AllplanGeo.Point3D(self.length , self.width , 0)
        traverse1 += AllplanGeo.Point3D(0, self.width , 0)
        traverse1 += AllplanGeo.Point3D(0, 0 , 0)

        if not GeometryValidate.is_valid(traverse1):
            return False

        #Top-Polygon
        traverse2  = AllplanGeo.Polygon3D()
        traverse2 += AllplanGeo.Point3D(0, 0, - self.thickness)
        traverse2 += AllplanGeo.Point3D(self.length , 0, - self.thickness)
        traverse2 += AllplanGeo.Point3D(self.length , self.width , - self.thickness)
        traverse2 += AllplanGeo.Point3D(0, self.width , - self.thickness)
        traverse2 += AllplanGeo.Point3D(0, 0 , - self.thickness)

        if not GeometryValidate.is_valid(traverse2):
            return False

        #set the properties
        com_prop = Select_Basics.create_com_prop(self)

        #move the polyhedron-parts in the correct position and create the final polyhedron
        err, polyhedron = AllplanGeo.CreatePolyhedron(traverse1, traverse2)

        self.m_model_ele_list.append(AllplanBasisElements.ModelElement3D(com_prop, polyhedron))

        return True


    def transform_handle(self):

        rot_angles = RotationAngles(self.rot_x,self.rot_y,self.rot_z)

        HandleService.transform_handles(self.m_handle_list, rot_angles.get_rotation_matrix())



    def create_reinf_found(self, build_ele_list):
        """
        Create the reinforcement by using local shape creation

        Args:
            build_ele:  the building element.
        """
        #get the polyhedron
        polyhedron = self.m_model_ele_list[0].GetGeometryObject()


        #palcement area I
        if self.checkboxvbII_III == 0:

            #---- create the local shape for the x-z section
            shape_props = ReinforcementShapeProperties.rebar(self.diameter_stir_1, self.bending_roller, self.steel_grade, -1, AllplanReinf.BendingShapeType.LongitudinalBar)

            shape_builder = AllplanReinf.ReinforcementShapeBuilder()

            shape_builder.AddPoints([(AllplanGeo.Point2D( - self.thickness,0  ), self.concrete_cover),
                                     (AllplanGeo.Point2D(0, 0), self.concrete_cover),
                                     (AllplanGeo.Point2D(0, self.length), self.concrete_cover),
                                     (AllplanGeo.Point2D( - self.thickness, self.length), self.concrete_cover),
                                     (self.concrete_cover)])

            shape_builder.SetAnchorageHookStart(90)
            shape_builder.SetHookStart(self.overlapping_longbar,90,AllplanReinf.HookType.eAnchorage)
            shape_builder.SetAnchorageHookEnd(90)
            shape_builder.SetHookEnd(self.overlapping_longbar,90,AllplanReinf.HookType.eAnchorage)

            shape = shape_builder.CreateShape(shape_props)

            if shape.IsValid() == False:
                return

            #---- rotate the shape orthogonal to the placement direction
            shape.Rotate(RotationAngles(90, 90, 0))

            #---- create the placement (move the shape to the start point of the placement by "global_move = True")
            self.m_model_ele_list.append(
                LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                    self.start_bar_pos, shape,
                    polyhedron[1],
                    polyhedron[2],
                    self.concrete_cover, self.concrete_cover, self.distance_stir_1,
                    LinearBarBuilder.StartEndPlacementRule.AdditionalCover,
                    True))

            #---- create the local shape for the y-z section 
            shape_props = ReinforcementShapeProperties.rebar(self.diameter_stir_1, self.bending_roller, self.steel_grade, -1, AllplanReinf.BendingShapeType.LongitudinalBar)

            shape_builder = AllplanReinf.ReinforcementShapeBuilder()

            shape_builder.AddPoints([(AllplanGeo.Point2D( - self.thickness, 0), self.concrete_cover + self.diameter_stir_1),
                                     (AllplanGeo.Point2D(0, 0), self.concrete_cover + self.diameter_stir_1) ,
                                     (AllplanGeo.Point2D(0, self.width), self.concrete_cover + self.diameter_stir_1),
                                     (AllplanGeo.Point2D( - self.thickness, self.width), self.concrete_cover + self.diameter_stir_1),
                                     (self.concrete_cover + self.diameter_stir_1)])

            shape_builder.SetAnchorageHookStart(90)
            shape_builder.SetHookStart(self.overlapping_longbar,90,AllplanReinf.HookType.eAnchorage)
            shape_builder.SetAnchorageHookEnd(90)
            shape_builder.SetHookEnd(self.overlapping_longbar,90,AllplanReinf.HookType.eAnchorage)

            shape = shape_builder.CreateShape(shape_props)

            if shape.IsValid() == False:
                return


            #---- rotate the shape orthogonal to the placement direction
            shape.Rotate(RotationAngles(-90, 90,  90))

            #---- create the placement (move the shape to the start point of the placement by "global_move = True")
            self.m_model_ele_list.append(
                LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                    self.start_bar_pos, shape,
                    polyhedron[2],
                    polyhedron[4],
                    self.concrete_cover, self.concrete_cover, self.distance_stir_1,
                    LinearBarBuilder.StartEndPlacementRule.AdditionalCover,
                    True))

        #return

        #palcement area II_III
        if self.checkboxvbII_III == 1:

            #bars in y-z plane
            #definition bar
            points = [AllplanGeo.Point2D(- self.thickness, 0 ),
                      AllplanGeo.Point2D(0, 0),
                      AllplanGeo.Point2D(0, self.length),
                      AllplanGeo.Point2D( - self.thickness, self.length),
                      ]
  
            model_angles = RotationAngles(0, 90, -90)    
                                
            concrete_cover_props = ConcreteCoverProperties.all(self.concrete_cover)
            shapes = []

            shape_props = ReinforcementShapeProperties.rebar(self.diameter_stir_1, self.bending_roller, self.steel_grade, -1, AllplanReinf.BendingShapeType.LongitudinalBar)
            #print("points:",points)
            shape = GeneralShapeBuilder.create_freeform_shape_with_hooks(points,
                                                                             model_angles,
                                                                             shape_props,
                                                                             self.concrete_cover)
            shapes.append(shape)

            shape_props = ReinforcementShapeProperties.rebar(self.diameter_stir_2, self.bending_roller, self.steel_grade, -1, AllplanReinf.BendingShapeType.LongitudinalBar)
            shape = GeneralShapeBuilder.create_freeform_shape_with_hooks(points,
                                                                             model_angles,
                                                                             shape_props,
                                                                             self.concrete_cover)
            shapes.append(shape)

            shape_props = ReinforcementShapeProperties.rebar(self.diameter_stir_3, self.bending_roller, self.steel_grade, -1, AllplanReinf.BendingShapeType.LongitudinalBar)
            shape = GeneralShapeBuilder.create_freeform_shape_with_hooks(points,
                                                                             model_angles,
                                                                             shape_props,
                                                                             self.concrete_cover)
            shapes.append(shape)

            value_list = [(self.length_stir_1, self.distance_stir_1, self.diameter_stir_1),
                          (0, self.distance_stir_2, self.diameter_stir_2),
                          (self.length_stir_3, self.distance_stir_3, self.diameter_stir_3)
                         ]

            place_points = LinearBarBuilder.calculate_length_of_regions(value_list,
                                                                        polyhedron[1],polyhedron[2],
                                                                        self.concrete_cover,
                                                                        self.concrete_cover)

            #---- create the placement (move the shape to the start point of the placement by "global_move = True")
            for i in range(len(shapes)):
                if shapes[i].IsValid():              
                    self.m_model_ele_list.append(
                        LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                            self.start_bar_pos, shapes[i],
                            place_points[i][0],
                            place_points[i][1],
                            0, 0,
                            value_list[i][1]))


            #bars in x-z plane
            #definition bar
            points = [AllplanGeo.Point2D(- self.thickness, 0 ),
                      AllplanGeo.Point2D(0, 0),
                      AllplanGeo.Point2D(0, self.width),
                      AllplanGeo.Point2D( - self.thickness, self.width),
                      ]
      
            model_angles = RotationAngles(90, 90, -90)   
                        
            concrete_cover_props = ConcreteCoverProperties.all(self.concrete_cover)
            shapes = []

            shape_props = ReinforcementShapeProperties.rebar(self.diameter_stir_1, self.bending_roller, self.steel_grade, -1, AllplanReinf.BendingShapeType.LongitudinalBar)
            #print("points:",points)
            shape = GeneralShapeBuilder.create_freeform_shape_with_hooks(points,
                                                                             model_angles,
                                                                             shape_props,
                                                                             self.concrete_cover)
            shapes.append(shape)


            shape_props = ReinforcementShapeProperties.rebar(self.diameter_stir_2, self.bending_roller, self.steel_grade, -1, AllplanReinf.BendingShapeType.LongitudinalBar)
            shape = GeneralShapeBuilder.create_freeform_shape_with_hooks(points,
                                                                             model_angles,
                                                                             shape_props,
                                                                             self.concrete_cover)
            shapes.append(shape)

            shape_props = ReinforcementShapeProperties.rebar(self.diameter_stir_3, self.bending_roller, self.steel_grade, -1, AllplanReinf.BendingShapeType.LongitudinalBar)
            shape = GeneralShapeBuilder.create_freeform_shape_with_hooks(points,
                                                                             model_angles,
                                                                             shape_props,
                                                                             self.concrete_cover)
            shapes.append(shape)

            #placement line with 3 areas
            value_list = [(self.length_stir_1, self.distance_stir_1, self.diameter_stir_1),
                          (0, self.distance_stir_2, self.diameter_stir_2),
                          (self.length_stir_3, self.distance_stir_3, self.diameter_stir_3)
                         ]

            place_points = LinearBarBuilder.calculate_length_of_regions(value_list,
                                                                        #AllplanGeo.Point3D(-self.length/2, -self.width/2, 0),  AllplanGeo.Point3D(-self.length/2, self.width/2,  0),
                                                                        polyhedron[2],polyhedron[4],
                                                                        self.concrete_cover,
                                                                        self.concrete_cover)

            #---- create the placement (move the shape to the start point of the placement by "global_move = True")
            for i in range(len(shapes)):
                if shapes[i].IsValid():
                    self.m_model_ele_list.append(
                        LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                            self.start_bar_pos, shapes[i],                           
                            place_points[i][0],
                            place_points[i][1],
                            0, 0,
                            value_list[i][1]))

            return True



