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
from .PolygonShapeBuilder import PolygonShapeBuilder, BarOrientation


class PolygonBarPlacementHelper:
    def __init__(self):
        self.slab_horizontal_rebars_offset = 145
    
    def set_slab_horizontal_rebars_offset(self, value):
        print("SET value: ", value)
        self.slab_horizontal_rebars_offset = value

    def get_slab_horizontal_rebars_offset(self):
        print("Return value: ", self.slab_horizontal_rebars_offset)
        return self.slab_horizontal_rebars_offset

    def create_polygon_bar_placement(self, original_polygon3D, bar_orientation, spacing, diameter, concrete_cover, steel_grade, concrete_grade, bar_pos = 1, bending_roller = 0., bend_length = 0., horizontal_slab=False):
        local_polygon2D = self.transform_polygon3D_to_local_polygon2D(original_polygon3D)
        if self.calc_area(local_polygon2D) < 0: #make counter clockwise - positive area
            local_polygon2D.Reverse()

        cutted_polygon = self.get_polygon_with_concrete_cover(local_polygon2D, concrete_cover)

        sorted_points = self.sort_points_by_axis(cutted_polygon, bar_orientation)
        global_start_point, global_end_point = sorted_points[0], sorted_points[-1]
        
        _err, plane = original_polygon3D.GetPlane()
        back_to_3D_matrix = plane.GetTransformationMatrix()

        count, concrete_cover_left, concrete_cover_right = self.calc_bar_placement_count_and_cover(cutted_polygon, bar_orientation, spacing, diameter)
        print("1. concrete_cover_left", concrete_cover_left)
        if horizontal_slab:
            #print("============")
            #print('>>horizontal slab cover: ', concrete_cover_left)
            self.set_slab_horizontal_rebars_offset(concrete_cover_left)
            #print("\t>> ", self.get_slab_horizontal_rebars_offset())


        splitted_polygons = self.split_polygon_into_simple_parts(cutted_polygon, bar_orientation)
        start_end_bar_placements = []
        shape_builder = PolygonShapeBuilder(diameter, steel_grade, concrete_grade)
        for splitted_polygon in splitted_polygons:
            start, end, bar_count = self.calc_start_end_bar_placement_of_splitted_polygon(splitted_polygon, global_start_point, global_end_point, count, spacing, 
                                                                              concrete_cover_left, concrete_cover_right, bar_orientation)
            
            if bar_count == 0:
                continue
            if bar_count == 1:
                if bend_length == 0.:
                    bar_placement = shape_builder.create_single_placement(start, bar_pos)
                else:
                    bar_placement = shape_builder.create_bended_single_placement(start, bending_roller, bend_length, bar_pos)
            else:
                if bend_length == 0.:
                    bar_placement = shape_builder.create_start_end_placement(start, end, bar_count, bar_orientation, bar_pos)
                else:
                    bar_placement = shape_builder.create_bended_start_end_placement(start, end, bending_roller, bend_length, bar_count, bar_orientation, bar_pos)

            bar_placement.Transform(back_to_3D_matrix)
            start_end_bar_placements.append(bar_placement)

        return start_end_bar_placements

    def create_apron_additional_bar_placement(self, original_polygon3D, z_max, z_min, spacing, diameter, concrete_cover, steel_grade, concrete_grade, bar_pos = 1):
        local_polygon2D = self.transform_polygon3D_to_local_polygon2D(original_polygon3D)
        if self.calc_area(local_polygon2D) < 0: #make counter clockwise - positive area
            local_polygon2D.Reverse()

        cutted_polygon = self.get_polygon_with_concrete_cover(local_polygon2D, concrete_cover)

        y = concrete_cover + diameter * 1.5

        split_polyline = AllplanGeo.Polyline3D()
        split_polyline += AllplanGeo.Point3D(-1e+5, y, 0.)
        split_polyline += AllplanGeo.Point3D(1e+5, y, 0.)
        
        _err, plane = original_polygon3D.GetPlane()
        transformationMatrix = plane.GetTransformationMatrix()
        transformationMatrix.GaussInvert()

        temp = AllplanGeo.Transform(split_polyline, transformationMatrix)
        split_polyline = AllplanGeo.Polyline2D()
        split_polyline += AllplanGeo.Point2D(temp[0].X, temp[0].Y)
        split_polyline += AllplanGeo.Point2D(temp[1].X, temp[1].Y)

        _res, points = AllplanGeo.IntersectionCalculus(split_polyline, cutted_polygon)
        if len(points) == 2:
            left, right = points[0], points[1]


        _err, plane = original_polygon3D.GetPlane()
        back_to_3D_matrix = plane.GetTransformationMatrix()
        left = AllplanGeo.Transform(left, back_to_3D_matrix)
        right = AllplanGeo.Transform(right, back_to_3D_matrix)

        left_point = AllplanGeo.Point2D(left.X, y)
        right_point = AllplanGeo.Point2D(right.X, y)

        start_point = AllplanGeo.Point3D(0, 0, z_min)
        end_point = AllplanGeo.Point3D(0, 0, z_max)

        shape_builder = PolygonShapeBuilder(diameter, steel_grade, concrete_grade)
        bar_placement = shape_builder.create_apron_placement(left_point, right_point, start_point, end_point, spacing, bar_pos)
        return [bar_placement]

    def get_polygon_with_concrete_cover(self, original_polygon, concrete_cover):
        sides = []
        for i in range(original_polygon.Count() - 1):
            sides.append(AllplanGeo.Line2D(original_polygon[i], original_polygon[i + 1]))

        moved_sides = []
        for side in sides:
            normal = self.find_normal_with_inside_direction(side, original_polygon)
            normal.Normalize(concrete_cover)
            moved_side = AllplanGeo.Move(side, normal)
            moved_sides.append(moved_side)

        new_polygon = AllplanGeo.Polygon2D()
        for i in range(len(moved_sides)):
            _, new_point = AllplanGeo.IntersectionCalculus(moved_sides[i - 1], moved_sides[i])
            new_polygon += new_point
        
        new_polygon += new_polygon[0]
        return new_polygon

    def split_polygon_into_simple_parts(self, polygon, bar_orientation):
        splitted_polygons = []
        sorted_points = self.sort_points_by_axis(polygon, bar_orientation)

        for i in range(1, len(sorted_points)):
            if not self.is_same_by_orientation(sorted_points[i], sorted_points[i - 1], bar_orientation):
                split_polyline = self.get_split_polyline_by_orientation(sorted_points[i], bar_orientation)
                
                res, _nsplit, left, right = AllplanGeo.Split(polygon, split_polyline, 1.0e-03, True)
                if res == AllplanGeo.eSplitResult.eSplitOk:
                    splitted_polygons.append(left)
                    polygon = right
        
        splitted_polygons.append(polygon)
        return splitted_polygons

    def calc_bar_placement_count_and_cover(self, polygon, bar_orientation, spacing, diameter):
        inner_polygon = AllplanGeo.Polygon2D()
        inner_polygon += polygon[0]
        correctB_point = AllplanGeo.Point2D(polygon[1].X, polygon[2].Y)
        inner_polygon += correctB_point
        inner_polygon += polygon[3]
        inner_polygon += polygon[4]
        inner_polygon += polygon[5]
        polygon = inner_polygon
        sorted_points = self.sort_points_by_axis(polygon, bar_orientation)
        start_point, end_point = sorted_points[0], sorted_points[-1]

        dist = self.get_distance_by_orientation(start_point, end_point, bar_orientation)
        place_length = dist - diameter


        if place_length <= 0:
            return []

        add_cover = 0.
        count = int(place_length / spacing)
        if (place_length - count * spacing) > spacing - 1:
            count += 1
        else:
            print("place_length", place_length)
            print("count", count)
            print("spacing", spacing)
            print("diameter", diameter)
            print("add_cover", add_cover)
            add_cover = (place_length - count * spacing) / 2. + diameter / 2.
            
        print("add_cover", add_cover)
        return count + 1, add_cover, add_cover

    def calc_start_end_bar_placement_of_splitted_polygon(self, polygon, global_start_point, global_end_point, global_bar_count, 
                                                        spacing, concrete_cover_left, concrete_cover_right, bar_orientation):
        bar_lines = []

        direction = self.get_bar_placement_direction_by_orientation(bar_orientation)
        direction.Normalize(concrete_cover_left)
        global_start_point = AllplanGeo.Move(global_start_point, direction)
        direction.Normalize(spacing)

        split_point = global_start_point
        for _i in range(global_bar_count):
            split_polyline = self.get_split_polyline_by_orientation(split_point, bar_orientation)
            _res, points = AllplanGeo.IntersectionCalculus(split_polyline, polygon)
            if len(points) == 2:
                if(math.fabs(points[0].Y - points[1].Y) > 50 or math.isclose(points[0].Y, points[1].Y)):
                    bar_lines.append(AllplanGeo.Line3D(points[0], points[1]))
            split_point = AllplanGeo.Move(split_point, direction)

        if len(bar_lines) == 1:
            return bar_lines[0], None, 1

        if len(bar_lines) < 1:
            return None, None, 0

        return bar_lines[0], bar_lines[-1], len(bar_lines)
    
    def find_normal_with_inside_direction(self, line, polygon):
        normal = line.GetVector()
        normal.Orthogonal(False)
        #check inside direction
        test_vec = AllplanGeo.Vector2D(normal)
        test_vec.Normalize(1)
        test_point = AllplanGeo.Move(line.GetCenterPoint(), test_vec)
        if AllplanGeo.Colliding(polygon, AllplanGeo.Line2D(test_point, test_point)):
            return normal
        else:
            return normal * -1

        return normal

    def sort_points_by_axis(self, polygon, bar_orientation):
        array_points = [polygon[i] for i in range(polygon.Count())]
        if bar_orientation == BarOrientation.Vertical:
            return sorted(array_points, key=lambda point: point.X)
        else:
            return sorted(array_points, key=lambda point: point.Y)

    def get_distance_by_orientation(self, point1, point2, bar_orientation):
        dist_vec = AllplanGeo.Vector2D(point1, point2)
        if bar_orientation == BarOrientation.Vertical:
            return dist_vec.X
        else:
            return dist_vec.Y

    def get_split_polyline_by_orientation(self, point, bar_orientation):
        if bar_orientation == BarOrientation.Vertical:
            poly = AllplanGeo.Polyline2D()
            poly += AllplanGeo.Point2D(point.X, -1e+5)
            poly += AllplanGeo.Point2D(point.X, 1e+5)
            return poly
        else:
            poly = AllplanGeo.Polyline2D()
            poly += AllplanGeo.Point2D(-1e+5, point.Y)
            poly += AllplanGeo.Point2D(1e+5, point.Y)
            return poly

    def get_bar_placement_direction_by_orientation(self, bar_orientation):
        if bar_orientation == BarOrientation.Vertical:
            return AllplanGeo.Vector2D(1, 0)
        else:
            return AllplanGeo.Vector2D(0, 1)
        
    def is_same_by_orientation(self, point1, point2, bar_orientation):
        if bar_orientation == BarOrientation.Vertical:
            return math.isclose(point1.X, point2.X, abs_tol=1e-09)
        else:
            return math.isclose(point1.Y, point2.Y, abs_tol=1e-09)

    def calc_area(self, poly):
        area = 0.0

        n = poly.Count() - 1
        for i in range(0, n):
            area += poly[i].X*poly[i + 1].Y - poly[i + 1].X*poly[i].Y

        area /= 2.0

        return area

    def transform_polygon3D_to_local_polygon2D(self, polygon3D):
        _err, plane = polygon3D.GetPlane()
        transformationMatrix = plane.GetTransformationMatrix()
        transformationMatrix.GaussInvert()
        temp = AllplanGeo.Transform(polygon3D, transformationMatrix)

        return self.polygon3D_to_polygon2D(temp)

    def polygon3D_to_polygon2D(self, polygon3D):
        polygon2D = AllplanGeo.Polygon2D()
        for i in range(polygon3D.Count()):
            polygon2D += AllplanGeo.Point2D(polygon3D[i].X, polygon3D[i].Y)
        return polygon2D

    def create_bended_bar_placement(self, wall_polygon, floor_length, concrete_cover_start, concrete_cover_end, concrete_cover, spacing, diameter, 
                                    steel_grade, concrete_grade, corner_length_in_wall, corner_length_in_slab, z_coord, bar_pos = 1):
        shapeBuilder = PolygonShapeBuilder(diameter, steel_grade, concrete_grade)
        _, wall_plane = wall_polygon.GetPlane()
        normal = wall_plane.GetVector()
        normal *= concrete_cover
        wall_plane = AllplanGeo.Move(wall_plane, normal)
        y = concrete_cover_start + diameter / 2.
        x1 = -1e6
        x2 = 1e6
        z = z_coord
        intersect_line_bottom = AllplanGeo.Line3D(x1, y, z, x2, y, z)
        _, start_bended_point = AllplanGeo.IntersectionCalculus(intersect_line_bottom, wall_plane, 0.001)
        
        y = floor_length - concrete_cover_end
        intersect_line_top = AllplanGeo.Line3D(x1, y, z, x2, y, z)       
        _, end_bended_point = AllplanGeo.IntersectionCalculus(intersect_line_top, wall_plane, 0.001)

        point1 = AllplanGeo.Point2D(0, corner_length_in_wall)
        point2 = AllplanGeo.Point2D(0, 0)
        point3 = AllplanGeo.Point2D(corner_length_in_slab, 0)
        bended_bar_placement = shapeBuilder.create_bended_bar_placement(point1, point2, point3, start_bended_point, end_bended_point, spacing, False, bar_pos)
        return bended_bar_placement

       
    def create_bended_bar_back_wall_placement(self, concrete_cover_start, concrete_cover_end, concrete_cover, spacing, diameter,
                                              steel_grade, concrete_grade, corner_length_in_wall, corner_length_in_slab, start_coords_3d, end_coords_3d, z_coord, bar_pos = 1):
        shapeBuilder = PolygonShapeBuilder(diameter, steel_grade, concrete_grade)
        x1_point = start_coords_3d.X
        x1_point -= (concrete_cover_start + diameter / 2.)
        x2_point = end_coords_3d.X
        x2_point += (concrete_cover_end + diameter / 2.)
        y1_point = start_coords_3d.Y
        y1_point -= (concrete_cover + diameter / 2.)
        y2_point = end_coords_3d.Y
        y2_point -= (concrete_cover + diameter / 2.)
        
        start_bended_point = AllplanGeo.Point3D(x1_point, y1_point, z_coord)
        end_bended_point = AllplanGeo.Point3D(x2_point, y2_point, z_coord)

        point1 = AllplanGeo.Point2D(0, corner_length_in_wall)
        point2 = AllplanGeo.Point2D(0, 0)
        point3 = AllplanGeo.Point2D(corner_length_in_slab, 0)

        bended_bar_placement = shapeBuilder.create_bended_bar_placement(point1, point2, point3, start_bended_point, end_bended_point, spacing, True, bar_pos)
        return bended_bar_placement


    def create_bended_bar_back_wall_hole_placement(self, start_bended_point, end_bended_point, spacing, i, hole_center, hole_pipe_side_diameter, hole_stream_side_diameter, wall_thickness, corner_length_in_wall,
                                                  corner_length_in_slab, concrete_cover_hole, diameter, steel_grade, concrete_grade, inner_circle_radius, bar_pos = 1):
        shapeBuilder = PolygonShapeBuilder(diameter, steel_grade, concrete_grade)
        length_in_wall = self._hole_rebar_length_in_wall(start_bended_point, hole_center, hole_pipe_side_diameter, hole_stream_side_diameter, wall_thickness, corner_length_in_wall, concrete_cover_hole, inner_circle_radius)
        if(corner_length_in_wall >= length_in_wall):
            corner_length_in_wall = length_in_wall
        point1 = AllplanGeo.Point2D(0, corner_length_in_wall)
        point2 = AllplanGeo.Point2D(0, 0)
        point3 = AllplanGeo.Point2D(corner_length_in_slab, 0)
        return shapeBuilder.create_bended_bar_placement_back_wall_hole(point1, point2, point3, start_bended_point, end_bended_point, diameter, bar_pos)

    def _hole_rebar_length_in_wall(self, start_bended_point, hole_center, hole_pipe_side_diameter, hole_stream_side_diameter, wall_thickness, corner_length_in_wall, concrete_cover_hole, inner_circle_radius):
        inner_circle = AllplanGeo.Arc2D(AllplanGeo.Point2D(hole_center.X, hole_center.Z), inner_circle_radius + concrete_cover_hole) 
        line_rebar = AllplanGeo.Line2D(AllplanGeo.Point2D(start_bended_point.X, start_bended_point.Z), AllplanGeo.Point2D(start_bended_point.X, start_bended_point.Z + corner_length_in_wall))
        intersected, point_intersection = AllplanGeo.IntersectionCalculusEx(line_rebar, inner_circle, 0.001)
        if(intersected):
            point_intersection = point_intersection[-1]
            dy = point_intersection.Y - start_bended_point.Z
            corner_length_in_wall = dy - concrete_cover_hole
        return corner_length_in_wall


    def is_in_hole_range(self, start_bended_point, spacing, i, hole_center, hole_pipe_side_diameter, hole_stream_side_diameter, wall_thickness, corner_length_in_wall, concrete_cover_hole):
        x_point = start_bended_point.X
        y_point = start_bended_point.Y
        in_hole_range = (hole_center.X - hole_pipe_side_diameter / 2. < x_point and hole_center.X - hole_stream_side_diameter / 2. > x_point 
               and hole_center.Y > y_point and hole_center.Y - wall_thickness < y_point)
        
        return in_hole_range
        
