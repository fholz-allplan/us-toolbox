"""
Script for Found_Geo.py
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

from StdReinfShapeBuilder.ConcreteCoverProperties import ConcreteCoverProperties
from StdReinfShapeBuilder.ReinforcementShapeProperties import ReinforcementShapeProperties
from StdReinfShapeBuilder.RotationAngles import RotationAngles

from  .PP_Interpret_Basics import Select_Basics

print('Load Found_Geo.py')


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
        #print('Create the foundation_geo')

        if self.import_parameter_list(build_ele_list) == False:
            return (self.m_model_ele_list, self.m_handle_list)

        if self.create_geometry() == False:
            return (self.m_model_ele_list, self.m_handle_list)

        build_ele_list_indx = 2
        if build_ele_list[build_ele_list_indx].WithReinforcement.value:
            if self.create_reinf_found(build_ele_list) == False:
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

        #------------------ calculate the geometrie parameter
        self.abs_refpkt_x           = self.local_refpkt_x + self.offset_refpkt_x
        self.abs_refpkt_y           = self.local_refpkt_y + self.offset_refpkt_y
        self.abs_refpkt_z           = self.local_refpkt_z + self.offset_refpkt_z

        #------------------ assign the location movement: manufacture <--> cursor
        self.ref_pnt_x              = self.length / 2
        self.ref_pnt_y              = self.width / 2
        self.ref_pnt_z              = self.abs_refpkt_z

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

        #Shape reinforcement:
        self.length_bar_top         = build_ele.Length_Bar_Top.value
        self.increment_length       = build_ele.Increment_Length.value
        self.increment_height       = build_ele.Increment_Height.value
        self.length_bar_bottom_x    = build_ele.Length_Bar_Bottom_X.value
        self.length_bar_bottom_y    = build_ele.Length_Bar_Bottom_Y.value

        self.diameter_bar           = build_ele.Diameter_Bar.value
        self.distance_bar           = build_ele.Distance_Bar.value

        # determine the global positionnumber
        self.start_bar_pos = 1


    def create_geometry(self):
        """
        Create the element geometries
        """
        self.length_x = 2 * ( self.length_bar_top + self.increment_length ) + self.length_bar_bottom_x
        self.length_y = 2 * ( self.length_bar_top + self.increment_length) + self.length_bar_bottom_y
        self.length_z = self.increment_height + self.concrete_cover + self.diameter_bar/2

        #------------------ create the geometry - column
        #Bottom-Polygon
        traverse1  = AllplanGeo.Polygon3D()
        traverse1 += AllplanGeo.Point3D(0, 0, self.abs_refpkt_z)
        traverse1 += AllplanGeo.Point3D(self.length_x , 0, self.abs_refpkt_z)
        traverse1 += AllplanGeo.Point3D(self.length_x , self.length_y , self.abs_refpkt_z)
        traverse1 += AllplanGeo.Point3D(0, self.length_y , self.abs_refpkt_z)
        traverse1 += AllplanGeo.Point3D(0, 0 , self.abs_refpkt_z)

        if not GeometryValidate.is_valid(traverse1):
            return False

        #Top-Polygon
        traverse2  = AllplanGeo.Polygon3D()
        traverse2 += AllplanGeo.Point3D(0, 0, self.abs_refpkt_z-self.length_z)
        traverse2 += AllplanGeo.Point3D(self.length_x , 0, self.abs_refpkt_z-self.length_z)
        traverse2 += AllplanGeo.Point3D(self.length_x , self.length_y , self.abs_refpkt_z-self.length_z)
        traverse2 += AllplanGeo.Point3D(0, self.length_y , self.abs_refpkt_z-self.length_z)
        traverse2 += AllplanGeo.Point3D(0, 0 , self.abs_refpkt_z-self.length_z)

        if not GeometryValidate.is_valid(traverse2):
            return False

        #set the properties
        com_prop = Select_Basics.create_com_prop(self)
 
        #move the polyhedron-parts in the correct position and create the final polyhedron
        err, polyhedron = AllplanGeo.CreatePolyhedron(traverse1, traverse2)
        polyhedron = AllplanGeo.Move( polyhedron, AllplanGeo.Vector3D(- self.ref_pnt_x + self.abs_refpkt_x, - self.ref_pnt_y + self.abs_refpkt_y, - self.ref_pnt_z + self.abs_refpkt_z) )

        #rotate the polyhedron-parts in the correct position and create the final polyhedron
        angle_x = AllplanGeo.Angle()
        angle_x.Deg = self.rot_x
        rot_mat = AllplanGeo.Matrix3D()
        rot_mat.SetRotation(AllplanGeo.Line3D(AllplanGeo.Point3D(self.abs_refpkt_x , self.abs_refpkt_y - (self.offset_refpkt_y / 2) ,self.abs_refpkt_z - (self.offset_refpkt_z / 2)), AllplanGeo.Point3D(self.abs_refpkt_x + 1000, self.abs_refpkt_y - (self.offset_refpkt_y / 2), self.abs_refpkt_z - (self.offset_refpkt_z / 2))), angle_x)
        polyhedron = AllplanGeo.Transform(polyhedron, rot_mat)
        
        if not GeometryValidate.is_valid(polyhedron):
           return False

        angle_y = AllplanGeo.Angle()
        angle_y.Deg = self.rot_y
        rot_mat = AllplanGeo.Matrix3D()
        rot_mat.SetRotation(AllplanGeo.Line3D(AllplanGeo.Point3D(self.abs_refpkt_x - (self.offset_refpkt_x / 2), self.abs_refpkt_y , self.abs_refpkt_z - (self.offset_refpkt_z / 2)), AllplanGeo.Point3D(self.abs_refpkt_x - (self.offset_refpkt_x / 2), self.abs_refpkt_y + 1000 , self.abs_refpkt_z - (self.offset_refpkt_z / 2))), angle_y)
        polyhedron = AllplanGeo.Transform(polyhedron, rot_mat)
        
        if not GeometryValidate.is_valid(polyhedron):
           return False

        angle_z = AllplanGeo.Angle()
        angle_z.Deg = self.rot_z
        rot_mat = AllplanGeo.Matrix3D()
        rot_mat.SetRotation(AllplanGeo.Line3D(AllplanGeo.Point3D(self.abs_refpkt_x - (self.offset_refpkt_x / 2), self.abs_refpkt_y - (self.offset_refpkt_y / 2), self.abs_refpkt_z ), AllplanGeo.Point3D(self.abs_refpkt_x - (self.offset_refpkt_x / 2), self.abs_refpkt_y - (self.offset_refpkt_y / 2), self.abs_refpkt_z + 1000)), angle_z)
        polyhedron = AllplanGeo.Transform(polyhedron, rot_mat)
        
        if not GeometryValidate.is_valid(polyhedron):                                
           return False

        self.m_model_ele_list.append(AllplanBasisElements.ModelElement3D(com_prop, polyhedron))

        return True     
 

    def create_reinf_found(self, build_ele_list):
        """
        Create the reinforcement by using local shape creation

        Args:
            build_ele:  the building element.
        """
        #get the polyhedron
        polyhedron = self.m_model_ele_list[0].GetGeometryObject()

        #---- create the local shape for the x-z section
        shape_props = ReinforcementShapeProperties.rebar(self.diameter_bar, self.bending_roller, self.steel_grade, -1, AllplanReinf.BendingShapeType.LongitudinalBar)

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()
             
        shape_builder.AddPoints([(AllplanGeo.Point2D(0, 0), self.concrete_cover),
                                 (AllplanGeo.Point2D(self.length_bar_top, 0), -self.concrete_cover),
                                 (AllplanGeo.Point2D(self.length_bar_top + self.increment_length, -self.increment_height), 0),
                                 (AllplanGeo.Point2D(self.length_bar_top + self.increment_length + self.length_bar_bottom_x, -self.increment_height), 0),
                                 (AllplanGeo.Point2D(self.length_bar_top + self.increment_length + self.length_bar_bottom_x + self.increment_length, 0), 0),
                                 (AllplanGeo.Point2D(self.length_bar_top + self.increment_length + self.length_bar_bottom_x + self.increment_length + self.length_bar_top, 0), -self.concrete_cover),
                                 (self.concrete_cover)]) 
         
        shape = shape_builder.CreateShape(shape_props)

        if shape.IsValid() == False:
            return

        #---- rotate and move the shape orthogonal to the placement direction)
        shape.Rotate(RotationAngles(90, 0, self.rot_z))

        shape.Move(AllplanGeo.Vector3D(0,0,self.length_z))


        #---- create the placement (move the shape to the start point of the placement by "global_move = True")
        self.m_model_ele_list.append(
            LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                self.start_bar_pos, shape,
                polyhedron[1] + AllplanGeo.Point3D(0,self.length_bar_top + self.increment_length,0),
                polyhedron[2]- AllplanGeo.Point3D(0,self.length_bar_top + self.increment_length,0),
                self.concrete_cover, self.concrete_cover, self.distance_bar,
                LinearBarBuilder.StartEndPlacementRule.AdditionalCover,
                True))

        #---- create the local shape for the y-z section 
        shape_props = ReinforcementShapeProperties.rebar(self.diameter_bar, self.bending_roller, self.steel_grade, -1, AllplanReinf.BendingShapeType.LongitudinalBar)

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        shape_builder.AddPoints([(AllplanGeo.Point2D(0, 0), self.concrete_cover ),
                                 (AllplanGeo.Point2D(self.length_bar_top, 0), -self.concrete_cover),
                                 (AllplanGeo.Point2D(self.length_bar_top + self.increment_length, -self.increment_height), 0 ),
                                 (AllplanGeo.Point2D(self.length_bar_top + self.increment_length+self.length_bar_bottom_y, -self.increment_height), + self.diameter_bar/2),
                                 (AllplanGeo.Point2D(self.length_bar_top + self.increment_length + self.length_bar_bottom_y + self.increment_length, 0), + self.diameter_bar/2 ),
                                 (AllplanGeo.Point2D(self.length_bar_top + self.increment_length + self.length_bar_bottom_y + self.increment_length + self.length_bar_top, 0), -self.concrete_cover ),
                                 (self.concrete_cover)])  

        shape = shape_builder.CreateShape(shape_props)

        if shape.IsValid() == False:
            return


        #---- rotate and move the shape orthogonal to the placement direction
        shape.Rotate(RotationAngles(90, 0, -90))

        shape.Move(AllplanGeo.Vector3D(0,0,self.length_z))

        #---- create the placement (move the shape to the start point of the placement by "global_move = True")
        self.m_model_ele_list.append(
            LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                self.start_bar_pos, shape,
                polyhedron[2] + AllplanGeo.Point3D(self.length_bar_top + self.increment_length,0,0),
                polyhedron[4] - AllplanGeo.Point3D(self.length_bar_top + self.increment_length,0,0),
                self.concrete_cover, self.concrete_cover, self.distance_bar,
                LinearBarBuilder.StartEndPlacementRule.AdditionalCover,
                True))

        return





