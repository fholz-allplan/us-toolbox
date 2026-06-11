"""
Script for DoubleTee_Beam_Mod.py
"""

import NemAll_Python_Geometry as AllplanGeo
import GeometryValidate as GeometryValidate
#import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements

from PythonPart import View2D3D, PythonPart
from BuildingElementListService import BuildingElementListService
from HandleDirection import HandleDirection
from HandleProperties import HandleProperties
from HandleService import HandleService

from StdReinfShapeBuilder.RotationAngles import RotationAngles

#darf nicht relativ sein--> muß absolut angegeben werden: load über Interpreter
from  ModularConstructionSystem.PP_Interpret_Basics import Select_Basics
from  ModularConstructionSystem.PP_Warped_Slab_Basics import Warped_Slab_Basics
from  ModularConstructionSystem.PP_Warped_Slab_Basics import Warped_Slab_Fixtures
from  ModularConstructionSystem.PP_Warped_Slab_Basics import Warped_Slab_IA
from  ModularConstructionSystem.PP_Warped_Slab_Basics import PP_Interpret_Util

print('Load DoubleTee_Beam_Mod.py')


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
    element = doubletee_beam_geo(doc)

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

    element = doubletee_beam_geo(doc)

    return create_element(build_ele_list, build_ele_composite, doc)


def modify_element_property_local(build_ele_list, build_ele_composite, name, value, idx):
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
#    print("local - modify_element_property_local - helpprint-->name, value, idx",name, value, idx)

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

def on_control_event_local(build_ele_list, build_ele_composite, event_id):
    """
    On control event

    Args:
        event_id: event id of control.
    """
    print("on_control_event_local", event_id)


    # takeover reinforcement in unwarped slabs
    if event_id == 8902:
        #alle shapes leeren
        build_ele_list[4].Shape1.value = 0
        build_ele_list[4].Shape2.value = 0
        build_ele_list[4].Shape3.value = 0
        build_ele_list[4].Shape4.value = 0
        build_ele_list[4].Shape5.value = 0
        build_ele_list[4].Shape6.value = 0
        build_ele_list[4].Shape7.value = 0
        build_ele_list[4].Shape8.value = 0
        build_ele_list[4].Shape9.value = 0

        build_ele_list[5].Shape1.value = 0
        build_ele_list[5].Shape2.value = 0
        build_ele_list[5].Shape3.value = 0
        build_ele_list[5].Shape4.value = 0
        build_ele_list[5].Shape5.value = 0
        build_ele_list[5].Shape6.value = 0
        build_ele_list[5].Shape7.value = 0
        build_ele_list[5].Shape8.value = 0
        build_ele_list[5].Shape9.value = 0
        self = object()
        mouse_msg = None
        pnt = AllplanGeo.Point2D()
        msg_info = None
    else:
        print("on_control_event_local-unknown event id ", event_id)
        return False

    return True




class doubletee_beam_geo():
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
        self.reinf_ele_list    = []

        #set fixture default values
        Warped_Slab_Basics.alloc_warped_slabs_fixture_values(self)

        #conditions for selecting area reinforcement
        Warped_Slab_Basics.set_area_reinforcement_condition_values(self)

        #create original-position
        rot_angles = RotationAngles(90.,0.,90.)  
        self.rot_mat_create = AllplanGeo.Matrix3D(rot_angles.get_rotation_matrix())    #ungenaue wertw  


    def create(self, build_ele_list, build_ele_composite):
        """
        Create the elements

        Args:
            build_ele:  the building element.

        Returns:
            tuple  with created elements, handles and reinforcement.
        """
        if Warped_Slab_IA.import_parameter_list(self, build_ele_list, 4, 0, 1, 2 ) == False:
            return (self.m_model_ele_list, self.m_handle_list)

        # hier parameter dem eigenen PP zuordnen
        for i_ele in range(0,len(build_ele_list)):
            if build_ele_list[i_ele].element_id == "DoubleTeeBeam1___":

                #Brep3D/Polyhedron?
                if build_ele_list[i_ele].FlangeTopFillet.value == 0.0 and \
                   build_ele_list[i_ele].FlangeBaseFillet.value == 0.0 and \
                   build_ele_list[i_ele].StemTopFillet.value == 0.0 and \
                   build_ele_list[i_ele].StemBaseFillet.value == 0.0:
                   self.switch_brep3d_polyhedron = 0 # polyhedron
                   print("polyhedron")
                else:
                   self.switch_brep3d_polyhedron = 1 # brep3d
                   print("brep3d")
              
        #move the element to the correct position
        self.ref_pnt_y = (self.overall_width - self.left_flange_width - self.right_flange_width) / 2. + self.left_flange_width

        if Warped_Slab_Basics.create_profile_doubleteebeam(self, build_ele_list, 0) == False:
            return (self.m_model_ele_list, self.m_handle_list)

        if self.create_geometry(build_ele_list) == False:
            return (self.m_model_ele_list, self.m_handle_list)

        if Warped_Slab_Fixtures.create_fixtures(self, build_ele_list, 0) == False:
            return (self.m_model_ele_list, self.m_handle_list)

        build_ele_list_indx = 4    
        if build_ele_list[build_ele_list_indx].WithReinforcement.value:
            if Warped_Slab_Basics.create_reinforcement(self, build_ele_list, 2) == False:
                return []

        #Transformation
        if Select_Basics.transform_model(self) == False:
            return (self.m_model_ele_list, self.m_handle_list)
                                              
        return (self.m_model_ele_list, self.m_handle_list)


    def create_geometry(self,build_ele_list):
        """
        Create the element geometries

        Args:
            build_ele:  the building element.
        """

        #create the unwarped slab model
        beam_uws = Warped_Slab_Basics.create_unwarped_slab_model(self)
        if not GeometryValidate.is_valid(beam_uws):                                
           return False

        #create the washes on top
        self.build_ele_list = build_ele_list
        err,beam_uws = Warped_Slab_Basics.create_unwarped_slab_model_wash(self, beam_uws)
        if not GeometryValidate.is_valid(beam_uws):                                
           return False

        #create the stem offsets
        err, beam_uws = Warped_Slab_Basics.create_unwarped_slab_model_stem_offsets(self, beam_uws)
        if not GeometryValidate.is_valid(beam_uws):                                
           return False

        #create the stem notch
        beam_uws, self.notch_exist, self.notch_list_exist, self.notch_list_values= Warped_Slab_Basics.create_unwarped_slab_model_stem_notch(self, 0, beam_uws)
        if not GeometryValidate.is_valid(beam_uws):                                
           return False

        #calculate the recess parameter   
        beam, self.recess_exist, self.recess_list_exist, self.recess_list_values  = Warped_Slab_Basics.create_unwarped_slab_recess(self, 0, beam_uws)
        if not GeometryValidate.is_valid(beam):                                
           return False

        # create gravity point for sync-parameter
        PP_Interpret_Util.set_gravity_point_sync(self, beam, 0)
        #save gravity point in parameter
        PP_Interpret_Util.set_gravity_point_sync_build_ele_list(self, build_ele_list, 0)

        if self.recess_exist > 0:   #create the area reinforcement polyline
            Warped_Slab_Basics.create_area_reinforcement_polyline(self) #, recess_list_exist, recess_list_values)
            
        #set the properties
        com_prop = Select_Basics.create_com_prop(self)  

        #set the surface
        surf_prop = Select_Basics.create_surf_prop(self)

        self.m_model_ele_list.append(AllplanBasisElements.ModelElement3D(com_prop, surf_prop, beam))

        #copy form original model_ele_list
        self.m_model_ele_list_reserve = self.m_model_ele_list[:] 
        return True

