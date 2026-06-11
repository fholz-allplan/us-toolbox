"""
Script for DoubleTee_Beam_Sync.py
"""

import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_Precast as AllplanPrecast
from BuildingElementPaletteService import BuildingElementPaletteService
from BuildingElementService import BuildingElementService
import NemAll_Python_AllplanSettings as AllplanSettings
import NemAll_Python_Utility as AllplanUtil

import NemAll_Python_IFW_Input as AllplanIFW
import NemAll_Python_IFW_ElementAdapter as AllplanElementAdapter
from BuildingElementConverter import BuildingElementConverter
import GeometryValidate as GeometryValidate

from StdReinfShapeBuilder.RotationAngles import RotationAngles

from  .PP_Interpret_Basics import Select_Basics
from  .PP_Interpret_Basics import PP_Editor_PreView
from  .PP_Interpret_Basics import PP_Interactor_Util
from  .PP_Interpret_Basics import PP_Interpret_Util
from  .PP_Interpret_Basics import interpret
from  .PP_Interpret_Basics import Select_Elements
from  .PP_Interpret_Basics import Transform_Basics

from  .PP_Warped_Slab_Basics import Warped_Slab_Basics
from  .PP_Warped_Slab_Basics import Warped_Slab_Fixtures
from  .PP_Warped_Slab_Basics import Warped_Slab_IA

from BuildingElementParameterListUtil import BuildingElementParameterListUtil as ParameterListUtil
import math

print('Load DoubleTee_Beam_Sync.py')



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

    return GetWarpedSlabSyncronization(coord_input, pyp_path, str_table_service, build_ele_list, build_ele_composite, control_props_list, modify_uuid_list)


class GetWarpedSlabSyncronization():

    """
    Definition of class GetWarpedSlabSyncronization
    """

    def __init__(self, coord_input, pyp_path, str_table_service, build_ele_list, build_ele_composite, control_props_list, modify_uuid_list):
        """
        Initialization of class GetWarpedSlabSyncronization

        Args:
            coord_input:        coordinate input
            pyp_path:           path of the pyp file
            str_table_service:  string table service
        """
        self.coord_input                = coord_input
        self.pyp_path                   = pyp_path
        self.str_table_service          = str_table_service
        self.build_ele_list             = build_ele_list
        self.build_ele_composite        = build_ele_composite
        self.control_props_list         = control_props_list
        self.m_model_ele_list           = []
        self.m_reinf_ele_list           = []
        self.m_handle_list              = []
        self.m_model_ele_list_reserve   = []
        self.m_model_ele_list_reserve_without_reinf = []
        self.modeltype1                 = -1       #  3D <-> PP
        self.withreinforcement          = 1
        self.with3dbody                 = 1
        self.bending_roller             = 4
        self.steel_grade                = 1
        self.recess_exist               = 0     #exist recess

        #checkprintlevel
        self.cpl1 = False    # functions
        self.cpl2 = False    # UUID_list- _ws / _uws
        self.cpl3 = False    # parameter_ws / placement_mat_ws / group_model_uuid
        self.cpl4 = False    # parameter_uws / placement_mat_uws / 
        self.cpl5 = False    # var_uws1, var_uws1_parent
        self.cpl6 = False    # double_list_uws, red_list_uws

        self.new_pyp_name = pyp_path + "\\DoubleTee_Beam_Mod.pyp"

        #set fixture default values
        Warped_Slab_Basics.alloc_warped_slabs_fixture_values(self)

        #create original-position
        rot_angles = RotationAngles(90.,0.,90.)  
        self.rot_mat_create = AllplanGeo.Matrix3D(rot_angles.get_rotation_matrix())    #ungenaue wertw  

 #       #conditions for selecting area reinforcement
        Warped_Slab_Basics.set_area_reinforcement_condition_values(self)

        #hier Click auf PP-Subgroup zum Selectieren des Elementes
        PP_Interactor_Util.create_text_line_element(self, 4092)

        
        self.palette_service = BuildingElementPaletteService(build_ele_list, build_ele_composite,
                                                             "",  
                                                             control_props_list, pyp_path + "\\DoubleTee_Beam_Sync")
        self.palette_service.show_palette("DoubleTee_Beam_Sync.pypsub")     



    def on_mouse_leave(self):
        """
        Handles the mouse leave event
        """

    def on_preview_draw(self):
        """
        Handles the preview draw event
        """
        if self.cpl1: print("on_preview_draw")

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
    
        return True  


    def on_control_event(self, event_id):
        """
        On control event

        Args:
            event_id: event id of control.
        """
        if self.cpl1:print("on_control_event", event_id)

        # Synclauf Test
        if event_id == 8910:
            self.select_python_part_warped_slab_all_groups_df(1)


        # Synclauf Start
        if event_id == 8911:
            self.select_python_part_warped_slab_all_groups_df(0)
        return           


    def select_python_part_warped_slab_all_groups_df(self,check = 0):

        """ Select all PythonPartgroup warped slab on drawing file"""

#----Ermittlung WS
        #------ test: exist WS?
        UUID_list_ws = Warped_Slab_Basics.check_ws_exist(self)
        if len(UUID_list_ws) == 0:
            #------------------ assign the info parameter
            local_str_table, global_str_table = self.build_ele_list[0].get_string_tables()
            text_id_list1 = [4111]

            headline = Select_Basics.get_choice_by_value(4111, local_str_table, global_str_table, text_id_list1) + "\n" 
            ret_answer = AllplanUtil.ShowMessageBox(headline, AllplanUtil.MB_OK)

            return

        if self.cpl2: print("UUID_list_ws",UUID_list_ws)


#----Ermittlung UWS
        #------ test: exist UWS?
        UUID_list_uws = Warped_Slab_Basics.check_uws_exist(self)
        if len(UUID_list_uws) == 0:
            #------------------ assign the info parameter
            local_str_table, global_str_table = self.build_ele_list[0].get_string_tables()
            text_id_list1 = [4110]

            headline = Select_Basics.get_choice_by_value(4110, local_str_table, global_str_table, text_id_list1) + "\n" 
            ret_answer = AllplanUtil.ShowMessageBox(headline, AllplanUtil.MB_OK)

            return
        if self.cpl2: print("UUID_list_uws",UUID_list_uws)


#----Ermittlung Doppelte Elemente in UWS - Vortest: sind kopierte Elemente uws vorhanden? wenn ja, dann GUIDParent umändern
        # double uws elements exist?
        double_list_uws, red_list_uws = Select_Elements.scan_list_doubling(UUID_list_uws)
        if self.cpl6: print("red_list_uws",red_list_uws)
        if self.cpl6: print("len(double_list_uws),double_list_uws", len(double_list_uws),double_list_uws)
 


# 7) compare: ja --> in uws neue GUIDParent eintragen <-- group_model_uuid(ws) 
        #----Ermittlung und Speicherung der neuen GUIDParent in UWS
        # wenn Dopplung vor handen, dann GUIDParent umbauen (Elemente[ws+uws] mehrmals kopiert
        if len(double_list_uws) > 0:
            #search in warped slabs
            #1) Schleife über alle WS --> vorh.
            for element_ws in AllplanBaseElements.ElementsSelectService.SelectAllElements(self.coord_input.GetInputViewDocument()):
                #   print("element_ws",element_ws)
                if element_ws == AllplanElementAdapter.SubPythonPart_TypeUUID: 
                    success, _ , parameter_ws = AllplanBaseElements.PythonPartService.GetParameter(element_ws)
                    success, placement_mat_ws = AllplanBaseElements.PythonPartService.GetPlacementMatrix(element_ws)
                    #print("parameter_ws",parameter_ws)
                    #print("placement_mat_ws",placement_mat_ws)
                    parameter_ws[:] = [line.replace('\n', '') for line in parameter_ws]

                    x_rot , _ , _ = Transform_Basics.get_angel_matrix(placement_mat_ws)
                    x_rot = x_rot * - 1.
                    x_rot = math.degrees(x_rot) - 90.
                 
                    #select the group data UUID
                    pyp_group_ele = AllplanElementAdapter.BaseElementAdapterParentElementService.GetParentElement(element_ws)
                    group_model_uuid = str(pyp_group_ele.GetModelElementUUID()) #placement-UUID

                    element_list_ws = AllplanElementAdapter.BaseElementAdapterList()
                    element_list_ws.append(element_ws)
                    #print("element_ws",len(element_list_ws),element_ws)

                    #hier min-max-box der gedrehten parentverlegung ermitteln 
                    MinMaxBox3D_GUIDParent= AllplanGeo.MinMax3D()
                    MinMaxBox3D_GUIDParent, rot_GUIDParent =  Warped_Slab_Basics.get_ws_minmaxbox_3d(self, group_model_uuid, placement_mat_ws)
                    #print("MinMaxBox3D_GUIDParent",MinMaxBox3D_GUIDParent,rot_GUIDParent)

                    #seach UUID warped slabs
                    for para_ws_indx in parameter_ws:
                        if para_ws_indx.__contains__("UUID") == True:
                            name_ws, var_ws1 = para_ws_indx.split ("=")
                           # print("var_ws1",var_ws1)
                            # 2) schleife über alles UWS --> vorh.
                            #search in unwarped slabs
                            for element_uws in AllplanBaseElements.ElementsSelectService.SelectAllElements(self.coord_input.GetInputViewDocument()):
                                if element_uws == AllplanElementAdapter.PythonPart_TypeUUID:
                                    success, _ , parameter_uws = AllplanBaseElements.PythonPartService.GetParameter(element_uws)
                                    success, placement_mat_uws = AllplanBaseElements.PythonPartService.GetPlacementMatrix(element_uws)

                                    parameter_uws[:] = [line.replace('\n', '') for line in parameter_uws]
                                    #print("parameter_uws",parameter_uws)
                                    # GUIDParent bereitstellen
                                    if ParameterListUtil.get_value(parameter_uws,"ElementID") == "8001": # PP slab?
                                        for para_uws_indx in parameter_uws:
                                            if para_uws_indx.__contains__("GUIDParent") == True:
                                                name_uws, var_uws1_parent = para_uws_indx.split ("=")
                                        #seach UUID in unwarped slabs  
                                        for para_uws_indx in parameter_uws:
                                            if para_uws_indx.__contains__("UUID") == True:
                                                name_uws, var_uws1 = para_uws_indx.split ("=")
                                                #print("var_uws1",var_uws1)
                                                # 3) compare: ist UUID(ws) == UUID(UWS) --> vorh.
                                                if var_ws1 == var_uws1: #Compare-UUID identisch ?
                                                    #print("group_model_uuid,var_uws1_parent",group_model_uuid,var_uws1_parent)
                                                    # 4) GUIDParent(UWS) != group_model_uuid(ws) --> wenn ws+uws kopiert wird !!!!
                                                    if group_model_uuid != var_uws1_parent: #GUIDParent nicht identisch mit aktueller group_model_uuid?
                                                       #print("1var_ws1,group_model_uuid,var_uws1_parent",var_ws1,group_model_uuid,var_uws1_parent)
                                                        
                                                        # prepare gravity-point uws
                                                        pnt2rotate = AllplanGeo.Point3D(float(ParameterListUtil.get_value(parameter_uws,"Gravity_Point_X")), 0.,float(ParameterListUtil.get_value(parameter_uws,"Gravity_Point_Z")))
                                                        gravity_point_3D_uws_global = AllplanGeo.Transform(pnt2rotate, placement_mat_uws)  #global
                                                       #print("gravity_point_3D_uws_global",gravity_point_3D_uws_global)

                                                        #is gravity-point(uws) in placement(ws)?
                                                        found_equal_placement = Transform_Basics.element_inside_Point3D_in_MinMaxBox(gravity_point_3D_uws_global, MinMaxBox3D_GUIDParent,rot_GUIDParent)
                                                        #print("found_equal_placement",found_equal_placement)

                                                        # 6) compare: ja --> in uws neue GUIDParent eintragen <-- group_model_uuid(ws)
                                                        if found_equal_placement == True:
                                                            ParameterListUtil.set_value(parameter_uws, "GUIDParent", group_model_uuid)   
                                                            AllplanBaseElements.PythonPartService.SetParameter(element_uws,"GUIDParent",parameter_uws)
                                                    """
                                                    else:# kann nur sein, wenn uws ohne ws kopiert wird --> sitmmt nicht!!!! z.Bsp 2 getrennte kopierte Verlegungen --> läuft auch hier rein
                                                        print("hier")
                                                        # prepare gravity-point uws
                                                        pnt2rotate = AllplanGeo.Point3D(float(ParameterListUtil.get_value(parameter_uws,"Gravity_Point_X")), 0.,float(ParameterListUtil.get_value(parameter_uws,"Gravity_Point_Z")))
                                                        gravity_point_3D_uws_global = AllplanGeo.Transform(pnt2rotate, placement_mat_uws)  #global
                                                        #is gravity-point(uws) in placement(ws)?
                                                        found_equal_placement = Transform_Basics.element_inside_Point3D_in_MinMaxBox(gravity_point_3D_uws_global, MinMaxBox3D_GUIDParent,rot_GUIDParent)
                                                        print("found_equal_placement",found_equal_placement)
                                                        # 6) compare: nein --> uws löschen
                                                        if found_equal_placement == False:
                                                            #------------------ assign the info parameter
                                                            local_str_table, global_str_table = self.build_ele_list[0].get_string_tables()
                                                            text_id_list1 = [4104]

                                                            headline = Select_Basics.get_choice_by_value(4104, local_str_table, global_str_table, text_id_list1) + "\n" 

                                                            if check != 0:# test, no change

                                                                #highlighting
                                                                ele_list = AllplanElementAdapter.BaseElementAdapterList()
                                                                ele_list.append(element_uws)

                                                                #----------------- highlight the elements
                                                                AllplanIFW.HighlightService.HighlightElements(ele_list)

                                                                ret_answer = AllplanUtil.ShowMessageBox(headline, AllplanUtil.MB_OK)

                                                                #----------------- dehighlight the elements
                                                                AllplanIFW.HighlightService.CancelAllHighlightedElements(self.coord_input.GetInputViewDocumentID())

                                                            else:   # change

                                                                #highlighting
                                                                ele_list = AllplanElementAdapter.BaseElementAdapterList()

                                                                unwarped_slabs_to_delete = AllplanElementAdapter.BaseElementAdapterList()

                                                                unwarped_slabs_to_delete.append(element_uws)
                                                                ele_list.append(element_uws)

                                                                #----------------- highlight the elements
                                                                AllplanIFW.HighlightService.HighlightElements(ele_list)

                                                                #------------------ assign the info parameter
                                                                local_str_table, global_str_table = self.build_ele_list[0].get_string_tables()
                                                                text_id_list1 = [4104]
                                                                text_id_list2 = [4105]
                                                                headline = Select_Basics.get_choice_by_value(4104, local_str_table, global_str_table, text_id_list1) + "\n" + Select_Basics.get_choice_by_value(4105, local_str_table, global_str_table, text_id_list2) + "\n" 

                                                                ret_answer = AllplanUtil.ShowMessageBox(headline, AllplanUtil.MB_YESNO)

                                                                if ret_answer == 6: # 6-yes / 7-no

                                                                    AllplanBaseElements.DeleteElements(self.coord_input.GetInputViewDocument(),
                                                                                                        unwarped_slabs_to_delete)

                                                            #----------------- dehighlight the elements
                                                            AllplanIFW.HighlightService.CancelAllHighlightedElements(self.coord_input.GetInputViewDocumentID())
                                                                
                                                    """

#----Datenorganisation / Undo
        if check == 0:# change
            self.undo_step = AllplanIFW.UndoRedoService(self.coord_input.GetInputViewDocument(), True)

            AllplanPrecast.LockPrecastUpdate()
            unwarped_slabs_to_update = AllplanElementAdapter.BaseElementAdapterList()



#----Attributvergleich in den Elementen und notwendige Modifikation     
        # 1) Schleife über alle WS --> vorh.           
        #search in warped slabs
        for element_ws in AllplanBaseElements.ElementsSelectService.SelectAllElements(self.coord_input.GetInputViewDocument()):
            if element_ws == AllplanElementAdapter.SubPythonPart_TypeUUID: 
                success, _ , parameter_ws = AllplanBaseElements.PythonPartService.GetParameter(element_ws)
                if self.cpl3: print("parameter_ws",parameter_ws)
                success, placement_mat_ws = AllplanBaseElements.PythonPartService.GetPlacementMatrix(element_ws)
                if self.cpl3: print("placement_mat_ws",placement_mat_ws)
                parameter_ws[:] = [line.replace('\n', '') for line in parameter_ws]

                #select the group data UUID
                pyp_group_ele = AllplanElementAdapter.BaseElementAdapterParentElementService.GetParentElement(element_ws)
                group_model_uuid = str(pyp_group_ele.GetModelElementUUID()) #placement-UUID
                if self.cpl3: print("group_model_uuid",group_model_uuid)
                #select wash-parameter per placement
                _ , _ , parameters_parent = AllplanBaseElements.PythonPartService.GetParameter(pyp_group_ele)
                para_list_sync_ws_wash  = Select_Basics.get_warepd_slabs_sync_attr_parent_ws(parameters_parent)


                #seach UUID warped slabs
                for para_ws_indx in parameter_ws:
                    if para_ws_indx.__contains__("UUID") == True:
                        name_ws, var_ws1 = para_ws_indx.split ("=")
   #                     print("var_ws1",var_ws1)
                        # 2) schleife über alles UWS --> vorh.
                        #search in unwarped slabs
                        for element_uws in AllplanBaseElements.ElementsSelectService.SelectAllElements(self.coord_input.GetInputViewDocument()):
                            if element_uws == AllplanElementAdapter.PythonPart_TypeUUID:
                                success, _ , parameter_uws = AllplanBaseElements.PythonPartService.GetParameter(element_uws)
                                success, placement_mat_uws = AllplanBaseElements.PythonPartService.GetPlacementMatrix(element_uws)
                                if self.cpl4: print("parameter_uws",parameter_uws)
                                if self.cpl4: print("placement_mat_uws",placement_mat_uws)

                                parameter_uws[:] = [line.replace('\n', '') for line in parameter_uws]

                                # GUIDParent bereitstellen
                                if ParameterListUtil.get_value(parameter_uws,"ElementID") == "8001": # PP slab?
                                    for para_uws_indx in parameter_uws:
                                        if para_uws_indx.__contains__("GUIDParent") == True:
                                            name_uws, var_uws1_parent = para_uws_indx.split ("=")

                                    #seach UUID in unwarped slabs  
                                    for para_uws_indx in parameter_uws:
                                        if para_uws_indx.__contains__("UUID") == True:
                                            name_uws, var_uws1 = para_uws_indx.split ("=")
                                            if self.cpl5: print("var_uws1,var_uws1_parent",var_uws1, var_uws1_parent)
                                            #compare UUID's
                                            if var_ws1 == var_uws1 and group_model_uuid == var_uws1_parent:
                                            # 3) compare: ist UUID(ws) == UUID(UWS) --> vorh.
                                      ##      if var_ws1 == var_uws1: #Compare-UUID identisch ?

                                                para_list_sync_ws  = Select_Basics.get_warepd_slabs_sync_attr_ws(parameter_ws)
                                                #add wash_parameter_list
                                                para_list_sync_ws.extend(para_list_sync_ws_wash)

                                                para_list_sync_uws = Select_Basics.get_warepd_slabs_sync_attr_uws(parameter_uws)

                                                if check == 0:# change
                                                    #compare two attribute lists
                                                    create_new_unwarped_slab = Warped_Slab_Basics.compare_attr_list_warped_slabs(para_list_sync_ws, para_list_sync_uws)
                                                    #compare the translation
                                                    create_new_unwarped_slab_trans = Warped_Slab_Basics.compare_matrix_4x4_trans_new(placement_mat_ws, placement_mat_uws, 2 )

                                                else: # test
                                                    #compare two attribute lists
                                                    create_new_unwarped_slab, change_list = Warped_Slab_Basics.compare_attr_list_warped_slabs_check(para_list_sync_ws, para_list_sync_uws)
                                                    #compare the translation
                                                    create_new_unwarped_slab_trans, change_list = Warped_Slab_Basics.compare_matrix_4x4_trans_check_new(placement_mat_ws, placement_mat_uws, change_list,2)

                                                    if len(change_list) > 1:
                                                        for _ in  change_list:
                                                            print(_)

                                                #create new unwarpd slab
                                                if create_new_unwarped_slab == False and create_new_unwarped_slab_trans == True: break

                                                if check == 0:# change
                                                    # werte zuodnen
                                                    elements = self.modify_unwarped_slab(parameter_ws, placement_mat_ws, parameter_uws, element_uws)

                                                    if elements is not None:
                                                        for element in elements:
                                                            unwarped_slabs_to_update.append(element)


#----Ermittlung WS             
        #list with all existing warped slabs
        #------ test: exist WS?
        UUID_list_ws = Warped_Slab_Basics.check_ws_exist(self)

#----Ermittlung UWS
        #------ test: exist UWS?
        UUID_list_uws = Warped_Slab_Basics.check_uws_exist(self)

        if self.cpl2: print("UUID_list_ws",UUID_list_ws)
        if self.cpl2: print("UUID_list_uws",UUID_list_uws)


#----WS < UWS
#        print("WS < UWS")
        # more unwarped slabs as warped slabs? --> es falles WS weg, da Profil der WS grösser
        #compare 2 lists
        not_found_in_list1 = Warped_Slab_Basics.compare_2_list(UUID_list_uws, UUID_list_ws)# alles, was in rechter liste mehr ist und links fehlt, wird zurückgegeben
        #print("not_found_in_list1",not_found_in_list1)

        if len(not_found_in_list1) > 0:
            #------------------ assign the info parameter
            local_str_table, global_str_table = self.build_ele_list[0].get_string_tables()
            text_id_list1 = [4104]

            headline = Select_Basics.get_choice_by_value(4104, local_str_table, global_str_table, text_id_list1) + "\n" 

            if check != 0:# test, no change

                #highlighting
                ele_list = AllplanElementAdapter.BaseElementAdapterList()

                for element_uws in AllplanBaseElements.ElementsSelectService.SelectAllElements(self.coord_input.GetInputViewDocument()):
                    if element_uws == AllplanElementAdapter.PythonPart_TypeUUID:
                        success, _ , parameter_uws = AllplanBaseElements.PythonPartService.GetParameter(element_uws)

                        if ParameterListUtil.get_value(parameter_uws,"ElementID") == "8001": # PP slab?

                            uws_uuid = ParameterListUtil.get_value(parameter_uws,"UUID")

                            for indx in range(0,len(not_found_in_list1)):
                                if not_found_in_list1[indx].__contains__(uws_uuid):
                                    ele_list.append(element_uws)

                #----------------- highlight the elements
                AllplanIFW.HighlightService.HighlightElements(ele_list)

                ret_answer = AllplanUtil.ShowMessageBox(headline, AllplanUtil.MB_OK)

                #----------------- dehighlight the elements
                AllplanIFW.HighlightService.CancelAllHighlightedElements(self.coord_input.GetInputViewDocumentID())

            else:   # change

                #highlighting
                ele_list = AllplanElementAdapter.BaseElementAdapterList()

                unwarped_slabs_to_delete = AllplanElementAdapter.BaseElementAdapterList()

                for element_uws in AllplanBaseElements.ElementsSelectService.SelectAllElements(self.coord_input.GetInputViewDocument()):

                    if element_uws == AllplanElementAdapter.PythonPart_TypeUUID:
                        success, _ , parameter_uws = AllplanBaseElements.PythonPartService.GetParameter(element_uws)

                        if ParameterListUtil.get_value(parameter_uws,"ElementID") == "8001": # PP slab?

                            uws_uuid = ParameterListUtil.get_value(parameter_uws,"UUID")

                            for indx in range(0,len(not_found_in_list1)):
                                if not_found_in_list1[indx].__contains__(uws_uuid):

                                    unwarped_slabs_to_delete.append(element_uws)
                                    ele_list.append(element_uws)

               #----------------- highlight the elements
                AllplanIFW.HighlightService.HighlightElements(ele_list)

                #------------------ assign the info parameter
                local_str_table, global_str_table = self.build_ele_list[0].get_string_tables()
                text_id_list1 = [4104]
                text_id_list2 = [4105]
                headline = Select_Basics.get_choice_by_value(4104, local_str_table, global_str_table, text_id_list1) + "\n" + Select_Basics.get_choice_by_value(4105, local_str_table, global_str_table, text_id_list2) + "\n" 

                ret_answer = AllplanUtil.ShowMessageBox(headline, AllplanUtil.MB_YESNO)

                if ret_answer == 6: # 6-yes / 7-no

                    AllplanBaseElements.DeleteElements(self.coord_input.GetInputViewDocument(),
                                                        unwarped_slabs_to_delete)

            #----------------- dehighlight the elements
            AllplanIFW.HighlightService.CancelAllHighlightedElements(self.coord_input.GetInputViewDocumentID())

        
#----WS > UWS
        # more warped slabs as unwarped slabs --> es kommen WS hinzu, da Profil kleiner wird
        #compare 2 lists
#        print("WS > UWS")
        not_found_in_list2 = Warped_Slab_Basics.compare_2_list(UUID_list_ws, UUID_list_uws) # alles, was in linker liste fehlt, wird zurückgegeben

#        print("not_found_in_list2",not_found_in_list2)
        if len(not_found_in_list2) > 0:

            #------------------ assign the info parameter
            local_str_table, global_str_table = self.build_ele_list[0].get_string_tables()
            text_id_list1 = [4106]
            text_id_list2 = [4107]
            headline = Select_Basics.get_choice_by_value(4106, local_str_table, global_str_table, text_id_list1) + "\n" + Select_Basics.get_choice_by_value(4107, local_str_table, global_str_table, text_id_list2) + "\n" 

            #highlighting
            ele_list = AllplanElementAdapter.BaseElementAdapterList()

            for element_ws in AllplanBaseElements.ElementsSelectService.SelectAllElements(self.coord_input.GetInputViewDocument()):
                if element_ws == AllplanElementAdapter.SubPythonPart_TypeUUID:
                    success, _ , parameter_ws = AllplanBaseElements.PythonPartService.GetParameter(element_ws)

                    #select the group data UUID
                    pyp_group_ele = AllplanElementAdapter.BaseElementAdapterParentElementService.GetParentElement(element_ws)
                    group_model_uuid = str(pyp_group_ele.GetModelElementUUID()) #placement-UUID

                    ws_uuid = [ParameterListUtil.get_value(parameter_ws,"UUID"), group_model_uuid]
                    ret = ws_uuid in not_found_in_list2
                    if ret:
                        ele_list.append(element_ws)

           ########################
#            print("ele_list",ele_list)
           #es werden alle elemente aktiviert obwohl weniger in ele_list stehen
           ########################
            #----------------- highlight the elements
            AllplanIFW.HighlightService.HighlightElements(ele_list)

            ret_answer = AllplanUtil.ShowMessageBox(headline, AllplanUtil.MB_OK)

            #----------------- dehighlight the elements
            AllplanIFW.HighlightService.CancelAllHighlightedElements(self.coord_input.GetInputViewDocumentID())


#----Datenorganisation / Undo
        if check == 0:# change
            self.undo_step.CollectElementsForMultipleTransactions()
            self.undo_step.ActivateCollectedElementsForFinishUpdate()

            AllplanPrecast.UnlockPrecastUpdate()
            AllplanPrecast.TriggerPrecastUpdate(unwarped_slabs_to_update)
            
            self.undo_step.CreateUndoStep()

        return


    def modify_unwarped_slab(self, parameter_ws, placement_mat_ws, parameter_uws, name_uws):

        """ 
        Modify one existing unwarped slab with new parameter from warped slab

        Args:
            parameter_ws:           parameter warped slab - gemetry
            placement_mat_ws:       placement matrix warped slab
            parameter_uws:          parameter unwarped slab - all
            name_uws:               UUID warped-unwarped slab

        """

        self.build_ele_service = BuildingElementService()

        result, self.build_ele_script, self.build_ele_list, self.control_props_list,    \
            self.build_ele_composite, part_name, self.file_name = \
            self.build_ele_service.read_data_from_pyp(self.pyp_path + "\\DoubleTee_Beam_Mod.pyp", self.str_table_service.str_table, False, 
                                                      self.str_table_service.material_str_table, self.pyp_path + "\\DoubleTee_Beam_Mod.pypsub")

        # hier parameter dem eigenen PP zuordnen
        for i_ele in range(0,len(self.build_ele_list)):

            if self.build_ele_list[i_ele].element_id == "StyleMod___":
                BuildingElementConverter.read_from_list(self.build_ele_list[i_ele], parameter_uws)

            if self.build_ele_list[i_ele].element_id == "StyleDesign___":
                BuildingElementConverter.read_from_list(self.build_ele_list[i_ele], parameter_uws)

            if self.build_ele_list[i_ele].element_id == "DoubleTeeBeam1___":
                BuildingElementConverter.read_from_list(self.build_ele_list[i_ele], parameter_uws)
                BuildingElementConverter.read_from_list(self.build_ele_list[i_ele], parameter_ws)
                #Brep3D/Polyhedron?
                if self.build_ele_list[i_ele].FlangeTopFillet.value == 0.0 and \
                    self.build_ele_list[i_ele].FlangeBaseFillet.value == 0.0 and \
                    self.build_ele_list[i_ele].StemTopFillet.value == 0.0 and \
                    self.build_ele_list[i_ele].StemBaseFillet.value == 0.0:
                    self.switch_brep3d_polyhedron = 0 # polyhedron

                else:
                    self.switch_brep3d_polyhedron = 1 # brep3d

            if self.build_ele_list[i_ele].element_id == "DoubleTeeBeamMatShape1___":
                BuildingElementConverter.read_from_list(self.build_ele_list[i_ele], parameter_uws)

            if self.build_ele_list[i_ele].element_id == "DoubleTeeBeamMat1___":
                BuildingElementConverter.read_from_list(self.build_ele_list[i_ele], parameter_uws)
            
        #create element
        self.create(self.build_ele_list, self.palette_service.build_ele_composite)

        #create on drawing file
        if self.modeltype1 > -1:    #durchlauf,sonst abbruch am anfang

            #create the correct modeltype
            Select_Basics.create_modeling(self)

            modify_UUID_list = [name_uws]

            #draw the temporary placed element permanent in the drawing file
            elements = AllplanBaseElements.CreateElements(self.coord_input.GetInputViewDocument(),
                                                          placement_mat_ws,
                                                          self.m_model_ele_list, modify_UUID_list, None, createUndoStep = False)
                                                
            self.undo_step.CollectElementsForMultipleTransactions()

            return elements

        return None
                    
   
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

        #move the element to the correct position
        self.ref_pnt_y = (self.overall_width - self.left_flange_width - self.right_flange_width) / 2. + self.left_flange_width

        #Transformation
        if Select_Basics.transform_model(self) == False:
            return (self.m_model_ele_list, self.m_handle_list)
                                                    
        return (self.m_model_ele_list, self.m_handle_list)

 




                   