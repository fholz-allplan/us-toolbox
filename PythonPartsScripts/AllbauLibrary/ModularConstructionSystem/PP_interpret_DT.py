"""
Script for PP_interpreter.py
"""
from  .PP_Interpret_Basics import Select_Basics
from  .PP_Interpret_Basics import Transform_Basics
from  .PP_Interpret_Basics import Interpret_DT

from SectionFill import SectionFillType,SectionFill

import importlib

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
    
    element = Interpret_DT(doc)

    _ , _ , _ ,_ , element = element.create(build_ele_list, build_ele_composite, None, None, None, None)

    return element
    
def expand_create_element(build_ele_list, build_ele_composite, expand_util, world_pnt2d, view_proj, doc, last_expanded ):

    """
    Creation of Volume

    Args:
        build_ele_list:  the building elements
        doc:             input document
    """
    element = Interpret_DT(doc)

    return element.create(build_ele_list, build_ele_composite, expand_util, world_pnt2d, view_proj, last_expanded)

  
def create_element(build_ele_list, build_ele_composite, doc):

    """
    Creation of Volume

    Args:
        build_ele_list:  the building elements
        doc:             input document
    """
    
    element = Interpret_DT(doc)

    _ , _ , _ , _ , element = element.create(build_ele_list, build_ele_composite, None, None, None, None)

    return element


def modify_element_property(build_ele_list, build_ele_composite, name, value, idx):
        """
        Modify property of element

        Args:
            build_ele:  the building element.
            name:       the name ofs the property.
            value:      new value for property.

        Returns:
            True/False if palette refresh is necessary
        """
        # 
#        print("global - modify_element_property - helpprint-->name, value, idx",name, value, idx)
    
        i_ele = 1

        while i_ele < len(build_ele_list):
        
            build_ele = build_ele_list[i_ele]

            if build_ele.script_name[0] != "[" :
                file_composite = build_ele_composite.get_script(i_ele-1).__file__
                print("file_composite",file_composite)
                spec = importlib.util.spec_from_file_location("modify_element_property_local",file_composite)
                module = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(module)
                try:
                    getattr(module,"modify_element_property_local")
                except AttributeError:
                    return 
                else: 
                    module.modify_element_property_local(build_ele_list, build_ele_composite, name, value, idx)

                return True

            i_ele += 1
         
        return False


def on_control_event(build_ele_list, build_ele_composite, event_id):
        """
        On control event

        Args:
            event_id: event id of control.
        """
#        print("on_control_event- pp_interpret-event_id",event_id)     
       
        i_ele = 1

        while i_ele < len(build_ele_list):
        
            build_ele = build_ele_list[i_ele]

            if build_ele.script_name[0] != "[" :
                file_composite = build_ele_composite.get_script(i_ele-1).__file__
                print("file_composite",file_composite)
                spec = importlib.util.spec_from_file_location("on_control_event_local",file_composite)
                module = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(module)
                try:
                    getattr(module,"on_control_event_local")
                except AttributeError:
                    return 
                else: 
                    module.on_control_event_local(build_ele_list, build_ele_composite, event_id)

                return True

            i_ele += 1
         
        return False