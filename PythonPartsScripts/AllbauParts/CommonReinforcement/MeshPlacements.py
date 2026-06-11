# Initial development – Allbau Software GmbH, http://www.allplan-tools.de
"""
Implementation of the functions for the creation of the mesh placements
"""

import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_Reinforcement as AllplanReinf


def create_mesh_placement_by_points(mesh_data,
                                    from_point,
                                    to_point,
                                    position,
                                    concrete_cover_left,
                                    concrete_cover_right,
                                    model_ele_list):
    """
    Create the mesh placement by placement points

    Parameter:  mesh_dat                List with tuples of mesh data (shape, placement length)
                from_point              Placement from point
                to_point                Placement to point
                position                First position number
                concrete_cover_left     Concrete cover at the left placement side
                concrete_cover_right    Concrete cover at the right placement side
                model_ele_list          List with the created placements
    """

    place_line = AllplanGeo.Line3D(from_point, to_point)

    rest_length = AllplanGeo.CalcLength(place_line) - concrete_cover_left - concrete_cover_right

    #----------------- check the place length

    real_length = []

    rest_index = -1

    for i, data in enumerate(mesh_data):
        region_length = data[1]

        rest_length -= region_length

        if not region_length:
            rest_index = i

        real_length.append(region_length)

    if rest_index != -1:
        real_length[rest_index] = rest_length


    #----------------- cut and create the placements

    x_start = concrete_cover_left

    for i, data in enumerate(mesh_data):
        shape = data[0]

        if shape.IsValid():
            mesh_type        = shape.GetMeshType()
            mesh_bending_dir = shape.GetMeshBendingDirection()

            mesh_length, mesh_width = AllplanReinf.ReinforcementShapeBuilder.GetMeshData(mesh_type).GetDimensions()

            cut_length = mesh_width if mesh_bending_dir == AllplanReinf.MeshBendingDirection.LongitudinalBars \
                else mesh_length

            place_length = real_length[i]

            while place_length > 0:
                if cut_length < place_length:
                    x_end = x_start + cut_length

                    place_length -= cut_length
                else:
                    x_end = x_start + place_length

                    place_length = 0

                start_pnt = AllplanGeo.TransformCoord.PointGlobal(place_line, x_start)
                end_pnt   = AllplanGeo.TransformCoord.PointGlobal(place_line, x_end)

                x_start = x_end

                mesh_shape = AllplanReinf.BendingShape(shape)

                mesh_shape.Move(AllplanGeo.Vector3D(start_pnt))

                dist_vec = AllplanGeo.Vector3D(start_pnt, end_pnt)

                model_ele_list.append(AllplanReinf.MeshPlacement(position, dist_vec, mesh_shape))

                position += 1

def create_mesh_placement_by_mesh_dimensions(shape,
                                    from_point,
                                    to_point,
                                    position,
                                    concrete_cover_left,
                                    concrete_cover_right,
                                    model_ele_list,
                                    overlap = 0.):
    """
    Create the mesh placement by placement points

    Parameter:  shape                   Mesh shape
                from_point              Placement from point
                to_point                Placement to point
                position                First position number
                concrete_cover_left     Concrete cover at the left placement side
                concrete_cover_right    Concrete cover at the right placement side
                model_ele_list          List with the created placements
                overlap                 Overlap for mesh placements
    """

    place_line = AllplanGeo.Line3D(from_point, to_point)

    real_length = AllplanGeo.CalcLength(place_line) - concrete_cover_left - concrete_cover_right

    #----------------- cut and create the placements
    if shape.IsValid():
        mesh_type        = shape.GetMeshType()
        mesh_bending_dir = shape.GetMeshBendingDirection()

        mesh_length, mesh_width = AllplanReinf.ReinforcementShapeBuilder.GetMeshData(mesh_type).GetDimensions()
        if overlap > mesh_length / 2. + 10 or overlap > mesh_width / 2. + 10:
            overlap = 0
            print("overlap exceeds max value")

        if mesh_bending_dir == AllplanReinf.MeshBendingDirection.LongitudinalBars:
            place_cut_length = mesh_width
            shape_cut_length = mesh_length
        else:
            place_cut_length = mesh_length
            shape_cut_length = mesh_width

        shape_polyline = shape.GetShapePolyline()

        shape_length = AllplanGeo.CalcLength(shape_polyline)

        # Get cutted mesh shapes
        cutted_shapes = []
        cutted_shape_polylines = []

        split_start = 0
        split_end = shape_cut_length
        tol = 1.0e-03
        while shape_length > 0:
            split_points = AllplanGeo.Point3DList()
            if split_start == 0:
                split_points.append(AllplanGeo.TransformCoord.PointGlobal(shape_polyline, split_end))
                res , parts = AllplanGeo.Split(shape_polyline, split_points, tol)
                if res == AllplanGeo.eSplitOk:
                    cutted_shape_polylines.append(parts[0])
                shape_length -= shape_cut_length
                split_start = split_end
                continue

            if overlap:
                split_start -= overlap
                shape_length += overlap
            
            if shape_cut_length < shape_length:
                split_end = split_start + shape_cut_length

                shape_length -= shape_cut_length
            else:
                split_end = split_start + shape_length

                shape_length = 0
            
            split_points.append(AllplanGeo.TransformCoord.PointGlobal(shape_polyline, split_start))
            split_points.append(AllplanGeo.TransformCoord.PointGlobal(shape_polyline, split_end))

            res , parts = AllplanGeo.Split(shape_polyline, split_points, tol)
            if res == AllplanGeo.eSplitOk:
                cutted_shape_polylines.append(parts[1])

            split_start = split_end

        if not cutted_shape_polylines and AllplanGeo.CalcLength(shape_polyline) <= shape_cut_length:
            cutted_shape_polylines.append(shape_polyline)

        for polyline in cutted_shape_polylines:
            cutted_shape = AllplanReinf.BendingShape(polyline, shape.GetBendingRoller(), mesh_type, mesh_bending_dir, 
                                                     shape.GetSteelGrade(), -1, AllplanReinf.BendingShapeType.Freeform)
            cutted_shapes.append(cutted_shape)

        # Get cutted mesh placements
        rest_length = 0
        for shape in cutted_shapes:
            place_length = real_length
            x_start = concrete_cover_left
            last_placement = False
            i = 0 
            
            while place_length > 0:
                if overlap and i:
                    x_start -= overlap
                    place_length += overlap
                if place_cut_length < place_length:
                    x_end = x_start + place_cut_length

                    place_length -= place_cut_length
                else:
                    x_end = x_start + place_length

                    last_placement = True

                if rest_length and i == 0:
                    x_end -= rest_length
                    place_length += rest_length
                    rest_length = 0

                start_pnt = AllplanGeo.TransformCoord.PointGlobal(place_line, x_start)
                end_pnt   = AllplanGeo.TransformCoord.PointGlobal(place_line, x_end)

                x_start = x_end

                mesh_shape = AllplanReinf.BendingShape(shape)

                mesh_shape.Move(AllplanGeo.Vector3D(start_pnt))

                dist_vec = AllplanGeo.Vector3D(start_pnt, end_pnt)

                model_ele_list.append(AllplanReinf.MeshPlacement(position, dist_vec, mesh_shape))

                if last_placement:
                    if place_length < place_cut_length + 10:
                        rest_length = place_cut_length - place_length
                    place_length = 0 

                position += 1
                i += 1

                    