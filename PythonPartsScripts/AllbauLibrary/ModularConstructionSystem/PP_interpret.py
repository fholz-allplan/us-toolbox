"""
Script for PP_interpreter.py
"""
from  .PP_Interpret_Basics import Select_Basics
from  .PP_Interpret_Basics import Transform_Basics
from  .PP_Interpret_Basics import interpret

from SectionFill import SectionFillType,SectionFill


print('Load PP_interpret.py')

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
    
  
def create_preview(build_ele_list, build_ele_composite, doc):

    """
    Creation of the preview

    Args:
        build_ele_list:         the building elements
        build_ele_composite:    the building element composite
        doc:                    input document
    """

    if len(build_ele_list) == 1:
        return None
    
    element = interpret(doc)

    _ , _ , _ ,_ , element = element.create(build_ele_list, build_ele_composite, None, None, None, None)

    return element
    
def expand_create_element(build_ele_list, build_ele_composite, expand_util, world_pnt2d, view_proj, doc, last_expanded ):

    """
    Creation of Volume

    Args:
        build_ele_list:  the building elements
        doc:             input document
    """
    element = interpret(doc)

    return element.create(build_ele_list, build_ele_composite, expand_util, world_pnt2d, view_proj, last_expanded)

  
def create_element(build_ele_list, build_ele_composite, doc):

    """
    Creation of Volume

    Args:
        build_ele_list:  the building elements
        doc:             input document
    """
    
    element = interpret(doc)

    _ , _ , _ , _ , element = element.create(build_ele_list, build_ele_composite, None, None, None, None)

    return element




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

    if handle_prop.handle_id == "Stair_Run_Length_Handle":
        dist_pnt = input_pnt - handle_prop.ref_point

        if build_ele_list[handle_prop.build_ele_index_list[0]].StepWidth.value < 100:
           build_ele_list[handle_prop.build_ele_index_list[0]].StepWidth.value = 150.

        else:
            real_len = Transform_Basics.real_len_pnt(dist_pnt, 1, 1, 0)
            build_ele_list[handle_prop.build_ele_index_list[0]].StepWidth.value  = real_len / (build_ele_list[handle_prop.build_ele_index_list[0]].StepCount.value - 1)
            build_ele_list[handle_prop.build_ele_index_list[0]].StepHeight.value =( dist_pnt.Z - build_ele_list[handle_prop.build_ele_index_list[0]].StepHeight_L.value - build_ele_list[handle_prop.build_ele_index_list[0]].StepHeight_F.value ) / (build_ele_list[handle_prop.build_ele_index_list[0]].StepCount.value - 2 )

            hlp_value = (build_ele_list[handle_prop.build_ele_index_list[0]].StepCount.value - 1 ) * build_ele_list[handle_prop.build_ele_index_list[0]].StepWidth.value
            build_ele_list[handle_prop.build_ele_index_list[0]].Flightstair_Length_Step_Run.value = hlp_value
            build_ele_list[handle_prop.build_ele_index_list[0]].Flightstair_Length.value          = hlp_value + build_ele_list[handle_prop.build_ele_index_list[0]].LandingLeftLength.value + build_ele_list[handle_prop.build_ele_index_list[0]].LandingRightLength.value

            hlp_value = (build_ele_list[handle_prop.build_ele_index_list[0]].StepCount.value -2 ) * build_ele_list[handle_prop.build_ele_index_list[0]].StepHeight.value 
            build_ele_list[handle_prop.build_ele_index_list[0]].Flightstair_Height_Step_Run.value = hlp_value + build_ele_list[handle_prop.build_ele_index_list[0]].StepHeight_F.value + build_ele_list[handle_prop.build_ele_index_list[0]].StepHeight_L.value
 
    elif handle_prop.handle_id == "Stairs_Flight_Handle":
        dist_pnt = input_pnt - handle_prop.ref_point
        real_len = Transform_Basics.real_len_pnt(dist_pnt, 1, 1, 0)

        build_ele_list[handle_prop.build_ele_index_list[0]].LandingLeftLength.value  =   real_len
        build_ele_list[handle_prop.build_ele_index_list[0]].LandingRightLength.value =  (build_ele_list[handle_prop.build_ele_index_list[0]].Flightstair_Length.value) - (build_ele_list[handle_prop.build_ele_index_list[0]].Flightstair_Length_Step_Run.value) - real_len


    elif handle_prop.handle_id == "Stair_LandingRightLength_Handle":
        dist_pnt = input_pnt - handle_prop.ref_point
        real_len = Transform_Basics.real_len_pnt(dist_pnt, 1, 1, 0)

        build_ele_list[handle_prop.build_ele_index_list[0]].LandingRightLength.value  = real_len
        hlp_value = (build_ele_list[handle_prop.build_ele_index_list[0]].StepCount.value - 1 ) * build_ele_list[handle_prop.build_ele_index_list[0]].StepWidth.value  
        build_ele_list[handle_prop.build_ele_index_list[0]].Flightstair_Length.value = hlp_value + build_ele_list[handle_prop.build_ele_index_list[0]].LandingLeftLength.value + real_len

    elif handle_prop.handle_id == "Stair_LandingLeftLength_Handle":
        dist_pnt = input_pnt - handle_prop.ref_point
        real_len = Transform_Basics.real_len_pnt(dist_pnt, 1, 1, 0)

        build_ele_list[handle_prop.build_ele_index_list[0]].LandingLeftLength.value  = real_len 
        hlp_value = (build_ele_list[handle_prop.build_ele_index_list[0]].StepCount.value - 1 ) * build_ele_list[handle_prop.build_ele_index_list[0]].StepWidth.value  
        build_ele_list[handle_prop.build_ele_index_list[0]].Flightstair_Length.value = hlp_value + build_ele_list[handle_prop.build_ele_index_list[0]].LandingRightLength.value + real_len

    else:
        build_ele_list[handle_prop.build_ele_index_list[0]].change_property(handle_prop, input_pnt)


    build_ele_composite.connect_building_element_values(build_ele_list)

    return create_element(build_ele_list, build_ele_composite, doc)




def modify_element_property(build_ele_list, build_ele_composite, name, value, idx):
    """
    Modify property of element

    Args:
        build_ele:  the building element.
        name:       the name of the property.
        value:      new value for property.

    Returns:
        True/False if palette refresh is necessary
    """
    # 
 #   print("modify_element_property", name, value, idx)


    #only by Column_Geo_Headtype
    if name == "Column_head_type":

        text_id_list = [1001,1002,1003,1004]

        local_str_table, global_str_table = build_ele_list[idx].get_string_tables()
        columnheadtype = Select_Basics.get_choice_by_string(value, local_str_table, global_str_table, text_id_list)

        if columnheadtype == 1001: # fassade      
            build_ele_list[idx].Ret_Type.value = 1
            return True
        
        if columnheadtype == 1002:  # binder
            build_ele_list[idx].Ret_Type.value = 2 
            return True

        if columnheadtype == 1003:  # niche
            build_ele_list[idx].Ret_Type.value = 3            
            return True
            
        if columnheadtype == 1004:       
            build_ele_list[idx].Ret_Type.value = 4
            return True

  
    #only by Column_Corbe_Type
    if name == "CorbelType":

        text_id_list = [1026,1027,1028,1029]

        local_str_table, global_str_table = build_ele_list[idx].get_string_tables()
        corbeltype = Select_Basics.get_choice_by_string(value, local_str_table, global_str_table, text_id_list)

        if corbeltype == 1026: # eineitig  
            build_ele_list[idx].Corb_Type.value = 1
            return True
        
        if corbeltype == 1027:  # zweiseitig
            build_ele_list[idx].Corb_Type.value = 2 
            return True

        if corbeltype == 1028:  # dreiseitig
            build_ele_list[idx].Corb_Type.value = 3            
            return True
            
        if corbeltype == 1029:  # umlaufend           
            build_ele_list[idx].Corb_Type.value = 4
            return True   
        
    #only by LandingWidth
    if name == "LandingWidth":
        build_ele_list[idx].LandingWidthIn.value       = build_ele_list[idx].LandingWidth.value
        build_ele_list[idx].LandingWidthOut.value      = build_ele_list[idx].LandingWidth.value
        build_ele_list[idx].LandingWidthEye.value      = build_ele_list[idx].LandingWidth.value        
        return True

    #only by FlightStairs
    if name == "StepWidth" or name == "StepCount":
        hlp_value = (build_ele_list[idx].StepCount.value -1 ) *  build_ele_list[idx].StepWidth.value 
        build_ele_list[idx].Flightstair_Length_Step_Run.value   = hlp_value
        build_ele_list[idx].Flightstair_Length.value            = hlp_value + build_ele_list[idx].LandingLeftLength.value + build_ele_list[idx].LandingRightLength.value

        hlp_value = (build_ele_list[idx].StepCount.value -2 ) *  build_ele_list[idx].StepHeight.value 
        build_ele_list[idx].Flightstair_Height_Step_Run.value   = hlp_value + build_ele_list[idx].StepHeight_F.value + build_ele_list[idx].StepHeight_L.value
        return True

    if name == "StepHeight_F" or name == "StepHeight" or name == "StepHeight_L":
        hlp_value = (build_ele_list[idx].StepCount.value -2 ) *  build_ele_list[idx].StepHeight.value 
        build_ele_list[idx].Flightstair_Height_Step_Run.value   = hlp_value + build_ele_list[idx].StepHeight_F.value + build_ele_list[idx].StepHeight_L.value
        return True

    #only by FlightStairs
    if name == "LandingRightLength":
        hlp_value = (build_ele_list[idx].StepCount.value -1 ) *  build_ele_list[idx].StepWidth.value 
        build_ele_list[idx].Flightstair_Length.value            = hlp_value + build_ele_list[idx].LandingLeftLength.value + build_ele_list[idx].LandingRightLength.value
        return True  

    #only by FlightStairs
    if name == "LandingLeftLength":
        hlp_value = (build_ele_list[idx].StepCount.value -1 ) *  build_ele_list[idx].StepWidth.value 
        build_ele_list[idx].Flightstair_Length.value            = hlp_value + build_ele_list[idx].LandingLeftLength.value + build_ele_list[idx].LandingRightLength.value
        return True    


    #only by FlightStairs-RefPointPlanPosition
    if name == "RefPointPlanPosition":

        text_id_list = [8056,8057,8058,8059,8060]

        local_str_table, global_str_table = build_ele_list[idx].get_string_tables()
        refpoint = Select_Basics.get_choice_by_string(value, local_str_table, global_str_table, text_id_list)

        if refpoint == 8056: # Podest-links-A     
            build_ele_list[idx].Bench_Offset_RefPkt_X.value = 0
            build_ele_list[idx].Bench_Offset_RefPkt_Y.value = 0
            build_ele_list[idx].Bench_Offset_RefPkt_Z.value = 0

            return True
        
        if refpoint == 8057: # Podest-links-E
            build_ele_list[idx].Bench_Offset_RefPkt_X.value = build_ele_list[idx].LandingLeftLength.value
            build_ele_list[idx].Bench_Offset_RefPkt_Y.value = 0
            build_ele_list[idx].Bench_Offset_RefPkt_Z.value = 0
            build_ele_list[idx].RefPoint7Enable.value = False 
            build_ele_list[idx].RefPoint9Enable.value = False 
            return True

        if refpoint == 8058: # 1.Stufe
            build_ele_list[idx].Bench_Offset_RefPkt_X.value =  build_ele_list[idx].LandingLeftLength.value
            build_ele_list[idx].Bench_Offset_RefPkt_Y.value = 0
            build_ele_list[idx].Bench_Offset_RefPkt_Z.value =  build_ele_list[idx].StepHeight_F.value
            build_ele_list[idx].RefPoint7Enable.value = False 
            build_ele_list[idx].RefPoint9Enable.value = False           
            return True
            
        if refpoint == 8059: # n.-Stufe    
            build_ele_list[idx].Bench_Offset_RefPkt_X.value =  build_ele_list[idx].Flightstair_Length.value - build_ele_list[idx].LandingRightLength.value
            build_ele_list[idx].Bench_Offset_RefPkt_Y.value = 0
            build_ele_list[idx].Bench_Offset_RefPkt_Z.value =  build_ele_list[idx].Flightstair_Height_Step_Run.value
            build_ele_list[idx].RefPoint7Enable.value = False 
            build_ele_list[idx].RefPoint9Enable.value = False 
            return True

        if refpoint == 8060: # Podest-rechts-Ende  
            build_ele_list[idx].Bench_Offset_RefPkt_X.value =  build_ele_list[idx].Flightstair_Length.value
            build_ele_list[idx].Bench_Offset_RefPkt_Y.value = 0
            build_ele_list[idx].Bench_Offset_RefPkt_Z.value =  build_ele_list[idx].Flightstair_Height_Step_Run.value
            build_ele_list[idx].RefPoint7Enable.value = True 
            build_ele_list[idx].RefPoint9Enable.value = True 
            return True

    if build_ele_list[3].ElementID.value == 4001 and idx == 5:
        if name == "DiamterGlob":
            build_ele_list[idx].Diameter1.value = value
            build_ele_list[idx].Diameter2.value = value
            build_ele_list[idx].Diameter3.value = value
            build_ele_list[idx].Diameter4.value = value
            build_ele_list[idx].Diameter5.value = value
            build_ele_list[idx].Diameter6.value = value
            build_ele_list[idx].Diameter7.value = value
            build_ele_list[idx].Diameter8.value = value
            build_ele_list[idx].Diameter9.value = value
            build_ele_list[idx].Diameter10.value = value
            build_ele_list[idx].Diameter11.value = value
            build_ele_list[idx].Diameter12.value = value
            build_ele_list[idx].Diameter13.value = value
            build_ele_list[idx].Diameter14.value = value
            build_ele_list[idx].Diameter15.value = value
            build_ele_list[idx].Diameter16.value = value
            build_ele_list[idx].Diameter17.value = value
            build_ele_list[idx].Diameter18.value = value
            build_ele_list[idx].Diameter19.value = value
            build_ele_list[idx].Diameter20.value = value
            build_ele_list[idx].Diameter21.value = value
            build_ele_list[idx].Diameter22.value = value
            build_ele_list[idx].Diameter23.value = value
            build_ele_list[idx].DiameterTopMaxV4.value = value
            build_ele_list[idx].DiameterTopMaxV5.value = value
            build_ele_list[idx].DiameterTopMaxV6.value = value
            build_ele_list[idx].DiameterBotMaxV1.value = value
            build_ele_list[idx].DiameterBotMaxV2.value = value
            build_ele_list[idx].DiameterBotMaxV3.value = value
            return True

        if name == "DistanceGlob":
            build_ele_list[idx].Distance1.value = value
            build_ele_list[idx].Distance2.value = value
            build_ele_list[idx].Distance3.value = value
            build_ele_list[idx].Distance4.value = value
            build_ele_list[idx].Distance5.value = value
            build_ele_list[idx].Distance6.value = value
            build_ele_list[idx].Distance7.value = value
            build_ele_list[idx].Distance8.value = value
            build_ele_list[idx].Distance9.value = value
            build_ele_list[idx].Distance10.value = value
            build_ele_list[idx].Distance11.value = value
            build_ele_list[idx].Distance12.value = value
            build_ele_list[idx].Distance13.value = value
            build_ele_list[idx].Distance14.value = value
            build_ele_list[idx].Distance15.value = value
            build_ele_list[idx].Distance16.value = value
            build_ele_list[idx].Distance17.value = value
            build_ele_list[idx].Distance18.value = value
            build_ele_list[idx].Distance19.value = value
            build_ele_list[idx].Distance20.value = value
            build_ele_list[idx].Distance21.value = value
            build_ele_list[idx].Distance22.value = value
            build_ele_list[idx].Distance23.value = value
            return True 


    if name == "SectionFilling":
    
        text_id_list = [9030,9031,9032,9033]

        local_str_table, global_str_table = build_ele_list[idx].get_string_tables()
        sectionfilltype = Select_Basics.get_choice_by_string(value, local_str_table, global_str_table, text_id_list)

        if sectionfilltype == 9030: # filling      
            build_ele_list[idx].Ret_Fill.value = 1
            return True
        
        if sectionfilltype == 9031:  # hatch
            build_ele_list[idx].Ret_Fill.value = 2 
            return True

        if sectionfilltype == 9032:  # pattern
            build_ele_list[idx].Ret_Fill.value = 3            
            return True
            
        if sectionfilltype == 9033:  # face style       
            build_ele_list[idx].Ret_Fill.value = 4
            return True
                       
    return False