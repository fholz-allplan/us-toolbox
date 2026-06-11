# Initial development – Allbau Software GmbH, http://www.allplan-tools.de
import math
import webbrowser
from .part_version import *

import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_Reinforcement as AllplanReinf
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_Utility as AllplanUtil
from BuildingElementListService import BuildingElementListService

import AllbauLibrary.StdReinfShapeBuilder.GeneralReinfShapeBuilder as GeneralShapeBuilder
import AllbauLibrary.StdReinfShapeBuilder.LinearBarPlacementBuilder as LinearBarBuilder

import GeometryValidate as GeometryValidate

from AllbauLibrary.StdReinfShapeBuilder.ConcreteCoverProperties import ConcreteCoverProperties
from AllbauLibrary.StdReinfShapeBuilder.ReinforcementShapeProperties import ReinforcementShapeProperties
from AllbauLibrary.StdReinfShapeBuilder.RotationAngles import RotationAngles

from HandleDirection import HandleDirection
from HandleProperties import HandleProperties
from PythonPart import View2D3D, PythonPart
from .BeamSettings import BeamSettings
from .BeamBarPlacementHelper import StirrupAreaSettings, BeamBarPlacementHelper
from .InteriorSupportBarPlacementHelper import InteriorSupportBarsSettings, InteriorSupportBarPlacementHelper

# Method for checking the supported versions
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

# button presses   
def on_control_event(build_ele, event_id, hmmm):
    print ("============================================")
    print ("on_control_event called, eventId: ", event_id)
    print ("============================================")
    
    APP_name = 'Beam bars'
    
    event_id = hmmm
    
    if event_id == 1000:
        print("event fired: ", event_id)
        webbrowser.open(beam_bars_youtube)
        return True
    elif event_id == 2000:
        print("event fired: ", event_id)
        webbrowser.open('mailto:' + email_address + '?subject=' + email_subject + APP_name + ' ' + beam_bars_version + '&body=' + email_body)
        return True
    else:
        print("unknown event id ", event_id)

    return False

# Method for element creation
def create_element(build_ele_list, build_ele_composite, doc):
    """
    Creation of element

    Args:
        build_ele_list:  the building elements
        doc:             input document

    Returns:
            tuple  with created elements, handles and (otional) reinforcement.
    """

    # Delete unused arguments
    del doc
    set_ui_values(build_ele_list, build_ele_composite)
    
    beam_bars = BeamBars(build_ele_list)

    return beam_bars.create()


def modify_element_property(build_ele_list, build_ele_composite, name, value, build_ele_index):
    """
    Modify property of element

    Args:
        build_ele_list:  the building element.
        name:            the name of the property.
        value:           new value for property.
        build_ele_index: index of the building element with the modified value

    Returns:
        True/False if palette refresh is necessary
    """

    return True


def move_handle(build_ele_list, build_ele_composite, handle_prop, input_pnt, doc):
    """
    Modify the element geometry by handles

    Args:
        build_ele_list:  the building element list
        handle_prop:     handle properties
        input_pnt:       input point
        doc:             input document
    """    
    build_ele_list[handle_prop.build_ele_index_list[0]].change_property(handle_prop, input_pnt)

    return create_element(build_ele_list, build_ele_composite, doc)


def set_ui_values(build_ele_list, build_ele_composite):
    interior_part_checkbox = build_ele_list[0].InteriorPartCheckbox.value
    beam_segments_number = build_ele_list[0].BeamSegmentsNumber.value


    for i in range(len(build_ele_composite.sub_ele_visible)):
        if build_ele_composite.sub_ele_script_name[i] == 'BeamSettings.pypsub':
            build_ele_composite.sub_ele_visible[i] = 'False'
        
        if build_ele_composite.sub_ele_script_name[i] == 'InteriorSupportBarsSettings.pypsub':
            build_ele_composite.sub_ele_visible[i] = 'True' if interior_part_checkbox and beam_segments_number > 1 else 'False'


    # different settings for beams
    if build_ele_list[0].UseDifferentBeamSettings.value:
        for i in range(build_ele_list[0].BeamSegmentsNumber.value):
            build_ele_composite.sub_ele_visible[i] = 'True'

        for i in range(0, build_ele_list[0].BeamSegmentsNumber.value):
            build_ele_list[i + 1].get_pages()[0] = (build_ele_list[i + 1].get_pages()[0][1], str(i + 1) + ' - Beam settings')

    # same settings for beams
    else:
        if build_ele_list[0].BeamSegmentsNumber.value != 0:
            build_ele_composite.sub_ele_visible[0] = 'True'
        build_ele_list[1].get_pages()[0] = (build_ele_list[1].get_pages()[0][1], 'All - Beam settings')


class BeamBars:
    def __init__(self, build_ele_list):
        """
        Initialisation of class BeamBars

        Args:
            build_ele_list:  the building element list
        """
        self.model_ele_list      = []
        self.reinf_ele_list      = []
        self.handle_list         = []
        self.build_ele_list      = build_ele_list

        build_ele                  = build_ele_list[0]
        self.build_ele             = build_ele

        self.hide_3d_body        = build_ele.Hide3DBody.value
        self.IsPP                = build_ele.isPP.value
            
        # style_props
        self.com_prop = AllplanBaseElements.CommonProperties()
        if build_ele.UseGlobalProperties.value == 1:
            self.com_prop.GetGlobalProperties()
        else:
            self.com_prop.Color             = build_ele.Color.value
            self.com_prop.ColorByLayer      = build_ele.ColorByLayer.value
            self.com_prop.Pen               = build_ele.Pen.value
            self.com_prop.PenByLayer        = build_ele.PenByLayer.value
            self.com_prop.Stroke            = build_ele.Stroke.value
            self.com_prop.StrokeByLayer     = build_ele.StrokeByLayer.value
            self.com_prop.Layer             = build_ele.Layer.value
            self.com_prop.use_global_props  = build_ele.UseGlobalProperties.value

        # Attribute fields

        self.release_id     = self.build_ele.ReleaseIdString.value
        self.release_desc   = self.build_ele.ReleaseDescriptionString.value

        # Body Fields
        self.width               = build_ele.BeamWidth.value
        self.height              = build_ele.BeamHeight.value
        # Height of particular beam
        self.segment_height      = []
        self.beam_segments_number= build_ele.BeamSegmentsNumber.value 
        
        self.start_exterior_part_checkbox = build_ele.StartExteriorPartCheckbox.value
        self.start_exterior_part_length = build_ele.StartExteriorPartLength.value
        
        self.end_exterior_part_checkbox = build_ele.EndExteriorPartCheckbox.value
        self.end_exterior_part_length = build_ele.EndExteriorPartLength.value

        self.interior_part_checkbox = build_ele.InteriorPartCheckbox.value
        self.fill_interior_part_checkbox = build_ele.FillInteriorPartCheckbox.value
        self.interior_part_length_list = []
        for i in range(self.beam_segments_number - 1):
            self.interior_part_length_list.append(eval("build_ele.InteriorPartLength" + str(i+1) + ".value"))

        self.use_different_beam_settings = build_ele.UseDifferentBeamSettings.value

        self.beam_settings = []
        for i in range(self.beam_segments_number):
            build_ele_beam = self.build_ele_list[i + 1] if self.use_different_beam_settings else self.build_ele_list[1]
            if not self.interior_part_checkbox or self.fill_interior_part_checkbox:
                build_ele_beam.BeamHeight.value = self.build_ele.BeamHeight.value
            self.segment_height.append(build_ele_beam.BeamHeight.value)
            self.beam_settings.append(BeamSettings(self.width, self.height, self.segment_height[i], build_ele_beam.BeamLength.value, build_ele_beam))

        # Reinf fields
        self.general_reinf_concret_grade = build_ele.GeneralReinfConcreteGrade.value
        self.general_reinf_steel_grade = build_ele.GeneralReinfSteelGrade.value
        self.general_reinf_bending_roller = build_ele.GeneralReinfBendingRoller.value

        self.bended_start_length = build_ele.BendedStartLength.value
        self.bended_start_count = build_ele.BendedStartCount.value
        self.bended_start_diameter = build_ele.BendedStartDiameter.value
        self.bended_start_concrete_cover_to_side = build_ele.BendedStartConcreteCoverToSide.value

        self.bended_end_length = build_ele.BendedEndLength.value
        self.bended_end_count = build_ele.BendedEndCount.value
        self.bended_end_diameter = build_ele.BendedEndDiameter.value
        self.bended_end_concrete_cover_to_side = build_ele.BendedEndConcreteCoverToSide.value

        self.bended_offset_x = build_ele.BendedOffsetX.value
        self.bended_offset_z = build_ele.BendedOffsetZ.value

    def create(self):
        """
        Create the elements

        Args:

        Returns:
            tuple  with created elements and handles.
        """
        print('Creating')
        AllplanBaseElements.CloseElementPreview()

        self.model_ele_list.extend(self.create_geometry())

        self.handle_list.extend(self.create_handles())

        self.reinf_ele_list.extend(self.create_reinforcements())

        if self.IsPP:
            self.create_python_part()
        else:
            if self.hide_3d_body:
                self.model_ele_list = self.reinf_ele_list
            else:
                self.model_ele_list.extend(self.reinf_ele_list)

        return (self.model_ele_list, self.handle_list)
    
    def create_geometry(self):
        """
        Create geometry of beam
        
        Args:
        
        Returns:
            geometry
        """
        geometry = []

        x1 = self.width / 2.
        length = 0.
        offset = 0.
        end_offset = 0.
        if self.start_exterior_part_checkbox:
            length += self.start_exterior_part_length
        else:
            offset = self.start_exterior_part_length

        if self.end_exterior_part_checkbox:
            length += self.end_exterior_part_length
            end_offset = self.end_exterior_part_length

        for setting in self.beam_settings:
            length += setting.length

        if self.interior_part_checkbox:
            interior_part_count = max(len(self.beam_settings) - 1, 0)
            for i in range(interior_part_count):
                length += self.interior_part_length_list[i]

        if self.interior_part_checkbox and not self.fill_interior_part_checkbox:
            curr_offset = 0
            for i in range(len(self.beam_settings)):   
                if(i == 0):
                    first_beam_length = self.beam_settings[i].length
                    point1 = AllplanGeo.Point3D(-x1, offset, self.height - self.segment_height[i])
                    point2 = AllplanGeo.Point3D(x1, self.start_exterior_part_length + first_beam_length, self.height) 
                    beam = AllplanGeo.Polyhedron3D.CreateCuboid(point1, point2)
                    curr_offset += self.start_exterior_part_length + first_beam_length + self.interior_part_length_list[i]
                elif(i == len(self.beam_settings) - 1):
                    last_beam_length = self.beam_settings[i].length + end_offset
                    point1 = AllplanGeo.Point3D(-x1, curr_offset, self.height - self.segment_height[i])
                    point2 = AllplanGeo.Point3D(x1, curr_offset + last_beam_length, self.height)
                    next_beam = AllplanGeo.Polyhedron3D.CreateCuboid(point1, point2)
                    _, beam = AllplanGeo.MakeUnion(beam, next_beam) 
                else:
                    point1 = AllplanGeo.Point3D(-x1, curr_offset, self.height - self.segment_height[i])
                    point2 = AllplanGeo.Point3D(x1, curr_offset + self.beam_settings[i].length, self.height)
                    next_beam = AllplanGeo.Polyhedron3D.CreateCuboid(point1, point2)
                    _, beam = AllplanGeo.MakeUnion(beam, next_beam)
                    curr_offset += self.beam_settings[i].length + self.interior_part_length_list[i]
        else:
            point1 = AllplanGeo.Point3D(-x1, offset, 0)
            point2 = AllplanGeo.Point3D(x1, offset + length, self.height)
            beam = AllplanGeo.Polyhedron3D.CreateCuboid(point1, point2)
 
        geometry.append(AllplanBasisElements.ModelElement3D(self.com_prop, beam))
        return geometry

    def create_reinforcements(self):
        """
        Create the reinforcements
        
        Args:
        
        Returns:
            reinforcement list
        """
        reinforcement = []
        interior_build_ele = self.build_ele_list[-1]
        
        top_placement_line_cover_start = None
        top_placement_line_cover_end = None
        interior_top_placement_lines_cover = []

        placement_start_offset = 0
        placement_start_offset += self.start_exterior_part_length
        for i, segment in enumerate(self.beam_settings):
            bar_placement_helper = BeamBarPlacementHelper(segment.reinf_data)

            reinf = bar_placement_helper.create_reinforcement()
            
            if i == 0:
                top_placement_line_cover_start = bar_placement_helper.get_placement_on_stirrup_side("Top", self.bended_start_diameter)
            if i == len(self.beam_settings) - 1:
                top_placement_line_cover_end = bar_placement_helper.get_placement_on_stirrup_side("Top", self.bended_end_diameter)
            
            placement_line, cover_left, cover_right = bar_placement_helper.get_placement_on_stirrup_side("Top", interior_build_ele.BarDiameterLevel1.value)
            interior_top_placement_lines_cover.append((placement_line, cover_left, cover_right))
            
            for rebar in reinf:
                transform_matr = AllplanGeo.Matrix3D()
                transform_matr.Translate(AllplanGeo.Vector3D(-self.width / 2., placement_start_offset, 0))
                rebar.Transform(transform_matr)
            reinforcement.extend(reinf)

            placement_start_offset += segment.length
            if self.interior_part_checkbox and i != len(self.beam_settings) - 1:
                placement_start_offset += self.interior_part_length_list[i]
               
        reinforcement.extend(self.create_exterior_reinforcement(top_placement_line_cover_start, top_placement_line_cover_end))        
        reinforcement.extend(self.create_interior_reinforcement(interior_top_placement_lines_cover))
        return reinforcement

    def create_interior_reinforcement(self, top_placement_lines_cover):
        reinforcement = []
        if not self.interior_part_checkbox:
            return reinforcement

        interior_build_ele = self.build_ele_list[-1]

        placement_start_offset = 0
        placement_start_offset += self.start_exterior_part_length
        for i in range(len(self.beam_settings) - 1):
            placement_start_offset += self.beam_settings[i].length
            sett = InteriorSupportBarsSettings(self.beam_settings[i], self.beam_settings[i + 1], interior_build_ele, self.interior_part_length_list[i], top_placement_lines_cover[i])
            bar_placement_helper = InteriorSupportBarPlacementHelper(sett)

            reinf = bar_placement_helper.create_reinforcement()
            for rebar in reinf:
                transform_matr = AllplanGeo.Matrix3D()
                transform_matr.Translate(AllplanGeo.Vector3D(-self.width / 2., placement_start_offset, 0))
                rebar.Transform(transform_matr)
            reinforcement.extend(reinf)

            if self.interior_part_checkbox:
                placement_start_offset += self.interior_part_length_list[i]

        return reinforcement 

    def create_exterior_reinforcement(self, top_placement_line_cover_start, top_placement_line_cover_end):
        """
        Method creates two bended placement on exterior parts of PP
        
        Args:
            top_placement_line_cover_start: tuple of (placement line, cover left, cover right) for start exterior part
            top_placement_line_cover_end: tuple of (placement line, cover left, cover right) for end exterior part
        
        Returns:
            list of bended exterior reinforcement placements
        """
        reinforcement = []

        if top_placement_line_cover_start:
            calculated_end_coco = - self.beam_settings[0].reinf_data["variable_values"][4] # get length from calculated variable 5 in beam settings

            shape_props = ReinforcementShapeProperties.rebar(self.bended_start_diameter, self.general_reinf_bending_roller, 
                                                            self.general_reinf_steel_grade, self.general_reinf_concret_grade, AllplanReinf.BendingShapeType.LongitudinalBar)

            shape_builder = AllplanReinf.ReinforcementShapeBuilder()
            shape_builder.AddPoints([(AllplanGeo.Point2D(0, -self.bended_start_length), 0),
                                     (AllplanGeo.Point2D(0, 0), -self.bended_start_concrete_cover_to_side),
                                     (AllplanGeo.Point2D(self.start_exterior_part_length, 0), 0),
                                     (calculated_end_coco)])

            shape = shape_builder.CreateShape(shape_props)
            shape.Rotate(RotationAngles(90, 0, 90))
            
            if top_placement_line_cover_start is not None:
                placement_line, cover_left, cover_right = top_placement_line_cover_start

                placement = LinearBarBuilder.create_linear_bar_placement_from_to_by_count(1, shape, placement_line.StartPoint, placement_line.EndPoint, 
                                                                                        cover_left, cover_right, self.bended_start_count)
                placement.Move(AllplanGeo.Vector3D(-self.width / 2. + self.bended_offset_x, 0, self.bended_offset_z))
                reinforcement.append(placement)

        if top_placement_line_cover_end:
            calculated_start_coco = - self.beam_settings[-1].reinf_data["variable_values"][5] # get length from calculated variable 6 in beam settings
            placement_offset_y = self.start_exterior_part_length + self.end_exterior_part_length
            for i, setting in enumerate(self.beam_settings):
                placement_offset_y += setting.length
                if self.interior_part_checkbox and i != 0:
                    placement_offset_y += self.interior_part_length_list[i - 1]

            shape_props = ReinforcementShapeProperties.rebar(self.bended_end_diameter, self.general_reinf_bending_roller, 
                                                            self.general_reinf_steel_grade, self.general_reinf_concret_grade, AllplanReinf.BendingShapeType.LongitudinalBar)

            shape_builder = AllplanReinf.ReinforcementShapeBuilder()
            shape_builder.AddPoints([(AllplanGeo.Point2D(- self.end_exterior_part_length, 0), calculated_start_coco),
                                     (AllplanGeo.Point2D(0, 0), 0),
                                     (AllplanGeo.Point2D(0, -self.bended_end_length), -self.bended_end_concrete_cover_to_side),
                                     (0)])

            shape = shape_builder.CreateShape(shape_props)
            shape.Rotate(RotationAngles(90, 0, 90))
            
            if top_placement_line_cover_end is not None:
                placement_line, cover_left, cover_right = top_placement_line_cover_end

                placement = LinearBarBuilder.create_linear_bar_placement_from_to_by_count(1, shape, placement_line.StartPoint, placement_line.EndPoint, 
                                                                                        cover_left, cover_right, self.bended_end_count)
                placement.Move(AllplanGeo.Vector3D(-self.width / 2. + self.bended_offset_x, placement_offset_y, self.bended_offset_z))
                reinforcement.append(placement)
            
        return reinforcement

    def create_handles(self):
        """
        Handles creation method
        
        Args:
        
        Returns:
            Handles list
        """
        handle_list = []
        
        curr_offset = self.start_exterior_part_length
        for i in range(len(self.beam_settings)):
            handle_properties = HandleProperties("BeamLength" + str(i + 1),
                                                AllplanGeo.Point3D(0, curr_offset + self.beam_settings[i].length, 0),
                                                AllplanGeo.Point3D(0, curr_offset, 0),
                                                [("BeamLength", HandleDirection.y_dir)],
                                                HandleDirection.y_dir,
                                                True)
            if self.use_different_beam_settings:
                handle_properties.build_ele_index_list = [i + 1]
            else:
                handle_properties.build_ele_index_list = [1]

            handle_list.append(handle_properties)

            if(i != len(self.beam_settings)-1):
                if self.interior_part_checkbox:
                    handle_properties_offset = HandleProperties("InteriorPartLength" + str(i + 1),
                                                        AllplanGeo.Point3D(0, curr_offset + self.beam_settings[i].length + self.interior_part_length_list[i], 0),
                                                        AllplanGeo.Point3D(0, curr_offset + self.beam_settings[i].length, 0),
                                                        [("InteriorPartLength" + str(i + 1), HandleDirection.y_dir)],
                                                        HandleDirection.y_dir,
                                                        True)
                    handle_list.append(handle_properties_offset)

                curr_offset += self.beam_settings[i].length
                curr_offset += self.interior_part_length_list[i] if self.interior_part_checkbox else 0.

        return handle_list

    def create_attributes(self):
        attr_list = []
        attr_list.append(AllplanBaseElements.AttributeString(18115, self.release_id))
        attr_list.append(AllplanBaseElements.AttributeString(18116, self.release_desc))

        return attr_list

    def create_python_part(self):
        """
        PythonPart with attributes creation method
        
        Args:
        
        Returns:
            Model elements list
        """

        views = [View2D3D(self.model_ele_list)]

        attr_list = self.create_attributes()

        pythonpart = PythonPart(str(self.__class__.__name__),
                                parameter_list  = BuildingElementListService.get_params_list(self.build_ele_list),
                                hash_value      = BuildingElementListService.get_hash(self.build_ele_list),
                                python_file     = self.build_ele.pyp_file_name,
                                views           = views,
                                reinforcement   = self.reinf_ele_list,
                                attribute_list  = attr_list)

        self.model_ele_list = pythonpart.create()

        return pythonpart
