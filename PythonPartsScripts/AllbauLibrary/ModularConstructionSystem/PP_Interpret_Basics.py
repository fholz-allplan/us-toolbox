"""
Implementation of PP_Interpreter_Basics
"""
import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_AllplanSettings as AllplanSettings
from PythonPart import View2D3D, PythonPart, View2D
from BuildingElementListService import BuildingElementListService

from SectionFill import SectionFillType,SectionFill
from HandleService import HandleService
from HandleProperties import HandleProperties
from HandleDirection import HandleDirection
from BuildingElementCounter import BuildingElementCounter
import GeometryValidate as GeometryValidate

from StdReinfShapeBuilder.RotationAngles import RotationAngles

import math

import NemAll_Python_IFW_Input as AllplanIFW

class Select_Basics:

    def get_choice_by_string(type_for_head, local_str_table, global_str_table, text_id_list):
        """
        Calculates the depending on inputvalue and the content of string tables

        Args:
                type_for_head          : localised string value
                local_str_table        : local string table
                global_str_table       : global string tabel

        Returns:
            int value for selected index (one of the text_id_list)
        """

        text_id_used = 0

        for elem in text_id_list:       
            res_str, res  = local_str_table.get_entry(str(elem))
            if res is True:
                if res_str == type_for_head:
                    text_id_used = elem
                    break
                    
            res_str, res  = global_str_table.get_entry(str(elem))
            if res is True:
                if res_str == type_for_head:
                    text_id_used = elem
                    break

        return text_id_used

    def get_choice_by_value(selected_value, local_str_table, global_str_table, text_id_list):
        """
        Calculates the depending on inputvalue and the content of string tables

        Args:
                selected_value         : selected value to test
                text_id_list           : allowed values
                local_str_table        : local string table
                global_str_table       : global string tabel

        Returns:
            str value for selected index (one of the text_id_list)
        """

        text_str_used = ""

        for elem in text_id_list:       
            res_str, res  = local_str_table.get_entry(str(elem))

            if res is True:
                if elem == selected_value:
                    text_str_used = res_str
                    #break
                    return text_str_used

        for elem in text_id_list:                       
            res_str, res  = global_str_table.get_entry(str(elem))

            if res is True:
                if elem == selected_value:
                    text_str_used = res_str
                    return text_str_used

        return 


    def transform_model(self):
        """
        Transform the model to the correct position
        (local move, rotation, global move)
        """
        # model: move to the referenzpoint (local)
        AllplanBaseElements.ElementTransform(AllplanGeo.Vector3D(
                                             - self.ref_pnt_x,
                                             - self.ref_pnt_y,
                                             - self.ref_pnt_z),
                                             0,
                                             0,
                                             0,
                                             self.m_model_ele_list)  
                       
        # model: rotate around the referenzpoint
        AllplanBaseElements.ElementTransform(AllplanGeo.Vector3D(),
                                             self.rot_x,
                                             self.rot_y,
                                             self.rot_z,
                                             self.m_model_ele_list)     
           
        # model: final move to the placement point (global)
        AllplanBaseElements.ElementTransform(AllplanGeo.Vector3D(
                                             self.abs_refpkt_x,
                                             self.abs_refpkt_y,
                                             self.abs_refpkt_z),
                                             0,
                                             0,
                                             0,
                                             self.m_model_ele_list)  

    def transform_model_mat(self):
        """
        Transform the model to the correct position
        (local move, rotation, global move)
        """
        # model: move to the referenzpoint (local)
        AllplanBaseElements.ElementTransform(AllplanGeo.Vector3D(
                                             - self.ref_pnt_x,
                                             - self.ref_pnt_y,
                                             - self.ref_pnt_z),
                                             0,
                                             0,
                                             0,
                                             self.m_model_ele_list)  
                       
        # model: rotate around the referenzpoint
        AllplanBaseElements.ElementTransform(self.rot_mat,
                                             self.m_model_ele_list)     
           
        # model: final move to the placement point (global)
        AllplanBaseElements.ElementTransform(AllplanGeo.Vector3D(
                                             self.abs_refpkt_x,
                                             self.abs_refpkt_y,
                                             self.abs_refpkt_z),
                                             0,
                                             0,
                                             0,
                                             self.m_model_ele_list) 

    def transform_handle(self):
        """
        Transform the handle to the correct position
        (rotation)
        """

        rot_angles = RotationAngles(self.rot_x,self.rot_y,self.rot_z)
        HandleService.transform_handles(self.m_handle_list, rot_angles.get_rotation_matrix())


    def transform_handle_refpoint(self, handle_tmp):
        """
        Transform the handle to the correct position by using refpoint
        (translation, rotation, referenzpoint)
        """

        #transform the handle
        handlemat3D = AllplanGeo.Matrix3D()

        #translation 
        handlemat3D.Translate(AllplanGeo.Vector3D( - self.bench_offset_refpkt_x, - self.bench_offset_refpkt_y, - self.bench_offset_refpkt_z ))
        HandleProperties.transform(handle_tmp , handlemat3D)

        #rotation
        rot_angles = RotationAngles(self.rot_x,self.rot_y,self.rot_z)
        handle_tmp.transform(rot_angles.get_rotation_matrix())

       #translation
        handlemat3D.Translate(AllplanGeo.Vector3D( self.bench_offset_refpkt_x , self.bench_offset_refpkt_y, self.bench_offset_refpkt_z ))
        HandleProperties.transform(handle_tmp , handlemat3D)

        #translation
        handlemat3D.Translate(AllplanGeo.Vector3D(self.abs_refpkt_x ,self.abs_refpkt_y  ,self.abs_refpkt_z ))
        HandleProperties.transform(handle_tmp , handlemat3D)

        return handle_tmp

        
    def alloc_imperial_unit_values(self,build_ele_list,idx = 1):
        """
        allocation unit values

        """              
        self.is_imperial_unit   = AllplanSettings.ImperialUnitService.IsImperialUnit()
        self.getlengthunit      = AllplanSettings.GetLengthUnit()

        local_str_table, global_str_table = build_ele_list[idx].get_string_tables()

        self.weightfactor = 1.0
        if self.is_imperial_unit == True:

            text_id_list = [2135]
            build_ele_list[idx].WeightUnit.value  = Select_Basics.get_choice_by_value(2135, local_str_table, global_str_table, text_id_list)

            text_id_list = [2132,2133,2134,2135,2136,2137,2138]
            if AllplanSettings.GetLengthUnit() == AllplanSettings.eFeets: 
                self.weightfactor = 1.0 / 28316846.592
                build_ele_list[idx].VolumeUnit.value  = Select_Basics.get_choice_by_value(2132, local_str_table, global_str_table, text_id_list)
                build_ele_list[idx].SurfaceUnit.value = Select_Basics.get_choice_by_value(2133, local_str_table, global_str_table, text_id_list)
                build_ele_list[idx].DensityUnit.value = Select_Basics.get_choice_by_value(2134, local_str_table, global_str_table, text_id_list)

            if AllplanSettings.GetLengthUnit() == AllplanSettings.eFeetsAndInchesDecimal: 
                self.weightfactor = 1.0 / 28316846.592
                build_ele_list[idx].VolumeUnit.value  = Select_Basics.get_choice_by_value(2132, local_str_table, global_str_table, text_id_list)
                build_ele_list[idx].SurfaceUnit.value = Select_Basics.get_choice_by_value(2133, local_str_table, global_str_table, text_id_list)
                build_ele_list[idx].DensityUnit.value = Select_Basics.get_choice_by_value(2134, local_str_table, global_str_table, text_id_list)

            if AllplanSettings.GetLengthUnit() == AllplanSettings.eFeetsAndInchesExact: 
                self.weightfactor = 1.0 / 28316846.592
                build_ele_list[idx].VolumeUnit.value  = Select_Basics.get_choice_by_value(2132, local_str_table, global_str_table, text_id_list)
                build_ele_list[idx].SurfaceUnit.value = Select_Basics.get_choice_by_value(2133, local_str_table, global_str_table, text_id_list)
                build_ele_list[idx].DensityUnit.value = Select_Basics.get_choice_by_value(2134, local_str_table, global_str_table, text_id_list)

            if AllplanSettings.GetLengthUnit() == AllplanSettings.eFeetsAndInchesFractional: 
                self.weightfactor = 1.0 / 28316846.592
                build_ele_list[idx].VolumeUnit.value  = Select_Basics.get_choice_by_value(2132, local_str_table, global_str_table, text_id_list)
                build_ele_list[idx].SurfaceUnit.value = Select_Basics.get_choice_by_value(2133, local_str_table, global_str_table, text_id_list)
                build_ele_list[idx].DensityUnit.value = Select_Basics.get_choice_by_value(2134, local_str_table, global_str_table, text_id_list)

            if AllplanSettings.GetLengthUnit() == AllplanSettings.eInchesDecimal: 
                self.weightfactor = 1.0 / 28316846.592
                build_ele_list[idx].VolumeUnit.value  = Select_Basics.get_choice_by_value(2136, local_str_table, global_str_table, text_id_list)
                build_ele_list[idx].SurfaceUnit.value = Select_Basics.get_choice_by_value(2137, local_str_table, global_str_table, text_id_list)
                build_ele_list[idx].DensityUnit.value = Select_Basics.get_choice_by_value(2138, local_str_table, global_str_table, text_id_list)

            if AllplanSettings.GetLengthUnit() == AllplanSettings.eInchesExact: 
                self.weightfactor = 1.0 / 28316846.592
                build_ele_list[idx].VolumeUnit.value  = Select_Basics.get_choice_by_value(2136, local_str_table, global_str_table, text_id_list)
                build_ele_list[idx].SurfaceUnit.value = Select_Basics.get_choice_by_value(2137, local_str_table, global_str_table, text_id_list)
                build_ele_list[idx].DensityUnit.value = Select_Basics.get_choice_by_value(2138, local_str_table, global_str_table, text_id_list)

            if AllplanSettings.GetLengthUnit() == AllplanSettings.eInchesFractional: 
                self.weightfactor = 1.0 / 28316846.592
                build_ele_list[idx].VolumeUnit.value  = Select_Basics.get_choice_by_value(2136, local_str_table, global_str_table, text_id_list)
                build_ele_list[idx].SurfaceUnit.value = Select_Basics.get_choice_by_value(2137, local_str_table, global_str_table, text_id_list)
                build_ele_list[idx].DensityUnit.value = Select_Basics.get_choice_by_value(2138, local_str_table, global_str_table, text_id_list)
  
        else:
            text_id_list = [2141,2142]
            build_ele_list[idx].DensityUnit.value = Select_Basics.get_choice_by_value(2141, local_str_table, global_str_table, text_id_list)
            build_ele_list[idx].WeightUnit.value  = Select_Basics.get_choice_by_value(2142, local_str_table, global_str_table, text_id_list)

            text_id_list = [2139,2140,2141,2142,2143,2144,2145,2146,2147,2148,2149,2150]
            if AllplanSettings.GetLengthUnit() == AllplanSettings.eKilometers: 
                self.weightfactor = 1.0 / 1000000000.0
                build_ele_list[idx].VolumeUnit.value  = Select_Basics.get_choice_by_value(2143, local_str_table, global_str_table, text_id_list)
                build_ele_list[idx].SurfaceUnit.value = Select_Basics.get_choice_by_value(2144, local_str_table, global_str_table, text_id_list)

            elif AllplanSettings.GetLengthUnit() == AllplanSettings.eMeters: 
                self.weightfactor = 1.0 / 1000000000.0
                build_ele_list[idx].VolumeUnit.value  = Select_Basics.get_choice_by_value(2139, local_str_table, global_str_table, text_id_list)
                build_ele_list[idx].SurfaceUnit.value = Select_Basics.get_choice_by_value(2140, local_str_table, global_str_table, text_id_list)

            elif AllplanSettings.GetLengthUnit() == AllplanSettings.eDecimeters: 
                self.weightfactor = 1.0 / 1000000000.0
                build_ele_list[idx].VolumeUnit.value  = Select_Basics.get_choice_by_value(2145, local_str_table, global_str_table, text_id_list)
                build_ele_list[idx].SurfaceUnit.value = Select_Basics.get_choice_by_value(2146, local_str_table, global_str_table, text_id_list)

            elif AllplanSettings.GetLengthUnit() == AllplanSettings.eCentimeters: 
                self.weightfactor = 1.0 / 1000000000.0
                build_ele_list[idx].VolumeUnit.value  = Select_Basics.get_choice_by_value(2147, local_str_table, global_str_table, text_id_list)
                build_ele_list[idx].SurfaceUnit.value = Select_Basics.get_choice_by_value(2148, local_str_table, global_str_table, text_id_list)

            elif AllplanSettings.GetLengthUnit() == AllplanSettings.eMillimeters: 
                self.weightfactor = 1.0 / 1000000000.0
                build_ele_list[idx].VolumeUnit.value  = Select_Basics.get_choice_by_value(2149, local_str_table, global_str_table, text_id_list)
                build_ele_list[idx].SurfaceUnit.value = Select_Basics.get_choice_by_value(2150, local_str_table, global_str_table, text_id_list)

            else: 
                print("Wrong Unit")


    def alloc_design_values(self, direction):
        """
        allocation design values

        Args:
                direction:  build_ele_list --> self: 0
                            self --> build_ele_list: 1
        """              
        if direction == 0:  #build_ele_list --> self
            #------------------ assign the geometric parameter
            self.modeltype1             = self.build_ele_list[1].ModelType1.value
            self.with3dbody             = self.build_ele_list[1].With3DBody.value
            self.withfoundation         = self.build_ele_list[1].WithFoundation.value
            self.withreinforcement      = self.build_ele_list[1].WithReinforcement.value

            #------------------ assign the material parameter
            self.viewgravitypoint       = self.build_ele_list[1].ViewGravityPoint.value
            self.density                = self.build_ele_list[1].Density.value   
            self.symbolsize             = self.build_ele_list[1].SymbolSize.value

            #------------------ assign the style parameter
            self.layer                  = self.build_ele_list[2].Layer.value
            self.pen                    = self.build_ele_list[2].Pen.value
            self.stroke                 = self.build_ele_list[2].Stroke.value
            self.color                  = self.build_ele_list[2].Color.value
            #set the style by layer
            self.pen_by_layer           = self.build_ele_list[2].PenByLayer.value
            self.stroke_by_layer        = self.build_ele_list[2].StrokeByLayer.value
            self.color_by_layer         = self.build_ele_list[2].ColorByLayer.value
            #set the surface        
            self.texturedef             = self.build_ele_list[2].Surface.value 
            #set the helpconstruction        
            self.helpconstruction       = self.build_ele_list[2].HelpConstruction.value 
            
            #------------------ assign the section fill parameter
            #build_ele_list --> self          
            local_str_table, global_str_table = self.build_ele_list[2].get_string_tables()
            text_id_list = [9030,9031,9032,9033]

            local_number = self.build_ele_list[2].Ret_Fill.value + 9029
            fillname = Select_Basics.get_choice_by_value(local_number, local_str_table, global_str_table, text_id_list)
            self.build_ele_list[2].SectionFilling.value = fillname
            
            #set the section filling   
            self.sectionfillon          = self.build_ele_list[2].SectionFillOn.value        
            self.sectionfilling         = self.build_ele_list[2].SectionFilling.value          
            self.ret_fill               = self.build_ele_list[2].Ret_Fill.value        
            self.sectionfilling_id      = self.build_ele_list[2].SectionFillingID.value
            self.sectionhatch_id        = self.build_ele_list[2].SectionHatchID.value  
            self.sectionpattern_id      = self.build_ele_list[2].SectionPatternID.value
            self.sectionfacestyle_id    = self.build_ele_list[2].SectionFaceStyleID.value 
          

        elif direction == 1:  #self --> build_ele_list
            self.build_ele_list[1].ModelType1.value         = self.modeltype1
            self.build_ele_list[1].With3DBody.value         = self.with3dbody
            self.build_ele_list[1].WithFoundation.value     = self.withfoundation
            self.build_ele_list[1].WithReinforcement.value  = self.withreinforcement

            #------------------ assign the material parameter
            self.build_ele_list[1].ViewGravityPoint.value   = self.viewgravitypoint
            self.build_ele_list[1].Density.value            = self.density
            self.build_ele_list[1].SymbolSize.value         = self.symbolsize

            #------------------ assign the style parameter
            self.build_ele_list[2].Layer.value              = self.layer   
            self.build_ele_list[2].Pen.value                = self.pen 
            self.build_ele_list[2].Stroke.value             = self.stroke
            self.build_ele_list[2].Color.value              = self.color
            #set the style by layer
            self.build_ele_list[2].PenByLayer.value         = self.pen_by_layer
            self.build_ele_list[2].StrokeByLayer.value      = self.stroke_by_layer
            self.build_ele_list[2].ColorByLayer.value       = self.color_by_layer
            #set the surface        
            self.build_ele_list[2].Surface.value            = self.texturedef
            #set the helpconstruction        
            self.build_ele_list[2].HelpConstruction.value   = self.helpconstruction
            
            #set the section filling   
            self.build_ele_list[2].SectionFillOn.value      = self.sectionfillon      
            self.build_ele_list[2].SectionFilling.value     = self.sectionfilling
            self.build_ele_list[2].Ret_Fill.value           = self.ret_fill
            self.build_ele_list[2].SectionFillingID.value   = self.sectionfilling_id  
            self.build_ele_list[2].SectionHatchID.value     = self.sectionhatch_id  
            self.build_ele_list[2].SectionPatternID.value   = self.sectionpattern_id 
            self.build_ele_list[2].SectionFaceStyleID.value = self.sectionfacestyle_id        

        else:
            print("wrong allocation direction")

        return


    def import_model_values(self, build_ele_list, idx = 1):
        """
        import model values
        """              
        #build_ele_list --> self         
        build_ele = build_ele_list[idx]

        #------------------ assign the geometric parameter
        self.modeltype1             = build_ele.ModelType1.value
        self.with3dbody             = build_ele.With3DBody.value
        
        #------------------ assign the material parameter
        self.viewgravitypoint       = build_ele.ViewGravityPoint.value
        self.x_value_gp             = build_ele.X_Value_GP.value
        self.y_value_gp             = build_ele.Y_Value_GP.value
        self.z_value_gp             = build_ele.Z_Value_GP.value

        self.density                = build_ele.Density.value   
        self.symbolsize             = build_ele.SymbolSize.value
               
        return           


    def import_design_values(self, build_ele_list, idx = 1):
        """
        import design values
        """              
        #build_ele_list --> self
        build_ele = build_ele_list[idx]
        
        #------------------ assign the style parameter
        self.layer                      = build_ele.Layer.value
        self.pen                        = build_ele.Pen.value
        self.stroke                     = build_ele.Stroke.value
        self.color                      = build_ele.Color.value
        #set the style by layer
        self.pen_by_layer               = build_ele.PenByLayer.value
        self.stroke_by_layer            = build_ele.StrokeByLayer.value
        self.color_by_layer             = build_ele.ColorByLayer.value
        #set the surface        
        self.texturedef                 = build_ele.Surface.value

        #set the helpconstruction           
        self.helpconstruction           = build_ele.HelpConstruction.value
         
        #------------------ assign the section fill parameter
        local_str_table, global_str_table = build_ele.get_string_tables()
        text_id_list = [9030,9031,9032,9033]

        local_number = build_ele.Ret_Fill.value + 9029
        fillname = Select_Basics.get_choice_by_value(local_number, local_str_table, global_str_table, text_id_list)
        build_ele_list[idx].SectionFilling.value = fillname

        return           


    def import_filling_values(self, build_ele_list, idx = 2):
        """
        import filling values
        """              
        #build_ele_list --> self
        build_ele = build_ele_list[idx]
      
        #set the section filling   
        self.sectionfillon          = build_ele.SectionFillOn.value        
        self.sectionfilling         = build_ele.SectionFilling.value          
        self.ret_fill               = build_ele.Ret_Fill.value        
        self.sectionfilling_id      = build_ele.SectionFillingID.value
        self.sectionhatch_id        = build_ele.SectionHatchID.value  
        self.sectionpattern_id      = build_ele.SectionPatternID.value
        self.sectionfacestyle_id    = build_ele.SectionFaceStyleID.value 
        return  
 

    def import_geometry_values(self, build_ele_list, idx = 0):
        """
        import geometry values
        """         
        #build_ele_list --> self        
        build_ele = build_ele_list[idx]

        #------------------ assign the location parameter - local (reference for the local parts in the column)
        self.local_refpkt_x         = build_ele.Local_RefPkt_X.value    
        self.local_refpkt_y         = build_ele.Local_RefPkt_Y.value   
        self.local_refpkt_z         = build_ele.Local_RefPkt_Z.value

        #------------------ assign the location parameter - local (offset from the local reference of the local parts of the column)(Exzentrizität)
        self.offset_refpkt_x        = build_ele.Offset_RefPkt_X.value
        self.offset_refpkt_y        = build_ele.Offset_RefPkt_Y.value
        self.offset_refpkt_z        = build_ele.Offset_RefPkt_Z.value
        
        #------------------ assign the rotation parameter 
        self.rot_x                  = build_ele.Angle_x.value
        self.rot_y                  = build_ele.Angle_y.value
        self.rot_z                  = build_ele.Angle_z.value        
        

        
    def create_geometry_values_abs_ref(self):
        """
        set absolut and referenz geometry values
        """
        #------------------ calculate the geometrie parameter
        self.abs_refpkt_x               = self.local_refpkt_x + self.offset_refpkt_x
        self.abs_refpkt_y               = self.local_refpkt_y + self.offset_refpkt_y
        self.abs_refpkt_z               = self.local_refpkt_z + self.offset_refpkt_z

        #------------------ assign the location movement: manufacture <--> cursor
        self.ref_pnt_x                  = 0
        self.ref_pnt_y                  = 0
        self.ref_pnt_z                  = 0


        
    def create_section_fill(self):
        """
        set filling values
        """
        sectfill = None

        if self.ret_fill == 1:
                sectfill = SectionFill(SectionFillType.FILLING,self.sectionfilling_id)
        if self.ret_fill == 2:
                sectfill = SectionFill(SectionFillType.HATCHING,self.sectionhatch_id)
        if self.ret_fill == 3:
                sectfill = SectionFill(SectionFillType.PATTERN,self.sectionpattern_id)
        if self.ret_fill == 4:
                sectfill = SectionFill(SectionFillType.FACESTYLE,self.sectionfacestyle_id)
                
        return sectfill       
        
        
    def create_com_prop(self):
        """
        set CommonProperties 
        """ 
        #set the style
        com_prop = AllplanBaseElements.CommonProperties()
        com_prop.Layer              = self.layer 
        com_prop.Pen                = self.pen 
        com_prop.Stroke             = self.stroke
        com_prop.Color              = self.color

        #set the style by layer
        com_prop.PenByLayer         = self.pen_by_layer
        com_prop.StrokeByLayer      = self.stroke_by_layer
        com_prop.ColorByLayer       = self.color_by_layer    
        
        #set the helpconstruction         
        com_prop.HelpConstruction   = self.helpconstruction  
        
        return com_prop  


    def create_surf_prop(self):
        """
        set SurfaceProperties 
        """ 
        #set the surface
        surf_prop = AllplanBasisElements.TextureDefinition()  
        surf_prop.SurfacePath = self.texturedef   
          
        return surf_prop  


    def create_com_prop_layer(self,layer):
        """
        set CommonProperties (reinforcement layer)

        Args:
            layer:  the reinforcement layer
         
        """ 
        com_prop = AllplanBaseElements.CommonProperties()
        com_prop.GetGlobalProperties()
        com_prop.Layer    = layer
        self.m_model_ele_list[-1].SetCommonProperties(com_prop)

        return 

    def create_com_prop_layer_reinf(reinf_ele_list, layer):
        """
        set CommonProperties (reinforcement layer)

        Args:
            layer:  the reinforcement layer
         
        """ 
        com_prop = AllplanBaseElements.CommonProperties()
        com_prop.GetGlobalProperties()
        com_prop.Layer    = layer

        return reinf_ele_list[-1].SetCommonProperties(com_prop)


    def create_modeling(self):
        """
        create the actual modeltype

        Args:         
        """ 
        # check the model_ele_list as to content
        adress_model_ele_list = Select_Elements.scan_model_ele_list(self.m_model_ele_list)
 
        reinf_ele_list  = []
        symbol_ele_list = []
        if len(adress_model_ele_list[1]) > 0:   # BarPlacement - 1
            for _ in adress_model_ele_list[1]:
                reinf_ele_list.extend(self.m_model_ele_list[_:_ + 1]) 
        if len(adress_model_ele_list[2]) > 0:   # MeshPlacement - 2
            for _ in adress_model_ele_list[2]:
                reinf_ele_list.extend(self.m_model_ele_list[_:_ + 1]) 
        if len(adress_model_ele_list[4]) > 0:   # PlaneMeshPlacement - 4     
            for _ in adress_model_ele_list[4]:
                reinf_ele_list.extend(self.model_ele_list[_:_ + 1])
        if len(adress_model_ele_list[3]) > 0:   # LibraryElement - 3
            for _ in adress_model_ele_list[3]:
                symbol_ele_list.extend(self.m_model_ele_list[_:_ + 1]) 


        #set the properties
        com_prop = Select_Basics.create_com_prop(self)
         
        #set the surface
        surf_prop = Select_Basics.create_surf_prop(self)
        
        #set the filling
        sectfill = Select_Basics.create_section_fill(self)    

        # create ifc-attributes
        attr_list = Select_Basics.create_attributes(self.build_ele_list)

        #warped slabs attributes
        attr_list.extend(Select_Basics.create_attribute_list_warped_slabs(self.build_ele_list, 3, attr_list))
        unwarped_body_geo = self.m_model_ele_list_reserve[0].GetGeometryObject()

        if self.modeltype1 > 0:  #PythonPart=1 / 3D-Modell=0
            elem_fill = AllplanBasisElements.ModelElement3D(com_prop, surf_prop, unwarped_body_geo)
                   
            if self.sectionfillon == True:
               SectionFill.add_section_filling(elem_fill,sectfill) 

            if self.viewgravitypoint == True:
                views = [View2D3D ([elem_fill,self.gravity_coord_ele_list[0],self.gravity_coord_ele_list[1],self.gravity_coord_ele_list[2]])]
            else:
                views = [View2D3D ([elem_fill])]
                
                
        #----------------- Create PythonPart
            if self.new_pyp_name:
                pythonpart = PythonPart(self.new_pyp_name,
                                        parameter_list = BuildingElementListService.get_params_list(self.build_ele_list),
                                        hash_value = BuildingElementListService.get_hash(self.build_ele_list),
                                        python_file = self.new_pyp_name,
                                        views = views,
                                        common_props = com_prop,
                                        reinforcement = reinf_ele_list,
                                        attribute_list = attr_list,
                                        library_elements = symbol_ele_list)
            else:
  


                pythonpart = PythonPart(self.build_ele_list[0].pyp_file_name,
                                        parameter_list = BuildingElementListService.get_params_list(self.build_ele_list),
                                        hash_value = BuildingElementListService.get_hash(self.build_ele_list),
                                        python_file = self.build_ele_list[0].pyp_file_name,
                                        views = views,
                                        common_props = com_prop,
                                        reinforcement = reinf_ele_list,
                                        attribute_list = attr_list,
                                        library_elements = symbol_ele_list)

            self.m_model_ele_list = pythonpart.create()

        else: #3D-Modell
            
            if self.with3dbody != True:
                self.m_model_ele_list = []
                self.m_model_ele_list = self.m_model_ele_list_reserve[:-1]
                self.m_model_ele_list.extend(symbol_ele_list)
                self.m_model_ele_list.extend(reinf_ele_list)



                if self.sectionfillon == False:
                    sectfill = None    
                SectionFill.add_section_filling_attribute(self.m_model_ele_list[-1],sectfill, attr_list) 

            else:
                self.m_model_ele_list = reinf_ele_list[:]

        return (self.m_model_ele_list,self.m_handle_list)


    def create_attributes(build_ele_list, idx = 1):
        """
        initialise attr_list
        set ifc-attributes

        Args:
            attr_list:  list of attributes
         
        """ 
        attr_list      = []

        # calculate ifc_objecttype + ifc_objectsubtype 
        ifc_objtyp, ifc_objectsubtype = Select_Basics.set_ifc_default_objectsubtype_by_objecttype(build_ele_list, idx)
        
        #initialise and set the attributes
        if ifc_objtyp == "Ifc_not_applicable":
            attr_list = []  
        elif ifc_objtyp == "IfcReinforcingBar" or ifc_objtyp == "IfcReinforcingMesh":
            #ifc
            attr_list = Select_Basics.create_attribute_list_ifc(ifc_objtyp, ifc_objectsubtype)
        else:
            #ifc
            attr_list = Select_Basics.create_attribute_list_ifc(ifc_objtyp, ifc_objectsubtype)
            #geo
            attr_list = Select_Basics.create_attribute_list_geo(build_ele_list, idx, attr_list)
            
       #stair
        idx = 3
        stair_exist = getattr(build_ele_list[idx],"AreaStinger",None)
        if stair_exist:
            attr_list = Select_Basics.create_attribute_list_stair(build_ele_list, idx, attr_list)

        return attr_list

        
    def set_ifc_default_objectsubtype_by_objecttype(build_ele_list, idx):
    
        #select ifc_objecttype from page            
        build_ele = build_ele_list[idx]  

        ifc_objtyp           = build_ele.IFC_ObjectType.value
        
        if ifc_objtyp == "IfcBeam":
            ret_ifc_objectsubtype = build_ele.IFC_ObjectSubType_IFCBeam_9201.value
            
        elif ifc_objtyp == "IfcBuildingElementPart":
            ret_ifc_objectsubtype = build_ele.IFC_ObjectSubType_IFCBuildingElementPart_9202.value
            
        elif ifc_objtyp == "IfcBuildingElementProxy":
            ret_ifc_objectsubtype = build_ele.IFC_ObjectSubType_IFCBuildingElementProxy_9203.value
            
        elif ifc_objtyp == "IfcChimney":
            ret_ifc_objectsubtype = build_ele.IFC_ObjectSubType_IFCChimney_9204.value
            
        elif ifc_objtyp == "IfcColumn":
            ret_ifc_objectsubtype = build_ele.IFC_ObjectSubType_IFCColum_9205.value
            
        elif ifc_objtyp == "IfcCovering":
            ret_ifc_objectsubtype = build_ele.IFC_ObjectSubType_IFCCovering_9206.value
            
        elif ifc_objtyp == "IfcCurtainWall":
            ret_ifc_objectsubtype = build_ele.IFC_ObjectSubType_IFCCurtainWall_9207.value
            
        elif ifc_objtyp == "IfcDistributionChamberElement":
            ret_ifc_objectsubtype = build_ele.IFC_ObjectSubType_IFCDistributionChamberElement_9208.value
            
        elif ifc_objtyp == "IfcDoor":
            ret_ifc_objectsubtype = build_ele.IFC_ObjectSubType_IFCDoor_9209.value
            
        elif ifc_objtyp == "IfcElementAssembly":
            ret_ifc_objectsubtype = build_ele.IFC_ObjectSubType_IFCElementAssembly_9210.value
            
        elif ifc_objtyp == "IfcFastener":
            ret_ifc_objectsubtype = build_ele.IFC_ObjectSubType_IFCFastener_9211.value
            
        elif ifc_objtyp == "IfcFooting":
            ret_ifc_objectsubtype = build_ele.IFC_ObjectSubType_IFCFooting_9212.value
            
        elif ifc_objtyp == "IfcFurniture":
            ret_ifc_objectsubtype = build_ele.IFC_ObjectSubType_IFCFurniture_9213.value
           
        elif ifc_objtyp == "IfcMechanicalFastener":
            ret_ifc_objectsubtype = build_ele.IFC_ObjectSubType_IFCMechanicalFastener_9214.value
            
        elif ifc_objtyp == "IfcMember":
            ret_ifc_objectsubtype = build_ele.IFC_ObjectSubType_IFCMember_9215.value
          
        elif ifc_objtyp == "IfcOpeningElement":
            ret_ifc_objectsubtype = build_ele.IFC_ObjectSubType_IFCOpeningElement_9216.value
            
        elif ifc_objtyp == "IfcPile":
            ret_ifc_objectsubtype = build_ele.IFC_ObjectSubType_IFCPile_9217.value
            
        elif ifc_objtyp == "IfcPlate":
            ret_ifc_objectsubtype = build_ele.IFC_ObjectSubType_IFCPlate_9218.value
          
        elif ifc_objtyp == "IfcRailing":
            ret_ifc_objectsubtype = build_ele.IFC_ObjectSubType_IFCRailing_9219.value

        elif ifc_objtyp == "IfcRamp":
            ret_ifc_objectsubtype = build_ele.IFC_ObjectSubType_IFCRamp_9220.value
            
        elif ifc_objtyp == "IfcRampFlight":
            ret_ifc_objectsubtype = build_ele.IFC_ObjectSubType_IFCRampFlight_9221.value
             
        elif ifc_objtyp == "IfcReinforcingBar":
            ret_ifc_objectsubtype = build_ele.IFC_ObjectSubType_IFCReinforcingBar_9222.value
            
        elif ifc_objtyp == "IfcReinforcingMesh":
            ret_ifc_objectsubtype = build_ele.IFC_ObjectSubType_IFCReinforcingMesh_9223.value
            
        elif ifc_objtyp == "IfcRoof":
            ret_ifc_objectsubtype = build_ele.IFC_ObjectSubType_IFCRoof_9224.value
            
        elif ifc_objtyp == "IfcShadingDevice":
            ret_ifc_objectsubtype = build_ele.IFC_ObjectSubType_IFCShadingDevice_9225.value
            
        elif ifc_objtyp == "IfcSlab":
            ret_ifc_objectsubtype = build_ele.IFC_ObjectSubType_IFCSlab_9226.value
            
        elif ifc_objtyp == "IfcSpace":
            ret_ifc_objectsubtype = build_ele.IFC_ObjectSubType_IFCSpace_9227.value
            
        elif ifc_objtyp == "IfcStair":
            ret_ifc_objectsubtype = build_ele.IFC_ObjectSubType_IFCStair_9228.value
            
        elif ifc_objtyp == "IfcStairFlight":
            ret_ifc_objectsubtype = build_ele.IFC_ObjectSubType_IFCStairFlight_9229.value
            
        elif ifc_objtyp == "IfcTendon":
            ret_ifc_objectsubtype = build_ele.IFC_ObjectSubType_IFCTendon_9230.value
            
        elif ifc_objtyp == "IfcTransportElement":
            ret_ifc_objectsubtype = build_ele.IFC_ObjectSubType_IFCTransportElement_9231.value
            
        elif ifc_objtyp == "IfcWall":
            ret_ifc_objectsubtype = build_ele.IFC_ObjectSubType_IFCWall_9232.value
            
        elif ifc_objtyp == "IfcWindow":
            ret_ifc_objectsubtype = build_ele.IFC_ObjectSubType_IFCWindow_9233.value
 
        elif ifc_objtyp == "Undefined":
            ret_ifc_objectsubtype = build_ele.IFC_ObjectSubType_IFCUndefined_9250.value
            
        elif ifc_objtyp == "Ifc_not_applicable":
            ret_ifc_objectsubtype = " "
             
        else:
            ret_ifc_objectsubtype = " "
            
        return ifc_objtyp, ret_ifc_objectsubtype
            
        
    def create_attribute_list_ifc(value_ifc,  value_ifc_sub):
        """
        Create an attribute set

        Args:
            value_ifc:      string value IFC-ObjectType
            value_ifc_sub:  string value IFC-ObjectSubType
        Returns:
            attr_list
        """
        #------------------ Define attributes for elements
        attr_list = []       
        attr_list.append(AllplanBaseElements.AttributeString(684, value_ifc))
        attr_list.append(AllplanBaseElements.AttributeString(1444, value_ifc_sub))

        return attr_list   

        
    def create_attribute_list_geo(build_ele_list, idx, attr_list):
        """
        Create an attribute set for geometry values

        Args:
            volumen:      volumen of the body
            surface:      surface of the body
            density:      density of the body
            weight:       weight of the body
        Returns:
            attr_list
        """
        # get attribues from page
        volumen, surface, density, weight  = Select_Basics.get_volume_weight_surface(build_ele_list, idx)
        
        #------------------ Define attributes for elements       
        attr_list.append(AllplanBaseElements.AttributeDouble(223, volumen))
        attr_list.append(AllplanBaseElements.AttributeDouble(722, surface))
        attr_list.append(AllplanBaseElements.AttributeDouble(897, density))
        attr_list.append(AllplanBaseElements.AttributeDouble(721, weight))

        return attr_list


    def create_attribute_list_warped_slabs(build_ele_list, idx, attr_list):
        """
        Create an attribute set for geometry values

        Args:
            angle:          angle in groundview
            präfix_pos_nr:  präfix for posnummer
            pos_nr:         position number
            elem_des:       description for element
        Returns:
            attr_list
        """
        # get attribues from page
        angle, präfix_pos_nr, pos_nr, elem_des, profil_name, span_vec, view_vec  = Select_Basics.get_warepd_slabs_precast_attr(build_ele_list, idx)
        
        #------------------ Define attributes for elements       
        attr_list.append(AllplanBaseElements.AttributeDouble(1930, angle))
        attr_list.append(AllplanBaseElements.AttributeString(1073, präfix_pos_nr))
        attr_list.append(AllplanBaseElements.AttributeInteger(903, pos_nr))
        attr_list.append(AllplanBaseElements.AttributeString(1021, elem_des))
  #      attr_list.append(AllplanBaseElements.AttributeString(36024, profil_name))
        attr_list.append(AllplanBaseElements.AttributeString(36078, profil_name))

        # spannvektor:X,Y,Z
        span_vec_list = span_vec.Values()
        attr_list.append(AllplanBaseElements.AttributeDouble(36079, span_vec_list[0]))
        attr_list.append(AllplanBaseElements.AttributeDouble(36080, span_vec_list[1]))
        attr_list.append(AllplanBaseElements.AttributeDouble(36081, span_vec_list[2]))

        # viewvektor:X,Y,Z
        view_vec_list = view_vec.Values()
        attr_list.append(AllplanBaseElements.AttributeDouble(36082, view_vec_list[0]))
        attr_list.append(AllplanBaseElements.AttributeDouble(36083, view_vec_list[1]))
        attr_list.append(AllplanBaseElements.AttributeDouble(36084, view_vec_list[2]))

        return attr_list  

  
    def create_attribute_set_list(attr_list):
        """
        Set the attribute list for 3D-modeling

        Args:
            attr_list:      attribute list
        Returns:
            AllplanBaseElements.Attributes object filled with attributes
        """
        #------------------ Define attributes for elements
        attr_set_list = []
        attr_set_list.append(AllplanBaseElements.AttributeSet(attr_list))

        attributes = AllplanBaseElements.Attributes(attr_set_list)
        
        return attributes  

        
    def get_volume_weight_surface(build_ele_list, idx = 1):
        """
        Calculate the volume, weight and surface from an polyhedron

        Returns:
            volume, weight and surface
        """

        volumen = build_ele_list[idx].Volume.value / 1000000000.0
        surface = build_ele_list[idx].SurfaceArea.value / 1000000.0
        density = build_ele_list[idx].Density.value
        weight  = build_ele_list[idx].Weight.value 

        return volumen, surface, density, weight
        
        
    def get_stair_areas(build_ele_list, idx = 1):
        """
        Calculate the aresa from an stair

        Returns:
            volume, weight and surface
        """
        #area_stinger = area_stinger / 2. - 1 Wangen
        area_stinger        = build_ele_list[idx].AreaStinger.value / 1000000.0
        
        #landing - left - Podest-Antritt        
        landig_left_area    = build_ele_list[idx].LandigLeftArea.value / 1000000.0
        
        #landing - right - Podest-Austritt
        landig_right_area   = build_ele_list[idx].LandigRightArea.value / 1000000.0
        
        #tread - Trittstufen        
        tread_area          = build_ele_list[idx].TreadArea.value / 1000000.0
        
        #riser - Setzstufen        
        riser_area          = build_ele_list[idx].RiserArea.value / 1000000.0

        #bottom side - Untersicht        
        bottom_side_area    = build_ele_list[idx].BottomSideArea.value / 1000000.0

        return area_stinger, landig_left_area, landig_right_area, tread_area, riser_area, bottom_side_area
        
        
    def get_stair_geo(build_ele_list, idx = 1):
        """
        Calculate the step_count, riser_heigth and step_width

        Returns:
            volume, weight and surface
        """
        #step_count
        step_count   = build_ele_list[idx].StepCount.value
        
        #riser_heigth        
        riser_heigth = build_ele_list[idx].StepHeight.value / 10.
        
        #step_width        
        step_width   = build_ele_list[idx].StepWidth.value / 10.
        
        return step_count, riser_heigth, step_width


    def get_warepd_slabs_precast_attr(build_ele_list, idx = 1):
        """
        Get warped slab attributes for precast

        Returns:
            angle, präfix_pos_nr, pos_nr, elem_des, profil_name
        """
        #angle
        angle   = build_ele_list[idx].SpanAngle.value
        
        #präfix        
        präfix_pos_nr = build_ele_list[idx].MarkNumberText.value
        
        #pos_nr        
        pos_nr   = build_ele_list[idx].MarkNumber.value

        #elem_des        
        elem_des   = build_ele_list[idx].ElemDescription.value

        #profil_name        
        profil_name   = build_ele_list[idx].ProfileName.value

        #profil_name        
        span_vec   = build_ele_list[idx].SpanVec.value

        #profil_name        
        view_vec   = build_ele_list[idx].ViewVec.value
        view_vec = view_vec.Reverse()

        return angle, präfix_pos_nr, pos_nr, elem_des, profil_name, span_vec, view_vec


    def get_warepd_slabs_sync_attr_ws(para_list):
        """
        get warped slabs attributes for synchonization

        Returns:
            UUID, ProfileName, and so on
        """     
        para_list_sync = [] 

        attr_comp_list = ["UUID", "GUIDParent"\
                           "ProfileName", "OverallLengthFromPlacement", "WarpAngle", "SpanAngle", "MarkNumber", "MarkNumberText",\
                           "RecessLengthStartLeft", "RecessLengthStartRight", "RecessLengthEndLeft", "RecessLengthEndRight", \
                           "RecessWidthStartLeft", "RecessWidthStartRight", "RecessWidthEndLeft", "RecessWidthEndRight", \
                           "LeftFlangeWidth", "RightFlangeWidth", \
                           "SpanVec", "OverallWidth", "OverallDepth", "FlangeDepth", "FlangeDraft", "StemBaseWidth", "StemTopWidth", \
                           "FlangeTopFillet", "FlangeBaseFillet", "StemTopFillet", "StemBaseFillet", \
                           "FlangeChamfer", "StemTopChamfer", "StemBaseChamfer", \
                           "BeamOffsetStart", "BeamOffsetEnd", "StemOffsetStartLeft", "StemOffsetStartRight", "StemOffsetEndLeft", "StemOffsetEndRight", \
                           "StemNotchWidthStartLeft","StemNotchWidthStartRight","StemNotchWidthEndLeft","StemNotchWidthEndRight", \
                           "StemNotchHeightStartLeft","StemNotchHeightStartRight","StemNotchHeightEndLeft","StemNotchHeightEndRight", \
                           "StemNotchChamferStartLeft","StemNotchChamferStartRight","StemNotchChamferEndLeft","StemNotchChamferEndRight",\
                           "StemNotchOffsetStartLeft","StemNotchOffsetStartRight","StemNotchOffsetEndLeft","StemNotchOffsetEndRight",\
                           "RightConnectionFixture", "RightConnections", "LeftConnectionFixture", "LeftConnections", "LifterFixture", "Lifters", "StemBearingFixture", "StemBearings", \
                         ]

        for para_indx in para_list:
            para_indx = para_indx.replace("\n","")
            para_indx = para_indx.replace(' ','')

            for _ in attr_comp_list:
                if para_indx.__contains__(_) == True:
                    para_list_sync.append(para_indx.split ("="))

        return para_list_sync


    def get_warepd_slabs_sync_attr_parent_ws(para_list):
        """
        get warped slabs attributes for synchonization

        Returns:
            UUID, ProfileName, and so on
        """     
        para_list_sync = [] 

        attr_comp_list = ["Height", "WidthLeft", "WidthRight",  "WidthLine1", "WidthLine2"
                         ]

        for para_indx in para_list:
            para_indx = para_indx.replace("\n","")
            para_indx = para_indx.replace(' ','')

            for _ in attr_comp_list:
                if para_indx.__contains__(_) == True:
                    para_list_sync.append(para_indx.split ("="))

        return para_list_sync


    def get_warepd_slabs_sync_attr_uws(para_list):
        """
        get warped slabs attributes for synchonization

        Returns:
            UUID, ProfileName, and so on
        """     
        para_list_sync = [] 

        attr_comp_list = ["UUID", "GUIDParent"\
                           "ProfileName", "OverallLengthFromPlacement", "WarpAngle", "SpanAngle", "MarkNumber", "MarkNumberText",\
                           "RecessLengthStartLeft", "RecessLengthStartRight", "RecessLengthEndLeft", "RecessLengthEndRight", \
                           "RecessWidthStartLeft", "RecessWidthStartRight", "RecessWidthEndLeft", "RecessWidthEndRight", \
                           "LeftFlangeWidth", "RightFlangeWidth", \
                           "SpanVec", "OverallWidth", "OverallDepth", "FlangeDepth", "FlangeDraft", "StemBaseWidth", "StemTopWidth", \
                           "FlangeTopFillet", "FlangeBaseFillet", "StemTopFillet", "StemBaseFillet", \
                           "FlangeChamfer", "StemTopChamfer", "StemBaseChamfer", \
                           "BeamOffsetStart", "BeamOffsetEnd", "StemOffsetStartLeft", "StemOffsetStartRight", "StemOffsetEndLeft", "StemOffsetEndRight", \
                           "StemNotchWidthStartLeft","StemNotchWidthStartRight","StemNotchWidthEndLeft","StemNotchWidthEndRight", \
                           "StemNotchHeightStartLeft","StemNotchHeightStartRight","StemNotchHeightEndLeft","StemNotchHeightEndRight", \
                           "StemNotchChamferStartLeft","StemNotchChamferStartRight","StemNotchChamferEndLeft","StemNotchChamferEndRight",\
                           "StemNotchOffsetStartLeft","StemNotchOffsetStartRight","StemNotchOffsetEndLeft","StemNotchOffsetEndRight",\
                           "RightConnectionFixture", "RightConnections", "LeftConnectionFixture", "LeftConnections", "LifterFixture", "Lifters", "StemBearingFixture", "StemBearings", \
                           "Height", "WidthLeft", "WidthRight",  "WidthLine1", "WidthLine2"
                         ]

        for para_indx in para_list:
            para_indx = para_indx.replace("\n","")
            para_indx = para_indx.replace(' ','')

            for _ in attr_comp_list:
                if para_indx.__contains__(_) == True:
                    para_list_sync.append(para_indx.split ("="))

        return para_list_sync


    def create_attribute_list_stair(build_ele_list, idx, attr_list):
        """
        Create an attribute set for geometry values

        Args:
            area_stinger:       area of 1 stinger
            landig_left_area:   area of landing - left
            landig_right_area:  area of landing - right
            tread_area:         area of all treads
            riser_area:         area of all riser
            bottom_side_area:   area of bottom side
            
        Returns:
            attr_list
        """
        # get attribues from page
        area_stinger, landig_left_area, landig_right_area, tread_area, riser_area, bottom_side_area  = Select_Basics.get_stair_areas(build_ele_list, idx)

        #areas       
        attr_list.append(AllplanBaseElements.AttributeDouble(1830, area_stinger))
        attr_list.append(AllplanBaseElements.AttributeDouble(1831, landig_left_area))
        attr_list.append(AllplanBaseElements.AttributeDouble(1832, landig_right_area))
        attr_list.append(AllplanBaseElements.AttributeDouble(1833, tread_area))
        attr_list.append(AllplanBaseElements.AttributeDouble(1834, riser_area))
        attr_list.append(AllplanBaseElements.AttributeDouble(1835, bottom_side_area))
        
        #geo-values
        step_count, riser_heigth, step_width = Select_Basics.get_stair_geo(build_ele_list, idx)
        attr_list.append(AllplanBaseElements.AttributeInteger(88, step_count))
        attr_list.append(AllplanBaseElements.AttributeDouble(89, riser_heigth))
        attr_list.append(AllplanBaseElements.AttributeDouble(90, step_width))
   
        return attr_list
    
  
class Transform_Basics:
    def point2d_2_polyline2d(poin2d):
        """
        make a 2D-polyline

        Args:
            poin2d:  the 2D point list.

        Returns:
            polygon2d:  the 2D polyline.
        """
        polyline2D = AllplanGeo.Polyline2D()

        for indx in poin2d:
            polyline2D += indx

        return polyline2D


    def poly3d_2_poly2d(polygon3D):
        """
        make a 3D-polygon to 2D-polygon

        Args:
            polygon3d:  the 3D polygon.

        Returns:
            polygon2d:  the 2D polygon.
        """
        polygon2d = AllplanGeo.Polygon2D()
        for indx in polygon3D.Points:
            polygon2d += AllplanGeo.Point2D(indx)
   #     for indx in range (0, len(polygon3D)):
   #         polygon2d += AllplanGeo.Point2D(polygon3D(indx))   

        return polygon2d


    def poly3d_2_point2d(polygon3d, dir1 = "X", dir2 = "Y"):
        """
        make from a 3D-polygon a 2D-shape list

        Args:
            polygon3d:  the 3D polygon.
            dir1,dir2:  the searched dimensions

        Returns:
            list2d:     the 2d-list
        """

        list2d = []
        list2d = AllplanGeo.Point2DList() 

        for i_ele in range(0,polygon3d.Count()):
            list2d.append(AllplanGeo.Point2D(eval("polygon3d[i_ele]." + dir1), eval("polygon3d[i_ele]." + dir2)))

        return list2d      
   
     
    def real_len_pnt(dist_pnt, xdir = 1, ydir = 1, zdir = 1):
        """
        calculate the length from [0,0,0] to a point with unit-components - scape diagonal

        Args:
            dist_pnt        target point.
            xdir,ydir,zdir  used plane 

        Returns:
            len_abs:        the length to the point
        """

        len_abs = math.sqrt (xdir * dist_pnt.X ** 2 + ydir * dist_pnt.Y ** 2 + zdir * dist_pnt.Z ** 2)

        return len_abs   


    def split_string_reconvert_point2d(string_value):
        """
        split an Line2D as string and convert it to an Line2D

        Args:
            line_name           name of the Line2D
            string_value        string to reconvert
        Returns:
            line_name:          AllplanGeo.Line2D

            Ersatz:
            start_point1    = ParameterListUtil.get_value(self.element_parameter_list[indx],"StartPoint","point2d")
        """      

        strline = string_value
        strline = strline.replace("Point2D", "")
        strline = strline.replace("(", "")
        strline = strline.replace(")", "")

        var1, var2 = strline.split (",")

        point_name = AllplanGeo.Point2D(float(var1),float(var2))

        return point_name


    def split_string_reconvert_line2d(line_name, string_value):
        """
        split an Line2D as string and convert it to an Line2D

        Args:
            line_name           name of the Line2D
            string_value        string to reconvert
        Returns:
            line_name:          AllplanGeo.Line2D
        """      
        line_name = AllplanGeo.Line2D()

        strline = string_value
        strline = strline.replace("Line2D", "")
        strline = strline.replace("(", "")
        strline = strline.replace(")", "")

        var1, var2, var3, var4 = strline.split (",")

        line_name.SetStartPoint(AllplanGeo.Point2D(float(var1),float(var2)))
        line_name.SetEndPoint(AllplanGeo.Point2D(float(var3),float(var4)))

        return line_name

    def line2D_reduce_4_point2D(line2D, point2D):
        """
        reduce a 2D-line about a 2D-point

        Args:
            line2D              Line2D
            point2D             Point2D
        Returns:
            line2D_new          reduced new AllplanGeo.Line2D
        """      
        line2D_new = AllplanGeo.Line2D()

        line2D_new = AllplanGeo.Line2D((AllplanGeo.Point2D(line2D.StartPoint) - AllplanGeo.Point2D(point2D)),(AllplanGeo.Point2D(line2D.EndPoint) - AllplanGeo.Point2D(point2D)))

        return str(line2D_new)

    def set_points_masterpoint_global_line_line (line):
        """
        Set the masterpoint from one line

        Parameter:  line              Geometry 2D-line
        """
        res_pnt = ( line.StartPoint  + line.EndPoint ) / 2.  

        return res_pnt


    def dist_pnt2D_2_lin2D(line_2d, pnt_2d):
        """
        Calculation-R²: Distance Point <--> Line ==> Intersection Coordinates: is_pnt

        Args:  line_2d              Geometry 2D-line
               pnt_2d               Point 2D
        Returns:
               is_pnt:              Intersection-Point 2D

        """
        apx = line_2d.StartPoint.X
        apy = line_2d.StartPoint.Y
        epx = line_2d.EndPoint.X
        epy = line_2d.EndPoint.Y

        px = pnt_2d.X
        py = pnt_2d.Y

        rx = epx - apx
        ry = epy - apy

        lb = (rx*px + ry*py  -apx*rx - apy*ry ) / (rx**2 + ry**2 )

        osx = apx + lb * rx
        osy = apy + lb * ry

        is_pnt = AllplanGeo.Point2D(osx,osy)

        return is_pnt


    def dist_2_point2D(line2D, point2D):
        """
        reduce a 2D-line about a 2D-point

        Args:
            line2D              Line2D
            point2D             Point2D
        Returns:
            line2D_new          reduced new AllplanGeo.Line2D
        """      
        line2D_new = AllplanGeo.Line2D()

        line2D_new = AllplanGeo.Line2D((AllplanGeo.Point2D(line2D.StartPoint) - AllplanGeo.Point2D(point2D)),(AllplanGeo.Point2D(line2D.EndPoint) - AllplanGeo.Point2D(point2D)))

        return line2D_new


    def set_points_of_intersection_2_lines2d (line1, line2):
        """
        Set the intersection point between two lines

        Parameter:  line1,2          Geometry lines
        Return:     i_pnt1           Intersection-Point
        """

        result, i_pnt1 = AllplanGeo.IntersectionCalculusEx(line1, line2)

        return i_pnt1
        polyhedron = Model_Body.plane_clip_polyhedron(polyhedron, AllplanGeo.Point3D(self.loro_x + loro_bound_points[0].X, self.loro_y + loro_bound_points[0].Y,  self.loro_height), AllplanGeo.Vector3D(- bottomslope, 0. ,- baseline_length),2)


    def set_points_of_intersection_axis3d_plane3d (axis_refpoint3d ,axis_vec_3d, plane_refpoint3d, plane_vec_3d):
        """
        Set the intersection point between axis and plane

        Args:   axis_refpoint3d         referenzpoint axis
                axis_vec_3d             vector axis
                plane_refpoint3d        referenzpoint plane
                vector                  axisvector plane

        Returns:i_pnt1                  intersection point
        """
        eps = 1.0       #?

        #create axis
        axis_line = AllplanGeo.Line3D(axis_refpoint3d, axis_vec_3d)
        axis3d = AllplanGeo.Axis3D(axis_line)
   #     print("axis3d",axis3d)

        #create plane
        plane3d = AllplanGeo.Plane3D(plane_refpoint3d, plane_vec_3d)
    #    print("plane3d",plane3d)

        #intersection
        result, i_pnt1 = AllplanGeo.IntersectionCalculus(axis3d, plane3d, eps)
    #    print("result,i_pnt1",result,i_pnt1)

        return i_pnt1


    def angel_line1_2D_2_line2_2D (line1_2D, line2_2D):
        """
        Calculate the angle bewtween two lines in deg

        Parameter:  line1_2D,2_2D    Geometry lines 2D
        Return:     angle            angle between 2 lines
        """
        winalp1 = AllplanGeo.CalcAngle((line1_2D.StartPoint),(line1_2D.EndPoint)).Deg
        winalp2 = AllplanGeo.CalcAngle((line2_2D.StartPoint),(line2_2D.EndPoint)).Deg + 180

        angle_res = winalp2 - winalp1
        if angle_res > 180.:
            angle_res = angle_res - 180 * int(angle_res / 180)

        return angle_res


    def polyline2d_2_polygon3d (polyline2d):
        """
        Transform Polyline 2D to Polygon 3D

        Parameter:  polyline2d      Polyline 2D
        Return:     polygon3d       Polygon 3D
        """
        polygon3d = AllplanGeo.Polygon3D()
        for elem in range(polyline2d.Count()):
            polygon3d += AllplanGeo.Point3D(polyline2d.GetPoint(elem).X, polyline2d.GetPoint(elem).Y, 0.)

        return polygon3d


    def get_angel_matrix (matrix3d):
        """
        get the angel around x,y,z-axis

        Parameter:  matrix3d                Matrix 3D (4x4)
        Return:     alpha, beta, gamma      Rotation around x-y-z-axis [rad]

        Definition 3D-Matrix: (source: AllplanGeo.Matrix3D)
        3D matrix,
 
        Matrix data organization in memory:
        [0..15] indexes of array values
        0,1,2,  4,5,6,  8,9,10 - rotation, scaling and shrinking
        12,13,14 - translation
 
        0, 1, 2, 3   
        4, 5, 6, 7   
        8, 9, 10,11  
        12,13,14,15 

        Keyword:    Roll-Nick-Gier-Winkel
                
        """
        matrix3d.__getitem__(0)
        matrix3d.__getitem__(1)
        matrix3d.__getitem__(2)
       # matrix3d.__getitem__(3)
        matrix3d.__getitem__(4)
        matrix3d.__getitem__(5)
        matrix3d.__getitem__(6)
        #matrix3d.__getitem__(7)
        matrix3d.__getitem__(8)
        matrix3d.__getitem__(9)
        matrix3d.__getitem__(10)
       # matrix3d.__getitem__(11)
        matrix3d.__getitem__(12)    # translation
        matrix3d.__getitem__(13)    # translation
        matrix3d.__getitem__(14)    # translation
       # matrix3d.__getitem__(15)    

        beta    = math.atan2(- matrix3d.__getitem__(8), math.sqrt( matrix3d.__getitem__(0)**2 + matrix3d.__getitem__(4)**2 ) )
        alpha   = math.atan2(matrix3d.__getitem__(4) / math.cos(beta), matrix3d.__getitem__(0) / math.cos(beta) )
        gamma   = math.atan2(matrix3d.__getitem__(9) /  math.cos(beta), matrix3d.__getitem__(10) / math.cos(beta) )

        return alpha, beta, gamma


    def rot3DPoint (pnt2rotate, angle_a = 0., angle_b = 0., angle_c = 0.):
        from StdReinfShapeBuilder.RotationAngles import RotationAngles
        """
        Rotate a 3D-Point

        Args:
            pnt2rotate  :   3D-point to rotate
            angle_a_b_c :   angel_a_b_c
        Returns:
            rotpnt3D    .   rotated 3D-point
        """

        rot_mat = RotationAngles(angle_a,angle_b,angle_c).get_rotation_matrix()
        rotpnt3D = AllplanGeo.Transform(pnt2rotate, rot_mat)

        return rotpnt3D


    def rot_polyhedron3D (poyhedron3D, angle_a = 0., angle_b = 0., angle_c = 0.):

        from StdReinfShapeBuilder.RotationAngles import RotationAngles
        """
        Rotate a 3D-Point

        Args:
            poyhedron3D :   3D-poyhedron3D to rotate
            angle_a_b_c :   angel_a_b_c in deg
        Returns:
            poyhedron3D    .   rotated 3D-poyhedron3D
        """

        rot_mat = RotationAngles(angle_a,angle_b,angle_c).get_rotation_matrix()
        poyhedron3D = AllplanGeo.Transform(poyhedron3D, rot_mat)

        return poyhedron3D


    def degree_2_length(degree, length_adjacent_leg):

        import math
        """
        calculate in a right triangle the opposite leg

        Args:
            degree              :   angle
            length_adjacent_leg :   calculate lenght
        Returns:
            length              : length for angle
                         |
            degree       |length
            -------------|
            length_adjacent_leg
        """
        rot_angle = AllplanGeo.Angle()
        rot_angle.SetDeg(degree)
 #       length = math.sin(rot_angle) * length_adjacent_leg
        length = math.tan(rot_angle) * length_adjacent_leg

        return length


    def percent_2_degree(percent):
        """
        calculate percent[%] to degree[°]

        Args:
            percent             : sloop
        Returns:
            degree              : angle
        """
        import math
        print("math.atan (percent / 100)",math.atan (percent / 100))
        degree = math.degrees(math.tan (percent / 100) )
        print("degree",degree)

        return degree

###
    def path3d_2_polygon3d(path3d):
        """
        make from a 3D-path a 3D-polygon

        Args:
            path3d:  the 3D path.

        Returns:
            polygon3d:     the 3d-polygon
        """
        # transform path3d_2_polyline3d
        start_poly_line = AllplanGeo.Path3D.DefinitionPoints(path3d) #Polyline3D
        start_pnt = AllplanGeo.Path3D.FirstDefinitionPoint(path3d)
        polygon3d = AllplanGeo.Polygon3D()
        lk = 0
        for elem in start_poly_line:
            polygon3d += elem
            lk += 1
            if lk == AllplanGeo.Polyline3D.LineCount(start_poly_line):
                polygon3d += start_pnt
                break

        return polygon3d

###

    def element_inside_Point3D_in_MinMaxBox (point_grav_global, minmaxbox, angle):
        """
        Is point3d in minmaxbox

        Args:
            point_grav_global :     Point3D    Schwerpunkt-global
            minmaxbox :             MinMaxBox  von local --> global
            angle
        Returns:
            True/False    
        """
        min_val = minmaxbox.Min
        max_val = minmaxbox.Max

        end_point = AllplanGeo.Point2D(Transform_Basics.rot3DPoint(AllplanGeo.Point3D(1000.,0.,0.), 0., 0., angle))

        placement_line = AllplanGeo.Line2D(AllplanGeo.Point2D(), end_point)

        point_minmax_global_min = AllplanGeo.TransformCoord.PointGlobal(placement_line, AllplanGeo.Point2D(min_val))

        point_minmax_global_max = AllplanGeo.TransformCoord.PointGlobal(placement_line, AllplanGeo.Point2D(max_val.X, min_val.Y))

        placement_line = AllplanGeo.Line2D(AllplanGeo.Point2D(point_minmax_global_min), AllplanGeo.Point2D(point_minmax_global_max))

        #placement_line lokale placementline in globalen koordinaten
        point_grav_local = AllplanGeo.TransformCoord.PointLocal(placement_line, AllplanGeo.Point2D(point_grav_global))

        point_grav_local_minmaxbox = AllplanGeo.Point2D(min_val) + point_grav_local

        if min_val.X < point_grav_local_minmaxbox.X and min_val.Y < point_grav_local_minmaxbox.Y  and max_val.X > point_grav_local_minmaxbox.X and max_val.Y > point_grav_local_minmaxbox.Y :
            return True

        return False

#################################

class PP_Interactor_Util:

    def create_text_line_element(self, text_id):
        """
        Create the text line

        Args:
            text_id:  the text_id number.
        """

        text_id_list = [text_id]
        local_str_table, global_str_table = self.build_ele_list[0].get_string_tables()
        dialog_string = Select_Basics.get_choice_by_value(text_id, local_str_table, global_str_table, text_id_list)
        self.coord_input.InitFirstElementInput(AllplanIFW.InputStringConvert(dialog_string))    #only text

    def create_text_line_point(self, text_id):
        """
        Create the text line

        Args:
            text_id:  the text_id number.
        """

        text_id_list = [text_id]
        local_str_table, global_str_table = self.build_ele_list[0].get_string_tables()
        dialog_string = Select_Basics.get_choice_by_value(text_id, local_str_table, global_str_table, text_id_list)
        self.coord_input.InitFirstPointInput(AllplanIFW.InputStringConvert(dialog_string))  #text + coordinates

    def create_text_line_next_point(self, text_id):
        """
        Create the text line

        Args:
            text_id:  the text_id number.
        """

        text_id_list = [text_id]
        local_str_table, global_str_table = self.build_ele_list[0].get_string_tables()
        dialog_string = Select_Basics.get_choice_by_value(text_id, local_str_table, global_str_table, text_id_list)
        self.coord_input.InitNextPointInput(AllplanIFW.InputStringConvert(dialog_string))  #text + next coordinates

    def set_pp_status(self, status_id, idx = 0):
        """
        Set the PP-Status

        Args:
            status_id:  the status number. 0-create / 1-modify
            idx:        page-number in build_ele_list
        """
        self.build_ele_list[idx].PP_Status.value = status_id
        return


    def get_pp_status(self, idx = 0):
        """
        Get the PP-Status

        Args:
            idx:        page-number in build_ele_list

        Return:
            status_id:  the pp status number. 0-create / 1-modify
        """
        status_id = self.build_ele_list[idx].PP_Status.value 
        return status_id

#################################

class PP_Interpret_Util:

    def volume(polyhed):
        """
        Calculate the volume in m³

        Returns:
            Calculated volume
        """
        err, volume, _, _ = AllplanGeo.CalcMass(polyhed)

        if err:
            return 0.0
        return volume

        
    def surface(polyhed):
        """
        Calculate the suface in m²

        Returns:
            Calculated surface
        """
        err,  _, surface_area, _ = AllplanGeo.CalcMass(polyhed)
        if err:
            return 0.0
        return surface_area


    def gravity_point(polyhed):
        """
        Calculate the centre of gravity

        Returns:
            Calculated centre of gravity
        """
        err,  _, _, gravitypoint = AllplanGeo.CalcMass(polyhed)
        if err:
            return 0.0
        return gravitypoint


    def set_volume_weight_surface(self, polyhed, idx = 1):
        """
        Calculate the volume, weight and surface from an polyhedron

        Returns:
            volume, weight and surface
        """

        if polyhed != None:
            # ----volume
            self.build_ele_list[idx].Volume.value = PP_Interpret_Util.volume(polyhed)

            # ----weight
            self.weight = 0 
            self.weight  = self.density * PP_Interpret_Util.volume(polyhed) * self.weightfactor
           
            self.build_ele_list[idx].Weight.value = self.weight

            # ----surface
            self.build_ele_list[idx].SurfaceArea.value = PP_Interpret_Util.surface(polyhed)

            return True

        else:
            return False


    def set_gravity_point(self, polyhed, idx = 1):
        """
        Calculate the gravity_point

        Returns:
            gravity_point
        """
        # ----centre_of_gravity
        if self.viewgravitypoint == True:

            self.x_value_gp = self.y_value_gp = self.z_value_gp = 0.

            GravityPoint = AllplanGeo.Point3D()
            GravityPoint = PP_Interpret_Util.gravity_point(polyhed)
            self.build_ele_list[idx].X_Value_GP.value = GravityPoint.X  
            self.build_ele_list[idx].Y_Value_GP.value = GravityPoint.Y
            self.build_ele_list[idx].Z_Value_GP.value = GravityPoint.Z 

            return PP_Interpret_Util.symbol_3D_Line(self, GravityPoint)


    def set_gravity_point_sync(self, polyhed, idx = 1):
        """
        create the gravity_point for sync-calculation

        Returns:     
        """
        GravityPoint = AllplanGeo.Point3D()
        GravityPoint = PP_Interpret_Util.gravity_point(polyhed)

        self.build_ele_list[idx].Gravity_Point_X.value = GravityPoint.X
        self.build_ele_list[idx].Gravity_Point_Y.value = GravityPoint.Y
        self.build_ele_list[idx].Gravity_Point_Z.value = GravityPoint.Z 
        return 
       

    def set_gravity_point_sync_build_ele_list(self, build_ele_list, idx = 1):
        """
        save the gravity_point for sync-calculation in build_ele_list

        Returns:     
        """
        build_ele_list[idx].Gravity_Point_X.value = self.build_ele_list[idx].Gravity_Point_X.value
        build_ele_list[idx].Gravity_Point_Y.value = self.build_ele_list[idx].Gravity_Point_Y.value
        build_ele_list[idx].Gravity_Point_Z.value = self.build_ele_list[idx].Gravity_Point_Z.value
        return      
                                            

    def symbol_3D_Line(self, location):
        return PP_Interpret_Util.create_line3d(self, location)


    def create_line3d(self, location):
        """
        Create the 3D line
        """

        size = 100.
        if self.symbolsize == 1: size = size * 2
        if self.symbolsize == 2: size = size * 3

        m_model_ele_list_koord = []

        com_prop = AllplanBaseElements.CommonProperties()
        com_prop.GetGlobalProperties()

        line_x = AllplanGeo.Line3D(AllplanGeo.Point3D(location.X - size ,location.Y,location.Z),AllplanGeo.Point3D(location.X + size ,location.Y,location.Z))
        m_model_ele_list_koord.append(AllplanBasisElements.ModelElement3D(com_prop, line_x))

        line_y = AllplanGeo.Line3D(AllplanGeo.Point3D(location.X ,location.Y - size,location.Z),AllplanGeo.Point3D(location.X ,location.Y + size,location.Z))
        m_model_ele_list_koord.append(AllplanBasisElements.ModelElement3D(com_prop, line_y))

        line_z = AllplanGeo.Line3D(AllplanGeo.Point3D(location.X,location.Y,location.Z - size ),AllplanGeo.Point3D(location.X,location.Y,location.Z + size))
        m_model_ele_list_koord.append(AllplanBasisElements.ModelElement3D(com_prop, line_z))

        return m_model_ele_list_koord



#################################

class interpret():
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
        self.m_handle_list    = []
        self.document         = doc
        attr_list             = []

              

    def create(self, build_ele_list, build_ele_composite, expand_util, world_pnt2d, view_proj, last_expanded):
        """
        Create the elements

        Args:
            build_ele:  the building element.

        Returns:
            tuple  with created elements, handles and reinforcement.
        """
        #----------------- import parameter

        self.build_ele_list = build_ele_list
        if self.import_parameter_list(self.build_ele_list) == False:
            return (self.m_model_ele_list, self.m_handle_list)

        build_ele_counter = BuildingElementCounter()


        #----------------- create the elements

 
#----------------- create the elements
        polyhed        = None
        expand         = False
        expand_handles = False
        asso_ref_ele   = None
        ref_pnt        = AllplanGeo.Point3D()
        if self.modeltype1 == 1:          
            reinf_ele_list = []
        
        i_ele = 1
        while i_ele < len(self.build_ele_list):
            build_ele = self.build_ele_list[i_ele]
            if build_ele.script_name[0] == "[" :
                i_ele += 1
                continue
            sub_build_ele_list, handle_index_list = build_ele_composite.get_composite_build_ele_list(i_ele - 1, self.build_ele_list)

            if expand_util:
                expand_loc, expand_handles_loc, ref_pnt_loc, asso_ref_ele_loc, ele_list = build_ele_composite.get_script(i_ele - 1).    \
                                                                expand_create_element(sub_build_ele_list, build_ele_composite, expand_util, world_pnt2d, view_proj, self.document, last_expanded )
                if expand_loc:
                    expand         = True
                    expand_handles = expand_handles_loc
                    ref_pnt        = ref_pnt_loc
                    asso_ref_ele   = asso_ref_ele_loc

                model_ele_list = ele_list[0]

                handle_list = ele_list[1]

            else:

                model_ele_list, handle_list = build_ele_composite.get_script(i_ele - 1).    \
                                                                create_element(sub_build_ele_list,[], self.document)

#
            if not build_ele_composite.is_element_visible(i_ele - 1, self.build_ele_list):
                minmax, err = AllplanGeo.CalcMinMax(model_ele_list[0].GetGeometryObject())

                select_handle = HandleProperties("__SubElementSelect__",
                                                 minmax.GetCenter(),
                                                 AllplanGeo.Point3D(0, 0, 0),
                                                 [("", HandleDirection.z_dir),],
                                                 HandleDirection.z_dir, True, 1.0)

                select_handle.select_state    = True
              
                select_handle.build_ele_index_list = handle_index_list

                self.m_handle_list.append(select_handle)               
                i_ele += 1
                continue
            
            #

            #get the substractiontype
            modelhandling = 0 #default           
            obj = getattr(self.build_ele_list[i_ele],"ModelHandlingType",None)

            if obj:
                modelhandling = obj.value
            #)            
            if modelhandling == 0:


                if polyhed == None:
                    polyhed = model_ele_list[0].GetGeometryObject()

                else:
                    obj = getattr(self.build_ele_list[i_ele],"Subtraction",None)
                    
                    subtract = 0
                    if obj:
                        subtract = obj.value
                          
                    if subtract == 0:
                        err, polyhed = AllplanGeo.MakeUnion(polyhed, model_ele_list[0].GetGeometryObject())

                        if not GeometryValidate.polyhedron(err):
                            return             
                    #
                    else:                
                        err, polyhed = AllplanGeo.MakeSubtraction(polyhed, model_ele_list[0].GetGeometryObject())
                     

                        if not GeometryValidate.polyhedron(err):
                            return 



                                
            i_ele += 1

            #----------------- add the handles from the active page element
            if len(handle_list):
                if build_ele_counter.check_index(build_ele):
                    for handle in handle_list:
                       handle.build_ele_index_list = handle_index_list
                    self.m_handle_list.extend(handle_list)


                #----------------- add the selection handles

                else:
                    minmax, err = AllplanGeo.CalcMinMax(model_ele_list[0].GetGeometryObject())

                    select_handle = HandleProperties("__SubElementSelect__",
                                                     minmax.GetCenter(),
                                                     AllplanGeo.Point3D(0, 0, 0),
                                                     [("", HandleDirection.z_dir),],
                                                     HandleDirection.z_dir, True, 1.0)

                    select_handle.select_state    = True
                  
                    select_handle.build_ele_index_list = handle_index_list

                    self.m_handle_list.append(select_handle)

                    
            if self.modeltype1 == 1:  
                reinf_ele_list.extend(model_ele_list[1:])         
            else:        
                self.m_model_ele_list.extend(model_ele_list[1:])


        if polyhed != None:
            # ----volume-weight-surface
            err = PP_Interpret_Util.set_volume_weight_surface(self, polyhed, 1)

        # ----centre_of_gravity
        gravity_coord_ele_list = PP_Interpret_Util.set_gravity_point(self, polyhed, 1)

        #set the properties
        com_prop = Select_Basics.create_com_prop(self)
         
        #set the surface
        surf_prop = Select_Basics.create_surf_prop(self)

        #set the filling
        sectfill = Select_Basics.create_section_fill(self) 
                     
        # create ifc-attributes
        attr_list = Select_Basics.create_attributes(build_ele_list)

        if self.modeltype1 == 1:  
            elem_fill = AllplanBasisElements.ModelElement3D(com_prop, surf_prop, polyhed)

            if self.sectionfillon == True:
               SectionFill.add_section_filling(elem_fill,sectfill)    
             
        #----------------- Create PythonPart
            if self.viewgravitypoint == True:
                views = [View2D3D ([elem_fill,gravity_coord_ele_list[0],gravity_coord_ele_list[1],gravity_coord_ele_list[2]])]
            else:
                views = [View2D3D ([elem_fill])]
                
                
  #------------------ Append for creation as new Allplan elements
            library_elements = []
 
            pythonpart = PythonPart(self.build_ele_list[0].pyp_file_name,
                                    parameter_list = BuildingElementListService.get_params_list(self.build_ele_list),
                                    hash_value = BuildingElementListService.get_hash(self.build_ele_list),
                                    python_file = self.build_ele_list[0].pyp_file_name,
                                    views = views,
                                    common_props = com_prop,
                                    reinforcement = reinf_ele_list,
                                    attribute_list = attr_list,
                                    library_elements = library_elements)
                                    
            self.m_model_ele_list = pythonpart.create()

            return expand, expand_handles, ref_pnt, asso_ref_ele, ( self.m_model_ele_list, self.m_handle_list )           
            
        else:

            if self.with3dbody != True:
                self.m_model_ele_list.append(AllplanBasisElements.ModelElement3D(com_prop, surf_prop, polyhed))

                if self.sectionfillon == False:
                    sectfill = None    
                SectionFill.add_section_filling_attribute(self.m_model_ele_list[-1],sectfill, attr_list) 

            return expand, expand_handles, ref_pnt, asso_ref_ele, ( self.m_model_ele_list, self.m_handle_list )           


    def import_parameter_list(self, build_ele_list):
        """
        import all parameters from the pallete

        Args:
            build_ele:  the building element.
        """

        #------------------ assign the geometric parameter
        Select_Basics.import_model_values(self, build_ele_list, 1)    

        #------------------ assign the imperial unit parameter
        Select_Basics.alloc_imperial_unit_values(self, build_ele_list)

        #------------------ assign the style parameter
        Select_Basics.import_design_values(self, build_ele_list, 2)    

         #------------------ assign the filling parameter
        Select_Basics.import_filling_values(self, build_ele_list, 2)    
      
         
###########################################################
class Interpret_DT():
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
        self.m_handle_list    = []
        self.document         = doc
        attr_list             = []

              

    def create(self, build_ele_list, build_ele_composite, expand_util, world_pnt2d, view_proj, last_expanded):
        """
        Create the elements

        Args:
            build_ele:  the building element.

        Returns:
            tuple  with created elements, handles and reinforcement.
        """
        #----------------- import parameter

        self.build_ele_list = build_ele_list
        if self.import_parameter_list(self.build_ele_list) == False:
            return (self.m_model_ele_list, self.m_handle_list)

        build_ele_counter = BuildingElementCounter()


        #----------------- create the elements

 
#----------------- create the elements
        polyhed        = None
        expand         = False
        expand_handles = False
        asso_ref_ele   = None
        ref_pnt        = AllplanGeo.Point3D()

        if self.modeltype1 == 1:    # PP
            reinf_ele_list = []
            library_list   = []

        i_ele = 1
        while i_ele < len(self.build_ele_list):
            build_ele = self.build_ele_list[i_ele]
            if build_ele.script_name[0] == "[" :
                i_ele += 1
                continue
            sub_build_ele_list, handle_index_list = build_ele_composite.get_composite_build_ele_list(i_ele - 1, self.build_ele_list)
            if expand_util:
                expand_loc, expand_handles_loc, ref_pnt_loc, asso_ref_ele_loc, ele_list = build_ele_composite.get_script(i_ele - 1).    \
                                                                expand_create_element(sub_build_ele_list, build_ele_composite, expand_util, world_pnt2d, view_proj, self.document, last_expanded )
                if expand_loc:
                    expand         = True
                    expand_handles = expand_handles_loc
                    ref_pnt        = ref_pnt_loc
                    asso_ref_ele   = asso_ref_ele_loc

                model_ele_list = ele_list[0]
                handle_list = ele_list[1]

            else:
                model_ele_list, handle_list = build_ele_composite.get_script(i_ele - 1).    \
                                                                create_element(sub_build_ele_list,[], self.document)

#
            if not build_ele_composite.is_element_visible(i_ele - 1, self.build_ele_list):
                minmax, err = AllplanGeo.CalcMinMax(model_ele_list[0].GetGeometryObject())

                select_handle = HandleProperties("__SubElementSelect__",
                                                 minmax.GetCenter(),
                                                 AllplanGeo.Point3D(0, 0, 0),
                                                 [("", HandleDirection.z_dir),],
                                                 HandleDirection.z_dir, True, 1.0)

                select_handle.select_state    = True
              
                select_handle.build_ele_index_list = handle_index_list

                self.m_handle_list.append(select_handle)               
                i_ele += 1
                continue
            
            #

            #get the substractiontype
            modelhandling = 0 #default           
            obj = getattr(self.build_ele_list[i_ele],"ModelHandlingType",None)

            if obj:
                modelhandling = obj.value
            #)            
            if modelhandling == 0:


                if polyhed == None:
                    polyhed = model_ele_list[0].GetGeometryObject()

                else:
                    obj = getattr(self.build_ele_list[i_ele],"Subtraction",None)
                    
                    subtract = 0
                    if obj:
                        subtract = obj.value
                          
                    if subtract == 0:
                        err, polyhed = AllplanGeo.MakeUnion(polyhed, model_ele_list[0].GetGeometryObject())

                        if not GeometryValidate.polyhedron(err):
                            return             
                    #
                    else:                
                        err, polyhed = AllplanGeo.MakeSubtraction(polyhed, model_ele_list[0].GetGeometryObject())
                     

                        if not GeometryValidate.polyhedron(err):
                            return 



                                
            i_ele += 1

            #----------------- add the handles from the active page element
            if len(handle_list):
                if build_ele_counter.check_index(build_ele):
                    for handle in handle_list:
                       handle.build_ele_index_list = handle_index_list
                    self.m_handle_list.extend(handle_list)


                #----------------- add the selection handles

                else:
                    minmax, err = AllplanGeo.CalcMinMax(model_ele_list[0].GetGeometryObject())

                    select_handle = HandleProperties("__SubElementSelect__",
                                                     minmax.GetCenter(),
                                                     AllplanGeo.Point3D(0, 0, 0),
                                                     [("", HandleDirection.z_dir),],
                                                     HandleDirection.z_dir, True, 1.0)

                    select_handle.select_state    = True
                  
                    select_handle.build_ele_index_list = handle_index_list

                    self.m_handle_list.append(select_handle)

            # check the model_ele_list as to content
            adress_model_ele_list = Select_Elements.scan_model_ele_list(model_ele_list)
  #          print("adress_model_ele_list",adress_model_ele_list)
            if self.modeltype1 == 1:  # PP
                if len(adress_model_ele_list[1]) > 0:   # BarPlacement - 1
                    for _ in adress_model_ele_list[1]:
                        reinf_ele_list.extend(model_ele_list[_:_ + 1]) 
                if len(adress_model_ele_list[2]) > 0:   # MeshPlacement - 2
                    for _ in adress_model_ele_list[2]:
                        reinf_ele_list.extend(model_ele_list[_:_ + 1])  
                if len(adress_model_ele_list[4]) > 0:   # PlaneMeshPlacement - 4
                    for _ in adress_model_ele_list[4]:
                        reinf_ele_list.extend(model_ele_list[_:_ + 1]) 

                if len(adress_model_ele_list[3]) > 0:   # LibraryElement - 3                        
                    for _ in adress_model_ele_list[3]:
                        library_list.extend(model_ele_list[_:_ + 1])                           
            else: #3D
                if len(adress_model_ele_list[1]) > 0:   # BarPlacement - 1
                    for _ in adress_model_ele_list[1]:
                        self.m_model_ele_list.extend(model_ele_list[_:_ + 1]) 
                if len(adress_model_ele_list[2]) > 0:   # MeshPlacement - 2
                    for _ in adress_model_ele_list[2]:
                        self.m_model_ele_list.extend(model_ele_list[_:_ + 1])  
                if len(adress_model_ele_list[4]) > 0:   # PlaneMeshPlacement - 4
                    for _ in adress_model_ele_list[4]:
                        self.reinf_ele_list.extend(model_ele_list[_:_ + 1])
                if len(adress_model_ele_list[3]) > 0:   # LibraryElement - 3                        
                    for _ in adress_model_ele_list[3]:
                        self.m_model_ele_list.extend(model_ele_list[_:_ + 1])                           



        if polyhed != None:
            # ----volume-weight-surface
            err = PP_Interpret_Util.set_volume_weight_surface(self, polyhed, 1)

        # ----centre_of_gravity
        gravity_coord_ele_list = PP_Interpret_Util.set_gravity_point(self, polyhed, 1)

        #set the properties
        com_prop = Select_Basics.create_com_prop(self)
         
        #set the surface
        surf_prop               = AllplanBasisElements.TextureDefinition(self.texturedef)      

        sectfill = Select_Basics.create_section_fill(self) 
                     
        # create ifc-attributes
        attr_list = Select_Basics.create_attributes(build_ele_list)

        if self.modeltype1 == 1:  # PP
            elem_fill = AllplanBasisElements.ModelElement3D(com_prop, surf_prop, polyhed)
            
            if self.sectionfillon == True:
               SectionFill.add_section_filling(elem_fill,sectfill)    
               
        #----------------- Create PythonPart
            if self.viewgravitypoint == True:
                views = [View2D3D ([elem_fill,gravity_coord_ele_list[0],gravity_coord_ele_list[1],gravity_coord_ele_list[2]])]
            else:
                views = [View2D3D ([elem_fill])]
                
  #          print("reinf_ele_list",reinf_ele_list)
  #------------------ Append for creation as new Allplan elements
            pythonpart = PythonPart(self.build_ele_list[0].pyp_file_name,
                                    parameter_list = BuildingElementListService.get_params_list(self.build_ele_list),
                                    hash_value = BuildingElementListService.get_hash(self.build_ele_list),
                                    python_file = self.build_ele_list[0].pyp_file_name,
                                    views = views,
                                    common_props = com_prop,
                                    reinforcement = reinf_ele_list,
                                    attribute_list = attr_list,
                                    library_elements = library_list)
                                    
            self.m_model_ele_list = pythonpart.create()

            return expand, expand_handles, ref_pnt, asso_ref_ele, ( self.m_model_ele_list, self.m_handle_list )           
            
        else:

            if self.with3dbody != True:
                #view 3D-Body
                if len(adress_model_ele_list[0]) > 0:   # ModelElement3D - 0
                    for _ in adress_model_ele_list[0]:
                        self.m_model_ele_list.extend(model_ele_list[_:_ + 1]) 

                if self.sectionfillon == False:
                    sectfill = None    
                SectionFill.add_section_filling_attribute(self.m_model_ele_list[-1],sectfill, attr_list) 


            return expand, expand_handles, ref_pnt, asso_ref_ele, ( self.m_model_ele_list, self.m_handle_list )           


    def import_parameter_list(self, build_ele_list):
        """
        import all parameters from the pallete

        Args:
            build_ele:  the building element.
        """

        #------------------ assign the geometric parameter
        Select_Basics.import_model_values(self, build_ele_list, 1)    

        #------------------ assign the imperial unit parameter
        Select_Basics.alloc_imperial_unit_values(self, build_ele_list)

        #------------------ assign the style parameter
        Select_Basics.import_design_values(self, build_ele_list, 2)    

         #------------------ assign the filling parameter
        Select_Basics.import_filling_values(self, build_ele_list, 2)    
      
         
###########################################################
class PP_Editor_PreView():
    """
    Definition of class PP_Editor_Interactor
    """
    def __init__(self,doc):
        """
        Initialization of class PP_Editor_Interactor

        Args:
            coord_input:        coordinate input
            pyp_path:           path of the pyp file
            str_table_service:  string table service
        """
        self.m_model_ele_list           = []
        self.modeltype1                 = 0    
         

    def import_parameter_list( self, build_ele_list):

        """
        import all parameters from the pallete

        Args:
            build_ele:  the building element.
        """  
        self.build_ele_list = build_ele_list     
        Select_Basics.alloc_design_values(self, 0) 

######################################


class Select_Elements():

    def scan_model_ele_list(model_ele_list):
        """
        search in the model_ele_list for content
        liststructure with adresses from content

        # search direction:
        1. ModelElement3D
        2. BarPlacement
        3. MeshPlacement
        4. LibraryElement
        5. PlaneMeshPlacement
        
        Args:
            model_ele_list:         the model_ele_list 
            adress_model_ele_list:  the adress_model_ele_list 
        """ 
 #       print("model_ele_list",model_ele_list)
        adress_model_ele_list = [],[],[],[],[]   # 5 Unterlisten
        # 0.    ModelElement3D
        # 1.    BarPlacement
        # 2.    MeshPlacement
        # 3.    LibraryElement
        # 4.    PlaneMeshPlacement

        #find the content
        for ipart in range(len(model_ele_list)):
                test = model_ele_list[ipart].__str__()
                
                if test.count("ModelElement3D") > 0:
                    adress_model_ele_list[0].append(ipart)

                elif test.count("BarPlacement") > 0:
                    adress_model_ele_list[1].append(ipart)

                elif test.count("MeshPlacement") > 0:
                    adress_model_ele_list[2].append(ipart)
                  
                elif test.count("LibraryElement") > 0:
                    adress_model_ele_list[3].append(ipart)

                elif test.count("PlaneMeshPlacement") > 0:
                    adress_model_ele_list[3].append(ipart)
                    

        return adress_model_ele_list


    def scan_list_doubling(check_list, iken = 0):
        """
        search in the list for double elements(dictionary)
               
        Args:
            check_list:         the list to check 
            iken:               0-dictionary/ 1-list
        Returns:
            double_list         list with double elements
        """ 

        if iken == 0:
            red_list = list(dict(check_list))   #reduziertes dict; nur 1. Glied; bei liste : list(set(check_list))
        else:
            red_list = list(set(check_list))   #reduziertes dict; nur 1. Glied; bei liste : list(set(check_list))

 #       red_list = list(dict(check_list))   #reduziertes dict; nur 1. Glied; bei liste : list(set(check_list))

        double_list = []

        for _ in check_list:
            for __ in red_list:
                if _.__contains__(__) == True:
                    double_list.append(_)# _ --> ausgabe checklist / __ --> ausgabe redlist

        return double_list, red_list



class Model_Body:

    def create_polyhedron_box_2_points(point1_3d, point2_3d):
        """
        create a polyhedron box by 2 points 
        """
        #create the polyhedron
        polyhedron = AllplanGeo.Polyhedron3D.CreateCuboid(point1_3d, point2_3d)

        return polyhedron


    def create_cylinder(cylinder_refpoint3d, radius, height):
        """
        Create the 3D cylinder
        """
        cylinder = AllplanGeo.Cylinder3D(          
                        AllplanGeo.AxisPlacement3D(cylinder_refpoint3d,                                          
                                                   AllplanGeo.Vector3D(1, 0, 0),
                                                   AllplanGeo.Vector3D(0, 0, 1)),                                            
                                                   radius, radius,
                                                   AllplanGeo.Point3D(0, 0, height))  
             
        #create the final polyhedron                                          
        err, polyhedron = AllplanGeo.CreatePolyhedron(cylinder,20)  
                             
        return err, polyhedron


    def plane_clip_polyhedron(polyhedron, plane_refpoint3d, plan_vec_3d, return_body = 1):
        """
        clip a polyhedron by plane
               
        Args:
            polyhedron:     polyhedron
            ref_point3d:    referenzpoint plane
            vec_3d:         plane vector
        Returns:
            polyhedron      polyhedron
        """ 
        #create plane
#        print("plan_vec_3d",plan_vec_3d)
        plane = AllplanGeo.Plane3D(plane_refpoint3d, plan_vec_3d)
 #       print("plane_clip_polyhedron-plane",plane)
        #clip polyhedron by plane
        polyhedron = AllplanGeo.CutPolyhedronWithPlane(polyhedron, plane)

        if not polyhedron[0]:
            return False

        if return_body == 1:
            return polyhedron[1]
        else:
            return polyhedron[2]

    def plane_3d_points_clip_polyhedron(polyhedron, plane_point1, plane_point2, plane_point3, return_body = 1):
        """
        clip a polyhedron by plane
               
        Args:
            polyhedron:     polyhedron
            ref_point3d:    referenzpoint plane
            vec_3d:         plane vector
        Returns:
            polyhedron      polyhedron
        """ 
        #create plane
      #  print("plane_point1",plane_point1,plane_point2,plane_point3)
        plane = AllplanGeo.Plane3D(plane_point1, plane_point2, plane_point3)
      #  print("plane",plane)
        #clip polyhedron by plane
        polyhedron = AllplanGeo.CutPolyhedronWithPlane(polyhedron, plane)

        if not polyhedron[0]:
            return False

        if return_body == 1:
            return polyhedron[1]
        else:
            return polyhedron[2]


#########
# create bodys
#########

