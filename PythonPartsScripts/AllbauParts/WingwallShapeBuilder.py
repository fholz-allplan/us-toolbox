import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_Reinforcement as AllplanReinf
import NemAll_Python_Utility as AllplanUtil
import StdReinfShapeBuilder.GeneralReinfShapeBuilder as GeneralShapeBuilder

class WingwallShapeBuilder:

    def create_open_stirrup_with_user_hooks(length, width,
                        model_angles,
                        shape_props,
                        concrete_cover_props,
                        is_hooks_included,
                        start_hook       = 0,
                        end_hook         = 0,
                        start_hook_angle = 90.0,
                        end_hook_angle   = 90.0,
                        hook_type        = -1):
        """
        Create a stirrup

        Return: Bar shape of the stirrup in world coordinates

        Parameter:  length                  Length of the geometry side
                    width                   Width of the geometry side
                    model_angles            Angles for the local to global shape transformation
                    shape_props             Shape properties
                    concrete_cover_props    Concrete cover at the sides
                    is_hooks_included           Build hooks or no
                    start_hook              Create a hook at the start point:
                                            -1 = no / 0 = calculate / >0 = value
                    end_hook                Create a hook at the end point:
                                            -1 = no / 0 = calculate / >0 = value
                    start_hook_angle        Create a hook with specified angle [-180, 180]:
                                            default is 90°
                    end_hook_angle          Create a hook with specified angle [-180, 180]:
                                            default is 90°
                    hook_type               Type of the hooks, -1 set type from angle
        """

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        shape_builder.AddPoints([(AllplanGeo.Point2D(0, width), concrete_cover_props.top),
                                 (AllplanGeo.Point2D(0, 0), concrete_cover_props.left),
                                 (AllplanGeo.Point2D(length, 0), concrete_cover_props.bottom),
                                 (AllplanGeo.Point2D(length, width), concrete_cover_props.right),
                                 (concrete_cover_props.top)])
        if is_hooks_included:
            if start_hook >= 0:
                shape_builder.SetHookStart(start_hook, start_hook_angle,
                                           GeneralShapeBuilder.get_hook_type_from_angle(hook_type, start_hook_angle))

            if end_hook >= 0:
                shape_builder.SetHookEnd(end_hook, end_hook_angle,
                                         GeneralShapeBuilder.get_hook_type_from_angle(hook_type, end_hook_angle))

        shape = shape_builder.CreateShape(shape_props)


        #----------------- Rotate the shape in the model

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        return shape

    def create_stirrup_with_user_hooks(length, width,
                                   model_angles,
                                   shape_props,
                                   concrete_cover_props,
                                   stirrup_type,
                                   is_hooks_included,
                                   hook_length_start,
                                   hook_angle_start,
                                   hook_length_end,
                                   hook_angle_end):

        """
        Create a stirrup

        Return: Bar shape of the stirrup in world coordinates

        Parameter:  length                      Length of the geometry side
                    width                       Width of the geometry side
                    model_angles                Angles for the local to global shape transformation
                    shape_props                 Shape properties
                    concrete_cover_props        Concrete cover at the sides
                    stirrup_type                Type of the stirrup
                    is_hooks_included           Build hooks or no
                    hook_length_start           Hook length at the start point: 0 = calculate / >0 = value
                    hook_angle_start            Hook angle at the start point: 0 = calculate / not 0 = value
                    hook_length_end             Hook length at the end point: 0 = calculate / >0 = value
                    hook_angle_end              Hook angle at the end point: 0 = calculate / not 0 = value
        """
        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        shape_builder.AddPoints([(AllplanGeo.Point2D(length, width), concrete_cover_props.top),
                                 (AllplanGeo.Point2D(0, width), concrete_cover_props.top),
                                 (AllplanGeo.Point2D(0, 0), concrete_cover_props.left),
                                 (AllplanGeo.Point2D(length, 0), concrete_cover_props.bottom),
                                 (AllplanGeo.Point2D(length, width), concrete_cover_props.right),
                                 (concrete_cover_props.top)])

        if stirrup_type == AllplanReinf.StirrupType.Torsion:
            shape_builder.AddPoint(AllplanGeo.Point2D(0, width), concrete_cover_props.top, 0)

        if is_hooks_included:
            if hook_length_start > 0  and  hook_angle_start != 0:
                shape_builder.SetHookStart(hook_length_start, hook_angle_start, AllplanReinf.HookType.eStirrup)

            elif hook_length_start > 0:
                shape_builder.SetHookStart(hook_length_start, 0, AllplanReinf.HookType.eStirrup)

            if hook_length_end > 0  and  hook_angle_end != 0:
                shape_builder.SetHookEnd(hook_length_end, hook_angle_end, AllplanReinf.HookType.eStirrup)

            elif hook_length_end > 0:
                shape_builder.SetHookEnd(hook_length_end, 0, AllplanReinf.HookType.eStirrup)

        shape = shape_builder.CreateStirrup(shape_props,
                                            stirrup_type)


        #----------------- Rotate the shape in the model

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        return shape

    def create_longitudinal_shape_with_user_hooks(length, model_angles,
                                              shape_props,
                                              concrete_cover_props,
                                              is_hooks_included,
                                              start_hook       = 0,
                                              end_hook         = 0,
                                              start_hook_angle = 90.0,
                                              end_hook_angle   = 90.0,
                                              hook_type_start  = -1,
                                              hook_type_end    = -1):
        """
        Create a longitudinal shape with user defined hooks

        Return: Bar shape of the longitudinal shape in world coordinates

        Parameter:  length                      Length of the geometry side
                    model_angles                Angles for the local to global shape transformation
                    shape_props                 Shape properties
                    concrete_cover_props        Concrete cover properties: needed left, right, bottom
                    is_hooks_included           Build hooks or no
                    start_hook                  Create a hook at the start point:
                                                -1 = no / 0 = calculate / >0 = value
                    end_hook                    Create a hook at the end point:
                                                -1 = no / 0 = calculate / >0 = value
                    start_hook_angle            Create a hook with specified angle [-180, 180]:
                                                default is 90°
                    end_hook_angle              Create a hook with specified angle [-180, 180]:
                                                default is 90°
                    hook_type_start             Type of the hook at the start point, -1 set type from angle
                    hook_type_end               Type of the hook at the end point, -1 set type from angle
        """

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        shape_builder.AddPoints([(AllplanGeo.Point2D(), concrete_cover_props.left),
                                 (AllplanGeo.Point2D(length, 0), concrete_cover_props.bottom),
                                 (concrete_cover_props.right)])

        if is_hooks_included:
            if start_hook >= 0:
                shape_builder.SetHookStart(start_hook, start_hook_angle,
                                           GeneralShapeBuilder.get_hook_type_from_angle(hook_type_start, start_hook_angle))

            if end_hook >= 0:
                shape_builder.SetHookEnd(end_hook, end_hook_angle,
                                         GeneralShapeBuilder.get_hook_type_from_angle(hook_type_end, end_hook_angle))

        shape = shape_builder.CreateShape(shape_props)


        #----------------- Rotate the shape to the model

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        return shape



    def create_linear_shape(start_point,
                            end_point,
                            model_angles,
                            shape_props,
                            concrete_cover_props,
                            is_hooks_included,
                            start_hook=0,
                            end_hook=0,
                            start_hook_angle=90,
                            end_hook_angle=90):

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        shape_builder.AddPoints([(start_point, concrete_cover_props.left),
                                 (end_point, concrete_cover_props.right),
                                 (concrete_cover_props.bottom)])

        if is_hooks_included:
            if start_hook == 0:
                shape_builder.SetAnchorageHookStart(start_hook_angle)
            elif start_hook > 0:
                shape_builder.SetHookStart(start_hook, start_hook_angle, AllplanReinf.HookType.eAnchorage)

            if end_hook == 0:
                shape_builder.SetAnchorageHookEnd(end_hook_angle)
            elif end_hook > 0:
                shape_builder.SetHookEnd(end_hook, end_hook_angle, AllplanReinf.HookType.eAnchorage)

        shape = shape_builder.CreateShape(shape_props)

        #----------------- Rotate the shape to the model

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        return shape



    def create_l_shape_with_hooks(length,
                                  width,
                                  model_angles,
                                  shape_props,
                                  concrete_cover_props,
                                  is_hooks_included,
                                  start_hook=0,
                                  end_hook=0,
                                  start_hook_angle=90,
                                  end_hook_angle=90):
        """
        Create a L shape with hooks

        Return: Bar shape of the L shape in world coordinates

        Parameter:  length                      Length of the l shape
                    width                       Width of the l shape
                    model_angles                Angles for the local to global shape transformation
                    shape_props                 Shape properties
                    concrete_cover_props        Concrete cover properties: needed left, right, bottom
                    is_hooks_included           Build hooks or no
                    start_hook                  Create an anchorage hook at the start point:
                                                -1 = no / 0 = calculate / >0 = value
                    end_hook                    Create an anchorage hook at the end point::
                                                -1 = no / 0 = calculate / >0 = value
                    start_hook_angle            Create a hook with specified angle [-180, 180]:
                                                default is 90°
                    end_hook_angle              Create a hook with specified angle [-180, 180]:
                                                default is 90°
        """

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        shape_builder.AddPoints([(AllplanGeo.Point2D(), concrete_cover_props.left),
                                 (AllplanGeo.Point2D(length, 0), concrete_cover_props.bottom),
                                 (AllplanGeo.Point2D(length, width), concrete_cover_props.right),
                                 (concrete_cover_props.top)])

        if is_hooks_included:
            shape_builder.SetHookStart(start_hook, start_hook_angle, AllplanReinf.HookType.eAnchorage)
            shape_builder.SetHookEnd(end_hook, end_hook_angle, AllplanReinf.HookType.eAnchorage)

        shape = shape_builder.CreateShape(shape_props)


        #----------------- Rotate the shape to the model

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        return shape


    def create_l_shape_with_hooks_mirror(length,
                                         width,
                                         model_angles,
                                         shape_props,
                                         concrete_cover_props,
                                         is_hooks_included,
                                         start_hook=0,
                                         end_hook=0,
                                         start_hook_angle=90,
                                         end_hook_angle=90):

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        if start_hook_angle == 0:
            shape_builder.AddPoints([(AllplanGeo.Point2D(0, width + start_hook), concrete_cover_props.top),
                                 (AllplanGeo.Point2D(), concrete_cover_props.left),
                                 (AllplanGeo.Point2D(length, 0), concrete_cover_props.right),
                                 (concrete_cover_props.bottom)])
        else:
            shape_builder.AddPoints([(AllplanGeo.Point2D(0, width), concrete_cover_props.top),
                                 (AllplanGeo.Point2D(), concrete_cover_props.left),
                                 (AllplanGeo.Point2D(length, 0), concrete_cover_props.right),
                                 (concrete_cover_props.bottom)])

        if is_hooks_included:
            if start_hook_angle != 0:
                shape_builder.SetHookStart(start_hook, start_hook_angle, AllplanReinf.HookType.eAnchorage)

            shape_builder.SetHookEnd(end_hook, end_hook_angle, AllplanReinf.HookType.eAnchorage)

        shape = shape_builder.CreateShape(shape_props)


        #----------------- Rotate the shape to the model

        if shape.IsValid() is True:
            shape.Rotate(model_angles)

        return shape