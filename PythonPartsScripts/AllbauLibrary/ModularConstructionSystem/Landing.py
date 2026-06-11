"""
Script for the Landing.py
"""

import NemAll_Python_Geometry as AllplanGeo
import GeometryValidate as GeometryValidate
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_Reinforcement as AllplanReinf

from HandleDirection import HandleDirection
from HandleProperties import HandleProperties

from HandleDirection import HandleDirection
from HandleProperties import HandleProperties

from  .PP_Interpret_Basics import Select_Basics

print('Load Landing.py')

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

    element = landing_geo(doc)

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

    element = landing_geo(doc)

    return create_element(build_ele_list, build_ele_composite, doc)



class landing_geo() :
    """
    Implementation of the flightstair class
    """

    def __init__(self, doc):
        """
        Initialisation of class landing_geo

        Args:
            doc: Input document
        """
        self.m_model_ele_list = []
        self.m_handle_list    = []
        self.document = doc
        self.landing_width_in       = 1200
        self.landing_width_out      = 1200
        self.landing_width_eye      = 1200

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

        if self.create_handle_body() == False:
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
        self.all_length             = build_ele.LandingLength.value
        self.all_width              = build_ele.LandingWidth.value

        #------------------ assign the geometrie parameter 
        self.landing_length_in      = build_ele.LandingLengthIn.value
        self.landing_length_out     = build_ele.LandingLengthOut.value  
        self.landing_length_eye     = build_ele.LandingLengthEye.value 
        
        #-width 
        self.landing_width_in       = build_ele.LandingWidthIn.value
        if self.all_width != build_ele.LandingWidthIn.value:
            self.landing_width_in       = build_ele.LandingWidthIn.value

        self.landing_width_out      = build_ele.LandingWidthOut.value
        if self.all_width != build_ele.LandingWidthOut.value:
            self.landing_width_out      = build_ele.LandingWidthOut.value  
              
        self.landing_width_eye      = build_ele.LandingWidthEye.value
        if self.all_width != build_ele.LandingWidthEye.value:                 
            self.landing_width_eye      = build_ele.LandingWidthEye.value

        #-length         
        self.landing_length_eye = self.all_length - self.landing_length_in - self.landing_length_out
        build_ele.LandingLengthEye.value = self.landing_length_eye

        self.landing_thickness      = build_ele.LandingThickness.value 
          
        #------------------ assign the geometrie parameter - upstand
        self.withlandingupstandeye   = build_ele.WithLandingUpstandEye.value
        self.landingupstandwidtheye  = build_ele.LandingUpstandWidthEye.value        
        self.landingupstandheighteye = build_ele.LandingUpstandHeightEye.value              
          
        #------------------ assign the geometrie parameter - support
        self.support_in_length       = build_ele.SupportLengthIn.value
        self.support_in_width        = build_ele.SupportWidthIn.value        
        self.support_in_height       = build_ele.SupportHeightIn.value
        self.support_in_offset       = build_ele.SupportOffsetIn.value
        
        self.support_out_length      = build_ele.SupportLengthOut.value
        self.support_out_width       = build_ele.SupportWidthOut.value        
        self.support_out_height      = build_ele.SupportHeightOut.value
        self.support_out_offset      = build_ele.SupportOffsetOut.value

        # use supporttype == True - point support on the left/right/rear site
        self.withpointsupportin          = build_ele.WithPointSupportIn.value        
        if self.withpointsupportin       == True:
            self.psupportinlength        = build_ele.LengthIn.value 
            self.psupportinwidth         = build_ele.WidthIn.value 
            self.psupportinheight        = build_ele.HeightIn.value 
            self.psupportinoffsetxl      = build_ele.OffsetXLIn.value 
            self.psupportinoffsetxr      = build_ele.OffsetXRIn.value 
            self.psupportinoffsetzuk     = build_ele.OffsetZUKIn.value 
            self.pointsupportinpice      = build_ele.PiceIn.value 
            
        self.withpointsupportout         = build_ele.WithPointSupportOut.value                
        if self.withpointsupportout      == True:
            self.psupportoutlength       = build_ele.LengthOut.value 
            self.psupportoutwidth        = build_ele.WidthOut.value 
            self.psupportoutheight       = build_ele.HeightOut.value 
            self.psupportoutoffsetxl     = build_ele.OffsetXLOut.value 
            self.psupportoutoffsetxr     = build_ele.OffsetXROut.value             
            self.psupportoutoffsetzuk    = build_ele.OffsetZUKOut.value
            self.pointsupportoutpice     = build_ele.PiceOut.value 
                        
        self.withpointsupportrearside    = build_ele.WithPointSupportRearSide.value                
        if self.withpointsupportrearside == True:          
            self.psupportrearlength      = build_ele.LengthRear.value 
            self.psupportrearwidth       = build_ele.WidthRear.value 
            self.psupportrearheight      = build_ele.HeightRear.value 
            self.psupportrearoffsetxl    = build_ele.OffsetXLRear.value 
            self.psupportrearoffsetxr    = build_ele.OffsetXRRear.value             
            self.psupportrearoffsetzuk   = build_ele.OffsetZUKRear.value             
            self.pointsupportrearpice    = build_ele.PiceRear.value 

        #------------------ assign the style parameter
        self.editor                 = build_ele.__Editor__.value
        self.interpreter            = build_ele.__Interpreter__.value        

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


        #------------------ assign the geometric parameter
        if self.editor == True or self.interpreter == True:
            self.start_bar_pos = 1
        else:
            self.start_bar_pos = 1


    def create_geometry(self) :
        """
        Create the geometry
        """

        #------------------ Create the polyhedrons
        #landing_in
        point1e = AllplanGeo.Point3D(0, 0, 0) 
        point2e = AllplanGeo.Point3D(self.landing_width_in, self.landing_length_in, self.landing_thickness)
        polyhedron  = AllplanGeo.Polyhedron3D.CreateCuboid(point1e, point2e)

        #landing_eye
        if self.landing_length_eye > 0.: 
            point1e = AllplanGeo.Point3D(0, 0, 0) 
            point2e = AllplanGeo.Point3D(self.landing_width_eye, self.landing_length_eye, self.landing_thickness)
            polyhedronlanding_eye = AllplanGeo.Polyhedron3D.CreateCuboid(point1e, point2e)
            polyhedronlanding_eye = AllplanGeo.Move( polyhedronlanding_eye, AllplanGeo.Vector3D(0, self.landing_length_in, 0))
            err, polyhedron = AllplanGeo.MakeUnion(polyhedron, polyhedronlanding_eye)

            #upstand
            if self.withlandingupstandeye == True: 
                point1e = AllplanGeo.Point3D(0, 0, 0) 
                point2e = AllplanGeo.Point3D(self.landingupstandwidtheye, self.landing_length_eye, self.landingupstandheighteye)
                polyhedronlanding_eye = AllplanGeo.Polyhedron3D.CreateCuboid(point1e, point2e)
                polyhedronlanding_eye = AllplanGeo.Move( polyhedronlanding_eye, AllplanGeo.Vector3D(self.landing_width_eye - self.landingupstandwidtheye, self.landing_length_in, self.landing_thickness))
                err, polyhedron = AllplanGeo.MakeUnion(polyhedron, polyhedronlanding_eye)

           
        #landing_out        
        point1e = AllplanGeo.Point3D(0, 0, 0) 
        point2e = AllplanGeo.Point3D(self.landing_width_out, self.landing_length_out, self.landing_thickness)
        polyhedronlanding_out = AllplanGeo.Polyhedron3D.CreateCuboid(point1e, point2e)
        polyhedronlanding_out = AllplanGeo.Move( polyhedronlanding_out, AllplanGeo.Vector3D(0, self.landing_length_eye + self.landing_length_in, 0))
        
        err, polyhedron = AllplanGeo.MakeUnion(polyhedron, polyhedronlanding_out)

        if not GeometryValidate.polyhedron(err):
            return False
            
        #support_in
        point1e = AllplanGeo.Point3D(0, 0, 0) 
        point2e = AllplanGeo.Point3D(self.support_in_width, self.support_in_length,  self.landing_thickness - self.support_in_height)
        polyhedronsupport_in  = AllplanGeo.Polyhedron3D.CreateCuboid(point1e, point2e)
        polyhedronsupport_in = AllplanGeo.Move( polyhedronsupport_in, AllplanGeo.Vector3D(self.landing_width_in -self.support_in_width, self.support_in_offset, self.support_in_height))
            
        err, polyhedron = AllplanGeo.MakeSubtraction(polyhedron, polyhedronsupport_in)

        if not GeometryValidate.polyhedron(err):
            return False   
            
        #support_out
        point1e = AllplanGeo.Point3D(0, 0, 0) 
        point2e = AllplanGeo.Point3D(self.support_out_width, self.support_out_length, self.landing_thickness - self.support_out_height)
        polyhedronsupport_out = AllplanGeo.Polyhedron3D.CreateCuboid(point1e, point2e)
        polyhedronsupport_out = AllplanGeo.Move( polyhedronsupport_out, AllplanGeo.Vector3D(self.landing_width_out - self.support_out_width, self.all_length - self.support_out_length - self.support_out_offset,  self.support_out_height))
            
        err, polyhedron = AllplanGeo.MakeSubtraction(polyhedron, polyhedronsupport_out)

        if not GeometryValidate.polyhedron(err):
            return False             
            

        if self.withpointsupportin == True:
            point1s = AllplanGeo.Point3D(0, 0, 0) 
            point2s = AllplanGeo.Point3D(self.psupportinwidth, self.psupportinlength , self.psupportinheight)

            x_pnt_l =  self.psupportinoffsetxl            
            y_pnt = - self.psupportinlength
            z_pnt =  self.psupportinoffsetzuk

            polyhedronsupporttype_left_1 = AllplanGeo.Polyhedron3D.CreateCuboid(point1s, point2s)
            polyhedronsupporttype_left_1 = AllplanGeo.Move( polyhedronsupporttype_left_1, AllplanGeo.Vector3D(x_pnt_l, y_pnt, z_pnt))
            err, polyhedron = AllplanGeo.MakeUnion(polyhedron, polyhedronsupporttype_left_1)

            #1 / 2 pices
            if self.pointsupportinpice == 2:
                x_pnt_r = self.landing_width_in - self.psupportinwidth - self.psupportinoffsetxr           
                y_pnt = - self.psupportinlength
                z_pnt =  self.psupportinoffsetzuk
                polyhedronsupporttype_left_2 = AllplanGeo.Polyhedron3D.CreateCuboid(point1s, point2s)
                polyhedronsupporttype_left_2 = AllplanGeo.Move( polyhedronsupporttype_left_2, AllplanGeo.Vector3D(x_pnt_r, y_pnt, z_pnt))
                err, polyhedron = AllplanGeo.MakeUnion(polyhedron, polyhedronsupporttype_left_2)

        if self.withpointsupportout == True:
            point1e = AllplanGeo.Point3D(0, 0, 0) 
            point2e = AllplanGeo.Point3D(self.psupportoutwidth, self.psupportoutlength , self.psupportoutheight)

            #1 / 2 pices
            if self.pointsupportoutpice == 2:               
                x_pnt_l =  self.psupportoutoffsetxr
                y_pnt = self.all_length
                z_pnt =  self.psupportoutoffsetzuk
            
                polyhedronsupporttype_right_1 = AllplanGeo.Polyhedron3D.CreateCuboid(point1e, point2e)
                polyhedronsupporttype_right_1 = AllplanGeo.Move( polyhedronsupporttype_right_1, AllplanGeo.Vector3D(x_pnt_l, y_pnt, z_pnt))
                err, polyhedron = AllplanGeo.MakeUnion(polyhedron, polyhedronsupporttype_right_1)
                   
            x_pnt_r = self.landing_width_out - self.psupportoutwidth - self.psupportoutoffsetxl
            y_pnt = self.all_length
            z_pnt =  self.psupportoutoffsetzuk
          
            polyhedronsupporttype_right_2 = AllplanGeo.Polyhedron3D.CreateCuboid(point1e, point2e)
            polyhedronsupporttype_right_2 = AllplanGeo.Move( polyhedronsupporttype_right_2, AllplanGeo.Vector3D(x_pnt_r, y_pnt, z_pnt))
            err, polyhedron = AllplanGeo.MakeUnion(polyhedron, polyhedronsupporttype_right_2)
            
        if self.withpointsupportrearside == True:
            point1e = AllplanGeo.Point3D(0, 0, 0) 
            #point2e = AllplanGeo.Point3D(self.psupportrearwidth, self.psupportrearlength , self.psupportrearheight)
            point2e = AllplanGeo.Point3D(self.psupportrearlength, self.psupportrearwidth , self.psupportrearheight)
            
            x_pnt_l = - self.psupportrearlength
            y_pnt = self.all_length - self.psupportrearwidth - self.psupportrearoffsetxl            
            z_pnt =  self.psupportrearoffsetzuk
          
            polyhedronsupporttype_rear_1 = AllplanGeo.Polyhedron3D.CreateCuboid(point1e, point2e)
            polyhedronsupporttype_rear_1 = AllplanGeo.Move( polyhedronsupporttype_rear_1, AllplanGeo.Vector3D(x_pnt_l, y_pnt, z_pnt))
            err, polyhedron = AllplanGeo.MakeUnion(polyhedron, polyhedronsupporttype_rear_1)

            if self.pointsupportrearpice == 2:  
                x_pnt_r = -self.psupportrearlength
                y_pnt = self.psupportrearoffsetxr
                z_pnt =  self.psupportrearoffsetzuk
            
                polyhedronsupporttype_rear_2 = AllplanGeo.Polyhedron3D.CreateCuboid(point1e, point2e)
            
                #angle2     = 90
                #rot_angle = AllplanGeo.Angle()            
               ## polyhedronsupporttype_right_1 = AllplanGeo.Rotate(polyhedronsupporttype_right_1,rot_angle)
               ## polyhedronsupporttype_right_1= AllplanBaseElements.ElementTransform(AllplanGeo.Vector3D(), 90.,0.,0.,polyhedronsupporttype_right_1)
            
                polyhedronsupporttype_rear_2 = AllplanGeo.Move( polyhedronsupporttype_rear_2, AllplanGeo.Vector3D(x_pnt_r, y_pnt, z_pnt))
                err, polyhedron = AllplanGeo.MakeUnion(polyhedron, polyhedronsupporttype_rear_2)

        #set the properties
        com_prop = Select_Basics.create_com_prop(self)

        self.m_model_ele_list = [AllplanBasisElements.ModelElement3D(com_prop, polyhedron)]

        return True



    def create_handle_body(self) :
        """
        Create the element handles
        """
    
        polyhedron = self.m_model_ele_list[0].GetGeometryObject()
        #print("polyhedron",polyhedron)

        #------------------ Create the handles
        #cantilever-ref-point
        handle_cor_z =   HandleProperties("Handle_z",
                                            polyhedron[1],                                                                                                                                                                  
                                            polyhedron[1] - AllplanGeo.Point3D(0,0,self.offset_refpkt_z),                                                                                                                         
                                            [("Offset_RefPkt_Z", HandleDirection.z_dir),], 
                                            HandleDirection.z_dir, True, 1.0)
        self.m_handle_list.append(handle_cor_z)

        return
 
