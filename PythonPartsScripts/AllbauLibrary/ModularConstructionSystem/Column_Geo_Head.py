"""
Script for Column_Geo_Corbel.py
"""

import NemAll_Python_Geometry as AllplanGeo
import GeometryValidate as GeometryValidate
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements

from PythonPart import View2D3D, PythonPart
from BuildingElementListService import BuildingElementListService
from HandleDirection import HandleDirection
from HandleProperties import HandleProperties

from  .PP_Interpret_Basics import Select_Basics

print('Load Column_Geo_Head.py')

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
    element = head_geo(doc)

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

    element = head_geo(doc)

    return create_element(build_ele_list, build_ele_composite, doc)



    
class head_geo():
    """
    Definition of class head_geo
    """

    def __init__(self, doc):
        """
        Initialisation of class head_geo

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
        #print('Create the Column_Geo_Head')

        if self.import_parameter_list(build_ele_list) == False:
            return (self.m_model_ele_list, self.m_handle_list)

        #head of the column
        if self.columnheadtype == 1001: #fasade
            if self.create_geometry_fasade() == False:
                return (self.m_model_ele_list, self.m_handle_list)

        if self.columnheadtype == 1002: #binder     
            if self.create_geometry_binder() == False:
                return (self.m_model_ele_list, self.m_handle_list)

        if self.columnheadtype == 1003: #niche     
            if self.create_geometry_niche() == False:
                return (self.m_model_ele_list, self.m_handle_list)

        if self.columnheadtype == 1004: #gab-fork bearing 
            if self.create_geometry_fork() == False:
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

        #------------------ assign the haunch parameter
        self.haunchinclude              = build_ele.Haunch_include.value
        self.haunchheight               = 0
        self.haunchwidth_0              = 0
        self.haunchwidth_90             = 0
        self.haunchwidth_180            = 0
        self.haunchwidth_270            = 0

        if self.haunchinclude == True:
            self.haunchheight           = build_ele.Haunch_Height.value
            self.haunchwidth_0          = build_ele.HaunchWidth_0.value
            self.haunchwidth_90         = build_ele.HaunchWidth_90.value
            self.haunchwidth_180        = build_ele.HaunchWidth_180.value
            self.haunchwidth_270        = build_ele.HaunchWidth_270.value

            self.voute_eq_column_size   = build_ele.Voute_eq_Column_Size.value

        #------------------ assign the head shape parameter
        local_str_table, global_str_table = build_ele.get_string_tables()
        text_id_list = [1001,1002,1003,1004]

        local_number = build_ele.Ret_Type.value + 1000
        self.columnheadname             = Select_Basics.get_choice_by_value(local_number, local_str_table, global_str_table, text_id_list)

        if len(self.columnheadname) > 0:
            build_ele_list[0].Column_head_type.value = self.columnheadname
            self.columnheadtype = build_ele.Ret_Type.value + 1000

        #fasade
        if  self.columnheadtype == 1001:
            self.height_head            = build_ele.Height_Head.value 
            self.offset_head            = build_ele.Offset_Head.value 

        #binder
        if  self.columnheadtype == 1002:
            self.height_head            = build_ele.Height_Head.value
            self.height_storage_I       = build_ele.Height_Storage_I.value 
            self.width_storage_I        = build_ele.Width_Storage_I.value 

            self.binderbothsided        = build_ele.BinderBothSided.value 
            if  self.binderbothsided == True:
                self.height_storage_II  = build_ele.Height_Storage_II.value 
                self.width_storage_II   = build_ele.Width_Storage_II.value 

        #niche
        if  self.columnheadtype == 1003:
            self.height_head            = build_ele.Height_Head.value
            self.height_niche_I         = build_ele.Height_Niche_I.value 
            self.width_niche_I          = build_ele.Width_Niche_I.value 
            self.depth_niche_I          = build_ele.Depth_Niche_I.value 

            self.nichebothsided         = build_ele.NicheBothSided.value 
            self.height_niche_II        = build_ele.Height_Niche_II.value 
            self.width_niche_II         = build_ele.Width_Niche_II.value 
            self.depth_niche_II         = build_ele.Depth_Niche_II.value 

        #fork
        if  self.columnheadtype == 1004:
            self.height_head             = build_ele.Height_Head.value
            self.height_fork_I           = build_ele.Height_Fork_I.value 
            self.fork_right_angeled      = build_ele.Fork_Right_Angeled.value 
            self.width_fork_I            = build_ele.Width_Fork_I.value 
            self.height_fork_II          = build_ele.Height_Fork_II.value 
            self.width_fork_II           = build_ele.Width_Fork_II.value
        
        #------------------ calculate the fasade geometrie parameter
        self.abs_refpkt_x_head          = self.local_refpkt_x + self.offset_refpkt_x
        self.abs_refpkt_y_head          = self.local_refpkt_y + self.offset_refpkt_y
        self.abs_refpkt_z_head          = self.local_refpkt_z + self.offset_refpkt_z    
        
        #------------------ assign the rotation parameter 
        self.rot_z_head                 = build_ele.Angle_z.value

        #------------------ assign the style parameter
        self.editor                 = build_ele.__Editor__.value

        #------------------ assign the style parameter
        Select_Basics.import_design_values(self, build_ele_list) 

        build_ele = build_ele_list[2]

        #------------------ assign the depending geometrie parameter
        self.column_length          = build_ele.Column_Length.value
        self.column_width           = build_ele.Column_Width.value  
                 

        #fasade
        if  self.columnheadtype == 1001:
            #------------------ assign the location movement: manufacture <--> cursor: fasade
            #subtraction body
            if self.rot_z_head == 0:
                self.ref_pnt_x_head_sub           = -self.column_length/ 2 - self.haunchwidth_0  
                self.ref_pnt_y_head_sub           = self.column_width / 2

            if self.rot_z_head == 90:
                self.ref_pnt_x_head_sub           = -self.column_width / 2 - self.haunchwidth_90
                self.ref_pnt_y_head_sub           = self.column_length/ 2  

            if self.rot_z_head == 180:
                self.ref_pnt_x_head_sub           = -self.column_length/ 2  - self.haunchwidth_180
                self.ref_pnt_y_head_sub           = self.column_width / 2

            if self.rot_z_head == 270:
                self.ref_pnt_x_head_sub           = -self.column_width / 2 - self.haunchwidth_270
                self.ref_pnt_y_head_sub           = self.column_length/ 2 

            self.ref_pnt_z_head_sub               = 0
            if self.haunchinclude == 1:
                self.ref_pnt_z_head_sub           = self.haunchheight

            #head body
            self.ref_pnt_x_head                   = self.column_length / 2
            self.ref_pnt_y_head                   = self.column_width / 2

            self.ref_pnt_z_head                   = 0
            if self.haunchinclude == 1:
                self.ref_pnt_z_head               = self.haunchheight


        #binder
        if  self.columnheadtype == 1002:
            #------------------ assign the location movement: manufacture <--> cursor: binder
            #subtraction body
            if self.rot_z_head == 0:
                self.ref_pnt_x_head_sub           = -self.column_length/ 2 - self.haunchwidth_0  
                self.ref_pnt_y_head_sub           = self.column_width / 2

                self.ref_pnt_x_head_subr          = -self.column_length/ 2 - self.haunchwidth_180  
                self.ref_pnt_y_head_subr          = self.column_width / 2


            if self.rot_z_head == 90:
                self.ref_pnt_x_head_sub           = -self.column_width / 2 - self.haunchwidth_90
                self.ref_pnt_y_head_sub           = self.column_length/ 2  

                self.ref_pnt_x_head_subr          = -self.column_width / 2 - self.haunchwidth_270
                self.ref_pnt_y_head_subr          = self.column_length/ 2


            if self.rot_z_head == 180:
                self.ref_pnt_x_head_sub           = -self.column_length/ 2  - self.haunchwidth_180
                self.ref_pnt_y_head_sub           = self.column_width / 2

                self.ref_pnt_x_head_subr          = -self.column_length/ 2  - self.haunchwidth_0
                self.ref_pnt_y_head_subr          = self.column_width / 2


            if self.rot_z_head == 270:
                self.ref_pnt_x_head_sub           = -self.column_width / 2 - self.haunchwidth_270
                self.ref_pnt_y_head_sub           = self.column_length/ 2 

                self.ref_pnt_x_head_subr          = -self.column_width / 2 - self.haunchwidth_90
                self.ref_pnt_y_head_subr          = self.column_length/ 2


            self.ref_pnt_z_head_sub               = 0
            if self.haunchinclude == 1:
                self.ref_pnt_z_head_sub           = self.haunchheight

            #head body
            self.ref_pnt_x_head                   = self.column_length / 2
            self.ref_pnt_y_head                   = self.column_width / 2

            self.ref_pnt_z_head                   = 0
            if self.haunchinclude ==1:
                self.ref_pnt_z_head               = self.haunchheight

        #niche
        if  self.columnheadtype == 1003:
            #------------------ assign the location movement: manufacture <--> cursor: niche
            #subtraction body
            if self.rot_z_head == 0:
                self.ref_pnt_x_head_sub           = -self.column_length / 2 - self.haunchwidth_0  
                self.ref_pnt_y_head_sub           = 0 + self.width_niche_I / 2

                self.ref_pnt_x_head_subr          = -self.column_length/ 2 - self.haunchwidth_180  
                self.ref_pnt_y_head_subr          = 0 + self.width_niche_II / 2


            if self.rot_z_head == 90:
                self.ref_pnt_x_head_sub           = -self.column_width / 2 - self.haunchwidth_90
                self.ref_pnt_y_head_sub           = 0 + self.width_niche_I / 2

                self.ref_pnt_x_head_subr          = -self.column_width / 2 - self.haunchwidth_270
                self.ref_pnt_y_head_subr          = 0 + self.width_niche_II / 2


            if self.rot_z_head == 180:
                self.ref_pnt_x_head_sub           = -self.column_length/ 2  - self.haunchwidth_180
                self.ref_pnt_y_head_sub           = 0 + self.width_niche_I / 2

                self.ref_pnt_x_head_subr          = -self.column_length/ 2  - self.haunchwidth_0
                self.ref_pnt_y_head_subr          = 0 + self.width_niche_II / 2


            if self.rot_z_head == 270:
                self.ref_pnt_x_head_sub           = -self.column_width / 2 - self.haunchwidth_270
                self.ref_pnt_y_head_sub           = 0 + self.width_niche_I / 2

                self.ref_pnt_x_head_subr          = -self.column_width / 2 - self.haunchwidth_90
                self.ref_pnt_y_head_subr          = 0 + self.width_niche_II / 2


            self.ref_pnt_z_head_sub               = 0
            if self.haunchinclude == 1:
                self.ref_pnt_z_head_sub           = self.haunchheight

            #head body
            self.ref_pnt_x_head                   = self.column_length / 2
            self.ref_pnt_y_head                   = self.column_width / 2

            self.ref_pnt_z_head                   = 0
            if self.haunchinclude ==1:
                self.ref_pnt_z_head               = self.haunchheight

        #fork
        if  self.columnheadtype == 1004:
            #------------------ assign the location movement: manufacture <--> cursor: fork
            #subtraction body_I
            if self.rot_z_head == 0:
                self.ref_pnt_x_head_sub           = -self.column_length / 2 - self.haunchwidth_0  
                self.ref_pnt_y_head_sub           = 0 + self.width_fork_I / 2

            if self.rot_z_head == 90:
                self.ref_pnt_x_head_sub           = -self.column_width / 2 - self.haunchwidth_90
                self.ref_pnt_y_head_sub           = 0 + self.width_fork_I / 2

            if self.rot_z_head == 180:
                self.ref_pnt_x_head_sub           = -self.column_length/ 2 - self.haunchwidth_180
                self.ref_pnt_y_head_sub           = 0 + self.width_fork_I / 2

            if self.rot_z_head == 270:
                self.ref_pnt_x_head_sub           = -self.column_width / 2 - self.haunchwidth_270
                self.ref_pnt_y_head_sub           = 0 + self.width_fork_I / 2

            if self.fork_right_angeled == True:
                #subtraction body_II
                if self.rot_z_head == 0:
                    self.ref_pnt_x_head_sub_II         = -self.column_width / 2 - self.haunchwidth_90  
                    self.ref_pnt_y_head_sub_II         =  0 + self.width_fork_II / 2

                if self.rot_z_head == 90:
                    self.ref_pnt_x_head_sub_II         = -self.column_length / 2 - self.haunchwidth_180
                    self.ref_pnt_y_head_sub_II         = 0 + self.width_fork_II / 2

                if self.rot_z_head == 180:
                    self.ref_pnt_x_head_sub_II         = -self.column_width/ 2 - self.haunchwidth_270
                    self.ref_pnt_y_head_sub_II         = 0 + self.width_fork_II / 2

                if self.rot_z_head == 270:
                    self.ref_pnt_x_head_sub_II         = -self.column_length / 2 - self.haunchwidth_0 
                    self.ref_pnt_y_head_sub_II         = 0 + self.width_fork_II / 2


            self.ref_pnt_z_head_sub               = 0
            if self.haunchinclude == 1:
                self.ref_pnt_z_head_sub           = self.haunchheight

            #head body
            self.ref_pnt_x_head                   = self.column_length / 2
            self.ref_pnt_y_head                   = self.column_width / 2

            self.ref_pnt_z_head                   = 0
            if self.haunchinclude ==1:
                self.ref_pnt_z_head               = self.haunchheight

 
    def create_geometry_haunch(self):

        """        Create the element haunch

        Args:
            polyhedron:  the building polyhedron.
        """        

        #------------------ create the geometry - haunch
        #Bottom-Polygon
        if self.voute_eq_column_size == True:
            traverse1  = AllplanGeo.Polygon3D()
            traverse1 += AllplanGeo.Point3D(0, 0, 0)
            traverse1 += AllplanGeo.Point3D(self.column_length, 0, 0)
            traverse1 += AllplanGeo.Point3D(self.column_length, self.column_width, 0)
            traverse1 += AllplanGeo.Point3D(0,  self.column_width, 0)
            traverse1 += AllplanGeo.Point3D(0, 0, 0)
        else:
            traverse1  = AllplanGeo.Polygon3D()
            traverse1 += AllplanGeo.Point3D(- self.haunchwidth_180, - self.haunchwidth_270, 0)
            traverse1 += AllplanGeo.Point3D(self.column_length + self.haunchwidth_0, - self.haunchwidth_270, 0 )
            traverse1 += AllplanGeo.Point3D(self.column_length + self.haunchwidth_0,  self.column_width + self.haunchwidth_90,0 )
            traverse1 += AllplanGeo.Point3D(- self.haunchwidth_180,  self.column_width + self.haunchwidth_90, 0 )
            traverse1 += AllplanGeo.Point3D(- self.haunchwidth_180, - self.haunchwidth_270, 0)
        
        if not GeometryValidate.is_valid(traverse1):
            return False

        #Top-Polygon
        traverse2  = AllplanGeo.Polygon3D()
        traverse2 += AllplanGeo.Point3D(- self.haunchwidth_180, - self.haunchwidth_270, self.haunchheight)
        traverse2 += AllplanGeo.Point3D(self.column_length + self.haunchwidth_0, - self.haunchwidth_270, self.haunchheight )
        traverse2 += AllplanGeo.Point3D(self.column_length + self.haunchwidth_0,  self.column_width + self.haunchwidth_90, self.haunchheight )
        traverse2 += AllplanGeo.Point3D(- self.haunchwidth_180,  self.column_width + self.haunchwidth_90, self.haunchheight )
        traverse2 += AllplanGeo.Point3D(- self.haunchwidth_180, - self.haunchwidth_270, self.haunchheight)
        
        if not GeometryValidate.is_valid(traverse2):
            return False

        #create the polyhedron-parts in the correct position and create the final polyhedron
        err, polyhedron_hunch = AllplanGeo.CreatePolyhedron(traverse1, traverse2)
        
        #move the polyhedron-parts in the correct position and create the final polyhedron
        polyhedron_hunch = AllplanGeo.Move( polyhedron_hunch, AllplanGeo.Vector3D(- self.ref_pnt_x_head + self.abs_refpkt_x_head, - self.ref_pnt_y_head + self.abs_refpkt_y_head,  self.abs_refpkt_z_head ) )


        return (polyhedron_hunch)

  

    def create_geometry_fasade(self):
        """
        Create the element geometries

        Args:
            build_ele:  the building element.
        """
        
        #set the properties
        com_prop = Select_Basics.create_com_prop(self)
        
        #
        #------------------ create the geometry - fasade
        #
        #subtraction polyhedron
        #
        #Front-Polygon
        traverse1  = AllplanGeo.Polygon3D()
        traverse1 += AllplanGeo.Point3D(0, 0, 0)
        traverse1 += AllplanGeo.Point3D(- self.offset_head, 0, self.height_head)
        traverse1 += AllplanGeo.Point3D(0, 0, self.height_head)
        traverse1 += AllplanGeo.Point3D(0, 0, 0)

        if self.haunchinclude == 1: #haunch
            traverse1  = AllplanGeo.Polygon3D()
            traverse1 += AllplanGeo.Point3D(0,  - self.haunchwidth_270 - 10000, 0)
            traverse1 += AllplanGeo.Point3D(- self.offset_head,  - self.haunchwidth_270 - 10000, self.height_head)
            traverse1 += AllplanGeo.Point3D(0, - self.haunchwidth_270 - 10000, self.height_head)
            traverse1 += AllplanGeo.Point3D(0,  - self.haunchwidth_270 - 10000, 0)
        if not GeometryValidate.is_valid(traverse1):
            return False

        #End-Polygon
        traverse2  = AllplanGeo.Polygon3D()
        traverse2 += AllplanGeo.Point3D(0, self.column_width + 10000, 0)
        traverse2 += AllplanGeo.Point3D(- self.offset_head, self.column_width+ 10000, self.height_head)
        traverse2 += AllplanGeo.Point3D(0, self.column_width + 10000,  self.height_head)
        traverse2 += AllplanGeo.Point3D(0, self.column_width + 10000, 0)

        if self.haunchinclude == 1: #haunch
            traverse2  = AllplanGeo.Polygon3D()
            traverse2 += AllplanGeo.Point3D(0, self.column_width + self.haunchwidth_90 + 10000, 0)
            traverse2 += AllplanGeo.Point3D(- self.offset_head, self.column_width + self.haunchwidth_90 + 10000, self.height_head)
            traverse2 += AllplanGeo.Point3D(0, self.column_width + self.haunchwidth_90 + 10000,  self.height_head)
            traverse2 += AllplanGeo.Point3D(0, self.column_width + self.haunchwidth_90 + 10000, 0)
                            
        if not GeometryValidate.is_valid(traverse2):
            return False

        #create the polyhedron-parts in the correct position and create the subtraction polyhedron
        err, polyhedron = AllplanGeo.CreatePolyhedron(traverse1, traverse2)
        

        #rotate the polyhedron-parts in the correct position and create the final polyhedron
        angle_z = AllplanGeo.Angle()
        angle_z.Deg = self.rot_z_head 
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
        traverse3 += AllplanGeo.Point3D(self.column_length, 0, 0)
        traverse3 += AllplanGeo.Point3D(self.column_length, self.column_width, 0)
        traverse3 += AllplanGeo.Point3D(0, self.column_width, 0)
        traverse3 += AllplanGeo.Point3D(0, 0, 0)

        if self.haunchinclude == 1: #haunch
            traverse3  = AllplanGeo.Polygon3D()
            traverse3 += AllplanGeo.Point3D(- self.haunchwidth_180, - self.haunchwidth_270, 0)
            traverse3 += AllplanGeo.Point3D(self.column_length + self.haunchwidth_0,  - self.haunchwidth_270, 0)
            traverse3 += AllplanGeo.Point3D(self.column_length + self.haunchwidth_0, self.column_width+ self.haunchwidth_90, 0)
            traverse3 += AllplanGeo.Point3D(- self.haunchwidth_180, self.column_width+ self.haunchwidth_90, 0)
            traverse3 += AllplanGeo.Point3D(- self.haunchwidth_180, - self.haunchwidth_270, 0)

        if not GeometryValidate.is_valid(traverse3):
            return False

        #End-Polygon
        traverse4  = AllplanGeo.Polygon3D()
        traverse4 += AllplanGeo.Point3D(0, 0, self.height_head)
        traverse4 += AllplanGeo.Point3D(self.column_length , 0, self.height_head)
        traverse4 += AllplanGeo.Point3D(self.column_length , self.column_width , self.height_head)
        traverse4 += AllplanGeo.Point3D(0, self.column_width , self.height_head)
        traverse4 += AllplanGeo.Point3D(0, 0, self.height_head)

        if self.haunchinclude == 1: #haunch
            traverse4  = AllplanGeo.Polygon3D()
            traverse4 += AllplanGeo.Point3D(- self.haunchwidth_180, - self.haunchwidth_270, self.height_head)
            traverse4 += AllplanGeo.Point3D(self.column_length + self.haunchwidth_0,  - self.haunchwidth_270, self.height_head)
            traverse4 += AllplanGeo.Point3D(self.column_length + self.haunchwidth_0, self.column_width+ self.haunchwidth_90 , self.height_head)
            traverse4 += AllplanGeo.Point3D(- self.haunchwidth_180, self.column_width+ self.haunchwidth_90, self.height_head)
            traverse4 += AllplanGeo.Point3D(- self.haunchwidth_180, - self.haunchwidth_270, self.height_head)

        if not GeometryValidate.is_valid(traverse4):
            return False

        err, polyhedron_minued = AllplanGeo.CreatePolyhedron(traverse3, traverse4)

        #move the polyhedron-parts in the correct position and create the final polyhedron
        polyhedron_minued = AllplanGeo.Move( polyhedron_minued, AllplanGeo.Vector3D(- self.ref_pnt_x_head + self.abs_refpkt_x_head , - self.ref_pnt_y_head  + self.abs_refpkt_y_head  ,  self.ref_pnt_z_head  + self.abs_refpkt_z_head   ) )

        #------------------ create the geometry - haunch
        if self.haunchinclude == 1:
            polyhedron_hunch = self.create_geometry_haunch()
            err, polyhedron_minued = AllplanGeo.MakeUnion(polyhedron_hunch,polyhedron_minued)

        err, polyhed = AllplanGeo.MakeSubtraction(polyhedron_minued,polyhedron)

        self.m_model_ele_list.append(AllplanBasisElements.ModelElement3D(com_prop, polyhed))

        return True

       
    def create_geometry_binder(self):
        """
        Create the element geometries

        Args:
            build_ele:  the building element.
        """
        #set the properties
        com_prop = Select_Basics.create_com_prop(self)
        
        #
        #minuend polyhedron
        #
        #create the polyhedron-parts in the correct position and create the minuend polyhedron
        #Front-Polygon
        traverse3  = AllplanGeo.Polygon3D()
        traverse3 += AllplanGeo.Point3D(0, 0, 0)
        traverse3 += AllplanGeo.Point3D(self.column_length, 0, 0)
        traverse3 += AllplanGeo.Point3D(self.column_length, self.column_width, 0)
        traverse3 += AllplanGeo.Point3D(0, self.column_width, 0)
        traverse3 += AllplanGeo.Point3D(0, 0, 0)

        if self.haunchinclude == 1: #haunch
            traverse3  = AllplanGeo.Polygon3D()
            traverse3 += AllplanGeo.Point3D(- self.haunchwidth_180, - self.haunchwidth_270, 0)
            traverse3 += AllplanGeo.Point3D(self.column_length + self.haunchwidth_0,  - self.haunchwidth_270, 0)
            traverse3 += AllplanGeo.Point3D(self.column_length + self.haunchwidth_0, self.column_width+ self.haunchwidth_90, 0)
            traverse3 += AllplanGeo.Point3D(- self.haunchwidth_180, self.column_width+ self.haunchwidth_90, 0)
            traverse3 += AllplanGeo.Point3D(- self.haunchwidth_180, - self.haunchwidth_270, 0)

        if not GeometryValidate.is_valid(traverse3):
            return False

        #End-Polygon
        traverse4  = AllplanGeo.Polygon3D()
        traverse4 += AllplanGeo.Point3D(0, 0, self.height_head)
        traverse4 += AllplanGeo.Point3D(self.column_length , 0, self.height_head)
        traverse4 += AllplanGeo.Point3D(self.column_length , self.column_width , self.height_head)
        traverse4 += AllplanGeo.Point3D(0, self.column_width , self.height_head)
        traverse4 += AllplanGeo.Point3D(0, 0, self.height_head)

        if self.haunchinclude == 1: #haunch
            traverse4  = AllplanGeo.Polygon3D()
            traverse4 += AllplanGeo.Point3D(- self.haunchwidth_180, - self.haunchwidth_270, self.height_head)
            traverse4 += AllplanGeo.Point3D(self.column_length + self.haunchwidth_0,  - self.haunchwidth_270, self.height_head)
            traverse4 += AllplanGeo.Point3D(self.column_length + self.haunchwidth_0, self.column_width+ self.haunchwidth_90 , self.height_head)
            traverse4 += AllplanGeo.Point3D(- self.haunchwidth_180, self.column_width+ self.haunchwidth_90, self.height_head)
            traverse4 += AllplanGeo.Point3D(- self.haunchwidth_180, - self.haunchwidth_270, self.height_head)

        if not GeometryValidate.is_valid(traverse4):
            return False

        err, polyhedron_minued = AllplanGeo.CreatePolyhedron(traverse3, traverse4)

        #move the polyhedron-parts in the correct position and create the final polyhedron
        polyhedron_minued = AllplanGeo.Move( polyhedron_minued, AllplanGeo.Vector3D(- self.ref_pnt_x_head + self.abs_refpkt_x_head , - self.ref_pnt_y_head  + self.abs_refpkt_y_head  ,  self.ref_pnt_z_head  + self.abs_refpkt_z_head   ) )

        #
        #subtraction polyhedron I
        #
        #Front-Polygon
        dy_off = -10000  # in Ermangelung von CutPlanes
        dz_off = self.height_head - self.height_storage_I
        traverse1  = AllplanGeo.Polygon3D()
        traverse1 += AllplanGeo.Point3D(0, dy_off, dz_off)
        traverse1 += AllplanGeo.Point3D(- self.width_storage_I, dy_off, dz_off)
        traverse1 += AllplanGeo.Point3D(- self.width_storage_I, dy_off, self.height_storage_I + dz_off)
        traverse1 += AllplanGeo.Point3D(0, dy_off, self.height_storage_I + dz_off)
        traverse1 += AllplanGeo.Point3D(0, dy_off, dz_off)

        if not GeometryValidate.is_valid(traverse1):
            return False

        #End-Polygon
        dy_off = 10000
        traverse2  = AllplanGeo.Polygon3D()
        traverse2 += AllplanGeo.Point3D(0, self.column_width + dy_off, dz_off)
        traverse2 += AllplanGeo.Point3D(- self.width_storage_I, self.column_width + dy_off, dz_off)
        traverse2 += AllplanGeo.Point3D(- self.width_storage_I,self.column_width + dy_off, self.height_storage_I + dz_off)
        traverse2 += AllplanGeo.Point3D(0, self.column_width + dy_off, self.height_storage_I + dz_off)
        traverse2 += AllplanGeo.Point3D(0, self.column_width + dy_off, dz_off)
                            
        if not GeometryValidate.is_valid(traverse2):
            return False

        #create the polyhedron-parts in the correct position and create the subtraction polyhedron
        err, polyhedron = AllplanGeo.CreatePolyhedron(traverse1, traverse2)
        

        #rotate the polyhedron-parts in the correct position and create the final polyhedron
        angle_z = AllplanGeo.Angle()
        angle_z.Deg = self.rot_z_head 
        rot_mat = AllplanGeo.Matrix3D()
        rot_mat.SetRotation(AllplanGeo.Line3D(AllplanGeo.Point3D(self.ref_pnt_x_head_sub  , self.ref_pnt_y_head_sub , self.ref_pnt_z_head_sub   ), AllplanGeo.Point3D(self.ref_pnt_x_head_sub , self.ref_pnt_y_head_sub ,  self.ref_pnt_z_head_sub   + 1000)), angle_z )
        polyhedron = AllplanGeo.Transform(polyhedron, rot_mat)
        
        if not GeometryValidate.is_valid(polyhedron):
           return False

        #move the polyhedron-parts in the correct position and create the final polyhedron
        polyhedron = AllplanGeo.Move( polyhedron, AllplanGeo.Vector3D(- self.ref_pnt_x_head_sub + self.abs_refpkt_x_head  , - self.ref_pnt_y_head_sub  + self.abs_refpkt_y_head  ,  self.ref_pnt_z_head_sub  + self.abs_refpkt_z_head   ) )


        if  self.binderbothsided == True:
            #
            #subtraction polyhedron II
            #
            #Front-Polygon
            dy_off = -10000  # in Ermangelung von CutPlanes
            dz_off = self.height_head - self.height_storage_II
            traverse1  = AllplanGeo.Polygon3D()
            traverse1 += AllplanGeo.Point3D(0, dy_off, dz_off)
            traverse1 += AllplanGeo.Point3D(- self.width_storage_II, dy_off, dz_off)
            traverse1 += AllplanGeo.Point3D(- self.width_storage_II, dy_off, self.height_storage_II + dz_off)
            traverse1 += AllplanGeo.Point3D(0, dy_off, self.height_storage_II + dz_off)
            traverse1 += AllplanGeo.Point3D(0, dy_off, dz_off)

            if not GeometryValidate.is_valid(traverse1):
                return False

            #End-Polygon
            dy_off = 10000
            traverse2  = AllplanGeo.Polygon3D()
            traverse2 += AllplanGeo.Point3D(0, self.column_width + dy_off, dz_off)
            traverse2 += AllplanGeo.Point3D(- self.width_storage_II, self.column_width + dy_off, dz_off)
            traverse2 += AllplanGeo.Point3D(- self.width_storage_II,self.column_width + dy_off, self.height_storage_II + dz_off)
            traverse2 += AllplanGeo.Point3D(0, self.column_width + dy_off, self.height_storage_II + dz_off)
            traverse2 += AllplanGeo.Point3D(0, self.column_width + dy_off, dz_off)
                            
            if not GeometryValidate.is_valid(traverse2):
                return False

            #create the polyhedron-parts in the correct position and create the subtraction polyhedron
            err, polyhedronII = AllplanGeo.CreatePolyhedron(traverse1, traverse2)
        
            #rotate the polyhedron-parts in the correct position and create the final polyhedron
            angle_z = AllplanGeo.Angle()
            angle_z.Deg = self.rot_z_head + 180.
            rot_mat = AllplanGeo.Matrix3D()
            rot_mat.SetRotation(AllplanGeo.Line3D(AllplanGeo.Point3D(self.ref_pnt_x_head_subr  , self.ref_pnt_y_head_subr , self.ref_pnt_z_head_sub   ), AllplanGeo.Point3D(self.ref_pnt_x_head_subr , self.ref_pnt_y_head_subr ,  self.ref_pnt_z_head_sub   + 1000)), angle_z )
            polyhedronII = AllplanGeo.Transform(polyhedronII, rot_mat)
        
            if not GeometryValidate.is_valid(polyhedronII):
               return False

            #move the polyhedron-parts in the correct position and create the final polyhedron
            polyhedronII = AllplanGeo.Move( polyhedronII, AllplanGeo.Vector3D( -self.ref_pnt_x_head_subr + self.abs_refpkt_x_head  ,  -self.ref_pnt_y_head_subr  + self.abs_refpkt_y_head  ,  self.ref_pnt_z_head_sub  + self.abs_refpkt_z_head   ) )


        err, polyhed = AllplanGeo.MakeSubtraction(polyhedron_minued,polyhedron)

        if  self.binderbothsided == True:
            err, polyhed = AllplanGeo.MakeSubtraction(polyhed,polyhedronII)

        #------------------ create the geometry - haunch
        if self.haunchinclude == 1:
            polyhedron_hunch = self.create_geometry_haunch()
            err, polyhed = AllplanGeo.MakeUnion(polyhedron_hunch,polyhed)
        #

           
        self.m_model_ele_list.append(AllplanBasisElements.ModelElement3D(com_prop, polyhed))


        return True


    def create_geometry_niche(self):
        """
        Create the element geometries

        Args:
            build_ele:  the building element.
        """
        #set the properties
        com_prop = Select_Basics.create_com_prop(self)

        #
        #minuend polyhedron
        #
        #create the polyhedron-parts in the correct position and create the minuend polyhedron
        #Front-Polygon
        traverse3  = AllplanGeo.Polygon3D()
        traverse3 += AllplanGeo.Point3D(0, 0, 0)
        traverse3 += AllplanGeo.Point3D(self.column_length, 0, 0)
        traverse3 += AllplanGeo.Point3D(self.column_length, self.column_width, 0)
        traverse3 += AllplanGeo.Point3D(0, self.column_width, 0)
        traverse3 += AllplanGeo.Point3D(0, 0, 0)

        if self.haunchinclude == 1: #haunch
            traverse3  = AllplanGeo.Polygon3D()
            traverse3 += AllplanGeo.Point3D(- self.haunchwidth_180, - self.haunchwidth_270, 0)
            traverse3 += AllplanGeo.Point3D(self.column_length + self.haunchwidth_0,  - self.haunchwidth_270, 0)
            traverse3 += AllplanGeo.Point3D(self.column_length + self.haunchwidth_0, self.column_width + self.haunchwidth_90, 0)
            traverse3 += AllplanGeo.Point3D(- self.haunchwidth_180, self.column_width + self.haunchwidth_90, 0)
            traverse3 += AllplanGeo.Point3D(- self.haunchwidth_180, - self.haunchwidth_270, 0)

        if not GeometryValidate.is_valid(traverse3):
            return False

        #End-Polygon
        traverse4  = AllplanGeo.Polygon3D()
        traverse4 += AllplanGeo.Point3D(0, 0, self.height_head)
        traverse4 += AllplanGeo.Point3D(self.column_length , 0, self.height_head)
        traverse4 += AllplanGeo.Point3D(self.column_length , self.column_width , self.height_head)
        traverse4 += AllplanGeo.Point3D(0, self.column_width , self.height_head)
        traverse4 += AllplanGeo.Point3D(0, 0, self.height_head)

        if self.haunchinclude == 1: #haunch
            traverse4  = AllplanGeo.Polygon3D()
            traverse4 += AllplanGeo.Point3D(- self.haunchwidth_180, - self.haunchwidth_270, self.height_head)
            traverse4 += AllplanGeo.Point3D(self.column_length + self.haunchwidth_0,  - self.haunchwidth_270, self.height_head)
            traverse4 += AllplanGeo.Point3D(self.column_length + self.haunchwidth_0, self.column_width + self.haunchwidth_90 , self.height_head)
            traverse4 += AllplanGeo.Point3D(- self.haunchwidth_180, self.column_width + self.haunchwidth_90, self.height_head)
            traverse4 += AllplanGeo.Point3D(- self.haunchwidth_180, - self.haunchwidth_270, self.height_head)

        if not GeometryValidate.is_valid(traverse4):
            return False

        err, polyhedron_minued = AllplanGeo.CreatePolyhedron(traverse3, traverse4)

        #move the polyhedron-parts in the correct position and create the final polyhedron
        polyhedron_minued = AllplanGeo.Move( polyhedron_minued, AllplanGeo.Vector3D(- self.ref_pnt_x_head + self.abs_refpkt_x_head , - self.ref_pnt_y_head  + self.abs_refpkt_y_head  ,  self.ref_pnt_z_head  + self.abs_refpkt_z_head   ) )

        #
        #subtraction polyhedron I
        #
        #Front-Polygon
        dz_off = self.height_head - self.height_niche_I
        traverse1  = AllplanGeo.Polygon3D()
        traverse1 += AllplanGeo.Point3D(0, 0, dz_off)
        traverse1 += AllplanGeo.Point3D(0, 0, self.height_niche_I + dz_off)
        traverse1 += AllplanGeo.Point3D(0, self.width_niche_I, self.height_niche_I + dz_off)
        traverse1 += AllplanGeo.Point3D(0, self.width_niche_I, dz_off)
        traverse1 += AllplanGeo.Point3D(0, 0, dz_off)

        if not GeometryValidate.is_valid(traverse1):
            return False

        #End-Polygon
        traverse2  = AllplanGeo.Polygon3D()
        traverse2 += AllplanGeo.Point3D(-self.depth_niche_I, 0, dz_off)
        traverse2 += AllplanGeo.Point3D(-self.depth_niche_I, 0, self.height_niche_I + dz_off)
        traverse2 += AllplanGeo.Point3D(-self.depth_niche_I, self.width_niche_I, self.height_niche_I + dz_off)
        traverse2 += AllplanGeo.Point3D(-self.depth_niche_I, self.width_niche_I, dz_off)
        traverse2 += AllplanGeo.Point3D(-self.depth_niche_I, 0, dz_off)
                            
        if not GeometryValidate.is_valid(traverse2):
            return False

        #create the polyhedron-parts in the correct position and create the subtraction polyhedron
        err, polyhedron = AllplanGeo.CreatePolyhedron(traverse1, traverse2)

         #rotate the polyhedron-parts in the correct position and create the final polyhedron
        angle_z = AllplanGeo.Angle()
        angle_z.Deg = self.rot_z_head 
        rot_mat = AllplanGeo.Matrix3D()
        rot_mat.SetRotation(AllplanGeo.Line3D(AllplanGeo.Point3D(self.ref_pnt_x_head_sub  , self.ref_pnt_y_head_sub , self.ref_pnt_z_head_sub   ), AllplanGeo.Point3D(self.ref_pnt_x_head_sub , self.ref_pnt_y_head_sub ,  self.ref_pnt_z_head_sub   + 1000)), angle_z )
        polyhedron = AllplanGeo.Transform(polyhedron, rot_mat)
        
        if not GeometryValidate.is_valid(polyhedron):
           return False

        #move the polyhedron-parts in the correct position and create the final polyhedron
        polyhedron = AllplanGeo.Move( polyhedron, AllplanGeo.Vector3D(- self.ref_pnt_x_head_sub + self.abs_refpkt_x_head  , - self.ref_pnt_y_head_sub  + self.abs_refpkt_y_head  ,  self.ref_pnt_z_head_sub  + self.abs_refpkt_z_head   ) )


        if  self.nichebothsided == True:
            #
            #subtraction polyhedron II
            #
            #Front-Polygon
            dz_off = self.height_head - self.height_niche_II
            traverse1  = AllplanGeo.Polygon3D()
            traverse1 += AllplanGeo.Point3D(0, 0, dz_off)
            traverse1 += AllplanGeo.Point3D(0, 0, self.height_niche_II + dz_off)
            traverse1 += AllplanGeo.Point3D(0, self.width_niche_II, self.height_niche_II + dz_off)
            traverse1 += AllplanGeo.Point3D(0, self.width_niche_II, dz_off)
            traverse1 += AllplanGeo.Point3D(0, 0, dz_off)

            if not GeometryValidate.is_valid(traverse1):
                return False

            #End-Polygon

            traverse2  = AllplanGeo.Polygon3D()
            traverse2 += AllplanGeo.Point3D(-self.depth_niche_II, 0, dz_off)
            traverse2 += AllplanGeo.Point3D(-self.depth_niche_II, 0, self.height_niche_II + dz_off)
            traverse2 += AllplanGeo.Point3D(-self.depth_niche_II, self.width_niche_II, self.height_niche_II + dz_off)
            traverse2 += AllplanGeo.Point3D(-self.depth_niche_II, self.width_niche_II, dz_off)
            traverse2 += AllplanGeo.Point3D(-self.depth_niche_II, 0, dz_off)
                            
            if not GeometryValidate.is_valid(traverse2):
                return False

            #create the polyhedron-parts in the correct position and create the subtraction polyhedron
            err, polyhedronII = AllplanGeo.CreatePolyhedron(traverse1, traverse2)
        
            #rotate the polyhedron-parts in the correct position and create the final polyhedron
            angle_z = AllplanGeo.Angle()
            angle_z.Deg = self.rot_z_head + 180.
            rot_mat = AllplanGeo.Matrix3D()
            rot_mat.SetRotation(AllplanGeo.Line3D(AllplanGeo.Point3D(self.ref_pnt_x_head_subr  , self.ref_pnt_y_head_subr , self.ref_pnt_z_head_sub   ), AllplanGeo.Point3D(self.ref_pnt_x_head_subr , self.ref_pnt_y_head_subr ,  self.ref_pnt_z_head_sub   + 1000)), angle_z )
            polyhedronII = AllplanGeo.Transform(polyhedronII, rot_mat)
        
            if not GeometryValidate.is_valid(polyhedronII):
               return False

            #move the polyhedron-parts in the correct position and create the final polyhedron
            polyhedronII = AllplanGeo.Move( polyhedronII, AllplanGeo.Vector3D( -self.ref_pnt_x_head_subr + self.abs_refpkt_x_head  ,  -self.ref_pnt_y_head_subr  + self.abs_refpkt_y_head  ,  self.ref_pnt_z_head_sub  + self.abs_refpkt_z_head   ) )


        err, polyhed = AllplanGeo.MakeSubtraction(polyhedron_minued,polyhedron)

        if  self.nichebothsided == True:
            err, polyhed = AllplanGeo.MakeSubtraction(polyhed,polyhedronII)

        #------------------ create the geometry - haunch
        if self.haunchinclude == 1:
            polyhedron_hunch = self.create_geometry_haunch()
            err, polyhed = AllplanGeo.MakeUnion(polyhedron_hunch,polyhed)
        #

        self.m_model_ele_list.append(AllplanBasisElements.ModelElement3D(com_prop, polyhed))

        return True



    def create_geometry_fork(self):
        """
        Create the element geometries

        Args:
            build_ele:  the building element.
        """
        #set the properties
        com_prop = Select_Basics.create_com_prop(self)
        
        #
        #minuend polyhedron 
        #
        #create the polyhedron-parts in the correct position and create the minuend polyhedron
        #Front-Polygon
        traverse3  = AllplanGeo.Polygon3D()
        traverse3 += AllplanGeo.Point3D(0, 0, 0)
        traverse3 += AllplanGeo.Point3D(self.column_length, 0, 0)
        traverse3 += AllplanGeo.Point3D(self.column_length, self.column_width, 0)
        traverse3 += AllplanGeo.Point3D(0, self.column_width, 0)
        traverse3 += AllplanGeo.Point3D(0, 0, 0)

        if self.haunchinclude == 1: #haunch
            traverse3  = AllplanGeo.Polygon3D()
            traverse3 += AllplanGeo.Point3D(- self.haunchwidth_180, - self.haunchwidth_270, 0)
            traverse3 += AllplanGeo.Point3D(self.column_length + self.haunchwidth_0,  - self.haunchwidth_270, 0)
            traverse3 += AllplanGeo.Point3D(self.column_length + self.haunchwidth_0, self.column_width + self.haunchwidth_90, 0)
            traverse3 += AllplanGeo.Point3D(- self.haunchwidth_180, self.column_width + self.haunchwidth_90, 0)
            traverse3 += AllplanGeo.Point3D(- self.haunchwidth_180, - self.haunchwidth_270, 0)

        if not GeometryValidate.is_valid(traverse3):
            return False

        #End-Polygon
        traverse4  = AllplanGeo.Polygon3D()
        traverse4 += AllplanGeo.Point3D(0, 0, self.height_head)
        traverse4 += AllplanGeo.Point3D(self.column_length , 0, self.height_head)
        traverse4 += AllplanGeo.Point3D(self.column_length , self.column_width , self.height_head)
        traverse4 += AllplanGeo.Point3D(0, self.column_width , self.height_head)
        traverse4 += AllplanGeo.Point3D(0, 0, self.height_head)

        if self.haunchinclude == 1: #haunch
            traverse4  = AllplanGeo.Polygon3D()
            traverse4 += AllplanGeo.Point3D(- self.haunchwidth_180, - self.haunchwidth_270, self.height_head)
            traverse4 += AllplanGeo.Point3D(self.column_length + self.haunchwidth_0,  - self.haunchwidth_270, self.height_head)
            traverse4 += AllplanGeo.Point3D(self.column_length + self.haunchwidth_0, self.column_width + self.haunchwidth_90 , self.height_head)
            traverse4 += AllplanGeo.Point3D(- self.haunchwidth_180, self.column_width + self.haunchwidth_90, self.height_head)
            traverse4 += AllplanGeo.Point3D(- self.haunchwidth_180, - self.haunchwidth_270, self.height_head)

        if not GeometryValidate.is_valid(traverse4):
            return False

        err, polyhedron_minued = AllplanGeo.CreatePolyhedron(traverse3, traverse4)

        #move the polyhedron-parts in the correct position and create the final polyhedron
        polyhedron_minued = AllplanGeo.Move( polyhedron_minued, AllplanGeo.Vector3D(- self.ref_pnt_x_head + self.abs_refpkt_x_head , - self.ref_pnt_y_head  + self.abs_refpkt_y_head  ,  self.ref_pnt_z_head  + self.abs_refpkt_z_head   ) )
        
        #
        #subtraction polyhedron I
        #
        #Front-Polygon

        if self.rot_z_head ==   0: dx_off = self.column_length + self.haunchwidth_0 + self.haunchwidth_180
        if self.rot_z_head ==  90: dx_off = self.column_width + self.haunchwidth_90 + self.haunchwidth_270
        if self.rot_z_head == 180: dx_off = self.column_length + self.haunchwidth_0 + self.haunchwidth_180
        if self.rot_z_head == 270: dx_off = self.column_width + self.haunchwidth_90 + self.haunchwidth_270

        dz_off = self.height_head - self.height_fork_I
        traverse1  = AllplanGeo.Polygon3D()
        traverse1 += AllplanGeo.Point3D(0, 0, dz_off)
        traverse1 += AllplanGeo.Point3D(0, 0, self.height_fork_I + dz_off)
        traverse1 += AllplanGeo.Point3D(0, self.width_fork_I, self.height_fork_I + dz_off)
        traverse1 += AllplanGeo.Point3D(0, self.width_fork_I, dz_off)
        traverse1 += AllplanGeo.Point3D(0, 0, dz_off)

        if not GeometryValidate.is_valid(traverse1):
            return False

        #End-Polygon
        traverse2  = AllplanGeo.Polygon3D()
        traverse2 += AllplanGeo.Point3D(- dx_off, 0, dz_off)
        traverse2 += AllplanGeo.Point3D(- dx_off, 0, self.height_fork_I + dz_off)
        traverse2 += AllplanGeo.Point3D(- dx_off, self.width_fork_I, self.height_fork_I + dz_off)
        traverse2 += AllplanGeo.Point3D(- dx_off, self.width_fork_I, dz_off)
        traverse2 += AllplanGeo.Point3D(- dx_off, 0, dz_off)
                            
        if not GeometryValidate.is_valid(traverse2):
            return False

        #create the polyhedron-parts in the correct position and create the subtraction polyhedron
        err, polyhedron = AllplanGeo.CreatePolyhedron(traverse1, traverse2)

        #rotate the polyhedron-parts in the correct position and create the final polyhedron
        angle_z = AllplanGeo.Angle()
        angle_z.Deg = self.rot_z_head 
        rot_mat = AllplanGeo.Matrix3D()
        rot_mat.SetRotation(AllplanGeo.Line3D(AllplanGeo.Point3D(self.ref_pnt_x_head_sub  , self.ref_pnt_y_head_sub , self.ref_pnt_z_head_sub   ), AllplanGeo.Point3D(self.ref_pnt_x_head_sub , self.ref_pnt_y_head_sub ,  self.ref_pnt_z_head_sub   + 1000)), angle_z )
        polyhedron = AllplanGeo.Transform(polyhedron, rot_mat)
        
        if not GeometryValidate.is_valid(polyhedron):
           return False

        #move the polyhedron-parts in the correct position and create the final polyhedron
        polyhedron = AllplanGeo.Move( polyhedron, AllplanGeo.Vector3D(- self.ref_pnt_x_head_sub + self.abs_refpkt_x_head  , - self.ref_pnt_y_head_sub  + self.abs_refpkt_y_head  ,  self.ref_pnt_z_head_sub  + self.abs_refpkt_z_head   ) )

        err, polyhed = AllplanGeo.MakeSubtraction(polyhedron_minued,polyhedron)


        if self.fork_right_angeled == True:
            #
            #subtraction polyhedron II
            #
            #Front-Polygon
            
            if self.rot_z_head ==   0: dx_off = self.column_width + self.haunchwidth_90 + self.haunchwidth_270
            if self.rot_z_head ==  90: dx_off = self.column_length + self.haunchwidth_0 + self.haunchwidth_180
            if self.rot_z_head == 180: dx_off = self.column_width + self.haunchwidth_90 + self.haunchwidth_270
            if self.rot_z_head == 270: dx_off = self.column_length + self.haunchwidth_0 + self.haunchwidth_180

            dz_off = self.height_head - self.height_fork_II
            traverse1  = AllplanGeo.Polygon3D()
            traverse1 += AllplanGeo.Point3D(0, 0, dz_off)
            traverse1 += AllplanGeo.Point3D(0, 0, self.height_fork_II + dz_off)
            traverse1 += AllplanGeo.Point3D(0, self.width_fork_II, self.height_fork_II + dz_off)
            traverse1 += AllplanGeo.Point3D(0, self.width_fork_II, dz_off)
            traverse1 += AllplanGeo.Point3D(0, 0, dz_off)

            if not GeometryValidate.is_valid(traverse1):
                return False

            #End-Polygon
            traverse2  = AllplanGeo.Polygon3D()
            traverse2 += AllplanGeo.Point3D(- dx_off, 0, dz_off)
            traverse2 += AllplanGeo.Point3D(- dx_off, 0, self.height_fork_II + dz_off)
            traverse2 += AllplanGeo.Point3D(- dx_off, self.width_fork_II, self.height_fork_II + dz_off)
            traverse2 += AllplanGeo.Point3D(- dx_off, self.width_fork_II, dz_off)
            traverse2 += AllplanGeo.Point3D(- dx_off, 0, dz_off)
                            
            if not GeometryValidate.is_valid(traverse2):
                return False

            #create the polyhedron-parts in the correct position and create the subtraction polyhedron
            err, polyhedron = AllplanGeo.CreatePolyhedron(traverse1, traverse2)

            #rotate the polyhedron-parts in the correct position and create the final polyhedron
            angle_z = AllplanGeo.Angle()
            angle_z.Deg = self.rot_z_head + 90.
            rot_mat = AllplanGeo.Matrix3D()
            rot_mat.SetRotation(AllplanGeo.Line3D(AllplanGeo.Point3D(self.ref_pnt_x_head_sub_II  , self.ref_pnt_y_head_sub_II , self.ref_pnt_z_head_sub   ), AllplanGeo.Point3D(self.ref_pnt_x_head_sub_II , self.ref_pnt_y_head_sub_II ,  self.ref_pnt_z_head_sub   + 1000)), angle_z )
            polyhedron = AllplanGeo.Transform(polyhedron, rot_mat)
        
            if not GeometryValidate.is_valid(polyhedron):
               return False

            #move the polyhedron-parts in the correct position and create the final polyhedron
            polyhedron = AllplanGeo.Move( polyhedron, AllplanGeo.Vector3D(- self.ref_pnt_x_head_sub_II + self.abs_refpkt_x_head  , - self.ref_pnt_y_head_sub_II  + self.abs_refpkt_y_head  ,  self.ref_pnt_z_head_sub  + self.abs_refpkt_z_head   ) )

            err, polyhed = AllplanGeo.MakeSubtraction(polyhed,polyhedron)


        #------------------ create the geometry - haunch
        if self.haunchinclude == 1:
            polyhedron_hunch = self.create_geometry_haunch()
            err, polyhed = AllplanGeo.MakeUnion(polyhedron_hunch,polyhed)
        #

        self.m_model_ele_list.append(AllplanBasisElements.ModelElement3D(com_prop, polyhed))

        return True


