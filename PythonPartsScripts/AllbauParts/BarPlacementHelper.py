# Initial development – Allbau Software GmbH, http://www.allplan-tools.de

"""
Implementation of the bar placement helper methods
"""
import math

import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_Reinforcement as AllplanReinf

def check_placement_length_by_distance(length, distance):
    """
    Helper function for the length checking of a placement

    Return: adapted length of the placement

    Parameter:  length      length of the placement
                distance    distance of the placement
    """

    count = int(length / distance)

    if length - float(count * distance) > 10.:
        count += 1

    return float(count * distance)


def calculate_areas_points(value_list,
                           from_point,
                           to_point,
                           rest_index,
                           concrete_cover_left,
                           concrete_cover_right):
    """
    Calculation of bar placement points defined by line and list of lengthes.
    (modified version of LinearBarBuilder.calculate_length_of_regions(...))
    Has issues if length in value list exceeds vector(from_point,to_point)

    Parameter:  
        value_list              list with the tuple (length, distance, diameter)
        from_point              Placement from point
        to_point                Placement to point
        concrete_cover_left     Concrete cover at the left placement side
        concrete_cover_right    Concrete cover at the right placement side

    Return:
        Bar placement points as list of tuples (start point, end point)
    """
    value_count = len(value_list)

    dist_vec = AllplanGeo.Vector3D(from_point, to_point)

    max_length = dist_vec.GetLength() - concrete_cover_left - concrete_cover_right

    real_length = []

    for i in range(value_count):
        value = value_list[i]

        if value[0]:

            length = check_placement_length_by_distance(value[0], value[1])

            real_length.append(length)

    #------------------ create place points

    x_start = concrete_cover_left
    used_length = x_start
    additional_offset = 0

    place_line = AllplanGeo.Line3D(from_point, to_point)

    place_points = []

    length_is_cutted = False

    for i in range(value_count):
        value = value_list[i]

        # Calculating x_start, x_end
        if i:
            x_start = used_length + additional_offset
            additional_offset = 0

        x_end = x_start + real_length[i] + value[2]

        # Cutting x_end if exceeds max length
        x_end, length_is_cutted = cut_length_by_max_value(x_start, x_end, value[1], max_length + concrete_cover_left)

        if x_end == -1:
            break

        # Recalculate x_start, x_end for zone w/ calculated length
        
        if i == rest_index:
            dist     = value[0]
            dist_new = real_length[i]
            diff = dist_new - dist

            if diff > 0:
                if i == 0:
                    x_end += diff
                elif i == value_count - 1:
                    x_start -= diff
                else:
                    x_start -= diff

        # Placing points
        if value_count == 1:
            place_points.append((AllplanGeo.TransformCoord.PointGlobal(place_line, x_start),
                                 AllplanGeo.TransformCoord.PointGlobal(place_line, x_end)))
        elif i == rest_index and i == 0:
            place_points.append((AllplanGeo.TransformCoord.PointGlobal(place_line, x_start),
                                 AllplanGeo.TransformCoord.PointGlobal(place_line, x_end - value[1])))
        elif i == rest_index and i == value_count - 1:
            place_points.append((AllplanGeo.TransformCoord.PointGlobal(place_line, x_start + value[1]),
                                 AllplanGeo.TransformCoord.PointGlobal(place_line, x_end)))
        elif i == rest_index:
            place_points.append((AllplanGeo.TransformCoord.PointGlobal(place_line, x_start + value[1]),
                                 AllplanGeo.TransformCoord.PointGlobal(place_line, x_end - value[1])))

        elif i < rest_index:
            if i == 0:
                place_points.append((AllplanGeo.TransformCoord.PointGlobal(place_line, x_start),
                                     AllplanGeo.TransformCoord.PointGlobal(place_line, x_end)))
            else:
                place_points.append((AllplanGeo.TransformCoord.PointGlobal(place_line, x_start + value[1]),
                                     AllplanGeo.TransformCoord.PointGlobal(place_line, x_end)))
        elif i > rest_index:
            if i == value_count - 1:
                place_points.append((AllplanGeo.TransformCoord.PointGlobal(place_line, x_start),
                                     AllplanGeo.TransformCoord.PointGlobal(place_line, x_end)))
            else:
                place_points.append((AllplanGeo.TransformCoord.PointGlobal(place_line, x_start),
                                     AllplanGeo.TransformCoord.PointGlobal(place_line, x_end - value[1])))

        if length_is_cutted:
            break

        used_length += value[0]

    return place_points


def cut_length_by_max_value(x_start, x_end, distance, max_length):

    if x_end > max_length:
        while x_end > max_length:
            x_end -= distance
        if x_end < x_start:
            x_end = -1
        return x_end, True
    return x_end, False
