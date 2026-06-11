"""
Implementation of the functions for the creation of the general reinforcement shapes
"""

import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_Reinforcement as AllplanReinf

def get_hook_type_from_angle(hook_type, hook_angle):
    """
    Create a longitudinal shape with hooks

    Parameter:  hook_angle  Hook angle
                hook_type   Type of the hooks, -1 = set type from angle

    Return: Bar shape of the longitudinal shape in world coordinates
    Examples:
    HookType = 1  --> .eStirrup
    HookType = 2  --> .eAngle
    HookType = 3  --> .eAnchorage
    """

    if hook_type != -1:
        return hook_type

    if abs(hook_angle) < 134:
        return AllplanReinf.HookType.eAngle

    return  AllplanReinf.HookType.eStirrup


def create_stirrup_MCS(stir_type,
                       length, width,
                       points,
                       model_angles,
                       shape_props,
                       concrete_cover_props,
                       stirrup_type=AllplanReinf.StirrupType.Normal,
                       start_hook       = 0.0,
                       end_hook         = 0.0,
                       start_hook_angle = 90.0,
                       end_hook_angle   = 90.0,
                       hook_type = -1 ):
    """
    Create a stirrup with hooks

    Return: Bar shape of the stirrup in world coordinates
      
    Parameter:  stir_type                   Stirrup Type
                                            1=Bügel geschlossen(L+B) + Hooks 
                                            2=Torsionsbügel(L+B) + Hooks 
                                            3=Rautenbügel(L+B) + Hooks 
                                            9=N-Eckbügel(Punkte) + Hooks
                length                      Length of the geometry side
                width                       Width of the geometry side
                points                      Points of the geometry side (min. 2 points)
                model_angles                Angles for the local to global shape transformation
                shape_props                 Shape properties
                concrete_cover_props        Concrete cover properties: needed left, right, bottom
        #       stirrup_type                Type of the stirrup
                start_hook                  Create an anchorage hook at the start point:
                                            -1 = no / 0 = calculate / >0 = value
                end_hook                    Create an anchorage hook at the end point::
                                            -1 = no / 0 = calculate / >0 = value
                start_hook_angle            Create a hook with specified angle [-180, 180]:
                                            default is 90°
                end_hook_angle              Create a hook with specified angle [-180, 180]:
                                            default is 90°
                hook_type                   Type of the hooks, -1 = set type from angle

                Examples:
                - hook_lenght automaticly.    0,0,90,135,-1
                - automatisch den Hakentyp + Hakenlänge aus dem Winkel berechnen lassen: 0,0,90,90,-1
                - ist identisch mit: 5 x weglassen !,,,,
                - ohne Haken: -1,-1,,,
                - Hackenlänge vorgeben: 200,300,,, (2x90° Winkel)
                - automatisch den Hakentyp und Hakenlänge aus dem Winkel berechnen lassen: 0,0,-90,125,-1
                - Hakentyp + Hakenlänge vorgeben: 100,100,-90,-135, AllplanReinf.HookType.eStirrup   (=1)
                - Hakentyp + Hakenlänge vorgeben: 100,100,-90,-135, AllplanReinf.HookType.eAngle     (=2)
               -  Hakentyp + Hakenlänge vorgeben: 100,100,-90,-135, AllplanReinf.HookType.eAnchorage (=3)
    """
    shape_builder = AllplanReinf.ReinforcementShapeBuilder()

    if stir_type == 1:    # stirrup, closed
        shape_builder.AddPoints([(AllplanGeo.Point2D(length, width), concrete_cover_props.right),
                                 (AllplanGeo.Point2D(0, width), concrete_cover_props.top),
                                 (AllplanGeo.Point2D(0, 0), concrete_cover_props.left),
                                 (AllplanGeo.Point2D(length, 0), concrete_cover_props.bottom),
                                 (AllplanGeo.Point2D(length, width), concrete_cover_props.right),
                                 (concrete_cover_props.top)])

        if start_hook >= 0:
            shape_builder.SetHookStart(start_hook, start_hook_angle, 
                                       get_hook_type_from_angle(hook_type, start_hook_angle))

        if end_hook >= 0:
            shape_builder.SetHookEnd(end_hook,end_hook_angle,
                                       get_hook_type_from_angle(hook_type, end_hook_angle))


        shape = shape_builder.CreateShape(shape_props)
       
              
    elif stir_type == 2:    # torsion stirrup
        shape_builder.AddPoints([(AllplanGeo.Point2D(length, width), concrete_cover_props.right),
                                 (AllplanGeo.Point2D(0, width), concrete_cover_props.top),
                                 (AllplanGeo.Point2D(0, 0), concrete_cover_props.left),
                                 (AllplanGeo.Point2D(length, 0), concrete_cover_props.bottom),
                                 (AllplanGeo.Point2D(length, width), concrete_cover_props.right),
                                 (AllplanGeo.Point2D(0, width), concrete_cover_props.top),
                                 (concrete_cover_props.left)
                                 ])

        if start_hook >= 0:
            shape_builder.SetHookStart(start_hook, start_hook_angle, 
                                       get_hook_type_from_angle(hook_type, start_hook_angle))

        if end_hook >= 0:
            shape_builder.SetHookEnd(end_hook,end_hook_angle,
                                       get_hook_type_from_angle(hook_type, end_hook_angle))


        shape = shape_builder.CreateShape(shape_props)


    elif stir_type == 3:    # diamond stirrup
        shape_builder.AddPoints([(AllplanGeo.Point2D(length/2., 0.), concrete_cover_props.top),
                                 (AllplanGeo.Point2D(length, width/2.), concrete_cover_props.top),
                                 (AllplanGeo.Point2D(length/2., width), concrete_cover_props.left),
                                 (AllplanGeo.Point2D(0., width/2.), concrete_cover_props.bottom),
                                 (AllplanGeo.Point2D(length/2., 0.), concrete_cover_props.right),
                                 (concrete_cover_props.top)])

        if start_hook >= 0:
            shape_builder.SetHookStart(start_hook, start_hook_angle, 
                                       get_hook_type_from_angle(hook_type, start_hook_angle))

        if end_hook >= 0:
            shape_builder.SetHookEnd(end_hook,end_hook_angle,
                                       get_hook_type_from_angle(hook_type, end_hook_angle))


        shape = shape_builder.CreateShape(shape_props)

        
    elif stir_type == 4:    # u-link

        shape_builder.AddPoints([(points[0], concrete_cover_props.top),
                                 (points[1], concrete_cover_props.left),
                                 (points[2], concrete_cover_props.bottom),
                                 (points[3], concrete_cover_props.right),
                                 (concrete_cover_props.top)])

        if start_hook >= 0:
            shape_builder.SetHookStart(start_hook, start_hook_angle, 
                                       get_hook_type_from_angle(hook_type, start_hook_angle))

        if end_hook >= 0:
            shape_builder.SetHookEnd(end_hook,end_hook_angle,
                                       get_hook_type_from_angle(hook_type, end_hook_angle))


        shape = shape_builder.CreateShape(shape_props)
        

    elif stir_type == 9:    # n-edges stirrup
        for point in points:
            shape_builder.AddPoints([(AllplanGeo.Point2D(point), concrete_cover),(concrete_cover)])

        if start_hook == 0:
            shape_builder.SetAnchorageHookStart(90)
        elif start_hook > 0:
            shape_builder.SetHookStart(start_hook, 90, AllplanReinf.HookType.eAnchorage)

        if end_hook == 0:
            shape_builder.SetAnchorageHookEnd(90)
        elif end_hook > 0:
            shape_builder.SetHookEnd(end_hook, 90, AllplanReinf.HookType.eAnchorage)
    else:
        pass

    #----------------- Create the shape

    #shape = shape_builder.CreateShape(shape_props)

    #----------------- Rotate the shape to the model

    if shape.IsValid() is True:
        shape.Rotate(model_angles)

    return shape