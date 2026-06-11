"""
Implementation of PP_Renforcement_Util
"""
import NemAll_Python_Geometry as AllplanGeo


class Reinforcement_Util():
    def calculate_length_of_regions_symetrical(value_list,
                                               from_point,
                                               to_point,
                                               concrete_cover_left,
                                               concrete_cover_right):

        """
        Create the real region length of a placement

        Return: Bar placement ploints as list of tuples (start point, end point)

        Parameter:  value_list              list with the tuple (length, distance, diameter)
                    from_point              Placement from point
                    to_point                Placement to point
                    concrete_cover_left     Concrete cover at the left placement side
                    concrete_cover_right    Concrete cover at the right placement side
        """
        value_count = len(value_list)
        dist_vec = AllplanGeo.Vector3D(from_point, to_point)

        #------------------ adapt the length to the distance

        real_length = []
        dist_next = []

        length_sum = 0

        for i in range(value_count):
            value = value_list[i]
            length = value[0]
            length_sum += length

            real_length.append(length)

        #------------------ get the distance to the next region
        use_value_next = True

        for i in range(value_count - 1):
            value = value_list[i]
            value_next = value_list[i + 1]

            if not value[0]  or  not use_value_next:
                use_value_next = False
                dist_next.append(value[1])
            else:
                dist_next.append(value_next[1])


        #------------------ Create the real length at the left side

        x_start = concrete_cover_left
        place_line = AllplanGeo.Line3D(from_point, to_point)
        place_points = []

        for i in range(value_count):
                   
            x_start = x_start + value[2] / 2

            value = value_list[i]

            x_end     = x_start + real_length[i] - value[2] 

            if i == 0:
                x_end = x_end - concrete_cover_left 

            x_end_org = x_end

            if i == value_count - 1:
                x_end = x_end - concrete_cover_right

            place_points.append((AllplanGeo.TransformCoord.PointGlobal(place_line, x_start),
                                 AllplanGeo.TransformCoord.PointGlobal(place_line, x_end)))

            x_start = x_end_org + value[2] / 2 

        return place_points

