"""
Script for DoubleTee_Beam_Geo_Body.py
"""

import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements
from BuildingElementPaletteService import BuildingElementPaletteService
from BuildingElementService import BuildingElementService
import NemAll_Python_AllplanSettings as AllplanSettings

import NemAll_Python_IFW_Input as AllplanIFW
import NemAll_Python_IFW_ElementAdapter as AllplanElementAdapter
from BuildingElementConverter import BuildingElementConverter
import GeometryValidate as GeometryValidate

from StdReinfShapeBuilder.RotationAngles import RotationAngles

from enum import Enum
from datetime import datetime

import timeit

from  .PP_Interpret_Basics import Select_Basics
from  .PP_Interpret_Basics import Transform_Basics
from  .PP_Interpret_Basics import Select_Elements
from  .PP_Interpret_Basics import PP_Editor_PreView
from  .PP_Interpret_Basics import PP_Interactor_Util
from  .PP_Interpret_Basics import PP_Interpret_Util
from  .PP_Interpret_Basics import interpret

from  .PP_Warped_Slab_Basics import Warped_Slab_Basics
from  .PP_Warped_Slab_Basics import Warped_Slab_Fixtures
from  .PP_Warped_Slab_Basics import Warped_Slab_IA

from BuildingElementParameterListUtil import BuildingElementParameterListUtil as ParameterListUtil

import math

print('Load DoubleTee_Beam_IA.py')

class InputState(Enum):
    SELECT_ELEMENT_REINFORCEMENT    = 1
    VIEW_ELEMENT_REINFORCEMENT      = 2
    CREATE_ELEMENT_REINFORCEMENT    = 3
    CREATE_FINAL_REINFORCEMENT      = 4
    ACTIVATE_ELEMENTS               = 5
    ACTIVATE_ELEMENTS_LINE          = 6
    TAKE_OVER_REINFORCEMET          = 7
    FINISH                          = 99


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

#hier besser das eigene PP darstellen!!!!
def create_element(build_ele_list,build_ele_composite, doc):

    """
    Creation of element (only necessary for the library preview)

    Args:
        build_ele: the building element.
        doc:       input document
    """


    build_ele_service          = BuildingElementService()

    pyp_path_etc = AllplanSettings.AllplanPaths.GetEtcPath() + "Library\\PythonParts\\PP-Editor"
    palette_name = "PI_Plates_Geo_Body.pypsub"  

    result, _,build_ele_list, _,build_ele_composite, _, _ = \
        build_ele_service.read_data_from_pyp(pyp_path_etc + "\\" + palette_name,
                                            None, False, None)
        
  
    PP_Editor_PreView(doc).import_parameter_list(build_ele_list)
    
    element = interpret(doc)
    _ , _ , _ ,_ , element = interpret(doc).create(build_ele_list, build_ele_composite, None, None, None, None)

    return element 
 
def create_interactor(coord_input, pyp_path, show_pal_close_btn, str_table_service, build_ele_list, build_ele_composite, control_props_list, modify_uuid_list):
    """
    Create the interactor

    Args:
        coord_input:        coordinate input
        pyp_path:           path of the pyp file
        str_table_service:  string table service
    """

    return GetWarpedSlabInteractor(coord_input, pyp_path, str_table_service, build_ele_list, build_ele_composite, control_props_list, modify_uuid_list)


class GetWarpedSlabInteractor():

    """
    Definition of class GetWarpedSlabInteractor
    """

    def __init__(self, coord_input, pyp_path, str_table_service, build_ele_list, build_ele_composite, control_props_list, modify_uuid_list):
        """
        Initialization of class GetWarpedSlabInteractor

        Args:
            coord_input:        coordinate input
            pyp_path:           path of the pyp file
            str_table_service:  string table service
        """

        self.coord_input                = coord_input
        self.pyp_path                   = pyp_path
        self.str_table_service          = str_table_service
        self.input_state                = InputState.SELECT_ELEMENT_REINFORCEMENT
        self.object_type                = "SubPythonPart"
        self.build_ele_list             = build_ele_list
        self.build_ele_composite        = build_ele_composite
        self.control_props_list         = control_props_list
        self.view_ele                   = None
        self.first_point_input          = True
        self.first_point                = AllplanGeo.Point3D()
        self.second_point               = AllplanGeo.Point3D()
        self.input_pnt                  = False
        self.m_model_ele_list           = []
        self.m_reinf_ele_list           = []
        self.m_handle_list              = []
        self.m_model_ele_list_reserve   = []
        self.m_model_ele_list_reserve_without_reinf = []
        self.palette_input              = False
        self.geometry_change            = False    #change geometry on page 2
        self.modeltype1                 = -1       #  3D <-> PP
        self.withreinforcement          = 1
        self.with3dbody                 = 1
        self.bending_roller             = 4
        self.steel_grade                = 1
        self.recess_exist               = 0     #exist recess

        #checkprintlevel
        self.cpl1 = False    # functions
        self.cpl2 = False    # parameters

        #programmsteuerung
        self.hiddenpage_geo             = True #True

        self.new_pyp_name = pyp_path + "\\DoubleTee_Beam_Mod.pyp"

#       pick reinforcement from element
        self.build_ele_service          = BuildingElementService()

        #set fixture default values
        Warped_Slab_Basics.alloc_warped_slabs_fixture_values(self)

        #create original-position
        rot_angles = RotationAngles(90.,0.,90.)  
        self.rot_mat_create = AllplanGeo.Matrix3D(rot_angles.get_rotation_matrix())    #ungenaue wertw  

        #conditions for selecting area reinforcement
        Warped_Slab_Basics.set_area_reinforcement_condition_values(self)

        #hier Click auf PP-Subgroup zum Selectieren des Elementes
        PP_Interactor_Util.create_text_line_element(self, 4057)

        self.palette_service = BuildingElementPaletteService(build_ele_list, build_ele_composite,
                                                             "",  
                                                             control_props_list, pyp_path + "\\DoubleTee_Beam_IA")
        self.palette_service.show_palette("DoubleTee_Beam_IA.pypsub")     

        self.set_filer_query()


    def on_preview_draw(self):
        """
        Handles the preview draw event
        """
        if self.cpl1: print("on_preview_draw")

    def on_mouse_leave(self):
        """
        Handles the mouse leave event
        """

        #draw the temporary placed element
        if self.palette_input == True:
            self.draw_preview(self.input_pnt)
            return True

    def on_cancel_function(self):
        """
        Check for input function cancel in case of ESC

        Returns:
            True/False for success.
        """

        # close palette
        self.palette_service.close_palette()
        return True   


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
    
        if self.cpl1: print("process_mouse_msg",self.input_state,self.palette_input)

        # select the element
        if self.input_state == InputState.SELECT_ELEMENT_REINFORCEMENT:
            return self.create_python_part_reinforcement_slab()
           
        # create all selectet elements
        if self.input_state == InputState.CREATE_FINAL_REINFORCEMENT:
            self.input_state = InputState.FINISH
            return True

        # finish
        if self.input_state == InputState.FINISH:
            # close palette
            self.palette_service.close_palette()
            return False 

        # draw the temporary placed element - beginn
        if self.palette_input == True:
            self.draw_preview(self.input_pnt)
            return True


        #----------------- set the placement point-preview am cursor
 
        input_pnt = self.coord_input.GetInputPoint(mouse_msg, pnt, msg_info,
                                                self.first_point, not self.first_point_input).GetPoint()

        #preview am cursor
        if self.input_state != InputState.ACTIVATE_ELEMENTS and self.input_state != InputState.TAKE_OVER_REINFORCEMET :
            self.draw_preview(input_pnt)


        if self.coord_input.IsMouseMove(mouse_msg):
            return True

        self.input_pnt = input_pnt

        #----------------- Change to "To point" input
        if self.input_state == InputState.ACTIVATE_ELEMENTS_LINE:
            if not self.first_point_input:
                self.second_point = input_pnt

                self.view_proj_sav = self.coord_input.GetViewWorldProjection()

                #Button - aktivieren: enadble
                self.build_ele_list[4].Button1Enable.value = False
                self.build_ele_list[4].Button2Enable.value = True
                self.palette_service.update_palette(-1, True)

                PP_Interactor_Util.create_text_line_element(self, 4064)
                self.input_state = InputState.ACTIVATE_ELEMENTS
                return True

        #----------------- Change to "From point" input
        # activate unwarped slabs
        if self.input_state == InputState.ACTIVATE_ELEMENTS:
            if self.first_point_input:
                self.first_point = input_pnt
                self.first_point_input = False
                PP_Interactor_Util.create_text_line_next_point(self, 4062)
                self.input_state = InputState.ACTIVATE_ELEMENTS_LINE

                return True
            

        #place the element on the drawing file
        if self.input_state == InputState.VIEW_ELEMENT_REINFORCEMENT:
            self.input_state = InputState.CREATE_ELEMENT_REINFORCEMENT

            self.draw_preview(AllplanGeo.Point3D(self.input_pnt))

            self.palette_input = True

        # takeover reinforcement in unwarped slabs
        if self.input_state == InputState.TAKE_OVER_REINFORCEMET:

            self.select_single_unwarped_element(mouse_msg, pnt, msg_info)

            #delete hook + activate checkbox
            self.build_ele_list[4].Element_activation.value = False
            self.build_ele_list[4].Button2Enable.value = False
            self.build_ele_list[4].ElementActivationEnable.value = True

            #refresh page
            self.palette_service.update_palette(-1, True) 

            #preview
            self.create_python_part_reinforcement_slab()

            #hint on screen
            PP_Interactor_Util.create_text_line_element(self, 4057)

            return True
            
        #neues Element wählen und absetzen 
        if self.coord_input.IsMouseMove(mouse_msg):
            return True

        return True  


    def on_control_event(self, event_id):
        """
        On control event

        Args:
            event_id: event id of control.
        """

        # activate unwarped slabs
        if event_id == 8900:
            self.input_state = InputState.ACTIVATE_ELEMENTS
            PP_Interactor_Util.create_text_line_point(self, 4061)

            #Haken: disable
            self.build_ele_list[4].ElementActivationEnable.value = False
            self.palette_service.update_palette(-1, False)

            self.palette_input = False  #draw the temporary placed element - ende

        # create reinforcement in unwarped slabs
        if event_id == 8901:
            self.input_state = InputState.CREATE_FINAL_REINFORCEMENT
            self.select_python_part_warped_slab_all_groups()

            #set activate+creation
            self.build_ele_list[4].Button1Enable.value = True
            self.build_ele_list[4].Button2Enable.value = False
            self.palette_service.update_palette(-1, False)

            self.first_point_input = True
            PP_Interactor_Util.create_text_line_element(self, 4063)
            self.input_state = InputState.ACTIVATE_ELEMENTS

        # takeover reinforcement from unwarped slabs
        if event_id == 8902:
            #alle shapes leeren
            self.build_ele_list[4].Shape1.value = 0
            self.build_ele_list[4].Shape2.value = 0
            self.build_ele_list[4].Shape3.value = 0
            self.build_ele_list[4].Shape4.value = 0
            self.build_ele_list[4].Shape5.value = 0
            self.build_ele_list[4].Shape6.value = 0
            self.build_ele_list[4].Shape7.value = 0
            self.build_ele_list[4].Shape8.value = 0
            self.build_ele_list[4].Shape9.value = 0

            self.build_ele_list[5].Shape1.value = 0
            self.build_ele_list[5].Shape2.value = 0
            self.build_ele_list[5].Shape3.value = 0
            self.build_ele_list[5].Shape4.value = 0
            self.build_ele_list[5].Shape5.value = 0
            self.build_ele_list[5].Shape6.value = 0
            self.build_ele_list[5].Shape7.value = 0
            self.build_ele_list[5].Shape8.value = 0
            self.build_ele_list[5].Shape9.value = 0
            self.palette_service.update_palette(-1, False)

            self.input_state = InputState.TAKE_OVER_REINFORCEMET

            #hint on screen
            PP_Interactor_Util.create_text_line_element(self, 4113)
   
                             
    def modify_element_property(self, page, name, value):
        """
        Modify property of element

        Args:
            page:   the page of the property
            name:   the name of the property.
            value:  new value for property.
            page-nr:
            0        modeling
            1        design
            2 (-)    TT-geoemtry --> hidden(n) !
            3 (2)    shape-reinforcement
            4 (3)    reiforcement values
        """
        if self.cpl1: print("local-modify_element_property page, name, value", page, name, value,self.build_ele_list[4].Element_activation.value)

        update_palette = self.palette_service.modify_element_property(page, name, value)

        if not self.input_pnt:
            self.input_pnt = AllplanGeo.Point3D()

        if page == 1 and name == "Surface":
            Select_Basics.import_design_values(self, self.build_ele_list, 2)

        if page == 1 and name == "SectionFillOn" and value == 1:
            Select_Basics.import_design_values(self, self.build_ele_list, 2)

        if page == 1 and name == "SectionFilling":
            self.design_event(page, name, value)
            self.palette_service.update_palette(-1, True)

        if self.hiddenpage_geo == True:
            page_nr = 2
        else:
            page_nr = 3
        # new placement with new reinforcement-preview - click on shapes on/off
        if page == page_nr and name.__contains__("Shape") == True and self.build_ele_list[4].Element_activation.value == True:
            #alle shapes leeren
            self.build_ele_list[4].Shape1.value = 0
            self.build_ele_list[4].Shape2.value = 0
            self.build_ele_list[4].Shape3.value = 0
            self.build_ele_list[4].Shape4.value = 0
            self.build_ele_list[4].Shape5.value = 0
            self.build_ele_list[4].Shape6.value = 0
            self.build_ele_list[4].Shape7.value = 0
            self.build_ele_list[4].Shape8.value = 0
            self.build_ele_list[4].Shape9.value = 0

            self.build_ele_list[5].Shape1.value = 0
            self.build_ele_list[5].Shape2.value = 0
            self.build_ele_list[5].Shape3.value = 0
            self.build_ele_list[5].Shape4.value = 0
            self.build_ele_list[5].Shape5.value = 0
            self.build_ele_list[5].Shape6.value = 0
            self.build_ele_list[5].Shape7.value = 0
            self.build_ele_list[5].Shape8.value = 0
            self.build_ele_list[5].Shape9.value = 0
            exec("self.build_ele_list[4]." + str(name) + "." + "value = 1")
            exec("self.build_ele_list[5]." + str(name) + "." + "value = 1")

            #set input state
            self.input_state = InputState.SELECT_ELEMENT_REINFORCEMENT

            #delete hook + activate checkbox
            self.build_ele_list[4].Element_activation.value = False
            self.build_ele_list[4].ElementActivationEnable.value = True

            #Buttons: disadble
            self.build_ele_list[4].Button1Enable.value = False
            self.build_ele_list[4].Button2Enable.value = False

            # set default values for preview-element
            self.build_ele_list[3].OverallLengthFromPlacement.value = 5000.
            self.build_ele_list[3].OverallWidth.value = 2500.
            self.build_ele_list[3].OverallDepth.value = 500.
            self.build_ele_list[3].FlangeDepth.value = 100.
            self.build_ele_list[3].LeftFlangeWidth.value = 500.
            self.build_ele_list[3].RightFlangeWidth.value = 500.
            self.build_ele_list[3].FlangeDraft.value = 0.
            self.build_ele_list[3].FlangeTopFillet.value = 0.
            self.build_ele_list[3].FlangeBaseFillet.value = 0.
            self.build_ele_list[3].StemTopWidth.value = 200.
            self.build_ele_list[3].StemBaseWidth.value = 100.
            self.build_ele_list[3].StemTopFillet.value = 0.
            self.build_ele_list[3].StemBaseFillet.value = 0.
            self.build_ele_list[3].FlangeChamfer.value = 0.
            self.build_ele_list[3].StemTopChamfer.value = 0.
            self.build_ele_list[3].StemBaseChamfer.value = 0.

            # delete lists
            self.m_model_ele_list = []
            self.m_model_ele_list_reserve = []
            self.m_reinf_ele_list = []

            #hier Click auf PP-Subgroup zum Selectieren des Elementes
            PP_Interactor_Util.create_text_line_element(self, 4057)

            self.palette_service.update_palette(-1, False)
            

        # enable von Unwarped slabs stellen
        if self.hiddenpage_geo == True:
            page_nr = 2
        else:
            page_nr = 3
        if page == page_nr and name == "Element_activation" and value == 1:
            #hier Click auf PP-Subgroup zum Selectieren des Elementes
            PP_Interactor_Util.create_text_line_element(self, 4063)

            #Haken: disable
            self.build_ele_list[4].Button1Enable.value = True
            self.palette_service.update_palette(-1, False)

        if self.hiddenpage_geo == True:
            page_nr = 3
        else:
            page_nr = 4
        if page == page_nr :  #mod. on the reinforcement-page
            Warped_Slab_IA.import_parameter_list(self,self.build_ele_list)#für den Fall, das er mit dem Curosr nicht über die Konstuktionsfläche geht


        # draw for the rest
        if update_palette:
            self.palette_service.update_palette(-1, False)

        self.draw_preview(self.input_pnt)

 
    def select_python_part_warped_slab_all_groups(self):

        """ Select all PythonPartgroup warped slab"""

        #activate the elements
        self.select_python_part_warped_slabs_by_line()

        #liste mit allen Parametern der ws
        self.element_parameter_list = []
        #liste der GUID aller Verlegungen
        element_parent_guid_list = []

        SelectedObjects = AllplanElementAdapter.BaseElementAdapterList()
        SelectedObjects = AllplanIFW.SelectElementsService.SelectByPolygon(self.coord_input.GetInputViewDocument(),
                                                                           self.sel_polygon,
                                                                           self.view_proj_sav,
                                                                           AllplanIFW.SelectElementsService.SELECT_INTERSECTED,
                                                                           self.sel_query)
        #Vorlauf - Bereitstellung fehlender Werte
        for element in SelectedObjects: # kann über mehrere Placements gehen

            self.parameters_parent_wash_list = []

            # save parameter
            success, name, parameters = AllplanBaseElements.PythonPartService.GetParameter(element)
            if self.cpl2:print("parameters",parameters)
            #----------------- save the group data UUID - placement
            pyp_group_ele = AllplanElementAdapter.BaseElementAdapterParentElementService.GetParentElement(element)
            
            #select wash-parameter per placement
            success, name, parameters_parent = AllplanBaseElements.PythonPartService.GetParameter(pyp_group_ele)
            self.parameters_parent_wash_list.extend([("Height=" + str(ParameterListUtil.get_value(parameters_parent,"Height"))) + "\n"])
            self.parameters_parent_wash_list.extend([("WidthLeft=" + str(ParameterListUtil.get_value(parameters_parent,"WidthLeft"))) + "\n"])
            self.parameters_parent_wash_list.extend([("WidthRight=" + str(ParameterListUtil.get_value(parameters_parent,"WidthRight"))) + "\n"])
            self.parameters_parent_wash_list.extend([("WidthLine1=" + str(ParameterListUtil.get_value(parameters_parent,"WidthLine1"))) + "\n"])
            self.parameters_parent_wash_list.extend([("WidthLine2=" + str(ParameterListUtil.get_value(parameters_parent,"WidthLine2"))) + "\n"])
            
            #ermittlung der parent-UUID vom placement:--> uws zuordnen
            group_model_uuid = str(pyp_group_ele.GetModelElementUUID())
            parameters.extend([("GUIDParent=" + str(group_model_uuid)) + "\n"])

            # GUID speichern
            element_parent_guid_list.append(group_model_uuid)

            self.element_parameter_list.append(parameters)

            #offsets per element - for washes over/between 2 neighbor-elements
            #1) Originallagen der Mittelpunktachsen aller element ermitteln
            success, placement_mat = AllplanBaseElements.PythonPartService.GetPlacementMatrix(element)

            #startpoint aus placementmatrix
            trans_1 = placement_mat.GetTranslationVector()

            #elementlänge bestimmen - erstellungslage
            overall_length = float(ParameterListUtil.get_value(parameters,"OverallLengthFromPlacement"))

            # endpunkt bestimmen  - erstellungslage des elementes
            end_point = AllplanGeo.Point2D(overall_length, 0.)

            # endpunkt zu 3D umformen
            end_point_3D = AllplanGeo.Point3D(end_point.X,end_point.Y, 0.)
            end_point_rot = AllplanGeo.Transform(end_point_3D, placement_mat)

            # transformation des endpunktes - global
            start_point = AllplanGeo.Point2D(trans_1.X, trans_1.Y)

            end_point_rot = AllplanGeo.Point2D(end_point_rot)

            #wash-parameter-geo per parent-placement
            #speichern Start-Endpunkt Mittellinie-UWS
            self.parameters_parent_wash_list.extend([("StartPoint=" + str(start_point)) + "\n"])
            self.parameters_parent_wash_list.extend([("EndPoint=" + str(end_point_rot)) + "\n"])

            #vorbelegen offsets
            self.parameters_parent_wash_list.extend([("Offset1LExist=" + str(int(0))) + "\n"])
            self.parameters_parent_wash_list.extend([("Offset2LExist=" + str(int(0))) + "\n"])
            self.parameters_parent_wash_list.extend([("Offset1RExist=" + str(int(0))) + "\n"])
            self.parameters_parent_wash_list.extend([("Offset2RExist=" + str(int(0))) + "\n"])

            self.parameters_parent_wash_list.extend([("Offset1l=" + str(float(0))) + "\n"])
            self.parameters_parent_wash_list.extend([("Offset1r=" + str(float(0))) + "\n"])
            self.parameters_parent_wash_list.extend([("Offset2l=" + str(float(0))) + "\n"])
            self.parameters_parent_wash_list.extend([("Offset2r=" + str(float(0))) + "\n"])

            parameters.extend(self.parameters_parent_wash_list)

            #save placement_mat
            self.element_parameter_list.append(placement_mat)

        #calculate offsets
        # double ws elements exist?
        _, element_parent_guid_list = Select_Elements.scan_list_doubling(element_parent_guid_list, 1)
 
        for _ in element_parent_guid_list:

            if len(self.element_parameter_list) == 2: # ein element

                # Mittellinie -Endpunkt berechnen
                start_point1    = ParameterListUtil.get_value(self.element_parameter_list[0],"StartPoint","point2d")
                end_point1      = ParameterListUtil.get_value(self.element_parameter_list[0],"EndPoint","point2d")

                #placement-line auf Anfangsprofil bilden
                
                start_hlp_pnt   = AllplanGeo.Point3D(0,0,0)
                end_hlp_pnt     = AllplanGeo.Point3D(0,-1000,0) # positive richtung

                #in globallage transformieren
                place_mat = AllplanGeo.Matrix3D(self.element_parameter_list[1])

                start_hlp_pnt = AllplanGeo.Transform(start_hlp_pnt, place_mat)
                end_hlp_pnt = AllplanGeo.Transform(end_hlp_pnt, place_mat)

                #das wird neue placementline: 2D
                place_line = AllplanGeo.Line2D(AllplanGeo.Point2D(start_hlp_pnt), AllplanGeo.Point2D(end_hlp_pnt))

            for indx in range (0, len(self.element_parameter_list) - 2, 2): # [i]-parameter [i+1]-matrix
                #expect BeamNumber are ascending!
                guid_parent = ParameterListUtil.get_value(self.element_parameter_list[indx],"GUIDParent")
                if guid_parent == _: 

                    # ist offset korrekt??
                    #offsets lesen
                    beam_offset_start    = ParameterListUtil.get_value(self.element_parameter_list[indx],"BeamOffsetStart","checkbox")
                    beam_offset_end      = ParameterListUtil.get_value(self.element_parameter_list[indx],"BeamOffsetEnd","checkbox")

                    # auslesen der anfangs-endpunkte von indx + indx +1
                    start_point1    = ParameterListUtil.get_value(self.element_parameter_list[indx],"StartPoint","point2d")
                    end_point1      = ParameterListUtil.get_value(self.element_parameter_list[indx],"EndPoint","point2d")
                    start_point2    = ParameterListUtil.get_value(self.element_parameter_list[indx + 2],"StartPoint","point2d")
                    end_point2      = ParameterListUtil.get_value(self.element_parameter_list[indx + 2],"EndPoint","point2d")

                    # hier locale diff ausrechnen
                    #lokal diff: Anfang
                    placement_line = AllplanGeo.Line2D(AllplanGeo.Point2D(start_point1), AllplanGeo.Point2D(end_point1))
                    x_anf_loc = AllplanGeo.TransformCoord.PointLocal(placement_line, AllplanGeo.Point2D(start_point2)).X
                    x_anf_loc = round(x_anf_loc, 3)
                    if x_anf_loc < 0.:
                        err = ParameterListUtil.set_value(self.element_parameter_list[indx + 2], "Offset1LExist", beam_offset_start)
                        err = ParameterListUtil.set_value(self.element_parameter_list[indx + 2], "Offset1l", x_anf_loc)

                    else:
                        err = ParameterListUtil.set_value(self.element_parameter_list[indx], "Offset1RExist", beam_offset_start)
                        err = ParameterListUtil.set_value(self.element_parameter_list[indx], "Offset1r", x_anf_loc)

                    #lokal diff: Ende
                    placement_line  = AllplanGeo.Line2D(AllplanGeo.Point2D(end_point1), AllplanGeo.Point2D(start_point1))
                    x_end_loc = AllplanGeo.TransformCoord.PointLocal(placement_line, AllplanGeo.Point2D(end_point2)).X
                    x_end_loc = round(x_end_loc, 3)
                    if x_end_loc < 0.:
                        err = ParameterListUtil.set_value(self.element_parameter_list[indx + 2], "Offset2LExist", beam_offset_end)
                        err = ParameterListUtil.set_value(self.element_parameter_list[indx + 2], "Offset2l", x_end_loc)
                    else:
                        err = ParameterListUtil.set_value(self.element_parameter_list[indx], "Offset2RExist", beam_offset_end)
                        err = ParameterListUtil.set_value(self.element_parameter_list[indx], "Offset2r", x_end_loc)
             
        print("\n\nCreation time: ", timeit.timeit(stmt  = self.create_python_part_warped_slab_all_groups, number = 1))
        
        return True



    def select_python_part_warped_slabs_by_line(self):

        """ Select special parts of the PythonPartgroup warped slab"""

        #----------------- create the view polygon

        sel_polyline = AllplanGeo.Polyline2D()

        sel_polyline += self.view_proj_sav.WorldToView(self.first_point)
        sel_polyline += self.view_proj_sav.WorldToView(self.second_point)

        err, sel_polyline_par = AllplanGeo.Offset(10, sel_polyline, False)

        if err:
            self.error = "Selection polyline has a wrong geometry"
            return

        sel_polyline_par.Reverse()

        self.sel_polygon = AllplanGeo.Polygon2D()

        for pnt in sel_polyline.Points:
            self.sel_polygon += pnt

        for pnt in sel_polyline_par.Points:
            self.sel_polygon += pnt

        self.sel_polygon += self.sel_polygon.StartPoint

        self.first_point       = AllplanGeo.Point3D()
        self.second_point      = AllplanGeo.Point3D()


    def create_python_part_warped_slab_all_groups(self):

        """ 
        Create all PythonPartgroup warped slab
        """

        # use values from warped slab
        if self.geometry_change == False: 

            self.undo_step = AllplanIFW.UndoRedoService(self.coord_input.GetInputViewDocument(), True)

            AllplanBaseElements.LockGraphicsEngineUpdate(self.coord_input.GetInputViewDocument(), True)

            start_time = datetime.now()

            for indx in range(0, len(self.element_parameter_list),2):
 
               # hier schleife über element_parameter_list
                parameter = self.element_parameter_list[indx]
                placement_mat = self.element_parameter_list[indx+1]

                self.input_pnt = AllplanGeo.Point3D()

                # hier parameter dem eigenen PP zuordnen
                for i_ele in range(0,len(self.build_ele_list)):
                    if self.build_ele_list[i_ele].element_id == "DoubleTeeBeam1___":
                        BuildingElementConverter.read_from_list(self.build_ele_list[i_ele], parameter)
                        #Brep3D/Polyhedron?
                        if self.build_ele_list[i_ele].FlangeTopFillet.value == 0.0 and \
                            self.build_ele_list[i_ele].FlangeBaseFillet.value == 0.0 and \
                            self.build_ele_list[i_ele].StemTopFillet.value == 0.0 and \
                            self.build_ele_list[i_ele].StemBaseFillet.value == 0.0:
                            self.switch_brep3d_polyhedron = 0 # polyhedron
                            print("polyhedron")
                        else:
                            self.switch_brep3d_polyhedron = 1 # brep3d
                            print("brep3d")

                #create element
                self.create(self.build_ele_list, self.palette_service.build_ele_composite)
     
 #               self.palette_service.update_palette(-1, True)

                #create on drawing file
                if self.modeltype1 > -1:    #durchlauf,sonst abbruch am anfang

                    #create the correct modeltype
                    Select_Basics.create_modeling(self)

                    #draw the temporary placed element permanent in the drawing file
                    AllplanBaseElements.CreateElements(self.coord_input.GetInputViewDocument(),
                                                        placement_mat, 
                                                        self.m_model_ele_list, [], None, createUndoStep = False) 

                    self.undo_step.CollectElementsForMultipleTransactions()

                    current_time = datetime.now()

                    if (current_time - start_time).total_seconds() * 1000 > 1000:
                        AllplanBaseElements.LockGraphicsEngineUpdate(self.coord_input.GetInputViewDocument(), False)
                        AllplanBaseElements.LockGraphicsEngineUpdate(self.coord_input.GetInputViewDocument(), True)

                        start_time = datetime.now()

            AllplanBaseElements.LockGraphicsEngineUpdate(self.coord_input.GetInputViewDocument(), False)

            self.undo_step.CreateUndoStep()

        return True


    def create_python_part_reinforcement_slab(self):

        """ Create the PythonPart warped slab"""

        self.switch_brep3d_polyhedron = 0    # für bewehrungsslab --> polyhedron

        #create element
        self.create(self.build_ele_list, self.palette_service.build_ele_composite)

        self.input_state = InputState.VIEW_ELEMENT_REINFORCEMENT

        return True


    def set_filer_query(self):
        """ Set the filter-query """

        type = getattr(AllplanElementAdapter, self.object_type + "_TypeUUID", None)

        if None:
            self.element_filter = None
            return

        self.sel_query = AllplanIFW.SelectionQuery(AllplanIFW.QueryTypeID(type))
         

    def draw_preview(self, input_pnt):
        """
        Draw the preview

        Args:
            input_pnt:  Input point
        """
        #create the reinforcement
        if self.input_state == InputState.CREATE_ELEMENT_REINFORCEMENT:
            if self.build_ele_list[1].WithReinforcement.value:# and self.build_ele_list[3].WarpAngleGroup.value == 2:
                Warped_Slab_Basics.create_reinforcement(self, self.build_ele_list, 5)
            
        if self.input_state == InputState.ACTIVATE_ELEMENTS_LINE:
            line = AllplanGeo.Line2D(AllplanGeo.Point2D(self.first_point),AllplanGeo.Point2D(input_pnt))

            #set the properties
            com_prop = AllplanBaseElements.CommonProperties()
            com_prop.GetGlobalProperties()

            self.model_ele_list_line = [AllplanBasisElements.ModelElement2D(com_prop, line)]

            AllplanBaseElements.DrawElementPreview(self.coord_input.GetInputViewDocument(),
                                                   AllplanGeo.Matrix3D(),
                                                   self.model_ele_list_line, False, None)
            return


        # draw the new element for activation with line
        translation_mat = AllplanGeo.Matrix3D()
        translation_mat.SetTranslation(AllplanGeo.Vector3D(AllplanGeo.Point3D(input_pnt)))
        AllplanBaseElements.DrawElementPreview(self.coord_input.GetInputViewDocument(),
                                                translation_mat,
                                                self.m_model_ele_list,True, None)
        return 

           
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
   
#################################

    def create(self, build_ele_list, build_ele_composite):
        """
        Create the elements

        Args:
            build_ele:  the building element.

        Returns:
            tuple  with created elements, handles and reinforcement.
        """

        if Warped_Slab_IA.import_parameter_list(self, build_ele_list) == False:
            return (self.m_model_ele_list, self.m_handle_list)

        #build_ele_list --> self         
        self.withreinforcement      = build_ele_list[1].WithReinforcement.value

        if self.input_state == InputState.CREATE_FINAL_REINFORCEMENT:
            self.ref_pnt_y = (self.overall_width - self.left_flange_width - self.right_flange_width) / 2. + self.left_flange_width

        if Warped_Slab_Basics.create_profile_doubleteebeam(self, build_ele_list, 3) == False:
            return (self.m_model_ele_list, self.m_handle_list)

        if Warped_Slab_IA.create_geometry(self) == False:
            return (self.m_model_ele_list, self.m_handle_list)

        #save gravity point in parameter
        PP_Interpret_Util.set_gravity_point_sync_build_ele_list(self, build_ele_list, 3)

        if Warped_Slab_Fixtures.create_fixtures(self, build_ele_list) == False:
            return (self.m_model_ele_list, self.m_handle_list)

        if self.withreinforcement:
            Warped_Slab_Basics.create_reinforcement(self, self.build_ele_list, 5)

        #Transformation
        if Select_Basics.transform_model(self) == False:
            return (self.m_model_ele_list, self.m_handle_list)

        #PREVIEWREINFORCEMENT
        if self.create_text_headline(4065,0.,-500.) == False:
            return (self.m_model_ele_list, self.m_handle_list)

        #copy form original model_ele_list
        if self.build_ele_list[4].Element_activation.value == False: # preview for the 2. loop
            self.m_model_ele_list_reserve = self.m_model_ele_list_reserve_without_reinf[:]
        else:
            self.m_model_ele_list_reserve = self.m_model_ele_list[:]
                                                                
        return (self.m_model_ele_list, self.m_handle_list)


    def create_text_headline(self
                    ,local_number
                    ,xlocation=0.0
                    ,ylocation=0.0
                    ,text_prop=AllplanBasisElements.TextProperties()):
        """
        Create one text element

        Args:
            text:                Text string for text element
            xlocation:           Global X coordinate for text element
            ylocation:           Global Y coordinate for text element
            text_prop:           Text property element
        Return:
            Created text element
        """
        build_ele = self.build_ele_list[0]

        #------------------ assign the head shape parameter
        local_str_table, global_str_table = build_ele.get_string_tables()
        text_id_list = [4065]

        text = Select_Basics.get_choice_by_value(local_number, local_str_table, global_str_table, text_id_list)

        #------------------ Define common properties, take global Allplan
        com_prop = AllplanBaseElements.CommonProperties()
        com_prop.GetGlobalProperties()

        #------------------ Define Text
        location = AllplanGeo.Point2D(xlocation,ylocation)
        self.m_model_ele_list.append(AllplanBasisElements.TextElement(com_prop, text_prop, text, location))

        # for 2. loop
        self.m_model_ele_list_reserve_without_reinf.append(AllplanBasisElements.TextElement(com_prop, text_prop, text, location))  

        return True

                           
    def select_single_unwarped_element(self,mouse_msg, pnt, msg_info):
        """
        Select one unwarped element and load reinforcement on page

        Args:
        Return:
            Selected unwarped element
        """

        type_query = AllplanIFW.QueryTypeID(AllplanElementAdapter.PythonPart_TypeUUID)

        sel_query = AllplanIFW.SelectionQuery(type_query)

        self.element_filter = AllplanIFW.ElementSelectFilterSetting(sel_query, True)

        self.coord_input.SelectElement(mouse_msg, pnt, msg_info, False, True, True, self.element_filter)

        python_part_found = self.coord_input.GetSelectedElement()

        if python_part_found.IsNull():
            return True

#       for element_uws in python_part_found:
        success, name, parameter_uws = AllplanBaseElements.PythonPartService.GetParameter(python_part_found)

        if ParameterListUtil.get_value(parameter_uws,"ElementID") == "8001": # PP slab?
            # load parameter into the page
            for i_ele in range(0,len(self.build_ele_list)):
                if self.build_ele_list[i_ele].element_id == "DoubleTeeBeamMatShape1___":
                    BuildingElementConverter.read_from_list(self.build_ele_list[i_ele], parameter_uws)
                if self.build_ele_list[i_ele].element_id == "DoubleTeeBeamMat1___":
                    BuildingElementConverter.read_from_list(self.build_ele_list[i_ele], parameter_uws)

        return 
