"""
Script for the PI_Plates.py
"""

import NemAll_Python_Geometry as AllplanGeo
import GeometryValidate as GeometryValidate
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_Reinforcement as AllplanReinf

from HandleDirection import HandleDirection
from HandleProperties import HandleProperties
from PythonPart import View2D3D, PythonPart

from  .PP_Interpret_Basics import Select_Basics

print('Load PI_Plates.py')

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

    element = pi_plates_geo(doc)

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

    element = pi_plates_geo(doc)

    return create_element(build_ele_list, build_ele_composite, doc)



class pi_plates_geo() :
    """
    Implementation of the pi_plates class
    """

    def __init__(self, doc):
        """
        Initialisation of class pi_plates_geo

        Args:
            doc: Input document
        """
        self.m_model_ele_list = []
        self.m_handle_list    = []
        self.document = doc


    def create(self, build_ele_list, build_ele_composite) : 
        """
        Create the geometry and the reinforcement
        """

        if self.import_parameter_list(build_ele_list) == False:
            return (self.m_model_ele_list, self.m_handle_list) 
              
        if self.create_geometry() == False:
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
        self.webthicknesstop        = build_ele.WebThicknessTop.value

        self.webthicknessbottom     = build_ele.WebThicknessBottom.value
        self.webheigth              = build_ele.WebHeigth.value
        self.webaxisdist            = build_ele.WebAxisDist.value
         
        #------------------ assign the style parameter
        self.editor                 = build_ele.__Editor__.value
        self.interpreter            = build_ele.__Interpreter__.value

        #------------------ calculate the geometrie parameter
        self.abs_refpkt_x           = self.local_refpkt_x + self.offset_refpkt_x
        self.abs_refpkt_y           = self.local_refpkt_y + self.offset_refpkt_y
        self.abs_refpkt_z           = self.local_refpkt_z + self.offset_refpkt_z

        #------------------ assign the location movement: manufacture <--> cursor
        self.ref_pnt_x              = 0
        self.ref_pnt_y              = - self.width
        self.ref_pnt_z              = 0

        #------------------ assign the style parameter
        Select_Basics.import_design_values(self, build_ele_list) 

        #------------------ assign the geometric parameter
        if self.editor == True or self.interpreter == True:
            self.start_bar_pos = 1
        else:
            self.start_bar_pos = 1


    def create_geometry(self) :
        """
        Create the geometry
        """


        #------------------ calcuate the points on top
        pnt_1  = AllplanGeo.Point2D(0, 0)
        pnt_2  = pnt_1  + AllplanGeo.Point2D(self.width, 0)
        pnt_3  = pnt_2  + AllplanGeo.Point2D(0, - self.thickness)   
        pnt_4  = pnt_3  + AllplanGeo.Point2D(-(self.width - self.webaxisdist - self.webthicknesstop)/2., 0)  
        pnt_5  = pnt_4  + AllplanGeo.Point2D(-(self.webthicknesstop - self.webthicknessbottom)/2.,- self.webheigth)  
        pnt_6  = pnt_5  + AllplanGeo.Point2D(-(self.webthicknessbottom),0)
        pnt_7  = pnt_6  + AllplanGeo.Point2D(-(self.webthicknesstop - self.webthicknessbottom)/2.,  self.webheigth)
        pnt_8  = pnt_7  + AllplanGeo.Point2D(-(self.webaxisdist - self.webthicknesstop), 0)
        pnt_9  = pnt_8  + AllplanGeo.Point2D(-(self.webthicknesstop - self.webthicknessbottom)/2.,- self.webheigth)
        pnt_10 = pnt_9  + AllplanGeo.Point2D(-(self.webthicknessbottom),0) 
        pnt_11 = pnt_10 + AllplanGeo.Point2D(-(self.webthicknesstop - self.webthicknessbottom)/2.,  self.webheigth)
        pnt_12 = pnt_11 + AllplanGeo.Point2D(-(self.width - self.webaxisdist - self.webthicknesstop)/2.,0)

        #------------------ calculate the flightstair polygon
        pi_plate_pol = AllplanGeo.Polygon2D()

        pi_plate_pol += pnt_1
        pi_plate_pol += pnt_2
        pi_plate_pol += pnt_3
        pi_plate_pol += pnt_4
        pi_plate_pol += pnt_5
        pi_plate_pol += pnt_6
        pi_plate_pol += pnt_7
        pi_plate_pol += pnt_8
        pi_plate_pol += pnt_9
        pi_plate_pol += pnt_10
        pi_plate_pol += pnt_11
        pi_plate_pol += pnt_12
        pi_plate_pol += pnt_1        

        #------------------ Create the polyhedron

        path = AllplanGeo.Polyline3D()
        path += AllplanGeo.Point3D(0, 0, 0)
        path += AllplanGeo.Point3D(self.length, 0, 0)

        err, polyhedron = AllplanGeo.CreatePolyhedron(pi_plate_pol, AllplanGeo.Point2D(), path)

        if not GeometryValidate.polyhedron(err):
            return False

        #set the properties
        com_prop = Select_Basics.create_com_prop(self)

        self.m_model_ele_list = [AllplanBasisElements.ModelElement3D(com_prop, polyhedron)]

        return True




 