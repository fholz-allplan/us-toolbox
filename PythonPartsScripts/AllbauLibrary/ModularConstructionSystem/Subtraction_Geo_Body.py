"""
Script for Subtraction_Geo_Body.py
"""

import NemAll_Python_Geometry as AllplanGeo
import GeometryValidate as GeometryValidate
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements

from PythonPart import View2D3D, PythonPart
from BuildingElementListService import BuildingElementListService
from HandleDirection import HandleDirection
from HandleProperties import HandleProperties

from HandleService import HandleService
from StdReinfShapeBuilder.RotationAngles import RotationAngles

from  .PP_Interpret_Basics import Select_Basics

print('Load Subtraction_Geo_Body.py')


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
    element = subtraction_geo(doc)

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
    
    element = subtraction_geo(doc)

    return create_element(build_ele_list, build_ele_composite, doc)





class subtraction_geo():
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
        #print('Create the Substraction_Geo_Body')
        
        if self.import_parameter_list(build_ele_list) == False:
            return (self.m_model_ele_list, self.m_handle_list)

        if self.create_geometry() == False:
            return (self.m_model_ele_list, self.m_handle_list)

        #Transformation
        if Select_Basics.transform_model(self) == False:
            return (self.m_model_ele_list, self.m_handle_list)

        if self.create_handle_body() == False :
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
        #0: opening - cuboid
        self.length                 = build_ele.Length.value
        self.width                  = build_ele.Width.value
        self.height                 = build_ele.Height.value
        
        #1: opening - cylinder
        self.radius                 = build_ele.Radius.value
        #self.length                = build_ele.Length.value

        #2: opening - frustum 
        self.width0                 = build_ele.Width0.value
        self.height0                = build_ele.Height0.value
        self.length0                = build_ele.Length0.value

        self.width1                 = build_ele.Width1.value
        self.height1                = build_ele.Height1.value

        self.planeeccentric         = build_ele.PlaneEccentric.value
        self.eccentric_plane_x      = build_ele.Eccentric_Plane_X.value
        self.eccentric_plane_y      = build_ele.Eccentric_Plane_Y.value

        if self.planeeccentric == True:
            self.eccentric_plane_x = 0
            self.eccentric_plane_y = 0

        #------------------ assign the modeltype parameter 
        self.modeltype              = build_ele.ModelType.value
        #0: opening - cuboid
        #1: opening - cylinder  
        #2: opening - frustum 

        #------------------ calculate the geometrie parameter
        self.abs_refpkt_x           = self.local_refpkt_x + self.offset_refpkt_x
        self.abs_refpkt_y           = self.local_refpkt_y + self.offset_refpkt_y
        self.abs_refpkt_z           = self.local_refpkt_z + self.offset_refpkt_z

        #------------------ assign the location movement: manufacture <--> cursor
        self.ref_pnt_x              = 0        
        self.ref_pnt_y              = 0        
        self.ref_pnt_z              = 0

        #------------------ assign the style parameter
        Select_Basics.import_design_values(self, build_ele_list)

        
    def create_geometry(self):
        """
        Create the element geometries

        Args:
            build_ele:  the building element.
        """
        #set the properties
        com_prop = Select_Basics.create_com_prop(self)
        
        if self.modeltype == 0: #opening - cuboid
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
            err, polyhedron = AllplanGeo.CreatePolyhedron(traverse1, traverse2)
               
            self.m_model_ele_list.append(AllplanBasisElements.ModelElement3D(com_prop, polyhedron))

            return True
            
            
            
            
        elif self.modeltype == 1: #opening - cylinder
            """
            Create the 3D cylinder
            """

            cylinder = AllplanGeo.Cylinder3D(          
                            AllplanGeo.AxisPlacement3D(AllplanGeo.Point3D
                                                        (0, 0, 0),                                          
                                                        AllplanGeo.Vector3D(0, 1, 0),
                                                        AllplanGeo.Vector3D(1, 0, 0)),                                            
                                                        self.radius, self.radius,
                                                        AllplanGeo.Point3D(0, 0, self.length))  
             
            #create the final polyhedron                                          
            err, cylinder = AllplanGeo.CreatePolyhedron(cylinder,20)  
                   
            self.m_model_ele_list.append(AllplanBasisElements.ModelElement3D(com_prop, cylinder))
          
            return True
 
         
        elif self.modeltype == 2: #opening - frustum
            """
            Create the 3D frustum
            """
            #------------------ create the geometry - column in global-point [0,0,0]
            #first-Polygon: y-z plane
            traverse1  = AllplanGeo.Polygon3D()
            traverse1 += AllplanGeo.Point3D(0, 0, 0)
            traverse1 += AllplanGeo.Point3D(0, self.width0, 0)
            traverse1 += AllplanGeo.Point3D(0, self.width0,  self.height0)
            traverse1 += AllplanGeo.Point3D(0, 0, self.height0)
            traverse1 += AllplanGeo.Point3D(0, 0, 0)

            if not GeometryValidate.is_valid(traverse1):
                return False

            delta_x = (self.width0 - self.width1)   / 2. + self.eccentric_plane_x 
            delta_y = (self.height0 - self.height1) / 2. + self.eccentric_plane_y

            #second-Polygon: y-z plane
            traverse2  = AllplanGeo.Polygon3D()
            traverse2 += AllplanGeo.Point3D(self.length0, delta_x, delta_y)
            traverse2 += AllplanGeo.Point3D(self.length0, self.width1 + delta_x, delta_y)
            traverse2 += AllplanGeo.Point3D(self.length0, self.width1 + delta_x, self.height1 + delta_y)
            traverse2 += AllplanGeo.Point3D(self.length0, delta_x, self.height1 + delta_y )
            traverse2 += AllplanGeo.Point3D(self.length0, delta_x, delta_y)

            if not GeometryValidate.is_valid(traverse2):
                return False

            #create the final polyhedron
            err, polyhedron = AllplanGeo.CreatePolyhedron(traverse1, traverse2)
               
            self.m_model_ele_list.append(AllplanBasisElements.ModelElement3D(com_prop, polyhedron))

            return True



        else:
            return False

                                  

    def transform_handle(self):

        rot_angles = RotationAngles(self.rot_x,self.rot_y,self.rot_z)

        HandleService.transform_handles(self.m_handle_list, rot_angles.get_rotation_matrix())


                   
    def create_handle_body(self) :
        """
        Create the element handles

        Args:
            build_ele:  the building element.
        """

        polyhedron = self.m_model_ele_list[0].GetGeometryObject() 

        if self.modeltype == 0: #opening - cuboid
            matrix = AllplanGeo.Matrix3D()
            #------------------ Create the handles

            #corner - x
            handle_col_x =   HandleProperties("Handle_x",
                                              polyhedron[3],
                                              polyhedron[0],
                                              [("Length", HandleDirection.point_dir)], 
                                              HandleDirection.point_dir)
            self.m_handle_list.append(handle_col_x)


            #corner - y 
            handle_col_y =   HandleProperties("Handle_y",
                                              polyhedron[7],
                                              polyhedron[0], 
                                              [("Width", HandleDirection.point_dir)], 
                                              HandleDirection.point_dir)
            self.m_handle_list.append(handle_col_y)


            #corner - z   
            handle_col_z =   HandleProperties("Handle_z",
                                              polyhedron[2],
                                              polyhedron[3],
                                              [("Height", HandleDirection.point_dir)], 
                                              HandleDirection.point_dir)
            self.m_handle_list.append(handle_col_z)


            
            #absolut - z     
            handle_col_zref = HandleProperties("Handle_zref",
                                               AllplanGeo.Point3D(self.abs_refpkt_x, self.abs_refpkt_y, self.abs_refpkt_z),
                                               AllplanGeo.Point3D(self.abs_refpkt_x, self.abs_refpkt_y, 0),
                                               [("Offset_RefPkt_Z", HandleDirection.point_dir)], 
                                               HandleDirection.point_dir)
            self.m_handle_list.append(handle_col_zref)
 


        elif self.modeltype == 1: #opening - cylinder       
            #radius            
            handle_col_rad =   HandleProperties("Handle_rad",
                                              polyhedron[0],
                                              AllplanGeo.Point3D(self.abs_refpkt_x, self.abs_refpkt_y, self.abs_refpkt_z),                                              
                                              [("Radius", HandleDirection.point_dir)], 
                                              HandleDirection.point_dir)
            self.m_handle_list.append(handle_col_rad)  
            
            #length
            handle_col_x =   HandleProperties("Handle_x",
                                              polyhedron[1],
                                              polyhedron[0],                                              
                                              [("Length", HandleDirection.point_dir)], 
                                              HandleDirection.point_dir)
            self.m_handle_list.append(handle_col_x)  
            
            #absolut - z 
            handle_col_z =   HandleProperties("Handle_z",
                                              AllplanGeo.Point3D(self.abs_refpkt_x, self.abs_refpkt_y, self.abs_refpkt_z),
                                              AllplanGeo.Point3D(self.abs_refpkt_x, self.abs_refpkt_y,0),
                                              [("Offset_RefPkt_Z", HandleDirection.z_dir)], 
                                              HandleDirection.z_dir)
            self.m_handle_list.append(handle_col_z) 



        elif self.modeltype == 2: #opening - frustum
           
            #absolut - z   
            handle_col_zref = HandleProperties("Handle_zref",
                                               AllplanGeo.Point3D(self.abs_refpkt_x, self.abs_refpkt_y, self.abs_refpkt_z),
                                               AllplanGeo.Point3D(self.abs_refpkt_x, self.abs_refpkt_y,0),                                             
                                               [("Offset_RefPkt_Z", HandleDirection.z_dir)], 
                                               HandleDirection.z_dir)
            self.m_handle_list.append(handle_col_zref)  
            
        else:
            return False
            
        return
