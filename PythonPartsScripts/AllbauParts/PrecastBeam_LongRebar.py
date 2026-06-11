# Initial development – Allbau Software GmbH, http://www.allplan-tools.de
import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_Reinforcement as AllplanReinf

import AllbauLibrary.StdReinfShapeBuilder.LinearBarPlacementBuilder as LinearBarBuilder
import AllbauLibrary.StdReinfShapeBuilder.GeneralReinfShapeBuilder as GeneralShapeBuilder

from AllbauLibrary.StdReinfShapeBuilder.ReinforcementShapeProperties import ReinforcementShapeProperties
from AllbauLibrary.StdReinfShapeBuilder.RotationAngles import RotationAngles
from AllbauLibrary.StdReinfShapeBuilder.ConcreteCoverProperties import ConcreteCoverProperties
from AllbauLibrary.StdReinfShapeBuilder.BarShapePlacementUtil import BarShapePlacementUtil

from PythonPart import View2D3D, PythonPart


import GeometryValidate as GeometryValidate

import math


class LongRebarBuilder:
    """
    Definition of class LongRebarBuilder
    """
    def __init__(self, data, beam_width, beam_height, beam_length, x_offset_for_left, x_offset_for_right, y_additional_offset, z_offset):
        """
        Initialisation of class LongRebarBuilder

        Args:
            data: longitudinal rebar data
        """

        self.beam_width          = beam_width
        self.beam_height         = beam_height
        self.beam_length         = beam_length
        self.x_offset_for_left   = x_offset_for_left
        self.x_offset_for_right  = x_offset_for_right
        self.y_additional_offset = y_additional_offset
        self.z_offset            = z_offset

        self.bar_size       = data["reinfbardiameter"]
        self.steel_grade    = data["reinfsteelgrade"]
        self.concrete_grade = data["reinfconcretegrade"]
        self.concrete_cover = data["reinfconcretecover"]
        
        self.location       = data["rebarlocation"]
        self.X              = data["rebarx"]
        self.Y              = data["rebary"]

        self.bar_length, self.start_offset, self.end_offset = self.get_l_c_d(data)

        self.withsupportstart = False
        self.withsupportend   = False

    def set_support_parameters(self, withsupportstart, support_start_height, support_start_length, withsupportend, support_end_height, support_end_length):
        self.withsupportstart = withsupportstart
        self.support_start_height = support_start_height
        self.support_start_length = support_start_length

        self.withsupportend   = withsupportend
        self.support_end_height = support_end_height
        self.support_end_length = support_end_length

    def __repr__(self):
        return 'LongRebarBulder(bar_size=%s, steel_grade=%s, concrete_grade=%s, concrete_cover=%s,' \
            'location=%s, x=%s, y=%s, bar_length=%s, start_offset=%s, end_offset=%s)\n' \
            % (self.bar_size, self.steel_grade, self.concrete_grade, self.concrete_cover,
               self.location, self.X, self.Y, self.bar_length, self.start_offset, self.end_offset)

    def create_longitudinal_bar_placement(self):
        """
        create longitudinal bar placement

        Args:

        Returns:
            longitudinal bar placement
        """
        reinf_ele_list = []
        bars_coord = self.transfer_location_coordinates_to_global(self.X,self.Y,self.beam_width,self.beam_height,self.location, self.x_offset_for_left, self.x_offset_for_right)
        
        for bar_coord in bars_coord:
            z = bar_coord[1]
            bar_length = self.bar_length
            y_additional_offset = self.y_additional_offset

            #check support
            if self.withsupportstart and z < self.support_start_height:
                bar_length -= self.support_start_length
                y_additional_offset += self.support_start_length
            if self.withsupportend and z < self.support_end_height:
                bar_length -= self.support_end_length
            #check geometry
            x_start = -self.beam_width / 2 + self.x_offset_for_left
            x_end = self.beam_width / 2 - self.x_offset_for_right
            if bar_coord[0] < x_start or bar_coord[0] > x_end:
                continue
            if bar_coord[1] < 0 or bar_coord[1] > self.beam_height:
                continue

            shape_builder = AllplanReinf.ReinforcementShapeBuilder()

            shape_builder.AddPoints([(AllplanGeo.Point2D(bar_coord[0], 0), self.concrete_cover),
                                     (AllplanGeo.Point2D(bar_coord[0], bar_length), self.concrete_cover),
                                     (self.concrete_cover)])
        
            shape_props = ReinforcementShapeProperties.rebar(self.bar_size, 
                                                            -1,
                                                            self.steel_grade, 
                                                            self.concrete_grade,
                                                            AllplanReinf.BendingShapeType.LongitudinalBar)

            shape = shape_builder.CreateShape(shape_props)
    
            reinf = AllplanReinf.BarPlacement(1, 1, AllplanGeo.Vector3D(), AllplanGeo.Point3D(), AllplanGeo.Point3D(), shape)
            move_vector = AllplanGeo.Vector3D(0 , self.start_offset + y_additional_offset, bar_coord[1] + self.z_offset)
            reinf.Move(move_vector)
            reinf_ele_list.append(reinf)
            
        

        return reinf_ele_list

    def get_l_c_d(self, data):
        """
        get bar length, start and end offsets based on length type

        Args:
            data: long rebar data
        Return:
            tuple (bar_length, start_offset, end_offset)
        """
        length_type = data["rebarlengthtype"]
        l           = data["rebarl"]
        c           = data["rebarc"]
        d           = data["rebard"]
        offset      = data["rebaroffset"]


        if length_type == "Full Length":
            return self.beam_length - offset * 2 , offset, offset
        elif length_type == "Centered L":
            return l, (self.beam_length - l)/2, (self.beam_length - l)/2
        elif length_type == "Known L,C":
            return l, c, self.beam_length - l - c
        elif length_type == "Known L,D":
            return l, self.beam_length - l - d, d
        elif length_type == "Known C,D":
            return self.beam_length - c - d, c, d
        else:
            return -1,-1,-1
      
    def transfer_location_coordinates_to_global(self, X, Y, beam_width, beam_height, location_type, x_offset_for_left, x_offset_for_right):
        """
        Transfer coordinates from location type to global coordinates

        Args:
            X: X location
            Y: Y location   
            beam_width: beam width
            beam_height: beam height   
            location_type: specific location type
        Return:
            array of tuple (X,Y) - global coordinates
        """
        rez = []
        x1 = beam_width / 2.

        if location_type == "BottomLeft":
            rez.append((X - x1 + x_offset_for_left, Y))
        elif location_type == "BottomRight":
            rez.append((x1 - X - x_offset_for_right, Y))
        elif location_type == "TopLeft":
            rez.append((X - x1 + x_offset_for_left, beam_height - Y))
        elif location_type == "TopRight":
            rez.append((x1 - X - x_offset_for_right, beam_height - Y))
        elif location_type == "BottomLeft and BottomRight":
            rez.append((X - x1 + x_offset_for_left, Y))
            rez.append((x1 - X - x_offset_for_right, Y))
        elif location_type == "BottomLeft and TopLeft":
            rez.append((X - x1 + x_offset_for_left, Y))
            rez.append((X - x1 + x_offset_for_left, beam_height - Y))
        elif location_type == "TopLeft and TopRight":
            rez.append((X - x1 + x_offset_for_left, beam_height - Y))
            rez.append((x1 - X - x_offset_for_right, beam_height - Y))
        elif location_type == "TopRight and BottomRight":
            rez.append((x1 - X - x_offset_for_right, beam_height - Y))
            rez.append((x1 - X - x_offset_for_right, Y))
        elif location_type == "AllSides":
            rez.append((X - x1 + x_offset_for_left, Y))
            rez.append((x1 - X - x_offset_for_right, Y))
            rez.append((X - x1 + x_offset_for_left, beam_height - Y))
            rez.append((x1 - X - x_offset_for_right, beam_height - Y))

        return rez