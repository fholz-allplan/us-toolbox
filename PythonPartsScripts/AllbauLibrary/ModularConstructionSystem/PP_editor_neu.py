"""
Script for PP_interpreter.py
"""

import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_IFW_Input as AllplanIFW
import NemAll_Python_Reinforcement as AllplanReinf

from  .PP_Interpret_Basics import interpret
from  .PP_Interpret_Basics import Select_Basics

from BuildingElementPaletteService import BuildingElementPaletteService
from BuildingElementService import BuildingElementService

import xml.etree.ElementTree as ElementTree
import xml.dom.minidom
import NemAll_Python_AllplanSettings as AllplanSettings

from tkinter import Tk
from tkinter import filedialog


print('Load PP_editor_neu.py')

    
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
 

def create_element(build_ele, doc):

    """
    Creation of element (only necessary for the library preview)

    Args:
        build_ele: the building element.
        doc:       input document
    """

    del build_ele

    build_ele_service          = BuildingElementService()

    pyp_path_etc = AllplanSettings.AllplanPaths.GetEtcPath() + "Library\\PythonParts\\PP-Editor"
    palette_name = "Binder-Example-Typ02.pypsub"  

    result, _,build_ele_list, _,build_ele_composite, _, _ = \
        build_ele_service.read_data_from_pyp(pyp_path_etc + "\\" + palette_name,
                                            None, False, None)
        
  
    PP_Editor_PreView(doc).import_parameter_list(build_ele_list)
    
    element = interpret(doc)
    _ , _ , _ ,_ , element = interpret(doc).create(build_ele_list, build_ele_composite, None, None, None, None)

    return element


def create_interactor(coord_input, pyp_path, str_table_service):
    """
    Create the interactor

    Args:
        coord_input:        coordinate input
        pyp_path:           path of the pyp file
        str_table_service:  string table service
    """

    return PP_Editor_Interactor(coord_input, pyp_path, str_table_service)


class PP_Editor_Interactor():
    """
    Definition of class PP_Editor_Interactor
    """
    def __init__(self, coord_input, pyp_path, str_table_service):
        """
        Initialization of class PP_Editor_Interactor

        Args:
            coord_input:        coordinate input
            pyp_path:           path of the pyp file
            str_table_service:  string table service
        """

        self.coord_input                = coord_input
        self.pyp_path                   = pyp_path
        self.str_table_service          = str_table_service
        self.first_point                = AllplanGeo.Point3D()
        self.m_model_ele_list           = []
        self.m_model_ele_list_prev      = []
        self.m_model_ele_list_koord     = []
        self.build_ele_service          = BuildingElementService()
        self.palette_service            = None
        self.input_event                = 0
        self.palette_input              = False
        self.refpoint                   = False
        self.baseelement_xml            = False
        self.input_pnt                  = False
        self.refresh_palette_comp       = False
        self.refresh_palette_save       = False
        self.draw_refpnt                = False
        self.column_dim_list            = []
        self.column_local_refpkt_list   = []
        self.column_offset_refpkt_list  = []
        self.column_length              = 0
        self.column_width               = 0
        self.beam_length                = 0
        self.beam_width                 = 0
        self.referenz_pnt               = AllplanGeo.Point3D()
        self.referenz_pnt_head          = AllplanGeo.Point3D()
        self.referenz_pnt_head_tmp      = AllplanGeo.Point3D()
        self.referenz_pnt_corb          = AllplanGeo.Point3D()
        self.referenz_pnt_corb_tmp      = AllplanGeo.Point3D()
        self.referenz_pnt_column        = AllplanGeo.Point3D()
        self.referenz_pnt_column_tmp    = AllplanGeo.Point3D()
        self.columnposition_xml         = 1013 
        self.pp_editor_path             = ""
        self.baseelementevent_id        = 0

        #buttons enable - 
        # - for column
        self.enable_found          = True
        self.enable_head           = True
        self.enable_corbel         = True
        self.enable_column         = True
        self.enable_recess         = True

        self.document = None
        self.m_handle_list = []

#       element-values: material-id
        self.xml_colmat_nr           = 0    
        self.xml_foundmat_nr         = 0    
        self.xml_corbelmat_nr        = 0 
        self.xml_cantlilevermat_nr   = 0 
        self.xml_stairmat_nr         = 0 
        self.xml_landingmat_nr       = 0 
        self.xml_pi_platesmat_nr     = 0 
        self.xml_blockfoundmat_nr    = 0 
        self.xml_recess_nr           = 0 
           

        self.show_palette("Editor_Base_RefPoint.pal")

        if self.draw_refpnt == False:
            text_id_list = [9001]
            local_str_table, global_str_table = self.build_ele_list[0].get_string_tables()
            dialog_string = Select_Basics.get_choice_by_value(9001, local_str_table, global_str_table, text_id_list)
            self.coord_input.InitFirstPointInput(AllplanIFW.InputStringConvert(dialog_string))
            
    
    def volume(self,polyhed):
        """
        Calculate the volume in m³

        Returns:
            Calculated volume
        """

        err, volume, _, _ = AllplanGeo.CalcMass(polyhed)
        if err:
            return 0.0

        return volume 

    def surface(self,polyhed):
        """
        Calculate the volume in m²

        Returns:
            Calculated surface
        """

        err,  _, surface_area, _ = AllplanGeo.CalcMass(polyhed)
        if err:
            return 0.0

        return surface_area 

    def gravity_point(self,polyhed):
        """
        Calculate the centre of gravity

        Returns:
            Calculated centre of gravity
        """

        err,  _, _, gravitypoint = AllplanGeo.CalcMass(polyhed)
        if err:
            return 0.0

        return gravitypoint

    def symbol_3D_Line(self, location):
        """
        Place the 3D-symbol
        """
        self.create_line3d(location)
      
    def create_line3d(self, location):
        """
        Create the 3D line
        """

        size = 100.
#        if self.symbolsize == 1: size = size * 2
#        if self.symbolsize == 2: size = size * 3
    
        com_prop = AllplanBaseElements.CommonProperties()
        com_prop.GetGlobalProperties()


        self.line_x = AllplanGeo.Line3D(AllplanGeo.Point3D(location.X - size ,location.Y,location.Z),AllplanGeo.Point3D(location.X + size ,location.Y,location.Z))
        self.m_model_ele_list.append(AllplanBasisElements.ModelElement3D(com_prop, self.line_x))

        self.line_y = AllplanGeo.Line3D(AllplanGeo.Point3D(location.X ,location.Y - size,location.Z),AllplanGeo.Point3D(location.X ,location.Y + size,location.Z))
        self.m_model_ele_list.append(AllplanBasisElements.ModelElement3D(com_prop, self.line_y))

        self.line_z = AllplanGeo.Line3D(AllplanGeo.Point3D(location.X,location.Y,location.Z - size ),AllplanGeo.Point3D(location.X,location.Y,location.Z + size))
        self.m_model_ele_list.append(AllplanBasisElements.ModelElement3D(com_prop, self.line_z))
 
        self.m_model_ele_list_koord.extend(self.m_model_ele_list)   
              

    def show_palette(self, palette_name):
        """
        Show the palette

        Args:
            palette_name:   File name of the palette
        """
                        
        if self.palette_service:
            self.palette_service.close_palette()

        result, self.build_ele_script, self.build_ele_list, self.control_props_list,    \
            self.build_ele_composite, part_name, self.file_name = \
            self.build_ele_service.read_data_from_pyp(self.pyp_path + "\\" + palette_name,
                                                      self.str_table_service.str_table, False,
                                                      self.str_table_service.material_str_table)    
                                                          
        #refresh complement pages with new values from superior pages
        if self.refresh_palette_comp == True:
            self.set_design_values()
            if palette_name == "Column_Geo_Head_Editor.pypsub":    
                idx = 3
                text_id_list = [1001,1002,1003,1004]
                local_str_table, global_str_table = self.build_ele_list[idx].get_string_tables()
                local_number = self.build_ele_list[idx].Ret_Type.value + 1000
                columnheadname = Select_Basics.get_choice_by_value(local_number, local_str_table, global_str_table, text_id_list)
                self.build_ele_list[3].Column_head_type.value = columnheadname

            if palette_name == "Column_Geo_Corbel_Editor.pypsub":    
                idx = 3
                text_id_list = [1026,1027,1028,1029]
                local_str_table, global_str_table = self.build_ele_list[idx].get_string_tables()
                local_number = self.build_ele_list[idx].Corb_Type.value + 1025
                corbeltype = Select_Basics.get_choice_by_value(local_number, local_str_table, global_str_table, text_id_list)
                self.build_ele_list[3].CorbelType.value = corbeltype

            self.refresh_palette_comp = False

        # set the enable-values for the palette
        if palette_name == "Editor_Complement_Element_Column.pal":
               #foundation
                self.build_ele_list[0].Enable_Found.value = self.enable_found
                #column
                self.build_ele_list[0].Enable_Column.value  = self.enable_column
                #corbel
                self.build_ele_list[0].Enable_Corbel.value  = self.enable_corbel
                #head
                self.build_ele_list[0].Enable_Head.value  = self.enable_head
                #recess
                self.build_ele_list[0].Enable_Recess.value  = self.enable_recess

        # set the enable-values for the palette
        if palette_name == "Editor_Complement_Element_Binder.pal":
                #recess
                self.build_ele_list[0].Enable_Recess.value  = self.enable_recess

        # set the enable-values for the palette
        if palette_name == "Editor_Complement_Element_Beam.pal":
                #corbel
                self.build_ele_list[0].Enable_Corbel.value  = self.enable_corbel
                #recess
                self.build_ele_list[0].Enable_Recess.value  = self.enable_recess

        # set the enable-values for the palette
        if palette_name == "Editor_Complement_Element_Stair.pal":
                #recess
                self.build_ele_list[0].Enable_Recess.value  = self.enable_recess

        # set the enable-values for the palette
        if palette_name == "Editor_Complement_Element_Landing.pal":
                #recess
                self.build_ele_list[0].Enable_Recess.value  = self.enable_recess

        # set the enable-values for the palette
        if palette_name == "Editor_Complement_Element_Pi_plates.pal":
                #recess
                self.build_ele_list[0].Enable_Recess.value  = self.enable_recess

        # set the enable-values for the palette
        if palette_name == "Editor_Complement_Element_Blockfound.pal":
                #recess
                self.build_ele_list[0].Enable_Recess.value  = self.enable_recess

        if not result:
            return

        self.palette_service = BuildingElementPaletteService(self.build_ele_list, self.build_ele_composite,
                                                             self.build_ele_script,
                                                             self.control_props_list, self.file_name)

        self.palette_service.show_palette(part_name)


    def modify_element_property(self, page, name, value):
        """
        Modify property of element

        Args:
            page:   the page of the property
            name:   the name of the property.
            value:  new value for property.
        """
        update_palette = self.palette_service.modify_element_property(page, name, value)

        # Klick in Palette abfangen:
        #modelling
        if page == 0 and name == "ModelType1" and (value == 0 or value == 1 or value == 2):
            if update_palette:
                self.palette_service.update_palette(page, True)
                self.draw_preview(self.input_pnt)
            return

        if page == 0 and name == "WithReinforcement":
            if update_palette == True:
                self.palette_service.update_palette(page, True)

                if self.input_pnt:
                    self.draw_preview(self.input_pnt)
            return
#
        if page == 0 and name == "SectionFilling":
            self.design_event(page, name, value)
       
#
        if page == 1 and name == "LandingWidth":
            self.build_ele_list[3].LandingWidthIn.value       = self.build_ele_list[3].LandingWidth.value
            self.build_ele_list[3].LandingWidthOut.value      = self.build_ele_list[3].LandingWidth.value
            self.build_ele_list[3].LandingWidthEye.value      = self.build_ele_list[3].LandingWidth.value   

        #column
        if self.input_event == 1002:
            self.column_event(page, name, value)

        #corbel
        if self.input_event == 1101:
            self.corbel_event(page, name, value)

        #head
        if self.input_event == 1401:
            self.head_event(page, name, value)

        #stair
        if self.input_event == 4001:
            if update_palette == True:
                self.palette_service.update_palette(page, True) # wenn Absturz: True! 
                if self.input_pnt:
                    self.draw_preview(self.input_pnt)

        #landing
        if self.input_event == 5001:
            if update_palette == True:
                self.palette_service.update_palette(page, True) # wenn Absturz: True! 
                if self.input_pnt:
                    self.draw_preview(self.input_pnt)

        #pi_plate
        if self.input_event == 6001:
            if update_palette == True:
                self.palette_service.update_palette(page, True) # wenn Absturz: True! 
                if self.input_pnt:
                    self.draw_preview(self.input_pnt)

        #blockfoundation
        if self.input_event == 7001:
            if update_palette == True:
                self.palette_service.update_palette(page, True) # wenn Absturz: True! 
                if self.input_pnt:
                    self.draw_preview(self.input_pnt)

        #recess
        if self.input_event == 1201:
            if name == "ModelType":
                self.palette_service.update_palette(page, False)

                if self.input_pnt:
                    self.draw_preview(self.input_pnt)
                return True


        # draw for the rest
        if update_palette:
            self.palette_service.update_palette(-1, False)

        self.draw_preview(self.input_pnt)
   

    def on_control_event(self, event_id):
        """
        On control event

        Args:
            event_id: event id of control.
        """

#       base elements
        if event_id == 1001:
            self.baseelementevent_id = 1001
            self.show_palette("Column_Geo_Body_Editor.pypsub")

        elif event_id == 2001:
            self.baseelementevent_id = 2001
            self.show_palette("Binder_Geo_Body_Editor.pypsub")

        elif event_id == 3001:
            self.baseelementevent_id = 3001
            self.show_palette("Beam_Geo_Body_Editor.pypsub")

        elif event_id == 4001:
            self.baseelementevent_id = 4001
            self.show_palette("FlightStair_Geo_Body_Editor.pypsub")

        elif event_id == 5001:
            self.baseelementevent_id = 5001
            self.show_palette("Landing_Geo_Body_Editor.pypsub")

        elif event_id == 6001:
            self.baseelementevent_id = 6001
            self.show_palette("Pi_Plates_Geo_Body_Editor.pypsub")

        elif event_id == 7001:
            self.baseelementevent_id = 7001
            self.show_palette("BlockFound_Geo_Body_Editor.pypsub")

#       complement elements: for column
        elif event_id == 1301:      #foundation
            self.refresh_palette_comp = True
            self.show_palette("Column_Geo_Found_Editor.pypsub")


        elif event_id == 1002:      #column                   
            #values from column --> for column
            level_x = 0
            level_y = 0 
            level_z = 0

            #
            self.referenz_pnt_column_tmp   = AllplanGeo.Point3D(self.referenz_pnt_column)
            #
            for icount in range (2, len(self.column_dim_list) , 3):
                level_z = level_z + self.column_dim_list[icount]

                self.column_length = self.column_dim_list[(icount - 2)]
                self.column_width = self.column_dim_list[(icount - 1)]

                level_x = level_x + self.column_local_refpkt_list[icount - 2]
                level_y = level_y + self.column_local_refpkt_list[icount - 1]

                level_x = level_x + self.column_offset_refpkt_list[icount - 2]
                level_y = level_y + self.column_offset_refpkt_list[icount - 1]
 

            self.referenz_pnt_column_tmp.X    = self.referenz_pnt_column_tmp.X + level_x
            self.referenz_pnt_column_tmp.Y    = self.referenz_pnt_column_tmp.Y + level_y

            self.referenz_pnt_column_tmp.Z  = level_z

            self.refresh_palette_comp = True
            self.show_palette("Column_Geo_Body_Editor_Comp.pypsub")


        elif event_id == 1101:      #corbel
            self.refresh_palette_comp = True
            self.show_palette("Column_Geo_Corbel_Editor.pypsub")

            #values from column --> for corbel-page
            self.build_ele_list[4].Column_Length.value = self.column_length
            self.build_ele_list[4].Column_Width.value  = self.column_width

        elif event_id == 1401:      #head
            #values from column --> for head
            level_x = 0
            level_y = 0 
            level_z = 0    
                           
            for icount in range (2, len(self.column_dim_list) , 3):
                level_z = level_z + self.column_dim_list[icount]

                self.column_length = self.column_dim_list[(icount - 2)]
                self.column_width = self.column_dim_list[(icount - 1)]

                level_x = level_x + self.column_local_refpkt_list[icount - 2]
                level_y = level_y + self.column_local_refpkt_list[icount - 1]

                level_x = level_x + self.column_offset_refpkt_list[icount - 2]
                level_y = level_y + self.column_offset_refpkt_list[icount - 1]

            self.referenz_pnt_head_tmp.X    = self.referenz_pnt_head.X + level_x
            self.referenz_pnt_head_tmp.Y    = self.referenz_pnt_head.Y + level_y
            self.referenz_pnt_head_tmp.Z = level_z


            self.refresh_palette_comp = True
            self.show_palette("Column_Geo_Head_Editor.pypsub")

            #values from column --> for head-page
            self.build_ele_list[4].Column_Length.value = self.column_length
            self.build_ele_list[4].Column_Width.value = self.column_width


        elif event_id == 1201:      #recess
            self.refresh_palette_comp = True
            self.show_palette("Subtraction_Geo_Body_Editor.pypsub")

#       complement elements: for binder
        elif event_id == 2101:
            self.show_palette("Subtraction_Geo_Body_Editor.pypsub")

#       complement elements: for beam
        elif event_id == 3101:
            self.show_palette("Beam_Geo_Cantilever_Editor.pypsub")
            #values from beam --> for cantilever
            self.build_ele_list[3].Length.value = self.beam_length
            self.build_ele_list[3].Width.value = self.beam_width

        elif event_id == 3201:
            self.show_palette("Subtraction_Geo_Body_Editor.pypsub")

#       complement elements: for stair
        elif event_id == 4101:
            self.show_palette("Subtraction_Geo_Body_Editor.pypsub")

#       complement elements: for landing
        elif event_id == 5101:
            self.show_palette("Subtraction_Geo_Body_Editor.pypsub")

#       complement elements: for pi_plate
        elif event_id == 6101:
            self.show_palette("Subtraction_Geo_Body_Editor.pypsub")

#       complement elements: for blockfoundation
        elif event_id == 7101:
            self.show_palette("Subtraction_Geo_Body_Editor.pypsub")   
            
#       import elements
        elif event_id == 9989:
            #mask
            pyp_path_etc = AllplanSettings.AllplanPaths.GetEtcPath() + "Library\PythonParts\PP-Editor"
            palette_name = "PP_Load_Import.pypsub" 

            build_ele_service = BuildingElementService()
            
            result, _,self.build_ele_list, _,self.build_ele_composite, _, _ = \
                build_ele_service.read_data_from_pyp(pyp_path_etc + "\\" + palette_name, \
                                                    None, False, None)
                   
#       create xml-file
        elif event_id == 9992: # blockfoundation
            self.save_XML()
            self.enable_elements()
            self.refresh_pal("Editor_Complement_Element_Blockfound.pal")

#       create xml-file
        elif event_id == 9993: # pi_plate
            self.save_XML()
            self.enable_elements()
            self.refresh_pal("Editor_Complement_Element_Pi_plates.pal")
                                
#       create xml-file
        elif event_id == 9994: # landing
            self.save_XML()
            self.enable_elements()
            self.refresh_pal("Editor_Complement_Element_Landing.pal")

        elif event_id == 9995: # stair
            self.save_XML()
            self.enable_elements()
            self.refresh_pal("Editor_Complement_Element_Stair.pal")
         
#       create xml-file
        elif event_id == 9996: # beam
            self.save_XML()
            self.enable_elements()
            self.refresh_pal("Editor_Complement_Element_Beam.pal")

#       create xml-file
        elif event_id == 9997: # binder
            self.save_XML()
            self.enable_elements()
            self.refresh_pal("Editor_Complement_Element_Binder.pal")

#       create xml-file
        elif event_id == 9998: #column
            self.save_XML()
            self.enable_elements()
            self.refresh_pal("Editor_Complement_Element_Column.pal")
    
        elif event_id == 9990: #Abbruch --> Rückbau Preview
     
            if self.input_event == 1301: #old-ID: column-foundation            
                self.enable_found = True 
                
            if self.input_event == 1002: #old-ID: column-column
                pass 
                
            if self.input_event == 1101: #old-ID: column-corbel
                pass      
                
            if self.input_event == 1401: #old-ID: column-head
                self.enable_head = True 
                self.enable_column = True
                
            if self.input_event == 1201: #old-ID: column-recess
                pass

            if self.input_event == 1301 or self.input_event == 1002 or self.input_event == 1101 or self.input_event == 1401 or self.input_event == 1201:
                self.show_palette("Editor_Complement_Element_Column.pal")
            #-----------

            if self.input_event == 2101: #old-ID: binder-recess
                self.show_palette("Editor_Complement_Element_Binder.pal")
            #-----------

            if self.input_event == 3101: #old-ID: beam-cantilever
                self.show_palette("Editor_Complement_Element_Beam.pal")

            if self.input_event == 3201: #old-ID: beam-recess
                self.show_palette("Editor_Complement_Element_Beam.pal")
            #-----------

            if self.input_event == 4101: #old-ID: stair-recess
                self.show_palette("Editor_Complement_Element_Stair.pal")

            if self.input_event == 5101: #old-ID: landing-recess
                self.show_palette("Editor_Complement_Element_Landing.pal")

            if self.input_event == 6101: #old-ID: pi_plates-recess
                self.show_palette("Editor_Complement_Element_Pi_plates.pal")

            if self.input_event == 7101: #old-ID: blockfoundation-recess
                self.show_palette("Editor_Complement_Element_Blockfound.pal")

            #-----------
            #old-ID: basic-elements
            if self.input_event == 1001 or self.input_event == 2001 or self.input_event == 3001 or self.input_event == 4001 \
                or self.input_event == 5001 or self.input_event == 6001 or self.input_event == 7001:
                self.show_palette("Editor_Base_Element.pal")

                                       
            self.input_event = event_id
            self.draw_preview(self.referenz_pnt)  

            return
            
        else:
            return

        self.input_event = event_id

        #place the Basic-element: column automaticly
        if self.input_event == 1001:
            self.draw_preview(self.referenz_pnt_column_tmp)

        #place the column body automaticly
        if self.input_event == 1002:
            self.draw_preview(self.referenz_pnt_column_tmp)

        #place the column foundation automaticly
        if self.input_event == 1301:
            self.draw_preview(self.referenz_pnt)
            self.enable_found = False

        #place the column corbel automaticly
        if self.input_event == 1101:
            self.draw_preview(self.referenz_pnt_corb_tmp)

        #place the column head automaticly
        if self.input_event == 1401:
            self.draw_preview(self.referenz_pnt_head_tmp)
            self.enable_head = False
            self.enable_column = False

        #place the elements automaticly
        if self.input_event == 1201 or self.input_event == 2001 or self.input_event == 2101 or self.input_event == 3001 or self.input_event == 3101 \
            or self.input_event == 3201 or self.input_event == 4001 or self.input_event == 4101 or self.input_event == 5001 or self.input_event == 5101 \
            or self.input_event == 6001 or self.input_event == 6101 or self.input_event == 7001 or self.input_event == 7101:
            self.draw_preview(self.referenz_pnt)

        #place the import-element automaticly
        if self.input_event == 9989:    
            self.draw_preview(self.referenz_pnt)
            
           #save created element
            self.m_model_ele_list_prev.extend(self.m_model_ele_list)           
                        
            AllplanBaseElements.CreateElements(self.coord_input.GetInputViewDocument(),
                                               AllplanGeo.Matrix3D(), 
                                               self.m_model_ele_list_prev, [], None)   

            # create xml from import file
            # select the etc-path
            ipos = self.build_ele_list[0].pyp_file_path.lower().find("etc\\")
            self.pp_editor_path = self.build_ele_list[0].pyp_file_path[ipos:] + "\\"
            
            self.xmlcreate = True
            self.baseelement_xml = False  

            # on import: work with 3D-Model
            self.build_ele_list[1].ModelType1.value = 0
            self.modeltype1 = 0

            #save the basic-elementid
            self.elementid = self.build_ele_list[3].ElementID.value  
              
            self.column_length = 0
            self.column_width  = 0


            #standardmäßig auf PP-Editor setzen                
            #Arbeit mit lokalen Adressen, da diese im editierten File nicht mehr mit den im Einzelelement identisch sind.
            #Ermittlung, ob das TAG <ElementID> in der building_ele_list vorhanden ist; wenn ja an welcher Position und was für ein Element?
            build_ele_list_elementid = [0 for x in range(len(self.build_ele_list))]

            # rules for businesslogic
            for ianz in range(0, len(self.build_ele_list)): 
                try: 
                    build_ele_list_elementid[ianz] = self.build_ele_list[ianz].ElementID.value

                    # column - body
                    if build_ele_list_elementid[ianz] > 1000 and build_ele_list_elementid[ianz] <= 1099: #values from column --> for corbel --> for head
                        #
                        #save important values: column-sizes (length, width, height)
                        self.column_dim_list.extend([self.build_ele_list[ianz].Length.value, self.build_ele_list[ianz].Width.value, self.build_ele_list[ianz].Height.value])

                        #
                        #save important values: column-sizes (Local_RefPkt_X, Local_RefPkt_Y, Local_RefPkt_Z)
                        columnposition = self.build_ele_list[ianz].ColumnPos.value
  
                        self.build_ele_list[ianz].Local_RefPkt_X.value = 0.
                        self.build_ele_list[ianz].Local_RefPkt_Y.value = 0.

                        if columnposition == 1013: # Mitte-Mitte     
                            self.build_ele_list[ianz].Local_RefPkt_X.value = 0.
                            self.build_ele_list[ianz].Local_RefPkt_Y.value = 0.                                                   
                                                                         
                        if columnposition == 1014:  # Mitte-Links
                            self.build_ele_list[ianz].Local_RefPkt_X.value = - self.column_length / 2. + self.build_ele_list[ianz].Length.value / 2.
                            self.build_ele_list[ianz].Local_RefPkt_Y.value = 0.                          
     
                        if columnposition == 1015:  # Mitte-Rechts
                            self.build_ele_list[ianz].Local_RefPkt_X.value = + self.column_length / 2. - self.build_ele_list[ianz].Length.value / 2.
                            self.build_ele_list[ianz].Local_RefPkt_Y.value = 0.

                        if columnposition == 1016:  # Vorn-Mitte
                            self.build_ele_list[ianz].Local_RefPkt_X.value = 0.
                            self.build_ele_list[ianz].Local_RefPkt_Y.value = - self.column_width / 2. + self.build_ele_list[ianz].Width.value / 2.

                        if columnposition == 1017:  # Vorn-Links
                            self.build_ele_list[ianz].Local_RefPkt_X.value = - self.column_length / 2. + self.build_ele_list[ianz].Length.value / 2.
                            self.build_ele_list[ianz].Local_RefPkt_Y.value = - self.column_width / 2. + self.build_ele_list[ianz].Width.value / 2.

                        if columnposition == 1018:  # Vorn-Rechts
                            self.build_ele_list[ianz].Local_RefPkt_X.value = + self.column_length / 2. - self.build_ele_list[ianz].Length.value / 2.
                            self.build_ele_list[ianz].Local_RefPkt_Y.value = - self.column_width / 2. + self.build_ele_list[ianz].Width.value / 2.

                        if columnposition == 1019:  # Hinten-Mitte
                            self.build_ele_list[ianz].Local_RefPkt_X.value = 0.
                            self.build_ele_list[ianz].Local_RefPkt_Y.value = + self.column_width / 2. - self.build_ele_list[ianz].Width.value / 2.

                        if columnposition == 1020:  # Hinten-Links
                            self.build_ele_list[ianz].Local_RefPkt_X.value = - self.column_length / 2. + self.build_ele_list[ianz].Length.value / 2.
                            self.build_ele_list[ianz].Local_RefPkt_Y.value = + self.column_width / 2. - self.build_ele_list[ianz].Width.value / 2.

                        if columnposition == 1021:  # Hinten-Rechts
                            self.build_ele_list[ianz].Local_RefPkt_X.value = + self.column_length / 2. - self.build_ele_list[ianz].Length.value / 2.
                            self.build_ele_list[ianz].Local_RefPkt_Y.value = + self.column_width / 2. - self.build_ele_list[ianz].Width.value / 2.

                        self.column_local_refpkt_list.extend([self.build_ele_list[ianz].Local_RefPkt_X.value, self.build_ele_list[ianz].Local_RefPkt_Y.value, self.build_ele_list[ianz].Local_RefPkt_Z.value])

                        #
                        #save important values: column-sizes (Offset_RefPkt_X, Offset_RefPkt_Y, Offset_RefPkt_Z)
                        self.column_offset_refpkt_list.extend([self.build_ele_list[ianz].Offset_RefPkt_X.value, self.build_ele_list[ianz].Offset_RefPkt_Y.value, self.build_ele_list[ianz].Offset_RefPkt_Z.value])

                        # initializing for the first steps with corbels,head,...
                        self.column_length = self.build_ele_list[ianz].Length.value
                        self.column_width  = self.build_ele_list[ianz].Width.value
                        
                    # column - corbel      
                    if build_ele_list_elementid[ianz] > 1100 and build_ele_list_elementid[ianz] <= 1199: #column: corbel.values from Editor

                       self.build_ele_list[ianz].Local_RefPkt_Z_E.value = self.build_ele_list[ianz].Local_RefPkt_Z.value
                       self.build_ele_list[ianz].WidthColumn_E.value = self.build_ele_list[ianz].WidthColumn.value
                       self.build_ele_list[ianz].Angle_z_E.value = self.build_ele_list[ianz].Angle_z.value
                       self.build_ele_list[ianz].__Parent__.value = self.build_ele_list[ianz].__Parent__.value
                       
                       self.column_length = self.build_ele_list[ianz].Column_Length.value
                       self.column_width  = self.build_ele_list[ianz].Column_Width.value                       

                    # column - foundation                        
                    if build_ele_list_elementid[ianz] > 1300 and build_ele_list_elementid[ianz] <= 1399: #column: no foundation
                       self.enable_found = False

                    # column - head   
                    if build_ele_list_elementid[ianz] > 1400 and build_ele_list_elementid[ianz] <= 1499: #column: no head; no column
                       self.enable_head = False
                       self.enable_column = False

                    # beam - body
                    if build_ele_list_elementid[ianz] == 3001:
                        self.beam_length = self.build_ele_list[ianz].Length.value
                        self.beam_width = self.build_ele_list[ianz].Width.value 
                except:
                    pass


            # check the list:search the next element
            ianz = 0
            while ianz != len(self.build_ele_list):

                if build_ele_list_elementid[ianz] != 0:
                    self.input_event = self.build_ele_list[ianz].ElementID.value

                    # rules for business-logic
                    # column
                    if build_ele_list_elementid[ianz] > 1000 and build_ele_list_elementid[ianz] <= 1099: #values from column
                        # save columnposition
                        self.columnposition_xml = self.build_ele_list[ianz].ColumnPos.value

                    build_ele = self.build_ele_list[ianz]
                    self.create_XML(ianz) 

                ianz += 1
             
            self.input_event = 0

            #rules for the business-logic
            if self.elementid == 1001: # Col
                palette_name = "Editor_Complement_Element_Column.pal"
                self.show_palette(palette_name)

            elif self.elementid == 2001: # Binder
                palette_name = "Editor_Complement_Element_Binder.pal" 
                self.show_palette(palette_name)

            elif self.elementid == 3001: # Beam
                palette_name = "Editor_Complement_Element_Beam.pal"
                self.show_palette(palette_name)

            elif self.elementid == 4001: # FlightStair
                palette_name = "Editor_Complement_Element_Stair.pal"
                self.show_palette(palette_name)

            elif self.elementid == 5001: # Landing
                palette_name = "Editor_Complement_Element_Landing.pal"
                self.show_palette(palette_name)
                
            elif self.elementid == 6001: # PiPlate
                palette_name = "Editor_Complement_Element_Pi_plates.pal"
                self.show_palette(palette_name)
                
            elif self.elementid == 7001: # Blockfoundation
                palette_name = "Editor_Complement_Element_BlockFound.pal"
                self.show_palette(palette_name)                
            else:
                print("wrong basic-ElemntID")

    def set_design_values(self):
        """
        Transport the global element-values to the next page

        Returns:
            True/False for success.
        """
        Select_Basics.alloc_design_values(self, 1)   
        
        return True


    def column_event(self, page, name, value):
        """
        Check values for column-column

        Returns:
            True/False for success.
        """

        if name == "ColumnPosition" or name == "Width" or name == "Length":
            idx = 1
            text_id_list = [1013,1014,1015,1016,1017,1018,1019,1020,1021]

            local_str_table, global_str_table = self.build_ele_list[idx].get_string_tables()
            columnposition = Select_Basics.get_choice_by_string(value, local_str_table, global_str_table, text_id_list)
            self.columnposition_xml = columnposition 

            #values from column --> for column
            #Berechnung Local_RefPkt_X,Local_RefPkt_Y, Local_RefPkt_Z
            level_x = 0
            level_y = 0 
            z_temp = self.referenz_pnt_column_tmp.Z
            self.referenz_pnt_column_tmp   = AllplanGeo.Point3D(self.referenz_pnt_column)
            self.referenz_pnt_column_tmp.Z = z_temp

            for icount in range (2, len(self.column_dim_list) , 3):
                level_x = level_x + self.column_local_refpkt_list[icount - 2]
                level_y = level_y + self.column_local_refpkt_list[icount - 1]

                level_x = level_x + self.column_offset_refpkt_list[icount - 2]
                level_y = level_y + self.column_offset_refpkt_list[icount - 1]

            self.referenz_pnt_column_tmp.X    = self.referenz_pnt_column_tmp.X + level_x
            self.referenz_pnt_column_tmp.Y    = self.referenz_pnt_column_tmp.Y + level_y


            self.build_ele_list[3].Local_RefPkt_X.value = 0.
            self.build_ele_list[3].Local_RefPkt_Y.value = 0.

            self.build_ele_list[3].Offset_RefPkt_X.value = 0.
            self.build_ele_list[3].Offset_RefPkt_Y.value = 0.        
            self.build_ele_list[3].Offset_RefPkt_Z.value = 0.


            if columnposition == 1013: # Mitte-Mitte     
                self.build_ele_list[3].Offset_RefPkt_X.value = 0.
                self.build_ele_list[3].Offset_RefPkt_Y.value = 0.                       
                                                                 
            if columnposition == 1014:  # Mitte-Links
                self.build_ele_list[3].Local_RefPkt_X.value = - self.column_length / 2. + self.build_ele_list[3].Length.value / 2.
                self.build_ele_list[3].Local_RefPkt_Y.value = 0.                          

            if columnposition == 1015:  # Mitte-Rechts
                self.build_ele_list[3].Local_RefPkt_X.value = + self.column_length / 2. - self.build_ele_list[3].Length.value / 2.
                self.build_ele_list[3].Local_RefPkt_Y.value = 0.

            if columnposition == 1016:  # Vorn-Mitte
                self.build_ele_list[3].Local_RefPkt_X.value = 0.
                self.build_ele_list[3].Local_RefPkt_Y.value = - self.column_width / 2. + self.build_ele_list[3].Width.value / 2.

            if columnposition == 1017:  # Vorn-Links
                self.build_ele_list[3].Local_RefPkt_X.value = - self.column_length / 2. + self.build_ele_list[3].Length.value / 2.
                self.build_ele_list[3].Local_RefPkt_Y.value = - self.column_width / 2. + self.build_ele_list[3].Width.value / 2.

            if columnposition == 1018:  # Vorn-Rechts
                self.build_ele_list[3].Local_RefPkt_X.value = + self.column_length / 2. - self.build_ele_list[3].Length.value / 2.
                self.build_ele_list[3].Local_RefPkt_Y.value = - self.column_width / 2. + self.build_ele_list[3].Width.value / 2.

            if columnposition == 1019:  # Hinten-Mitte
                self.build_ele_list[3].Local_RefPkt_X.value = 0.
                self.build_ele_list[3].Local_RefPkt_Y.value = + self.column_width / 2. - self.build_ele_list[3].Width.value / 2.

            if columnposition == 1020:  # Hinten-Links
                self.build_ele_list[3].Local_RefPkt_X.value = - self.column_length / 2. + self.build_ele_list[3].Length.value / 2.
                self.build_ele_list[3].Local_RefPkt_Y.value = + self.column_width / 2. - self.build_ele_list[3].Width.value / 2.

            if columnposition == 1021:  # Hinten-Rechts
                self.build_ele_list[3].Local_RefPkt_X.value = + self.column_length / 2. - self.build_ele_list[3].Length.value / 2.
                self.build_ele_list[3].Local_RefPkt_Y.value = + self.column_width / 2. - self.build_ele_list[3].Width.value / 2.
                             
            if name == "Length": 
                text_id_list = [1013]
                local_str_table, global_str_table = self.build_ele_list[3].get_string_tables()
                dialog_string = Select_Basics.get_choice_by_value(1013, local_str_table, global_str_table, text_id_list)
                self.build_ele_list[3].ColumnPosition.value = dialog_string

            if name == "Width":
                text_id_list = [1013]
                local_str_table, global_str_table = self.build_ele_list[3].get_string_tables()
                dialog_string = Select_Basics.get_choice_by_value(1013, local_str_table, global_str_table, text_id_list)
                self.build_ele_list[3].ColumnPosition.value = dialog_string
                            
            self.palette_service.update_palette(page, True)
            if self.referenz_pnt_column_tmp:
                self.draw_preview(self.referenz_pnt_column_tmp)
            return True

    def corbel_event(self, page, name, value):
        """
        Check values for column-corbel

        Returns:
            True/False for success.
        """
        # pre-initializing from the page
        self.build_ele_list[4].Column_Length.value = self.column_length
        self.build_ele_list[4].Column_Width.value = self.column_width

        if name == "Local_RefPkt_Z_E":

            #Berechnung Local_RefPkt_X,Local_RefPkt_Y, Local_RefPkt_Z
            level_x = 0
            level_y = 0 
            level_z = 0.
            self.referenz_pnt_corb_tmp      = AllplanGeo.Point3D(self.referenz_pnt_corb)

            for icount in range (2, len(self.column_dim_list) , 3):
                level_x = level_x + self.column_local_refpkt_list[icount - 2]
                level_y = level_y + self.column_local_refpkt_list[icount - 1]

                level_x = level_x + self.column_offset_refpkt_list[icount - 2]
                level_y = level_y + self.column_offset_refpkt_list[icount - 1]

                level_z = level_z + self.column_dim_list[icount]

                if level_z >= value:
                    self.build_ele_list[4].Column_Length.value = self.column_dim_list[(icount - 2)]
                    self.build_ele_list[4].Column_Width.value = self.column_dim_list[(icount - 1)]

                    #values for the head
                    self.column_length = self.column_dim_list[(icount - 2)]
                    self.column_width  = self.column_dim_list[(icount - 1)]

                    #corbel position depends on angle
                    self.build_ele_list[3].Local_RefPkt_X.value = 0.
                    self.build_ele_list[3].Local_RefPkt_Y.value = 0.

                    self.referenz_pnt_corb_tmp.X    = self.referenz_pnt_corb_tmp.X + level_x
                    self.referenz_pnt_corb_tmp.Y    = self.referenz_pnt_corb_tmp.Y + level_y


                    if self.build_ele_list[3].Angle_z_E.value ==  0.:
                        self.build_ele_list[3].Local_RefPkt_X.value = self.build_ele_list[4].Column_Length.value / 2.

                    if self.build_ele_list[3].Angle_z_E.value == 90.:
                        self.build_ele_list[3].Local_RefPkt_Y.value = self.build_ele_list[4].Column_Width.value / 2.

                    if self.build_ele_list[3].Angle_z_E.value == 180.:
                        self.build_ele_list[3].Local_RefPkt_X.value = - self.build_ele_list[4].Column_Length.value / 2.

                    if self.build_ele_list[3].Angle_z_E.value == 270.:
                        self.build_ele_list[3].Local_RefPkt_Y.value = - self.build_ele_list[4].Column_Width.value / 2.

                    self.palette_service.update_palette(page, True)

                    if self.referenz_pnt_corb_tmp:
                        self.draw_preview(self.referenz_pnt_corb_tmp)
                    return True

                
                                       
        if name == "WidthColumn_E" and value == 1:

            self.build_ele_list[3].Offset_RefPkt_X.value = 0.
            self.build_ele_list[3].Offset_RefPkt_Y.value = 0.

            text_id_list = [1011]
            local_str_table, global_str_table = self.build_ele_list[3].get_string_tables()
            dialog_string = Select_Basics.get_choice_by_value(1011, local_str_table, global_str_table, text_id_list)
            self.build_ele_list[3].CorbelPosition.value = dialog_string

            self.palette_service.update_palette(page, False)

            if self.referenz_pnt_corb_tmp:
                self.draw_preview(self.referenz_pnt_corb_tmp)
            return True


        # the corbel-width depents on the rotation angle
        if name == "Angle_z_E":

            self.build_ele_list[3].Local_RefPkt_X.value = 0.
            self.build_ele_list[3].Local_RefPkt_Y.value = 0.

            self.build_ele_list[3].Offset_RefPkt_X.value = 0.
            self.build_ele_list[3].Offset_RefPkt_Y.value = 0.

            self.build_ele_list[3].StartPoint.value = 0.
            self.build_ele_list[3].EndPoint.value = 0.

            text_id_list = [1011]
            local_str_table, global_str_table = self.build_ele_list[3].get_string_tables()
            dialog_string = Select_Basics.get_choice_by_value(1011, local_str_table, global_str_table, text_id_list)
            self.build_ele_list[3].CorbelPosition.value = dialog_string

            if value ==  0.:
                self.build_ele_list[3].Local_RefPkt_X.value = self.build_ele_list[4].Column_Length.value / 2.

            if value == 90.:
                self.build_ele_list[3].Local_RefPkt_Y.value = self.build_ele_list[4].Column_Width.value / 2.

            if value == 180.:
                self.build_ele_list[3].Local_RefPkt_X.value = - self.build_ele_list[4].Column_Length.value / 2.

            if value == 270.:
                self.build_ele_list[3].Local_RefPkt_Y.value = - self.build_ele_list[4].Column_Width.value / 2.

            self.palette_service.update_palette(page, True)

            if self.referenz_pnt_corb_tmp:
                self.draw_preview(self.referenz_pnt_corb_tmp)
            return True


        if name == "CorbelPosition" or name == "Width":
            idx = 3
            text_id_list = [1010,1011,1012]

            local_str_table, global_str_table = self.build_ele_list[idx].get_string_tables()
            corbelposition = Select_Basics.get_choice_by_string(value, local_str_table, global_str_table, text_id_list)

            self.build_ele_list[3].Offset_RefPkt_X.value = 0.
            self.build_ele_list[3].Offset_RefPkt_Y.value = 0.

            if self.build_ele_list[3].Angle_z_E.value == 0.:
                if corbelposition == 1010: # links                 
                    self.build_ele_list[3].Offset_RefPkt_Y.value =  ( self.build_ele_list[4].Column_Width.value / 2. -  self.build_ele_list[3].Width.value / 2. )
                
                if corbelposition == 1012:  # rechts
                    self.build_ele_list[3].Offset_RefPkt_Y.value = - (self.build_ele_list[4].Column_Width.value / 2. -  self.build_ele_list[3].Width.value / 2. )               

            if self.build_ele_list[3].Angle_z_E.value == 90.:
                if corbelposition == 1010: # links                 
                    self.build_ele_list[3].Offset_RefPkt_X.value = - (self.build_ele_list[4].Column_Length.value / 2. -  self.build_ele_list[3].Width.value / 2. ) 
              
                if corbelposition == 1012:  # rechts
                    self.build_ele_list[3].Offset_RefPkt_X.value =  ( self.build_ele_list[4].Column_Length.value / 2. -  self.build_ele_list[3].Width.value / 2. )
       
            if self.build_ele_list[3].Angle_z_E.value == 180.:
                if corbelposition == 1010: # links                 
                    self.build_ele_list[3].Offset_RefPkt_Y.value = - (self.build_ele_list[4].Column_Width.value / 2. -  self.build_ele_list[3].Width.value / 2. ) 
              
                if corbelposition == 1012:  # rechts
                    self.build_ele_list[3].Offset_RefPkt_Y.value = ( self.build_ele_list[4].Column_Width.value / 2. -  self.build_ele_list[3].Width.value / 2. )   
                                 
            if self.build_ele_list[3].Angle_z_E.value == 270.:
                if corbelposition == 1010: # links                 
                    self.build_ele_list[3].Offset_RefPkt_X.value = ( self.build_ele_list[4].Column_Length.value / 2. -  self.build_ele_list[3].Width.value / 2. )
                 
                if corbelposition == 1012:  # rechts
                    self.build_ele_list[3].Offset_RefPkt_X.value = - (self.build_ele_list[4].Column_Length.value / 2. -  self.build_ele_list[3].Width.value / 2. ) 


            if name == "Width": 
                text_id_list = [1011]
                local_str_table, global_str_table = self.build_ele_list[3].get_string_tables()
                dialog_string = Select_Basics.get_choice_by_value(1011, local_str_table, global_str_table, text_id_list)
                self.build_ele_list[3].CorbelPosition.value = dialog_string

            self.palette_service.update_palette(page, True)

            if self.referenz_pnt_corb_tmp:
                self.draw_preview(self.referenz_pnt_corb_tmp)
            return True


        if name == "CorbelType":

            idx = 3
            text_id_list = [1026,1027,1028,1029]

            local_str_table, global_str_table = self.build_ele_list[idx].get_string_tables()
            corbeltype = Select_Basics.get_choice_by_string(value, local_str_table, global_str_table, text_id_list)
            if corbeltype == 1026: # one side      
                self.build_ele_list[idx].Corb_Type.value = 1
                self.palette_service.update_palette(page, False)
                if self.referenz_pnt_corb_tmp:
                    self.draw_preview(self.referenz_pnt_corb_tmp)
                return True
    
            if corbeltype == 1027:  # two sided
                self.build_ele_list[idx].Corb_Type.value = 2 
                self.palette_service.update_palette(page, True)
                if self.referenz_pnt_corb_tmp:
                    self.draw_preview(self.referenz_pnt_corb_tmp)
                return True

            if corbeltype == 1028:  # three sided
                self.build_ele_list[idx].Corb_Type.value = 3   
                self.palette_service.update_palette(page, True) 
                if self.referenz_pnt_corb_tmp:
                    self.draw_preview(self.referenz_pnt_corb_tmp)                                      
                return True
        
            if corbeltype == 1029:  # framed       
                self.build_ele_list[idx].Corb_Type.value = 4
                self.palette_service.update_palette(page, True)
                if self.referenz_pnt_corb_tmp:
                    self.draw_preview(self.referenz_pnt_corb_tmp)
                return True



    def head_event(self, page, name, value):
        """
        Check values for column-head

        Returns:
            True/False for success.
        """
        if name == "Column_head_type":
            idx = 3
            text_id_list = [1001,1002,1003,1004]

            local_str_table, global_str_table = self.build_ele_list[idx].get_string_tables()
            columnheadtype = Select_Basics.get_choice_by_string(value, local_str_table, global_str_table, text_id_list)
            if columnheadtype == 1001: # fassade      
                self.build_ele_list[idx].Ret_Type.value = 1
                self.palette_service.update_palette(page, False)
                if self.referenz_pnt_head_tmp:
                    self.draw_preview(self.referenz_pnt_head_tmp)
                return True
    
            if columnheadtype == 1002:  # binder
                self.build_ele_list[idx].Ret_Type.value = 2 
                self.palette_service.update_palette(page, True)
                if self.referenz_pnt_head_tmp:
                    self.draw_preview(self.referenz_pnt_head_tmp)
                return True

            if columnheadtype == 1003:  # niche
                self.build_ele_list[idx].Ret_Type.value = 3   
                self.palette_service.update_palette(page, True) 
                if self.referenz_pnt_head_tmp:
                    self.draw_preview(self.referenz_pnt_head_tmp)                                      
                return True
        
            if columnheadtype == 1004:  # fork       
                self.build_ele_list[idx].Ret_Type.value = 4
                self.palette_service.update_palette(page, True)
                if self.referenz_pnt_head_tmp:
                    self.draw_preview(self.referenz_pnt_head_tmp)
                return True

        if name == "Haunch_include":
            self.palette_service.update_palette(page, True)
            if self.referenz_pnt_head_tmp:
                self.draw_preview(self.referenz_pnt_head_tmp)  
            return True

        if name == "NicheBothSided":
            self.palette_service.update_palette(page, True)
            if self.referenz_pnt_head_tmp:
                self.draw_preview(self.referenz_pnt_head_tmp)
            return True

        if name == "BinderBothSided":
            self.palette_service.update_palette(page, True)
            if self.referenz_pnt_head_tmp:
                self.draw_preview(self.referenz_pnt_head_tmp)
            return True

        if name == "Fork_Right_Angeled":
            self.palette_service.update_palette(page, True)
            if self.referenz_pnt_head_tmp:
                self.draw_preview(self.referenz_pnt_head_tmp)
            return True

            
    def design_event(self, page, name, value):
        """
        Check values for design

        Returns:
            True/False for success.
        """    
        if name == "SectionFilling":
            idx = 2
            text_id_list = [9030,9031,9032,9033]

            local_str_table, global_str_table = self.build_ele_list[idx].get_string_tables()
            sectionfilltype = Select_Basics.get_choice_by_string(value, local_str_table, global_str_table, text_id_list)

            if sectionfilltype == 9030: # filling      
                self.build_ele_list[idx].Ret_Fill.value = 1
                self.palette_service.update_palette(page, False)                
                return True
            
            if sectionfilltype == 9031:  # hatch
                self.build_ele_list[idx].Ret_Fill.value = 2 
                self.palette_service.update_palette(page, False)                     
                return True

            if sectionfilltype == 9032:  # pattern
                self.build_ele_list[idx].Ret_Fill.value = 3            
                self.palette_service.update_palette(page, False) 
                return True
                
            if sectionfilltype == 9033:  # face style       
                self.build_ele_list[idx].Ret_Fill.value = 4
                self.palette_service.update_palette(page, False) 
                return True 

                
    def on_cancel_function(self):
        """
        Check for input function cancel in case of ESC

        Returns:
            True/False for success.
        """
        #print("on_cancel_function-self.input_event",self.input_event)

        # close palette
        if self.input_event == 0 or self.input_event == 9992 or self.input_event == 9993 or self.input_event == 9994 or self.input_event == 9995 or self.input_event == 9996 \
            or self.input_event == 9997 or self.input_event == 9998 or self.input_event == 9990:
            self.palette_service.close_palette()
            return True
           
        
        # fill list cumulative
        if self.palette_input == True: 
            self.m_model_ele_list_prev.extend(self.m_model_ele_list)

            #save important values
            Select_Basics.alloc_design_values(self, 0)   

            #save special values  
            if self.input_event == 1001 or self.input_event == 1002: #values from column --> for corbel --> for head
                #
                #save important values: column-sizes (length, width, height)
                self.column_dim_list.extend([self.build_ele_list[3].Length.value, self.build_ele_list[3].Width.value, self.build_ele_list[3].Height.value])

                # initializing for the first steps with corbels,head,...
                if self.input_event == 1001:
                    self.column_length = self.build_ele_list[3].Length.value
                    self.column_width  = self.build_ele_list[3].Width.value
                #
                #save important values: column-sizes (Local_RefPkt_X, Local_RefPkt_Y, Local_RefPkt_Z)
                self.column_local_refpkt_list.extend([self.build_ele_list[3].Local_RefPkt_X.value, self.build_ele_list[3].Local_RefPkt_Y.value, self.build_ele_list[3].Local_RefPkt_Z.value])
                #
                #save important values: column-sizes (Offset_RefPkt_X, Offset_RefPkt_Y, Offset_RefPkt_Z)
                self.column_offset_refpkt_list.extend([self.build_ele_list[3].Offset_RefPkt_X.value, self.build_ele_list[3].Offset_RefPkt_Y.value, self.build_ele_list[3].Offset_RefPkt_Z.value])
                

            if self.input_event == 3001: #beam
                self.beam_length = self.build_ele_list[3].Length.value
                self.beam_width = self.build_ele_list[3].Width.value                           
                        
    # draw document - no way back
            #----------------- Create the element and continue with the input
            AllplanBaseElements.CreateElements(self.coord_input.GetInputViewDocument(),
                                               AllplanGeo.Matrix3D(), 
                                               self.m_model_ele_list, [], None) 

            # create xml
            self.xmlcreate = True

            # select the etc-path
            ipos = self.build_ele_list[0].pyp_file_path.lower().find("etc\\")
            self.pp_editor_path = self.build_ele_list[0].pyp_file_path[ipos:] + "\\"

            self.create_XML()
          

#       view the palette
        self.palette_input = True

#       base elements: for column
        if self.input_event == 1001:    
            self.show_palette("Editor_Complement_Element_Column.pal")

#       base elements: for binder
        if self.input_event == 2001:              
            self.show_palette("Editor_Complement_Element_Binder.pal")

#       base elements: for beam
        if self.input_event == 3001:    
            self.show_palette("Editor_Complement_Element_Beam.pal")

#       base elements: for stair
        if self.input_event == 4001:   
            self.show_palette("Editor_Complement_Element_Stair.pal")

#       base elements: for landing
        if self.input_event == 5001:   
            self.show_palette("Editor_Complement_Element_Landing.pal")

#       base elements: for pi_plates
        if self.input_event == 6001:   
            self.show_palette("Editor_Complement_Element_Pi_plates.pal")

#       base elements: for blockfoundation
        if self.input_event == 7001:   
            self.show_palette("Editor_Complement_Element_Blockfound.pal")

#       complement elements: for column
        if self.input_event == 1301:    #foundation
            self.show_palette("Editor_Complement_Element_Column.pal")

        if self.input_event == 1002:    #column  
            self.show_palette("Editor_Complement_Element_Column.pal")

        if self.input_event == 1101:    #corbel
            self.show_palette("Editor_Complement_Element_Column.pal")
           
        if self.input_event == 1401:    #head
            self.show_palette("Editor_Complement_Element_Column.pal")

        if self.input_event == 1201:    #recess
            self.show_palette("Editor_Complement_Element_Column.pal")

#       complement elements: for binder
        if self.input_event == 2101:    
            self.show_palette("Editor_Complement_Element_Binder.pal")

#       complement elements: for beam
        if self.input_event == 3101:    
            self.show_palette("Editor_Complement_Element_Beam.pal")

        if self.input_event == 3201:    
            self.show_palette("Editor_Complement_Element_Beam.pal")

#       complement elements: for stair
        if self.input_event == 4101:             
            self.show_palette("Editor_Complement_Element_Stair.pal")

#       complement elements: for landing
        if self.input_event == 5101:              
            self.show_palette("Editor_Complement_Element_Landing.pal")

#       complement elements: for pi_plate
        if self.input_event == 6101:             
            self.show_palette("Editor_Complement_Element_Pi_plates.pal")

#       complement elements: for blockfondation
        if self.input_event == 7101:              
            self.show_palette("Editor_Complement_Element_Blockfound.pal")

        text_id_list = [9013]
        local_str_table, global_str_table = self.build_ele_list[0].get_string_tables()
        dialog_string = Select_Basics.get_choice_by_value(9013, local_str_table, global_str_table, text_id_list)
        self.coord_input.InitFirstPointInput(AllplanIFW.InputStringConvert(dialog_string))

        self.input_event = 0

        return False


    def on_preview_draw(self):
        """
        Handles the preview draw event
        """

        #place the column automaticly
        if self.input_event == 1002:
            self.draw_preview(self.referenz_pnt_column_tmp)
            return True

        #place the foundation automaticly
        if self.input_event == 1301:
            self.draw_preview(self.referenz_pnt)
            return True

        #place the corbel automaticly
        if self.input_event == 1101:
            self.draw_preview(self.referenz_pnt_corb_tmp)
            return True

        #place the head automaticly
        if self.input_event == 1401:
            self.draw_preview(self.referenz_pnt_head_tmp)
            return True

        input_pnt = self.coord_input.GetCurrentPoint().GetPoint()

        self.draw_preview(input_pnt)


    def on_mouse_leave(self):
        """
        Handles the mouse leave event
        """
        self.on_preview_draw()


    def process_mouse_msg(self, mouse_msg, pnt, msg_info):
        """
        Process the mouse message event

        Args:
            mouse_msg:  the mouse message.
            pnt:        the input point in view coordinates
            msg_info:   additional message info.

        Returns:
            True/False for success.
        """

        if self.input_event == 9990:
           pass
           return True

        if self.palette_input == True:
            self.draw_preview(self.input_pnt)
            return True

        input_pnt       = self.coord_input.GetInputPoint(mouse_msg, pnt, msg_info).GetPoint()

        #
        self.draw_preview(input_pnt)

        if self.coord_input.IsMouseMove(mouse_msg):
            return True
                   
        self.input_pnt = input_pnt
        
        self.palette_input = True


#       create referenz-point
        if self.draw_refpnt == False:
            self.symbol_3D_Line(input_pnt) 

            AllplanBaseElements.CreateElements(self.coord_input.GetInputViewDocument(),
                                           AllplanGeo.Matrix3D(), 
                                           self.m_model_ele_list_koord, [], None)  


            text_id_list = [9011]
            local_str_table, global_str_table = self.build_ele_list[0].get_string_tables()
            dialog_string = Select_Basics.get_choice_by_value(9011, local_str_table, global_str_table, text_id_list)
            self.coord_input.InitFirstPointInput(AllplanIFW.InputStringConvert(dialog_string))

            self.draw_refpnt = True
            self.show_palette("Editor_Base_Element.pal")

            # save reference-points
            self.referenz_pnt               = input_pnt
            self.referenz_pnt_head          = AllplanGeo.Point3D(self.referenz_pnt)
            self.referenz_pnt_head_tmp      = AllplanGeo.Point3D(self.referenz_pnt)
            self.referenz_pnt_corb          = AllplanGeo.Point3D(self.referenz_pnt)
            self.referenz_pnt_corb_tmp      = AllplanGeo.Point3D(self.referenz_pnt)
            self.referenz_pnt_column        = AllplanGeo.Point3D(self.referenz_pnt)
            self.referenz_pnt_column_tmp    = AllplanGeo.Point3D(self.referenz_pnt)

        return True

     
    def draw_preview(self, input_pnt):
        """
        Draw the preview

        Args:
            input_pnt:  Input point
        """

        self.build_ele_composite.connect_building_element_values(self.build_ele_list)
        self.m_model_ele_list = []

        #draw the stock - cumulative list:    
        AllplanBaseElements.DrawElementPreview(self.coord_input.GetInputViewDocument(),
                                                    AllplanGeo.Matrix3D(),
                                                    self.m_model_ele_list_prev, True, None)

#       create elements
        #place the elements automaticly
        if self.input_event == 1001 or self.input_event == 2001 or self.input_event == 3001 or self.input_event == 4001 or self.input_event == 5001 \
            or self.input_event == 6001 or self.input_event == 7001 or self.input_event == 1301 or self.input_event == 1002 or self.input_event == 1101 \
            or self.input_event == 1401 or self.input_event == 1201 or self.input_event == 2101 or self.input_event == 3101 or self.input_event == 3201 \
            or self.input_event == 4101 or self.input_event == 5101 or self.input_event == 6101 or self.input_event == 7101 \
            or self.input_event == 9989:
           interpret.create(self, self.build_ele_list, self.build_ele_composite, None, None, None, None)
        else:
            return

        #special transformation
        if self.input_event == 1002:    #column
            AllplanBaseElements.ElementTransform(AllplanGeo.Vector3D(self.referenz_pnt_column_tmp), 0, 0, 0, self.m_model_ele_list)
        elif self.input_event == 1101:  #corbel
            AllplanBaseElements.ElementTransform(AllplanGeo.Vector3D(self.referenz_pnt_corb_tmp), 0, 0, 0, self.m_model_ele_list)
        elif self.input_event == 1301:  #foundation
            AllplanBaseElements.ElementTransform(AllplanGeo.Vector3D(self.referenz_pnt), 0, 0, 0, self.m_model_ele_list)
        elif self.input_event == 1401:  #head
            AllplanBaseElements.ElementTransform(AllplanGeo.Vector3D(self.referenz_pnt_head_tmp), 0, 0, 0, self.m_model_ele_list)
        else:
            AllplanBaseElements.ElementTransform(AllplanGeo.Vector3D(input_pnt), 0, 0, 0, self.m_model_ele_list)

        # draw the new element
        AllplanBaseElements.DrawElementPreview(self.coord_input.GetInputViewDocument(),
                                                AllplanGeo.Matrix3D(),
                                                self.m_model_ele_list, True, None)

        return


    def import_parameter_list(self, build_ele_list):
        """
        import all parameters from the pallete

        Args:
            build_ele:  the building element.
        """     

        #------------------ assign the imperial unit parameter
        Select_Basics.alloc_imperial_unit_values(self, build_ele_list)

        #------------------ assign the style parameter                                 
        Select_Basics.alloc_design_values(self, 0)                

        return
        

    def check_path_name_XML(self):
        """
        Create the filename
        """
        root = Tk()
        root.withdraw()

        options = {}
        options['defaultextension'] = '.pypsub'
        options['filetypes']        = [('pypsub files', '.pypsub')]
        options['title']            = "PythonPart speichern unter..."

        self.filename = filedialog.asksaveasfilename(**options)

        return  


    def enable_elements(self):
        """
        Enable elements
        """
        self.enable_found = False
        self.enable_column = False
        self.enable_corbel = False
        self.enable_head = False
        self.enable_recess = False

        return

    def refresh_pal(self, palettename):
        """
        Refresh palette
        """
        self.baseelementevent_id = 0 

        self.refresh_palette_save = True

        self.show_palette(palettename) 

        return


    def save_XML(self):
        """
        Parse and save the XML-file
        """
        self.check_path_name_XML()

        self.fobjfix = open(self.filename,"wb") 

        #set the actual value for enable in the palette - save xml-file
        self.enable_recess = False

        text_id_list = [9003]
        local_str_table, global_str_table = self.build_ele_list[0].get_string_tables()
        dialog_string = Select_Basics.get_choice_by_value(9003, local_str_table, global_str_table, text_id_list)
        self.coord_input.InitFirstElementInput(AllplanIFW.InputStringConvert(dialog_string))

        rough_string = ElementTree.tostring(self.xml_element, encoding='utf-8')
        reparsed = xml.dom.minidom.parseString(rough_string)

        xml_file = reparsed.toprettyxml(encoding="utf-8",indent="    ")

        self.fobjfix.write(xml_file)
        self.fobjfix.close()

        return


    def create_XML_koord(self, build_ele):
        """
        Import basic geometrie values
        """
        self.xml_local_refpkt_x         = build_ele.Local_RefPkt_X.value    
        self.xml_local_refpkt_y         = build_ele.Local_RefPkt_Y.value   
        self.xml_local_refpkt_z         = build_ele.Local_RefPkt_Z.value

        self.xml_offset_refpkt_x        = build_ele.Offset_RefPkt_X.value    
        self.xml_offset_refpkt_y        = build_ele.Offset_RefPkt_Y.value   
        self.xml_offset_refpkt_z        = build_ele.Offset_RefPkt_Z.value

        self.xml_angle_x                = build_ele.Angle_x.value    
        self.xml_angle_y                = build_ele.Angle_y.value   
        self.xml_angle_z                = build_ele.Angle_z.value
        return 


    def create_XML_reinf_flex(self, build_ele, 
                              id_steel_grade = 0, 
                              id_bending_roller = 0, 
                              id_bar_diameter = 0, 
                              id_meshgroup = 0, 
                              id_meshtype = 0, 
                              id_concret_grade = 0, 
                              id_concrete_cover = 0):
        """
        Import reinforcement types
        """
        if id_steel_grade:      #1
            self.xml_steel_grade            = build_ele.SteelGrade.value
        if id_bending_roller:   #2
            self.xml_bending_roller         = build_ele.BendingRoller.value
        if id_bar_diameter:     #3
            self.xml_bar_diameter           = build_ele.BarDiameter.value
        if id_meshgroup:        #4
            self.xml_mesh_group             = build_ele.MeshGroup.value
        if id_meshtype:         #5
            self.xml_mesh_type              = build_ele.MeshType.value
        if id_concret_grade:    #6
            self.xml_concrete_grade         = build_ele.ConcreteGrade.value
        if id_concrete_cover:   #7
            self.xml_concrete_cover         = build_ele.ConcreteCover.value
        return



    def create_XML_reinf_3area(self, build_ele):
        """
        Import placement values for 3 areas
        """
        #Reinforcement: Stirrup area 1
        self.xml_length_stir_1          = build_ele.Length_Stir_1.value
        self.xml_diameter_stir_1        = build_ele.Diameter_Stir_1.value
        self.xml_distance_stir_1        = build_ele.Distance_Stir_1.value

        #Reinforcement: Stirrup area 2
        self.xml_length_stir_2          = build_ele.Length_Stir_2.value
        self.xml_diameter_stir_2        = build_ele.Diameter_Stir_2.value
        self.xml_distance_stir_2        = build_ele.Distance_Stir_2.value

        #Reinforcement: Stirrup area 3
        self.xml_length_stir_3          = build_ele.Length_Stir_3.value
        self.xml_diameter_stir_3        = build_ele.Diameter_Stir_3.value
        self.xml_distance_stir_3        = build_ele.Distance_Stir_3.value
        return




    def create_XML(self, build_ele_start = 3):

        """
        Create the element XML-Tree

        Args:
        build_ele_start > 0 --> PP-Editor_Import   #Adressen-offset:
        """

        if self.xmlcreate == True:

            if self.baseelement_xml == False:
              
                self.xml_element = ElementTree.Element("Element")

                # Basic items: - Style - Modeling
                # example:
                # values_list = [["ModelType1", str(xml_model)], ["Length", str(build_ele.ModelType1.value)], ["Length", str(self.build_ele_list[1].ModelType1.value)]]
                # constraints_list = [["ViewGravityPoint", "Value",  str(xml_gravity_value)],  ["ViewGravityPoint",  "Visible", "False"], ["WithFoundation",  "Visible", "False"]]
                # constraints_condition_list =[["Local_RefPkt_X", "Value",  str(xml_local_refpkt_x), "Test",  "Wert"],["Local_RefPkt_Y", "Test1",  "Wert1", "Test2",  "Wert2"]]


                #Style_Design_Modeling
                #page-nr
                build_ele = self.build_ele_list[1]

                #value_list
                #on export: save as PP
                xml_model = 1   
                xml_found = build_ele.WithFoundation.value
                xml_reinf = build_ele.WithReinforcement.value
                
                if self.input_event == 1001:
                    xml_ifc = "IfcColumn"
                elif self.input_event == 2001:
                    xml_ifc = "IfcBeam"
                elif self.input_event == 3001:
                    xml_ifc = "IfcBeam"
                elif self.input_event == 4001:
                    xml_ifc = "IfcStair" 
                elif self.input_event == 5001:
                    xml_ifc = "IfcSlab"
                elif self.input_event == 6001:
                    xml_ifc = "IfcSlab"                    
                elif self.input_event == 7001:
                    xml_ifc = "IfcFooting" 
                else:
                    xml_ifc = "Undefined"
                    
                #constraints_list
                xml_gravity_value   = "True"
                xml_found_value     = build_ele.WithFoundation.value

                values_list = [
                               ["ModelType1", str(xml_model)], ["WithFoundation", str(xml_found)], ["WithReinforcement", str(xml_reinf)], \
                               ["ViewGravityPoint", "True"], ["IFC_ObjectType", str(xml_ifc)], \
                              ]

                constraints_list = [
                                    ["WithFoundation",  "Visible", "False"], \
                                   ]

                if self.baseelementevent_id == 2001 or self.baseelementevent_id == 5001 or self.baseelementevent_id == 6001 or self.baseelementevent_id == 7001:
                    constraints_list_complement = []
                    constraints_list_complement = [ ["WithReinforcement",  "Visible", "False"]] 
                    constraints_list.extend(constraints_list_complement)


                #Style_Design_Modeling
                self.xml_style("Style_Design_Modeling.pypsub", "1", "StyleMod", True, values_list, True, constraints_list )


                #Style_Design
                #page-nr
                build_ele = self.build_ele_list[2]

                #value_list
                xml_layer               = build_ele.Layer.value
                xml_pen                 = build_ele.Pen.value
                xml_penbylayer          = build_ele.PenByLayer.value
                xml_stroke              = build_ele.Stroke.value
                xml_strokebylayer       = build_ele.PenByLayer.value
                xml_color               = build_ele.Color.value
                xml_colorbylayer        = build_ele.ColorByLayer.value
                xml_surface             = build_ele.Surface.value
                xml_helpconstruction    = build_ele.HelpConstruction.value                
                
                if xml_surface == "": 
                    xml_surface =' \"\" '
                else:
                    xml_surface =' \"' + xml_surface + '\" '
                    
                xml_sectionfillon       = build_ele.SectionFillOn.value
                xml_ret_fill            = build_ele.Ret_Fill.value
                xml_sectionfilling_id   = build_ele.SectionFillingID.value
                xml_sectionhatch_id     = build_ele.SectionHatchID.value
                xml_sectionpattern_id   = build_ele.SectionPatternID.value
                xml_sectionfacestyle_id = build_ele.SectionFaceStyleID.value                    
                    
                             
                values_list = [
                               ["Layer", str(xml_layer)], ["Pen",str(xml_pen)], ["PenByLayer", str(xml_penbylayer)], ["Stroke", str(xml_stroke)], ["StrokeByLayer", str(xml_strokebylayer)], ["Color",str(xml_color)], ["ColorByLayer", str(xml_colorbylayer)], ["Surface", str(xml_surface)], ["HelpConstruction", str(xml_helpconstruction)],
                               ["SectionFillOn", str(xml_sectionfillon)], ["Ret_Fill", str(xml_ret_fill)], ["SectionFillingID", str(xml_sectionfilling_id)], ["SectionHatchID", str(xml_sectionhatch_id)], ["SectionPatternID",str(xml_sectionpattern_id)], ["SectionFaceStyleID", str(xml_sectionfacestyle_id)],
                              ]

                #constraints_list
                constraints_list = []
                self.xml_style("Style_Design.pypsub", "1", "StyleDesign", True, values_list, False, constraints_list)

                self.baseelement_xml = True


            # Basic subroutine: - Geo - Matererial
            if self.input_event > 1000 and self.input_event <= 1099: # column: basic-element or complement-element

                #Corbel - geometry
                #page-nr
                build_ele = self.build_ele_list[build_ele_start]
                #------------------ assign the location parameter - local (reference for the local parts in the column)
                self.create_XML_koord(build_ele)

                #------------------ assign the geometrie parameter
                xml_length                 = build_ele.Length.value
                xml_width                  = build_ele.Width.value
                xml_height                 = build_ele.Height.value
                    
                #Column_Geo_Body_Style
                values_list = [
                               ["Length", str(xml_length) ],["Width", str(xml_width)], ["Height", str(xml_height)], \
                               ["Angle_x", str(self.xml_angle_x) ], ["Angle_y", str(self.xml_angle_y)], ["Angle_z", str(self.xml_angle_z)], \
                               ["Offset_RefPkt_X", str(self.xml_offset_refpkt_x) ], ["Offset_RefPkt_Y", str(self.xml_offset_refpkt_y)], ["Offset_RefPkt_Z", str(self.xml_offset_refpkt_z)], \
                              ]         
                constraints_list = [
                                    ["Local_RefPkt_X", "Value",  str(self.xml_local_refpkt_x)],["Local_RefPkt_Y", "Value",  str(self.xml_local_refpkt_y)],["Local_RefPkt_Z", "Value",  str(self.xml_local_refpkt_z)], \
                                    ["__Interpreter__",  "Value", "True"], ["__FFReinforcement__",  "Value", "False"], \
                                   ]  
                constraints_condition_list =[]

                #element-values: material-id
                self.xml_colmat_nr += 1
                
                if self.xml_colmat_nr > 1: #Staffelstützen              

                    if self.columnposition_xml == 0 : 
                        self.columnposition_xml = 1013

                    #position of additional columns
                    if self.columnposition_xml == 1013:  # middle-middle     
                        calc_x1 = " "
                        calc_x2 = " "
                        calc_y1 = " "                         
                        calc_y2 = " "                    
                                                                         
                    if self.columnposition_xml == 1014:  # middle-left
                        calc_x1 = "-"
                        calc_x2 = "+"
                        calc_y1 = " "                         
                        calc_y2 = " "

                    if self.columnposition_xml == 1015:  # middle-right
                        calc_x1 = "+"
                        calc_x2 = "-"
                        calc_y1 = " "                         
                        calc_y2 = " "

                    if self.columnposition_xml == 1016:  # front-middle
                        calc_x1 = " "
                        calc_x2 = " "
                        calc_y1 = "-"                         
                        calc_y2 = "+"

                    if self.columnposition_xml == 1017:  # front-left
                        calc_x1 = "-"
                        calc_x2 = "+"
                        calc_y1 = "-"                         
                        calc_y2 = "+"

                    if self.columnposition_xml == 1018:  # front-right
                        calc_x1 = "+"
                        calc_x2 = "-"
                        calc_y1 = "-"                         
                        calc_y2 = "+"

                    if self.columnposition_xml == 1019:  # back-middle
                        calc_x1 = " "
                        calc_x2 = " "
                        calc_y1 = "+"                         
                        calc_y2 = "-"

                    if self.columnposition_xml == 1020:  # back-left
                        calc_x1 = "-"
                        calc_x2 = "+"
                        calc_y1 = "+"                         
                        calc_y2 = "-"

                    if self.columnposition_xml == 1021:  # back-right
                        calc_x1 = "+"
                        calc_x2 = "-"
                        calc_y1 = "+"                         
                        calc_y2 = "-"
                                             
                    add_x = " "
                    add_y = " "

                    if (calc_x1 != " " ):
                        add_x = calc_x1 + " Col" + str(self.xml_colmat_nr - 1) + ":Length / 2 " + calc_x2 + " Col" + str(self.xml_colmat_nr) + ":Length / 2"

                    if (calc_y1 != " " ):
                        add_y = calc_y1 + " Col" + str(self.xml_colmat_nr - 1) + ":Width / 2 " + calc_y2 + " Col" + str(self.xml_colmat_nr) + ":Width / 2"

                    constraints_list = [
                                        ["Local_RefPkt_X", "Value",  "Col" + str(self.xml_colmat_nr - 1) + ":Local_RefPkt_X + " + "Col" + str(self.xml_colmat_nr - 1) + ":Offset_RefPkt_X " + add_x], \
                                        ["Local_RefPkt_Y", "Value",  "Col" + str(self.xml_colmat_nr - 1) + ":Local_RefPkt_Y + " + "Col" + str(self.xml_colmat_nr - 1) + ":Offset_RefPkt_Y " + add_y], \
                                        ["Local_RefPkt_Z", "Value",  "Col" + str(self.xml_colmat_nr - 1) + ":Local_RefPkt_Z + " + "Col" + str(self.xml_colmat_nr - 1) + ":Height"], \
                                        ["__Interpreter__",  "Value", "True"], ["__FFReinforcement__",  "Value", "False"], \
                                       ]

                values_list_complement = []
                values_list_complement = [
                                          ["ElementID", str(1000 + self.xml_colmat_nr)], ["ColumnPos", str(self.columnposition_xml)], \
                                         ]
                values_list.extend(values_list_complement)

                self.xml_geo_style("Column_Geo_Body_Style.pypsub", "1", "Col", str(self.xml_colmat_nr),  False, " ", "ColMat" + str(self.xml_colmat_nr), True, values_list, True, constraints_list, False, constraints_condition_list)

                #Style_Material_Body
                #page-nr
                build_ele = self.build_ele_list[build_ele_start + 1]

                self.create_XML_reinf_flex(build_ele, 1, 0, 0, 0, 0, 1, 0)

                self.create_XML_reinf_3area(build_ele)

                xml_use_stirrup_areaIII        = build_ele.Use_Stirrup_AreaIII.value

                xml_concretecoverfront         = build_ele.ConcreteCoverFront.value
                xml_concretecoverback          = build_ele.ConcreteCoverBack.value
                xml_concretecoverleft          = build_ele.ConcreteCoverLeft.value
                xml_concretecoverright         = build_ele.ConcreteCoverRight.value
                xml_concretecovertop           = build_ele.ConcreteCoverTop.value
                xml_concretecoverbottom        = build_ele.ConcreteCoverBottom.value

                #LongidutionalBar - corner bars
                xml_number_corner_bars         = build_ele.Number_Corner_Bars.value
                xml_gab_corner_bars            = build_ele.Gab_Corner_Bars.value
                xml_diameter_longbar_corner    = build_ele.Diameter_LongBar_Corner.value
                xml_overlapping_longbar_corner = build_ele.Overlapping_LongBar_Corner.value
                xml_concretecovertoplongcorner     = build_ele.ConcreteCoverTopLongCorner.value
                xml_concretecoverbottomlongcorner  = build_ele.ConcreteCoverBottomLongCorner.value

                #Longbars-L
                xml_use_longbars_l           = build_ele.Use_Longbars_L.value
                #LongidutionalBar
                xml_count_longbar_l          = build_ele.CountLongBar_L.value 
                xml_diameter_longbar_l       = build_ele.Diameter_LongBar_L.value
                xml_overlapping_longbar_l    = build_ele.Overlapping_LongBar_L.value
                #ConcreteCover_long bars - top - bottom
                xml_concretecovertoplonglaterall         = build_ele.ConcreteCoverTopLongLateralL.value
                xml_concretecoverbottomlonglaterall      = build_ele.ConcreteCoverBottomLongLateralL.value

                #Longbars_W
                xml_use_longbars_w           = build_ele.Use_Longbars_W.value
                #LongidutionalBar
                xml_count_longbar_w          = build_ele.CountLongBar_W.value
                xml_diameter_longbar_w       = build_ele.Diameter_LongBar_W.value
                xml_overlapping_longbar_w    = build_ele.Overlapping_LongBar_W.value
                #ConcreteCover_long bars - top - bottom
                xml_concretecovertoplonglateralw        = build_ele.ConcreteCoverTopLongLateralW.value
                xml_concretecoverbottomlonglateralw     = build_ele.ConcreteCoverBottomLongLateralW.value

                #reinforcement_layer
                xml_layer_stir             = build_ele.Layer_Stir.value
                xml_layer_long_corner      = build_ele.Layer_Long_Corner.value
                xml_layer_long_lateral_l   = build_ele.Layer_Long_Lateral_L.value
                xml_layer_long_lateral_w   = build_ele.Layer_Long_Lateral_W.value

                values_list = [
                               ["SteelGrade", str(self.xml_steel_grade) ],["ConcreteGrade", str(self.xml_concrete_grade) ], \
                               ["Layer_Stir", str(xml_layer_stir) ], \
                               ["Length_Stir_1", str(self.xml_length_stir_1) ],["Diameter_Stir_1", str(self.xml_diameter_stir_1) ],["Distance_Stir_1", str(self.xml_distance_stir_1) ], \
                               ["Length_Stir_2", str(self.xml_length_stir_2) ],["Diameter_Stir_2", str(self.xml_diameter_stir_2) ],["Distance_Stir_2", str(self.xml_distance_stir_2) ], \
                               ["Length_Stir_3", str(self.xml_length_stir_3) ],["Diameter_Stir_3", str(self.xml_diameter_stir_3) ],["Distance_Stir_3", str(self.xml_distance_stir_3) ], \

                               ["Use_Stirrup_AreaIII", str(xml_use_stirrup_areaIII) ], \

                               ["ConcreteCoverFront", str(xml_concretecoverfront) ],["ConcreteCoverBack", str(xml_concretecoverback) ], \
                               ["ConcreteCoverLeft", str(xml_concretecoverleft) ],["ConcreteCoverRight", str(xml_concretecoverright) ], \
                               ["ConcreteCoverTop", str(xml_concretecovertop) ],["ConcreteCoverBottom", str(xml_concretecoverbottom) ], \

                               ["Layer_Long_Corner", str(xml_layer_long_corner) ], \
                               ["Number_Corner_Bars", str(xml_number_corner_bars) ],["Gab_Corner_Bars", str(xml_gab_corner_bars) ],["Diameter_LongBar_Corner", str(xml_diameter_longbar_corner) ], ["Overlapping_LongBar_Corner", str(xml_overlapping_longbar_corner) ], \
                               ["ConcreteCoverTopLongCorner", str(xml_concretecovertoplongcorner) ],["ConcreteCoverBottomLongCorner", str(xml_concretecoverbottomlongcorner) ], \

                               ["Use_Longbars_L", str(xml_use_longbars_l) ], \
                               ["Layer_Long_Lateral_L", str(xml_layer_long_lateral_l) ], \
                               ["CountLongBar_L", str(xml_count_longbar_l) ], ["Diameter_LongBar_L", str(xml_diameter_longbar_l) ], ["Overlapping_LongBar_L", str(xml_overlapping_longbar_l) ], \
                               ["ConcreteCoverTopLongLateralL", str(xml_concretecovertoplonglaterall) ],["ConcreteCoverBottomLongLateralL", str(xml_concretecoverbottomlonglaterall) ], \

                               ["Use_Longbars_W", str(xml_use_longbars_w) ], \
                               ["Layer_Long_Lateral_W", str(xml_layer_long_lateral_w) ], \
                               ["CountLongBar_W", str(xml_count_longbar_w) ], ["Diameter_LongBar_W", str(xml_diameter_longbar_w) ], ["Overlapping_LongBar_W", str(xml_overlapping_longbar_w) ], \
                               ["ConcreteCoverTopLongLateralW", str(xml_concretecovertoplonglateralw) ],["ConcreteCoverBottomLongLateralW", str(xml_concretecoverbottomlonglateralw) ], \
                              ]

                constraints_list = [["WithReinforcement", "Value", "StyleMod:WithReinforcement"]]            
                constraints_condition_list =[]

                self.xml_style_material("Style_Material_Body.pypsub", "1", True, "StyleMod:WithReinforcement", "ColMat" ,  str(self.xml_colmat_nr), True, values_list, True, constraints_list, False, constraints_condition_list)


    
            if self.input_event == 1301: # foundation: complement-element

                #page-nr
                build_ele = self.build_ele_list[build_ele_start]

               #------------------ assign the location parameter - local (reference for the local parts in the column)
                self.create_XML_koord(build_ele)

                #------------------ assign the geometrie parameter 
                xml_length                 = build_ele.Length.value
                xml_width                  = build_ele.Width.value
                xml_thickness              = build_ele.Thickness.value


                #Foundation - Geometry
                #Column_Geo_Found_Style
                values_list = [
                               ["Length", str(xml_length) ],["Width", str(xml_width)], ["Thickness", str(xml_thickness)], \
                               ["Angle_x", str(self.xml_angle_x) ], ["Angle_y", str(self.xml_angle_y)], ["Angle_z", str(self.xml_angle_z)], \
                               ["Offset_RefPkt_X", str(self.xml_offset_refpkt_x) ],["Offset_RefPkt_Y", str(self.xml_offset_refpkt_y)], ["Offset_RefPkt_Z", str(self.xml_offset_refpkt_z)], \
                              ]         
                constraints_list = [
                                    ["Local_RefPkt_X", "Value",  str(self.xml_local_refpkt_x)],["Local_RefPkt_Y", "Value",  str(self.xml_local_refpkt_y)],["Local_RefPkt_Z", "Value", "Col1:Local_RefPkt_Z"], \
                                    ["__Interpreter__",  "Value", "True"], \
                                   ] 
                constraints_condition_list =[]

                #element-values: material-id
                self.xml_foundmat_nr += 1

                values_list_complement = []
                values_list_complement = [
                                          ["ElementID", str(1300 + self.xml_foundmat_nr)], \
                                         ]
                values_list.extend(values_list_complement)

                self.xml_geo_style("Column_Geo_Found_Style.pypsub", "1", "Found", str(self.xml_foundmat_nr),  False, " ", "FoundMat" + str(self.xml_foundmat_nr), True, values_list, True, constraints_list, False, constraints_condition_list)

                
                #Style_Material_Found
                #page-nr
                build_ele = self.build_ele_list[build_ele_start + 1]

                self.create_XML_reinf_flex(build_ele, 1, 1, 0, 0, 0, 1, 1)

                self.create_XML_reinf_3area(build_ele)

                #Overlapping
                xml_overlapping_longbar    = build_ele.Overlapping_LongBar.value

                #------------------ stirrup: placement II/III
                xml_checkboxvbII_III       = build_ele.CheckBoxVBII_III.value

                self.create_XML_reinf_flex(build_ele, 0, 0, 1, 1, 1, 0, 0)

                values_list = [
                               ["SteelGrade", str(self.xml_steel_grade) ],["ConcreteGrade", str(self.xml_concrete_grade) ],["BarDiameter", str(self.xml_bar_diameter) ],["ConcreteCover", str(self.xml_concrete_cover) ], \
                               ["Length_Stir_1", str(self.xml_length_stir_1) ],["Diameter_Stir_1", str(self.xml_diameter_stir_1) ],["Distance_Stir_1", str(self.xml_distance_stir_1) ], \
                               ["Length_Stir_2", str(self.xml_length_stir_2) ],["Diameter_Stir_2", str(self.xml_diameter_stir_2) ],["Distance_Stir_2", str(self.xml_distance_stir_2) ], \
                               ["Length_Stir_3", str(self.xml_length_stir_3) ],["Diameter_Stir_3", str(self.xml_diameter_stir_3) ],["Distance_Stir_3", str(self.xml_distance_stir_3) ], \
                               ["CheckBoxVBII_III", str(xml_checkboxvbII_III) ],["Overlapping_LongBar", str(xml_overlapping_longbar) ], \
                              ]

                constraints_list = [["WithReinforcement", "Value", "StyleMod:WithReinforcement"]]     
                constraints_condition_list =[]
                       
                self.xml_style_material("Style_Material_Found.pypsub", "1", True, "StyleMod:WithReinforcement", "FoundMat" ,  str(self.xml_foundmat_nr), True, values_list, True, constraints_list, False, constraints_condition_list)


            if self.input_event >= 1100 and self.input_event <= 1199: # corbel: complement-element

                #page-nr
                build_ele = self.build_ele_list[build_ele_start]

               #------------------ assign the location parameter - local (reference for the local parts in the column)
                self.create_XML_koord(build_ele)

                #------------------ assign the style parameter
                xml_editor                 = build_ele.__Editor__.value
                xml_parent                 = build_ele.__Parent__.value
                
                #------------------ assign the geometrie parameter 
                xml_length                 = build_ele.Length.value
                xml_width                  = build_ele.Width.value
                xml_thickness              = build_ele.Thickness.value
                xml_haunchheight           = build_ele.HaunchHeight.value

                #width from the column for the corbel 
                xml_widthcolumn            = build_ele.WidthColumn.value 

                #------------------ assign the shape parameter 
                #xml_corbeltype             = build_ele.CorbelType.value
                xml_corbeltype             = build_ele.Corb_Type.value

                #__Editor__
                xml_local_refpkt_z_e       = build_ele.Local_RefPkt_Z_E.value
                xml_angle_z_e              = build_ele.Angle_z_E.value
                xml_widthcolumn_e          = build_ele.WidthColumn_E.value

                xml_startpoint             = build_ele.StartPoint.value
                xml_endpoint               = build_ele.EndPoint.value


                #Corbel - Geometry
                #Column_Geo_Corbel_Style
                values_list = [
                               ["Length", str(xml_length) ],["Width", str(xml_width)], ["Thickness", str(xml_thickness)], ["HaunchHeight", str(xml_haunchheight)], \
                               ["Angle_x", str(self.xml_angle_x) ], ["Angle_y", str(self.xml_angle_y)], ["Angle_z", str(xml_angle_z_e)], \
                               ["Offset_RefPkt_X", str(self.xml_offset_refpkt_x) ], ["Offset_RefPkt_Y", str(self.xml_offset_refpkt_y)], ["Offset_RefPkt_Z", str(self.xml_offset_refpkt_z)], \
                               ["Corb_Type", str(xml_corbeltype)], ["WidthColumn", str(xml_widthcolumn_e)], \
                               ["StartPoint", str(xml_startpoint)], ["EndPoint", str(xml_endpoint)], \
                              ]    

                #calculate the column-number --> on the number the corbel is placed  
                column_nr = 1        
                level_z = 0.
                level_z_save = 0                 
                
                for icount in range (2, len(self.column_dim_list) , 3):
                   level_z = level_z + self.column_dim_list[icount]
                   if level_z < xml_local_refpkt_z_e:                  
                        column_nr += 1 
                        level_z_save = level_z                        
                        
                level_z = 0.
                level_z = level_z_save + self.column_dim_list[((column_nr)*3) -1] 
                    
                diff_z = xml_local_refpkt_z_e - level_z
                
                sting_local_refpkt_x = "Col" + str(column_nr) + ":Local_RefPkt_X + Col" + str(column_nr) + ":Offset_RefPkt_X "
                sting_local_refpkt_y = "Col" + str(column_nr) + ":Local_RefPkt_Y + Col" + str(column_nr) + ":Offset_RefPkt_Y "
                sting_local_refpkt_z = "Col" + str(column_nr) + ":Local_RefPkt_Z + Col" + str(column_nr) + ":Height + (" + str(diff_z) + ")"

                if xml_angle_z_e ==  0.:
                    sting_local_refpkt_x = sting_local_refpkt_x + "+ Col" + str(column_nr) + ":Length / 2"

                if xml_angle_z_e == 90.:
                    sting_local_refpkt_y = sting_local_refpkt_y + "+ Col" + str(column_nr) + ":Width / 2" 

                if xml_angle_z_e == 180.:
                    sting_local_refpkt_x = sting_local_refpkt_x + "- Col" + str(column_nr) + ":Length / 2"

                if xml_angle_z_e == 270.:
                    sting_local_refpkt_y = sting_local_refpkt_y + "- Col" + str(column_nr) + ":Width / 2" 

                                                          
                constraints_list = [
                                    ["__Parent__", "Value", str(xml_parent)], \
                                    ["Local_RefPkt_X", "Value",  sting_local_refpkt_x], ["Local_RefPkt_Y", "Value",  sting_local_refpkt_y], ["Local_RefPkt_Z", "Value", sting_local_refpkt_z], \
#                                    ["Local_RefPkt_X", "Value",  sting_local_refpkt_x], ["Local_RefPkt_Y", "Value",  sting_local_refpkt_y], \
                                    ["__Interpreter__",  "Value", "True"], ["__FFReinforcement__",  "Value", "False"], \
                                   ] 

                #element-values: material-id
                self.xml_corbelmat_nr += 1
                if xml_angle_z_e == 0.0 or xml_angle_z_e == 180.0:
                    constraints_condition_list =[["Width", "Condition",  "Corb"+ str(self.xml_corbelmat_nr) + ":WidthColumn == True", "Value",  "Col" + str(column_nr) + ":Width"]]
                if xml_angle_z_e == 90.0 or xml_angle_z_e == 270.0:
                    constraints_condition_list =[["Width", "Condition",  "Corb"+ str(self.xml_corbelmat_nr) + ":WidthColumn == True", "Value",  "Col" + str(column_nr) + ":Length"]]

                values_list_complement = []
                values_list_complement = [
                                            ["ElementID", str(1100 + self.xml_corbelmat_nr)], \
#                                            ["Local_RefPkt_Z", sting_local_refpkt_z], \
                                         ]
                values_list.extend(values_list_complement)

                self.xml_geo_style("Column_Geo_Corbel_Style_neu.pypsub", "1", "Corb", str(self.xml_corbelmat_nr),  False, " ", "CorbMat" + str(self.xml_corbelmat_nr), True, values_list, True, constraints_list, True, constraints_condition_list)

                #Style_Material_Corbel
                #page-nr
                build_ele = self.build_ele_list[build_ele_start + 1]

                self.create_XML_reinf_flex(build_ele, 1, 0, 0, 0, 0, 1, 1)

                #Corbel-Reinforcement: visibility
                xml_cb_reinf_main_direct   = build_ele.CB_Reinf_Main_Direct.value
                xml_cb_reinf_main_indirect = build_ele.CB_Reinf_Main_Indirect.value

                #Corbel-MainReinforcement-direct: loops
                xml_loop_pices             = build_ele.Loop_Pices.value   
                xml_distance_between_loops = build_ele.Distance_Between_Loops.value            
                xml_loop_pices_level       = build_ele.Loop_Pices_Level.value   
                xml_width_loop             = build_ele.Width_Loop.value   
                xml_distance_loops         = build_ele.Distance_Loops.value
                xml_space_loops            = build_ele.Space_Loops.value
                xml_bardiameter_loop       = build_ele.BarDiameter_Loop.value
                xml_bendingroller_loop1    = build_ele.BendingRoller_Loop1.value  
                xml_bendingroller_loop2    = build_ele.BendingRoller_Loop2.value 
                xml_bendingroller_loop3    = build_ele.BendingRoller_Loop3.value 
                xml_bendingroller_loop4    = build_ele.BendingRoller_Loop4.value                  
                xml_anchorage_length_loop  = build_ele.Anchorage_Length_Loop.value

                #Corbel-Reinforcement: visibility
                xml_cb_reinf_main_direct   = build_ele.CB_Reinf_Main_Direct.value
                xml_cb_reinf_main_indirect = build_ele.CB_Reinf_Main_Indirect.value

                #Corbel-MainReinforcement-indirect: perpendiculary loops
                #angel between top-corbel-surface and reinforcement
                xml_angle_diagonal_bar             = build_ele.Angle_Diagonal_Bar.value

                #distance between internal corner and reinforcement (perpendicular)
                xml_gap_angle_diagonal_bar         = build_ele.Gap_Angle_Diagonal_Bar.value

                #width from the perpendicular bar
                xml_width_diagonal_bar             = build_ele.Width_Diagonal_Bar.value

                # reinforcement-length on the back-side of the column
                xml_anchorage_length_column        = build_ele.Anchorage_Length_Column.value

                # distance between reinforcement and back-side of the column
                xml_anchorage_length_gap_column    = build_ele.Anchorage_Length_Gap_Column.value

                xml_bardiameter_diagonal_bar       = build_ele.BarDiameter_Diagonal_Bar.value
                xml_bendingroller_diagonal_bar1    = build_ele.BendingRoller_Diagonal_Bar1.value
                xml_bendingroller_diagonal_bar2    = build_ele.BendingRoller_Diagonal_Bar2.value
                xml_bendingroller_diagonal_bar3    = build_ele.BendingRoller_Diagonal_Bar3.value
                xml_bendingroller_diagonal_bar4    = build_ele.BendingRoller_Diagonal_Bar4.value

                #Corbel-Reinforcement: stirrups-horizontal
                xml_distance_stir_hor      = build_ele.Distance_Stir_Hor.value           
                xml_bardiameter_stir_hor   = build_ele.BarDiameter_Stir_Hor.value
                xml_bendingroller_stir_hor = build_ele.BendingRoller_Stir_Hor.value

                #Corbel-Reinforcement: stirrups-vertical
                xml_distance_stir_ver      = build_ele.Distance_Stir_Ver.value        
                xml_bardiameter_stir_ver   = build_ele.BarDiameter_Stir_Ver.value
                xml_bendingroller_stir_ver = build_ele.BendingRoller_Stir_Ver.value

                #Corbel-Reinforcement: stirrups-vertical-structural      
                xml_bardiameter_stir_ver_struc    = build_ele.BarDiameter_Stir_Ver_Structural.value
                xml_bendingroller_stir_ver_struc1 = build_ele.BendingRoller_Stir_Ver_Structural1.value
                xml_bendingroller_stir_ver_struc2 = build_ele.BendingRoller_Stir_Ver_Structural2.value
                xml_bendingroller_stir_ver_struc3 = build_ele.BendingRoller_Stir_Ver_Structural3.value

   #             self.create_XML_reinf_flex(build_ele, 1, 1, 0, 0, 0, 1, 0)

                values_list = [
                               ["SteelGrade", str(self.xml_steel_grade) ],["ConcreteGrade", str(self.xml_concrete_grade) ],["ConcreteCover", str(self.xml_concrete_cover) ], \
                               ["Loop_Pices", str(xml_loop_pices) ],["Distance_Between_Loops", str(xml_distance_between_loops) ],["Loop_Pices_Level", str(xml_loop_pices_level) ], \
                               ["Width_Loop", str(xml_width_loop) ],["Distance_Loops", str(xml_distance_loops) ],["Space_Loops", str(xml_space_loops) ], \
                               ["BarDiameter_Loop", str(xml_bardiameter_loop) ],["Anchorage_Length_Loop", str(xml_anchorage_length_loop) ], \
                               ["BendingRoller_Loop1", str(xml_bendingroller_loop1) ], ["BendingRoller_Loop2", str(xml_bendingroller_loop2) ], ["BendingRoller_Loop3", str(xml_bendingroller_loop3) ], ["BendingRoller_Loop4", str(xml_bendingroller_loop4) ], \
                               ["CB_Reinf_Main_Direct", str(xml_cb_reinf_main_direct) ],["CB_Reinf_Main_Indirect", str(xml_cb_reinf_main_indirect) ], \
                               ["Angle_Diagonal_Bar", str(xml_angle_diagonal_bar) ],["Gap_Angle_Diagonal_Bar", str(xml_gap_angle_diagonal_bar) ], ["Width_Diagonal_Bar", str(xml_width_diagonal_bar) ],\
                               ["Anchorage_Length_Column", str(xml_anchorage_length_column) ],["Anchorage_Length_Gap_Column", str(xml_anchorage_length_gap_column) ], ["BarDiameter_Diagonal_Bar", str(xml_bardiameter_diagonal_bar) ], \
                               ["BendingRoller_Diagonal_Bar1", str(xml_bendingroller_diagonal_bar1) ],["BendingRoller_Diagonal_Bar2", str(xml_bendingroller_diagonal_bar2) ],["BendingRoller_Diagonal_Bar3", str(xml_bendingroller_diagonal_bar3) ],["BendingRoller_Diagonal_Bar4", str(xml_bendingroller_diagonal_bar4) ],\
                               ["Distance_Stir_Hor", str(xml_distance_stir_hor) ],["BarDiameter_Stir_Hor", str(xml_bardiameter_stir_hor) ], ["BendingRoller_Stir_Hor", str(xml_bendingroller_stir_hor) ], \
                               ["Distance_Stir_Ver", str(xml_distance_stir_ver) ],["BarDiameter_Stir_Ver", str(xml_bardiameter_stir_ver) ], ["BendingRoller_Stir_Ver", str(xml_bendingroller_stir_ver) ], \
                               ["BarDiameter_Stir_Ver_Structural", str(xml_bardiameter_stir_ver_struc) ],\
                               ["BendingRoller_Stir_Ver_Structural1", str(xml_bendingroller_stir_ver_struc1) ], ["BendingRoller_Stir_Ver_Structural2", str(xml_bendingroller_stir_ver_struc2) ], ["BendingRoller_Stir_Ver_Structural3", str(xml_bendingroller_stir_ver_struc3) ], \
                              ]
                              
                constraints_list = [
                                    ["WithReinforcement", "Value", "StyleMod:WithReinforcement"], \
                                    ["Column_Length", "Value", "Col" + str(column_nr) + ":Length"], ["Column_Width", "Value", "Col" + str(column_nr) + ":Width"], \
                                   ]   

                constraints_condition_list =[["WithReinforcement", "Value", "False", "Condition",  "Corb"+ str(self.xml_corbelmat_nr) + ":ModelHandlingType == True"]]    
                                     
                self.xml_style_material("Style_Material_Corbel_neu.pypsub", "1", True, "StyleMod:WithReinforcement", "CorbMat" ,  str(self.xml_corbelmat_nr), True, values_list, True, constraints_list, True, constraints_condition_list)


            if self.input_event == 1401: # head: complement-element

                #page-nr
                build_ele = self.build_ele_list[build_ele_start]

                #Column_Geo_Head_Style
                #------------------ assign the location parameter - local (reference for the local parts in the column)
                self.create_XML_koord(build_ele)

                xml_height_head                 = build_ele.Height_Head.value

                xml_columnheadtype              = build_ele.Ret_Type.value

                #first part: general values of values_list[]
                values_list = [   
                               ["Ret_Type", str(xml_columnheadtype)], \
                               ["Angle_z", str(self.xml_angle_z)], ["Height_Head", str(xml_height_head)], \
                               ["Offset_RefPkt_X", str(self.xml_offset_refpkt_x) ],["Offset_RefPkt_Y", str(self.xml_offset_refpkt_y)], ["Offset_RefPkt_Z", str(self.xml_offset_refpkt_z)], \
                              ] 

                #------------------ assign the haunch parameter
                xml_haunchinclude               = build_ele.Haunch_include.value
                if xml_haunchinclude == True:
                    xml_haunchheight            = build_ele.Haunch_Height.value
                    xml_haunchwidth_0           = build_ele.HaunchWidth_0.value
                    xml_haunchwidth_90          = build_ele.HaunchWidth_90.value
                    xml_haunchwidth_180         = build_ele.HaunchWidth_180.value
                    xml_haunchwidth_270         = build_ele.HaunchWidth_270.value

                    xml_voute_eq_column_size    = build_ele.Voute_eq_Column_Size.value
                    values_list_complement = []
                    values_list_complement = [ 
                                              ["Haunch_include", str(xml_haunchinclude)], \
                                              ["Haunch_Height", str(xml_haunchheight)], \
                                              ["HaunchWidth_0", str(xml_haunchwidth_0)], ["HaunchWidth_90", str(xml_haunchwidth_90)], ["HaunchWidth_180", str(xml_haunchwidth_180)], ["HaunchWidth_270", str(xml_haunchwidth_270)], \
                                              ["Voute_eq_Column_Size", str(xml_voute_eq_column_size)], \
                                             ]
                    values_list.extend(values_list_complement)


               # xml_height_head                 = build_ele.Height_Head.value
                #fasade
                if  xml_columnheadtype == 1:
                    xml_offset_head             = build_ele.Offset_Head.value 

                    values_list_complement = []
                    values_list_complement = [ 
                                              ["Offset_Head", str(xml_offset_head)], \
                                             ]
                    values_list.extend(values_list_complement)

                #binder
                if  xml_columnheadtype == 2:
                    xml_height_storage_I        = build_ele.Height_Storage_I.value 
                    xml_width_storage_I         = build_ele.Width_Storage_I.value 

                    values_list_complement = []
                    values_list_complement = [ 
                                              ["Height_Storage_I", str(xml_height_storage_I)], ["Width_Storage_I", str(xml_width_storage_I)], \
                                             ]
                    values_list.extend(values_list_complement)

                    xml_binderbothsided         = build_ele.BinderBothSided.value 
                    if  xml_binderbothsided == True:
                        xml_height_storage_II   = build_ele.Height_Storage_II.value 
                        xml_width_storage_II    = build_ele.Width_Storage_II.value 

                        values_list_complement = []
                        values_list_complement = [ 
                                                  ["BinderBothSided", str(xml_binderbothsided)], \
                                                  ["Height_Storage_II", str(xml_height_storage_II)], ["Width_Storage_II", str(xml_width_storage_II)],\
                                                 ]
                        values_list.extend(values_list_complement)


                #niche
                if  xml_columnheadtype == 3:
                    xml_height_niche_I          = build_ele.Height_Niche_I.value 
                    xml_width_niche_I           = build_ele.Width_Niche_I.value 
                    xml_depth_niche_I           = build_ele.Depth_Niche_I.value 

                    values_list_complement = []
                    values_list_complement = [ 
                                              ["Height_Niche_I", str(xml_height_niche_I)], ["Width_Niche_I", str(xml_width_niche_I)], ["Depth_Niche_I", str(xml_depth_niche_I)],\
                                             ]
                    values_list.extend(values_list_complement)

                    xml_nichebothsided          = build_ele.NicheBothSided.value 
                    xml_height_niche_II         = build_ele.Height_Niche_II.value 
                    xml_width_niche_II          = build_ele.Width_Niche_II.value 
                    xml_depth_niche_II          = build_ele.Depth_Niche_II.value 

                    values_list_complement = []
                    values_list_complement = [ 
                                              ["NicheBothSided", str(xml_nichebothsided)], \
                                              ["Height_Niche_II", str(xml_height_niche_II)], ["Width_Niche_II", str(xml_width_niche_II)], ["Depth_Niche_II", str(xml_depth_niche_II)], \
                                             ]
                    values_list.extend(values_list_complement)

                #fork
                if  xml_columnheadtype == 4:
                    xml_height_fork_I           = build_ele.Height_Fork_I.value 
                    xml_fork_right_angeled      = build_ele.Fork_Right_Angeled.value 
                    xml_width_fork_I            = build_ele.Width_Fork_I.value 
                    xml_height_fork_II          = build_ele.Height_Fork_II.value 
                    xml_width_fork_II           = build_ele.Width_Fork_II.value

                    values_list_complement = []
                    values_list_complement = [ 
                                              ["Height_Fork_I", str(xml_height_fork_I)], ["Fork_Right_Angeled", str(xml_fork_right_angeled)], \
                                              ["Width_Fork_I", str(xml_width_fork_I)], ["Height_Fork_II", str(xml_height_fork_II)], ["Width_Fork_II", str(xml_width_fork_II)], \
                                             ]
                    values_list.extend(values_list_complement)

                column_nr = int(len(self.column_dim_list) / 3)
                xml_local_refpkt_x_head = "Col" + str(column_nr) + ":Local_RefPkt_X + Col" + str(column_nr) + ":Offset_RefPkt_X "
                xml_local_refpkt_y_head = "Col" + str(column_nr) + ":Local_RefPkt_Y + Col" + str(column_nr) + ":Offset_RefPkt_Y "
                
                constraints_list = [
                                    ["Local_RefPkt_X", "Value",  str(xml_local_refpkt_x_head)],["Local_RefPkt_Y", "Value",  str(xml_local_refpkt_y_head)],["Local_RefPkt_Z", "Value",  "Col" + str(self.xml_colmat_nr) + ":" + "Local_RefPkt_Z + " + "Col" + str(self.xml_colmat_nr) + ":Height"], \
                                   ] 
                constraints_condition_list =[]

                #element-values: material-id

                values_list_complement = []
                values_list_complement = [
                                            ["ElementID", str(1400 + 1)], \
                                            ]
                values_list.extend(values_list_complement)

                #self.xml_colmat_nr
                self.xml_geo_style("Column_Geo_Head_Style.pypsub", "1", "Head", "1",  False, " ", "HeadMat1", True, values_list, True, constraints_list, False, constraints_condition_list)

                #Style_Material_Head
                #page-nr
                build_ele = self.build_ele_list[build_ele_start + 1]

                values_list = []

                constraints_list = [["Column_Length", "Value", "Col" + str(self.xml_colmat_nr) + ":Length"], ["Column_Width", "Value", "Col" + str(self.xml_colmat_nr) + ":Width"] ]     
                constraints_condition_list =[]

                self.xml_style_material("Style_Material_Head.pypsub", "1", False, " ", "HeadMat" ,  "1", False, values_list, True, constraints_list, False, constraints_condition_list)


            # Basic subroutine: - Geo - Matererial
            if self.input_event == 2001: # binder: basic-element
                #page-nr
                build_ele = self.build_ele_list[build_ele_start]

               #------------------ assign the location parameter - local (reference for the local parts in the binder)
                self.create_XML_koord(build_ele)

                #------------------ assign the geometrie parameter 
                xml_bindertype             = build_ele.BinderType.value

                #shed roof binder geometry
                xml_length                 = build_ele.Length.value
                xml_length_left            = build_ele.Length_Left.value
                xml_length_right           = build_ele.Length_Right.value

                xml_width                  = build_ele.Width.value

                xml_height_begin           = build_ele.Height_Begin.value
                xml_height_middle          = build_ele.Height_Middle.value
                xml_height_end             = build_ele.Height_End.value

                xml_withsupportstart       = build_ele.WithSupportStart.value
                xml_withsupportend         = build_ele.WithSupportEnd.value

                xml_flangeontop            = build_ele.FlangeOnTop.value
                xml_flangeonbottom         = build_ele.FlangeOnBottom.value

                xml_filletstart            = build_ele.FilletStart.value
                xml_filletend              = build_ele.FilletEnd.value

                #saddle roof binder geometry
                xml_saddle_roof_sym                = build_ele.Saddle_Roof_Sym.value

                xml_support_start_length           = build_ele.Support_Start_Length.value
                xml_support_start_height           = build_ele.Support_Start_Height.value
                xml_support_end_length             = build_ele.Support_End_Length.value
                xml_support_end_height             = build_ele.Support_End_Height.value

                xml_flangeontop_width              = build_ele.FlangeOnTop_Width.value
                xml_flangeontop_height             = build_ele.FlangeOnTop_Height.value
                xml_flangeontop_bevel_heigth       = build_ele.FlangeOnTop_Bevel_Heigth.value
                xml_flangeontop_start              = build_ele.FlangeOnTop_Start.value
                xml_flangeontop_end                = build_ele.FlangeOnTop_End.value

                xml_flangeonbottom_width           = build_ele.FlangeOnBottom_Width.value
                xml_flangeonbottom_height          = build_ele.FlangeOnBottom_Height.value
                xml_flangeonbottom_bevel_heigth    = build_ele.FlangeOnBottom_Bevel_Heigth.value
                xml_flangeonbottom_start           = build_ele.FlangeOnBottom_Start.value
                xml_flangeonbottom_end             = build_ele.FlangeOnBottom_End.value

                xml_filletstart_width              = build_ele.FilletStart_Width.value
                xml_filletstart_length             = build_ele.FilletStart_Length.value
                xml_filletstart_bevel_length       = build_ele.FilletStart_Bevel_Length.value

                xml_filletend_width                = build_ele.FilletEnd_Width.value
                xml_filletend_length               = build_ele.FilletEnd_Length.value
                xml_filletend_bevel_length         = build_ele.FilletEnd_Bevel_Length.value

                #Binder - geometry
                #Binder_Geo_Body_Style
                values_list = [
                               ["Angle_x", str(self.xml_angle_x)], ["Angle_y", str(self.xml_angle_y)], ["Angle_z", str(self.xml_angle_z)], \
                               ["BinderType", str(xml_bindertype)],
                               ["Length", str(xml_length) ],["Length_Left", str(xml_length_left)], ["Length_Right", str(xml_length_right)], \
                               ["Width", str(xml_width)], \
                               ["Height_Begin", str(xml_height_begin) ],["Height_Middle", str(xml_height_middle)], ["Height_End", str(xml_height_end)], \

                               ["WithSupportStart", str(xml_withsupportstart) ],["WithSupportEnd", str(xml_withsupportend)], \
                               ["FlangeOnTop", str(xml_flangeontop) ],["FlangeOnBottom", str(xml_flangeonbottom)], \
                               ["FilletStart", str(xml_filletstart) ],["FilletEnd", str(xml_filletend)], \

                               ["Saddle_Roof_Sym", str(xml_saddle_roof_sym)],

                               ["Support_Start_Length", str(xml_support_start_length) ],["Support_Start_Height", str(xml_support_start_height)], \
                               ["Support_End_Length", str(xml_support_end_length) ],["Support_End_Height", str(xml_support_end_height)], \

                               ["FlangeOnTop_Width", str(xml_flangeontop_width) ],["FlangeOnTop_Height", str(xml_flangeontop_height)], \
                               ["FlangeOnTop_Bevel_Heigth", str(xml_flangeontop_bevel_heigth) ],
                               ["FlangeOnTop_Start", str(xml_flangeontop_start) ],["FlangeOnTop_End", str(xml_flangeontop_end)], \

                               ["FlangeOnBottom_Width", str(xml_flangeonbottom_width) ],["FlangeOnBottom_Height", str(xml_flangeonbottom_height)], \
                               ["FlangeOnBottom_Bevel_Heigth", str(xml_flangeonbottom_bevel_heigth) ],
                               ["FlangeOnBottom_Start", str(xml_flangeonbottom_start) ],["FlangeOnBottom_End", str(xml_flangeonbottom_end)], \

                               ["FilletStart_Width", str(xml_filletstart_width) ],["FilletStart_Length", str(xml_filletstart_length)], ["FilletStart_Bevel_Length", str(xml_filletstart_bevel_length)], \
                               ["FilletEnd_Width", str(xml_filletend_width) ],["FilletEnd_Length", str(xml_filletend_length)], ["FilletEnd_Bevel_Length", str(xml_filletend_bevel_length)], \

                               ["Offset_RefPkt_X", str(self.xml_offset_refpkt_x) ],["Offset_RefPkt_Y", str(self.xml_offset_refpkt_y)], ["Offset_RefPkt_Z", str(self.xml_offset_refpkt_z)], \
                              ]         
                constraints_list = [
                                    ["Local_RefPkt_X", "Value",  str(self.xml_local_refpkt_x)],["Local_RefPkt_Y", "Value",  str(self.xml_local_refpkt_y)],["Local_RefPkt_Z", "Value", str(self.xml_local_refpkt_z)], \
                                    ["__Interpreter__",  "Value", "True"], \
                                   ] 
                constraints_condition_list =[]
                
                values_list_complement = []
                values_list_complement = [
                                            ["ElementID", str(2000 + 1)], \
                                            ]
                values_list.extend(values_list_complement)
                
                self.xml_geo_style("Binder_Geo_Body_Style.pypsub", "1", "Binder", "1",  False, " ", "BinderMat" + "1", True, values_list, True, constraints_list, False, constraints_condition_list)

                #Style_Material_Found
                #page-nr
                build_ele = self.build_ele_list[build_ele_start + 1]

                self.create_XML_reinf_flex(build_ele, 1, 1, 0, 0, 0, 1, 1)

                self.create_XML_reinf_3area(build_ele)

                #
                xml_diameter_longbar       = build_ele.Diameter_LongBar.value
                xml_distance_longbar       = build_ele.Distance_LongBar.value

                self.create_XML_reinf_flex(build_ele, 1, 1, 0, 0, 0, 1, 1)

                values_list = [
                               ["SteelGrade", str(self.xml_steel_grade) ],["ConcreteGrade", str(self.xml_concrete_grade) ],["ConcreteCover", str(self.xml_concrete_cover) ], \
                               ["Length_Stir_1", str(self.xml_length_stir_1) ],["Diameter_Stir_1", str(self.xml_diameter_stir_1) ],["Distance_Stir_1", str(self.xml_distance_stir_1) ], \
                               ["Length_Stir_2", str(self.xml_length_stir_2) ],["Diameter_Stir_2", str(self.xml_diameter_stir_2) ],["Distance_Stir_2", str(self.xml_distance_stir_2) ], \
                               ["Length_Stir_3", str(self.xml_length_stir_3) ],["Diameter_Stir_3", str(self.xml_diameter_stir_3) ],["Distance_Stir_3", str(self.xml_distance_stir_3) ], \
                               ["Diameter_LongBar", str(xml_diameter_longbar) ],["Distance_LongBar", str(xml_distance_longbar) ], \
                             ]

                constraints_list = [["WithReinforcement", "Value", "StyleMod:WithReinforcement"]]     
                constraints_condition_list =[]
                       
                self.xml_style_material("Style_Material_Binder.pypsub", "1", True, "StyleMod:WithReinforcement", "BinderMat" ,  "1", True, values_list, True, constraints_list, False, constraints_condition_list)
 
            # Basic subroutine: - Geo - Matererial
            if self.input_event == 3001: # beam: basic-element
                #page-nr
                build_ele = self.build_ele_list[build_ele_start]

               #------------------ assign the location parameter - local (reference for the local parts in the binder)
                self.create_XML_koord(build_ele)

                #------------------ assign the geometrie parameter 
                xml_length                 = build_ele.Length.value
                xml_width                  = build_ele.Width.value
                xml_height                 = build_ele.Height.value

                xml_withsupportstart       = build_ele.WithSupportStart.value
                xml_support_start_length   = build_ele.Support_Start_Length.value
                xml_support_start_height   = build_ele.Support_Start_Height.value

                xml_withsupportend         = build_ele.WithSupportEnd.value
                xml_support_end_length     = build_ele.Support_End_Length.value
                xml_support_end_height     = build_ele.Support_End_Height.value


                #Beam - geometry
                #Beam_Geo_Body_Style
                values_list = [
                               ["Angle_x", str(self.xml_angle_x)], ["Angle_y", str(self.xml_angle_y)], ["Angle_z", str(self.xml_angle_z)], \
                               ["Length", str(xml_length) ],["Width", str(xml_width)], ["Height", str(xml_height)], \

                               ["WithSupportStart", str(xml_withsupportstart) ],["WithSupportEnd", str(xml_withsupportend)], \
                               ["Support_Start_Length", str(xml_support_start_length) ],["Support_Start_Height", str(xml_support_start_height)], \
                               ["Support_End_Length", str(xml_support_end_length) ],["Support_End_Height", str(xml_support_end_height)], \

                               ["Offset_RefPkt_X", str(self.xml_offset_refpkt_x) ],["Offset_RefPkt_Y", str(self.xml_offset_refpkt_y)], ["Offset_RefPkt_Z", str(self.xml_offset_refpkt_z)], \
                              ]         
                constraints_list = [
                                    ["Local_RefPkt_X", "Value",  str(self.xml_local_refpkt_x)],["Local_RefPkt_Y", "Value",  str(self.xml_local_refpkt_y)],["Local_RefPkt_Z", "Value", str(self.xml_local_refpkt_z)], \
                                    ["__Interpreter__",  "Value", "True"], ["__FFReinforcement__",  "Value", "False"], \
                                    ] 
                constraints_condition_list =[]
                
                values_list_complement = []
                values_list_complement = [
                                            ["ElementID", str(3000 + 1)], \
                                            ]
                values_list.extend(values_list_complement)
                
                self.xml_geo_style("Beam_Geo_Body_Style.pypsub", "1", "Beam", "1",  False, " ", "BeamMat" + "1", True, values_list, True, constraints_list, False, constraints_condition_list)

                #Style_Material_Beam
                #page-nr
                build_ele = self.build_ele_list[build_ele_start + 1]

                self.create_XML_reinf_flex(build_ele, 1, 1, 0, 0, 0, 1, 0)

                #
                xml_use_head_reinf_alone      = build_ele.Use_Head_Reinf_Alone.value
                xml_use_stirrup_areaIII       = build_ele.Use_Stirrup_AreaIII.value


                xml_diameter_stir_1           = build_ele.Diameter_Stir_1.value
                xml_distance_stir_1           = build_ele.Distance_Stir_1.value
                xml_length_stir_1             = build_ele.Length_Stir_1.value
                xml_concretecoverbottom       = build_ele.ConcreteCoverBottom.value
                xml_concretecovertop          = build_ele.ConcreteCoverTop.value
                xml_concretecoverleft         = build_ele.ConcreteCoverLeft.value
                xml_concretecoverright        = build_ele.ConcreteCoverRight.value
                xml_concretecoverstartstir    = build_ele.ConcreteCoverStartStir.value
                xml_concretecoverendstir      = build_ele.ConcreteCoverEndStir.value


                xml_diameter_stir_2           = build_ele.Diameter_Stir_2.value
                xml_distance_stir_2           = build_ele.Distance_Stir_2.value
                xml_length_stir_2             = build_ele.Length_Stir_2.value
                xml_diameter_stir_3           = build_ele.Diameter_Stir_3.value
                xml_distance_stir_3           = build_ele.Distance_Stir_3.value
                xml_length_stir_3             = build_ele.Length_Stir_3.value

                xml_countlevbot1              = build_ele.CountLevBot1.value
                xml_dialonglevbot1            = build_ele.DiaLongLevBot1.value
                xml_use_longlevbot2           = build_ele.Use_LongLevBot2.value
                xml_countlevbot2              = build_ele.CountLevBot2.value
                xml_dialonglevbot2            = build_ele.DiaLongLevBot2.value
                xml_distlevbot1_2             = build_ele.DistLevBot1_2.value
                xml_concretecoverstartbot     = build_ele.ConcreteCoverStartBot.value
                xml_concretecoverendbot       = build_ele.ConcreteCoverEndBot.value

                xml_countlevtop1              = build_ele.CountLevTop1.value
                xml_dialonglevtop1            = build_ele.DiaLongLevTop1.value
                xml_use_longlevtop2           = build_ele.Use_LongLevTop2.value
                xml_countlevtop2              = build_ele.CountLevTop2.value
                xml_dialonglevtop2            = build_ele.DiaLongLevTop2.value
                xml_distlevtop1_2             = build_ele.DistLevTop1_2.value
                xml_concretecoverstarttop     = build_ele.ConcreteCoverStartTop.value
                xml_concretecoverendtop       = build_ele.ConcreteCoverEndTop.value

                xml_counlLat                  = build_ele.CountLat.value
                xml_dialonglat                = build_ele.DiaLongLat.value
                xml_distlat1                  = build_ele.DistLat1.value
                xml_distlat1stirrup           = build_ele.DistLat1Stirrup.value
                xml_distlat1auto              = build_ele.DistLat1Auto.value

                xml_stirrup_head_start_diameter        = build_ele.Stirrup_Head_Start_Diameter.value
                xml_stirrup_head_start_distance        = build_ele.Stirrup_Head_Start_Distance.value
                xml_concretecoverheadleftbottom        = build_ele.ConcreteCoverHeadLeftBottom.value
                xml_concretecoverheadlefttop           = build_ele.ConcreteCoverHeadLeftTop.value
                xml_concretecoverheadleftleft          = build_ele.ConcreteCoverHeadLeftLeft.value
                xml_concretecoverheadleftright         = build_ele.ConcreteCoverHeadLeftRight.value
                xml_concretecoverheadleftstart         = build_ele.ConcreteCoverHeadLeftStart.value
                xml_slip_in_bracket_head_start_hor_diameter       = build_ele.Slip_In_Bracket_Head_Start_Hor_Diameter.value
                xml_slip_in_bracket_head_start_hor_distance       = build_ele.Slip_In_Bracket_Head_Start_Hor_Distance.value
                xml_slip_in_bracket_head_start_hor_length         = build_ele.Slip_In_Bracket_Head_Start_Hor_Length.value
                xml_slip_in_bracket_head_start_ver_diameter       = build_ele.Slip_In_Bracket_Head_Start_Ver_Diameter.value
                xml_slip_in_bracket_head_start_ver_piece          = build_ele.Slip_In_Bracket_Head_Start_Ver_Piece.value
                xml_slip_in_bracket_head_start_ver_length_top     = build_ele.Slip_In_Bracket_Head_Start_Ver_Length_Top.value
                xml_slip_in_bracket_head_start_ver_length_bottom  = build_ele.Slip_In_Bracket_Head_Start_Ver_Length_Bottom.value


                xml_stirrup_head_end_diameter          = build_ele.Stirrup_Head_End_Diameter.value
                xml_stirrup_head_end_distance          = build_ele.Stirrup_Head_End_Distance.value
                xml_concretecoverheadrightbottom       = build_ele.ConcreteCoverHeadRightBottom.value
                xml_concretecoverheadrighttop          = build_ele.ConcreteCoverHeadRightTop.value
                xml_concretecoverheadrightleft         = build_ele.ConcreteCoverHeadRightLeft.value
                xml_concretecoverheadrightright        = build_ele.ConcreteCoverHeadRightRight.value
                xml_concretecoverheadrightstart        = build_ele.ConcreteCoverHeadRightStart.value
                xml_slip_in_bracket_head_end_hor_diameter         = build_ele.Slip_In_Bracket_Head_End_Hor_Diameter.value
                xml_slip_in_bracket_head_end_hor_distance         = build_ele.Slip_In_Bracket_Head_End_Hor_Distance.value
                xml_slip_in_bracket_head_end_hor_length           = build_ele.Slip_In_Bracket_Head_End_Hor_Length.value
                xml_slip_in_bracket_head_end_ver_diameter         = build_ele.Slip_In_Bracket_Head_End_Ver_Diameter.value
                xml_slip_in_bracket_head_end_ver_piece            = build_ele.Slip_In_Bracket_Head_End_Ver_Piece.value
                xml_slip_in_bracket_head_end_ver_length_top       = build_ele.Slip_In_Bracket_Head_End_Ver_Length_Top.value
                xml_slip_in_bracket_head_end_ver_length_bottom    = build_ele.Slip_In_Bracket_Head_End_Ver_Length_Bottom.value

                xml_layer_stir              = build_ele.Layer_Stir.value
                xml_layer_long_bottom       = build_ele.Layer_Long_Bottom.value
                xml_layer_long_top          = build_ele.Layer_Long_Top.value
                xml_layer_long_lateral      = build_ele.Layer_Long_Lateral.value
                xml_layer_head_start        = build_ele.Layer_Head_Start.value
                xml_layer_head_end          = build_ele.Layer_Head_End.value

                values_list = [
                               ["SteelGrade", str(self.xml_steel_grade) ],["ConcreteGrade", str(self.xml_concrete_grade) ],["BendingRoller", str(self.xml_bending_roller) ],\
                               ["Use_Head_Reinf_Alone", str(xml_use_head_reinf_alone) ], ["Use_Stirrup_AreaIII", str(xml_use_stirrup_areaIII) ], \

                               ["Layer_Stir", str(xml_layer_stir) ], \
                               ["Diameter_Stir_1", str(xml_diameter_stir_1) ],["Distance_Stir_1", str(xml_distance_stir_1) ],["Length_Stir_1", str(xml_length_stir_1) ], \
                               ["ConcreteCoverBottom", str(xml_concretecoverbottom) ],["ConcreteCoverTop", str(xml_concretecovertop) ],["ConcreteCoverLeft", str(xml_concretecoverleft) ],["ConcreteCoverRight", str(xml_concretecoverright) ], \
                               ["ConcreteCoverStartStir", str(xml_concretecoverstartstir) ],["ConcreteCoverEndStir", str(xml_concretecoverendstir) ], \
                               ["Diameter_Stir_2", str(xml_diameter_stir_2) ],["Distance_Stir_2", str(xml_distance_stir_2) ],["Length_Stir_2", str(xml_length_stir_2) ], \
                               ["Diameter_Stir_3", str(xml_diameter_stir_3) ],["Distance_Stir_3", str(xml_distance_stir_3) ],["Length_Stir_3", str(xml_length_stir_3) ], \

                               ["Layer_Long_Bottom", str(xml_layer_long_bottom) ], \
                               ["CountLevBot1", str(xml_countlevbot1) ],["DiaLongLevBot1", str(xml_dialonglevtop1) ], \
                               ["Use_LongLevBot2", str(xml_use_longlevbot2) ], \
                               ["CountLevBot2", str(xml_countlevbot2) ],["DiaLongLevBot2", str(xml_dialonglevbot2) ],["DistLevBot1_2", str(xml_distlevbot1_2) ], \
                               ["ConcreteCoverStartBot", str(xml_concretecoverstartbot) ],["ConcreteCoverEndBot", str(xml_concretecoverendbot) ], \

                               ["Layer_Long_Top", str(xml_layer_long_top) ], \
                               ["CountLevTop1", str(xml_countlevtop1) ],["DiaLongLevTop1", str(xml_diameter_stir_1) ], \
                               ["Use_LongLevTop2", str(xml_use_longlevtop2) ], \
                               ["CountLevTop2", str(xml_countlevtop2) ],["DiaLongLevTop2", str(xml_dialonglevtop2) ],["DistLevTop1_2", str(xml_distlevtop1_2) ], \
                               ["ConcreteCoverStartTop", str(xml_concretecoverstarttop) ],["ConcreteCoverEndTop", str(xml_concretecoverendtop) ], \

                               ["Layer_Long_Lateral", str(xml_layer_long_lateral) ], \
                               ["CountLat", str(xml_counlLat) ],["DiaLongLat", str(xml_dialonglat) ],["DistLat1", str(xml_distlat1) ], \
                               ["DistLat1Stirrup", str(xml_distlat1stirrup) ], \
                               ["DistLat1Auto", str(xml_distlat1auto) ], \

                               ["Layer_Head_End", str(xml_layer_head_end) ], \
                               ["Stirrup_Head_Start_Diameter", str(xml_stirrup_head_start_diameter) ],["Stirrup_Head_Start_Distance", str(xml_stirrup_head_start_distance) ], \
                               ["ConcreteCoverHeadLeftBottom", str(xml_concretecoverheadleftbottom) ],["ConcreteCoverHeadLeftTop", str(xml_concretecoverheadlefttop) ],["ConcreteCoverHeadLeftLeft", str(xml_concretecoverheadleftleft) ],["ConcreteCoverHeadLeftRight", str(xml_concretecoverheadleftright) ],["ConcreteCoverHeadLeftStart", str(xml_concretecoverheadleftstart) ], \
                               ["Slip_In_Bracket_Head_Start_Hor_Diameter", str(xml_slip_in_bracket_head_start_hor_diameter) ],["Slip_In_Bracket_Head_Start_Hor_Distance", str(xml_slip_in_bracket_head_start_hor_distance) ],["Slip_In_Bracket_Head_Start_Hor_Length", str(xml_slip_in_bracket_head_start_hor_length) ], \
                               ["Slip_In_Bracket_Head_Start_Ver_Diameter", str(xml_slip_in_bracket_head_start_ver_diameter) ],["Slip_In_Bracket_Head_Start_Ver_Piece", str(xml_slip_in_bracket_head_start_ver_piece) ],["Slip_In_Bracket_Head_Start_Ver_Length_Top", str(xml_slip_in_bracket_head_start_ver_length_top) ],["Slip_In_Bracket_Head_Start_Ver_Length_Bottom", str(xml_slip_in_bracket_head_start_ver_length_bottom) ], \

                               ["Stirrup_Head_End_Diameter", str(xml_stirrup_head_end_diameter) ],["Stirrup_Head_End_Distance", str(xml_stirrup_head_end_distance) ], \
                               ["ConcreteCoverHeadRightBottom", str(xml_concretecoverheadrightbottom) ],["ConcreteCoverHeadRightTop", str(xml_concretecoverheadrighttop) ],["ConcreteCoverHeadRightLeft", str(xml_concretecoverheadrightleft) ],["ConcreteCoverHeadRightRight", str(xml_concretecoverheadrightright) ],["ConcreteCoverHeadRightStart", str(xml_concretecoverheadrightstart) ], \
                               ["Slip_In_Bracket_Head_End_Hor_Diameter", str(xml_slip_in_bracket_head_end_hor_diameter) ],["Slip_In_Bracket_Head_End_Hor_Distance", str(xml_slip_in_bracket_head_end_hor_distance) ],["Slip_In_Bracket_Head_End_Hor_Length", str(xml_slip_in_bracket_head_end_hor_length) ], \
                               ["Slip_In_Bracket_Head_End_Ver_Diameter", str(xml_slip_in_bracket_head_end_ver_diameter) ],["Slip_In_Bracket_Head_End_Ver_Piece", str(xml_slip_in_bracket_head_end_ver_piece) ],["Slip_In_Bracket_Head_End_Ver_Length_Top", str(xml_slip_in_bracket_head_end_ver_length_top) ],["Slip_In_Bracket_Head_End_Ver_Length_Bottom", str(xml_slip_in_bracket_head_end_ver_length_bottom) ], \
                              ]

                constraints_list = [
                                    ["WithReinforcement", "Value", "StyleMod:WithReinforcement"], \
                                    ["Reinf_Head_Start", "Value", "True if Beam1:WithSupportStart == True else False"], \
                                    ["Reinf_Head_End", "Value", "True if Beam1:WithSupportEnd == True else False"], \
                                   ]     
                constraints_condition_list =[]
                       
                self.xml_style_material("Style_Material_Beam.pypsub", "1", True, "StyleMod:WithReinforcement", "BeamMat" ,  "1", True, values_list, True, constraints_list, False, constraints_condition_list)
  

            if self.input_event > 3100 and self.input_event <= 3199: # cantilever: complement-element
                #page-nr
                build_ele = self.build_ele_list[build_ele_start]

               #------------------ assign the location parameter - local (reference for the local parts in the cantilever)
                self.create_XML_koord(build_ele)

                #------------------ assign the style parameter
 #               xml_editor                 = build_ele.__Editor__.value

                #------------------ assign the geometrie parameter 
                xml_length                      = build_ele.Length.value
                xml_width                       = build_ele.Width.value
                xml_cantileverwidth             = build_ele.CantileverWidth.value
                xml_cantileverheight            = build_ele.CantileverHeight.value
                xml_cantileverreduction_front   = build_ele.CantileverReduction_Front.value
                xml_cantileverreduction_back    = build_ele.CantileverReduction_Back.value


                #Corbel - Geometrie
                #Beam_Geo_Cantilever_Style
                values_list = [
                               ["Angle_z", str(self.xml_angle_z)], \
                               ["Offset_RefPkt_X", str(self.xml_offset_refpkt_x) ], ["Offset_RefPkt_Z", str(self.xml_offset_refpkt_z)], \
                               ["CantileverWidth", str(xml_cantileverwidth)], ["CantileverHeight", str(xml_cantileverheight)], \
                               ["CantileverReduction_Front", str(xml_cantileverreduction_front)], ["CantileverReduction_Back", str(xml_cantileverreduction_back)], \
                              ]    

                if self.xml_angle_z ==   0.:
                    sting_local_refpkt_y = "- Beam1" + ":Width / 2"
                if self.xml_angle_z == 180.:
                    sting_local_refpkt_y = "+ Beam1" + ":Width / 2" 

                string_length_cantilever =  "+ Beam1" + ":Length" 
                                                                               
                constraints_list = [
                                    ["Length", "Value", "Beam1:Length"], ["Length", "Visible", "False"], \
                                    ["Width",  "Value", "Beam1:Width"], ["Width", "Visible", "False"],\
                                    ["Angle_x",  "Value", str(self.xml_angle_x) ], ["Angle_y",  "Value", str(self.xml_angle_y)], \
                                    ["Offset_RefPkt_Y", "Value", str(self.xml_offset_refpkt_y)],["Offset_RefPkt_Y", "Visible", "False"], \
                                    ["Local_RefPkt_X", "Value",  str(self.xml_local_refpkt_x)], ["Local_RefPkt_Y", "Value",  sting_local_refpkt_y], ["Local_RefPkt_Z", "Value", str(self.xml_local_refpkt_z)], \
                                    ["__Editor2Cantilever__",  "Value", "True"], \
                                    ["__Interpreter__",  "Value", "True"], \

                                    ] 

                constraints_condition_list =[]

                #element-values: material-id
                self.xml_cantlilevermat_nr += 1

                values_list_complement = []
                values_list_complement = [
                                            ["ElementID", str(3100 + self.xml_cantlilevermat_nr)], \
                                            ]
                values_list.extend(values_list_complement)
                
                self.xml_geo_style("Beam_Geo_Cantilever_Style.pypsub", "1", "BeamCant", str(self.xml_cantlilevermat_nr),  False, " ", "BeamCantMat" + str(self.xml_cantlilevermat_nr), True, values_list, True, constraints_list, False, constraints_condition_list)

                #Style_Material_Cantilever
                #page-nr
                build_ele = self.build_ele_list[build_ele_start + 1]

                self.create_XML_reinf_flex(build_ele, 1, 1, 0, 0, 0, 1, 1)

                #Stirrup area 1
                xml_diameter_stir_1        = build_ele.Diameter_Stir_1.value
                xml_distance_stir_1        = build_ele.Distance_Stir_1.value

                #Longbar
                xml_diameter_longbar       = build_ele.Diameter_LongBar.value
                xml_distance_longbar       = build_ele.Distance_LongBar.value

                self.create_XML_reinf_flex(build_ele, 0, 0, 1, 1, 1, 0, 0)

                values_list = [
                               ["SteelGrade", str(self.xml_steel_grade) ],["ConcreteGrade", str(self.xml_concrete_grade) ],["BarDiameter", str(self.xml_bar_diameter) ],["ConcreteCover", str(self.xml_concrete_cover) ], \
                               ["Diameter_Stir_1", str(xml_diameter_stir_1) ],["Distance_Stir_1", str(xml_distance_stir_1) ], \
                               ["Diameter_LongBar", str(xml_diameter_longbar) ],["Distance_LongBar", str(xml_distance_longbar) ], \
                              ]

                constraints_list = [["WithReinforcement", "Value", "StyleMod:WithReinforcement"]]     
                constraints_condition_list =[]
                       
                self.xml_style_material("Style_Material_Cantilever.pypsub", "1", True, "StyleMod:WithReinforcement", "BeamCantMat" ,  str(self.xml_cantlilevermat_nr), True, values_list, True, constraints_list, False, constraints_condition_list)


            #Stair
            # Basic subroutine: - Geo - Matererial
            if self.input_event == 4001: # stair: basic-element

                #page-nr
                build_ele = self.build_ele_list[build_ele_start]

               #------------------ assign the location parameter - local (reference for the local parts in the binder)
                self.create_XML_koord(build_ele)

                xml_landing_left_length     = build_ele.LandingLeftLength.value
                xml_landing_left_thickness  = build_ele.LandingLeftThickness.value
                xml_landing_right_length    = build_ele.LandingRightLength.value
                xml_landing_right_thickness = build_ele.LandingRightThickness.value

                xml_support_left_length     = build_ele.SupportLeftLength.value
                xml_support_left_height     = build_ele.SupportLeftHeight.value
                xml_support_right_length    = build_ele.SupportRightLength.value
                xml_support_right_height    = build_ele.SupportRightHeight.value

                xml_flightstair_thickness   = build_ele.FlightStairThickness.value
                xml_flightstair_width       = build_ele.FlightStairWidth.value
                xml_step_count              = build_ele.StepCount.value
                xml_step_width              = build_ele.StepWidth.value
        
                xml_step_height             = build_ele.StepHeight.value
                xml_step_height_f           = build_ele.StepHeight_F.value
                xml_step_height_l           = build_ele.StepHeight_L.value

                #------------------ type of support (left/right)
                xml_supporttype_left        = build_ele.Supporttype_Left.value   
                xml_supporttype_right       = build_ele.Supporttype_Right.value             

                # use substructure under the left landing
                xml_substructure            = build_ele.Substructure.value 
                xml_substructureheight      = build_ele.SubstructureHeight.value 
                xml_substructurewidth       = build_ele.SubstructureWidth.value 
        
                # use addlandingleft
                xml_addlandingleft            = build_ele.AddLandingLeft.value 
                xml_addlandingleftlengthleft  = build_ele.AddLandingLeftLengthLeft.value 
                xml_addlandingleftlengthright = build_ele.AddLandingLeftLengthRight.value 
        
                # use addlandingright
                xml_addlandingright            = build_ele.AddLandingRight.value 
                xml_addlandingrightlengthleft  = build_ele.AddLandingRightLengthLeft.value 
                xml_addlandingrightlengthright = build_ele.AddLandingRightLengthRight.value 
        
                # minimize error on the left side: no substructure 
                if xml_supporttype_left > 0:
                    xml_substructure = False
                 #   build_ele_list[0].Substructure.value = False

                values_list = []

                #use pointsupport?
                if xml_supporttype_left == 0 :
                    xml_addlandingleftpointsupport = build_ele.AddLandingLeftPointSupport.value 
                    # use supporttype = 0 - point support
                    if xml_addlandingleftpointsupport == True:
                        xml_psupportleftlength      = build_ele.PSupportLeftLength.value 
                        xml_psupportleftwidth       = build_ele.PSupportLeftWidth.value 
                        xml_psupportleftheight      = build_ele.PSupportLeftHeight.value 
                        xml_psupportleftoffsetxl    = build_ele.PSupportLeftOffsetXL.value 
                        xml_psupportleftoffsetxr    = build_ele.PSupportLeftOffsetXR.value 
                        xml_psupportleftoffsetzuk   = build_ele.PSupportLeftOffsetZUK.value   

                        values_list_complement = []
                        values_list_complement = [ 
                                                  ["AddLandingLeftPointSupport", str(xml_addlandingleftpointsupport)], \
                                                  ["PSupportLeftLength", str(xml_psupportleftlength) ],["PSupportLeftWidth", str(xml_psupportleftwidth)], ["PSupportLeftHeight", str(xml_psupportleftheight) ], \
                                                  ["PSupportLeftOffsetXL", str(xml_psupportleftoffsetxl)], ["PSupportLeftOffsetXR", str(xml_psupportleftoffsetxr)], \
                                                  ["PSupportLeftOffsetZUK", str(xml_psupportleftoffsetzuk) ], \
                                                  ]     
                        values_list.extend(values_list_complement)                                                                                           
      
                # use supporttype = 2 - point support
                if xml_supporttype_left == 2:
                    xml_psupportleftlength      = build_ele.PSupportLeftLength.value 
                    xml_psupportleftwidth       = build_ele.PSupportLeftWidth.value 
                    xml_psupportleftheight      = build_ele.PSupportLeftHeight.value 
                    xml_psupportleftoffsetxl    = build_ele.PSupportLeftOffsetXL.value 
                    xml_psupportleftoffsetxr    = build_ele.PSupportLeftOffsetXR.value 
                    xml_psupportleftoffsetzuk   = build_ele.PSupportLeftOffsetZUK.value 

                    values_list_complement = []
                    values_list_complement = [ 
                                              ["PSupportLeftLength", str(xml_psupportleftlength) ],["PSupportLeftWidth", str(xml_psupportleftwidth)], ["PSupportLeftHeight", str(xml_psupportleftheight) ], \
                                              ["PSupportLeftOffsetXL", str(xml_psupportleftoffsetxl)], ["PSupportLeftOffsetXR", str(xml_psupportleftoffsetxr)],\
                                              ["PSupportLeftOffsetZUK", str(xml_psupportleftoffsetzuk) ], \
                                             ]     
                    values_list.extend(values_list_complement)                             

                #use pointsupport?
                if xml_supporttype_right == 0 :
                    xml_addlandingrightpointsupport = build_ele.AddLandingRightPointSupport.value 
                    # use supporttype = 0 - point support
                    if xml_addlandingrightpointsupport == True:
                        xml_psupportrightlength      = build_ele.PSupportRightLength.value 
                        xml_psupportrightwidth       = build_ele.PSupportRightWidth.value 
                        xml_psupportrightheight      = build_ele.PSupportRightHeight.value 
                        xml_psupportrightoffsetxl    = build_ele.PSupportRightOffsetXL.value 
                        xml_psupportrightoffsetxr    = build_ele.PSupportRightOffsetXR.value 
                        xml_psupportrightoffsetzuk   = build_ele.PSupportRightOffsetZUK.value

                        values_list_complement = []
                        values_list_complement = [ 
                                                  ["AddLandingRightPointSupport", str(xml_addlandingrightpointsupport)], \
                                                  ["PSupportRightLength", str(xml_psupportrightlength) ],["PSupportRightWidth", str(xml_psupportrightwidth)], ["PSupportRightHeight", str(xml_psupportrightheight) ],\
                                                  ["PSupportRightOffsetXL", str(xml_psupportrightoffsetxl)], ["PSupportRightOffsetXR", str(xml_psupportrightoffsetxr)],\
                                                  ["PSupportRightOffsetZUK", str(xml_psupportrightoffsetzuk) ], \
                                                 ]     
                        values_list.extend(values_list_complement)            

                if xml_supporttype_right == 2:
                    xml_psupportrightlength      = build_ele.PSupportRightLength.value 
                    xml_psupportrightwidth       = build_ele.PSupportRightWidth.value 
                    xml_psupportrightheight      = build_ele.PSupportRightHeight.value 
                    xml_psupportrightoffsetxl    = build_ele.PSupportRightOffsetXL.value 
                    xml_psupportrightoffsetxr    = build_ele.PSupportRightOffsetXR.value 
                    xml_psupportrightoffsetzuk   = build_ele.PSupportRightOffsetZUK.value

                    values_list_complement = []
                    values_list_complement = [ 
                                              ["PSupportRightLength", str(xml_psupportrightlength) ],["PSupportRightWidth", str(xml_psupportrightwidth)], ["PSupportRightHeight", str(xml_psupportrightheight) ],\
                                              ["PSupportRightOffsetXL", str(xml_psupportrightoffsetxl)], ["PSupportRightOffsetXR", str(xml_psupportrightoffsetxr)],\
                                              ["PSupportRightOffsetZUK", str(xml_psupportrightoffsetzuk) ], \
                                             ]     
                    values_list.extend(values_list_complement) 


                # landing-left side: corbel or support
                # corbel landing-left: left side 
                xml_addlandingleftcorbelleft     = build_ele.AddLandingLeftCorbelLeft.value  
                if xml_addlandingleftcorbelleft  == True:
                    xml_addlandingleftcorbelleftheight     = build_ele.AddLandingLeftCorbelLeftHeight.value 
                    xml_addlandingleftcorbelleftwidth      = build_ele.AddLandingLeftCorbelLeftWidth.value 

                    values_list_complement = []
                    values_list_complement = [ 
                                              ["AddLandingLeftCorbelLeft", str(xml_addlandingleftcorbelleft)], \
                                              ["AddLandingLeftCorbelLeftHeight", str(xml_addlandingleftcorbelleftheight) ],["AddLandingLeftCorbelLeftWidth", str(xml_addlandingleftcorbelleftwidth)], \
                                             ]     
                    values_list.extend(values_list_complement) 
                                 
                # corbel landing-left: right side   
                xml_addlandingleftcorbelright     = build_ele.AddLandingLeftCorbelRight.value  
                if xml_addlandingleftcorbelright  == True:
                    xml_addlandingleftcorbelrightheight    = build_ele.AddLandingLeftCorbelRightHeight.value 
                    xml_addlandingleftcorbelrightwidth     = build_ele.AddLandingLeftCorbelRightWidth.value 

                    values_list_complement = []
                    values_list_complement = [ 
                                              ["AddLandingLeftCorbelRight", str(xml_addlandingleftcorbelright)], \
                                              ["AddLandingLeftCorbelRightHeight", str(xml_addlandingleftcorbelrightheight) ],["AddLandingLeftCorbelRightWidth", str(xml_addlandingleftcorbelrightwidth)], \
                                             ]     
                    values_list.extend(values_list_complement)

                
                # support landing-left: left side 
                xml_addlandingleftsupportleft     = build_ele.AddLandingLeftSupportLeft.value  
                if xml_addlandingleftsupportleft  == True:

                    values_list_complement = []
                    values_list_complement = [ 
                                              ["AddLandingLeftSupportLeft", str(xml_addlandingleftsupportleft)], \
                                             ]     
                    values_list.extend(values_list_complement)

                    xml_addlandingleftsupportlefttopuse          = build_ele.AddLandingLeftSupportLeftTopUse.value  
                    if xml_addlandingleftsupportlefttopuse  == True:
                        xml_addlandingleftsupportleftlengthtop    = build_ele.AddLandingLeftSupportLeftLengthTop.value 
                        xml_addlandingleftsupportleftheighttop    = build_ele.AddLandingLeftSupportLeftHeightTop.value 
                        xml_addlandingleftsupportleftwidthtop     = build_ele.AddLandingLeftSupportLeftWidthTop.value 
                        xml_addlandingleftsupportleftoffsettop    = build_ele.AddLandingLeftSupportLeftOffsetTop.value 

                        values_list_complement = []
                        values_list_complement = [ 
                                                  ["AddLandingLeftSupportLeftTopUse", str(xml_addlandingleftsupportlefttopuse)], \
                                                  ["AddLandingLeftSupportLeftLengthTop",str(xml_addlandingleftsupportleftlengthtop)],\
                                                  ["AddLandingLeftSupportLeftHeightTop",str(xml_addlandingleftsupportleftheighttop)],\
                                                  ["AddLandingLeftSupportLeftWidthTop",str(xml_addlandingleftsupportleftwidthtop)],\
                                                  ["AddLandingLeftSupportLeftOffsetTop",str(xml_addlandingleftsupportleftoffsettop)],\
                                                 ]     
                        values_list.extend(values_list_complement)


                    xml_addlandingleftsupportleftbottomuse          = build_ele.AddLandingLeftSupportLeftBottomUse.value  
                    if xml_addlandingleftsupportleftbottomuse  == True:
                        xml_addlandingleftsupportleftlengthbottom    = build_ele.AddLandingLeftSupportLeftLengthBottom.value 
                        xml_addlandingleftsupportleftheightbottom    = build_ele.AddLandingLeftSupportLeftHeightBottom.value 
                        xml_addlandingleftsupportleftwidthbottom     = build_ele.AddLandingLeftSupportLeftWidthBottom.value 
                        xml_addlandingleftsupportleftoffsetbottom    = build_ele.AddLandingLeftSupportLeftOffsetBottom.value 

                        values_list_complement = []
                        values_list_complement = [ 
                                                  ["AddLandingLeftSupportLeftBottomUse", str(xml_addlandingleftsupportleftbottomuse)], \
                                                  ["AddLandingLeftSupportLeftLengthBottom",str(xml_addlandingleftsupportleftlengthbottom)],\
                                                  ["AddLandingLeftSupportLeftHeightBottom",str(xml_addlandingleftsupportleftheightbottom)],\
                                                  ["AddLandingLeftSupportLeftWidthBottom",str(xml_addlandingleftsupportleftwidthbottom)],\
                                                  ["AddLandingLeftSupportLeftOffsetBottom",str(xml_addlandingleftsupportleftoffsetbottom)],\
                                                 ]     
                        values_list.extend(values_list_complement)

    
                # support landing-left: right side            
                xml_addlandingleftsupportright     = build_ele.AddLandingLeftSupportRight.value  
                if xml_addlandingleftsupportright  == True:
                    values_list_complement = []
                    values_list_complement = [ 
                                              ["AddLandingLeftSupportRight", str(xml_addlandingleftsupportright)], \
                                             ]     
                    values_list.extend(values_list_complement)

                    xml_addlandingleftsupportrighttopuse         = build_ele.AddLandingLeftSupportRightTopUse.value  
                    if xml_addlandingleftsupportrighttopuse  == True:
                            xml_addlandingleftsupportrightlengthtop    = build_ele.AddLandingLeftSupportRightLengthTop.value 
                            xml_addlandingleftsupportrightheighttop    = build_ele.AddLandingLeftSupportRightHeightTop.value 
                            xml_addlandingleftsupportrightwidthtop     = build_ele.AddLandingLeftSupportRightWidthTop.value 
                            xml_addlandingleftsupportrightoffsettop    = build_ele.AddLandingLeftSupportRightOffsetTop.value 

                            values_list_complement = []
                            values_list_complement = [ 
                                                      ["AddLandingLeftSupportRightTopUse", str(xml_addlandingleftsupportrighttopuse)], \
                                                      ["AddLandingLeftSupportRightLengthTop",str(xml_addlandingleftsupportrightlengthtop)],\
                                                      ["AddLandingLeftSupportRightHeightTop",str(xml_addlandingleftsupportrightheighttop)],\
                                                      ["AddLandingLeftSupportRightWidthTop",str(xml_addlandingleftsupportrightwidthtop)],\
                                                      ["AddLandingLeftSupportRightOffsetTop",str(xml_addlandingleftsupportrightoffsettop)],\
                                                     ]     
                            values_list.extend(values_list_complement)

                    xml_addlandingleftsupportrightbottomuse         = build_ele.AddLandingLeftSupportRightBottomUse.value  
                    if xml_addlandingleftsupportrightbottomuse  == True:
                            xml_addlandingleftsupportrightlengthbottom    = build_ele.AddLandingLeftSupportRightLengthBottom.value 
                            xml_addlandingleftsupportrightheightbottom    = build_ele.AddLandingLeftSupportRightHeightBottom.value 
                            xml_addlandingleftsupportrightwidthbottom     = build_ele.AddLandingLeftSupportRightWidthBottom.value 
                            xml_addlandingleftsupportrightoffsetbottom    = build_ele.AddLandingLeftSupportRightOffsetBottom.value 

                            values_list_complement = []
                            values_list_complement = [ 
                                                      ["AddLandingLeftSupportRightBottomUse", str(xml_addlandingleftsupportrightbottomuse)], \
                                                      ["AddLandingLeftSupportRightLengthBottom",str(xml_addlandingleftsupportrightlengthbottom)],\
                                                      ["AddLandingLeftSupportRightHeightBottom",str(xml_addlandingleftsupportrightheightbottom)],\
                                                      ["AddLandingLeftSupportRightWidthBottom",str(xml_addlandingleftsupportrightwidthbottom)],\
                                                      ["AddLandingLeftSupportRightOffsetBottom",str(xml_addlandingleftsupportrightoffsetbottom)],\
                                                     ]     
                            values_list.extend(values_list_complement)


                # landing-right side: corbel or support
                # corbel landing-right: left side         
                xml_addlandingrightcorbelleft     = build_ele.AddLandingRightCorbelLeft.value  
                if xml_addlandingrightcorbelleft  == True:
                    xml_addlandingrightcorbelleftheight    = build_ele.AddLandingRightCorbelLeftHeight.value 
                    xml_addlandingrightcorbelleftwidth     = build_ele.AddLandingRightCorbelLeftWidth.value 

                    values_list_complement = []
                    values_list_complement = [ 
                                              ["AddLandingRightCorbelLeft", str(xml_addlandingrightcorbelleft)], \
                                              ["AddLandingRightCorbelLeftHeight", str(xml_addlandingrightcorbelleftheight) ],["AddLandingRightCorbelLeftWidth", str(xml_addlandingrightcorbelleftwidth)], \
                                             ]     
                    values_list.extend(values_list_complement)       
                     
                # corbel landing-right: right side 
                xml_addlandingrightcorbelright     = build_ele.AddLandingRightCorbelRight.value  
                if xml_addlandingrightcorbelright  == True:
                    xml_addlandingrightcorbelrightheight   = build_ele.AddLandingRightCorbelRightHeight.value 
                    xml_addlandingrightcorbelrightwidth    = build_ele.AddLandingRightCorbelRightWidth.value 

                    values_list_complement = []
                    values_list_complement = [ 
                                              ["AddLandingRightCorbelRight", str(xml_addlandingrightcorbelright)], \
                                              ["AddLandingRightCorbelRightHeight", str(xml_addlandingrightcorbelrightheight) ],["AddLandingRightCorbelRightWidth", str(xml_addlandingrightcorbelrightwidth)], \
                                             ]     
                    values_list.extend(values_list_complement)  


                # support landing-right: left side 
                xml_addlandingrightsupportleft    = build_ele.AddLandingRightSupportLeft.value  
                if xml_addlandingrightsupportleft  == True:

                    values_list_complement = []
                    values_list_complement = [ 
                                              ["AddLandingRightSupportLeft", str(xml_addlandingrightsupportleft)], \
                                             ]     
                    values_list.extend(values_list_complement)

                    xml_addlandingrightsupportlefttopuse          = build_ele.AddLandingRightSupportLeftTopUse.value  
                    if xml_addlandingrightsupportlefttopuse  == True:
                            xml_addlandingrightsupportleftlengthtop    = build_ele.AddLandingRightSupportLeftLengthTop.value 
                            xml_addlandingrightsupportleftheighttop    = build_ele.AddLandingRightSupportLeftHeightTop.value 
                            xml_addlandingrightsupportleftwidthtop     = build_ele.AddLandingRightSupportLeftWidthTop.value 
                            xml_addlandingrightsupportleftoffsettop    = build_ele.AddLandingRightSupportLeftOffsetTop.value 

                            values_list_complement = []
                            values_list_complement = [ 
                                                      ["AddLandingRightSupportLeftTopUse", str(xml_addlandingrightsupportlefttopuse)], \
                                                      ["AddLandingRightSupportLeftLengthTop",str(xml_addlandingrightsupportleftlengthtop)],\
                                                      ["AddLandingRightSupportLeftHeightTop",str(xml_addlandingrightsupportleftheighttop)],\
                                                      ["AddLandingRightSupportLeftWidthTop",str(xml_addlandingrightsupportleftwidthtop)],\
                                                      ["AddLandingRightSupportLeftOffsetTop",str(xml_addlandingrightsupportleftoffsettop)],\
                                                     ]     
                            values_list.extend(values_list_complement)  

                    xml_addlandingrightsupportleftbottomuse         = build_ele.AddLandingRightSupportLeftBottomUse.value  
                    if xml_addlandingrightsupportleftbottomuse  == True:
                            xml_addlandingrightsupportleftlengthbottom    = build_ele.AddLandingRightSupportLeftLengthBottom.value 
                            xml_addlandingrightsupportleftheightbottom    = build_ele.AddLandingRightSupportLeftHeightBottom.value 
                            xml_addlandingrightsupportleftwidthbottom     = build_ele.AddLandingRightSupportLeftWidthBottom.value 
                            xml_addlandingrightsupportleftoffsetbottom    = build_ele.AddLandingRightSupportLeftOffsetBottom.value 

                            values_list_complement = []
                            values_list_complement = [ 
                                                      ["AddLandingLeftSupportRightBottomUse", str(xml_addlandingleftsupportrightbottomuse)], \
                                                      ["AddLandingLeftSupportRightLengthBottom",str(xml_addlandingleftsupportrightlengthbottom)],\
                                                      ["AddLandingLeftSupportRightHeightBottom",str(xml_addlandingleftsupportrightheightbottom)],\
                                                      ["AddLandingLeftSupportRightWidthBottom",str(xml_addlandingleftsupportrightwidthbottom)],\
                                                      ["AddLandingLeftSupportRightOffsetBottom",str(xml_addlandingleftsupportrightoffsetbottom)],\
                                                     ]     
                            values_list.extend(values_list_complement)
 
          
                # support landing-right: right side  
                xml_addlandingrightsupportright     = build_ele.AddLandingRightSupportRight.value  
                if xml_addlandingrightsupportright  == True:

                    values_list_complement = []
                    values_list_complement = [ 
                                              ["AddLandingRightSupportRight", str(xml_addlandingrightsupportright)], \
                                             ]     
                    values_list.extend(values_list_complement)  

                    xml_addlandingrightsupportrighttopuse          = build_ele.AddLandingRightSupportRightTopUse.value  
                    if xml_addlandingrightsupportrighttopuse  == True:
                            xml_addlandingrightsupportrightlengthtop    = build_ele.AddLandingRightSupportRightLengthTop.value 
                            xml_addlandingrightsupportrightheighttop    = build_ele.AddLandingRightSupportRightHeightTop.value 
                            xml_addlandingrightsupportrightwidthtop     = build_ele.AddLandingRightSupportRightWidthTop.value 
                            xml_addlandingrightsupportrightoffsettop    = build_ele.AddLandingRightSupportRightOffsetTop.value 

                            values_list_complement = []
                            values_list_complement = [ 
                                                      ["AddLandingRightSupportRightTopUse", str(xml_addlandingrightsupportrighttopuse)], \
                                                      ["AddLandingRightSupportRightLengthTop",str(xml_addlandingrightsupportrightlengthtop)],\
                                                      ["AddLandingRightSupportRightHeightTop",str(xml_addlandingrightsupportrightheighttop)],\
                                                      ["AddLandingRightSupportRightWidthTop",str(xml_addlandingrightsupportrightwidthtop)],\
                                                      ["AddLandingRightSupportRightOffsetTop",str(xml_addlandingrightsupportrightoffsettop)],\
                                                     ]     
                            values_list.extend(values_list_complement)                                      

                    xml_addlandingrightsupportrightbottomuse         = build_ele.AddLandingRightSupportRightBottomUse.value  
                    if xml_addlandingrightsupportrightbottomuse  == True:
                            xml_addlandingrightsupportrightlengthbottom    = build_ele.AddLandingRightSupportRightLengthBottom.value 
                            xml_addlandingrightsupportrightheightbottom    = build_ele.AddLandingRightSupportRightHeightBottom.value 
                            xml_addlandingrightsupportrightwidthbottom     = build_ele.AddLandingRightSupportRightWidthBottom.value 
                            xml_addlandingrightsupportrightoffsetbottom    = build_ele.AddLandingRightSupportRightOffsetBottom.value 

                            values_list_complement = []
                            values_list_complement = [ 
                                                      ["AddLandingRightSupportRightBottomUse", str(xml_addlandingrightsupportrightbottomuse)], \
                                                      ["AddLandingRightSupportRightLengthBottom", str(xml_addlandingrightsupportrightlengthbottom)], \
                                                      ["AddLandingRightSupportRightHeightBottom",str(xml_addlandingrightsupportrightheightbottom)],\
                                                      ["AddLandingRightSupportRightWidthBottom",str(xml_addlandingrightsupportrightwidthbottom)],\
                                                      ["AddLandingRightSupportRightOffsetBottom",str(xml_addlandingrightsupportrightoffsetbottom)],\
                                                     ]     
                            values_list.extend(values_list_complement)

                # if linesuppoort or pointsupport == True --> left+right no support / corbel
                if xml_supporttype_left == 1 or xml_supporttype_left == 2:
                    xml_addlandingleftcorbelleft    = False
                    xml_addlandingleftcorbelright   = False  
                    xml_addlandingleftsupportleft   = False      
                    xml_addlandingleftsupportright  = False
                if xml_supporttype_right == 1 or xml_supporttype_right == 2:
                    xml_addlandingrightcorbelleft   = False
                    xml_addlandingrightcorbelright  = False  
                    xml_addlandingrightsupportleft  = False      
                    xml_addlandingrightsupportright = False 
                               
                #------------------ assign the location movement: manufacture <--> cursor
                xml_refpoint               = build_ele.RefPoint.value

                #Stair - geometry
                #element-values: material-id
                self.xml_stairmat_nr += 1

                #FlightStair_Geo_Body_Style
                values_list_complement =  []
                values_list_complement =  [ 
                                           ["Offset_RefPkt_X", str(self.xml_offset_refpkt_x) ],["Offset_RefPkt_Y", str(self.xml_offset_refpkt_y)], ["Offset_RefPkt_Z", str(self.xml_offset_refpkt_z)], \

                                           ["Angle_x", str(self.xml_angle_x)], ["Angle_y", str(self.xml_angle_y)], ["Angle_z", str(self.xml_angle_z)], \
                                           
                                           ["RefPoint", str(xml_refpoint)], \

                                           ["FlightStairThickness", str(xml_flightstair_thickness) ], ["FlightStairWidth", str(xml_flightstair_width)], \
                                           ["StepCount", str(xml_step_count)],["StepWidth", str(xml_step_width)], \
 
                                           ["StepHeight", str(xml_step_height) ], ["StepHeight_F", str(xml_step_height_f)], ["StepHeight_L", str(xml_step_height_l)], \
                 
                                           ["Supporttype_Left", str(xml_supporttype_left) ], ["Supporttype_Right", str(xml_supporttype_right)], \
                                           ["SupportLeftLength", str(xml_support_left_length) ], ["SupportLeftHeight", str(xml_support_left_height)], \
                                           ["SupportRightLength", str(xml_support_right_length)],["SupportRightHeight", str(xml_support_right_height)], \

                                           ["Substructure", str(xml_substructure) ], ["SubstructureHeight", str(xml_substructureheight)], ["SubstructureWidth", str(xml_substructurewidth)], \
                
                                           ["LandingLeftLength", str(xml_landing_left_length) ], ["LandingLeftThickness", str(xml_landing_left_thickness)], \
                                           ["LandingRightLength", str(xml_landing_right_length)],["LandingRightThickness", str(xml_landing_right_thickness)], \

                                           ["AddLandingLeft", str(xml_addlandingleft) ], ["AddLandingLeftLengthLeft", str(xml_addlandingleftlengthleft)], ["AddLandingLeftLengthRight", str(xml_addlandingleftlengthright)], \
                                           ["AddLandingRight", str(xml_addlandingright) ], ["AddLandingRightLengthLeft", str(xml_addlandingrightlengthleft)], ["AddLandingRightLengthRight", str(xml_addlandingrightlengthright)], \
                                          ]     
                 
                values_list.extend(values_list_complement)

                values_list_complement = []
                values_list_complement = [
                                            ["ElementID", str(4000 + 1)], \
                                            ]
                values_list.extend(values_list_complement)

                constraints_list = [
                                    ["Local_RefPkt_X", "Value",  str(self.xml_local_refpkt_x)],["Local_RefPkt_Y", "Value",  str(self.xml_local_refpkt_y)],["Local_RefPkt_Z", "Value", str(self.xml_local_refpkt_z)], \
                                    ["__Interpreter__",  "Value", "True"], ["__FFReinforcement__",  "Value", "False"],  \
                                   ] 
                constraints_condition_list =[]

                self.xml_geo_style_stair("FlightStair_Geo_Body_Style.pypsub", "1", "FlightStair", "1",  False, " ", "FlightStairMat" + str(self.xml_stairmat_nr), "FlightStairMatShape" + str(self.xml_stairmat_nr), True, values_list, True, constraints_list, False, constraints_condition_list)



                #Style_Material_Body
                values_list = []

                constraints_list = [
                                    ["Shape7Enable", "Value",  "True if FlightStair" + str(self.xml_stairmat_nr) + ":Supporttype_Left == 1 else False"], \
                                    ["Shape15Enable", "Value", "True if FlightStair" + str(self.xml_stairmat_nr) + ":Supporttype_Right == 1 else False"], \
                                    ["Shape21Enable", "Value", "True if FlightStair" + str(self.xml_stairmat_nr) + ":Supporttype_Left == 1 else False"], \
                                    ["Shape22Enable", "Value", "True if FlightStair" + str(self.xml_stairmat_nr) + ":Supporttype_Right == 1 else False"], \

                                    ["Shape1Enable", "Value",  "False if FlightStair" + str(self.xml_stairmat_nr) + ":Substructure == True else True"], \
                                    ["Shape2Enable", "Value",  "False if FlightStair" + str(self.xml_stairmat_nr) + ":Substructure == True else True"], \
                                    ["Shape3Enable", "Value",  "False if FlightStair" + str(self.xml_stairmat_nr) + ":Substructure == True else True"], \
                                    ["Shape6Enable", "Value",  "False if FlightStair" + str(self.xml_stairmat_nr) + ":Substructure == True else True"], \
                                    ["Shape8Enable", "Value",  "False if FlightStair" + str(self.xml_stairmat_nr) + ":Substructure == True else True"], \
                                    ["Shape9Enable", "Value",  "False if FlightStair" + str(self.xml_stairmat_nr) + ":Substructure == True else True"], \
                                    ["Shape10Enable", "Value", "False if FlightStair" + str(self.xml_stairmat_nr) + ":Substructure == True else True"], \
                                    ["Shape11Enable", "Value", "False if FlightStair" + str(self.xml_stairmat_nr) + ":Substructure == True else True"], \
                                    ["Shape14Enable", "Value", "False if FlightStair" + str(self.xml_stairmat_nr) + ":Substructure == True else True"], \
                                    ["Shape17Enable", "Value", "False if FlightStair" + str(self.xml_stairmat_nr) + ":Substructure == True else True"], \
                                    ["Shape19Enable", "Value", "False if FlightStair" + str(self.xml_stairmat_nr) + ":Substructure == True else True"], \
                                  ]            
                constraints_condition_list =[]

                self.xml_style_material("Style_Material_FlightStair_Shape.pypsub", "1", True, "StyleMod:WithReinforcement", "FlightStairMatShape" ,  str(self.xml_stairmat_nr), True, values_list, True, constraints_list, False, constraints_condition_list)

                #Style_Shape_Body
                #page-nr
                build_ele = self.build_ele_list[build_ele_start + 2]

                xml_concretecovertop       = build_ele.ConcreteCoverTop.value
                xml_concretecoverbottom    = build_ele.ConcreteCoverBottom.value
                
                self.create_XML_reinf_flex(build_ele, 1, 1, 0, 0, 0, 1, 1)

                values_list = [
                               ["SteelGrade", str(self.xml_steel_grade) ], ["BendingRoller", str(self.xml_bending_roller) ], ["ConcreteCoverTop", str(xml_concretecovertop) ], ["ConcreteCoverBottom", str(xml_concretecoverbottom) ],\
                              ]

                constraints_list = [
                                    ["WithReinforcement", "Value", "StyleMod:WithReinforcement"],\
                                    ["Shape1",   "Value",  "FlightStairMatShape" + str(self.xml_stairmat_nr) + ":Shape1"], \
                                    ["Shape2",   "Value",  "FlightStairMatShape" + str(self.xml_stairmat_nr) + ":Shape2"], \
                                    ["Shape3",   "Value",  "FlightStairMatShape" + str(self.xml_stairmat_nr) + ":Shape3"], \
                                    ["Shape4",   "Value",  "FlightStairMatShape" + str(self.xml_stairmat_nr) + ":Shape4"], \
                                    ["Shape5",   "Value",  "FlightStairMatShape" + str(self.xml_stairmat_nr) + ":Shape5"], \
                                    ["Shape6",   "Value",  "FlightStairMatShape" + str(self.xml_stairmat_nr) + ":Shape6"], \
                                    ["Shape7",   "Value",  "FlightStairMatShape" + str(self.xml_stairmat_nr) + ":Shape7"], \
                                    ["Shape8",   "Value",  "FlightStairMatShape" + str(self.xml_stairmat_nr) + ":Shape8"], \
                                    ["Shape9",   "Value",  "FlightStairMatShape" + str(self.xml_stairmat_nr) + ":Shape9"], \
                                    ["Shape10",  "Value",  "FlightStairMatShape" + str(self.xml_stairmat_nr) + ":Shape10"], \
                                    ["Shape11",  "Value",  "FlightStairMatShape" + str(self.xml_stairmat_nr) + ":Shape11"], \
                                    ["Shape12m", "Value",  "FlightStairMatShape" + str(self.xml_stairmat_nr) + ":Shape12m"], \
                                    ["Shape13m", "Value",  "FlightStairMatShape" + str(self.xml_stairmat_nr) + ":Shape13m"], \
                                    ["Shape14",  "Value",  "FlightStairMatShape" + str(self.xml_stairmat_nr) + ":Shape14"], \
                                    ["Shape15",  "Value",  "FlightStairMatShape" + str(self.xml_stairmat_nr) + ":Shape15"], \
                                    ["Shape16",  "Value",  "FlightStairMatShape" + str(self.xml_stairmat_nr) + ":Shape16"], \
                                    ["Shape17",  "Value",  "FlightStairMatShape" + str(self.xml_stairmat_nr) + ":Shape17"], \
                                    ["Shape18m", "Value",  "FlightStairMatShape" + str(self.xml_stairmat_nr) + ":Shape18m"], \
                                    ["Shape19",  "Value",  "FlightStairMatShape" + str(self.xml_stairmat_nr) + ":Shape19"], \
                                    ["Shape20",  "Value",  "FlightStairMatShape" + str(self.xml_stairmat_nr) + ":Shape20"], \
                                    ["Shape21",  "Value",  "FlightStairMatShape" + str(self.xml_stairmat_nr) + ":Shape21"], \
                                    ["Shape22",  "Value",  "FlightStairMatShape" + str(self.xml_stairmat_nr) + ":Shape22"], \
                                    ["Shape23m", "Value",  "FlightStairMatShape" + str(self.xml_stairmat_nr) + ":Shape23m"], \
                                   ]    
                constraints_condition_list =[]

                self.xml_style_material("Style_Material_FlightStair.pypsub", "1", True, "StyleMod:WithReinforcement", "FlightStairMat" ,  str(self.xml_stairmat_nr), True, values_list, True, constraints_list, False, constraints_condition_list)



            #Landing
            # Basic subroutine: - Geo - Matererial
            if self.input_event == 5001: # landing: basic-element

                values_list = []                

                #page-nr
                build_ele = self.build_ele_list[build_ele_start]

               #------------------ assign the location parameter - local (reference for the local parts in the binder)
                self.create_XML_koord(build_ele)

                #------------------ assign the geometrie parameter 
                xml_all_length             = build_ele.LandingLength.value
                xml_all_width              = build_ele.LandingWidth.value

#
#
                #------------------ assign the geometrie parameter 
                xml_landing_length_in      = build_ele.LandingLengthIn.value
                xml_landing_length_out     = build_ele.LandingLengthOut.value  
                xml_landing_length_eye     = build_ele.LandingLengthEye.value 
         
                xml_landing_width_in       = xml_all_width
                xml_landing_width_out      = xml_all_width
                xml_landing_width_eye      = xml_all_width

                if xml_all_width != build_ele.LandingWidthIn.value:
                    xml_landing_width_in       = build_ele.LandingWidthIn.value

                if xml_all_width != build_ele.LandingWidthOut.value:
                    xml_landing_width_out      = build_ele.LandingWidthOut.value    

                if xml_all_width != build_ele.LandingWidthEye.value:                 
                    xml_landing_width_eye      = build_ele.LandingWidthEye.value

                xml_landing_length_eye = xml_all_length - xml_landing_length_in - xml_landing_length_out
#
#

                # Global: Geometry
                xml_landinglength           = build_ele.LandingLength.value
                xml_landingwidth            = build_ele.LandingWidth.value
                xml_landingthickness        = build_ele.LandingThickness.value

                #------------------ assign the geometrie parameter - upstand
                xml_withlandingupstandeye   = build_ele.WithLandingUpstandEye.value
                xml_landingupstandwidtheye  = build_ele.LandingUpstandWidthEye.value        
                xml_landingupstandheighteye = build_ele.LandingUpstandHeightEye.value 

 #               # Step-In: Geometry
                xml_landinglengthin        = build_ele.LandingLengthIn.value
                xml_landingwidthin         = build_ele.LandingWidthIn.value
                xml_supportlengthin        = build_ele.SupportLengthIn.value
                xml_supportwidthin         = build_ele.SupportWidthIn.value
                xml_supportheightin        = build_ele.SupportHeightIn.value
                xml_supportoffsetin        = build_ele.SupportOffsetIn.value

                # Eye: Geometry
                xml_landinglengtheye       = build_ele.LandingLengthEye.value
                xml_landingwidtheye        = build_ele.LandingWidthEye.value
                # Eye: Upstand
                xml_WithLandingUpstandEye  = build_ele.WithLandingUpstandEye.value
                xml_LandingUpstandHeightEye= build_ele.LandingUpstandHeightEye.value
                xml_LandingUpstandWidthEye = build_ele.LandingUpstandWidthEye.value

                # Step-Out: Geometry
                xml_landinglengthout       = build_ele.LandingLengthOut.value   
                xml_landingwidthout        = build_ele.LandingWidthOut.value   
                xml_supportlengthout       = build_ele.SupportLengthOut.value
                xml_supportwidthout        = build_ele.SupportWidthOut.value
                xml_supportheightout       = build_ele.SupportHeightOut.value
                xml_supportoffsetout       = build_ele.SupportOffsetOut.value    
                
                #use pointsupport?
                # Step-In: Pointsupport
                xml_withpointsupportin          = build_ele.WithPointSupportIn.value
                if xml_withpointsupportin == True :
                    xml_lengthin                = build_ele.LengthIn.value
                    xml_widthin                 = build_ele.WidthIn.value
                    xml_heightin                = build_ele.HeightIn.value
                    xml_offsetxlin              = build_ele.OffsetXLIn.value
                    xml_offsetxrin              = build_ele.OffsetXRIn.value
                    xml_offsetzukin             = build_ele.OffsetZUKIn.value    
                    xml_picein                  = build_ele.PiceIn.value 
                     
                    values_list_complement = []
                    values_list_complement = [ 
                                                ["WithPointSupportIn", str(xml_withpointsupportin)], \
                                                ["LengthIn", str(xml_lengthin) ], ["WidthIn", str(xml_widthin)], ["HeightIn", str(xml_heightin) ], \
                                                ["OffsetXLIn", str(xml_offsetxlin)], ["OffsetXRIn", str(xml_offsetxrin)], \
                                                ["OffsetZUKIn", str(xml_offsetzukin) ], ["PiceIn", str(xml_picein) ], \
                                                ]     
                    values_list.extend(values_list_complement)    
                                                      

                # Step-Out: Pointsupport
                xml_withpointsupportout         = build_ele.WithPointSupportOut.value
                if xml_withpointsupportout == True :
                    xml_lengthout               = build_ele.LengthOut.value
                    xml_widthout                = build_ele.WidthOut.value
                    xml_heightout               = build_ele.HeightOut.value
                    xml_offsetxlout             = build_ele.OffsetXLOut.value
                    xml_offsetxrout             = build_ele.OffsetXROut.value
                    xml_offsetzukout            = build_ele.OffsetZUKOut.value
                    xml_pointsupportoutpice     = build_ele.PiceOut.value 

                    values_list_complement = []
                    values_list_complement = [ 
                                                ["WithPointSupportOut", str(xml_withpointsupportout)], \
                                                ["LengthOut", str(xml_lengthout) ], ["WidthOut", str(xml_widthout)], ["HeightOut", str(xml_heightout) ], \
                                                ["OffsetXLOut", str(xml_offsetxlout)], ["OffsetXROut", str(xml_offsetxrout)], \
                                                ["OffsetZUKOut", str(xml_offsetzukout) ], ["PiceOut", str(xml_pointsupportoutpice) ], \
                                                ]     
                    values_list.extend(values_list_complement)


                # Rear-side: Pointsupport
                xml_withpointsupportrearside    = build_ele.WithPointSupportRearSide.value
                if xml_withpointsupportrearside == True :
                    xml_lengthrear              = build_ele.LengthRear.value
                    xml_widthrear               = build_ele.WidthRear.value
                    xml_heightrear              = build_ele.HeightRear.value
                    xml_offsetxlrear            = build_ele.OffsetXLRear.value
                    xml_offsetxrrear            = build_ele.OffsetXRRear.value
                    xml_offsetzukrear           = build_ele.OffsetZUKRear.value
                    xml_pointsupportrearpice    = build_ele.PiceRear.value 

                    values_list_complement = []
                    values_list_complement = [ 
                                                ["WithPointSupportRearSide", str(xml_withpointsupportrearside)], \
                                                ["LengthRear", str(xml_lengthrear) ], ["WidthRear", str(xml_widthrear)], ["HeightRear", str(xml_heightrear) ], \
                                                ["OffsetXLRear", str(xml_offsetxlrear)], ["OffsetXRRear", str(xml_offsetxrrear)], \
                                                ["OffsetZUKRear", str(xml_offsetzukrear) ], ["PiceRear", str(xml_pointsupportrearpice) ], \
                                                ]     
                    values_list.extend(values_list_complement)


                #Landing - geometry
                #element-values: material-id
                self.xml_landingmat_nr += 1

                #Binder_Geo_Body_Style
                values_list_complement =  []
                values_list_complement =  [ 
                                           ["Offset_RefPkt_X", str(self.xml_offset_refpkt_x) ],["Offset_RefPkt_Y", str(self.xml_offset_refpkt_y)], ["Offset_RefPkt_Z", str(self.xml_offset_refpkt_z)], \

                                           ["Angle_x", str(self.xml_angle_x)], ["Angle_y", str(self.xml_angle_y)], ["Angle_z", str(self.xml_angle_z)], \

                                           ["LandingLength", str(xml_landinglength) ], ["LandingWidth", str(xml_landingwidth) ], ["LandingThickness", str(xml_landingthickness) ], \

                                           ["LandingLengthIn", str(xml_landinglengthin)], ["LandingWidthIn", str(xml_landingwidthin)],\
                                           ["SupportLengthIn", str(xml_supportlengthin)],["SupportWidthIn", str(xml_supportwidthin)], \
                                           ["SupportHeightIn", str(xml_supportheightin)],["SupportOffsetIn", str(xml_supportoffsetin)], \

                                           ["LandingLengthEye", str(xml_landinglengtheye)], ["LandingWidthEye", str(xml_landingwidtheye)],\
                                           ["WithLandingUpstandEye", str(xml_WithLandingUpstandEye)], ["LandingUpstandHeightEye", str(xml_LandingUpstandHeightEye)], ["LandingUpstandWidthEye", str(xml_LandingUpstandWidthEye)], \

                                           ["LandingLengthOut", str(xml_landinglengthout)], ["LandingWidthOut", str(xml_landingwidthout)],\
                                           ["SupportLengthOut", str(xml_supportlengthout)],["SupportWidthOut", str(xml_supportwidthout)], \
                                           ["SupportHeightOut", str(xml_supportheightout)],["SupportOffsetOut", str(xml_supportoffsetout)], \
                                           
                                           ]     
                 
                values_list.extend(values_list_complement)
                
                values_list_complement = []
                values_list_complement = [
                                            ["ElementID", str(5000 + 1)], \
                                            ]
                values_list.extend(values_list_complement)

                constraints_list = [
                                    ["Local_RefPkt_X", "Value",  str(self.xml_local_refpkt_x)],["Local_RefPkt_Y", "Value",  str(self.xml_local_refpkt_y)],["Local_RefPkt_Z", "Value", str(self.xml_local_refpkt_z)], \
                                    ["__Interpreter__",  "Value", "True"], \
                                    ] 
                                   
                constraints_condition_list =[]

                self.xml_geo_style("Landing_Geo_Body_Style.pypsub", "1", "Landing", str(self.xml_landingmat_nr),  False, " ", "LandMat" + str(self.xml_landingmat_nr), True, values_list, True, constraints_list, False, constraints_condition_list)


                #Style_Shape_Body
                #page-nr
                build_ele = self.build_ele_list[build_ele_start + 1]

                #not used in the moment
                #self.create_XML_reinf_flex(build_ele, 1, 1, 0, 0, 0, 1, 1)

                values_list = []

                constraints_list = [
                                    ["WithReinforcement", "Value", "StyleMod:WithReinforcement"], \
                                   ]    
                constraints_condition_list =[]

                self.xml_style_material("Style_Material_Landing.pypsub", "1", True, "StyleMod:WithReinforcement", "LandMat" ,  str(self.xml_landingmat_nr), False, values_list, True, constraints_list, False, constraints_condition_list)


            # Basic subroutine: - Geo - Matererial
            if self.input_event == 6001: # pi_plate: basic-element
                #page-nr
                build_ele = self.build_ele_list[build_ele_start]

               #------------------ assign the location parameter - local (reference for the local parts in the binder)
                self.create_XML_koord(build_ele)

                #------------------ assign the geometrie parameter 
                xml_length                 = build_ele.Length.value
                xml_width                  = build_ele.Width.value
                xml_thickness              = build_ele.Thickness.value

                xml_webthicknesstop        = build_ele.WebThicknessTop.value
                xml_webthicknessbottom     = build_ele.WebThicknessBottom.value
                xml_webheigth              = build_ele.WebHeigth.value
                xml_webaxisdist            = build_ele.WebAxisDist.value


                #PI_Plates - geometry
                #PI_Plates_Geo_Body_Style
                values_list = [
                               ["Angle_x", str(self.xml_angle_x)], ["Angle_y", str(self.xml_angle_y)], ["Angle_z", str(self.xml_angle_z)], \
                               ["Length", str(xml_length) ],["Width", str(xml_width)], ["Thickness", str(xml_thickness)], \

                               ["WebThicknessTop", str(xml_webthicknesstop) ],["WebThicknessBottom", str(xml_webthicknessbottom)], \
                               ["WebHeigth", str(xml_webheigth) ],["WebAxisDist", str(xml_webaxisdist)], \

                               ["Offset_RefPkt_X", str(self.xml_offset_refpkt_x) ],["Offset_RefPkt_Y", str(self.xml_offset_refpkt_y)], ["Offset_RefPkt_Z", str(self.xml_offset_refpkt_z)], \
                              ]         
                constraints_list = [
                                    ["Local_RefPkt_X", "Value",  str(self.xml_local_refpkt_x)],["Local_RefPkt_Y", "Value",  str(self.xml_local_refpkt_y)],["Local_RefPkt_Z", "Value", str(self.xml_local_refpkt_z)], \
                                    ["__Interpreter__",  "Value", "True"], \
                                   ] 
                constraints_condition_list =[]
                
                values_list_complement = []
                values_list_complement = [
                                            ["ElementID", str(6000 + 1)], \
                                            ]
                values_list.extend(values_list_complement)
                
                self.xml_geo_style("PI_Plates_Geo_Body_Style.pypsub", "1", "PiPlate", "1",  False, " ", "PiPlateMat" + "1", True, values_list, True, constraints_list, False, constraints_condition_list)

                #Style_Material_PiPlate
                #page-nr
                build_ele = self.build_ele_list[build_ele_start + 1]

                self.create_XML_reinf_flex(build_ele, 1, 1, 0, 0, 0, 1, 1)

                self.create_XML_reinf_3area(build_ele)

                #
                xml_diameter_longbar       = build_ele.Diameter_LongBar.value
                xml_distance_longbar       = build_ele.Distance_LongBar.value

                self.create_XML_reinf_flex(build_ele, 0, 0, 1, 1, 1, 0, 0)

                values_list = [
                               ["SteelGrade", str(self.xml_steel_grade) ],["ConcreteGrade", str(self.xml_concrete_grade) ],["ConcreteCover", str(self.xml_concrete_cover) ], \
                               ["Length_Stir_1", str(self.xml_length_stir_1) ],["Diameter_Stir_1", str(self.xml_diameter_stir_1) ],["Distance_Stir_1", str(self.xml_distance_stir_1) ], \
                               ["Length_Stir_2", str(self.xml_length_stir_2) ],["Diameter_Stir_2", str(self.xml_diameter_stir_2) ],["Distance_Stir_2", str(self.xml_distance_stir_2) ], \
                               ["Length_Stir_3", str(self.xml_length_stir_3) ],["Diameter_Stir_3", str(self.xml_diameter_stir_3) ],["Distance_Stir_3", str(self.xml_distance_stir_3) ], \
                               ["Diameter_LongBar", str(xml_diameter_longbar) ],["Distance_LongBar", str(xml_distance_longbar) ], \
                              ]

                constraints_list = [
                                    ["WithReinforcement", "Value", "StyleMod:WithReinforcement"], \
                                   ]     

                constraints_condition_list =[]
                       
                self.xml_style_material("Style_Material_PI_Plates.pypsub", "1", True, "StyleMod:WithReinforcement", "PiPlateMat" ,  "1", True, values_list, True, constraints_list, False, constraints_condition_list)

  
            # Basic subroutine: - Geo - Matererial
            if self.input_event == 7001: # blockfoundation: basic-element
                #page-nr
                build_ele = self.build_ele_list[build_ele_start]

               #------------------ assign the location parameter - local (reference for the local parts in the binder)
                self.create_XML_koord(build_ele)

                #------------------ assign the geometrie parameter 
                xml_length                 = build_ele.Length.value
                xml_width                  = build_ele.Width.value
                xml_thickness              = build_ele.Thickness.value

                #Fundamentabschrägung
                xml_bodywithchamfer        = build_ele.BodyWithChamfer.value
                xml_bodychamferwidthlong   = build_ele.BodyChamferWidthLong.value
                xml_bodychamferheigthlong  = build_ele.BodyChamferHeigthLong.value
                xml_bodychamferwidthtrans  = build_ele.BodyChamferWidthTrans.value
                xml_Bodychamferheigthtrans = build_ele.BodyChamferHeigthTrans.value

                #Hülse
                xml_withsleeve             = build_ele.WithSleeve.value
                xml_lengthsleeve           = build_ele.LengthSleeve.value
                xml_heigthsleeve           = build_ele.HeigthSleeve.value
                xml_sleeveslopexy          = build_ele.SleeveSlopeXY.value

                #Hülse-aussermittig?
                xml_sleeveeccentric        = build_ele.SleeveEccentric.value
                xml_eccentric_sleeve_x     = build_ele.Eccentric_Sleeve_X.value
                xml_eccentric_sleeve_y     = build_ele.Eccentric_Sleeve_Y.value

                #Ausrichtung Raster?
                xml_center_in_sleeve       = build_ele.Center_In_Sleeve.value

                #Abtreppungen
                xml_withincrement          = build_ele.WithIncrement.value
                xml_incrementpieces        = build_ele.IncrementPieces.value

        #       initialise the geometrie parameter - increment
                xml_lengthincrement = []
                xml_widthincrement=[]
                xml_thickincrement=[]

                xml_incrementwithchamfer=[]
                xml_thickincrementchamfer=[]

                xml_incrementchamfereccentric=[]
                xml_eccentric_incrementchamfer_x=[]
                xml_eccentric_incrementchamfer_y=[]

                for ianz in range(1,xml_incrementpieces + 1):
                    xml_lengthincrement.append(eval("build_ele.LengthIncrement" + str(ianz) + "." + "value"))
                    xml_widthincrement.append(eval("build_ele.WidthIncrement" + str(ianz) + "." + "value"))
                    xml_thickincrement.append(eval("build_ele.ThickIncrement" + str(ianz) + "." + "value"))
                    xml_incrementwithchamfer.append(eval("build_ele.IncrementWithChamfer" + str(ianz) + "." + "value"))
                    xml_thickincrementchamfer.append(eval("build_ele.ThickIncrementChamfer" + str(ianz) + "." + "value"))
                    xml_incrementchamfereccentric.append(eval("build_ele.IncrementChamferEccentric" + str(ianz) + "." + "value"))
                    xml_eccentric_incrementchamfer_x.append(eval("build_ele.Eccentric_IncrementChamfer_X" + str(ianz) + "." + "value"))
                    xml_eccentric_incrementchamfer_y.append(eval("build_ele.Eccentric_IncrementChamfer_Y" + str(ianz) + "." + "value"))

                #Sohlplatte
                xml_withplate              = build_ele.WithPlate.value
                xml_lengthplate            = build_ele.LengthPlate.value
                xml_widthplate             = build_ele.WidthPlate.value
                xml_heigthplate            = build_ele.HeigthPlate.value

                xml_PlateEccentric         = build_ele.PlateEccentric.value
                xml_Eccentric_Plate_X      = build_ele.Eccentric_Plate_X.value
                xml_Eccentric_Plate_Y      = build_ele.Eccentric_Plate_Y.value


                #blockfoundation - geometry
                #BlockFound_Geo_Body_Style
                values_list = [
                               ["Angle_x", str(self.xml_angle_x)], ["Angle_y", str(self.xml_angle_y)], ["Angle_z", str(self.xml_angle_z)], \
                               ["Length", str(xml_length) ],["Width", str(xml_width)], ["Thickness", str(xml_thickness)], \

                               ["BodyWithChamfer", str(xml_bodywithchamfer) ],["BodyChamferWidthLong", str(xml_bodychamferwidthlong)], \
                               ["BodyChamferHeigthLong", str(xml_bodychamferheigthlong) ],["BodyChamferWidthTrans", str(xml_bodychamferwidthtrans)], \
                               ["BodyChamferHeigthTrans", str(xml_Bodychamferheigthtrans) ], \

                               ["WithSleeve", str(xml_withsleeve) ], \
                               ["LengthSleeve", str(xml_lengthsleeve) ],["HeigthSleeve", str(xml_heigthsleeve)], \
                               ["SleeveSlopeXY", str(xml_sleeveslopexy) ], \

                               ["SleeveEccentric", str(xml_sleeveeccentric) ], \
                               ["Eccentric_Sleeve_X", str(xml_eccentric_sleeve_x) ],["Eccentric_Sleeve_Y", str(xml_eccentric_sleeve_y)], \

                               ["Center_In_Sleeve", str(xml_center_in_sleeve) ], \



                               ["WithPlate", str(xml_withplate) ], \
                               ["LengthPlate", str(xml_lengthplate) ],["WidthPlate", str(xml_widthplate)], ["HeigthPlate", str(xml_heigthplate)], \

                               ["PlateEccentric", str(xml_PlateEccentric) ], \
                               ["Eccentric_Plate_X", str(xml_Eccentric_Plate_X) ],["Eccentric_Plate_Y", str(xml_Eccentric_Plate_Y)], \

                               ["Offset_RefPkt_X", str(self.xml_offset_refpkt_x) ],["Offset_RefPkt_Y", str(self.xml_offset_refpkt_y)], ["Offset_RefPkt_Z", str(self.xml_offset_refpkt_z)], \

                               ["WithIncrement", str(xml_withincrement) ],["IncrementPieces", str(xml_incrementpieces)], \
                              ] 



                values_list_complement = []

                for ianz in range(0, xml_incrementpieces ):

                    values_list_complement = [ 
                                              ["LengthIncrement" + str(ianz + 1), str(xml_lengthincrement[ianz])], \
                                              ["WidthIncrement" + str(ianz + 1), str(xml_widthincrement[ianz])], \
                                              ["ThickIncrement" + str(ianz + 1), str(xml_thickincrement[ianz])], \
                                              ["IncrementWithChamfer" + str(ianz + 1), str(xml_incrementwithchamfer[ianz]) ], \
                                              ["ThickIncrementChamfer" + str(ianz + 1), str(xml_thickincrementchamfer[ianz])], \
                                              ["IncrementChamferEccentric" + str(ianz + 1), str(xml_incrementchamfereccentric[ianz]) ], \
                                              ["Eccentric_IncrementChamfer_X" + str(ianz + 1), str(xml_eccentric_incrementchamfer_x[ianz])],\
                                              ["Eccentric_IncrementChamfer_Y" + str(ianz + 1), str(xml_eccentric_incrementchamfer_y[ianz])]
                                             ]     
                    values_list.extend(values_list_complement)
    
                constraints_list = [
                                    ["Local_RefPkt_X", "Value",  str(self.xml_local_refpkt_x)],["Local_RefPkt_Y", "Value",  str(self.xml_local_refpkt_y)],["Local_RefPkt_Z", "Value", str(self.xml_local_refpkt_z)], \
                                    ["__Interpreter__",  "Value", "True"], \
                                   ] 
                                   
                constraints_condition_list =[]
                
                values_list_complement = []
                values_list_complement = [
                                            ["ElementID", str(7000 + 1)], \
                                            ]
                values_list.extend(values_list_complement)
                
                self.xml_geo_style("BlockFound_Geo_Body_Style.pypsub", "1", "BlockFound", "1",  False, " ", "BlockFoundMat" + "1", True, values_list, True, constraints_list, False, constraints_condition_list)

                #Style_Material_Found
                #page-nr
                build_ele = self.build_ele_list[build_ele_start + 1]

                self.create_XML_reinf_flex(build_ele, 1, 1, 0, 0, 0, 1, 1)

                self.create_XML_reinf_3area(build_ele)

                values_list = [
                               ["SteelGrade", str(self.xml_steel_grade) ],["ConcreteGrade", str(self.xml_concrete_grade) ],["ConcreteCover", str(self.xml_concrete_cover) ], \
                               ["Length_Stir_1", str(self.xml_length_stir_1) ],["Diameter_Stir_1", str(self.xml_diameter_stir_1) ],["Distance_Stir_1", str(self.xml_distance_stir_1) ], \
                               ["Length_Stir_2", str(self.xml_length_stir_2) ],["Diameter_Stir_2", str(self.xml_diameter_stir_2) ],["Distance_Stir_2", str(self.xml_distance_stir_2) ], \
                               ["Length_Stir_3", str(self.xml_length_stir_3) ],["Diameter_Stir_3", str(self.xml_diameter_stir_3) ],["Distance_Stir_3", str(self.xml_distance_stir_3) ], \
                              ]

                constraints_list = [
                                    ["WithReinforcement", "Value", "StyleMod:WithReinforcement"], \
                                   ]     

                constraints_condition_list =[]
                       
                self.xml_style_material("Style_Material_Found.pypsub", "1", True, "StyleMod:WithReinforcement", "BlockFoundMat" ,  "1", True, values_list, True, constraints_list, False, constraints_condition_list)
  


################################################


            # reccess
            if  (self.input_event >= 1201 and self.input_event <= 1299) or \
                (self.input_event >= 2101 and self.input_event <= 2199) or \
                (self.input_event >= 3201 and self.input_event <= 3299) or \
                (self.input_event >= 4101 and self.input_event <= 4199) or \
                (self.input_event >= 5101 and self.input_event <= 5199) or \
                (self.input_event >= 6101 and self.input_event <= 6199) or \
                (self.input_event >= 7101 and self.input_event <= 7199) : 
                # recess: complement-element

                #page-nr
                build_ele = self.build_ele_list[build_ele_start]

               #------------------ assign the location parameter - local (reference for the local parts in the column)
                self.create_XML_koord(build_ele)

                #------------------ assign the style parameter
                xml_modelhandlingtype      = build_ele.ModelHandlingType.value  #True=visible / False=invisible
                xml_modeltype              = build_ele.ModelType.value          #0=quader, 1=cylinder, 2=frustum
                xml_parent                 = build_ele.__Parent__.value         #recess masking
                xml_subtraction            = build_ele.Subtraction.value        #substract the body

                #first part: general values of values_list[]
                values_list = [
                               ["ModelHandlingType", str(xml_modelhandlingtype)], ["ModelType", str(xml_modeltype)], ["__Parent__", str(xml_parent)], ["Subtraction", str(xml_subtraction)],\
                               ["Angle_x", str(self.xml_angle_x)], ["Angle_y", str(self.xml_angle_y)], ["Angle_z", str(self.xml_angle_z)], \
                               ["Offset_RefPkt_X", str(self.xml_offset_refpkt_x) ],["Offset_RefPkt_Y", str(self.xml_offset_refpkt_y)], ["Offset_RefPkt_Z", str(self.xml_offset_refpkt_z)], \
                              ]
   
                if xml_modeltype == 0:  #quader
                    xml_length                 = build_ele.Length.value
                    xml_width                  = build_ele.Width.value
                    xml_height                 = build_ele.Height.value

                    values_list_complement = []
                    values_list_complement = [ 
                                              ["Length", str(xml_length)], ["Width", str(xml_width)], ["Height", str(xml_height)] \
                                             ]
                    values_list.extend(values_list_complement)


                if xml_modeltype == 1:  #cylinder
                    xml_length                 = build_ele.Length.value
                    xml_radius                 = build_ele.Radius.value

                    values_list_complement = []
                    values_list_complement = [ 
                                              ["Length", str(xml_length)], ["Radius", str(xml_radius)], \
                                             ]
                    values_list.extend(values_list_complement)


                if xml_modeltype == 2:  #frustum
                    xml_length0                = build_ele.Length0.value
                    xml_width0                 = build_ele.Width0.value
                    xml_height0                = build_ele.Height0.value
                    xml_width1                 = build_ele.Width1.value
                    xml_height1                = build_ele.Height1.value

                    xml_planeeccentric         = build_ele.PlaneEccentric.value 

                    values_list_complement = []
                    values_list_complement = [ 
                                              ["Length0", str(xml_length0)], ["Width0", str(xml_width0)], ["Height0", str(xml_height0)], \
                                              ["Width1", str(xml_width1)], ["Height1", str(xml_height1)], \
                                              ["PlaneEccentric", str(xml_planeeccentric)], \
                                              ]
                    values_list.extend(values_list_complement) 
           
                                                  
                    if xml_planeeccentric == True:  #plane excentric    
                        xml_eccentric_plane_x  = build_ele.Eccentric_Plane_X.value
                        xml_eccentric_plane_y  = build_ele.Eccentric_Plane_Y.value

                        values_list_complement = []
                        values_list_complement = [ 
                                                  ["Eccentric_Plane_X", str(xml_eccentric_plane_x)], ["Eccentric_Plane_Y", str(xml_eccentric_plane_y)], \
                                                 ]
                        values_list.extend(values_list_complement) 


                #recess - geometry
                #recess_Style

                #element-values: material-id
                self.xml_recess_nr += 1 #Nr. der Ausparung 
                                                 
                constraints_list = [ 
                                    ["Local_RefPkt_X", "Value",  str(self.xml_local_refpkt_x)], ["Local_RefPkt_Y", "Value",  str(self.xml_local_refpkt_y)],  ["Local_RefPkt_Z", "Value",  str(self.xml_local_refpkt_z)], \
                                   ] 
                                                 
                constraints_condition_list =[]  
                
                values_list_complement = []
                values_list_complement = [
                                            ["ElementID", str(self.input_event - 1 + self.xml_recess_nr)], \
                                            ]
                values_list.extend(values_list_complement) 
                
                self.xml_geo_style("Subtraction_Geo_Body_Style.pypsub", "1", "Sub", str(self.xml_recess_nr),  False, " ", "SubMat" + str(self.xml_recess_nr), True, values_list, True, constraints_list, False, constraints_condition_list)

                #Style_Material_Subtraction
                #page-nr
                build_ele = self.build_ele_list[build_ele_start + 1]

                #Invisible values

                values_list = []

                constraints_list = [ ]   

                constraints_condition_list =[]    
                                     
                self.xml_style_material("Style_Material_Subtraction.pypsub", "1", False, " ", "SubMat" ,  str(self.xml_recess_nr), False, values_list, False, constraints_list, False, constraints_condition_list)


###########################################################
# Basic subroutine
###########################################################
# Special subroutine: Style - Modelling
    def xml_style(self, pyp_name, page_number, id_name,  values, values_list, constraints, constraints_list):
        """
        Create the XML_element: Style_Design

        Args:
            pyp_name:           pypsub name
            page_number:        Page number
            id_name:            ID name
            values:             Values True/False
            values_list:        Values List
            constraints:        Constraints True/False
            constraints_list:   Constraints List
        Returns:
            xml script
        """

        #SubElement
        self.xml_subelement = ElementTree.SubElement(self.xml_element, "SubElement")

        #PyP
        self.xml_pyp = ElementTree.SubElement(self.xml_subelement, "PyP")
        self.xml_pyp.text = self.pp_editor_path + pyp_name

        #PageIndex
        self.xml_pageindex = ElementTree.SubElement(self.xml_subelement, "PageIndex")
        self.xml_pageindex.text = page_number

        #ID
        self.xml_id = ElementTree.SubElement(self.xml_subelement, "ID")
        self.xml_id.text = id_name

        #Values
        if values == True:
            self.xml_values_tf = ElementTree.SubElement(self.xml_subelement, "Values")

            for i_idx in range(0, len(values_list) ):
                self.xml_values = ElementTree.SubElement(self.xml_values_tf, values_list[i_idx] [0] )
                self.xml_values.text = values_list[i_idx][1] 

        #Constraints
        if constraints == True:
            self.xml_constraints_tf = ElementTree.SubElement(self.xml_subelement, "Constraints")

            for j_idx in range(0, len(constraints_list)):

                self.xml_constraints = ElementTree.SubElement(self.xml_constraints_tf, constraints_list[j_idx] [0] )

                for k_idx in range(1, len(constraints_list[j_idx]), 2):
                    self.xml_constraints_1 = ElementTree.SubElement(self.xml_constraints, constraints_list[j_idx] [k_idx] )
                    self.xml_constraints_1.text = constraints_list[j_idx] [k_idx+1] 


# Special subroutine: basic body geometry
    def xml_geo_style(self, pyp_name, page_number, id_name, id_number, visible, visible_value, composite_material, values, values_list, constraints, constraints_list, constraints_condition, constraints_condition_list):
        """
        Create the XML_element: Beam_Geo_Body_Style

        Args:
            pyp_name:           pypsub name
            page_number:        Page number
            id_name:            ID name
            id_number:          ID number
            composite_material: composite Material
            values:             Values True/False
            values_list:        Values List
            constraints:        Constraints True/False
            constraints_list:   Constraints List
        Returns:
            xml script
        """

        #SubElement
        self.xml_subelement = ElementTree.SubElement(self.xml_element, "SubElement")

        #PyP
        self.xml_pyp = ElementTree.SubElement(self.xml_subelement, "PyP")
        self.xml_pyp.text = self.pp_editor_path + pyp_name

        #PageIndex
        self.xml_pageindex = ElementTree.SubElement(self.xml_subelement, "PageIndex")
        self.xml_pageindex.text = page_number

        #Visible
        if visible == True:
            self.xml_visible = ElementTree.SubElement(self.xml_subelement, "Visible")
            self.xml_visible.text = visible_value

        #ID
        self.xml_id = ElementTree.SubElement(self.xml_subelement, "ID")
        self.xml_id.text = id_name + id_number

        #Composite
        self.xml_compo = ElementTree.SubElement(self.xml_subelement, "Composite")
        self.xml_compo.text = id_name + id_number + "," + "StyleDesign"  + "," +  composite_material

        #Values
        if values == True:
            self.xml_values_tf = ElementTree.SubElement(self.xml_subelement, "Values")

            for i_idx in range(0, len(values_list) ):
                self.xml_values = ElementTree.SubElement(self.xml_values_tf,   values_list[i_idx] [0] )
                self.xml_values.text = values_list[i_idx][1]
        #Constraints
        if constraints == True:
            self.xml_constraints_tf = ElementTree.SubElement(self.xml_subelement, "Constraints")

            for j_idx in range(0, len(constraints_list)):

                self.xml_constraints = ElementTree.SubElement(self.xml_constraints_tf, constraints_list[j_idx] [0] )

                for k_idx in range(1, len(constraints_list[j_idx]), 2):
                    self.xml_constraints_1 = ElementTree.SubElement(self.xml_constraints, constraints_list[j_idx] [k_idx] )
                    self.xml_constraints_1.text = constraints_list[j_idx] [k_idx+1] 


        #Constraints_Condition
        if constraints_condition == True:
            self.xml_constraints_tf = ElementTree.SubElement(self.xml_subelement, "Constraints")

            for j_idx in range(0, len(constraints_condition_list)):

                self.xml_constraints = ElementTree.SubElement(self.xml_constraints_tf, constraints_condition_list[j_idx] [0] )

                for k_idx in range(1, len(constraints_condition_list[j_idx]), 4):

                    self.xml_constraints_1 = ElementTree.SubElement(self.xml_constraints, constraints_condition_list[j_idx] [k_idx] )
                    self.xml_constraints_1.text = constraints_condition_list[j_idx] [k_idx+1]
                    
                    self.xml_constraints_1 = ElementTree.SubElement(self.xml_constraints, constraints_condition_list[j_idx] [k_idx+2] )
                    self.xml_constraints_1.text = constraints_condition_list[j_idx] [k_idx+3]



    def xml_geo_style_stair(self, pyp_name, page_number, id_name, id_number, visible, visible_value, composite_material, composite_shape, values, values_list, constraints, constraints_list, constraints_condition, constraints_condition_list):

        """
        Create the XML_element: Stair_Geo_Body_Style

        Args:
            pyp_name:           pypsub name
            page_number:        Page number
            id_name:            ID name
            id_number:          ID number
            composite_material: composite Material
            values:             Values True/False
            composite_shape:    composite Material
            values_list:        Values List
            constraints:        Constraints True/False
            constraints_list:   Constraints List
        Returns:
            xml script
        """

        #SubElement
        self.xml_subelement = ElementTree.SubElement(self.xml_element, "SubElement")

        #PyP
        self.xml_pyp = ElementTree.SubElement(self.xml_subelement, "PyP")
        self.xml_pyp.text = self.pp_editor_path + pyp_name

        #PageIndex
        self.xml_pageindex = ElementTree.SubElement(self.xml_subelement, "PageIndex")
        self.xml_pageindex.text = page_number

        #Visible
        if visible == True:
            self.xml_visible = ElementTree.SubElement(self.xml_subelement, "Visible")
            self.xml_visible.text = visible_value

        #ID
        self.xml_id = ElementTree.SubElement(self.xml_subelement, "ID")
        self.xml_id.text = id_name + id_number

        #Composite
        self.xml_compo = ElementTree.SubElement(self.xml_subelement, "Composite")
        self.xml_compo.text = id_name + id_number + "," + "StyleDesign"  + "," +  composite_material + "," + composite_shape

        #Values
        if values == True:
            self.xml_values_tf = ElementTree.SubElement(self.xml_subelement, "Values")

            for i_idx in range(0, len(values_list) ):
                self.xml_values = ElementTree.SubElement(self.xml_values_tf,   values_list[i_idx] [0] )
                self.xml_values.text = values_list[i_idx][1]
        #Constraints
        if constraints == True:
            self.xml_constraints_tf = ElementTree.SubElement(self.xml_subelement, "Constraints")

            for j_idx in range(0, len(constraints_list)):

                self.xml_constraints = ElementTree.SubElement(self.xml_constraints_tf, constraints_list[j_idx] [0] )

                for k_idx in range(1, len(constraints_list[j_idx]), 2):
                    self.xml_constraints_1 = ElementTree.SubElement(self.xml_constraints, constraints_list[j_idx] [k_idx] )
                    self.xml_constraints_1.text = constraints_list[j_idx] [k_idx+1] 


        #Constraints_Condition
        if constraints_condition == True:
            self.xml_constraints_tf = ElementTree.SubElement(self.xml_subelement, "Constraints")

            for j_idx in range(0, len(constraints_condition_list)):

                self.xml_constraints = ElementTree.SubElement(self.xml_constraints_tf, constraints_condition_list[j_idx] [0] )

                for k_idx in range(1, len(constraints_condition_list[j_idx]), 4):

                    self.xml_constraints_1 = ElementTree.SubElement(self.xml_constraints, constraints_condition_list[j_idx] [k_idx] )
                    self.xml_constraints_1.text = constraints_condition_list[j_idx] [k_idx+1]
                    
                    self.xml_constraints_1 = ElementTree.SubElement(self.xml_constraints, constraints_condition_list[j_idx] [k_idx+2] )
                    self.xml_constraints_1.text = constraints_condition_list[j_idx] [k_idx+3]



# Special subroutine: basic body material
    def xml_style_material(self, pyp_name, page_number, visible, visible_value, id_name, id_number, values, values_list, constraints, constraints_list, constraints_condition, constraints_condition_list):
        """
        Create the XML_element: Style_Material_Beam

        Args:
            pyp_name:           pypsub name
            page_number:        Page number
            visible:            Visible
            visible_value:      Visible Value
            id_name:            ID name
            id_number:          ID number
            values:             Values True/False
            values_list:        Values List
            constraints:        Constraints True/False
            constraints_list:   Constraints List
        Returns:
            xml script
        """

        #SubElement
        self.xml_subelement = ElementTree.SubElement(self.xml_element, "SubElement")

        #PyP
        self.xml_pyp = ElementTree.SubElement(self.xml_subelement, "PyP")
        self.xml_pyp.text = self.pp_editor_path + pyp_name

        #PageIndex
        self.xml_pageindex = ElementTree.SubElement(self.xml_subelement, "PageIndex")
        self.xml_pageindex.text = page_number

        #Visible
        if visible == True:
            self.xml_visible = ElementTree.SubElement(self.xml_subelement, "Visible")
            self.xml_visible.text = visible_value

        #ID
        self.xml_id = ElementTree.SubElement(self.xml_subelement, "ID")
        self.xml_id.text = id_name + id_number

        #Values
        if values == True:
            self.xml_values_tf = ElementTree.SubElement(self.xml_subelement, "Values")

            for i_idx in range(0, len(values_list) ):
                self.xml_values = ElementTree.SubElement(self.xml_values_tf,   values_list[i_idx] [0] )
                self.xml_values.text = values_list[i_idx][1]
        #Constraints
        if constraints == True:
            self.xml_constraints_tf = ElementTree.SubElement(self.xml_subelement, "Constraints")

            for j_idx in range(0, len(constraints_list)):

                self.xml_constraints = ElementTree.SubElement(self.xml_constraints_tf, constraints_list[j_idx] [0] )

                for k_idx in range(1, len(constraints_list[j_idx]), 2):
                    self.xml_constraints_1 = ElementTree.SubElement(self.xml_constraints, constraints_list[j_idx] [k_idx] )
                    self.xml_constraints_1.text = constraints_list[j_idx] [k_idx+1] 


        #Constraints_Condition
        if constraints_condition == True:
            self.xml_constraints_tf = ElementTree.SubElement(self.xml_subelement, "Constraints")

            for j_idx in range(0, len(constraints_condition_list)):

                self.xml_constraints = ElementTree.SubElement(self.xml_constraints_tf, constraints_condition_list[j_idx] [0] )

                for k_idx in range(1, len(constraints_condition_list[j_idx]), 4):

                    self.xml_constraints_1 = ElementTree.SubElement(self.xml_constraints, constraints_condition_list[j_idx] [k_idx] )
                    self.xml_constraints_1.text = constraints_condition_list[j_idx] [k_idx+1]
                    
                    self.xml_constraints_1 = ElementTree.SubElement(self.xml_constraints, constraints_condition_list[j_idx] [k_idx+2] )
                    self.xml_constraints_1.text = constraints_condition_list[j_idx] [k_idx+3]           
                    
                  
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
                        

