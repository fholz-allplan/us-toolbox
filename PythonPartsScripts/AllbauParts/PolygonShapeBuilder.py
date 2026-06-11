# Initial development – Allbau Software GmbH, http://www.allplan-tools.de

import math
import sys

import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_Reinforcement as AllplanReinf
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_Utility as AllplanUtil
from BuildingElementListService import BuildingElementListService

import StdReinfShapeBuilder.GeneralReinfShapeBuilder as GeneralShapeBuilder
import StdReinfShapeBuilder.LinearBarPlacementBuilder as LinearBarBuilder

import GeometryValidate as GeometryValidate

from StdReinfShapeBuilder.ConcreteCoverProperties import ConcreteCoverProperties
from StdReinfShapeBuilder.ReinforcementShapeProperties import ReinforcementShapeProperties
from StdReinfShapeBuilder.RotationAngles import RotationAngles

from enum import IntEnum


class BarOrientation(IntEnum):
    Vertical   = 1
    Horizontal = 2


class PolygonShapeBuilder:
    def __init__(self, diameter, steel_grade, concrete_grade):
        self.diameter       = diameter
        self.steel_grade    = steel_grade
        self.concrete_grade = concrete_grade

    def create_start_end_placement(self, start_line, end_line, count, bar_orientation, bar_pos = 1):
        shape_props = ReinforcementShapeProperties.rebar(self.diameter, -1, self.steel_grade,
                                                         self.concrete_grade, AllplanReinf.BendingShapeType.LongitudinalBar)
        #start shape
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()
        shape_builder.AddPoints([(AllplanGeo.Point2D(start_line.GetStartPoint().X, start_line.GetStartPoint().Y), 0.),
                                 (AllplanGeo.Point2D(start_line.GetEndPoint().X, start_line.GetEndPoint().Y), 0.),
                                 0.])

        shape_start = shape_builder.CreateShape(shape_props)

        #end shape
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()
        end_line = self.compensate_allplan_length_cutting(end_line, self.diameter)
        shape_builder.AddPoints([(AllplanGeo.Point2D(end_line.GetStartPoint().X, end_line.GetStartPoint().Y), 0.),
                                 (AllplanGeo.Point2D(end_line.GetEndPoint().X, end_line.GetEndPoint().Y), 0.),
                                 0.])
        shape_end = shape_builder.CreateShape(shape_props)

        placement = AllplanReinf.BarPlacement(bar_pos, count, shape_end, shape_start)

        return placement

    def create_bended_start_end_placement(self, start_line, end_line, bending_roller, bend_length, count, bar_orientation, bar_pos = 1):
        shape_props = ReinforcementShapeProperties.rebar(self.diameter, bending_roller, self.steel_grade,
                                                         self.concrete_grade, AllplanReinf.BendingShapeType.LongitudinalBar)
        #start shape
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()
        start_line = self.extend_start(start_line, -self.diameter / 2.)
        shape_builder.AddPoints([
                                 (AllplanGeo.Point2D(start_line.GetEndPoint().Y, 0), 0.),
                                 (AllplanGeo.Point2D(start_line.GetStartPoint().Y, 0), 0.),
                                 (AllplanGeo.Point2D(start_line.GetStartPoint().Y, bend_length), 0.),
                                 0.])

        shape_start = shape_builder.CreateShape(shape_props)
        shape_start.Move(AllplanGeo.Vector3D(0., 0., start_line.GetStartPoint().X))

        #end shape
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()
        end_line = self.extend_start(end_line, -self.diameter / 2.)
        end_line = self.extend_end(end_line, self.diameter / 2.)
        shape_builder.AddPoints([
                                 (AllplanGeo.Point2D(end_line.GetEndPoint().Y, 0.), 0.),
                                 (AllplanGeo.Point2D(end_line.GetStartPoint().Y, 0.), 0.),
                                 (AllplanGeo.Point2D(end_line.GetStartPoint().Y, bend_length + self.diameter / 2.), 0.),
                                 0.])
        shape_end = shape_builder.CreateShape(shape_props)
        shape_end.Move(AllplanGeo.Vector3D(0., 0., end_line.GetStartPoint().X))

        matrix = RotationAngles(90, 0, 90).get_rotation_matrix()
        placement = AllplanReinf.BarPlacement(bar_pos, count, shape_end, shape_start)
        placement.Transform(matrix)
        return placement

    def create_single_placement(self, line, bar_pos = 1):
        shape_props = ReinforcementShapeProperties.rebar(self.diameter, -1, self.steel_grade,
                                                         self.concrete_grade, AllplanReinf.BendingShapeType.LongitudinalBar)
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()
        shape_builder.AddPoints([(AllplanGeo.Point2D(line.GetStartPoint().X, line.GetStartPoint().Y), 0.),
                                 (AllplanGeo.Point2D(line.GetEndPoint().X, line.GetEndPoint().Y), 0.),
                                 0.])

        shape = shape_builder.CreateShape(shape_props)

        placement = AllplanReinf.BarPlacement(bar_pos, 1, 
                                        AllplanGeo.Vector3D(), 
                                        line.GetStartPoint(),
                                        line.GetStartPoint(), 
                                        shape)

        return placement

    def create_bended_single_placement(self, line, bending_roller, bend_length, bar_pos = 1):
        shape_props = ReinforcementShapeProperties.rebar(self.diameter, -1, self.steel_grade,
                                                         self.concrete_grade, AllplanReinf.BendingShapeType.LongitudinalBar)
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()
        line = self.extend_start(line, -self.diameter / 2.)
        shape_builder.AddPoints([(AllplanGeo.Point2D(line.GetEndPoint().Y, 0.), 0.),
                                 (AllplanGeo.Point2D(line.GetStartPoint().Y, 0.), 0.),
                                 (AllplanGeo.Point2D(line.GetStartPoint().Y, bend_length), 0.),
                                 0.])

        shape = shape_builder.CreateShape(shape_props)
        shape.Move(AllplanGeo.Vector3D(0., 0., line.GetStartPoint().X))

        matrix = RotationAngles(90, 0, 90).get_rotation_matrix()
        placement = AllplanReinf.BarPlacement(bar_pos, 1, 
                                        AllplanGeo.Vector3D(), 
                                        line.GetStartPoint(),
                                        line.GetStartPoint(), 
                                        shape)
        placement.Transform(matrix)

        return placement

    def create_apron_placement(self, left_point, right_point, start_point, end_point, spacing, bar_pos = 1):
        shape_props = ReinforcementShapeProperties.rebar(self.diameter, -1, self.steel_grade,
                                                         self.concrete_grade, AllplanReinf.BendingShapeType.LongitudinalBar)
        
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()
        shape_builder.AddPoints([(left_point, 0.),
                                 (right_point, 0.),
                                 0.])

        shape = shape_builder.CreateShape(shape_props)

        placement = LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(bar_pos, shape,
                                                                            start_point,
                                                                            end_point,
                                                                            0,
                                                                            0, 
                                                                            spacing,
                                                                            LinearBarBuilder.StartEndPlacementRule.AdditionalCoverRight)

        return placement

    def compensate_allplan_length_cutting(self, line, diameter):
        line = self.extend_start(line, diameter / 2.)
        line = self.extend_end(line, diameter / 2.)
        return line

    def extend_start(self, line, add_length):
        vec = AllplanGeo.Vector3D(line.GetEndPoint(), line.GetStartPoint())
        vec.Normalize()
        new_p = line.GetStartPoint() + vec * add_length
        line.SetStartPoint(new_p)
        return line

    def extend_end(self, line, add_length):
        vec = AllplanGeo.Vector3D(line.GetStartPoint(), line.GetEndPoint())
        vec.Normalize()
        new_p = line.GetEndPoint() + vec * add_length
        line.SetEndPoint(new_p)
        return line

    def create_bended_bar_placement(self, point1, point2, point3, start_point, end_point, spacing, is_wall, bar_pos = 1):
        shape_props = ReinforcementShapeProperties.rebar(self.diameter, 4, self.steel_grade,
                                                         self.concrete_grade, AllplanReinf.BendingShapeType.LongitudinalBar)
        
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()
        shape_builder.AddPoints([(point1, 0.),
                                 (point2, 0.),
                                 (point3, 0.),
                                 0.])

        shape = shape_builder.CreateShape(shape_props)
        if(is_wall):
            shape.Rotate(RotationAngles(90, 0, -90))
        else: 
            shape.Rotate(RotationAngles(90, 0, 0))

        placement = LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(bar_pos, shape,
                                                                            start_point,
                                                                            end_point,
                                                                            -self.diameter / 2.,
                                                                            0, 
                                                                            spacing,
                                                                            LinearBarBuilder.StartEndPlacementRule.AdditionalCoverRight)
           
        return placement

    def create_bended_bar_placement_back_wall_hole(self, point1, point2, point3, start_point, end_point, diameter, bar_pos = 1):
        shape_props = ReinforcementShapeProperties.rebar(self.diameter, 4, self.steel_grade,
                                                         self.concrete_grade, AllplanReinf.BendingShapeType.LongitudinalBar)
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()
        shape_builder.AddPoints([(point1, 0.),
                                 (point2, 0.),
                                 (point3, 0.),
                                 0.])
        shape = shape_builder.CreateShape(shape_props)
        shape.Rotate(RotationAngles(90, 0, -90))

        placement = LinearBarBuilder.create_linear_bar_placement_from_to_by_count(bar_pos, shape,
                                                                            start_point,
                                                                            end_point,
                                                                            -self.diameter / 2.,
                                                                            0, 
                                                                            1,
                                                                            LinearBarBuilder.StartEndPlacementRule.AdditionalCoverRight)

        return placement
