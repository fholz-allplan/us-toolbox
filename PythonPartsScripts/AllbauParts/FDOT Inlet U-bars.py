# Initial development – Allbau Software GmbH, http://www.allplan-tools.de
#import extendsyspath

# import os
# import sys
import math
import webbrowser
from .part_version import *

# from pathlib import Path

# import tkinter as tk
# from tkinter import filedialog

# import csv
#import pandas as pd
#from pandas import ExcelWriter
#from pandas import ExcelFile

import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_Reinforcement as AllplanReinf
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_AllplanSettings as AllplanSettings
import NemAll_Python_Utility as AllplanUtility
import GeometryValidate as GeometryValidate

from HandleDirection import HandleDirection
from HandleProperties import HandleProperties

import AllbauLibrary.StdReinfShapeBuilder.GeneralReinfShapeBuilder as GeneralShapeBuilder
import AllbauLibrary.StdReinfShapeBuilder.ProfileReinfShapeBuilder as ProfileShapeBuilder
import AllbauLibrary.StdReinfShapeBuilder.LinearBarPlacementBuilder as LinearBarBuilder
# import StdReinfShapeBuilder.AmericanBarPlacementBuilder as AmericanBarBuilder
from AllbauLibrary.StdReinfShapeBuilder.ConcreteCoverProperties import ConcreteCoverProperties
from AllbauLibrary.StdReinfShapeBuilder.ReinforcementShapeProperties import ReinforcementShapeProperties
from AllbauLibrary.StdReinfShapeBuilder.RotationAngles import RotationAngles

from PythonPart import View2D3D, PythonPart
        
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
    
    # Support all versions
    del build_ele
    del version
    return True


# Method for element creation
def create_element(build_ele, doc):
    """
    Creation of element

    Args:
        build_ele: the building element.
        doc:       input document

    Returns:
            tuple  with created elements, handles and (otional) reinforcement.
    """
    element = Zloh(doc, build_ele)
    return element.create()

def move_handle(build_ele, handle_prop, input_pnt, doc):
    """
    Modify the element geometry by handles

    Args:
        build_ele:  the building element.
        handle_prop handle properties
        input_pnt:  input point
        doc:        input document
    """    
    build_ele.change_property(handle_prop, input_pnt)
    return create_element(build_ele, doc)


# button presses   
def on_control_event(build_ele, event_id):
    print ("============================================")
    print ("on_control_event called, eventId: ", event_id)
    print ("============================================")
    
    APP_name = 'Inlet'
    
    if event_id == 1000:
        print("event fired: ", event_id)
        webbrowser.open(inlet_youtube)
        return True
    elif event_id == 2000:
        print("event fired: ", event_id)
        webbrowser.open('mailto:' + email_address + '?subject=' + email_subject + APP_name + ' ' + inlet_version + '&body=' + email_body)
        return True
    else:
        print("unknown event id ", event_id)

    return False

def dec_to_frac_inch(dec_inch, precision=32.):

    """
    Decimal to fractional inches conversion
    :param dec_inch:    float - decimal inches
    :param precision:   precision denominator
    :return:            str - fractional inches representation
    """

    inches = round(float(dec_inch) * precision) / precision
    feets = int(inches // 12.)
    inches -= feets * 12.
    full = int(inches)
    inches -= full
    numerator = int(inches / (1. / precision))

    output = ''
    if (feets, full, numerator) == (0, 0, 0):
        output = '0\"'
    else:
        if feets != 0:
            output += str(feets) + '\'-'

        output += str(full)

        if numerator != 0:
            output += ' ' + str(fractions.Fraction(numerator, int(precision)))
            
        output += '\"'

class Zloh():
    """
    Definition of class Zloh
    """
    def __init__(self, doc, build_ele):
        """
        Initialisation of class Zloh

        Args:
            doc: input document
            build_ele: the building element
        """
        self.model_ele_list = []
        self.reinf_ele_list = []
        self.library_ele_list = []
        self.handle_list = []
        self.attr_list = []

        self.document = doc
        self.build_ele = build_ele
        
        # extract palette parameter values
        self.width                   = build_ele.width.value
        self.length                  = build_ele.length.value
        self.height                  = build_ele.height.value

        self.base_thickness          = build_ele.base_thickness.value
        self.wall_thickness          = build_ele.wall_thickness.value

        self.ledge_width             = build_ele.ledge_width.value
        self.ledge_depth             = build_ele.ledge_depth.value
        
        self.holes_list = []
        if build_ele.HolesCount.value > 0:
            for i in range(build_ele.HolesCount.value): 
                hole_data = {
                    "hole_type"               : getattr(build_ele, "HoleType" + str(i + 1)).value,
                    "hole_diameter"           : getattr(build_ele, "HoleDiameter" + str(i + 1)).value,
                    "hole_width"              : getattr(build_ele, "HoleWidth" + str(i + 1)).value,
                    "hole_height"             : getattr(build_ele, "HoleHeight" + str(i + 1)).value,
                    "hole_up"                 : getattr(build_ele, "HoleUp" + str(i + 1)).value,
                    "hole_offset_horizontal"  : getattr(build_ele, "HoleOffsetHorizontal" + str(i + 1)).value,
                    "hole_location"           : getattr(build_ele, "HoleLocation" + str(i + 1)).value
                    }
                hole = Hole(hole_data, self)
                if hole.geometry is not None:
                    self.holes_list.append(hole)

        self.lifter_fixture          = build_ele.lifter_fixture.value
        self.lifter_name             = build_ele.lifter_name.value
        self.lifter_edge_distance    = build_ele.lifter_edge_distance.value
        self.lifter_path             = build_ele.lifter_path.value
        
        self.include_reinforcement   = build_ele.include_reinforcement.value
        self.is_python_part          = build_ele.create_python_part.value
        self.include_lifters         = build_ele.include_lifters.value

        self.bar_pos                 = None
        self.concrete_grade          = build_ele.ConcreteGrade.value
        self.steel_grade             = build_ele.SteelGrade.value
        self.bending_roller          = build_ele.BendingRoller.value
        self.cover_to_hole           = build_ele.cover_to_hole.value
        self.compensate_for_hole     = build_ele.compensate_for_hole.value
        self.min_rebar_size          = build_ele.min_rebar_size.value
        
        self.include_slab_reinf      = build_ele.include_slab_reinf.value
        self.slab_diameter           = build_ele.slab_diameter.value
        self.slab_spacing            = build_ele.slab_spacing.value
        self.slab_cover              = build_ele.slab_cover.value
        
        self.include_wall_reinf      = build_ele.include_wall_reinf.value
        self.wall_diameter           = build_ele.wall_diameter.value
        self.wall_spacing            = build_ele.wall_spacing.value
        self.wall_cover              = build_ele.wall_cover.value
        self.lap_length              = build_ele.lap_length.value

    def create(self):
        """
        Create the elements

        Args:

        Returns:
            tuple(list of created model elements,handles).
        """

        self.model_ele_list.append(self.create_geometry())
        if self.include_reinforcement:
            self.reinf_ele_list = self.create_reinforcements()
        if self.include_lifters:
            self.library_ele_list = self.create_lifters()
            
        #self.handle_list = self.create_handles()
        if self.is_python_part:
            self.create_python_part()
        else:
            self.model_ele_list.extend(self.reinf_ele_list)

        return self.model_ele_list, self.handle_list
        
    def create_geometry(self):
        """
        Create the geometry

        Args:

        Returns:
            ModelElement3d as geometry of Zloh
        """

        # common properties
        com_prop = AllplanBaseElements.CommonProperties()
        com_prop.GetGlobalProperties()
        # create main body
        main_body = AllplanGeo.BRep3D.CreateCuboid(
            AllplanGeo.AxisPlacement3D(AllplanGeo.Point3D(-self.width / 2., -self.length / 2., 0.)), 
            self.width, self.length, self.height)

        # create void space and subtract it from the main body
        void = AllplanGeo.BRep3D.CreateCuboid(
            AllplanGeo.AxisPlacement3D(AllplanGeo.Point3D(-self.width / 2. + self.wall_thickness, -self.length / 2. + self.wall_thickness, self.base_thickness)), 
            self.width - 2. * self.wall_thickness, self.length - 2. * self.wall_thickness, self.height)

        err, main_body = AllplanGeo.MakeSubtraction(main_body, void)

        # create ledge void and subtract
        ledge = AllplanGeo.BRep3D.CreateCuboid(
            AllplanGeo.AxisPlacement3D(AllplanGeo.Point3D(-self.width / 2. + self.wall_thickness, -self.length / 2. + self.wall_thickness - self.ledge_width, self.height - self.ledge_depth)), 
            self.width - 2. * self.wall_thickness, self.length - 2. * self.wall_thickness + 2. * self.ledge_width, self.height)

        err, main_body = AllplanGeo.MakeSubtraction(main_body, ledge)
        
        for hole in self.holes_list:
            if hole.geometry != None:
                err, main_body = AllplanGeo.MakeSubtraction(main_body, hole.geometry)

        err, volume = AllplanGeo.CalcVolume(main_body)

        approximation_settings = AllplanGeo.ApproximationSettings()
        approximation_settings.SetBRepTesselation(1.0, AllplanGeo.Angle(.5 * math.pi), 0.0, 99999.)
        err, polyhedron = AllplanGeo.CreatePolyhedron(main_body, approximation_settings)

        return AllplanBasisElements.ModelElement3D(com_prop, polyhedron)

    def create_reinforcements(self):
        """
        Create the reinforcements

        Args:

        Returns:
            List of reinforcements
        """
        reinforcement = []
        
        if self.include_slab_reinf:
            reinforcement.extend(self.create_base_reinforcements())

        if self.include_wall_reinf:
            reinforcement.extend(self.create_walls_reinforcements())
       
        return reinforcement

    def create_base_reinforcements(self):
        """
        Create base reinforcements

        Returns:
            List of slab reinforcements
        """
        reinforcement = []

        # slab_radius             = self.slab_diameter + self.wall_diameter / 2
        slab_radius             = self.wall_diameter + self.slab_diameter

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        # create the local shape for the x-z section
        shape_builder.AddPoints([(AllplanGeo.Point2D(-self.width / 2., 0.), self.wall_cover),
                                    (AllplanGeo.Point2D(self.width / 2., 0.), 0.),
                                    self.wall_cover])

        shape = shape_builder.CreateShape(self.slab_diameter, self.bending_roller, self.steel_grade, self.concrete_grade,
                                                AllplanReinf.BendingShapeType.LongitudinalBar)
           
        # place bars along axis X
        # count = math.ceil((self.length - 2 * self.wall_cover - self.slab_diameter) / self.slab_spacing) + 1
        placement1 = LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
            self.get_position_number(), shape,
            AllplanGeo.Point3D(0., -self.length / 2., self.base_thickness - self.slab_cover - self.wall_diameter - 2 * self.slab_diameter),
            AllplanGeo.Point3D(0., self.length / 2., self.base_thickness - self.slab_cover - self.wall_diameter - 2 * self.slab_diameter),
            self.wall_cover, self.wall_cover, self.slab_spacing)
                
        reinforcement.append(placement1)
                
        # now go the other direction
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        # create the local shape for the x-z section
        shape_builder.AddPoints([(AllplanGeo.Point2D(-self.length / 2., 0.), self.wall_cover),
                                    (AllplanGeo.Point2D(self.length / 2., 0.), 0.),
                                    self.wall_cover])

        shape = shape_builder.CreateShape(self.slab_diameter, self.bending_roller, self.steel_grade, self.concrete_grade,
                                                AllplanReinf.BendingShapeType.LongitudinalBar)
           
        # place bars along axis Y
        # count = math.ceil((self.width - 2 * self.wall_cover - self.slab_diameter) / self.slab_spacing) + 1
        placement1 = LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
            self.get_position_number(), shape,
            AllplanGeo.Point3D(0., -self.width / 2., self.base_thickness - self.slab_cover - self.wall_diameter - self.slab_diameter),
            AllplanGeo.Point3D(0., self.width / 2., self.base_thickness - self.slab_cover - self.wall_diameter - self.slab_diameter),
            self.wall_cover, self.wall_cover, self.slab_spacing)  
                
        transform_profile = AllplanGeo.Matrix3D()
        transform_profile.Rotation(AllplanGeo.Line3D(0, 0, 0, 0, 0, 1), AllplanGeo.Angle(0.5 * math.pi))
        placement1.Transform(transform_profile)           
                
        reinforcement.append(placement1)  

        return reinforcement

    def create_walls_reinforcements(self):
        """
        Create walls reinforcements

        Returns:
            List of wall reinforcements
        """
        reinforcement = []
        
        # vertical wall bars
        
        is_holed = False


        for hole in self.holes_list:
            if hole.hole_location == "Left" or hole.hole_location == "Right":
                is_holed = True

        # If holed then create vertical wall bars with cutted holes
        if is_holed:
            reinforcement.extend(self.create_holed_vertical_left_right_rebar())
        else:
            shape_builder = AllplanReinf.ReinforcementShapeBuilder()
            
            shape_builder.AddPoints([(AllplanGeo.Point2D(-self.width / 2., self.height), self.wall_thickness - self.wall_cover),
                                     (AllplanGeo.Point2D(-self.width / 2., 0), self.wall_thickness - self.wall_cover),
                                     (AllplanGeo.Point2D(self.width / 2., 0), self.base_thickness - self.wall_cover),
                                     (AllplanGeo.Point2D(self.width / 2., self.height), self.wall_thickness - self.wall_cover),
                                     self.wall_cover])
            
            shape = shape_builder.CreateShape(self.wall_diameter, self.bending_roller, self.steel_grade, self.concrete_grade,
                                              AllplanReinf.BendingShapeType.Freeform)
            
            placement1 = LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                        self.get_position_number(), shape,
                        AllplanGeo.Point3D(0., 0., 0.),
                        AllplanGeo.Point3D(0., 0., -self.length),
                        self.wall_cover, self.wall_cover, self.wall_spacing)
            
            transform_profile = AllplanGeo.Matrix3D()
            transform_profile.Rotation(AllplanGeo.Line3D(1,0,0,0,0,0), AllplanGeo.Angle(-.5 * math.pi))            
            transform_profile.Translate(AllplanGeo.Vector3D(0., -self.length / 2., 0.))
            placement1.Transform(transform_profile)            
            
            reinforcement.append(placement1)
            
        # other direction
        is_holed = False

        for hole in self.holes_list:
            if hole.hole_location == "Front" or hole.hole_location == "Back":
                is_holed = True
                
        # If holed then create vertical wall bars with cutted holes
        if is_holed:
            reinforcement.extend(self.create_holed_vertical_front_back_rebar())
        else:
            shape_builder = AllplanReinf.ReinforcementShapeBuilder()
            
            shape_builder.AddPoints([(AllplanGeo.Point2D(-self.length / 2., self.height), self.wall_thickness - self.wall_cover),
                                        (AllplanGeo.Point2D(-self.length / 2., 0), self.wall_thickness - self.wall_cover),
                                        (AllplanGeo.Point2D(self.length / 2., 0), self.base_thickness - self.wall_cover),
                                        (AllplanGeo.Point2D(self.length / 2., self.height), self.wall_thickness - self.wall_cover),
                                        self.wall_cover])
                    
            shape = shape_builder.CreateShape(self.wall_diameter, self.bending_roller, self.steel_grade, self.concrete_grade,
                                                AllplanReinf.BendingShapeType.Freeform)
                    
            placement1 = LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                        self.get_position_number(), shape,
                        AllplanGeo.Point3D(0., 0., 0.),
                        AllplanGeo.Point3D(0., 0., -self.width),
                        self.wall_cover, self.wall_cover, self.wall_spacing)

            transform_profile = AllplanGeo.Matrix3D()
            transform_profile.Rotation(AllplanGeo.Line3D(1,0,0,0,0,0), AllplanGeo.Angle(-.5 * math.pi))            
            transform_profile.Rotation(AllplanGeo.Line3D(0,0,0,0,0,1), AllplanGeo.Angle(-.5 * math.pi))            
            transform_profile.Translate(AllplanGeo.Vector3D( -self.width / 2. ,0., 0.))         
            placement1.Transform(transform_profile)            
                    
            reinforcement.append(placement1)
        
        # horizontal wall bars
            
        is_holed = False

        for hole in self.holes_list:
            if hole.hole_location == "Left" or hole.hole_location == "Right" or hole.hole_location == "Front":
                is_holed = True

        # If holed then create horizontal wall bars with cutted holes
        if is_holed:
            reinforcement.extend(self.create_holed_horizontal_front_rebar())
        else:
            shape_builder = AllplanReinf.ReinforcementShapeBuilder()
            # horizontal lap
            shape_builder.AddPoints([(AllplanGeo.Point2D(-self.width / 2., self.length / 2. + self.lap_length / 2.), 0),
                                        (AllplanGeo.Point2D(-self.width / 2., 0), self.wall_thickness - self.wall_cover - self.wall_diameter),
                                        (AllplanGeo.Point2D(self.width / 2., 0), self.wall_thickness - self.wall_cover - self.wall_diameter),
                                        (AllplanGeo.Point2D(self.width / 2., self.length / 2. + self.lap_length / 2.), self.wall_thickness - self.wall_cover - self.wall_diameter),
                                        0.])
            
            shape = shape_builder.CreateShape(self.wall_diameter, self.bending_roller, self.steel_grade, self.concrete_grade,
                                              AllplanReinf.BendingShapeType.Freeform)
            
            placement1 = LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                self.get_position_number(), shape,
                AllplanGeo.Point3D(0., 0., 0.),
                AllplanGeo.Point3D(0., 0., self.height),
                self.wall_cover, self.wall_cover, self.wall_spacing)
            
            transform_profile = AllplanGeo.Matrix3D()
            transform_profile.Translate(AllplanGeo.Vector3D(0., -self.length / 2., 0.))
            placement1.Transform(transform_profile)   
            reinforcement.append(placement1)

        # other direction
            
        is_holed = False

        for hole in self.holes_list:
            if hole.hole_location == "Left" or hole.hole_location == "Right" or hole.hole_location == "Back":
                is_holed = True
                
        # If holed then create horizontal wall bars with cutted holes
        if is_holed:
            reinforcement.extend(self.create_holed_horizontal_back_rebar())
        else:
            shape_builder = AllplanReinf.ReinforcementShapeBuilder()

            shape_builder.AddPoints([(AllplanGeo.Point2D(-self.width / 2., -self.length / 2. - self.lap_length / 2.), 0),
                                     (AllplanGeo.Point2D(-self.width / 2., 0), -(self.wall_thickness - self.wall_cover - self.wall_diameter)),
                                     (AllplanGeo.Point2D(self.width / 2., 0), -(self.wall_thickness - self.wall_cover - self.wall_diameter)),
                                     (AllplanGeo.Point2D(self.width / 2., -self.length / 2. - self.lap_length / 2.), -(self.wall_thickness - self.wall_cover - self.wall_diameter)),
                                      0.])
            
            shape = shape_builder.CreateShape(self.wall_diameter, self.bending_roller, self.steel_grade, self.concrete_grade,
                                              AllplanReinf.BendingShapeType.Freeform)
            
            placement1 = LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                self.get_position_number(), shape,
                AllplanGeo.Point3D(0., 0., 0.),
                AllplanGeo.Point3D(0., 0., self.height),
                self.wall_cover, self.wall_cover, self.wall_spacing)
            
            transform_profile = AllplanGeo.Matrix3D()
            transform_profile.Translate(AllplanGeo.Vector3D(0., self.length / 2., self.wall_diameter))
            placement1.Transform(transform_profile)   
            reinforcement.append(placement1)
         
        return reinforcement

    def create_holed_vertical_left_right_rebar(self):
        """
        Create U-shaped reinforcements that cover: left wall - slab - right wall. 

        Returns:
            List of reinforcements
        """

        reinforcement = []
        
        min_bar_length = self.min_rebar_size
        min_bar_offset = self.cover_to_hole
        # dummy placement to find count
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()
            
        shape_builder.AddPoints([(AllplanGeo.Point2D(-self.width / 2., self.height), self.wall_thickness - self.wall_cover),
                                 (AllplanGeo.Point2D(-self.width / 2., 0), self.wall_thickness - self.wall_cover),
                                 (AllplanGeo.Point2D(self.width / 2., 0), self.base_thickness - self.wall_cover),
                                 (AllplanGeo.Point2D(self.width / 2., self.height), self.wall_thickness - self.wall_cover),
                                 self.wall_cover])
            
        shape = shape_builder.CreateShape(self.wall_diameter, self.bending_roller, self.steel_grade, self.concrete_grade,
                                          AllplanReinf.BendingShapeType.Freeform)
            
        placement1 = LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                    1, shape,
                    AllplanGeo.Point3D(0., 0., 0.),
                    AllplanGeo.Point3D(0., 0., -self.length),
                    self.wall_cover, self.wall_cover, self.wall_spacing)   
            
        count = placement1.GetBarCount()
        
        #list of tuple (bar location, left wall holes list, right wall holes list)
        bars_holes_list = []

        # find first bar location
        if count % 2 == 0:
            first_bar = -(count / 2 - 0.5) * self.wall_spacing
        else:
            first_bar = -((count - 1) / 2) * self.wall_spacing

        current_bar_location = first_bar
            
        #skim through bars to fill list of tuples bars_holes_list
        for x in range(count): 

            left_holes = []
            right_holes = []
            
            for hole in self.holes_list:
                #check if intersects with left wall holes
                if hole.hole_location == "Left":
                    hole_start , hole_end = hole.get_horizontal_start_and_end(0, False)
                    if current_bar_location > hole_start - min_bar_offset and current_bar_location < hole_end + min_bar_offset:
                        left_holes.append(hole)
                #check if intersects with right wall holes
                if hole.hole_location == "Right":
                    hole_start , hole_end = hole.get_horizontal_start_and_end(0, False)
                    if current_bar_location > hole_start - min_bar_offset and current_bar_location < hole_end + min_bar_offset:
                        right_holes.append(hole)
            
            bars_holes_list.append((current_bar_location,left_holes,right_holes))
            current_bar_location = current_bar_location + self.wall_spacing

            #End of for cycle
        
        distance_from_hole = 0

        for bar_holes in bars_holes_list:
            
            transform_profile = AllplanGeo.Matrix3D()
            transform_profile.Rotation(AllplanGeo.Line3D(1,0,0,0,0,0), AllplanGeo.Angle(-.5 * math.pi))            
            transform_profile.Translate(AllplanGeo.Vector3D(0., bar_holes[0], 0.))

            # If for current bar there are no holes on each of the fragment
            if bar_holes[1] == [] and bar_holes[2] == []:
                shape_builder = AllplanReinf.ReinforcementShapeBuilder()
            
                shape_builder.AddPoints([(AllplanGeo.Point2D(-self.width / 2., self.height), self.wall_cover),
                                         (AllplanGeo.Point2D(-self.width / 2., 0), self.wall_thickness - self.wall_cover),
                                         (AllplanGeo.Point2D(self.width / 2., 0), self.base_thickness - self.wall_cover),
                                         (AllplanGeo.Point2D(self.width / 2., self.height), self.wall_thickness - self.wall_cover),
                                         self.wall_cover])
                    
                shape = shape_builder.CreateShape(self.wall_diameter, self.bending_roller, self.steel_grade, self.concrete_grade,
                                                  AllplanReinf.BendingShapeType.Freeform)
                    
                placement1 = LinearBarBuilder.create_linear_bar_placement_from_to_by_count(
                    self.get_position_number(), shape,
                    AllplanGeo.Point3D(0., 0., 0.),
                    AllplanGeo.Point3D(0., 0., -self.length),
                    0., 0., 1)
                    
                placement1.Transform(transform_profile)     
                    
                reinforcement.append(placement1)    
            else:
                #Left wall fragment
                #Create list of current bars defined by 2d-lines
                bar_lines_list = [AllplanGeo.Line2D(AllplanGeo.Point2D(-self.width / 2., self.height),
                                                    AllplanGeo.Point2D(-self.width / 2., 0))]

                for hole in bar_holes[1]:
                    hole_start , hole_end = hole.get_vertical_start_and_end(bar_holes[0] + self.wall_diameter, self.compensate_for_hole)
                    is_split = False
                    for i in range(len(bar_lines_list) - 1, -1, -1):
                        #If bar is inside hole => delete bar
                        if hole_start <= bar_lines_list[i].GetEndPoint().Y and hole_end >= bar_lines_list[i].GetStartPoint().Y:
                            bar_lines_list.pop(i)
                            continue
                        #If hole is inside => create two new bars
                        if hole_start > bar_lines_list[i].GetEndPoint().Y and hole_end < bar_lines_list[i].GetStartPoint().Y:
                            bar_lines_list.insert(i + 1, AllplanGeo.Line2D(AllplanGeo.Point2D(bar_lines_list[i].GetStartPoint().X , hole_start),
                                                                           AllplanGeo.Point2D(bar_lines_list[i].GetEndPoint().X   , bar_lines_list[i].GetEndPoint().Y)))
                            bar_lines_list[i].SetEndPoint(AllplanGeo.Point2D(bar_lines_list[i].GetEndPoint().X   , hole_end))
                            is_split = True
                            break
                    if not is_split:
                        for i in range(len(bar_lines_list)):
                            #If hole_start is inside => trim line start to the hole_start
                            if hole_start > bar_lines_list[i].GetEndPoint().Y and hole_start < bar_lines_list[i].GetStartPoint().Y:
                                bar_lines_list[i].SetStartPoint(AllplanGeo.Point2D(bar_lines_list[i].GetEndPoint().X   , hole_start))
                            #If hole_end is inside => trim line end to the hole_end
                            if hole_end > bar_lines_list[i].GetEndPoint().Y and hole_end < bar_lines_list[i].GetStartPoint().Y:
                                bar_lines_list[i].SetEndPoint(AllplanGeo.Point2D(bar_lines_list[i].GetEndPoint().X   , hole_end))
                        
                left_wall_last_line = bar_lines_list.pop(-1)
                #remove bars that are less than minimul bar length
                bar_lines_list = [bar_line for bar_line in bar_lines_list if not (abs(bar_line.GetStartPoint().Y - bar_line.GetEndPoint().Y) < min_bar_length)]

                for i in range(len(bar_lines_list)):
                    shape_builder = AllplanReinf.ReinforcementShapeBuilder()
            
                    start_cover = self.cover_to_hole
                    end_cover = self.cover_to_hole

                    if i == 0:
                        start_cover = self.wall_cover
                    if bar_lines_list[i].GetStartPoint().GetDistance(bar_lines_list[i].GetEndPoint()) - start_cover - end_cover <= min_bar_length + 1:
                        continue

                    shape_builder.AddPoints([(bar_lines_list[i].GetStartPoint(), start_cover),
                                             (bar_lines_list[i].GetEndPoint(), self.wall_thickness - self.wall_cover),
                                             end_cover])
                    
                    shape = shape_builder.CreateShape(self.wall_diameter, self.bending_roller, self.steel_grade, self.concrete_grade,
                                                      AllplanReinf.BendingShapeType.Freeform)
                    
                    placement1 = LinearBarBuilder.create_linear_bar_placement_from_to_by_count(
                        self.get_position_number(), shape,
                        AllplanGeo.Point3D(0., 0., 0.),
                        AllplanGeo.Point3D(0., 0., -self.length),
                        0., 0., 1)
                    
                    placement1.Transform(transform_profile)
                    
                    reinforcement.append(placement1)

                #Right wall fragment
                bar_lines_list = [AllplanGeo.Line2D(AllplanGeo.Point2D(self.width / 2., 0), AllplanGeo.Point2D(self.width / 2., self.height))]
                for hole in bar_holes[2]:
                    hole_start , hole_end = hole.get_vertical_start_and_end(bar_holes[0], self.compensate_for_hole)
                    is_split = False
                    for i in range(len(bar_lines_list) - 1, -1, -1):
                        #If bar is inside hole => delete bar
                        if hole_start <= bar_lines_list[i].GetStartPoint().Y and hole_end >= bar_lines_list[i].GetEndPoint().Y:
                            bar_lines_list.pop(i)
                            continue
                        #If hole is inside => create two new bars
                        if hole_start > bar_lines_list[i].GetStartPoint().Y and hole_end < bar_lines_list[i].GetEndPoint().Y:
                            bar_lines_list.insert(i + 1, AllplanGeo.Line2D(AllplanGeo.Point2D(bar_lines_list[i].GetStartPoint().X , hole_end),
                                                                           AllplanGeo.Point2D(bar_lines_list[i].GetEndPoint().X   , bar_lines_list[i].GetEndPoint().Y)))
                            bar_lines_list[i].SetEndPoint(AllplanGeo.Point2D(bar_lines_list[i].GetEndPoint().X , hole_start))
                            is_split = True
                            break
                    if not is_split:
                        for i in range(len(bar_lines_list)):
                            #If hole_start is inside=> trim line end to the hole_start
                            if hole_start > bar_lines_list[i].GetStartPoint().Y and hole_start < bar_lines_list[i].GetEndPoint().Y:
                                bar_lines_list[i].SetEndPoint(AllplanGeo.Point2D(bar_lines_list[i].GetEndPoint().X   , hole_start))
                            #If hole_end is inside => trim line start to the hole_end
                            if hole_end > bar_lines_list[i].GetStartPoint().Y and hole_end < bar_lines_list[i].GetEndPoint().Y:
                                bar_lines_list[i].SetStartPoint(AllplanGeo.Point2D(bar_lines_list[i].GetEndPoint().X   , hole_end))

                right_wall_first_line = bar_lines_list.pop(0)
                #remove bars that are less than minimul bar length
                bar_lines_list = [bar_line for bar_line in bar_lines_list if not (abs(bar_line.GetEndPoint().Y - bar_line.GetStartPoint().Y) < min_bar_length)]
                        
                for i in range(len(bar_lines_list)):
                    shape_builder = AllplanReinf.ReinforcementShapeBuilder()

                    start_cover = self.cover_to_hole
                    end_cover = self.cover_to_hole

                    if i == len(bar_lines_list) - 1:
                        end_cover = self.wall_cover
                    if bar_lines_list[i].GetStartPoint().GetDistance(bar_lines_list[i].GetEndPoint()) - start_cover - end_cover <= min_bar_length + 1:
                        continue
            
                    shape_builder.AddPoints([(bar_lines_list[i].GetStartPoint(), start_cover),
                                             (bar_lines_list[i].GetEndPoint(), self.wall_thickness - self.wall_cover),
                                             end_cover])
                    
                    shape = shape_builder.CreateShape(self.wall_diameter, self.bending_roller, self.steel_grade, self.concrete_grade,
                                                      AllplanReinf.BendingShapeType.Freeform)
                    
                    placement1 = LinearBarBuilder.create_linear_bar_placement_from_to_by_count(
                        self.get_position_number(), shape,
                        AllplanGeo.Point3D(0., 0., 0.),
                        AllplanGeo.Point3D(0., 0., -self.length),
                        0., 0., 1)
                    
                    placement1.Transform(transform_profile)
                    
                    reinforcement.append(placement1)
                
                #Base fragment
                shape_builder = AllplanReinf.ReinforcementShapeBuilder()

                start_cover = self.cover_to_hole
                end_cover = self.cover_to_hole
                if bar_holes[1] == []:
                    start_cover = self.wall_cover
                if bar_holes[2] == []:
                    end_cover = self.wall_cover

                first_pnt = left_wall_last_line.GetStartPoint()
                last_pnt = right_wall_first_line.GetEndPoint()
                
                if left_wall_last_line.GetStartPoint().GetDistance(left_wall_last_line.GetEndPoint()) < min_bar_length and \
                    right_wall_first_line.GetStartPoint().GetDistance(right_wall_first_line.GetEndPoint()) < min_bar_length:
                    start_cover = self.wall_cover
                    end_cover = self.wall_cover
                    shape_builder.AddPoints([(AllplanGeo.Point2D(-self.width / 2., 0), start_cover),
                                             (AllplanGeo.Point2D(self.width / 2., 0), self.base_thickness - self.wall_cover),
                                             end_cover])
                elif left_wall_last_line.GetStartPoint().GetDistance(left_wall_last_line.GetEndPoint()) < min_bar_length:
                    start_cover = self.wall_cover
                    shape_builder.AddPoints([(AllplanGeo.Point2D(-self.width / 2., 0), start_cover),
                                             (AllplanGeo.Point2D(self.width / 2., 0), self.base_thickness - self.wall_cover),
                                             (last_pnt, self.wall_thickness - self.wall_cover),
                                             end_cover])
                elif right_wall_first_line.GetStartPoint().GetDistance(right_wall_first_line.GetEndPoint()) < min_bar_length:
                    end_cover = self.wall_cover
                    shape_builder.AddPoints([(first_pnt, start_cover),
                                             (AllplanGeo.Point2D(-self.width / 2., 0), self.wall_thickness - self.wall_cover),
                                             (AllplanGeo.Point2D(self.width / 2., 0), self.base_thickness - self.wall_cover),
                                             end_cover])
                else:
                    shape_builder.AddPoints([(first_pnt, start_cover),
                                             (AllplanGeo.Point2D(-self.width / 2., 0), self.wall_thickness - self.wall_cover),
                                             (AllplanGeo.Point2D(self.width / 2., 0), self.base_thickness - self.wall_cover),
                                             (last_pnt, self.wall_thickness - self.wall_cover),
                                             end_cover])
                    
                shape = shape_builder.CreateShape(self.wall_diameter, self.bending_roller, self.steel_grade, self.concrete_grade,
                                                  AllplanReinf.BendingShapeType.Freeform)
                    
                placement1 = LinearBarBuilder.create_linear_bar_placement_from_to_by_count(
                    self.get_position_number(), shape,
                    AllplanGeo.Point3D(0., 0., 0.),
                    AllplanGeo.Point3D(0., 0., -self.length),
                    0., 0., 1)
                    
                placement1.Transform(transform_profile)            
                    
                reinforcement.append(placement1)     

        return reinforcement
    
    def create_holed_vertical_front_back_rebar(self):
        
        """
        Create U-shaped reinforcements that cover: Back wall - slab - Front wall. 

        Returns:
            List of reinforcements
        """

        reinforcement = []
        
        min_bar_length = self.min_rebar_size
        min_bar_offset = self.cover_to_hole
        # dummy placement to find count
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()
            
        shape_builder.AddPoints([(AllplanGeo.Point2D(-self.length / 2., self.height), self.wall_thickness - self.wall_cover),
                                 (AllplanGeo.Point2D(-self.length / 2., 0), self.wall_thickness - self.wall_cover),
                                 (AllplanGeo.Point2D(self.length / 2., 0), self.base_thickness - self.wall_cover - self.wall_diameter),
                                 (AllplanGeo.Point2D(self.length / 2., self.height), self.wall_thickness - self.wall_cover),
                                  self.wall_cover])
            
        shape = shape_builder.CreateShape(self.wall_diameter, self.bending_roller, self.steel_grade, self.concrete_grade,
                                          AllplanReinf.BendingShapeType.Freeform)
            
        placement1 = LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
            1, shape,
            AllplanGeo.Point3D(0., 0., 0.),
            AllplanGeo.Point3D(0., 0., -self.width),
            self.wall_cover, self.wall_cover, self.wall_spacing)           
            
        count = placement1.GetBarCount()
        
        #list of tuple (bar location, back wall holes list, front wall holes list)
        bars_holes_list = []

        # find first bar location
        if count % 2 == 0:
            first_bar = -(count / 2 - 0.5) * self.wall_spacing
        else:
            first_bar = -((count - 1) / 2) * self.wall_spacing

        current_bar_location = first_bar
            
        #skim through bars to fill list of tuples bars_holes_list
        for x in range(count): 

            back_holes = []
            front_holes = []
            
            for hole in self.holes_list:
                #check if intersects with back wall holes
                if hole.hole_location == "Back":
                    hole_start , hole_end = hole.get_horizontal_start_and_end(0, False)
                    if current_bar_location > hole_start - min_bar_offset and current_bar_location < hole_end + min_bar_offset:
                        back_holes.append(hole)
                #check if intersects with front wall holes
                if hole.hole_location == "Front":
                    hole_start , hole_end = hole.get_horizontal_start_and_end(0, False)
                    if current_bar_location > hole_start - min_bar_offset and current_bar_location < hole_end + min_bar_offset:
                        front_holes.append(hole)
            
            bars_holes_list.append((current_bar_location,back_holes,front_holes))
            current_bar_location = current_bar_location + self.wall_spacing

            #End of for cycle
        
        distance_from_hole = 0

        for bar_holes in bars_holes_list:
            
            transform_profile = AllplanGeo.Matrix3D()
            transform_profile.Rotation(AllplanGeo.Line3D(1,0,0,0,0,0), AllplanGeo.Angle(-.5 * math.pi))            
            transform_profile.Rotation(AllplanGeo.Line3D(0,0,0,0,0,1), AllplanGeo.Angle(-.5 * math.pi))            
            transform_profile.Translate(AllplanGeo.Vector3D(bar_holes[0], 0., 0.))  

            # If for current bar there are no holes on each of the fragment
            if bar_holes[1] == [] and bar_holes[2] == []:
                shape_builder = AllplanReinf.ReinforcementShapeBuilder()
            
                shape_builder.AddPoints([(AllplanGeo.Point2D(-self.length / 2., self.height), self.wall_thickness - self.wall_cover),
                                         (AllplanGeo.Point2D(-self.length / 2., 0), self.wall_thickness - self.wall_cover),
                                         (AllplanGeo.Point2D(self.length / 2., 0), self.base_thickness - self.wall_cover - self.wall_diameter),
                                         (AllplanGeo.Point2D(self.length / 2., self.height), self.wall_thickness - self.wall_cover),
                                          self.wall_cover])
                    
                shape = shape_builder.CreateShape(self.wall_diameter, self.bending_roller, self.steel_grade, self.concrete_grade,
                                                  AllplanReinf.BendingShapeType.Freeform)
                    
                placement1 = LinearBarBuilder.create_linear_bar_placement_from_to_by_count(
                    self.get_position_number(), shape,
                    AllplanGeo.Point3D(0., 0., 0.),
                    AllplanGeo.Point3D(0., 0., -self.width),
                    0., 0., 1)
                    
                placement1.Transform(transform_profile)     
                    
                reinforcement.append(placement1)    
            else:
                #Back wall fragment
                #Create list of current bars defined by 2d-lines
                bar_lines_list = [AllplanGeo.Line2D(AllplanGeo.Point2D(-self.length / 2., self.height),
                                                    AllplanGeo.Point2D(-self.length / 2., 0))]

                for hole in bar_holes[1]:
                    hole_start , hole_end = hole.get_vertical_start_and_end(bar_holes[0] + self.wall_diameter, self.compensate_for_hole)
                    is_split = False
                    for i in range(len(bar_lines_list) - 1, -1, -1):
                        #If bar is inside hole => delete bar
                        if hole_start <= bar_lines_list[i].GetEndPoint().Y and hole_end >= bar_lines_list[i].GetStartPoint().Y:
                            bar_lines_list.pop(i)
                            continue
                        #If hole is inside => create two new bars
                        if hole_start > bar_lines_list[i].GetEndPoint().Y and hole_end < bar_lines_list[i].GetStartPoint().Y:
                            bar_lines_list.insert(i + 1, AllplanGeo.Line2D(AllplanGeo.Point2D(bar_lines_list[i].GetStartPoint().X , hole_start),
                                                                           AllplanGeo.Point2D(bar_lines_list[i].GetEndPoint().X   , bar_lines_list[i].GetEndPoint().Y)))
                            bar_lines_list[i].SetEndPoint(AllplanGeo.Point2D(bar_lines_list[i].GetEndPoint().X   , hole_end))
                            is_split = True
                            break
                    if not is_split:
                        for i in range(len(bar_lines_list)):
                            #If hole_start is inside => trim line start to the hole_start
                            if hole_start > bar_lines_list[i].GetEndPoint().Y and hole_start < bar_lines_list[i].GetStartPoint().Y:
                                bar_lines_list[i].SetStartPoint(AllplanGeo.Point2D(bar_lines_list[i].GetEndPoint().X   , hole_start))
                            #If hole_end is inside => trim line end to the hole_end
                            if hole_end > bar_lines_list[i].GetEndPoint().Y and hole_end < bar_lines_list[i].GetStartPoint().Y:
                                bar_lines_list[i].SetEndPoint(AllplanGeo.Point2D(bar_lines_list[i].GetEndPoint().X   , hole_end))
                        
                back_wall_last_line = bar_lines_list.pop(-1)
                #remove bars that are less than minimul bar length
                bar_lines_list = [bar_line for bar_line in bar_lines_list if not (abs(bar_line.GetStartPoint().Y - bar_line.GetEndPoint().Y) < min_bar_length)]

                for i in range(len(bar_lines_list)):
                    shape_builder = AllplanReinf.ReinforcementShapeBuilder()
            
                    start_cover = self.cover_to_hole
                    end_cover = self.cover_to_hole

                    if i == 0:
                        start_cover = self.wall_cover
                    if bar_lines_list[i].GetStartPoint().GetDistance(bar_lines_list[i].GetEndPoint()) - start_cover - end_cover <= min_bar_length + 1:
                        continue

                    shape_builder.AddPoints([(bar_lines_list[i].GetStartPoint(), start_cover),
                                             (bar_lines_list[i].GetEndPoint(), self.wall_thickness - self.wall_cover),
                                             end_cover])
                    
                    shape = shape_builder.CreateShape(self.wall_diameter, self.bending_roller, self.steel_grade, self.concrete_grade,
                                                      AllplanReinf.BendingShapeType.Freeform)
                    
                    placement1 = LinearBarBuilder.create_linear_bar_placement_from_to_by_count(
                        self.get_position_number(), shape,
                        AllplanGeo.Point3D(0., 0., 0.),
                        AllplanGeo.Point3D(0., 0., -self.width),
                        0., 0., 1)
                    
                    placement1.Transform(transform_profile)
                    
                    reinforcement.append(placement1)

                #Front wall fragment
                bar_lines_list = [AllplanGeo.Line2D(AllplanGeo.Point2D(self.length / 2., 0), AllplanGeo.Point2D(self.length / 2., self.height))]
                for hole in bar_holes[2]:
                    hole_start , hole_end = hole.get_vertical_start_and_end(bar_holes[0], self.compensate_for_hole)
                    is_split = False
                    for i in range(len(bar_lines_list) - 1, -1, -1):
                        #If bar is inside hole => delete bar
                        if hole_start <= bar_lines_list[i].GetStartPoint().Y and hole_end >= bar_lines_list[i].GetEndPoint().Y:
                            bar_lines_list.pop(i)
                            continue
                        #If hole is inside => create two new bars
                        if hole_start > bar_lines_list[i].GetStartPoint().Y and hole_end < bar_lines_list[i].GetEndPoint().Y:
                            bar_lines_list.insert(i + 1, AllplanGeo.Line2D(AllplanGeo.Point2D(bar_lines_list[i].GetStartPoint().X , hole_end),
                                                                           AllplanGeo.Point2D(bar_lines_list[i].GetEndPoint().X   , bar_lines_list[i].GetEndPoint().Y)))
                            bar_lines_list[i].SetEndPoint(AllplanGeo.Point2D(bar_lines_list[i].GetEndPoint().X , hole_start))
                            is_split = True
                            break
                    if not is_split:
                        for i in range(len(bar_lines_list)):
                            #If hole_start is inside => trim line end to the hole_start
                            if hole_start > bar_lines_list[i].GetStartPoint().Y and hole_start < bar_lines_list[i].GetEndPoint().Y:
                                bar_lines_list[i].SetEndPoint(AllplanGeo.Point2D(bar_lines_list[i].GetEndPoint().X   , hole_start))
                            #If hole_end is inside => trim line start to the hole_end
                            if hole_end > bar_lines_list[i].GetStartPoint().Y and hole_end < bar_lines_list[i].GetEndPoint().Y:
                                bar_lines_list[i].SetStartPoint(AllplanGeo.Point2D(bar_lines_list[i].GetEndPoint().X   , hole_end))

                front_wall_first_line = bar_lines_list.pop(0)
                #remove bars that are less than minimul bar length
                bar_lines_list = [bar_line for bar_line in bar_lines_list if not (abs(bar_line.GetEndPoint().Y - bar_line.GetStartPoint().Y) < min_bar_length)]
                        
                for i in range(len(bar_lines_list)):
                    shape_builder = AllplanReinf.ReinforcementShapeBuilder()

                    start_cover = self.cover_to_hole
                    end_cover = self.cover_to_hole

                    if i == len(bar_lines_list) - 1:
                        end_cover = self.wall_cover
                    if bar_lines_list[i].GetStartPoint().GetDistance(bar_lines_list[i].GetEndPoint()) - start_cover - end_cover <= min_bar_length + 1:
                        continue
            
                    shape_builder.AddPoints([(bar_lines_list[i].GetStartPoint(), start_cover),
                                             (bar_lines_list[i].GetEndPoint(), self.wall_thickness - self.wall_cover),
                                             end_cover])
                    
                    shape = shape_builder.CreateShape(self.wall_diameter, self.bending_roller, self.steel_grade, self.concrete_grade,
                                                      AllplanReinf.BendingShapeType.Freeform)
                    
                    placement1 = LinearBarBuilder.create_linear_bar_placement_from_to_by_count(
                        self.get_position_number(), shape,
                        AllplanGeo.Point3D(0., 0., 0.),
                        AllplanGeo.Point3D(0., 0., -self.width),
                        0., 0., 1)
                    
                    placement1.Transform(transform_profile)
                    
                    reinforcement.append(placement1)
                
                #Base fragment
                shape_builder = AllplanReinf.ReinforcementShapeBuilder()

                start_cover = self.cover_to_hole
                end_cover = self.cover_to_hole
                if bar_holes[1] == []:
                    start_cover = self.wall_cover
                if bar_holes[2] == []:
                    end_cover = self.wall_cover

                first_pnt = back_wall_last_line.GetStartPoint()
                last_pnt = front_wall_first_line.GetEndPoint()
                
                if back_wall_last_line.GetStartPoint().GetDistance(back_wall_last_line.GetEndPoint()) < min_bar_length and \
                    front_wall_first_line.GetStartPoint().GetDistance(front_wall_first_line.GetEndPoint()) < min_bar_length:
                    start_cover = self.wall_cover
                    end_cover = self.wall_cover
                    shape_builder.AddPoints([(AllplanGeo.Point2D(-self.length / 2., 0), start_cover),
                                             (AllplanGeo.Point2D(self.length / 2., 0), self.base_thickness - self.wall_cover),
                                             end_cover])
                elif back_wall_last_line.GetStartPoint().GetDistance(back_wall_last_line.GetEndPoint()) < min_bar_length:
                    start_cover = self.wall_cover
                    shape_builder.AddPoints([(AllplanGeo.Point2D(-self.length / 2., 0), start_cover),
                                             (AllplanGeo.Point2D(self.length / 2., 0), self.base_thickness - self.wall_cover),
                                             (last_pnt, self.wall_thickness - self.wall_cover),
                                             end_cover])
                elif front_wall_first_line.GetStartPoint().GetDistance(front_wall_first_line.GetEndPoint()) < min_bar_length:
                    end_cover = self.wall_cover
                    shape_builder.AddPoints([(first_pnt, start_cover),
                                             (AllplanGeo.Point2D(-self.length / 2., 0), self.wall_thickness - self.wall_cover),
                                             (AllplanGeo.Point2D(self.length / 2., 0), self.base_thickness - self.wall_cover),
                                             end_cover])
                else:
                    shape_builder.AddPoints([(first_pnt, start_cover),
                                             (AllplanGeo.Point2D(-self.length / 2., 0), self.wall_thickness - self.wall_cover),
                                             (AllplanGeo.Point2D(self.length / 2., 0), self.base_thickness - self.wall_cover),
                                             (last_pnt, self.wall_thickness - self.wall_cover),
                                             end_cover])
                    
                shape = shape_builder.CreateShape(self.wall_diameter, self.bending_roller, self.steel_grade, self.concrete_grade,
                                                  AllplanReinf.BendingShapeType.Freeform)
                    
                placement1 = LinearBarBuilder.create_linear_bar_placement_from_to_by_count(
                    self.get_position_number(), shape,
                    AllplanGeo.Point3D(0., 0., 0.),
                    AllplanGeo.Point3D(0., 0., -self.width),
                    0., 0., 1)
                    
                placement1.Transform(transform_profile)            
                    
                reinforcement.append(placement1)     

        return reinforcement

    def create_holed_horizontal_front_rebar(self):
        """
        Create U-shaped reinforcements that cover: left wall - front wall - right wall. 

        Returns:
            List of reinforcements
        """

        reinforcement = []
        
        min_bar_length = self.min_rebar_size
        min_bar_offset = self.cover_to_hole
        # dummy placement to find count
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()
            
        shape_builder.AddPoints([(AllplanGeo.Point2D(-self.width / 2., self.length / 2. + self.lap_length / 2.), 0),
                                 (AllplanGeo.Point2D(-self.width / 2., 0), self.wall_thickness - self.wall_cover - self.wall_diameter),
                                 (AllplanGeo.Point2D(self.width / 2., 0), self.wall_thickness - self.wall_cover - self.wall_diameter),
                                 (AllplanGeo.Point2D(self.width / 2., self.length / 2. + self.lap_length / 2.), self.wall_thickness - self.wall_cover - self.wall_diameter),
                                  0.])
            
        shape = shape_builder.CreateShape(self.wall_diameter, self.bending_roller, self.steel_grade, self.concrete_grade,
                                              AllplanReinf.BendingShapeType.Freeform)
            
        placement1 = LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
            1, shape,
            AllplanGeo.Point3D(0., 0., 0.),
            AllplanGeo.Point3D(0., 0., self.height),
            self.wall_cover, self.wall_cover, self.wall_spacing) 
            
        count = placement1.GetBarCount()
        
        #list of tuple (bar location, left wall holes list, right wall holes list, front wall holes list)
        bars_holes_list = []
        # find first bar location
        current_bar_location = (self.height - (count - 1) * self.wall_spacing) / 2.
            
        #skim through bars to fill list of tuples bars_holes_list
        for x in range(count): 

            left_holes = []
            right_holes = []
            front_holes = []
            
            for hole in self.holes_list:
                #check if intersects with left wall holes
                if hole.hole_location == "Left":
                    hole_start , hole_end = hole.get_vertical_start_and_end(0, False)
                    if current_bar_location > hole_start - min_bar_offset and current_bar_location < hole_end + min_bar_offset:
                        left_holes.append(hole)
                #check if intersects with right wall holes
                if hole.hole_location == "Right":
                    hole_start , hole_end = hole.get_vertical_start_and_end(0, False)
                    if current_bar_location > hole_start - min_bar_offset and current_bar_location < hole_end + min_bar_offset:
                        right_holes.append(hole)
                #check if intersects with Front wall holes
                if hole.hole_location == "Front":
                    hole_start , hole_end = hole.get_vertical_start_and_end(0, False)
                    if current_bar_location > hole_start - min_bar_offset and current_bar_location < hole_end + min_bar_offset:
                        front_holes.append(hole)
            
            bars_holes_list.append((current_bar_location,left_holes,right_holes,front_holes))
            current_bar_location = current_bar_location + self.wall_spacing

            #End of for inner cycle
        #End of for outer cycle

        for bar_holes in bars_holes_list:

            # If for current bar there are no holes on each of the fragment
            if bar_holes[1] == [] and bar_holes[2] == [] and bar_holes[3] == []:
                shape_builder = AllplanReinf.ReinforcementShapeBuilder()
                    
                shape_builder.AddPoints([(AllplanGeo.Point2D(-self.width / 2., self.lap_length / 2.), 0),
                                         (AllplanGeo.Point2D(-self.width / 2., -self.length / 2.), self.wall_thickness - self.wall_cover - self.wall_diameter),
                                         (AllplanGeo.Point2D(self.width / 2., -self.length / 2.), self.wall_thickness - self.wall_cover - self.wall_diameter),
                                         (AllplanGeo.Point2D(self.width / 2., self.lap_length / 2.), self.wall_thickness - self.wall_cover - self.wall_diameter),
                                          0.])

                shape = shape_builder.CreateShape(self.wall_diameter, self.bending_roller, self.steel_grade, self.concrete_grade,
                                                  AllplanReinf.BendingShapeType.Freeform)
                    
                placement1 = LinearBarBuilder.create_linear_bar_placement_from_to_by_count(
                    self.get_position_number(), shape,
                    AllplanGeo.Point3D(0., 0., bar_holes[0]),
                    AllplanGeo.Point3D(0., 0., self.height),
                    0., 0., 1)

                reinforcement.append(placement1)    
            else:
                #Left wall fragment
                #Create list of current bars defined by 2d-lines
                bar_lines_list = [AllplanGeo.Line2D(AllplanGeo.Point2D(-self.width / 2., self.lap_length / 2.),
                                                    AllplanGeo.Point2D(-self.width / 2., -self.length / 2.))]
                
                for hole in bar_holes[1]:
                    hole_start , hole_end = hole.get_horizontal_start_and_end(bar_holes[0], self.compensate_for_hole)
                    is_split = False
                    for i in range(len(bar_lines_list) - 1, -1, -1):
                        #If bar is inside hole => delete bar
                        if hole_start <= bar_lines_list[i].GetEndPoint().Y and hole_end >= bar_lines_list[i].GetStartPoint().Y:
                            bar_lines_list.pop(i)
                            continue
                        #If hole is inside => create two new bars
                        if hole_start > bar_lines_list[i].GetEndPoint().Y and hole_end < bar_lines_list[i].GetStartPoint().Y:
                            bar_lines_list.insert(i + 1, AllplanGeo.Line2D(AllplanGeo.Point2D(bar_lines_list[i].GetStartPoint().X , hole_start),
                                                                           AllplanGeo.Point2D(bar_lines_list[i].GetEndPoint().X   , bar_lines_list[i].GetEndPoint().Y)))
                            bar_lines_list[i].SetEndPoint(AllplanGeo.Point2D(bar_lines_list[i].GetEndPoint().X   , hole_end))
                            is_split = True
                            break
                    if not is_split:
                        for i in range(len(bar_lines_list)):
                            #If hole_start is inside => trim line start to the hole_start
                            if hole_start > bar_lines_list[i].GetEndPoint().Y and hole_start < bar_lines_list[i].GetStartPoint().Y:
                                bar_lines_list[i].SetStartPoint(AllplanGeo.Point2D(bar_lines_list[i].GetEndPoint().X   , hole_start))
                            #If hole_end is inside => trim line end to the hole_end
                            if hole_end > bar_lines_list[i].GetEndPoint().Y and hole_end < bar_lines_list[i].GetStartPoint().Y:
                                bar_lines_list[i].SetEndPoint(AllplanGeo.Point2D(bar_lines_list[i].GetEndPoint().X   , hole_end))
                            
                left_wall_last_line = bar_lines_list.pop(-1)
                #remove bars that are less than minimul bar length
                bar_lines_list = [bar_line for bar_line in bar_lines_list if not (abs(bar_line.GetStartPoint().Y - bar_line.GetEndPoint().Y) < min_bar_length)]
                #remove bars that are cut on leg(?)
                bar_lines_list = [bar_line for bar_line in bar_lines_list if not (bar_line.GetEndPoint().Y > 0)]

                for i in range(len(bar_lines_list)):
                    shape_builder = AllplanReinf.ReinforcementShapeBuilder()
            
                    start_cover = self.cover_to_hole
                    end_cover = self.cover_to_hole

                    if bar_lines_list[i].GetStartPoint().Y == self.lap_length / 2.:
                        start_cover = 0.
                    if bar_lines_list[i].GetStartPoint().GetDistance(bar_lines_list[i].GetEndPoint()) - start_cover - end_cover <= min_bar_length + 1:
                        continue

                    shape_builder.AddPoints([(bar_lines_list[i].GetStartPoint(), start_cover),
                                             (bar_lines_list[i].GetEndPoint(), self.wall_thickness - self.wall_cover - self.wall_diameter),
                                             end_cover])
                    
                    shape = shape_builder.CreateShape(self.wall_diameter, self.bending_roller, self.steel_grade, self.concrete_grade,
                                                      AllplanReinf.BendingShapeType.Freeform)
                    
                    placement1 = LinearBarBuilder.create_linear_bar_placement_from_to_by_count(
                        self.get_position_number(), shape,
                        AllplanGeo.Point3D(0., 0., bar_holes[0]),
                        AllplanGeo.Point3D(0., 0., self.height),
                        0., 0., 1)
                    
                    reinforcement.append(placement1)

                #Right wall fragment
                bar_lines_list = [AllplanGeo.Line2D(AllplanGeo.Point2D(self.width / 2., -self.length / 2.), AllplanGeo.Point2D(self.width / 2., self.lap_length / 2.))]
                for hole in bar_holes[2]:
                    hole_start , hole_end = hole.get_horizontal_start_and_end(bar_holes[0], self.compensate_for_hole)
                    is_split = False
                    for i in range(len(bar_lines_list) - 1, -1, -1):
                        #If bar is inside hole => delete bar
                        if hole_start <= bar_lines_list[i].GetStartPoint().Y and hole_end >= bar_lines_list[i].GetEndPoint().Y:
                            bar_lines_list.pop(i)
                            continue
                        #If hole is inside => create two new bars
                        if hole_start > bar_lines_list[i].GetStartPoint().Y and hole_end < bar_lines_list[i].GetEndPoint().Y:
                            bar_lines_list.insert(i + 1, AllplanGeo.Line2D(AllplanGeo.Point2D(bar_lines_list[i].GetStartPoint().X , hole_end),
                                                                           AllplanGeo.Point2D(bar_lines_list[i].GetEndPoint().X   , bar_lines_list[i].GetEndPoint().Y)))
                            bar_lines_list[i].SetEndPoint(AllplanGeo.Point2D(bar_lines_list[i].GetEndPoint().X , hole_start))
                            is_split = True
                            break
                    if not is_split:
                        for i in range(len(bar_lines_list)):
                            #If hole_start is inside=> trim line end to the hole_start
                            if hole_start > bar_lines_list[i].GetStartPoint().Y and hole_start < bar_lines_list[i].GetEndPoint().Y:
                                bar_lines_list[i].SetEndPoint(AllplanGeo.Point2D(bar_lines_list[i].GetEndPoint().X   , hole_start))
                            #If hole_end is inside => trim line start to the hole_end
                            if hole_end > bar_lines_list[i].GetStartPoint().Y and hole_end < bar_lines_list[i].GetEndPoint().Y:
                                bar_lines_list[i].SetStartPoint(AllplanGeo.Point2D(bar_lines_list[i].GetEndPoint().X   , hole_end))
                            
                right_wall_first_line = bar_lines_list.pop(0)
                #remove bars that are less than minimul bar length
                bar_lines_list = [bar_line for bar_line in bar_lines_list if not (abs(bar_line.GetEndPoint().Y - bar_line.GetStartPoint().Y) < min_bar_length)]
                #remove bars that are cut on leg(?)
                bar_lines_list = [bar_line for bar_line in bar_lines_list if not (bar_line.GetStartPoint().Y > 0)]
                        
                for i in range(len(bar_lines_list)):
                    shape_builder = AllplanReinf.ReinforcementShapeBuilder()

                    start_cover = self.cover_to_hole
                    end_cover = self.cover_to_hole

                    if bar_lines_list[i].GetEndPoint().Y == self.lap_length / 2.:
                        end_cover = 0
                    if bar_lines_list[i].GetStartPoint().GetDistance(bar_lines_list[i].GetEndPoint()) - start_cover - end_cover <= min_bar_length + 1:
                        continue
            
                    shape_builder.AddPoints([(bar_lines_list[i].GetStartPoint(), start_cover),
                                             (bar_lines_list[i].GetEndPoint(), self.wall_thickness - self.wall_cover - self.wall_diameter),
                                             end_cover])
                    
                    shape = shape_builder.CreateShape(self.wall_diameter, self.bending_roller, self.steel_grade, self.concrete_grade,
                                                      AllplanReinf.BendingShapeType.Freeform)
                    
                    placement1 = LinearBarBuilder.create_linear_bar_placement_from_to_by_count(
                                self.get_position_number(), shape,
                                AllplanGeo.Point3D(0., 0., bar_holes[0]),
                                AllplanGeo.Point3D(0., 0., self.height),
                                0., 0., 1)
                    reinforcement.append(placement1)
                
                #Front fragment
                bar_lines_list = [AllplanGeo.Line2D(AllplanGeo.Point2D(-self.width / 2., -self.length / 2.), AllplanGeo.Point2D(self.width / 2., -self.length / 2.))]
                for hole in bar_holes[3]:
                    hole_start , hole_end = hole.get_horizontal_start_and_end(bar_holes[0], self.compensate_for_hole)
                    is_split = False
                    for i in range(len(bar_lines_list) - 1, -1, -1):
                        #If bar is inside hole => delete bar
                        if hole_start <= bar_lines_list[i].GetStartPoint().X and hole_end >= bar_lines_list[i].GetEndPoint().X:
                            bar_lines_list.pop(i)
                            continue
                        #If hole is inside => create two new bars
                        if hole_start > bar_lines_list[i].GetStartPoint().X and hole_end < bar_lines_list[i].GetEndPoint().X:
                            bar_lines_list.insert(i + 1, AllplanGeo.Line2D(AllplanGeo.Point2D(hole_end ,                          bar_lines_list[i].GetStartPoint().Y),
                                                                           AllplanGeo.Point2D(bar_lines_list[i].GetEndPoint().X   , bar_lines_list[i].GetEndPoint().Y)))
                            bar_lines_list[i].SetEndPoint(AllplanGeo.Point2D(hole_start , bar_lines_list[i].GetEndPoint().Y))
                            is_split = True
                            break
                    if not is_split:
                        for i in range(len(bar_lines_list)):
                            #If hole_start is inside => trim line end to the hole_start
                            if hole_start > bar_lines_list[i].GetStartPoint().X and hole_start < bar_lines_list[i].GetEndPoint().X:
                                bar_lines_list[i].SetEndPoint(AllplanGeo.Point2D(hole_start   ,bar_lines_list[i].GetEndPoint().Y))
                            #If hole_end is inside => trim line start to the hole_end
                            if hole_end > bar_lines_list[i].GetStartPoint().X and hole_end < bar_lines_list[i].GetEndPoint().X:
                                bar_lines_list[i].SetStartPoint(AllplanGeo.Point2D(hole_end , bar_lines_list[i].GetEndPoint().Y))
                front_wall_first_line = None
                front_wall_last_line = None
                #If in front it is only one bar line
                if len(bar_lines_list) == 1:
                    shape_builder = AllplanReinf.ReinforcementShapeBuilder()

                    start_cover = self.cover_to_hole
                    end_cover = self.cover_to_hole
                    if left_wall_last_line.GetStartPoint().Y == self.lap_length / 2.:
                        start_cover = 0
                    if right_wall_first_line.GetEndPoint().Y == self.lap_length / 2.:
                        end_cover = 0

                    left_wall_last_line_distance = left_wall_last_line.GetStartPoint().GetDistance(left_wall_last_line.GetEndPoint())
                    right_wall_first_line_distance = right_wall_first_line.GetStartPoint().GetDistance(right_wall_first_line.GetEndPoint())

                    first_pnt = left_wall_last_line.GetStartPoint()
                    last_pnt = right_wall_first_line.GetEndPoint()

                    if left_wall_last_line_distance < min_bar_length and \
                        right_wall_first_line_distance < min_bar_length:
                        start_cover = self.wall_cover
                        end_cover = self.wall_cover
                        shape_builder.AddPoints([(AllplanGeo.Point2D(-self.width / 2., -self.length / 2.), start_cover),
                                                 (AllplanGeo.Point2D(self.width / 2., -self.length / 2.), self.wall_thickness - self.wall_cover - self.wall_diameter),
                                                 end_cover])
                    elif left_wall_last_line_distance < min_bar_length:
                        start_cover = self.wall_cover
                        shape_builder.AddPoints([(AllplanGeo.Point2D(-self.width / 2., -self.length / 2.), start_cover),
                                                 (AllplanGeo.Point2D(self.width / 2., -self.length / 2.), self.wall_thickness - self.wall_cover - self.wall_diameter),
                                                 (last_pnt, self.wall_thickness - self.wall_cover),
                                                 end_cover])
                    elif right_wall_first_line_distance < min_bar_length:
                        end_cover = self.wall_cover
                        shape_builder.AddPoints([(first_pnt, start_cover),
                                                 (AllplanGeo.Point2D(-self.width / 2., -self.length / 2.), self.wall_thickness - self.wall_cover - self.wall_diameter),
                                                 (AllplanGeo.Point2D(self.width / 2., -self.length / 2.), self.wall_thickness - self.wall_cover - self.wall_diameter),
                                                 end_cover])
                    else:
                        shape_builder.AddPoints([(first_pnt, start_cover),
                                                 (AllplanGeo.Point2D(-self.width / 2., -self.length / 2.), self.wall_thickness - self.wall_cover - self.wall_diameter),
                                                 (AllplanGeo.Point2D(self.width / 2., -self.length / 2.), self.wall_thickness - self.wall_cover - self.wall_diameter),
                                                 (last_pnt, self.wall_thickness - self.wall_cover - self.wall_diameter),
                                                 end_cover])

                    shape = shape_builder.CreateShape(self.wall_diameter, self.bending_roller, self.steel_grade, self.concrete_grade,
                                                      AllplanReinf.BendingShapeType.Freeform)
                    
                    placement1 = LinearBarBuilder.create_linear_bar_placement_from_to_by_count(
                                self.get_position_number(), shape,
                                AllplanGeo.Point3D(0., 0., bar_holes[0]),
                                AllplanGeo.Point3D(0., 0., self.height),
                                0., 0., 1)
                    
                    reinforcement.append(placement1)
                #if in front there are more than 1 bar line
                elif len(bar_lines_list) >= 2:
                    front_wall_first_line = bar_lines_list.pop(0)
                    front_wall_last_line = bar_lines_list.pop(-1)
                    #remove bars that are less than minimul bar length
                    bar_lines_list = [bar_line for bar_line in bar_lines_list if not (abs(bar_line.GetEndPoint().X - bar_line.GetStartPoint().X) < min_bar_length)]
                        
                    for i in range(len(bar_lines_list)):
                        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

                        start_cover = self.cover_to_hole
                        end_cover = self.cover_to_hole
                        if bar_lines_list[i].GetStartPoint().GetDistance(bar_lines_list[i].GetEndPoint()) - start_cover - end_cover <= min_bar_length + 1:
                            continue
            
                        shape_builder.AddPoints([(bar_lines_list[i].GetStartPoint(), start_cover),
                                                 (bar_lines_list[i].GetEndPoint(), self.wall_thickness - self.wall_cover - self.wall_diameter),
                                                 end_cover])
                    
                        shape = shape_builder.CreateShape(self.wall_diameter, self.bending_roller, self.steel_grade, self.concrete_grade,
                                                          AllplanReinf.BendingShapeType.Freeform)
                    
                        placement1 = LinearBarBuilder.create_linear_bar_placement_from_to_by_count(
                                    self.get_position_number(), shape,
                                    AllplanGeo.Point3D(0., 0., bar_holes[0]),
                                    AllplanGeo.Point3D(0., 0., self.height),
                                    0., 0., 1)
                    
                        reinforcement.append(placement1)

                    #Corner reinforcements
                    #first corner
                    shape_builder = AllplanReinf.ReinforcementShapeBuilder()

                    start_cover = self.cover_to_hole
                    end_cover = self.cover_to_hole
                    
                    if left_wall_last_line.GetStartPoint().Y == self.lap_length / 2.:
                        start_cover = 0

                    left_wall_last_line_distance = left_wall_last_line.GetStartPoint().GetDistance(left_wall_last_line.GetEndPoint())
                    front_wall_first_line_distance = front_wall_first_line.GetStartPoint().GetDistance(front_wall_first_line.GetEndPoint())
                    
                    first_pnt = left_wall_last_line.GetStartPoint()
                    last_pnt = front_wall_first_line.GetEndPoint()
                
                    if left_wall_last_line_distance < min_bar_length and \
                        front_wall_first_line_distance < min_bar_length:
                        print("corner bar deleted")
                    else:
                        if left_wall_last_line_distance < min_bar_length:
                            start_cover = self.wall_cover
                            shape_builder.AddPoints([(AllplanGeo.Point2D(-self.width / 2., -self.length / 2.), start_cover),
                                                     (last_pnt, self.wall_thickness - self.wall_cover),
                                                     end_cover])
                        elif front_wall_first_line_distance < min_bar_length:
                            end_cover = self.wall_cover
                            shape_builder.AddPoints([(first_pnt, start_cover),
                                                     (AllplanGeo.Point2D(-self.width / 2., -self.length / 2.), self.wall_thickness - self.wall_cover - self.wall_diameter),
                                                     end_cover])
                        else:
                            shape_builder.AddPoints([(first_pnt, start_cover),
                                                    (AllplanGeo.Point2D(-self.width / 2., -self.length / 2.), self.wall_thickness - self.wall_cover - self.wall_diameter),
                                                    (last_pnt, self.wall_thickness - self.wall_cover - self.wall_diameter),
                                                    end_cover])

                        shape = shape_builder.CreateShape(self.wall_diameter, self.bending_roller, self.steel_grade, self.concrete_grade,
                                                          AllplanReinf.BendingShapeType.Freeform)
                    
                        placement1 = LinearBarBuilder.create_linear_bar_placement_from_to_by_count(
                                    self.get_position_number(), shape,
                                    AllplanGeo.Point3D(0., 0., bar_holes[0]),
                                    AllplanGeo.Point3D(0., 0., self.height),
                                    0., 0., 1)
                    
                        reinforcement.append(placement1)  
                    #second corner
                    shape_builder = AllplanReinf.ReinforcementShapeBuilder()

                    start_cover = self.cover_to_hole
                    end_cover = self.cover_to_hole

                    if right_wall_first_line.GetEndPoint().Y == self.lap_length / 2.:
                        end_cover = 0
                    
                    front_wall_last_line_distance = front_wall_last_line.GetStartPoint().GetDistance(front_wall_last_line.GetEndPoint())
                    right_wall_first_line_distance = right_wall_first_line.GetStartPoint().GetDistance(right_wall_first_line.GetEndPoint())
                    print(front_wall_last_line_distance)
                    print(right_wall_first_line_distance)

                    first_pnt = front_wall_last_line.GetStartPoint()
                    last_pnt = right_wall_first_line.GetEndPoint()
                
                    if front_wall_last_line_distance < min_bar_length and \
                        right_wall_first_line_distance < min_bar_length:
                        print("corner bar deleted")
                    else:
                        if front_wall_last_line_distance < min_bar_length:
                            start_cover = self.wall_cover
                            shape_builder.AddPoints([(AllplanGeo.Point2D(self.width / 2., -self.length / 2.), start_cover),
                                                     (last_pnt, self.wall_thickness - self.wall_cover - self.wall_diameter),
                                                     end_cover])
                        elif right_wall_first_line_distance < min_bar_length:
                            end_cover = self.wall_cover
                            shape_builder.AddPoints([(first_pnt, start_cover),
                                                     (AllplanGeo.Point2D(self.width / 2., -self.length / 2.), self.wall_thickness - self.wall_cover - self.wall_diameter),
                                                     end_cover])
                        else:
                            shape_builder.AddPoints([(first_pnt, start_cover),
                                                    (AllplanGeo.Point2D(self.width / 2., -self.length / 2.), self.wall_thickness - self.wall_cover - self.wall_diameter),
                                                    (last_pnt, self.wall_thickness - self.wall_cover - self.wall_diameter),
                                                    end_cover])
                    
                        shape = shape_builder.CreateShape(self.wall_diameter, self.bending_roller, self.steel_grade, self.concrete_grade,
                                                          AllplanReinf.BendingShapeType.Freeform)
                    
                        placement1 = LinearBarBuilder.create_linear_bar_placement_from_to_by_count(
                                    self.get_position_number(), shape,
                                    AllplanGeo.Point3D(0., 0., bar_holes[0]),
                                    AllplanGeo.Point3D(0., 0., self.height),
                                    0., 0., 1)
                    
                        reinforcement.append(placement1)    

        return reinforcement

    def create_holed_horizontal_back_rebar(self):
        
        """
        Create U-shaped reinforcements that cover: left wall - back wall - right wall. 

        Returns:
            List of reinforcements
        """

        reinforcement = []
        
        min_bar_length = self.min_rebar_size
        min_bar_offset = self.cover_to_hole
        # dummy placement to find count
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()
            
        shape_builder.AddPoints([(AllplanGeo.Point2D(self.width / 2., -self.lap_length / 2.), 0),
                                    (AllplanGeo.Point2D(self.width / 2., self.length / 2.), self.wall_thickness - self.wall_cover - self.wall_diameter),
                                    (AllplanGeo.Point2D(-self.width / 2., self.length / 2.), self.wall_thickness - self.wall_cover - self.wall_diameter),
                                    (AllplanGeo.Point2D(-self.width / 2., -self.lap_length / 2.), self.wall_thickness - self.wall_cover - self.wall_diameter),
                                    0.])
            
        shape = shape_builder.CreateShape(self.wall_diameter, self.bending_roller, self.steel_grade, self.concrete_grade,
                                              AllplanReinf.BendingShapeType.Freeform)
            
        placement1 = LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
            1, shape,
            AllplanGeo.Point3D(0., 0., 0.),
            AllplanGeo.Point3D(0., 0., self.height),
            self.wall_cover, self.wall_cover, self.wall_spacing) 
            
        count = placement1.GetBarCount()
        
        #list of tuple (bar location, left wall holes list, right wall holes list, back wall holes list)
        bars_holes_list = []
        # find first bar location
        # current_bar_location = (self.height - (count - 1) * self.wall_spacing) / 2. + self.wall_diameter / 2.
        current_bar_location = (self.height - (count - 1) * self.wall_spacing) / 2. + self.wall_diameter

        #skim through bars to fill list of tuples bars_holes_list
        for x in range(count): 

            left_holes = []
            right_holes = []
            back_holes = []
            
            for hole in self.holes_list:
                #check if intersects with left wall holes
                if hole.hole_location == "Left":
                    hole_start , hole_end = hole.get_vertical_start_and_end(0, False)
                    if current_bar_location > hole_start - min_bar_offset and current_bar_location < hole_end + min_bar_offset:
                        left_holes.append(hole)
                #check if intersects with right wall holes
                if hole.hole_location == "Right":
                    hole_start , hole_end = hole.get_vertical_start_and_end(0, False)
                    if current_bar_location > hole_start - min_bar_offset and current_bar_location < hole_end + min_bar_offset:
                        right_holes.append(hole)
                #check if intersects with back wall holes
                if hole.hole_location == "Back":
                    hole_start , hole_end = hole.get_vertical_start_and_end(0, False)
                    if current_bar_location > hole_start - min_bar_offset and current_bar_location < hole_end + min_bar_offset:
                        back_holes.append(hole)
            
            bars_holes_list.append((current_bar_location,left_holes,right_holes,back_holes))
            current_bar_location = current_bar_location + self.wall_spacing

            #End of for inner cycle
        #End of for outer cycle

        for bar_holes in bars_holes_list:

            # If for current bar there are no holes on each of the fragment
            if bar_holes[1] == [] and bar_holes[2] == [] and bar_holes[3] == []:
                shape_builder = AllplanReinf.ReinforcementShapeBuilder()
                    
                shape_builder.AddPoints([(AllplanGeo.Point2D(-self.width / 2., -self.lap_length / 2.), 0),
                                         (AllplanGeo.Point2D(-self.width / 2., self.length / 2.), -(self.wall_thickness - self.wall_cover - self.wall_diameter)),
                                         (AllplanGeo.Point2D(self.width / 2., self.length / 2.), -(self.wall_thickness - self.wall_cover - self.wall_diameter)),
                                         (AllplanGeo.Point2D(self.width / 2., -self.lap_length / 2.), -(self.wall_thickness - self.wall_cover - self.wall_diameter)),
                                          0.])

                shape = shape_builder.CreateShape(self.wall_diameter, self.bending_roller, self.steel_grade, self.concrete_grade,
                                                  AllplanReinf.BendingShapeType.Freeform)
                    
                placement1 = LinearBarBuilder.create_linear_bar_placement_from_to_by_count(
                    self.get_position_number(), shape,
                    AllplanGeo.Point3D(0., 0., bar_holes[0]),
                    AllplanGeo.Point3D(0., 0., self.height),
                    0., 0., 1)

                reinforcement.append(placement1)    
            else:
                #Left wall fragment
                #Create list of current bars defined by 2d-lines
                bar_lines_list = [AllplanGeo.Line2D(AllplanGeo.Point2D(-self.width / 2., self.length / 2.),
                                                    AllplanGeo.Point2D(-self.width / 2., -self.lap_length / 2.))]
                
                for hole in bar_holes[1]:
                    hole_start , hole_end = hole.get_horizontal_start_and_end(bar_holes[0], self.compensate_for_hole)
                    is_split = False
                    for i in range(len(bar_lines_list) - 1, -1, -1):
                        #If bar is inside hole => delete bar
                        if hole_start <= bar_lines_list[i].GetEndPoint().Y and hole_end >= bar_lines_list[i].GetStartPoint().Y:
                            bar_lines_list.pop(i)
                            continue
                        #If hole is inside => create two new bars
                        if hole_start > bar_lines_list[i].GetEndPoint().Y and hole_end < bar_lines_list[i].GetStartPoint().Y:
                            bar_lines_list.insert(i + 1, AllplanGeo.Line2D(AllplanGeo.Point2D(bar_lines_list[i].GetStartPoint().X , hole_start),
                                                                           AllplanGeo.Point2D(bar_lines_list[i].GetEndPoint().X   , bar_lines_list[i].GetEndPoint().Y)))
                            bar_lines_list[i].SetEndPoint(AllplanGeo.Point2D(bar_lines_list[i].GetEndPoint().X   , hole_end))
                            is_split = True
                            break
                    if not is_split:
                        for i in range(len(bar_lines_list)):
                            #If hole_start is inside => trim line start to the hole_start
                            if hole_start > bar_lines_list[i].GetEndPoint().Y and hole_start < bar_lines_list[i].GetStartPoint().Y:
                                bar_lines_list[i].SetStartPoint(AllplanGeo.Point2D(bar_lines_list[i].GetEndPoint().X   , hole_start))
                            #If hole_end is inside => trim line end to the hole_end
                            if hole_end > bar_lines_list[i].GetEndPoint().Y and hole_end < bar_lines_list[i].GetStartPoint().Y:
                                bar_lines_list[i].SetEndPoint(AllplanGeo.Point2D(bar_lines_list[i].GetEndPoint().X   , hole_end))
                            
                left_wall_first_line = bar_lines_list.pop(0)
                #remove bars that are less than minimul bar length
                bar_lines_list = [bar_line for bar_line in bar_lines_list if not (abs(bar_line.GetStartPoint().Y - bar_line.GetEndPoint().Y) < min_bar_length)]
                #remove bars that are cut on leg(?)
                bar_lines_list = [bar_line for bar_line in bar_lines_list if not (bar_line.GetStartPoint().Y < 0)]

                for i in range(len(bar_lines_list)):
                    shape_builder = AllplanReinf.ReinforcementShapeBuilder()
            
                    start_cover = self.cover_to_hole
                    end_cover = self.cover_to_hole
                    
                    if bar_lines_list[i].GetEndPoint().Y == -self.lap_length / 2.:
                        end_cover = 0
                    if bar_lines_list[i].GetStartPoint().GetDistance(bar_lines_list[i].GetEndPoint()) - start_cover - end_cover <= min_bar_length + 1:
                        continue

                    shape_builder.AddPoints([(bar_lines_list[i].GetStartPoint(), start_cover),
                                             (bar_lines_list[i].GetEndPoint(), self.wall_thickness - self.wall_cover - self.wall_diameter),
                                             end_cover])
                    
                    shape = shape_builder.CreateShape(self.wall_diameter, self.bending_roller, self.steel_grade, self.concrete_grade,
                                                      AllplanReinf.BendingShapeType.Freeform)
                    
                    placement1 = LinearBarBuilder.create_linear_bar_placement_from_to_by_count(
                        self.get_position_number(), shape,
                        AllplanGeo.Point3D(0., 0., bar_holes[0]),
                        AllplanGeo.Point3D(0., 0., self.height),
                        0., 0., 1)
                    
                    reinforcement.append(placement1)
                
                #Right wall fragment
                #Create list of current bars defined by 2d-lines
                bar_lines_list = [AllplanGeo.Line2D(AllplanGeo.Point2D(self.width / 2., -self.lap_length / 2.), 
                                                    AllplanGeo.Point2D(self.width / 2., self.length / 2.))]
                for hole in bar_holes[2]:
                    hole_start , hole_end = hole.get_horizontal_start_and_end(bar_holes[0], self.compensate_for_hole)
                    is_split = False
                    for i in range(len(bar_lines_list) - 1, -1, -1):
                        #If bar is inside hole => delete bar
                        if hole_start <= bar_lines_list[i].GetStartPoint().Y and hole_end >= bar_lines_list[i].GetEndPoint().Y:
                            bar_lines_list.pop(i)
                            continue
                        #If hole is inside => create two new bars
                        if hole_start > bar_lines_list[i].GetStartPoint().Y and hole_end < bar_lines_list[i].GetEndPoint().Y:
                            bar_lines_list.insert(i + 1, AllplanGeo.Line2D(AllplanGeo.Point2D(bar_lines_list[i].GetStartPoint().X , hole_end),
                                                                           AllplanGeo.Point2D(bar_lines_list[i].GetEndPoint().X   , bar_lines_list[i].GetEndPoint().Y)))
                            bar_lines_list[i].SetEndPoint(AllplanGeo.Point2D(bar_lines_list[i].GetEndPoint().X , hole_start))
                            is_split = True
                            break
                    if not is_split:
                        for i in range(len(bar_lines_list)):
                            #If hole_start is inside => trim line end to the hole_start
                            if hole_start > bar_lines_list[i].GetStartPoint().Y and hole_start < bar_lines_list[i].GetEndPoint().Y:
                                bar_lines_list[i].SetEndPoint(AllplanGeo.Point2D(bar_lines_list[i].GetEndPoint().X   , hole_start))
                            #If hole_end is inside => trim line start to the hole_end
                            if hole_end > bar_lines_list[i].GetStartPoint().Y and hole_end < bar_lines_list[i].GetEndPoint().Y:
                                bar_lines_list[i].SetStartPoint(AllplanGeo.Point2D(bar_lines_list[i].GetEndPoint().X   , hole_end))
                            
                right_wall_last_line = bar_lines_list.pop(-1)
                #remove bars that are less than minimul bar length
                bar_lines_list = [bar_line for bar_line in bar_lines_list if not (abs(bar_line.GetEndPoint().Y - bar_line.GetStartPoint().Y) < min_bar_length)]
                #remove bars that are cut on leg(?)
                bar_lines_list = [bar_line for bar_line in bar_lines_list if not (bar_line.GetEndPoint().Y < 0)]
                        
                for i in range(len(bar_lines_list)):
                    shape_builder = AllplanReinf.ReinforcementShapeBuilder()

                    start_cover = self.cover_to_hole
                    end_cover = self.cover_to_hole
                    
                    if bar_lines_list[i].GetStartPoint().Y == -self.lap_length / 2.:
                        start_cover = 0.
                    if bar_lines_list[i].GetStartPoint().GetDistance(bar_lines_list[i].GetEndPoint()) - start_cover - end_cover <= min_bar_length + 1:
                        continue
            
                    shape_builder.AddPoints([(bar_lines_list[i].GetStartPoint(), start_cover),
                                             (bar_lines_list[i].GetEndPoint(), self.wall_thickness - self.wall_cover - self.wall_diameter),
                                             end_cover])
                    
                    shape = shape_builder.CreateShape(self.wall_diameter, self.bending_roller, self.steel_grade, self.concrete_grade,
                                                      AllplanReinf.BendingShapeType.Freeform)
                    
                    placement1 = LinearBarBuilder.create_linear_bar_placement_from_to_by_count(
                                self.get_position_number(), shape,
                                AllplanGeo.Point3D(0., 0., bar_holes[0]),
                                AllplanGeo.Point3D(0., 0., self.height),
                                0., 0., 1)
                    reinforcement.append(placement1)
                
                #Back fragment
                bar_lines_list = [AllplanGeo.Line2D(AllplanGeo.Point2D(self.width / 2., self.length / 2.), AllplanGeo.Point2D(-self.width / 2., self.length / 2.))]
                for hole in bar_holes[3]:
                    hole_start , hole_end = hole.get_horizontal_start_and_end(bar_holes[0], self.compensate_for_hole)
                    is_split = False
                    for i in range(len(bar_lines_list) - 1, -1, -1):
                        #If bar is inside hole => delete bar
                        if hole_start <= bar_lines_list[i].GetEndPoint().X and hole_end >= bar_lines_list[i].GetStartPoint().X:
                            bar_lines_list.pop(i)
                            continue
                        #If hole is inside => create two new bars
                        if hole_start > bar_lines_list[i].GetEndPoint().X and hole_end < bar_lines_list[i].GetStartPoint().X:
                            bar_lines_list.insert(i + 1, AllplanGeo.Line2D(AllplanGeo.Point2D(hole_start ,                          bar_lines_list[i].GetEndPoint().Y),
                                                                           AllplanGeo.Point2D(bar_lines_list[i].GetEndPoint().X   , bar_lines_list[i].GetEndPoint().Y)))
                            bar_lines_list[i].SetEndPoint(AllplanGeo.Point2D(hole_end , bar_lines_list[i].GetEndPoint().Y))
                            is_split = True
                            break
                    if not is_split:
                        for i in range(len(bar_lines_list)):
                            #If hole_start is inside => trim line end to the hole_start
                            if hole_start > bar_lines_list[i].GetEndPoint().X and hole_start < bar_lines_list[i].GetStartPoint().X:
                                bar_lines_list[i].SetStartPoint(AllplanGeo.Point2D(hole_start   ,bar_lines_list[i].GetEndPoint().Y))
                            #If hole_end is inside => trim line start to the hole_end
                            if hole_end > bar_lines_list[i].GetEndPoint().X and hole_end < bar_lines_list[i].GetStartPoint().X:
                                bar_lines_list[i].SetEndPoint(AllplanGeo.Point2D(hole_end , bar_lines_list[i].GetEndPoint().Y))
                back_wall_first_line = None
                back_wall_last_line = None
                #If in back it is only one bar line
                if len(bar_lines_list) == 1:
                    shape_builder = AllplanReinf.ReinforcementShapeBuilder()

                    start_cover = self.cover_to_hole
                    end_cover = self.cover_to_hole
                    if right_wall_last_line.GetStartPoint().Y == -self.lap_length / 2.:
                        start_cover = 0
                    if left_wall_first_line.GetEndPoint().Y == -self.lap_length / 2.:
                        end_cover = 0
                        
                    right_wall_last_line_distance = right_wall_last_line.GetStartPoint().GetDistance(right_wall_last_line.GetEndPoint())
                    left_wall_first_line_distance = left_wall_first_line.GetStartPoint().GetDistance(left_wall_first_line.GetEndPoint())

                    first_pnt = right_wall_last_line.GetStartPoint()
                    last_pnt = left_wall_first_line.GetEndPoint()

                    if right_wall_last_line_distance < min_bar_length and \
                        left_wall_first_line_distance < min_bar_length:
                        start_cover = self.wall_cover
                        end_cover = self.wall_cover
                        shape_builder.AddPoints([(AllplanGeo.Point2D(self.width / 2., self.length / 2.), start_cover),
                                                 (AllplanGeo.Point2D(-self.width / 2., self.length / 2.), self.wall_thickness - self.wall_cover - self.wall_diameter),
                                                 end_cover])
                    elif right_wall_last_line_distance < min_bar_length:
                        start_cover = self.wall_cover
                        shape_builder.AddPoints([(AllplanGeo.Point2D(self.width / 2., self.length / 2.), start_cover),
                                                 (AllplanGeo.Point2D(-self.width / 2., self.length / 2.), self.wall_thickness - self.wall_cover - self.wall_diameter),
                                                 (last_pnt, self.wall_thickness - self.wall_cover - self.wall_diameter),
                                                 end_cover])
                    elif left_wall_first_line_distance < min_bar_length:
                        end_cover = self.wall_cover
                        shape_builder.AddPoints([(first_pnt, start_cover),
                                                 (AllplanGeo.Point2D(self.width / 2., self.length / 2.), self.wall_thickness - self.wall_cover - self.wall_diameter),
                                                 (AllplanGeo.Point2D(-self.width / 2., self.length / 2.), self.wall_thickness - self.wall_cover - self.wall_diameter),
                                                 end_cover])
                    else:
                        shape_builder.AddPoints([(first_pnt, start_cover),
                                                 (AllplanGeo.Point2D(self.width / 2., self.length / 2.), self.wall_thickness - self.wall_cover - self.wall_diameter),
                                                 (AllplanGeo.Point2D(-self.width / 2., self.length / 2.), self.wall_thickness - self.wall_cover - self.wall_diameter),
                                                 (last_pnt, self.wall_thickness - self.wall_cover - self.wall_diameter),
                                                 end_cover])
                    
                    shape = shape_builder.CreateShape(self.wall_diameter, self.bending_roller, self.steel_grade, self.concrete_grade,
                                                      AllplanReinf.BendingShapeType.Freeform)
                    
                    placement1 = LinearBarBuilder.create_linear_bar_placement_from_to_by_count(
                                self.get_position_number(), shape,
                                AllplanGeo.Point3D(0., 0., bar_holes[0]),
                                AllplanGeo.Point3D(0., 0., self.height),
                                0., 0., 1)
                    
                    reinforcement.append(placement1)
                #if in back there are more than 1 bar line
                elif len(bar_lines_list) >= 2:
                    back_wall_first_line = bar_lines_list.pop(0)
                    back_wall_last_line = bar_lines_list.pop(-1)
                    #remove bars that are less than minimul bar length
                    bar_lines_list = [bar_line for bar_line in bar_lines_list if not (abs(bar_line.GetEndPoint().X - bar_line.GetStartPoint().X) < min_bar_length)]
                        
                    for i in range(len(bar_lines_list)):
                        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

                        start_cover = self.cover_to_hole
                        end_cover = self.cover_to_hole
                        if bar_lines_list[i].GetStartPoint().GetDistance(bar_lines_list[i].GetEndPoint()) - start_cover - end_cover <= min_bar_length + 1:
                            continue
            
                        shape_builder.AddPoints([(bar_lines_list[i].GetStartPoint(), start_cover),
                                                 (bar_lines_list[i].GetEndPoint(), self.wall_thickness - self.wall_cover - self.wall_diameter),
                                                 end_cover])
                    
                        shape = shape_builder.CreateShape(self.wall_diameter, self.bending_roller, self.steel_grade, self.concrete_grade,
                                                          AllplanReinf.BendingShapeType.Freeform)
                    
                        placement1 = LinearBarBuilder.create_linear_bar_placement_from_to_by_count(
                                    self.get_position_number(), shape,
                                    AllplanGeo.Point3D(0., 0., bar_holes[0] + self.wall_diameter),
                                    AllplanGeo.Point3D(0., 0., self.height),
                                    0., 0., 1)
                    
                        reinforcement.append(placement1)
                        
                    shape_builder.AddPoints([(AllplanGeo.Point2D(self.width / 2., -self.lap_length / 2.), 0),
                                             (AllplanGeo.Point2D(self.width / 2., self.length / 2.), self.wall_thickness - self.wall_cover - self.wall_diameter),
                                             (AllplanGeo.Point2D(-self.width / 2., self.length / 2.), self.wall_thickness - self.wall_cover - self.wall_diameter),
                                             (AllplanGeo.Point2D(-self.width / 2., -self.lap_length / 2.), self.wall_thickness - self.wall_cover - self.wall_diameter),
                                              0.])
                    #Corner reinforcements
                    #first corner(left back)
                    shape_builder = AllplanReinf.ReinforcementShapeBuilder()

                    start_cover = self.cover_to_hole
                    end_cover = self.cover_to_hole
                    if left_wall_first_line.GetEndPoint().Y == -self.lap_length / 2.:
                        end_cover = 0
                        
                    back_wall_last_line_distance = back_wall_last_line.GetStartPoint().GetDistance(back_wall_last_line.GetEndPoint())
                    left_wall_first_line_distance = left_wall_first_line.GetStartPoint().GetDistance(left_wall_first_line.GetEndPoint())
                    
                    first_pnt = back_wall_last_line.GetStartPoint()
                    last_pnt = left_wall_first_line.GetEndPoint()
                
                    if back_wall_last_line_distance < min_bar_length and \
                        left_wall_first_line_distance < min_bar_length:
                        print("corner bar deleted")
                    else:
                        if back_wall_last_line_distance < min_bar_length:
                            start_cover = self.wall_cover
                            shape_builder.AddPoints([(AllplanGeo.Point2D(-self.width / 2., self.length / 2.), start_cover),
                                                     (last_pnt, self.wall_thickness - self.wall_cover - self.wall_diameter),
                                                     end_cover])
                        elif left_wall_first_line_distance < min_bar_length:
                            end_cover = self.wall_cover
                            shape_builder.AddPoints([(first_pnt, start_cover),
                                                     (AllplanGeo.Point2D(-self.width / 2., self.length / 2.), self.wall_thickness - self.wall_cover - self.wall_diameter),
                                                     end_cover])
                        else:
                            shape_builder.AddPoints([(first_pnt, start_cover),
                                                    (AllplanGeo.Point2D(-self.width / 2., self.length / 2.), self.wall_thickness - self.wall_cover - self.wall_diameter),
                                                    (last_pnt, self.wall_thickness - self.wall_cover - self.wall_diameter),
                                                    end_cover])
                    
                    shape = shape_builder.CreateShape(self.wall_diameter, self.bending_roller, self.steel_grade, self.concrete_grade,
                                                      AllplanReinf.BendingShapeType.Freeform)
                    
                    placement1 = LinearBarBuilder.create_linear_bar_placement_from_to_by_count(
                                self.get_position_number(), shape,
                                AllplanGeo.Point3D(0., 0., bar_holes[0]),
                                AllplanGeo.Point3D(0., 0., self.height),
                                0., 0., 1)
                    
                    reinforcement.append(placement1)  
                    #second corner(right-back)
                    shape_builder = AllplanReinf.ReinforcementShapeBuilder()

                    start_cover = self.cover_to_hole
                    end_cover = self.cover_to_hole
                    if right_wall_last_line.GetStartPoint().Y == -self.lap_length / 2.:
                        start_cover = 0
                        
                    right_wall_last_line_distance = right_wall_last_line.GetStartPoint().GetDistance(right_wall_last_line.GetEndPoint())
                    back_wall_first_line_distance = back_wall_first_line.GetStartPoint().GetDistance(back_wall_first_line.GetEndPoint())
                    
                    first_pnt = right_wall_last_line.GetStartPoint()
                    last_pnt = back_wall_first_line.GetEndPoint()
                
                    if right_wall_last_line_distance < min_bar_length and \
                        back_wall_first_line_distance < min_bar_length:
                        print("corner bar deleted")
                    else:
                        if right_wall_last_line_distance < min_bar_length:
                            start_cover = self.wall_cover
                            shape_builder.AddPoints([(AllplanGeo.Point2D(self.width / 2., self.length / 2.), start_cover),
                                                     (last_pnt, self.wall_thickness - self.wall_cover),
                                                     end_cover])
                        elif back_wall_first_line_distance < min_bar_length:
                            end_cover = self.wall_cover
                            shape_builder.AddPoints([(first_pnt, start_cover),
                                                     (AllplanGeo.Point2D(self.width / 2., self.length / 2.), self.wall_thickness - self.wall_cover - self.wall_diameter),
                                                     end_cover])
                        else:
                            shape_builder.AddPoints([(first_pnt, start_cover),
                                                    (AllplanGeo.Point2D(self.width / 2., self.length / 2.), self.wall_thickness - self.wall_cover - self.wall_diameter),
                                                    (last_pnt, self.wall_thickness - self.wall_cover - self.wall_diameter),
                                                    end_cover])
                    

                    shape = shape_builder.CreateShape(self.wall_diameter, self.bending_roller, self.steel_grade, self.concrete_grade,
                                                      AllplanReinf.BendingShapeType.Freeform)
                    
                    placement1 = LinearBarBuilder.create_linear_bar_placement_from_to_by_count(
                                self.get_position_number(), shape,
                                AllplanGeo.Point3D(0., 0., bar_holes[0]),
                                AllplanGeo.Point3D(0., 0., self.height),
                                0., 0., 1)
                    
                    reinforcement.append(placement1)    

        return reinforcement

    def create_lifters(self):
        """
        Create the lifters

        Returns:
            LibraryElements list
        """
        library_elements = []
        
        # place inserts in base
        if self.lifter_path.find(":") == -1:
            self.lifter_path = AllplanSettings.AllplanPaths.GetUsrPath() + self.lifter_path

        lifter_offset_x  = self.width / 2. - self.lifter_edge_distance
        lifter_offset_y  = self.length / 2. - self.lifter_edge_distance
            
        transform_profile = AllplanGeo.Matrix3D()
        transform_profile.SetTranslation(AllplanGeo.Vector3D(lifter_offset_x, lifter_offset_y, self.base_thickness))

        lib_ele_prop = AllplanBasisElements.LibraryElementProperties(self.lifter_fixture.GetPath(), self.lifter_fixture.GetGroup(), self.lifter_fixture.GetElement(),
                                                                     AllplanBasisElements.LibraryElementType.eFixture, transform_profile)
        library_elements.append(AllplanBasisElements.LibraryElement(lib_ele_prop))
            
        transform_profile.Translate(AllplanGeo.Vector3D(0., -2 * lifter_offset_y, 0.))
        lib_ele_prop = AllplanBasisElements.LibraryElementProperties(self.lifter_fixture.GetPath(), self.lifter_fixture.GetGroup(), self.lifter_fixture.GetElement(),
                                                                     AllplanBasisElements.LibraryElementType.eFixture, transform_profile)
        library_elements.append(AllplanBasisElements.LibraryElement(lib_ele_prop))

        transform_profile.Translate(AllplanGeo.Vector3D(-2 * lifter_offset_x, 0., 0.))
        lib_ele_prop = AllplanBasisElements.LibraryElementProperties(self.lifter_fixture.GetPath(), self.lifter_fixture.GetGroup(), self.lifter_fixture.GetElement(),
                                                                     AllplanBasisElements.LibraryElementType.eFixture, transform_profile)
        library_elements.append(AllplanBasisElements.LibraryElement(lib_ele_prop))

        transform_profile.Translate(AllplanGeo.Vector3D(0., 2 * lifter_offset_y, 0.))
        lib_ele_prop = AllplanBasisElements.LibraryElementProperties(self.lifter_fixture.GetPath(), self.lifter_fixture.GetGroup(), self.lifter_fixture.GetElement(),
                                                                     AllplanBasisElements.LibraryElementType.eFixture, transform_profile)
        library_elements.append(AllplanBasisElements.LibraryElement(lib_ele_prop))

        return library_elements

    def create_handles(self):
        """
        Create the handles

        Returns:
            list of handles
        """
        # create handles
        handle_list = []
        
        handle1 = HandleProperties("HeightHandle",
                           AllplanGeo.Point3D(-self.width / 2., -self.length / 2., self.height),
                           AllplanGeo.Point3D(-self.width / 2., -self.length / 2., 0.),
                           [("height", HandleDirection.z_dir)],
                           HandleDirection.z_dir,
                           True)
        handle_list.append(handle1)
        
        handle1 = HandleProperties("WidthHandle",
                           AllplanGeo.Point3D(self.width / 2., 0., 0.),
                           AllplanGeo.Point3D(0., 0., 0.),
                           [("width", HandleDirection.x_dir)],
                           HandleDirection.x_dir,
                           True, 2.)
        handle_list.append(handle1)
        
        handle1 = HandleProperties("LengthHandle",
                           AllplanGeo.Point3D(0., self.length / 2., 0.),
                           AllplanGeo.Point3D(0., 0., 0.),
                           [("length", HandleDirection.y_dir)],
                           HandleDirection.y_dir,
                           True, 2.)
        handle_list.append(handle1)
        
        #if hole_diameter > 0.:
        #    handle1 = HandleProperties("HoleUpHandle",
        #                       AllplanGeo.Point3D(self.hole_offset_horizontal, -self.length / 2., self.hole_up + self.base_thickness),
        #                       AllplanGeo.Point3D(self.hole_offset_horizontal, -self.length / 2., self.base_thickness),
        #                       [("hole_up", HandleDirection.z_dir)],
        #                       HandleDirection.z_dir,
        #                       True)
        #    self.handle_list.append(handle1)            
            
        #    handle1 = HandleProperties("HorizontalOffsetHandle",
        #                       AllplanGeo.Point3D(self.hole_offset_horizontal, -self.length / 2., self.hole_up + self.base_thickness + self.hole_radius),
        #                       AllplanGeo.Point3D(0., -self.length / 2., self.base_thickness),
        #                       [("hole_offset_horizontal", HandleDirection.x_dir)],
        #                       HandleDirection.x_dir,
        #                       True)
        #    self.handle_list.append(handle1)
        return handle_list

    def create_python_part(self):
        """
        Create the Python Part
        """
        views = [View2D3D (self.model_ele_list)]
        
        # self.attr_list.append(AllplanBaseElements.AttributeDouble(2002, volume / 28316850))

        pythonpart = PythonPart ("Frank",
                                parameter_list     = self.build_ele.get_params_list(),
                                hash_value         = self.build_ele.get_hash(),
                                python_file        = self.build_ele.pyp_file_name,
                                views              = views,
                                matrix             = AllplanGeo.Matrix3D(),
                                common_props       = None,
                                reinforcement      = self.reinf_ele_list,
                                attribute_list     = self.attr_list,
                                library_elements   = self.library_ele_list
                                )
        
        self.model_ele_list = pythonpart.create()

    def get_position_number(self):
        """
        get unique position number for reinforcement

        return: int - position number
        """
        if self.bar_pos:
            self.bar_pos += 1
            return self.bar_pos
        else:
            self.bar_pos = AllplanReinf.ReinforcementUtil.GetNextBarPositionNumber(self.document)
            return self.bar_pos


class Hole():
    """
    Definition of class Hole
    """

    def __init__(self, data, zloh):
        """
        Initialisation of class Hole

        Args:
            data : hole data 
            zloh : zloh object 
        """

        self.geometry               = None
        self.zloh                   = zloh

        self.hole_type              = data["hole_type"]
        self.hole_diameter          = data["hole_diameter"]
        self.hole_width             = data["hole_width"]
        self.hole_height            = data["hole_height"]
        self.hole_up                = data["hole_up"]
        self.hole_offset_horizontal = data["hole_offset_horizontal"]
        self.hole_location          = data["hole_location"]

        self.create_hole_geometry()

    def __repr__(self):
        """
        General object info
        """
        description = '<%s>\n' \
                      '   hole_type              = %s\n' \
                      '   hole_location          = %s\n' \
                      '   hole_offset_horizontal = %s\n' \
                      '   hole_up                = %s\n' \
                      % (self.__class__.__name__,
                         self.hole_type,
                         self.hole_location,
                         self.hole_offset_horizontal,
                         self.hole_up)

        return description

    def check_if_inside_PP(self): 
        """
        Check if hole is inside PP

        Returns:
           True if hole is inside PP geometry, False if hole is outside of PP geometry
        """
        hor_start, hor_end = self.get_horizontal_start_and_end(0, False)
        ver_start, ver_end = self.get_vertical_start_and_end(0, False)
        
        if (self.hole_location == 'Front' and (hor_start < -(self.zloh.width / 2. - self.zloh.wall_thickness) or hor_end > self.zloh.width / 2. - self.zloh.wall_thickness or 
                                               ver_start < self.zloh.base_thickness or ver_end > self.zloh.height - self.zloh.ledge_depth)):
            ret = AllplanUtility.ShowMessageBox("Warning: Hole is outside of PP geometry", AllplanUtility.MB_OK)
            print(ret)
            return False
        if (self.hole_location == 'Back' and (hor_start < -(self.zloh.width / 2. - self.zloh.wall_thickness) or hor_end > self.zloh.width / 2. - self.zloh.wall_thickness or 
                                              ver_start < self.zloh.base_thickness or ver_end > self.zloh.height - self.zloh.ledge_depth)):
            ret = AllplanUtility.ShowMessageBox("Warning: Hole is outside of PP geometry", AllplanUtility.MB_OK)
            print(ret)
            return False
        if (self.hole_location == 'Left' and (hor_start < -(self.zloh.length / 2. - self.zloh.wall_thickness) or hor_end > self.zloh.length / 2. - self.zloh.wall_thickness or 
                                              ver_start < self.zloh.base_thickness or ver_end > self.zloh.height - self.zloh.ledge_depth)):
            ret = AllplanUtility.ShowMessageBox("Warning: Hole is outside of PP geometry", AllplanUtility.MB_OK)
            print(ret)
            return False
        if (self.hole_location == 'Right' and (hor_start < -(self.zloh.length / 2. - self.zloh.wall_thickness) or hor_end > self.zloh.length / 2. - self.zloh.wall_thickness or 
                                               ver_start < self.zloh.base_thickness or ver_end > self.zloh.height - self.zloh.ledge_depth)):
            ret = AllplanUtility.ShowMessageBox("Warning: Hole is outside of PP geometry", AllplanUtility.MB_OK)
            print(ret)
            return False
            
        return True

    def create_hole_geometry(self):
        """
        Create the hole geometry
        """

        hole_radius             = self.hole_diameter / 2.
        hole_offset_vertical    = None
        hole_offset_horizontal  = None

        if (((self.hole_type == "Round" and hole_radius > 0.) or 
           (self.hole_type == "Rectangular" and self.hole_height > 0. and self.hole_width > 0.)) and
            self.check_if_inside_PP()):

            if self.hole_type == "Round":
                hole_offset_vertical    = self.zloh.base_thickness + self.hole_up + hole_radius
                hole_offset_horizontal  = self.hole_offset_horizontal
                hole_body = AllplanGeo.BRep3D.CreateCylinder(
                    AllplanGeo.AxisPlacement3D(),
                    hole_radius,
                    max(self.zloh.length, self.zloh.width) + 10.)
            elif self.hole_type == "Rectangular":
                hole_offset_vertical    = self.zloh.base_thickness + self.hole_up
                hole_offset_horizontal  = self.hole_offset_horizontal - self.hole_width / 2.
                hole_body = AllplanGeo.BRep3D.CreateCuboid(
                    AllplanGeo.AxisPlacement3D(),
                    self.hole_width,
                    self.hole_height, max(self.zloh.length, self.zloh.width) + 10.)


            # rotate and offset opening
            if self.hole_location == 'Front':
                angle = AllplanGeo.Angle(0.)
            elif self.hole_location == 'Back':
                angle = AllplanGeo.Angle(math.pi)
            elif self.hole_location == 'Left':
                angle = AllplanGeo.Angle(-.5 * math.pi)
            elif self.hole_location == 'Right':
                angle = AllplanGeo.Angle(.5 * math.pi)

            transform_profile = AllplanGeo.Matrix3D()
            transform_profile.Rotation(AllplanGeo.Line3D(0,0,0,1,0,0), AllplanGeo.Angle(math.pi / 2.))
            transform_profile.Translate(AllplanGeo.Vector3D(hole_offset_horizontal, 0., hole_offset_vertical))            
            transform_profile.Rotation(AllplanGeo.Line3D(0,0,0,0,0,1), angle)
            
            hole_body = AllplanGeo.Transform(hole_body, transform_profile)
            self.geometry = hole_body

    def get_horizontal_start_and_end(self, bar_location, compensate_for_hole):
        """
        get horizontal start and end of the hole in the wall

        Returns:
           PythonPart object
        """
        distance_from_hole = 0
        r = self.hole_diameter / 2.
        hole_mid = self.zloh.base_thickness + self.hole_up + r
        if compensate_for_hole:
            distance_from_hole = r + self.zloh.cover_to_hole - math.sqrt(max(0,math.pow((r + self.zloh.cover_to_hole),2) - math.pow((hole_mid - bar_location - self.zloh.wall_diameter / 2.),2)))
        if self.hole_type == "Round":
            if self.hole_location == 'Front':
                if compensate_for_hole:
                    return self.hole_offset_horizontal - self.hole_diameter / 2. + distance_from_hole, self.hole_offset_horizontal + self.hole_diameter / 2. - distance_from_hole

                return self.hole_offset_horizontal - self.hole_diameter / 2. , self.hole_offset_horizontal + self.hole_diameter / 2.
            elif self.hole_location == 'Back':
                if compensate_for_hole:
                    return -(self.hole_offset_horizontal + self.hole_diameter / 2. - distance_from_hole), -(self.hole_offset_horizontal - self.hole_diameter / 2. + distance_from_hole)

                return -(self.hole_offset_horizontal + self.hole_diameter / 2.) , -(self.hole_offset_horizontal - self.hole_diameter / 2.)
            elif self.hole_location == 'Left':
                if compensate_for_hole:
                    return -(self.hole_offset_horizontal + self.hole_diameter / 2. - distance_from_hole), -(self.hole_offset_horizontal - self.hole_diameter / 2. + distance_from_hole)

                return -(self.hole_offset_horizontal + self.hole_diameter / 2.) , -(self.hole_offset_horizontal - self.hole_diameter / 2.)
            elif self.hole_location == 'Right':
                if compensate_for_hole:
                    return self.hole_offset_horizontal - self.hole_diameter / 2. + distance_from_hole , self.hole_offset_horizontal + self.hole_diameter / 2. - distance_from_hole

                return self.hole_offset_horizontal - self.hole_diameter / 2. , self.hole_offset_horizontal + self.hole_diameter / 2.
        elif self.hole_type == "Rectangular":
            if self.hole_location == 'Front':
                return self.hole_offset_horizontal - self.hole_width / 2. , self.hole_offset_horizontal + self.hole_width / 2.
            elif self.hole_location == 'Back':
                return -(self.hole_offset_horizontal + self.hole_width / 2.) , -(self.hole_offset_horizontal - self.hole_width / 2.)
            elif self.hole_location == 'Left':
                return -(self.hole_offset_horizontal + self.hole_width / 2.) , -(self.hole_offset_horizontal - self.hole_width / 2.)
            elif self.hole_location == 'Right':
                return self.hole_offset_horizontal - self.hole_width / 2. , self.hole_offset_horizontal + self.hole_width / 2.

        return None , None

    def get_vertical_start_and_end(self, bar_location, compensate_for_hole):
        """
        get vertical start and end of the hole in the wall

        Returns:
           PythonPart object
        """
        r = self.hole_diameter / 2.
        bar_x = bar_location
        if self.hole_location == 'Back' or self.hole_location == 'Left':
            bar_x = - bar_x
        if self.hole_type == "Round":
            if compensate_for_hole:
                distance_from_hole = r + self.zloh.cover_to_hole - math.sqrt(max(0, math.pow(r + self.zloh.cover_to_hole, 2) - math.pow((self.hole_offset_horizontal - bar_x - self.zloh.wall_diameter / 2.),2) ))
                return self.zloh.base_thickness + self.hole_up + distance_from_hole, self.zloh.base_thickness + self.hole_up + self.hole_diameter - distance_from_hole

            return self.zloh.base_thickness + self.hole_up, self.zloh.base_thickness + self.hole_up + self.hole_diameter
        elif self.hole_type == "Rectangular":
            return self.zloh.base_thickness + self.hole_up, self.zloh.base_thickness + self.hole_up + self.hole_height

        return None , None

    