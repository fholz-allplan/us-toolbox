"""
Useful geometry methods for wingwall
"""
from math import hypot, sqrt
import NemAll_Python_Geometry as AllplanGeo

def calculate_distance_between_points_3D(point1, point2):
    return sqrt(
        (point2.X - point1.X) * (point2.X - point1.X) +
        (point2.Y - point1.Y) * (point2.Y - point1.Y) +
        (point2.Z - point1.Z) * (point2.Z - point1.Z))

def calculate_distance_between_points_2D(point1, point2):
    return hypot(point2.X - point1.X, point2.Y - point1.Y)

def convert_to_vector3D(vector2D):
    return AllplanGeo.Vector3D(vector2D.X, vector2D.Y, 0)

def convert_to_point2D(point3D):
    return AllplanGeo.Point2D(point3D.X, point3D.Y)

def convert_to_point3D(point2D):
    return AllplanGeo.Point3D(point2D.X, point2D.Y, 0.0)

def get_furthest_point_to_point_2D(points, point):

    index = -1
    max_distance = 0.0

    for i in range(len(points)):
        distance = calculate_distance_between_points_2D(point, points[i])

        if distance > max_distance:
            max_distance = distance
            index = i

    return convert_to_point2D(points[index])

def get_bounding_box(geo_body):

    pnt = geo_body.GetVertices()[0]

    minX = pnt.X
    minY = pnt.Y
    minZ = pnt.Z

    maxX = pnt.X
    maxY = pnt.Y
    maxZ = pnt.Z

    for vertex in geo_body.GetVertices():

        minX = min(vertex.X, minX)
        minY = min(vertex.Y, minY)
        minZ = min(vertex.Z, minZ)

        maxX = max(vertex.X, maxX)
        maxY = max(vertex.Y, maxY)
        maxZ = max(vertex.Z, maxZ)

    return (AllplanGeo.Point3D(minX, minY, minZ), AllplanGeo.Point3D(maxX, maxY, maxZ))

def get_polygon_intersection_points_with_ray_by_point(ray_origin, ray_direction, polygon):
    _, intersection_points = AllplanGeo.IntersectionCalculus(
        AllplanGeo.Line2D(
            ray_origin - ray_direction * 999999,
            ray_origin + ray_direction * 999999),
        polygon)

    return intersection_points