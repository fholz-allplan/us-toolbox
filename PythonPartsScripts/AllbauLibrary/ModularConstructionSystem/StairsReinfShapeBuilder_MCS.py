"""
Implementation of the functions for the creation of the reinforcement shapes
inside a stairs.

The stairs is defined by the following points

                  11
                    |------------------- 10
                 12 |                   |
                    /               8---9
                   /                 |
                  /     /-------------
                 /     / 6           7
                /     /
               /     /
  1         0 /     /
  -----------/     /
  |               /
 2---3           /
     |          /
     ----------/
     4         5
"""

import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_Reinforcement as AllplanReinf
import GeometryValidate as GeometryValidate


class StairsShapeBuilder_MCS:

    #shape 12: modificated
    def create_stairs_shape_type_10_11_12_0_03_04(points, model_angles,
                                                  shape_props, concrete_cover_props,
                                                  start_length, end_length,
                                                  step_height_start, step_height_end, step_height, step_width):

        """
                        -- 10
                       /
                      /
                     /
                    /
                    | 4

        Return: Bar shape in world coordinates

        Parameter:  points                  Geometry points of the stairs
                    model_angles            Angles for the local to global shape transformation
                    shape_props             Shape properties
                    concrete_cover_props    Concrete cover at the sides
                    start_length            Length of the start side
                    end_length              Length of the end side
        """

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        hlp_pnt_l,hlp_pnt_r = StairsShapeBuilder_MCS.create_0_12_step_hlppnt(points, step_height_start, step_height_end, step_height, step_width)

        shape_builder.AddSides([(concrete_cover_props.top),
                                (points[10], points[11], concrete_cover_props.top),
                                (hlp_pnt_r, hlp_pnt_l, concrete_cover_props.top),
                                (AllplanGeo.Point2D(points[0].X,points[3].Y), AllplanGeo.Point2D(points[0].X,points[4].Y), concrete_cover_props.top),
                                (concrete_cover_props.bottom)])

        if start_length:
            shape_builder.SetSideLengthStart(start_length)

        if end_length:
            shape_builder.SetSideLengthEnd(end_length)

        shape = shape_builder.CreateShape(shape_props)


        #----------------- Rotate the shape to the model

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        return shape

    #shape 13: modificated
    def create_stairs_shape_type_12_0(points, model_angles,
                                      shape_props, concrete_cover_props,
                                      start_length, end_length,
                                      step_height_start, step_height_end, step_height, step_width):          
        """
                        12
                       /
                      /
                     /
                    /
                   0

        Return: Bar shape in world coordinates

        Parameter:  points                  Geometry points of the stairs
                    model_angles            Angles for the local to global shape transformation
                    shape_props             Shape properties
                    concrete_cover_props    Concrete cover at the sides
                    start_length            Length of the start side
                    end_length              Length of the end side
        """

        del start_length
        del end_length

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        hlp_pnt_l,hlp_pnt_r = StairsShapeBuilder_MCS.create_0_12_step_hlppnt(points, step_height_start, step_height_end, step_height, step_width)

        shape_builder.AddSides([(concrete_cover_props.top),
                                (hlp_pnt_r, hlp_pnt_l, concrete_cover_props.top),
                                (concrete_cover_props.top)])

        #shape_builder.SetConcreteCoverLineStart(points[7], points[8], concrete_cover_props.top)
        #shape_builder.SetConcreteCoverLineEnd(points[3], points[4], concrete_cover_props.top)

        shape = shape_builder.CreateShape(shape_props)


        #----------------- Rotate the shape to the model

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        return shape


    #shape 18: modificated
    def create_stairs_shape_type_5_6_12_0(points, model_angles,
                                          shape_props, concrete_cover_props,
                                          start_length, end_length,
                                          step_height_start, step_height_end, step_height, step_width):
                                        
        """
                             /'.
                            /  /
                           /  /
                          /  /
                         /  /
                           /

        Return: Bar shape in world coordinates

        Parameter:  points                  Geometry points of the stairs
                    model_angles            Angles for the local to global shape transformation
                    shape_props             Shape properties
                    concrete_cover_props    Concrete cover at the sides
                    start_length            Length of the start side
                    end_length              Length of the end side
        """

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        line1 = AllplanGeo.Line2D(points[5], points[6])
        #line2 = AllplanGeo.Line2D(points[7], points[8])
        line2 = AllplanGeo.Line2D(points[11], points[6])

        hlp_pnt_l,hlp_pnt_r = StairsShapeBuilder_MCS.create_0_12_step_hlppnt(points, step_height_start, step_height_end, step_height, step_width)

        err, off_line1 = AllplanGeo.Offset(concrete_cover_props.bottom, line1)

        if not GeometryValidate.offset(err):
            return

        result, i_pnt = AllplanGeo.IntersectionCalculusEx(off_line1, line2)

        if not GeometryValidate.intersection(result):
            return

        x_end = AllplanGeo.TransformCoord.PointLocal(line1, i_pnt).X

        ortho_pnt = AllplanGeo.Point2D(AllplanGeo.TransformCoord.PointGlobal(line1, AllplanGeo.Point2D(x_end, 1000)))

        shape_builder.AddSides([(concrete_cover_props.top),
                                (points[5], points[6], concrete_cover_props.bottom),
                                (i_pnt, ortho_pnt, concrete_cover_props.top),
                                (hlp_pnt_r, hlp_pnt_l, concrete_cover_props.top),
                                (concrete_cover_props.top)])

        if start_length:
            shape_builder.SetSideLengthStart(start_length)

        if end_length:
            shape_builder.SetSideLengthEnd(end_length)

        shape = shape_builder.CreateShape(shape_props)


        #----------------- Rotate the shape to the model

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        return shape


    #shape 23: new
    def create_stairs_shape_type_5_6(points, model_angles,
                                     shape_props, concrete_cover_props,
                                     start_length, end_length):
        """
                        6
                       /
                      /
                     /
                    /
                   5

        Return: Bar shape in world coordinates

        Parameter:  points                  Geometry points of the stairs
                    model_angles            Angles for the local to global shape transformation
                    shape_props             Shape properties
                    concrete_cover_props    Concrete cover at the sides
                    start_length            Length of the start side
                    end_length              Length of the end side
        """

        del start_length
        del end_length

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        shape_builder.AddSides([(concrete_cover_props.top),
                                (points[5], points[6], concrete_cover_props.top),
                                (concrete_cover_props.top)])

        #shape_builder.SetConcreteCoverLineStart(points[7], points[8], concrete_cover_props.top)
        #shape_builder.SetConcreteCoverLineEnd(points[3], points[4], concrete_cover_props.top)

        shape = shape_builder.CreateShape(shape_props)


        #----------------- Rotate the shape to the model

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        return shape

    #shape 4: new
    def create_stairs_shape_type_0_12_6_7(points, model_angles,
                                          shape_props, concrete_cover_props,
                                          start_length, end_length, 
                                          step_height_start, step_height_end, step_height, step_width):
        """
                           /-------------
                          /            7
                         /
                        /
                       /  0

        Return: Bar shape in world coordinates

        Parameter:  points                  Geometry points of the stairs
                    model_angles            Angles for the local to global shape transformation
                    shape_props             Shape properties
                    concrete_cover_props    Concrete cover at the sides
                    start_length            Length of the start side
                    end_length              Length of the end side
        """
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        hlp_pnt_l,hlp_pnt_r = StairsShapeBuilder_MCS.create_0_12_step_hlppnt(points, step_height_start, step_height_end, step_height, step_width)

        shape_builder.AddSides([(concrete_cover_props.top),
                                (hlp_pnt_l, hlp_pnt_r, -concrete_cover_props.top),
                                (points[6], points[7], concrete_cover_props.bottom),
                                (concrete_cover_props.top)])

        if start_length:
            shape_builder.SetSideLengthStart(start_length)

        if end_length:
            shape_builder.SetSideLengthEnd(end_length)

        shape = shape_builder.CreateShape(shape_props)


        #----------------- Rotate the shape to the model

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        return shape

    #shape 16: modificated
    def create_stairs_shape_type_0_12_6_7_8_10_11(points, model_angles,
                                                  shape_props, concrete_cover_props,
                                                  start_length, end_length,
                                                  step_height_start, step_height_end, step_height, step_width):
        """
                  11 -----
                          |
                      /--- 7
                     /
                    /
                   /
                  /
                 /
                / 0

        Return: Bar shape in world coordinates

        Parameter:  points                  Geometry points of the stairs
                    model_angles            Angles for the local to global shape transformation
                    shape_props             Shape properties
                    concrete_cover_props    Concrete cover at the sides
                    start_length            Length of the start side
                    end_length              Length of the end side
        """

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        hlp_pnt_l,hlp_pnt_r = StairsShapeBuilder_MCS.create_0_12_step_hlppnt(points, step_height_start, step_height_end, step_height, step_width)

        shape_builder.AddSides([(concrete_cover_props.top),
                                (hlp_pnt_l, hlp_pnt_r, -concrete_cover_props.top),
                                (points[6], points[7], concrete_cover_props.bottom),
                                (points[7], points[8], concrete_cover_props.top),
                                (points[10], points[11], concrete_cover_props.top),
                                (concrete_cover_props.top)])

        if start_length:
            shape_builder.SetSideLengthStart(start_length)

        if end_length:
            shape_builder.SetSideLengthEnd(end_length)

        shape = shape_builder.CreateShape(shape_props)


        #----------------- Rotate the shape to the model

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        return shape

    #shape 3: modificated
    def create_stairs_shape_type_4_5_0_12(points, model_angles,
                                          shape_props, concrete_cover_props,
                                          start_length, end_length,
                                          step_height_start, step_height_end, step_height, step_width):

        """
                          / 12
                         /
                        /
            4----------/

        Return: Bar shape in world coordinates

        Parameter:  points                  Geometry points of the stairs
                    model_angles            Angles for the local to global shape transformation
                    shape_props             Shape properties
                    concrete_cover_props    Concrete cover at the sides
                    start_length            Length of the start side
                    end_length              Length of the end side
        """

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        hlp_pnt_l,hlp_pnt_r = StairsShapeBuilder_MCS.create_0_12_step_hlppnt(points, step_height_start, step_height_end, step_height, step_width)

        shape_builder.AddSides([(concrete_cover_props.top),
                                (points[4], points[5], concrete_cover_props.bottom),
                                (hlp_pnt_l, hlp_pnt_r, -concrete_cover_props.top),
                                (concrete_cover_props.top)])

        if start_length:
            shape_builder.SetSideLengthStart(start_length)

        if end_length:
            shape_builder.SetSideLengthEnd(end_length)

        shape = shape_builder.CreateShape(shape_props)


        #----------------- Rotate the shape to the model

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        return shape

    #shape 20: modificated    
    def create_stairs_shape_type_8_9_10_11_12_0(points, model_angles,
                                                shape_props, concrete_cover_props,
                                                start_length, end_length,
                                                step_height_start, step_height_end, step_height, step_width):

        """
                           /------------- 10
                          /             |
                         /            --- 9
                        /
                       /  0

        Return: Bar shape in world coordinates

        Parameter:  points                  Geometry points of the stairs
                    model_angles            Angles for the local to global shape transformation
                    shape_props             Shape properties
                    concrete_cover_props    Concrete cover at the sides
                    start_length            Length of the start side
                    end_length              Length of the end side
        """

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        hlp_pnt_l,hlp_pnt_r = StairsShapeBuilder_MCS.create_0_12_step_hlppnt(points, step_height_start, step_height_end, step_height, step_width)

        shape_builder.AddSides([(concrete_cover_props.top),
                                (points[8], points[9], concrete_cover_props.top),
                                (points[9], points[10], concrete_cover_props.top),
                                (points[10], points[11], concrete_cover_props.top),
                                (hlp_pnt_r, hlp_pnt_l, concrete_cover_props.top),
                                (concrete_cover_props.top)])

        if start_length:
            shape_builder.SetSideLengthStart(start_length)

        if end_length:
            shape_builder.SetSideLengthEnd(end_length)

        shape = shape_builder.CreateShape(shape_props)


        #----------------- Rotate the shape to the model

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        return shape

    #shape 5: modificated
    def create_stairs_shape_type_10_11_12_0(points, model_angles,
                                            shape_props, concrete_cover_props,
                                            start_length, end_length,
                                            step_height_start, step_height_end, step_height, step_width):

        """
                           /-------------
                          /            10
                         /
                        /
                       /  0

        Return: Bar shape in world coordinates

        Parameter:  points                  Geometry points of the stairs
                    model_angles            Angles for the local to global shape transformation
                    shape_props             Shape properties
                    concrete_cover_props    Concrete cover at the sides
                    start_length            Length of the start side
                    end_length              Length of the end side
        """

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        hlp_pnt_l,hlp_pnt_r = StairsShapeBuilder_MCS.create_0_12_step_hlppnt(points, step_height_start, step_height_end, step_height, step_width)

        shape_builder.AddSides([(concrete_cover_props.top),
                                (points[10], points[11], concrete_cover_props.top),
                                (hlp_pnt_r, hlp_pnt_l, concrete_cover_props.top),
                                (concrete_cover_props.top)])

        if start_length:
            shape_builder.SetSideLengthStart(start_length)

        if end_length:
            shape_builder.SetSideLengthEnd(end_length)
        else:
            shape_builder.SetConcreteCoverLineEnd(points[4], points[5], concrete_cover_props.bottom)

        shape = shape_builder.CreateShape(shape_props)


        #----------------- Rotate the shape to the model

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        return shape

    #shape 6: modificated
    def create_stairs_shape_type_10_11_12_0_5_4(points, model_angles,
                                                shape_props, concrete_cover_props,
                                                start_length, end_length,
                                                step_height_start, step_height_end, step_height, step_width):
        """
                           /-------------
                          /            10
                         /
                        / 0
                       /
               4 ------

        Return: Bar shape in world coordinates

        Parameter:  points                  Geometry points of the stairs
                    model_angles            Angles for the local to global shape transformation
                    shape_props             Shape properties
                    concrete_cover_props    Concrete cover at the sides
                    start_length            Length of the start side
                    end_length              Length of the end side
        """

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        hlp_pnt_l,hlp_pnt_r = StairsShapeBuilder_MCS.create_0_12_step_hlppnt(points, step_height_start, step_height_end, step_height, step_width)

        shape_builder.AddSides([(concrete_cover_props.top),
                                (points[10], points[11], concrete_cover_props.top),
                                (hlp_pnt_r, hlp_pnt_l, concrete_cover_props.top),
                                (points[5], points[4], -concrete_cover_props.bottom),
                                (concrete_cover_props.top)])

        if start_length:
            shape_builder.SetSideLengthStart(start_length)

        if end_length:
            shape_builder.SetSideLengthEnd(end_length)
        else:
            shape_builder.SetConcreteCoverLineEnd(points[5], points[4], concrete_cover_props.bottom)

        shape = shape_builder.CreateShape(shape_props)


        #----------------- Rotate the shape to the model

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        return shape



    #shape 17: modificated
    def create_stairs_shape_type_12_0_5_6(points, model_angles,
                                          shape_props, concrete_cover_props,
                                          start_length, end_length,
                                          step_height_start, step_height_end, step_height, step_width):
        """
                             /
                            /  /
                           /  /
                          /  /
                         /  /
                         './

        Return: Bar shape in world coordinates

        Parameter:  points                  Geometry points of the stairs
                    model_angles            Angles for the local to global shape transformation
                    shape_props             Shape properties
                    concrete_cover_props    Concrete cover at the sides
                    start_length            Length of the start side
                    end_length              Length of the end side
        """

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        line = AllplanGeo.Line2D(points[5], points[6])

        ortho_pnt = AllplanGeo.Point2D(AllplanGeo.TransformCoord.PointGlobal(line, AllplanGeo.Point2D(0, 1000)))

        hlp_pnt_l,hlp_pnt_r = StairsShapeBuilder_MCS.create_0_12_step_hlppnt(points, step_height_start, step_height_end, step_height, step_width)

        shape_builder.AddSides([(concrete_cover_props.top),
                                (hlp_pnt_r, hlp_pnt_l, concrete_cover_props.top),
                                (ortho_pnt, points[5], concrete_cover_props.top),
                                (points[5], points[6], concrete_cover_props.bottom),
                                (concrete_cover_props.top)])

        if start_length:
            shape_builder.SetSideLengthStart(start_length)

        if end_length:
            shape_builder.SetSideLengthEnd(end_length)

        shape = shape_builder.CreateShape(shape_props)


        #----------------- Rotate the shape to the model

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        return shape

############################################################################################################

    def create_0_12_step_hlppnt(points, step_height_start, step_height_end, step_height, step_width):
        """
        Create the helppoints for the reinforcement by using different height for the first and last step
                          11
                            |-------
                         12 |       
                            /       
                           /        
                          /    
                         /    
                        /   
                       /     
                    0 /     
              -------/     
                      
     
        Return: Bar shape in world coordinates

        Parameter:  points                  Geometry points of the stairs
                    model_angles            Angles for the local to global shape transformation
                    shape_props             Shape properties
                    concrete_cover_props    Concrete cover at the sides
                    start_length            Length of the start side
                    end_length              Length of the end side
        """
        hlp_pnt_l = AllplanGeo.Point2D()
        hlp_pnt_r = AllplanGeo.Point2D()

        if  step_height_start == step_height and step_height_start == step_height_end :
            hlp_pnt_l = points[0] 
            hlp_pnt_r = points[12] 

        elif step_height_start < step_height:   #und step_height_end beliebig
            hlp_pnt_l = points[0] - AllplanGeo.Point2D(0, step_height - step_height_start)
            hlp_pnt_r = points[12] 
        else:                                   #step_height_start >= step_height
            hlp_pnt_l = points[0]
            hlp_pnt_r = points[12] - AllplanGeo.Point2D(0, (step_height_start - step_height))

        return hlp_pnt_l, hlp_pnt_r


 #################################################################################
    """

                      11
                        |------------------- 10
                     12 |                   |
                        /               8---9
                       /                 |
                      /     /-------------
                     /     / 6           7
                    /     /
                   /     /
      1         0 /     /
      -----------/     /
      |               /
     2---3           /
         |          /
         ----------/
         4         5
    """

    #shapes for crossbars
    def create_stairs_shape_type_cross_bottom_4_5_6_7(points, model_angles,
                                                      shape_props, concrete_cover_props,
                                                      start_length, end_length):
        """
                            /-------------
                           / 6           7
                          /
                         /
                        /
                       /
                      /
                     /
                    /
         ----------/
         4         5

        Return: Bar shape in world coordinates

        Parameter:  points                  Geometry points of the stairs
                    model_angles            Angles for the local to global shape transformation
                    shape_props             Shape properties
                    concrete_cover_props    Concrete cover at the sides
                    start_length            Length of the start side
                    end_length              Length of the end side
        """

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        shape_builder.AddSides([(concrete_cover_props.top),
                                (points[4], points[5], concrete_cover_props.bottom),
                                (points[5], points[6], concrete_cover_props.bottom),
                                (points[6], points[7], concrete_cover_props.bottom),
                                (concrete_cover_props.top)])

        if start_length:
            shape_builder.SetSideLengthStart(start_length)

        if end_length:
            shape_builder.SetSideLengthEnd(end_length)

        shape = shape_builder.CreateShape(shape_props)


        #----------------- Rotate the shape to the model

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        return shape

    #shapes for crossbars
    def create_stairs_shape_type_cross_top_10_11_0_1(points, model_angles,
                                                     shape_props, concrete_cover_props,
                                                     start_length, end_length,
                                                     step_height_start, step_height_end, step_height, step_width):

        """
                      11
                        |------------------- 10
                     12 |                   
                        /              
                       /                 
                      /     
                     /    
                    /     
                   /     
      1         0 /     
      -----------/                   


        Return: Bar shape in world coordinates

        Parameter:  points                  Geometry points of the stairs
                    model_angles            Angles for the local to global shape transformation
                    shape_props             Shape properties
                    concrete_cover_props    Concrete cover at the sides
                    start_length            Length of the start side
                    end_length              Length of the end side
        """

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        hlp_pnt_l,hlp_pnt_r = StairsShapeBuilder_MCS.create_0_12_step_hlppnt(points, step_height_start, step_height_end, step_height, step_width)

        shape_builder.AddSides([(concrete_cover_props.top),
                                (points[10], points[11], concrete_cover_props.top),
                                (hlp_pnt_r, hlp_pnt_l, concrete_cover_props.top),
                                (points[0], points[1], concrete_cover_props.top),
                                (concrete_cover_props.top)])

        if start_length:
            shape_builder.SetSideLengthStart(start_length)

        if end_length:
            shape_builder.SetSideLengthEnd(end_length)

        shape = shape_builder.CreateShape(shape_props)


        #----------------- Rotate the shape to the model

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        return shape