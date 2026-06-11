"""
Script for Binder_Geo_Body.py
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
from StdReinfShapeBuilder.IProfileReinfShapeBuilder import get_rotation_matrix_from_yz_to_xy
from StdReinfShapeBuilder.BarShapePlacementUtil import BarShapePlacementUtil

from  .PP_Interpret_Basics import Select_Basics

print('Load Binder_Geo_Body.py')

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
    element = binder_geo(doc)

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

    element = binder_geo(doc)

    return create_element(build_ele_list, build_ele_composite, doc)



class binder_geo():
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
       #print('Create the binder_geo_body')
        
        if self.import_parameter_list(build_ele_list) == False:
            return (self.m_model_ele_list, self.m_handle_list)

        #binder-type: 0->shed_roof; 1->saddle_roof
        if self.bindertype == 0:
            if self.create_geometry_sheed_roof() == False:
                return (self.m_model_ele_list, self.m_handle_list)
        else:
            if self.create_geometry_saddle_roof() == False:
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

        #binder-type: 0->shed_roof; 1->saddle_roof
        self.bindertype                 = build_ele.BinderType.value

        #------------------ assign the geometrie parameter 
        self.length                     = build_ele.Length.value
        self.width                      = build_ele.Width.value
        self.height_begin               = build_ele.Height_Begin.value
        self.height_end                 = build_ele.Height_End.value

        #------------------ assign the style parameter
        self.editor                     = build_ele.__Editor__.value
        self.interpreter                = build_ele.__Interpreter__.value
        
        #------------------ assign the additional geometrie parameter depends on bindertyp: saddle-roof
        self.length_left                = build_ele.Length_Left.value
        self.length_right               = build_ele.Length_Right.value
        self.height_middle              = build_ele.Height_Middle.value
        self.saddle_roof_sym            = build_ele.Saddle_Roof_Sym.value
                

        #------------------ assign the additional geometrie parameter-support - start - end
        self.withsupportstart           = build_ele.WithSupportStart.value
        self.support_start_length       = build_ele.Support_Start_Length.value
        self.support_start_height       = build_ele.Support_Start_Height.value

        self.withsupportend             = build_ele.WithSupportEnd.value
        self.support_end_length         = build_ele.Support_End_Length.value
        self.support_end_height         = build_ele.Support_End_Height.value

        #------------------ assign the additional geometrie parameter-flange on top
        self.flangeontop                = build_ele.FlangeOnTop.value
        self.flangeontop_width          = build_ele.FlangeOnTop_Width.value
        self.flangeontop_height         = build_ele.FlangeOnTop_Height.value
        self.flangeontop_bevel_heigth   = build_ele.FlangeOnTop_Bevel_Heigth.value
        self.flangeontop_start          = build_ele.FlangeOnTop_Start.value
        self.flangeontop_end            = build_ele.FlangeOnTop_End.value

        #------------------ assign the additional geometrie parameter-flange on bottom
        self.flangeonbottom             = build_ele.FlangeOnBottom.value
        self.flangeonbottom_width       = build_ele.FlangeOnBottom_Width.value
        self.flangeonbottom_height      = build_ele.FlangeOnBottom_Height.value
        self.flangeonbottom_bevel_heigth= build_ele.FlangeOnBottom_Bevel_Heigth.value
        self.flangeonbottom_start       = build_ele.FlangeOnBottom_Start.value
        self.flangeonbottom_end         = build_ele.FlangeOnBottom_End.value

        #------------------ assign the additional geometrie parameter-fillet on start
        self.filletstart                = build_ele.FilletStart.value
        self.filletstart_width          = build_ele.FilletStart_Width.value
        self.filletstart_length         = build_ele.FilletStart_Length.value
        self.filletstart_bevel_length   = build_ele.FilletStart_Bevel_Length.value

        #------------------ assign the additional geometrie parameter-fillet on end
        self.filletend                  = build_ele.FilletEnd.value
        self.filletend_width            = build_ele.FilletEnd_Width.value
        self.filletend_length           = build_ele.FilletEnd_Length.value
        self.filletend_bevel_length     = build_ele.FilletEnd_Bevel_Length.value

        #------------------ calculate the geometrie parameter
        self.abs_refpkt_x               = self.local_refpkt_x + self.offset_refpkt_x
        self.abs_refpkt_y               = self.local_refpkt_y + self.offset_refpkt_y
        self.abs_refpkt_z               = self.local_refpkt_z + self.offset_refpkt_z

        #------------------ assign the location movement: manufacture <--> cursor
        self.ref_pnt_x                  = 0
        self.ref_pnt_y                  = self.width / 2
        self.ref_pnt_z                  = 0

        #------------------ assign the style parameter
        Select_Basics.import_design_values(self, build_ele_list) 

        build_ele = build_ele_list[2]

        self.concrete_cover             = build_ele.ConcreteCover.value
        self.bending_roller             = build_ele.BendingRoller.value
        self.concrete_grade             = build_ele.ConcreteGrade.value
        self.steel_grade                = build_ele.SteelGrade.value


        #Beam: Stirrup area 1
        self.length_stir_1              = build_ele.Length_Stir_1.value
        self.diameter_stir_1            = build_ele.Diameter_Stir_1.value
        self.distance_stir_1            = build_ele.Distance_Stir_1.value

        #Beam: Stirrup area 2
        self.length_stir_2              = build_ele.Length_Stir_2.value
        self.diameter_stir_2            = build_ele.Diameter_Stir_2.value
        self.distance_stir_2            = build_ele.Distance_Stir_2.value

        #Beam: Stirrup area 3
        self.length_stir_3              = build_ele.Length_Stir_3.value
        self.diameter_stir_3            = build_ele.Diameter_Stir_3.value
        self.distance_stir_3            = build_ele.Distance_Stir_3.value

        #LongidutionalBar
        self.dist_longbar               = build_ele.Distance_LongBar.value
        self.diameter_longbar           = build_ele.Diameter_LongBar.value

        #------------------ assign the geometric parameter
        if self.editor == True or self.interpreter == True:
            self.start_bar_pos = 1
        else:
            self.start_bar_pos = 1

        
    def create_geometry_sheed_roof(self):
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
        traverse1 += AllplanGeo.Point3D(0, self.width, self.height_begin)
        traverse1 += AllplanGeo.Point3D(0, 0, self.height_begin)
        traverse1 += AllplanGeo.Point3D(0, 0, 0)

        if not GeometryValidate.is_valid(traverse1):
            return False

        #End-Polygon
        traverse2  = AllplanGeo.Polygon3D()
        traverse2 += AllplanGeo.Point3D(self.length, 0, 0)
        traverse2 += AllplanGeo.Point3D(self.length, self.width, 0)
        traverse2 += AllplanGeo.Point3D(self.length, self.width, self.height_end)
        traverse2 += AllplanGeo.Point3D(self.length, 0, self.height_end)
        traverse2 += AllplanGeo.Point3D(self.length, 0, 0)

        if not GeometryValidate.is_valid(traverse2):
            return False


        #support ?
        if self.withsupportstart:
            #support-start
            point1s = AllplanGeo.Point3D(0, 0, 0) 
            point2s = AllplanGeo.Point3D(self.support_start_length, self.width + self.filletstart_width , self.support_start_height)

        if self.withsupportend:
            #support-end
            point1e = AllplanGeo.Point3D(0, 0, 0) 
            point2e = AllplanGeo.Point3D(self.support_end_length, self.width + self.filletend_width, self.support_end_height)

        #flange on top?
        if self.flangeontop:
        #complete flage on top: 2 x 3D-Polygons
        #flange-left-polygon
            flance_top_left_pol  = AllplanGeo.Polygon3D()
            flance_top_left_pol += AllplanGeo.Point3D(0, 0, self.height_begin - self.flangeontop_height - self.flangeontop_bevel_heigth)
            flance_top_left_pol += AllplanGeo.Point3D(0, - self.width / 2., self.height_begin - self.flangeontop_height - self.flangeontop_bevel_heigth)
            flance_top_left_pol += AllplanGeo.Point3D(0, - self.flangeontop_width/2., self.height_begin - self.flangeontop_height)
            flance_top_left_pol += AllplanGeo.Point3D(0, - self.flangeontop_width/2., self.height_begin )
            flance_top_left_pol += AllplanGeo.Point3D(0,   self.flangeontop_width/2., self.height_begin )
            flance_top_left_pol += AllplanGeo.Point3D(0,   self.flangeontop_width/2., self.height_begin - self.flangeontop_height )
            flance_top_left_pol += AllplanGeo.Point3D(0,   self.width / 2., self.height_begin - self.flangeontop_height - self.flangeontop_bevel_heigth)
            flance_top_left_pol += AllplanGeo.Point3D(0, 0, self.height_begin - self.flangeontop_height - self.flangeontop_bevel_heigth)

        #flange-right-polygon
            flance_top_right_pol  = AllplanGeo.Polygon3D()
            flance_top_right_pol += AllplanGeo.Point3D(self.length, 0, self.height_end - self.flangeontop_height - self.flangeontop_bevel_heigth)
            flance_top_right_pol += AllplanGeo.Point3D(self.length, - self.width / 2., self.height_end - self.flangeontop_height - self.flangeontop_bevel_heigth)
            flance_top_right_pol += AllplanGeo.Point3D(self.length, - self.flangeontop_width/2., self.height_end - self.flangeontop_height)
            flance_top_right_pol += AllplanGeo.Point3D(self.length, - self.flangeontop_width/2., self.height_end )
            flance_top_right_pol += AllplanGeo.Point3D(self.length,   self.flangeontop_width/2., self.height_end )
            flance_top_right_pol += AllplanGeo.Point3D(self.length,   self.flangeontop_width/2., self.height_end - self.flangeontop_height )
            flance_top_right_pol += AllplanGeo.Point3D(self.length,   self.width / 2., self.height_end - self.flangeontop_height - self.flangeontop_bevel_heigth)
            flance_top_right_pol += AllplanGeo.Point3D(self.length, 0, self.height_end - self.flangeontop_height - self.flangeontop_bevel_heigth)

            #create the polyhedron
            err, polyhedron_flange_top_complete = AllplanGeo.CreatePolyhedron(flance_top_left_pol, flance_top_right_pol)

            if self.flangeontop_start != 0. :
                    #2 x subtraction flanges on top: 3D-Polygon and path
                    #flange-left-polygon
                    flance_top_left_pol  = AllplanGeo.Polygon3D()
                    flance_top_left_pol += AllplanGeo.Point3D(0, 0, self.height_begin - self.flangeontop_height - self.flangeontop_bevel_heigth)
                    flance_top_left_pol += AllplanGeo.Point3D(0, - self.width / 2., self.height_begin - self.flangeontop_height - self.flangeontop_bevel_heigth)
                    flance_top_left_pol += AllplanGeo.Point3D(0, - self.flangeontop_width/2., self.height_begin - self.flangeontop_height)
                    flance_top_left_pol += AllplanGeo.Point3D(0, - self.flangeontop_width/2., self.height_begin )
                    flance_top_left_pol += AllplanGeo.Point3D(0,   self.flangeontop_width/2., self.height_begin )
                    flance_top_left_pol += AllplanGeo.Point3D(0,   self.flangeontop_width/2., self.height_begin - self.flangeontop_height )
                    flance_top_left_pol += AllplanGeo.Point3D(0,   self.width / 2., self.height_begin - self.flangeontop_height - self.flangeontop_bevel_heigth)
                    flance_top_left_pol += AllplanGeo.Point3D(0, 0, self.height_begin - self.flangeontop_height - self.flangeontop_bevel_heigth)

                    #create the flange-left_path
                    flance_top_left_path =  AllplanGeo.Polyline3D()
                    flance_top_left_path += AllplanGeo.Point3D(0, 0, self.height_begin)
                    z_diff =  (self.height_end - self.height_begin) * self.flangeontop_start / self.length 
                    flance_top_left_path += AllplanGeo.Point3D(self.flangeontop_start, 0, self.height_begin + z_diff)

                    #create the left subtraction-polyhedron
                    err, polyhedron_flange_top_subrtaction_left = AllplanGeo.CreatePolyhedron(flance_top_left_pol, flance_top_left_path)

            if self.flangeontop_end != 0. :
                    #2 x subtraction flanges on top: 3D-Polygon and path
                    #flange-right
                    flance_top_right_pol  = AllplanGeo.Polygon3D()
                    flance_top_right_pol += AllplanGeo.Point3D(self.length, 0, self.height_end - self.flangeontop_height - self.flangeontop_bevel_heigth)
                    flance_top_right_pol += AllplanGeo.Point3D(self.length, - self.width / 2., self.height_end - self.flangeontop_height - self.flangeontop_bevel_heigth)
                    flance_top_right_pol += AllplanGeo.Point3D(self.length, - self.flangeontop_width/2., self.height_end - self.flangeontop_height)
                    flance_top_right_pol += AllplanGeo.Point3D(self.length, - self.flangeontop_width/2., self.height_end )
                    flance_top_right_pol += AllplanGeo.Point3D(self.length,   self.flangeontop_width/2., self.height_end )
                    flance_top_right_pol += AllplanGeo.Point3D(self.length,   self.flangeontop_width/2., self.height_end - self.flangeontop_height )
                    flance_top_right_pol += AllplanGeo.Point3D(self.length,   self.width / 2., self.height_end - self.flangeontop_height - self.flangeontop_bevel_heigth)
                    flance_top_right_pol += AllplanGeo.Point3D(self.length, 0, self.height_end - self.flangeontop_height - self.flangeontop_bevel_heigth)

                     #create the flange-left_path
                    flance_top_right_path =  AllplanGeo.Polyline3D()
                    flance_top_right_path += AllplanGeo.Point3D(self.length,
                                                               0,
                                                               self.height_end)
                    z_diff =  (self.height_end - self.height_begin) * self.flangeontop_end / self.length 
                   # print("z_diff:",z_diff)
                    flance_top_right_path += AllplanGeo.Point3D(self.length - self.flangeontop_end,
                                                               0,
                                                               self.height_end - z_diff)
                    #create the left subtraction-polyhedron
                    err, polyhedron_flange_top_subrtaction_right = AllplanGeo.CreatePolyhedron(flance_top_right_pol, flance_top_right_path)


        #flange on bottom?
        if self.flangeonbottom:
        #complete flage on bottom: 2 x 3D-Polygons
        #flange-left-polygon
            flance_bottom_left_pol  = AllplanGeo.Polygon3D()
            flance_bottom_left_pol += AllplanGeo.Point3D(0, 0, 0)
            flance_bottom_left_pol += AllplanGeo.Point3D(0, - self.flangeonbottom_width / 2., 0)
            flance_bottom_left_pol += AllplanGeo.Point3D(0, - self.flangeonbottom_width / 2., self.flangeonbottom_height)
            flance_bottom_left_pol += AllplanGeo.Point3D(0, - self.width / 2., self.flangeonbottom_height + self.flangeonbottom_bevel_heigth)
            flance_bottom_left_pol += AllplanGeo.Point3D(0,   self.width / 2., self.flangeonbottom_height + self.flangeonbottom_bevel_heigth)
            flance_bottom_left_pol += AllplanGeo.Point3D(0,   self.flangeonbottom_width / 2.,self.flangeonbottom_height)
            flance_bottom_left_pol += AllplanGeo.Point3D(0,   self.flangeonbottom_width / 2., 0)
            flance_bottom_left_pol += AllplanGeo.Point3D(0, 0, 0)

        #flange-right-polygon
            flance_bottom_right_pol  = AllplanGeo.Polygon3D()
            flance_bottom_right_pol += AllplanGeo.Point3D(self.length, 0, 0)
            flance_bottom_right_pol += AllplanGeo.Point3D(self.length, - self.flangeonbottom_width / 2., 0)
            flance_bottom_right_pol += AllplanGeo.Point3D(self.length, - self.flangeonbottom_width / 2., self.flangeonbottom_height)
            flance_bottom_right_pol += AllplanGeo.Point3D(self.length, - self.width / 2., self.flangeonbottom_height + self.flangeonbottom_bevel_heigth)
            flance_bottom_right_pol += AllplanGeo.Point3D(self.length,   self.width / 2., self.flangeonbottom_height + self.flangeonbottom_bevel_heigth)
            flance_bottom_right_pol += AllplanGeo.Point3D(self.length,   self.flangeonbottom_width / 2., self.flangeonbottom_height)
            flance_bottom_right_pol += AllplanGeo.Point3D(self.length,   self.flangeonbottom_width / 2., 0)
            flance_bottom_right_pol += AllplanGeo.Point3D(self.length, 0, 0)

            #create the polyhedron
            err, polyhedron_flange_bottom_complete = AllplanGeo.CreatePolyhedron(flance_bottom_left_pol, flance_bottom_right_pol)

            if self.flangeonbottom_start != 0. :
                    #2 x subtraction flanges on top: 3D-Polygon and path
                    #flange-left-polygon
                    flance_bottom_left_pol  = AllplanGeo.Polygon3D()
                    flance_bottom_left_pol += AllplanGeo.Point3D(0, 0, 0)
                    flance_bottom_left_pol += AllplanGeo.Point3D(0, - self.flangeonbottom_width / 2., 0)
                    flance_bottom_left_pol += AllplanGeo.Point3D(0, - self.flangeonbottom_width / 2., self.flangeonbottom_height)
                    flance_bottom_left_pol += AllplanGeo.Point3D(0, - self.width / 2., self.flangeonbottom_height + self.flangeonbottom_bevel_heigth)
                    flance_bottom_left_pol += AllplanGeo.Point3D(0,   self.width / 2., self.flangeonbottom_height + self.flangeonbottom_bevel_heigth)
                    flance_bottom_left_pol += AllplanGeo.Point3D(0,   self.flangeonbottom_width / 2.,self.flangeonbottom_height)
                    flance_bottom_left_pol += AllplanGeo.Point3D(0,   self.flangeonbottom_width / 2., 0)
                    flance_bottom_left_pol += AllplanGeo.Point3D(0, 0, 0)

                     #create the flange-left_path
                    flance_bottom_left_path  =  AllplanGeo.Polyline3D()
                    flance_bottom_left_path += AllplanGeo.Point3D(0, 0, 0)
                    flance_bottom_left_path += AllplanGeo.Point3D(self.flangeonbottom_start, 0, 0)

                    #create the left subtraction-polyhedron
                    err, polyhedron_flange_bottom_subrtaction_left = AllplanGeo.CreatePolyhedron(flance_bottom_left_pol, flance_bottom_left_path)

            if self.flangeonbottom_end != 0. :
                    #2 x subtraction flanges on top: 3D-Polygon and path
                    #flange-right
                    flance_bottom_right_pol  = AllplanGeo.Polygon3D()
                    flance_bottom_right_pol += AllplanGeo.Point3D(self.length, 0, 0)
                    flance_bottom_right_pol += AllplanGeo.Point3D(self.length, - self.flangeonbottom_width / 2., 0)
                    flance_bottom_right_pol += AllplanGeo.Point3D(self.length, - self.flangeonbottom_width / 2., self.flangeonbottom_height)
                    flance_bottom_right_pol += AllplanGeo.Point3D(self.length, - self.width / 2., self.flangeonbottom_height + self.flangeonbottom_bevel_heigth)
                    flance_bottom_right_pol += AllplanGeo.Point3D(self.length,   self.width / 2., self.flangeonbottom_height + self.flangeonbottom_bevel_heigth)
                    flance_bottom_right_pol += AllplanGeo.Point3D(self.length,   self.flangeonbottom_width / 2.,self.flangeonbottom_height)
                    flance_bottom_right_pol += AllplanGeo.Point3D(self.length,   self.flangeonbottom_width / 2., 0)
                    flance_bottom_right_pol += AllplanGeo.Point3D(self.length, 0, 0)

                     #create the flange-left_path
                    flance_bottom_right_path =  AllplanGeo.Polyline3D()
                    flance_bottom_right_path += AllplanGeo.Point3D(self.length ,0 ,0)
                    flance_bottom_right_path += AllplanGeo.Point3D(self.length - self.flangeonbottom_end, 0, 0)

                    #create the left subtraction-polyhedron
                    err, polyhedron_flange_bottom_subrtaction_right = AllplanGeo.CreatePolyhedron(flance_bottom_right_pol, flance_bottom_right_path)

        #fillet on start?
        if self.filletstart:
        #complete fillet on start: 2 x 3D-Polygons
        #fillet-buttom-polygon
            fillet_bottom_left_pol  = AllplanGeo.Polygon3D()
            fillet_bottom_left_pol += AllplanGeo.Point3D(0, 0, 0)
            fillet_bottom_left_pol += AllplanGeo.Point3D(0, - self.filletstart_width / 2., 0)
            fillet_bottom_left_pol += AllplanGeo.Point3D(self.filletstart_length , - self.filletstart_width / 2., 0)
            fillet_bottom_left_pol += AllplanGeo.Point3D(self.filletstart_length + self.filletstart_bevel_length, - self.width / 2., 0)
            fillet_bottom_left_pol += AllplanGeo.Point3D(self.filletstart_length + self.filletstart_bevel_length,   self.width / 2., 0)
            fillet_bottom_left_pol += AllplanGeo.Point3D(self.filletstart_length ,   self.filletstart_width / 2., 0)
            fillet_bottom_left_pol += AllplanGeo.Point3D(0,   self.filletstart_width / 2., 0)
            fillet_bottom_left_pol += AllplanGeo.Point3D(0, 0, 0)

            z_diff1 =  (self.height_end - self.height_begin) * self.filletstart_length / self.length 
            z_diff2 =  (self.height_end - self.height_begin) * (self.filletstart_length + self.filletstart_bevel_length)  / self.length 

        #fillet-top-polygon
            fillet_top_left_pol  = AllplanGeo.Polygon3D()
            fillet_top_left_pol += AllplanGeo.Point3D(0, 0, self.height_begin)
            fillet_top_left_pol += AllplanGeo.Point3D(0, - self.filletstart_width / 2., self.height_begin)
            fillet_top_left_pol += AllplanGeo.Point3D(self.filletstart_length , - self.filletstart_width / 2., self.height_begin + z_diff1)
            fillet_top_left_pol += AllplanGeo.Point3D(self.filletstart_length + self.filletstart_bevel_length, - self.width / 2., self.height_begin + z_diff2)
            fillet_top_left_pol += AllplanGeo.Point3D(self.filletstart_length + self.filletstart_bevel_length,   self.width / 2., self.height_begin + z_diff2)
            fillet_top_left_pol += AllplanGeo.Point3D(self.filletstart_length ,   self.filletstart_width / 2.,self.height_begin + z_diff1)
            fillet_top_left_pol += AllplanGeo.Point3D(0,   self.filletstart_width / 2., self.height_begin)
            fillet_top_left_pol += AllplanGeo.Point3D(0, 0, self.height_begin)

            #create the polyhedron
            err, polyhedron_fillet_left = AllplanGeo.CreatePolyhedron(fillet_bottom_left_pol, fillet_top_left_pol)

        #fillet on end?
        if self.filletend:
        #complete fillet on end: 2 x 3D-Polygons
        #fillet-buttom-polygon
            fillet_bottom_right_pol  = AllplanGeo.Polygon3D()
            fillet_bottom_right_pol += AllplanGeo.Point3D(self.length, 0, 0)
            fillet_bottom_right_pol += AllplanGeo.Point3D(self.length, - self.filletend_width / 2., 0)
            fillet_bottom_right_pol += AllplanGeo.Point3D(self.length - self.filletend_length , - self.filletend_width / 2., 0)
            fillet_bottom_right_pol += AllplanGeo.Point3D(self.length - self.filletend_length - self.filletend_bevel_length, - self.width / 2., 0)
            fillet_bottom_right_pol += AllplanGeo.Point3D(self.length - self.filletend_length - self.filletend_bevel_length,   self.width / 2., 0)
            fillet_bottom_right_pol += AllplanGeo.Point3D(self.length  -self.filletend_length ,   self.filletend_width / 2., 0)
            fillet_bottom_right_pol += AllplanGeo.Point3D(self.length,   self.filletend_width / 2., 0)
            fillet_bottom_right_pol += AllplanGeo.Point3D(self.length, 0, 0)


            z_diff1 =  (self.height_end - self.height_begin) * self.filletend_length / self.length 
            z_diff2 =  (self.height_end - self.height_begin) * (self.filletend_length + self.filletend_bevel_length)  / self.length 

        #fillet-top-polygon
            fillet_top_right_pol  = AllplanGeo.Polygon3D()
            fillet_top_right_pol += AllplanGeo.Point3D(self.length, 0, self.height_end)
            fillet_top_right_pol += AllplanGeo.Point3D(self.length,- self.filletend_width / 2., self.height_end)
            fillet_top_right_pol += AllplanGeo.Point3D(self.length - self.filletend_length , - self.filletend_width / 2., self.height_end - z_diff1)
            fillet_top_right_pol += AllplanGeo.Point3D(self.length - self.filletend_length - self.filletend_bevel_length, - self.width / 2., self.height_end - z_diff2)
            fillet_top_right_pol += AllplanGeo.Point3D(self.length - self.filletend_length - self.filletend_bevel_length,   self.width / 2., self.height_end - z_diff2)
            fillet_top_right_pol += AllplanGeo.Point3D(self.length - self.filletend_length ,   self.filletend_width / 2.,self.height_end - z_diff1)
            fillet_top_right_pol += AllplanGeo.Point3D(self.length,  self.filletend_width / 2., self.height_end)
            fillet_top_right_pol += AllplanGeo.Point3D(self.length, 0, self.height_end)

            #create the polyhedron
            err, polyhedron_fillet_right = AllplanGeo.CreatePolyhedron(fillet_bottom_right_pol, fillet_top_right_pol)


        #set the properties
        com_prop = Select_Basics.create_com_prop(self)

        #move the polyhedron-parts in the correct position and create the final polyhedron
        err, polyhedron = AllplanGeo.CreatePolyhedron(traverse1, traverse2)

        #flange_top?
        if self.flangeontop:
            if self.flangeontop_start != 0. :
                err, polyhedron_flange_top_complete = AllplanGeo.MakeSubtraction(polyhedron_flange_top_complete, polyhedron_flange_top_subrtaction_left)

            if self.flangeontop_end != 0. :
                err, polyhedron_flange_top_complete = AllplanGeo.MakeSubtraction(polyhedron_flange_top_complete, polyhedron_flange_top_subrtaction_right)

            polyhedron_flange_top_complete = AllplanGeo.Move( polyhedron_flange_top_complete, AllplanGeo.Vector3D(self.ref_pnt_x , self.ref_pnt_y , self.ref_pnt_z ) )
            err, polyhedron = AllplanGeo.MakeUnion(polyhedron, polyhedron_flange_top_complete)

        #flange_bottom?
        if self.flangeonbottom:
            if self.flangeonbottom_start != 0. :
                err, polyhedron_flange_bottom_complete = AllplanGeo.MakeSubtraction(polyhedron_flange_bottom_complete, polyhedron_flange_bottom_subrtaction_left)

            if self.flangeonbottom_end != 0. :
                err, polyhedron_flange_bottom_complete = AllplanGeo.MakeSubtraction(polyhedron_flange_bottom_complete, polyhedron_flange_bottom_subrtaction_right)

            polyhedron_flange_bottom_complete = AllplanGeo.Move( polyhedron_flange_bottom_complete, AllplanGeo.Vector3D(self.ref_pnt_x , self.ref_pnt_y , self.ref_pnt_z ) )
            err, polyhedron = AllplanGeo.MakeUnion(polyhedron, polyhedron_flange_bottom_complete)


        #fillet_start?
        if self.filletstart:
            polyhedron_fillet_left = AllplanGeo.Move( polyhedron_fillet_left, AllplanGeo.Vector3D(self.ref_pnt_x , self.ref_pnt_y , self.ref_pnt_z ) )
            err, polyhedron = AllplanGeo.MakeUnion(polyhedron, polyhedron_fillet_left)
  

        #fillet_end?
        if self.filletend:
            polyhedron_fillet_right = AllplanGeo.Move( polyhedron_fillet_right, AllplanGeo.Vector3D(self.ref_pnt_x , self.ref_pnt_y , self.ref_pnt_z ) )
            err, polyhedron = AllplanGeo.MakeUnion(polyhedron, polyhedron_fillet_right)
  


       #move the polyhedron-parts in the correct position and create the final polyhedron
        if self.withsupportstart:
            polyhedronsupportstart = AllplanGeo.Polyhedron3D.CreateCuboid(point1s, point2s)
            polyhedronsupportstart = AllplanGeo.Move( polyhedronsupportstart, AllplanGeo.Vector3D(0, - self.filletstart_width / 2., 0) )

#---------- Make subtraction of polyhedrons
            err, polyhedron = AllplanGeo.MakeSubtraction(polyhedron, polyhedronsupportstart)

        if self.withsupportend:
            polyhedronsupportend = AllplanGeo.Polyhedron3D.CreateCuboid(point1e, point2e)
            polyhedronsupportend = AllplanGeo.Move( polyhedronsupportend, AllplanGeo.Vector3D( self.length - self. support_end_length, - self.filletend_width / 2., 0) )


#---------- Make subtraction of polyhedrons
            err, polyhedron = AllplanGeo.MakeSubtraction(polyhedron, polyhedronsupportend)

        self.m_model_ele_list.append(AllplanBasisElements.ModelElement3D(com_prop, polyhedron))

        return True

    
    def create_geometry_saddle_roof(self):
        """
        Create the element geometries

        Args:
            build_ele:  the building element.
        """

        if self.saddle_roof_sym == 1: #sym
            self.length_left = self.length_right = self.length / 2.
            self.height_end = self.height_begin

            if self.withsupportstart == True:
                self.withsupportend = True
                self.support_end_length     = self.support_start_length
                self.support_end_height     = self.support_start_height

            if self.filletstart == True:
                self.filletend = True
                self.filletend_width        = self.filletstart_width
                self.filletend_length       = self.filletstart_length
                self.filletend_bevel_length = self.filletstart_bevel_length

            if self.flangeontop == True:
                self.flangeontop_end        = self.flangeontop_start

            if self.flangeonbottom == True:
                self.flangeonbottom_end     = self.flangeonbottom_start



        else:
            self.length = self.length_left + self.length_right 


        #create the geometry - beam in global-point [0,0,0]
        #Front-Polygon
        traverse1  = AllplanGeo.Polygon3D()
        traverse1 += AllplanGeo.Point3D(0, 0, 0)
        traverse1 += AllplanGeo.Point3D(0, self.width, 0)
        traverse1 += AllplanGeo.Point3D(0, self.width, self.height_begin)
        traverse1 += AllplanGeo.Point3D(0, 0, self.height_begin)
        traverse1 += AllplanGeo.Point3D(0, 0, 0)

        if not GeometryValidate.is_valid(traverse1):
            return False

        #Middle-Polygon
        traverse3  = AllplanGeo.Polygon3D()
        traverse3 += AllplanGeo.Point3D(self.length_left, 0, 0)
        traverse3 += AllplanGeo.Point3D(self.length_left, self.width, 0)
        traverse3 += AllplanGeo.Point3D(self.length_left, self.width, self.height_middle)
        traverse3 += AllplanGeo.Point3D(self.length_left, 0, self.height_middle)
        traverse3 += AllplanGeo.Point3D(self.length_left, 0, 0)

        if not GeometryValidate.is_valid(traverse3):
            return False

        #End-Polygon
        traverse2  = AllplanGeo.Polygon3D()
        traverse2 += AllplanGeo.Point3D(self.length, 0, 0)
        traverse2 += AllplanGeo.Point3D(self.length, self.width, 0)
        traverse2 += AllplanGeo.Point3D(self.length, self.width, self.height_end)
        traverse2 += AllplanGeo.Point3D(self.length, 0, self.height_end)
        traverse2 += AllplanGeo.Point3D(self.length, 0, 0)

        if not GeometryValidate.is_valid(traverse2):
            return False


        #support ?
        if self.withsupportstart:
            #support-start
            point1s = AllplanGeo.Point3D(0, 0, 0) 
            point2s = AllplanGeo.Point3D(self.support_start_length, self.width + self.filletstart_width , self.support_start_height)

        if self.withsupportend:
            #support-end
            point1e = AllplanGeo.Point3D(0, 0, 0) 
            point2e = AllplanGeo.Point3D(self.support_end_length, self.width + self.filletend_width, self.support_end_height)

        #flange on top?
        if self.flangeontop:
        #complete flage on top: 2 x 3D-Polygons
        #flange-left-polygon
            flance_top_left_pol  = AllplanGeo.Polygon3D()
            flance_top_left_pol += AllplanGeo.Point3D(0, 0, self.height_begin - self.flangeontop_height - self.flangeontop_bevel_heigth)
            flance_top_left_pol += AllplanGeo.Point3D(0, - self.width / 2., self.height_begin - self.flangeontop_height - self.flangeontop_bevel_heigth)
            flance_top_left_pol += AllplanGeo.Point3D(0, - self.flangeontop_width/2., self.height_begin - self.flangeontop_height)
            flance_top_left_pol += AllplanGeo.Point3D(0, - self.flangeontop_width/2., self.height_begin )
            flance_top_left_pol += AllplanGeo.Point3D(0,   self.flangeontop_width/2., self.height_begin )
            flance_top_left_pol += AllplanGeo.Point3D(0,   self.flangeontop_width/2., self.height_begin - self.flangeontop_height )
            flance_top_left_pol += AllplanGeo.Point3D(0,   self.width / 2., self.height_begin - self.flangeontop_height - self.flangeontop_bevel_heigth)
            flance_top_left_pol += AllplanGeo.Point3D(0, 0, self.height_begin - self.flangeontop_height - self.flangeontop_bevel_heigth)

        #flange-middle-polygon
            flance_top_middle_pol  = AllplanGeo.Polygon3D()
            flance_top_middle_pol += AllplanGeo.Point3D(self.length_left, 0, self.height_middle - self.flangeontop_height - self.flangeontop_bevel_heigth)
            flance_top_middle_pol += AllplanGeo.Point3D(self.length_left, - self.width / 2., self.height_middle - self.flangeontop_height - self.flangeontop_bevel_heigth)
            flance_top_middle_pol += AllplanGeo.Point3D(self.length_left, - self.flangeontop_width/2., self.height_middle - self.flangeontop_height)
            flance_top_middle_pol += AllplanGeo.Point3D(self.length_left, - self.flangeontop_width/2., self.height_middle )
            flance_top_middle_pol += AllplanGeo.Point3D(self.length_left,   self.flangeontop_width/2., self.height_middle )
            flance_top_middle_pol += AllplanGeo.Point3D(self.length_left,   self.flangeontop_width/2., self.height_middle - self.flangeontop_height )
            flance_top_middle_pol += AllplanGeo.Point3D(self.length_left,   self.width / 2., self.height_middle - self.flangeontop_height - self.flangeontop_bevel_heigth)
            flance_top_middle_pol += AllplanGeo.Point3D(self.length_left, 0, self.height_middle - self.flangeontop_height - self.flangeontop_bevel_heigth)

        #flange-right-polygon
            flance_top_right_pol  = AllplanGeo.Polygon3D()
            flance_top_right_pol += AllplanGeo.Point3D(self.length, 0, self.height_end - self.flangeontop_height - self.flangeontop_bevel_heigth)
            flance_top_right_pol += AllplanGeo.Point3D(self.length, - self.width / 2., self.height_end - self.flangeontop_height - self.flangeontop_bevel_heigth)
            flance_top_right_pol += AllplanGeo.Point3D(self.length, - self.flangeontop_width/2., self.height_end - self.flangeontop_height)
            flance_top_right_pol += AllplanGeo.Point3D(self.length, - self.flangeontop_width/2., self.height_end )
            flance_top_right_pol += AllplanGeo.Point3D(self.length,   self.flangeontop_width/2., self.height_end )
            flance_top_right_pol += AllplanGeo.Point3D(self.length,   self.flangeontop_width/2., self.height_end - self.flangeontop_height )
            flance_top_right_pol += AllplanGeo.Point3D(self.length,   self.width / 2., self.height_end - self.flangeontop_height - self.flangeontop_bevel_heigth)
            flance_top_right_pol += AllplanGeo.Point3D(self.length, 0, self.height_end - self.flangeontop_height - self.flangeontop_bevel_heigth)

            #create the polyhedron
            err, polyhedron_flange_top_completel = AllplanGeo.CreatePolyhedron(flance_top_left_pol, flance_top_middle_pol)
            err, polyhedron_flange_top_completer = AllplanGeo.CreatePolyhedron(flance_top_middle_pol, flance_top_right_pol)
            err, polyhedron_flange_top_complete = AllplanGeo.MakeUnion(polyhedron_flange_top_completel, polyhedron_flange_top_completer)


            if self.flangeontop_start != 0. :
                    #2 x subtraction flanges on top: 3D-Polygon and path
                    #flange-left-polygon
                    flance_top_left_pol  = AllplanGeo.Polygon3D()
                    flance_top_left_pol += AllplanGeo.Point3D(0, 0, self.height_begin - self.flangeontop_height - self.flangeontop_bevel_heigth)
                    flance_top_left_pol += AllplanGeo.Point3D(0, - self.width / 2., self.height_begin - self.flangeontop_height - self.flangeontop_bevel_heigth)
                    flance_top_left_pol += AllplanGeo.Point3D(0, - self.flangeontop_width/2., self.height_begin - self.flangeontop_height)
                    flance_top_left_pol += AllplanGeo.Point3D(0, - self.flangeontop_width/2., self.height_begin )
                    flance_top_left_pol += AllplanGeo.Point3D(0,   self.flangeontop_width/2., self.height_begin )
                    flance_top_left_pol += AllplanGeo.Point3D(0,   self.flangeontop_width/2., self.height_begin - self.flangeontop_height )
                    flance_top_left_pol += AllplanGeo.Point3D(0,   self.width / 2., self.height_begin - self.flangeontop_height - self.flangeontop_bevel_heigth)
                    flance_top_left_pol += AllplanGeo.Point3D(0, 0, self.height_begin - self.flangeontop_height - self.flangeontop_bevel_heigth)

                     #create the flange-left_path
                    flance_top_left_path =  AllplanGeo.Polyline3D()
                    flance_top_left_path += AllplanGeo.Point3D(0, 0, self.height_begin)
                    z_diff =  (self.height_middle - self.height_begin) * self.flangeontop_start / self.length_left 
                    flance_top_left_path += AllplanGeo.Point3D(self.flangeontop_start, 0, self.height_begin + z_diff)

                    #create the left subtraction-polyhedron
                    err, polyhedron_flange_top_subrtaction_left = AllplanGeo.CreatePolyhedron(flance_top_left_pol, flance_top_left_path)

            if self.flangeontop_end != 0. :
                    #2 x subtraction flanges on top: 3D-Polygon and path
                    #flange-right
                    flance_top_right_pol  = AllplanGeo.Polygon3D()
                    flance_top_right_pol += AllplanGeo.Point3D(self.length, 0, self.height_end - self.flangeontop_height - self.flangeontop_bevel_heigth)
                    flance_top_right_pol += AllplanGeo.Point3D(self.length, - self.width / 2., self.height_end - self.flangeontop_height - self.flangeontop_bevel_heigth)
                    flance_top_right_pol += AllplanGeo.Point3D(self.length, - self.flangeontop_width/2., self.height_end - self.flangeontop_height)
                    flance_top_right_pol += AllplanGeo.Point3D(self.length, - self.flangeontop_width/2., self.height_end )
                    flance_top_right_pol += AllplanGeo.Point3D(self.length,   self.flangeontop_width/2., self.height_end )
                    flance_top_right_pol += AllplanGeo.Point3D(self.length,   self.flangeontop_width/2., self.height_end - self.flangeontop_height )
                    flance_top_right_pol += AllplanGeo.Point3D(self.length,   self.width / 2., self.height_end - self.flangeontop_height - self.flangeontop_bevel_heigth)
                    flance_top_right_pol += AllplanGeo.Point3D(self.length, 0, self.height_end - self.flangeontop_height - self.flangeontop_bevel_heigth)

                     #create the flange-left_path
                    flance_top_right_path =  AllplanGeo.Polyline3D()
                    flance_top_right_path += AllplanGeo.Point3D(self.length, 0, self.height_end)
                    z_diff =  (self.height_end - self.height_middle) * self.flangeontop_end / self.length_right 
                    flance_top_right_path += AllplanGeo.Point3D(self.length - self.flangeontop_end, 0, self.height_end - z_diff)

                    #create the left subtraction-polyhedron
                    err, polyhedron_flange_top_subrtaction_right = AllplanGeo.CreatePolyhedron(flance_top_right_pol, flance_top_right_path)


        #flange on bottom?
        if self.flangeonbottom:
        #complete flage on bottom: 2 x 3D-Polygons
        #flange-left-polygon
            flance_bottom_left_pol  = AllplanGeo.Polygon3D()
            flance_bottom_left_pol += AllplanGeo.Point3D(0, 0, 0)
            flance_bottom_left_pol += AllplanGeo.Point3D(0, - self.flangeonbottom_width / 2., 0)
            flance_bottom_left_pol += AllplanGeo.Point3D(0, - self.flangeonbottom_width / 2., self.flangeonbottom_height)
            flance_bottom_left_pol += AllplanGeo.Point3D(0, - self.width / 2., self.flangeonbottom_height + self.flangeonbottom_bevel_heigth)
            flance_bottom_left_pol += AllplanGeo.Point3D(0,   self.width / 2., self.flangeonbottom_height + self.flangeonbottom_bevel_heigth)
            flance_bottom_left_pol += AllplanGeo.Point3D(0,   self.flangeonbottom_width / 2.,self.flangeonbottom_height)
            flance_bottom_left_pol += AllplanGeo.Point3D(0,   self.flangeonbottom_width / 2., 0)
            flance_bottom_left_pol += AllplanGeo.Point3D(0, 0, 0)

        #flange-right-polygon
            flance_bottom_right_pol  = AllplanGeo.Polygon3D()
            flance_bottom_right_pol += AllplanGeo.Point3D(self.length, 0, 0)
            flance_bottom_right_pol += AllplanGeo.Point3D(self.length, - self.flangeonbottom_width / 2., 0)
            flance_bottom_right_pol += AllplanGeo.Point3D(self.length, - self.flangeonbottom_width / 2., self.flangeonbottom_height)
            flance_bottom_right_pol += AllplanGeo.Point3D(self.length, - self.width / 2., self.flangeonbottom_height + self.flangeonbottom_bevel_heigth)
            flance_bottom_right_pol += AllplanGeo.Point3D(self.length,   self.width / 2., self.flangeonbottom_height + self.flangeonbottom_bevel_heigth)
            flance_bottom_right_pol += AllplanGeo.Point3D(self.length,   self.flangeonbottom_width / 2., self.flangeonbottom_height)
            flance_bottom_right_pol += AllplanGeo.Point3D(self.length,   self.flangeonbottom_width / 2., 0)
            flance_bottom_right_pol += AllplanGeo.Point3D(self.length, 0, 0)

            #create the polyhedron
            err, polyhedron_flange_bottom_complete = AllplanGeo.CreatePolyhedron(flance_bottom_left_pol, flance_bottom_right_pol)

            if self.flangeonbottom_start != 0. :
                    #2 x subtraction flanges on top: 3D-Polygon and path
                    #flange-left-polygon
                    flance_bottom_left_pol  = AllplanGeo.Polygon3D()
                    flance_bottom_left_pol += AllplanGeo.Point3D(0, 0, 0)
                    flance_bottom_left_pol += AllplanGeo.Point3D(0, - self.flangeonbottom_width / 2., 0)
                    flance_bottom_left_pol += AllplanGeo.Point3D(0, - self.flangeonbottom_width / 2., self.flangeonbottom_height)
                    flance_bottom_left_pol += AllplanGeo.Point3D(0, - self.width / 2., self.flangeonbottom_height + self.flangeonbottom_bevel_heigth)
                    flance_bottom_left_pol += AllplanGeo.Point3D(0,   self.width / 2., self.flangeonbottom_height + self.flangeonbottom_bevel_heigth)
                    flance_bottom_left_pol += AllplanGeo.Point3D(0,   self.flangeonbottom_width / 2.,self.flangeonbottom_height)
                    flance_bottom_left_pol += AllplanGeo.Point3D(0,   self.flangeonbottom_width / 2., 0)
                    flance_bottom_left_pol += AllplanGeo.Point3D(0, 0, 0)

                     #create the flange-left_path
                    flance_bottom_left_path  =  AllplanGeo.Polyline3D()
                    flance_bottom_left_path += AllplanGeo.Point3D(0, 0, 0)
                    flance_bottom_left_path += AllplanGeo.Point3D(self.flangeonbottom_start, 0, 0)

                    #create the left subtraction-polyhedron
                    err, polyhedron_flange_bottom_subrtaction_left = AllplanGeo.CreatePolyhedron(flance_bottom_left_pol, flance_bottom_left_path)

            if self.flangeonbottom_end != 0. :
                    #2 x subtraction flanges on top: 3D-Polygon and path
                    #flange-right
                    flance_bottom_right_pol  = AllplanGeo.Polygon3D()
                    flance_bottom_right_pol += AllplanGeo.Point3D(self.length, 0, 0)
                    flance_bottom_right_pol += AllplanGeo.Point3D(self.length, - self.flangeonbottom_width / 2., 0)
                    flance_bottom_right_pol += AllplanGeo.Point3D(self.length, - self.flangeonbottom_width / 2., self.flangeonbottom_height)
                    flance_bottom_right_pol += AllplanGeo.Point3D(self.length, - self.width / 2., self.flangeonbottom_height + self.flangeonbottom_bevel_heigth)
                    flance_bottom_right_pol += AllplanGeo.Point3D(self.length,   self.width / 2., self.flangeonbottom_height + self.flangeonbottom_bevel_heigth)
                    flance_bottom_right_pol += AllplanGeo.Point3D(self.length,   self.flangeonbottom_width / 2.,self.flangeonbottom_height)
                    flance_bottom_right_pol += AllplanGeo.Point3D(self.length,   self.flangeonbottom_width / 2., 0)
                    flance_bottom_right_pol += AllplanGeo.Point3D(self.length, 0, 0)

                     #create the flange-left_path
                    flance_bottom_right_path =  AllplanGeo.Polyline3D()
                    flance_bottom_right_path += AllplanGeo.Point3D(self.length ,0 ,0)
                    flance_bottom_right_path += AllplanGeo.Point3D(self.length - self.flangeonbottom_end, 0, 0)

                    #create the left subtraction-polyhedron
                    err, polyhedron_flange_bottom_subrtaction_right = AllplanGeo.CreatePolyhedron(flance_bottom_right_pol, flance_bottom_right_path)

        #fillet on start?
        if self.filletstart:
        #complete fillet on start: 2 x 3D-Polygons
        #fillet-buttom-polygon
            fillet_bottom_left_pol  = AllplanGeo.Polygon3D()
            fillet_bottom_left_pol += AllplanGeo.Point3D(0, 0, 0)
            fillet_bottom_left_pol += AllplanGeo.Point3D(0, - self.filletstart_width / 2., 0)
            fillet_bottom_left_pol += AllplanGeo.Point3D(self.filletstart_length , - self.filletstart_width / 2., 0)
            fillet_bottom_left_pol += AllplanGeo.Point3D(self.filletstart_length + self.filletstart_bevel_length, - self.width / 2., 0)
            fillet_bottom_left_pol += AllplanGeo.Point3D(self.filletstart_length + self.filletstart_bevel_length,   self.width / 2., 0)
            fillet_bottom_left_pol += AllplanGeo.Point3D(self.filletstart_length ,   self.filletstart_width / 2., 0)
            fillet_bottom_left_pol += AllplanGeo.Point3D(0,   self.filletstart_width / 2., 0)
            fillet_bottom_left_pol += AllplanGeo.Point3D(0, 0, 0)


            z_diff1 =  (self.height_middle - self.height_begin) * self.filletstart_length / self.length_left 
            z_diff2 =  (self.height_middle - self.height_begin) * (self.filletstart_length + self.filletstart_bevel_length)  / self.length_left 

        #fillet-top-polygon
            fillet_top_left_pol  = AllplanGeo.Polygon3D()
            fillet_top_left_pol += AllplanGeo.Point3D(0, 0, self.height_begin)
            fillet_top_left_pol += AllplanGeo.Point3D(0, - self.filletstart_width / 2., self.height_begin)
            fillet_top_left_pol += AllplanGeo.Point3D(self.filletstart_length , - self.filletstart_width / 2., self.height_begin + z_diff1)
            fillet_top_left_pol += AllplanGeo.Point3D(self.filletstart_length + self.filletstart_bevel_length, - self.width / 2., self.height_begin + z_diff2)
            fillet_top_left_pol += AllplanGeo.Point3D(self.filletstart_length + self.filletstart_bevel_length,   self.width / 2., self.height_begin + z_diff2)
            fillet_top_left_pol += AllplanGeo.Point3D(self.filletstart_length ,   self.filletstart_width / 2.,self.height_begin + z_diff1)
            fillet_top_left_pol += AllplanGeo.Point3D(0,   self.filletstart_width / 2., self.height_begin)
            fillet_top_left_pol += AllplanGeo.Point3D(0, 0, self.height_begin)

            #create the polyhedron
            err, polyhedron_fillet_left = AllplanGeo.CreatePolyhedron(fillet_bottom_left_pol, fillet_top_left_pol)

        #fillet on end?
        if self.filletend:
        #complete fillet on end: 2 x 3D-Polygons
        #fillet-buttom-polygon
            fillet_bottom_right_pol  = AllplanGeo.Polygon3D()
            fillet_bottom_right_pol += AllplanGeo.Point3D(self.length, 0, 0)
            fillet_bottom_right_pol += AllplanGeo.Point3D(self.length, - self.filletend_width / 2., 0)
            fillet_bottom_right_pol += AllplanGeo.Point3D(self.length - self.filletend_length , - self.filletend_width / 2., 0)
            fillet_bottom_right_pol += AllplanGeo.Point3D(self.length - self.filletend_length - self.filletend_bevel_length, - self.width / 2., 0)
            fillet_bottom_right_pol += AllplanGeo.Point3D(self.length - self.filletend_length - self.filletend_bevel_length,   self.width / 2., 0)
            fillet_bottom_right_pol += AllplanGeo.Point3D(self.length  -self.filletend_length ,   self.filletend_width / 2., 0)
            fillet_bottom_right_pol += AllplanGeo.Point3D(self.length,   self.filletend_width / 2., 0)
            fillet_bottom_right_pol += AllplanGeo.Point3D(self.length, 0, 0)


            z_diff1 =  (self.height_end - self.height_middle) * self.filletend_length / self.length_right 
            z_diff2 =  (self.height_end - self.height_middle) * (self.filletend_length + self.filletend_bevel_length)  / self.length_right 

        #fillet-top-polygon
            fillet_top_right_pol  = AllplanGeo.Polygon3D()
            fillet_top_right_pol += AllplanGeo.Point3D(self.length, 0, self.height_end)
            fillet_top_right_pol += AllplanGeo.Point3D(self.length,- self.filletend_width / 2., self.height_end)
            fillet_top_right_pol += AllplanGeo.Point3D(self.length - self.filletend_length , - self.filletend_width / 2., self.height_end - z_diff1)
            fillet_top_right_pol += AllplanGeo.Point3D(self.length - self.filletend_length - self.filletend_bevel_length, - self.width / 2., self.height_end - z_diff2)
            fillet_top_right_pol += AllplanGeo.Point3D(self.length - self.filletend_length - self.filletend_bevel_length,   self.width / 2., self.height_end - z_diff2)
            fillet_top_right_pol += AllplanGeo.Point3D(self.length - self.filletend_length ,   self.filletend_width / 2.,self.height_end - z_diff1)
            fillet_top_right_pol += AllplanGeo.Point3D(self.length,  self.filletend_width / 2., self.height_end)
            fillet_top_right_pol += AllplanGeo.Point3D(self.length, 0, self.height_end)

            #create the polyhedron
            err, polyhedron_fillet_right = AllplanGeo.CreatePolyhedron(fillet_bottom_right_pol, fillet_top_right_pol)


        #set the properties
        com_prop = Select_Basics.create_com_prop(self)
        
        #move the polyhedron-parts in the correct position and create the final polyhedron
        err, polyhedronl = AllplanGeo.CreatePolyhedron(traverse1, traverse3)
        err, polyhedronr = AllplanGeo.CreatePolyhedron(traverse2, traverse3)

        err, polyhedron = AllplanGeo.MakeUnion(polyhedronl, polyhedronr)

        #flange_top?
        if self.flangeontop:
            if self.flangeontop_start != 0. :
                err, polyhedron_flange_top_complete = AllplanGeo.MakeSubtraction(polyhedron_flange_top_complete, polyhedron_flange_top_subrtaction_left)

            if self.flangeontop_end != 0. :
                err, polyhedron_flange_top_complete = AllplanGeo.MakeSubtraction(polyhedron_flange_top_complete, polyhedron_flange_top_subrtaction_right)

            polyhedron_flange_top_complete = AllplanGeo.Move( polyhedron_flange_top_complete, AllplanGeo.Vector3D(self.ref_pnt_x , self.ref_pnt_y , self.ref_pnt_z ) )
            err, polyhedron = AllplanGeo.MakeUnion(polyhedron, polyhedron_flange_top_complete)

        #flange_bottom?
        if self.flangeonbottom:
            if self.flangeonbottom_start != 0. :
                err, polyhedron_flange_bottom_complete = AllplanGeo.MakeSubtraction(polyhedron_flange_bottom_complete, polyhedron_flange_bottom_subrtaction_left)

            if self.flangeonbottom_end != 0. :
                err, polyhedron_flange_bottom_complete = AllplanGeo.MakeSubtraction(polyhedron_flange_bottom_complete, polyhedron_flange_bottom_subrtaction_right)

            polyhedron_flange_bottom_complete = AllplanGeo.Move( polyhedron_flange_bottom_complete, AllplanGeo.Vector3D(self.ref_pnt_x , self.ref_pnt_y , self.ref_pnt_z ) )
            err, polyhedron = AllplanGeo.MakeUnion(polyhedron, polyhedron_flange_bottom_complete)


        #fillet_start?
        if self.filletstart:
            polyhedron_fillet_left = AllplanGeo.Move( polyhedron_fillet_left, AllplanGeo.Vector3D(self.ref_pnt_x , self.ref_pnt_y , self.ref_pnt_z ) )
            err, polyhedron = AllplanGeo.MakeUnion(polyhedron, polyhedron_fillet_left)
  

        #fillet_end?
        if self.filletend:
            polyhedron_fillet_right = AllplanGeo.Move( polyhedron_fillet_right, AllplanGeo.Vector3D(self.ref_pnt_x , self.ref_pnt_y , self.ref_pnt_z ) )
            err, polyhedron = AllplanGeo.MakeUnion(polyhedron, polyhedron_fillet_right)
  

       #move the polyhedron-parts in the correct position and create the final polyhedron
        if self.withsupportstart:
            polyhedronsupportstart = AllplanGeo.Polyhedron3D.CreateCuboid(point1s, point2s)
            polyhedronsupportstart = AllplanGeo.Move( polyhedronsupportstart, AllplanGeo.Vector3D(0, - self.filletstart_width / 2., 0) )

#---------- Make subtraction of polyhedrons
            err, polyhedron = AllplanGeo.MakeSubtraction(polyhedron, polyhedronsupportstart)

        if self.withsupportend:
            polyhedronsupportend = AllplanGeo.Polyhedron3D.CreateCuboid(point1e, point2e)
            polyhedronsupportend = AllplanGeo.Move( polyhedronsupportend, AllplanGeo.Vector3D( self.length - self. support_end_length, - self.filletend_width / 2., 0) )

#---------- Make subtraction of polyhedrons
            err, polyhedron = AllplanGeo.MakeSubtraction(polyhedron, polyhedronsupportend)

        self.m_model_ele_list.append(AllplanBasisElements.ModelElement3D(com_prop, polyhedron))

        return True

 
          


