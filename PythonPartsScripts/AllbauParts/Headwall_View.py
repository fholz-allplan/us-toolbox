# Initial development – Allbau Software GmbH, http://www.allplan-tools.de

import math

import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_Reinforcement as AllplanReinf
import NemAll_Python_Utility as AllplanUtility


from StdReinfShapeBuilder.RotationAngles import RotationAngles

class HeadwallView:
    """
    Definition of class for Associative views for Headwall object
    """
    view_mat_dict = {'Top': RotationAngles(0, 0, 0).get_rotation_matrix(),
                     'Front': RotationAngles(-90, 0, 0).get_rotation_matrix(),
                     'Back': RotationAngles(-90, 180, 0).get_rotation_matrix(),
                     'Left': RotationAngles(-90, 90, 0).get_rotation_matrix(),
                     'Right': RotationAngles(-90, -90, 0).get_rotation_matrix(),
                     }

    def __init__(self, headwall):
        """
        Constructor

        Args:
            headwall : Headwall - Ref to caller
        """
        self.view_ele_list = []
        self.headwall = headwall

        # Dim offset data
        self.plan_view_dim_offset_data = self.headwall.plan_view_dim_offset_data
        self.front_view_dim_offset_data = self.headwall.front_view_dim_offset_data
        self.side_view_dim_offset_data = self.headwall.side_view_dim_offset_data

        #self.scale = headwall.doc.GetScalingFactor()

        self.min_lev, self.max_lev = self.__get_min_max_level()
        
        self.dim_prop = AllplanBasisElements.DimensionProperties(self.headwall.doc,
                                                                 AllplanBasisElements.Dimensioning.eDimensionLine)
        self.text_prop = AllplanBasisElements.TextProperties()
        self.text_prop.Alignment = AllplanBasisElements.TextAlignment.eMiddleMiddle

        label_prop = AllplanReinf.ReinforcementLabelProperties()
            
        label_prop.ShowPositionNumber   = self.headwall.reinf_label_options["show_pos_number"]
        label_prop.ShowBarDiameter      = self.headwall.reinf_label_options["show_diameter"]
        label_prop.ShowSteelGrade       = self.headwall.reinf_label_options["show_steel_grade"]
        label_prop.ShowBarDistance      = self.headwall.reinf_label_options["show_distance"]
        label_prop.ShowBarLength        = False
        label_prop.ShowBendingShape     = self.headwall.reinf_label_options["show_benging_shape"]

        # ----------------- general section properties
        gen_sec_props = self.__get_general_sect_props()
                
        # ----------------- Plan View Creation
        plan_sec_props = gen_sec_props
        base_point = self.headwall.plan_view_base_point
        label_offset = self.headwall.plan_view_label_offset

        # ----------------- section definition data
        section_def_data = AllplanBasisElements.SectionDefinitionData()

        # ----------------- get section body
        section_def_data.SectionBody = self.__get_section_body()

        # ----------------- get clipping path
        dist = 0.5 * self.headwall.slab_width + self.headwall.wall_thickness + 100

        section_path = AllplanGeo.Polyline2D()
        section_path += AllplanGeo.Point2D(-dist, -100)
        section_path += AllplanGeo.Point2D(dist, -100)
        section_path += AllplanGeo.Point2D(dist, self.headwall.floor_length + 100)
        section_path += AllplanGeo.Point2D(-dist, self.headwall.floor_length + 100)
        section_path += AllplanGeo.Point2D(-dist, -100)
        section_def_data.ClippingPath = section_path
        section_def_data.DirectionVector = AllplanGeo.Vector3D(0, 0, -1)  # <-- View direction

        definition_properties = AllplanBasisElements.SectionDefinitionProperties()

        # ----------------- Setting clip_path height properties
        clip_path_prop = definition_properties.ClippingPathProperties

        clip_path_prop.IsHeightFromElementOn = False

        clip_path_prop.BottomLevel = self.min_lev
        clip_path_prop.TopLevel = self.max_lev

        # ----------------- reinit
        definition_properties = AllplanBasisElements.SectionDefinitionProperties()
        definition_properties.ClippingPathProperties = clip_path_prop

        section_def_data.DefinitionProperties = definition_properties

        # ----------------- Text labeling the view
        view_label = AllplanBasisElements.TextElement(self.headwall.com_prop, self.text_prop, "Plan view",
                                                      base_point + AllplanGeo.Vector2D(dist, -self.headwall.floor_length - label_offset))
        
        dim_lines = self.__get_plan_view_dims()

        # ----------------- Reinforcement labels
        labels = AllplanReinf.ReinforcementLabelList()
        if self.headwall.create_slab_bar_label and self.headwall.labeled_slab_bar_number:
            label = AllplanReinf.ReinforcementLabel(AllplanReinf.Bar, AllplanReinf.LabelWithPointer, self.headwall.labeled_slab_bar_number, label_prop,
                                                 1, 0.4, AllplanGeo.Vector2D(self.headwall.slab_width + self.headwall.slab_bar_label_offset, 0), AllplanGeo.Angle())
            labels.append(label)


        view_ele = AllplanBasisElements.ViewSectionElement()

        plan_sec_props.PlacementPoint = base_point

        view_ele.GeneralSectionProperties = plan_sec_props
        view_ele.ViewMatrix               = self.__class__.view_mat_dict['Top']
        view_ele.TextElements             = [view_label]
        view_ele.DimensionElements        = dim_lines
        view_ele.ReinforcementLabels      = labels
        view_ele.SectionDefinitionData    = section_def_data

        self.view_ele_list.append(view_ele)


        # ----------------- Front View Creation
        front_sec_props = gen_sec_props
        base_point = self.headwall.front_view_base_point
        label_offset = self.headwall.front_view_label_offset

        # ----------------- section definition data
        section_def_data = AllplanBasisElements.SectionDefinitionData()

        # ----------------- get section body
        section_def_data.SectionBody = self.__get_section_body()

        # ----------------- get clipping path
        x_dist = 0.5 * self.headwall.slab_width + self.headwall.wall_thickness + 100

        section_path = AllplanGeo.Polyline2D()
        section_path += AllplanGeo.Point2D(-x_dist, -self.headwall.apron_height + self.headwall.slab_thickness - 100)
        section_path += AllplanGeo.Point2D(x_dist, -self.headwall.apron_height + self.headwall.slab_thickness - 100)
        section_path += AllplanGeo.Point2D(x_dist, self.headwall.height + 100)
        section_path += AllplanGeo.Point2D(-x_dist, self.headwall.height + 100)
        section_path += AllplanGeo.Point2D(-x_dist, -self.headwall.apron_height + self.headwall.slab_thickness - 100)
        section_def_data.ClippingPath = section_path
        section_def_data.DirectionVector = AllplanGeo.Vector3D(0, 1, 0)  # <-- View direction

        definition_properties = AllplanBasisElements.SectionDefinitionProperties()

        # ----------------- Setting clip_path height properties
        clip_path_prop = definition_properties.ClippingPathProperties

        clip_path_prop.IsHeightFromElementOn = False

        clip_path_prop.BottomLevel = self.min_lev
        clip_path_prop.TopLevel = self.max_lev

        # ----------------- reinit
        definition_properties = AllplanBasisElements.SectionDefinitionProperties()
        definition_properties.ClippingPathProperties = clip_path_prop

        section_def_data.DefinitionProperties = definition_properties

        # ----------------- Text labeling the view
        view_label = AllplanBasisElements.TextElement(self.headwall.com_prop, self.text_prop, "Front view",
                                                      base_point + AllplanGeo.Vector2D(dist, -label_offset))
        
        dim_lines = self.__get_front_view_dims()

        # ----------------- Reinforcement labels
        labels = AllplanReinf.ReinforcementLabelList()
        if self.headwall.create_back_wall_bar_label and self.headwall.labeled_back_wall_bar_number:
            label = AllplanReinf.ReinforcementLabel(AllplanReinf.Bar, AllplanReinf.LabelWithPointer, self.headwall.labeled_back_wall_bar_number, label_prop,
                                                 1, 0.4, AllplanGeo.Vector2D(self.headwall.slab_width / 2. + self.headwall.back_wall_bar_label_offset, 0), AllplanGeo.Angle())
            labels.append(label)
        if self.headwall.create_corner_back_wall_bar_label and self.headwall.labeled_corner_back_wall_bar_number:
            label = AllplanReinf.ReinforcementLabel(AllplanReinf.Bar, AllplanReinf.LabelWithPointer, self.headwall.labeled_corner_back_wall_bar_number, label_prop,
                                                 1, 0.4, AllplanGeo.Vector2D(self.headwall.slab_width / 2. + self.headwall.corner_back_wall_bar_label_offset, 0), AllplanGeo.Angle())
            labels.append(label)
        if self.headwall.create_cross_bar_label and self.headwall.labeled_cross_bar1_number:
            label = AllplanReinf.ReinforcementLabel(AllplanReinf.Bar, AllplanReinf.LabelWithPointer, self.headwall.labeled_cross_bar1_number, label_prop,
                                                 1, 0.4, AllplanGeo.Vector2D(self.headwall.slab_width / 2. + self.headwall.cross_bar_label_offset, 0), AllplanGeo.Angle())
            labels.append(label)
        if self.headwall.create_cross_bar_label and self.headwall.labeled_cross_bar2_number:
            label = AllplanReinf.ReinforcementLabel(AllplanReinf.Bar, AllplanReinf.LabelWithPointer, self.headwall.labeled_cross_bar2_number, label_prop,
                                                 1, 0.4, AllplanGeo.Vector2D(self.headwall.slab_width / 2. + self.headwall.cross_bar_label_offset, 0), AllplanGeo.Angle())
            labels.append(label)

        view_ele = AllplanBasisElements.ViewSectionElement()

        front_sec_props.PlacementPoint = base_point

        view_ele.GeneralSectionProperties = front_sec_props
        view_ele.ViewMatrix               = self.__class__.view_mat_dict['Front']
        view_ele.TextElements             = [view_label]
        view_ele.DimensionElements        = dim_lines
        view_ele.ReinforcementLabels      = labels
        view_ele.SectionDefinitionData    = section_def_data

        self.view_ele_list.append(view_ele)


        # ----------------- Side View Creation
        side_sec_props = gen_sec_props
        base_point = self.headwall.side_view_base_point
        label_offset = self.headwall.side_view_label_offset

        # ----------------- section definition data
        section_def_data = AllplanBasisElements.SectionDefinitionData()

        # ----------------- get section body
        section_def_data.SectionBody = self.__get_section_body()

        # ----------------- get clipping path
        section_path = AllplanGeo.Polyline2D()
        section_path += AllplanGeo.Point2D(0, -self.headwall.apron_height + self.headwall.slab_thickness - 100)
        section_path += AllplanGeo.Point2D(self.headwall.floor_length, -self.headwall.apron_height + self.headwall.slab_thickness - 100)
        section_path += AllplanGeo.Point2D(self.headwall.floor_length, self.headwall.height + 100)
        section_path += AllplanGeo.Point2D(0, self.headwall.height + 100)
        section_path += AllplanGeo.Point2D(0, -self.headwall.apron_height + self.headwall.slab_thickness - 100)
        section_def_data.ClippingPath = section_path
        section_def_data.DirectionVector = AllplanGeo.Vector3D(1, 0, 0)  # <-- View direction

        definition_properties = AllplanBasisElements.SectionDefinitionProperties()

        # ----------------- Setting clip_path height properties
        clip_path_prop = definition_properties.ClippingPathProperties

        clip_path_prop.IsHeightFromElementOn = False

        clip_path_prop.BottomLevel = self.min_lev
        clip_path_prop.TopLevel = self.max_lev

        # ----------------- reinit
        definition_properties = AllplanBasisElements.SectionDefinitionProperties()
        definition_properties.ClippingPathProperties = clip_path_prop

        section_def_data.DefinitionProperties = definition_properties

        # ----------------- Text labeling the view
        view_label = AllplanBasisElements.TextElement(self.headwall.com_prop, self.text_prop, "Side view",
                                                      base_point + AllplanGeo.Vector2D(self.headwall.floor_length / 2., -label_offset))
        
        dim_lines = self.__get_side_view_dims()
        # ----------------- Reinforcement labels
        labels = AllplanReinf.ReinforcementLabelList()
        if self.headwall.create_side_wall_bar_label and self.headwall.labeled_side_wall_bar_number:
            label = AllplanReinf.ReinforcementLabel(AllplanReinf.Bar, AllplanReinf.LabelWithPointer, self.headwall.labeled_side_wall_bar_number, label_prop,
                                                 1, 0.4, AllplanGeo.Vector2D(self.headwall.floor_length + self.headwall.side_wall_bar_label_offset, 0), AllplanGeo.Angle())
            labels.append(label)
        if self.headwall.create_corner_bar_label and self.headwall.labeled_corner_bar_number:
            label = AllplanReinf.ReinforcementLabel(AllplanReinf.Bar, AllplanReinf.LabelWithPointer, self.headwall.labeled_corner_bar_number, label_prop,
                                                 1, 0.4, AllplanGeo.Vector2D(self.headwall.floor_length + self.headwall.corner_bar_label_offset, 0), AllplanGeo.Angle())
            labels.append(label)

        view_ele = AllplanBasisElements.ViewSectionElement()

        side_sec_props.PlacementPoint = base_point

        view_ele.GeneralSectionProperties = side_sec_props
        view_ele.ViewMatrix               = self.__class__.view_mat_dict['Left']
        view_ele.TextElements             = [view_label]
        view_ele.DimensionElements        = dim_lines
        view_ele.ReinforcementLabels      = labels
        view_ele.SectionDefinitionData    = section_def_data

        self.view_ele_list.append(view_ele)

    def __get_general_sect_props(self):
        """
        Method initialize the section and view properties from default ones

        :return:            NemAll_Python_BasisElements.SectionGeneralProperties - general view properties
        """

        #----------------- initialize the section and view properties
        view_props = AllplanBasisElements.SectionGeneralProperties(True)

        view_format_props = view_props.FormatProperties
        view_filter_props = view_props.FilterProperties
        view_label_props  = view_props.LabelingProperties


        #----------------- section format properties
        view_format_props.IsEliminationOn  = True
        view_format_props.EliminationAngle = 22

        #----------------- labeling properties
        view_label_props.HeadingOn = False

        #----------------- section drawing files properties
        view_draw_files_props = AllplanBasisElements.SectionDrawingFilesProperties()

        drawing_file_number = AllplanUtility.VecIntList()
        drawing_file_number.append(AllplanBaseElements.DrawingFileService.GetActiveFileNumber())

        view_draw_files_props.DrawingNumbers = drawing_file_number

        #----------------- section filter properties
        view_filter_props.DrawingFilesProperties = view_draw_files_props

        #----------------- general section properties
        view_props = AllplanBasisElements.SectionGeneralProperties(True)

        view_props.Status           = AllplanBasisElements.SectionGeneralProperties.State.Hidden
        view_props.ShowSectionBody  = True
        view_props.FormatProperties = view_format_props
        view_props.FilterProperties = view_filter_props
        view_props.LabelingProperties = view_label_props
        view_props.PlacementPointType = AllplanBasisElements.SectionGeneralProperties.PlacementPointPosition.BottomLeft

        return view_props

    def __get_section_body(self):
        """
        Method creates dimension lines for front view
        
        Returns:
            list - list of dimension lines
        """
        x_dist = 0.5 * self.headwall.slab_width + self.headwall.wall_thickness + 100
        y_dist = self.headwall.floor_length + 100

        return AllplanGeo.Polyhedron3D.CreateCuboid(
            AllplanGeo.Point3D(-x_dist, -100, -self.headwall.apron_height + self.headwall.slab_thickness),
            AllplanGeo.Point3D(x_dist, y_dist, self.headwall.height) )

    def __get_min_max_level(self):
        """
        Get min and max Z coordinate of the part
        
        Returns:
            tuple of (float - min Z coordinate,
                        float - max Z coordinate)
        """
        min = -self.headwall.apron_height + self.headwall.slab_thickness
        max = self.headwall.height
        return min, max

    def __get_plan_view_dims(self):
        """
        Method creates dimension lines for front view
        
        Returns:
            list - list of dimension lines
        """
        dims = []
        dist = 0.5 * self.headwall.slab_width + self.headwall.wall_thickness + 100
        
        # Floor length dim
        dim_points = AllplanGeo.Point3DList()

        dim_points.append(AllplanGeo.Point3D())
        dim_points.append(AllplanGeo.Point3D(0, self.headwall.floor_length, 0))

        dim_line = AllplanBasisElements.DimensionLineElement(dim_points, AllplanGeo.Vector2D(-dist - self.plan_view_dim_offset_data["floor_length"], 0), AllplanGeo.Vector2D(0, 1),
                                                               self.dim_prop)
        dims.append(dim_line)
        
        # Slab width dim
        dim_points = AllplanGeo.Point3DList()

        dim_points.append(AllplanGeo.Point3D(-self.headwall.slab_width / 2., 0, 0))
        dim_points.append(AllplanGeo.Point3D(self.headwall.slab_width / 2., 0, 0))

        dim_line = AllplanBasisElements.DimensionLineElement(dim_points, AllplanGeo.Vector2D(0, -self.plan_view_dim_offset_data["slab_width"]), AllplanGeo.Vector2D(1, 0),
                                                               self.dim_prop)
        dims.append(dim_line)

        # Back wall width dim
        dim_points = AllplanGeo.Point3DList()

        dim_points.append(AllplanGeo.Point3D(-self.headwall.back_wall_width / 2., self.headwall.floor_length - self.headwall.wall_thickness, 0))
        dim_points.append(AllplanGeo.Point3D(self.headwall.back_wall_width / 2., self.headwall.floor_length - self.headwall.wall_thickness, 0))

        dim_line = AllplanBasisElements.DimensionLineElement(dim_points, AllplanGeo.Vector2D(0, self.plan_view_dim_offset_data["back_wall_width"]), AllplanGeo.Vector2D(1, 0),
                                                               self.dim_prop)
        dims.append(dim_line)

        # Side walls dependant dims
        additional_length = 0
        a = self.headwall.floor_length - self.headwall.wall_thickness
        b = (self.headwall.slab_width - self.headwall.back_wall_width) / 2
        betta = math.atan(b / a)
        alpha = (math.pi/2 - betta) / 2
        additional_length = math.tan(alpha) * self.headwall.wall_thickness

        start_point = AllplanGeo.Point2D(-self.headwall.slab_width / 2., 0)
        end_point = AllplanGeo.Point2D(-self.headwall.back_wall_width / 2., self.headwall.floor_length - self.headwall.wall_thickness)
        add_dist = AllplanGeo.Vector2D(start_point, end_point)
        add_dist.Normalize(additional_length)
        end_point = end_point + add_dist
        
        _, left_wall_outer_line = AllplanGeo.Offset(self.headwall.wall_thickness, AllplanGeo.Line2D(start_point, end_point))
        mirror_plane = AllplanGeo.Plane3D(AllplanGeo.Point3D(), AllplanGeo.Vector3D(1, 0, 0))
        right_wall_outer_line = AllplanGeo.Mirror(left_wall_outer_line, mirror_plane)

        # PP front width dim
        dim_points = AllplanGeo.Point3DList()

        dim_points.append(AllplanGeo.Point3D(left_wall_outer_line.GetStartPoint()))
        dim_points.append(AllplanGeo.Point3D(right_wall_outer_line.GetStartPoint()))

        dim_line = AllplanBasisElements.DimensionLineElement(dim_points, AllplanGeo.Vector2D(0, -self.plan_view_dim_offset_data["pp_front_width"]), AllplanGeo.Vector2D(1, 0),
                                                               self.dim_prop)
        dims.append(dim_line)

        # PP back width dim
        dim_points = AllplanGeo.Point3DList()
        
        dim_points.append(AllplanGeo.Point3D(left_wall_outer_line.GetEndPoint()))
        dim_points.append(AllplanGeo.Point3D(right_wall_outer_line.GetEndPoint()))

        dim_line = AllplanBasisElements.DimensionLineElement(dim_points, AllplanGeo.Vector2D(0, self.plan_view_dim_offset_data["pp_back_width"]), AllplanGeo.Vector2D(1, 0),
                                                               self.dim_prop)
        dims.append(dim_line)

        # Slope length dim
        dim_points = AllplanGeo.Point3DList()

        first_pnt = AllplanGeo.Point3D(left_wall_outer_line.GetStartPoint())

        direction_vector = AllplanGeo.Vector2D(left_wall_outer_line.GetStartPoint(), left_wall_outer_line.GetEndPoint())
        direction_vector.Normalize()
        add_dist = direction_vector * self.headwall.slope_length
        second_pnt = AllplanGeo.Point3D(first_pnt + add_dist)
        
        offset_vector = AllplanGeo.Vector2D(direction_vector.Y, direction_vector.X)
        
        dim_points.append(first_pnt)
        dim_points.append(second_pnt)

        dim_line = AllplanBasisElements.DimensionLineElement(dim_points, offset_vector * -self.plan_view_dim_offset_data["slope_length"], direction_vector,
                                                               self.dim_prop)
        dims.append(dim_line)
        # Wall length without slope dim
        dim_points = AllplanGeo.Point3DList()

        first_pnt = second_pnt # last point from previous dim
        second_pnt = AllplanGeo.Point3D(left_wall_outer_line.GetEndPoint())
        
        dim_points.append(first_pnt)
        dim_points.append(second_pnt)

        dim_line = AllplanBasisElements.DimensionLineElement(dim_points, offset_vector * -self.plan_view_dim_offset_data["wall_wo_slope_length"], direction_vector,
                                                               self.dim_prop)
        dims.append(dim_line)

        # Wall thickness dim
        dim_points = AllplanGeo.Point3DList()

        first_pnt = AllplanGeo.Point3D(self.headwall.slab_width / 2., 0, 0)
        second_pnt = AllplanGeo.Point3D(right_wall_outer_line.GetStartPoint())
        
        dim_points.append(first_pnt)
        dim_points.append(second_pnt)

        direction_vector = AllplanGeo.Vector2D(AllplanGeo.Point2D(first_pnt), AllplanGeo.Point2D(second_pnt))
        direction_vector.Normalize()
        offset_vector = AllplanGeo.Vector2D(direction_vector.Y,direction_vector.X)

        dim_line = AllplanBasisElements.DimensionLineElement(dim_points, offset_vector * (-self.plan_view_dim_offset_data["wall_thickness"]), direction_vector,
                                                               self.dim_prop)
        dims.append(dim_line)

        # Reinforcement spacing dims
        if self.headwall.include_reinforcement:
            # Slab bar spacing dim
            dim_points = AllplanGeo.Point3DList()
            
            placement_pnt1 = self.headwall.slab_cross_bar_placement_start.GetBendingShape().GetShapePolyline().GetEndPoint()
            placement_pnt2 = self.headwall.slab_cross_bar_placement_start.GetEndBendingShape().GetShapePolyline().GetEndPoint()

            direction_vector = AllplanGeo.Vector3D(placement_pnt1, placement_pnt2)
            direction_vector.Normalize()
            add_dist = direction_vector * self.headwall.slab_spacing

            pnt1 = placement_pnt1
            pnt2 = pnt1 + add_dist

            offset_vector = AllplanGeo.Vector2D(direction_vector.Y, direction_vector.X)

            dim_points.append(pnt1)
            dim_points.append(pnt2)

            dim_line = AllplanBasisElements.DimensionLineElement(dim_points, offset_vector * self.plan_view_dim_offset_data["slab_bar_spacing"], AllplanGeo.Vector2D(direction_vector),
                                                                   self.dim_prop)
            dims.append(dim_line)
            # Wall bar spacing dim
            dim_points = AllplanGeo.Point3DList()
            
            placement_pnt1 = self.headwall.right_wall_vertical_bar_placement_start.GetBendingShape().GetShapePolyline().GetStartPoint()
            placement_pnt2 = self.headwall.right_wall_vertical_bar_placement_start.GetEndBendingShape().GetShapePolyline().GetStartPoint()

            direction_vector = AllplanGeo.Vector3D(placement_pnt1, placement_pnt2)
            direction_vector.Normalize()
            add_dist = direction_vector * self.headwall.wall_spacing

            pnt1 = placement_pnt1
            pnt2 = pnt1 + add_dist

            offset_vector = AllplanGeo.Vector2D(direction_vector.Y, direction_vector.X)

            dim_points.append(pnt1)
            dim_points.append(pnt2)

            dim_line = AllplanBasisElements.DimensionLineElement(dim_points, offset_vector * self.plan_view_dim_offset_data["wall_bar_spacing"], AllplanGeo.Vector2D(direction_vector),
                                                                   self.dim_prop)
            dims.append(dim_line)

        return dims

    def __get_front_view_dims(self):
        """
        Method creates dimension lines for front view
        
        Returns:
            list - list of dimension lines
        """
        dims = []
        dist = 0.5 * self.headwall.slab_width + self.headwall.wall_thickness + 100

        # Height dim
        dim_points = AllplanGeo.Point3DList()

        dim_points.append(AllplanGeo.Point3D(0, 0, -self.headwall.apron_height + self.headwall.slab_thickness))
        dim_points.append(AllplanGeo.Point3D(0, 0, self.headwall.height))

        dim_line = AllplanBasisElements.DimensionLineElement(dim_points, AllplanGeo.Vector2D(-dist - self.front_view_dim_offset_data["height"], 0), AllplanGeo.Vector2D(0, 1),
                                                               self.dim_prop)
        dims.append(dim_line)

        # Slope height dim
        dim_points = AllplanGeo.Point3DList()

        dim_points.append(AllplanGeo.Point3D(0, 0, self.headwall.height - self.headwall.slope_height))
        dim_points.append(AllplanGeo.Point3D(0, 0, self.headwall.height))

        dim_line = AllplanBasisElements.DimensionLineElement(dim_points, AllplanGeo.Vector2D(-dist - self.front_view_dim_offset_data["slope_height"], 0), AllplanGeo.Vector2D(0, 1),
                                                               self.dim_prop)
        dims.append(dim_line)

        # Wall height without slope dim
        dim_points = AllplanGeo.Point3DList()

        dim_points.append(AllplanGeo.Point3D(0, 0, 0))
        dim_points.append(AllplanGeo.Point3D(0, 0, self.headwall.height - self.headwall.slope_height))

        dim_line = AllplanBasisElements.DimensionLineElement(dim_points, AllplanGeo.Vector2D(-dist - self.front_view_dim_offset_data["wall_height_wo_slope"], 0), AllplanGeo.Vector2D(0, 1),
                                                               self.dim_prop)
        dims.append(dim_line)

        # Apron free part height dim
        dim_points = AllplanGeo.Point3DList()

        dim_points.append(AllplanGeo.Point3D(0, 0, 0))
        dim_points.append(AllplanGeo.Point3D(0, 0, -self.headwall.apron_height + self.headwall.slab_thickness))

        dim_line = AllplanBasisElements.DimensionLineElement(dim_points, AllplanGeo.Vector2D(-dist - self.front_view_dim_offset_data["apron_free_height"], 0), AllplanGeo.Vector2D(0, 1),
                                                               self.dim_prop)
        dims.append(dim_line)

        # slab width dim
        dim_points = AllplanGeo.Point3DList()

        dim_points.append(AllplanGeo.Point3D(-self.headwall.slab_width / 2., 0, 0))
        dim_points.append(AllplanGeo.Point3D(self.headwall.slab_width / 2., 0, 0))

        dim_line = AllplanBasisElements.DimensionLineElement(dim_points, AllplanGeo.Vector2D(0, -self.headwall.apron_height + self.headwall.slab_thickness - self.front_view_dim_offset_data["slab_width"]), AllplanGeo.Vector2D(1, 0),
                                                               self.dim_prop)
        dims.append(dim_line)
        
        return dims

    def __get_side_view_dims(self):
        """
        Method creates dimension lines for front view
        
        Returns:
            list - list of dimension lines
        """
        dims = []

        # Height dim
        dim_points = AllplanGeo.Point3DList()

        dim_points.append(AllplanGeo.Point3D(0, 0, -self.headwall.apron_height + self.headwall.slab_thickness))
        dim_points.append(AllplanGeo.Point3D(0, 0, self.headwall.height))

        dim_line = AllplanBasisElements.DimensionLineElement(dim_points, AllplanGeo.Vector2D(-self.headwall.floor_length - self.side_view_dim_offset_data["height"], 0), AllplanGeo.Vector2D(0, 1),
                                                               self.dim_prop)

        dims.append(dim_line)
        # Slab thickness dim
        dim_points = AllplanGeo.Point3DList()

        dim_points.append(AllplanGeo.Point3D(0, 0, 0))
        dim_points.append(AllplanGeo.Point3D(0, 0, self.headwall.slab_thickness))

        dim_line = AllplanBasisElements.DimensionLineElement(dim_points, AllplanGeo.Vector2D(-self.headwall.floor_length - self.side_view_dim_offset_data["slab_thickness"], 0), AllplanGeo.Vector2D(0, 1),
                                                               self.dim_prop)

        dims.append(dim_line)
        # Apron height dim
        dim_points = AllplanGeo.Point3DList()

        dim_points.append(AllplanGeo.Point3D(0, 0, -self.headwall.apron_height + self.headwall.slab_thickness))
        dim_points.append(AllplanGeo.Point3D(0, 0, self.headwall.slab_thickness))

        dim_line = AllplanBasisElements.DimensionLineElement(dim_points, AllplanGeo.Vector2D(self.side_view_dim_offset_data["apron_height"], 0), AllplanGeo.Vector2D(0, 1),
                                                               self.dim_prop)
        dims.append(dim_line)
        # Slab to slope dim
        dim_points = AllplanGeo.Point3DList()

        dim_points.append(AllplanGeo.Point3D(0, 0, self.headwall.slab_thickness))
        dim_points.append(AllplanGeo.Point3D(0, 0, self.headwall.height - self.headwall.slope_height))

        dim_line = AllplanBasisElements.DimensionLineElement(dim_points, AllplanGeo.Vector2D(self.side_view_dim_offset_data["slab_to_slope_dim"], 0), AllplanGeo.Vector2D(0, 1),
                                                               self.dim_prop)

        dims.append(dim_line)
        # apron thickness dim
        dim_points = AllplanGeo.Point3DList()

        dim_points.append(AllplanGeo.Point3D(0, 0, 0))
        dim_points.append(AllplanGeo.Point3D(0, self.headwall.apron_thickness, 0))

        dim_line = AllplanBasisElements.DimensionLineElement(dim_points, AllplanGeo.Vector2D(0, -self.headwall.apron_height + self.headwall.slab_thickness - self.side_view_dim_offset_data["apron_thickness"]), AllplanGeo.Vector2D(1, 0),
                                                               self.dim_prop)
        dims.append(dim_line)

        # back wall thickness dim
        dim_points = AllplanGeo.Point3DList()

        dim_points.append(AllplanGeo.Point3D(0, self.headwall.floor_length - self.headwall.wall_thickness, 0))
        dim_points.append(AllplanGeo.Point3D(0, self.headwall.floor_length, 0))

        dim_line = AllplanBasisElements.DimensionLineElement(dim_points, AllplanGeo.Vector2D(0, self.headwall.height + self.side_view_dim_offset_data["back_wall_thickness"]), AllplanGeo.Vector2D(1, 0),
                                                               self.dim_prop)

        dims.append(dim_line)

        # Reinforcement spacing dims
        if self.headwall.include_reinforcement:
            # Apron bar spacing dim
            dim_points = AllplanGeo.Point3DList()

            dim_points.append(AllplanGeo.Point3D(0, 0, -self.headwall.apron_height + self.headwall.slab_thickness + self.headwall.slab_concrete_cover_bottom + self.headwall.slab_diameter / 2.))
            dim_points.append(AllplanGeo.Point3D(0, 0, -self.headwall.apron_height + self.headwall.slab_thickness + self.headwall.slab_concrete_cover_bottom + self.headwall.slab_diameter / 2. + self.headwall.slab_spacing))

            dim_line = AllplanBasisElements.DimensionLineElement(dim_points, AllplanGeo.Vector2D(self.side_view_dim_offset_data["slab_bar_spacing"], 0), AllplanGeo.Vector2D(0, 1),
                                                                   self.dim_prop)
            dims.append(dim_line)
            # Wall bar spacing dim
            dim_points = AllplanGeo.Point3DList()
            
            dim_points.append(AllplanGeo.Point3D(0, 0, self.headwall.left_wall_horizontal_bar_placement_start.GetBendingShape().GetShapePolyline().GetStartPoint().Z))
            dim_points.append(AllplanGeo.Point3D(0, 0, self.headwall.left_wall_horizontal_bar_placement_start.GetBendingShape().GetShapePolyline().GetStartPoint().Z - self.headwall.wall_spacing))

            dim_line = AllplanBasisElements.DimensionLineElement(dim_points, AllplanGeo.Vector2D(self.side_view_dim_offset_data["wall_bar_spacing"], 0), AllplanGeo.Vector2D(0, 1),
                                                                   self.dim_prop)
            dims.append(dim_line)
        
        return dims