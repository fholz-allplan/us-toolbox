import math
from typing import Tuple
import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_Reinforcement as AllplanReinf
import NemAll_Python_Utility as AllplanUtility
from StdReinfShapeBuilder.RotationAngles import RotationAngles
from .WingwallLeaderSymbol import WingwallLeaderSymbol
from .WingwallGeometryHelper import get_polygon_intersection_points_with_ray_by_point

class WingwallView:
    """
    Definition of class for Associative views for Wingwall object
    """
    view_mat_dict = {'Top': RotationAngles(0, 0, 0).get_rotation_matrix(),
                     'Front': RotationAngles(-90, 0, 0).get_rotation_matrix(),
                     'Back': RotationAngles(-90, 180, 0).get_rotation_matrix(),
                     'Left': RotationAngles(-90, 90, 0).get_rotation_matrix(),
                     'Right': RotationAngles(-90, -90, 0).get_rotation_matrix()}

    def __init__(self, wingwall):
        """
        Constructor

        Args:
            wingwall : Wingwall - Ref to caller
        """
        self.view_ele_list = []
        self.wingwall = wingwall

        # ----------------- plan view
        self.is_plan_view_enabled = self.wingwall.build_ele.IsPlanViewEnabled.value
        self.position_plan_view = self.wingwall.build_ele.PositionPlanView.value
        self.label_plan_view = self.wingwall.build_ele.LabelPlanView.value
        self.label_offset_plan_view = self.wingwall.build_ele.LabelOffsetPlanView.value
        self.wall_coping_overhang_dimension_text_plan_view = self.wingwall.build_ele.WallCopingOverhangDimensionTextPlanView.value
        self.wall_coping_overhang_dimension_offset_plan_view = self.wingwall.build_ele.WallCopingOverhangDimensionOffsetPlanView.value
        self.wall_stem_footer_width_dimension_text_plan_view = self.wingwall.build_ele.WallStemFooterWidthDimensionTextPlanView.value
        self.wall_stem_footer_width_dimension_offset_plan_view = self.wingwall.build_ele.WallStemFooterWidthDimensionOffsetPlanView.value
        self.wingwall_footer_width_dimension_text_plan_view = self.wingwall.build_ele.WingwallFooterWidthDimensionTextPlanView.value
        self.wingwall_footer_width_dimension_offset_plan_view = self.wingwall.build_ele.WingwallFooterWidthDimensionOffsetPlanView.value
        self.stem_wall_length_dimension_text_plan_view = self.wingwall.build_ele.StemWallLengthDimensionTextPlanView.value
        self.stem_wall_length_dimension_offset_plan_view = self.wingwall.build_ele.StemWallLengthDimensionOffsetPlanView.value
        self.wingwall_length_dimension_text_plan_view = self.wingwall.build_ele.WingwallLengthDimensionTextPlanView.value
        self.wingwall_length_dimension_offset_plan_view = self.wingwall.build_ele.WingwallLengthDimensionOffsetPlanView.value
        self.front_stem_footer_width_dimension_text_plan_view = self.wingwall.build_ele.FrontStemFooterWidthDimensionTextPlanView.value
        self.front_stem_footer_width_dimension_offset_plan_view = self.wingwall.build_ele.FrontStemFooterWidthDimensionOffsetPlanView.value
        self.front_wingwall_footer_width_dimension_text_plan_view = self.wingwall.build_ele.FrontWingwallFooterWidthDimensionTextPlanView.value
        self.front_wingwall_footer_width_dimension_offset_plan_view = self.wingwall.build_ele.FrontWingwallFooterWidthDimensionOffsetPlanView.value
        self.left_stem_footer_length_dimension_text_plan_view = self.wingwall.build_ele.LeftStemFooterLengthDimensionTextPlanView.value
        self.left_stem_footer_length_dimension_offset_plan_view = self.wingwall.build_ele.LeftStemFooterLengthDimensionOffsetPlanView.value
        self.left_wingwall_footer_length_dimension_text_plan_view = self.wingwall.build_ele.LeftWingwallFooterLengthDimensionTextPlanView.value
        self.left_wingwall_footer_length_dimension_offset_plan_view = self.wingwall.build_ele.LeftWingwallFooterLengthDimensionOffsetPlanView.value
        self.right_stem_footer_length_dimension_text_plan_view = self.wingwall.build_ele.RightStemFooterLengthDimensionTextPlanView.value
        self.right_stem_footer_length_dimension_offset_plan_view = self.wingwall.build_ele.RightStemFooterLengthDimensionOffsetPlanView.value
        self.right_wingwall_footer_length_dimension_text_plan_view = self.wingwall.build_ele.RightWingwallFooterLengthDimensionTextPlanView.value
        self.right_wingwall_footer_length_dimension_offset_plan_view = self.wingwall.build_ele.RightWingwallFooterLengthDimensionOffsetPlanView.value

        # ----------------- stemwall section view
        self.is_stemwall_section_view_enabled = self.wingwall.build_ele.IsStemwallSectionViewEnabled.value
        self.position_stemwall_section_view = self.wingwall.build_ele.PositionStemwallSectionView.value
        self.label_stemwall_section_view = self.wingwall.build_ele.LabelStemwallSectionView.value
        self.label_offset_stemwall_section_view = self.wingwall.build_ele.LabelOffsetStemwallSectionView.value
        self.wall_height_dimension_text_stemwall_section_view = self.wingwall.build_ele.WallHeightDimensionTextStemwallSectionView.value
        self.wall_height_dimension_offset_stemwall_section_view = self.wingwall.build_ele.WallHeightDimensionOffsetStemwallSectionView.value
        self.wall_thickness_dimension_text_stemwall_section_view = self.wingwall.build_ele.WallThicknessDimensionTextStemwallSectionView.value
        self.wall_thickness_dimension_offset_stemwall_section_view = self.wingwall.build_ele.WallThicknessDimensionOffsetStemwallSectionView.value
        self.wall_coping_height_dimension_text_stemwall_section_view = self.wingwall.build_ele.WallCopingHeightDimensionTextStemwallSectionView.value
        self.wall_coping_height_dimension_offset_stemwall_section_view = self.wingwall.build_ele.WallCopingHeightDimensionOffsetStemwallSectionView.value
        self.wall_coping_overhang_dimension_text_stemwall_section_view = self.wingwall.build_ele.WallCopingOverhangDimensionTextStemwallSectionView.value
        self.wall_coping_overhang_dimension_offset_stemwall_section_view = self.wingwall.build_ele.WallCopingOverhangDimensionOffsetStemwallSectionView.value
        self.footer_depth_dimension_text_stemwall_section_view = self.wingwall.build_ele.FooterDepthDimensionTextStemwallSectionView.value
        self.footer_depth_dimension_offset_stemwall_section_view = self.wingwall.build_ele.FooterDepthDimensionOffsetStemwallSectionView.value
        self.footer_width_dimension_text_stemwall_section_view = self.wingwall.build_ele.FooterWidthDimensionTextStemwallSectionView.value
        self.footer_width_dimension_offset_stemwall_section_view = self.wingwall.build_ele.FooterWidthDimensionOffsetStemwallSectionView.value
        self.front_footer_width_dimension_text_stemwall_section_view = self.wingwall.build_ele.FrontFooterWidthDimensionTextStemwallSectionView.value
        self.front_footer_width_dimension_offset_stemwall_section_view = self.wingwall.build_ele.FrontFooterWidthDimensionOffsetStemwallSectionView.value
        self.wall_L_shaped_offset_stemwall_section_view = self.wingwall.build_ele.WallLShapedOffsetStemwallSectionView.value
        self.wall_longitudinal_offset_stemwall_section_view = self.wingwall.build_ele.WallLongitudinalOffsetStemwallSectionView.value
        self.footer_longitudinal_offset_stemwall_section_view = self.wingwall.build_ele.FooterLongitudinalOffsetStemwallSectionView.value
        self.coping_stirrup_offset_stemwall_section_view = self.wingwall.build_ele.CopingStirrupOffsetStemwallSectionView.value
        self.coping_longitudinal_offset_stemwall_section_view = self.wingwall.build_ele.CopingLongitudinalOffsetStemwallSectionView.value
        self.top_elevation_text_stemwall_section_view = self.wingwall.build_ele.TopElevationTextStemwallSectionView.value
        self.top_elevation_offset_stemwall_section_view = self.wingwall.build_ele.TopElevationOffsetStemwallSectionView.value
        self.bottom_elevation_text_stemwall_section_view = self.wingwall.build_ele.BottomElevationTextStemwallSectionView.value
        self.bottom_elevation_offset_stemwall_section_view = self.wingwall.build_ele.BottomElevationOffsetStemwallSectionView.value
        self.keyed_joint_text_stemwall_section_view = self.wingwall.build_ele.KeyedJointTextStemwallSectionView.value
        self.keyed_joint_offset_stemwall_section_view_X = self.wingwall.build_ele.KeyedJointOffsetStemwallSectionViewX.value
        self.keyed_joint_offset_stemwall_section_view_Y = self.wingwall.build_ele.KeyedJointOffsetStemwallSectionViewY.value
        self.toe_text_stemwall_section_view = self.wingwall.build_ele.ToeTextStemwallSectionView.value
        self.toe_offset_stemwall_section_view_X = self.wingwall.build_ele.ToeOffsetStemwallSectionViewX.value
        self.toe_offset_stemwall_section_view_Y = self.wingwall.build_ele.ToeOffsetStemwallSectionViewY.value
        self.heel_text_stemwall_section_view = self.wingwall.build_ele.HeelTextStemwallSectionView.value
        self.heel_offset_stemwall_section_view_X = self.wingwall.build_ele.HeelOffsetStemwallSectionViewX.value
        self.heel_offset_stemwall_section_view_Y = self.wingwall.build_ele.HeelOffsetStemwallSectionViewY.value

        # ----------------- wingwall section view
        self.is_wingwall_section_view_enabled = self.wingwall.build_ele.IsWingwallSectionViewEnabled.value
        self.position_wingwall_section_view = self.wingwall.build_ele.PositionWingwallSectionView.value
        self.label_wingwall_section_view = self.wingwall.build_ele.LabelWingwallSectionView.value
        self.label_offset_wingwall_section_view = self.wingwall.build_ele.LabelOffsetWingwallSectionView.value
        self.wall_height_dimension_text_wingwall_section_view = self.wingwall.build_ele.WallHeightDimensionTextWingwallSectionView.value
        self.wall_height_dimension_offset_wingwall_section_view = self.wingwall.build_ele.WallHeightDimensionOffsetWingwallSectionView.value
        self.wall_thickness_dimension_text_wingwall_section_view = self.wingwall.build_ele.WallThicknessDimensionTextWingwallSectionView.value
        self.wall_thickness_dimension_offset_wingwall_section_view = self.wingwall.build_ele.WallThicknessDimensionOffsetWingwallSectionView.value
        self.footer_depth_dimension_text_wingwall_section_view = self.wingwall.build_ele.FooterDepthDimensionTextWingwallSectionView.value
        self.footer_depth_dimension_offset_wingwall_section_view = self.wingwall.build_ele.FooterDepthDimensionOffsetWingwallSectionView.value
        self.footer_width_dimension_text_wingwall_section_view = self.wingwall.build_ele.FooterWidthDimensionTextWingwallSectionView.value
        self.footer_width_dimension_offset_wingwall_section_view = self.wingwall.build_ele.FooterWidthDimensionOffsetWingwallSectionView.value
        self.front_footer_width_dimension_text_wingwall_section_view = self.wingwall.build_ele.FrontFooterWidthDimensionTextWingwallSectionView.value
        self.front_footer_width_dimension_offset_wingwall_section_view = self.wingwall.build_ele.FrontFooterWidthDimensionOffsetWingwallSectionView.value
        self.wall_L_shaped_offset_wingwall_section_view = self.wingwall.build_ele.WallLShapedOffsetWingwallSectionView.value
        self.wall_longitudinal_offset_wingwall_section_view = self.wingwall.build_ele.WallLongitudinalOffsetWingwallSectionView.value
        self.coping_stirrup_offset_wingwall_section_view = self.wingwall.build_ele.CopingStirrupOffsetWingwallSectionView.value
        self.coping_longitudinal_offset_wingwall_section_view = self.wingwall.build_ele.CopingLongitudinalOffsetWingwallSectionView.value
        self.top_elevation_text_wingwall_section_view = self.wingwall.build_ele.TopElevationTextWingwallSectionView.value
        self.top_elevation_offset_wingwall_section_view = self.wingwall.build_ele.TopElevationOffsetWingwallSectionView.value
        self.bottom_elevation_text_wingwall_section_view = self.wingwall.build_ele.BottomElevationTextWingwallSectionView.value
        self.bottom_elevation_offset_wingwall_section_view = self.wingwall.build_ele.BottomElevationOffsetWingwallSectionView.value
        self.keyed_joint_text_wingwall_section_view = self.wingwall.build_ele.KeyedJointTextWingwallSectionView.value
        self.keyed_joint_offset_wingwall_section_view_X = self.wingwall.build_ele.KeyedJointOffsetWingwallSectionViewX.value
        self.keyed_joint_offset_wingwall_section_view_Y = self.wingwall.build_ele.KeyedJointOffsetWingwallSectionViewY.value
        self.toe_text_wingwall_section_view = self.wingwall.build_ele.ToeTextWingwallSectionView.value
        self.toe_offset_wingwall_section_view_X = self.wingwall.build_ele.ToeOffsetWingwallSectionViewX.value
        self.toe_offset_wingwall_section_view_Y = self.wingwall.build_ele.ToeOffsetWingwallSectionViewY.value
        self.heel_text_wingwall_section_view = self.wingwall.build_ele.HeelTextWingwallSectionView.value
        self.heel_offset_wingwall_section_view_X = self.wingwall.build_ele.HeelOffsetWingwallSectionViewX.value
        self.heel_offset_wingwall_section_view_Y = self.wingwall.build_ele.HeelOffsetWingwallSectionViewY.value

        # ----------------- isometric view
        self.is_isometric_view_enabled = self.wingwall.build_ele.IsIsometricViewEnabled.value
        #self.drawing_number_isometric_view = self.wingwall.build_ele.IsometricViewDrawingNumber.value
        self.position_isometric_view = self.wingwall.build_ele.PositionIsometricView.value
        self.label_isometric_view = self.wingwall.build_ele.LabelIsometricView.value
        self.label_offset_isometric_view = self.wingwall.build_ele.LabelOffsetIsometricView.value

        # ----------------- dimension properties
        self.dim_prop = AllplanBasisElements.DimensionProperties(self.wingwall.doc, AllplanBasisElements.Dimensioning.eDimensionLine)

        # ----------------- elevation properties
        self.elev_prop = AllplanBasisElements.DimensionProperties(self.wingwall.doc, AllplanBasisElements.Dimensioning.eElevation)

        # ----------------- text properties
        self.text_props = AllplanBasisElements.TextProperties()
        self.text_props.Alignment = AllplanBasisElements.TextAlignment.eMiddleMiddle

        # ----------------- reinforcement label properties
        self.label_prop = AllplanReinf.ReinforcementLabelProperties()
        self.label_prop.ShowPositionNumber   = True
        self.label_prop.ShowBarDiameter      = True
        self.label_prop.ShowSteelGrade       = True
        self.label_prop.ShowBarDistance      = True
        self.label_prop.ShowBarLength        = True
        self.label_prop.ShowBendingShape     = False

    def create_view(self):
        """
        Create views elements list.
        """

        self.view_ele_list.clear()

        self.__create_plan_view()
        self.__create_stemwall_section_view()
        self.__create_wingwall_section_view()
        self.__create_isometric_view()

    def __get_general_view_props(self, visible_edges_on = False):
        """
        Method initialize the section and view properties from default ones

        Returns: NemAll_Python_BasisElements.SectionGeneralProperties - general view properties
        """

        #----------------- initialize the section and view properties
        view_props = AllplanBasisElements.SectionGeneralProperties(False)
        view_format_props = view_props.FormatProperties
        view_filter_props = view_props.FilterProperties
        view_label_props  = view_props.LabelingProperties
        view_visible_hidden_edges_props = view_props.VisibleHiddenEdgesProperties

        #----------------- section format properties
        view_format_props.IsEliminationOn  = False
        view_format_props.EliminationAngle = 22

        #----------------- labeling properties
        view_label_props.HeadingOn = False

        #----------------- visible hidden edges properties
        view_visible_hidden_edges_props.IsVisibleEdgesOn = visible_edges_on

        #----------------- section drawing files properties
        view_draw_files_props = AllplanBasisElements.SectionDrawingFilesProperties()
        drawing_file_numbers = AllplanUtility.VecIntList()
        drawing_file_numbers.append(AllplanBaseElements.DrawingFileService.GetActiveFileNumber())
        view_draw_files_props.DrawingNumbers = drawing_file_numbers

        #----------------- section filter properties
        view_filter_props.DrawingFilesProperties = view_draw_files_props

        #----------------- general section properties
        view_props.Status           = AllplanBasisElements.SectionGeneralProperties.State.Hidden
        view_props.ShowSectionBody  = False
        view_props.FormatProperties = view_format_props
        view_props.FilterProperties = view_filter_props
        view_props.LabelingProperties = view_label_props
        view_props.VisibleHiddenEdgesProperties = view_visible_hidden_edges_props
        view_props.PlacementPointType = AllplanBasisElements.SectionGeneralProperties.PlacementPointPosition.BottomLeft

        return view_props

    def __create_plan_view(self):
        """
        Method for plan view generation
        """
        # ----------------- wouldn't create view if it was disabled
        if not self.is_plan_view_enabled: return

        # ----------------- get minmax
        minmax_2D = self.__get_plan_view_minmax_2D()
        minmax_3D = self.__get_plan_view_minmax_3D()

        # ----------------- calculate base point
        base_point = self.position_plan_view

        # ----------------- general section properties
        sec_props = self.__get_general_view_props(True)
        sec_props.PlacementPoint = base_point

        # ----------------- section definition data
        section_def_data = AllplanBasisElements.SectionDefinitionData()

        # ----------------- section body
        section_def_data.SectionBody = AllplanGeo.Polyhedron3D.CreateCuboid(minmax_3D.Min, minmax_3D.Max)

        # ----------------- section clipping path
        section_path = AllplanGeo.Polyline2D()
        section_path += minmax_2D.Min
        section_path += AllplanGeo.Point2D(minmax_2D.Max.X, minmax_2D.Min.Y)
        section_path += minmax_2D.Max
        section_path += AllplanGeo.Point2D(minmax_2D.Min.X, minmax_2D.Max.Y)
        section_path += minmax_2D.Min

        section_def_data.ClippingPath    = section_path
        section_def_data.DirectionVector = AllplanGeo.Vector3D(0, 0, -1)

        # ----------------- view text label
        view_label = AllplanBasisElements.TextElement(self.wingwall.common_props, self.text_props, self.label_plan_view,
                                                      base_point + AllplanGeo.Vector2D(minmax_2D.GetSizeX() / 2.0, -self.label_offset_plan_view))

        #----------------- view element
        view_ele = AllplanBasisElements.ViewSectionElement()
        view_ele.GeneralSectionProperties = sec_props
        view_ele.ViewMatrix               = self.__class__.view_mat_dict['Top']
        view_ele.TextElements             = [view_label]
        view_ele.DimensionElements        = self.__get_plan_view_dims()
        view_ele.SectionDefinitionData    = section_def_data

        #----------------- append view_ele
        self.view_ele_list.append(view_ele)

    def __create_stemwall_section_view(self):
        """
        Method for side view generation
        """

        # ----------------- wouldn't create view if it was disabled
        if not self.is_stemwall_section_view_enabled: return

        # ----------------- get minmax
        minmax_2D = self.__get_stemwall_section_view_minmax_2D()
        minmax_3D = self.__get_stemwall_section_view_minmax_3D()

        # ----------------- get props
        view_props = self.__get_general_view_props()
        view_props.PlacementPoint = self.position_stemwall_section_view

        # ----------------- section definition data
        section_def_data = AllplanBasisElements.SectionDefinitionData()

        # ----------------- section body
        section_def_data.SectionBody = AllplanGeo.Polyhedron3D.CreateCuboid(minmax_3D.Min, minmax_3D.Max)

        # ----------------- section clipping path
        section_path = AllplanGeo.Polyline2D()
        section_path += minmax_2D.Min
        section_path += AllplanGeo.Point2D(minmax_2D.Max.X, minmax_2D.Min.Y)
        section_path += minmax_2D.Max
        section_path += AllplanGeo.Point2D(minmax_2D.Min.X, minmax_2D.Max.Y)
        section_path += minmax_2D.Min

        section_def_data.ClippingPath    = section_path
        section_def_data.DirectionVector = AllplanGeo.Vector3D(0, 1, 0)

        # ----------------- view text label
        view_label = AllplanBasisElements.TextElement(self.wingwall.common_props,
                                                      self.text_props,
                                                      self.label_stemwall_section_view,
                                                      self.position_stemwall_section_view + AllplanGeo.Vector2D(minmax_2D.GetSizeX() / 2.0, -self.label_offset_stemwall_section_view))

        #----------------- view element
        view_ele = AllplanBasisElements.ViewSectionElement()
        view_ele.GeneralSectionProperties = view_props
        view_ele.ViewMatrix               = self.__class__.view_mat_dict['Front']
        view_ele.TextElements             = [view_label]
        view_ele.DimensionElements        = self.__get_stem_wall_section_view_dims()
        view_ele.ReinforcementLabels      = self.__get_stem_wall_section_view_reinforcement_labels()
        view_ele.SectionDefinitionData    = section_def_data

        #----------------- view_ele leaders
        self.__create_stem_wall_section_view_leaders()

        #----------------- append view_ele
        self.view_ele_list.append(view_ele)

    def __create_wingwall_section_view(self):
        """
        Method for wingwall section view generation
        """

        # ----------------- wouldn't create view if it was disabled
        if not self.is_wingwall_section_view_enabled: return

        # ----------------- calculate points
        minmax_3D = self.__get_wingwall_section_view_minmax_3D()

        # ----------------- calculate base point
        base_point = self.position_wingwall_section_view

        # ----------------- general section properties
        view_props = self.__get_general_view_props(True)
        view_props.PlacementPoint = base_point

        # ----------------- section definition data
        section_def_data = AllplanBasisElements.SectionDefinitionData()

        # ----------------- section body
        profile2D = AllplanGeo.Polygon2D()
        profile2D += self.wingwall.footer_key_points['Right_End'] + self.wingwall.wingwall_direction * 152.4 #1 inch
        profile2D += self.wingwall.footer_key_points['Left_End']  + self.wingwall.wingwall_direction * 152.4 #1 inch
        profile2D += self.wingwall.footer_key_points['Left_End']
        profile2D += self.wingwall.footer_key_points['Right_End']
        profile2D += self.wingwall.footer_key_points['Right_End'] + self.wingwall.wingwall_direction * 152.4 #1 inch

        path = AllplanGeo.Polyline3D()
        path += AllplanGeo.Point3D(0, 0, 0)
        path += AllplanGeo.Point3D(0, 0, minmax_3D.Max.Z)

        _, section_def_data.SectionBody = AllplanGeo.CreatePolyhedron(profile2D, AllplanGeo.Point2D(0,0), path)

        # ----------------- section clipping path
        section_path = AllplanGeo.Polyline2D()
        section_path += self.wingwall.footer_key_points['Left_End'] + self.wingwall.wingwall_direction * 152.4 #1 inch
        section_path += self.wingwall.footer_key_points['Right_End'] + self.wingwall.wingwall_direction * 152.4 #1 inch
        section_path += self.wingwall.footer_key_points['Right_End']
        section_path += self.wingwall.footer_key_points['Left_End']
        section_path += self.wingwall.footer_key_points['Left_End'] + self.wingwall.wingwall_direction * 152.4 #1 inch

        section_def_data.ClippingPath    = section_path
        translated_wingwall_direction_vector = self.wingwall.wingwall_direction  * -1
        section_def_data.DirectionVector = AllplanGeo.Vector3D(translated_wingwall_direction_vector.X,translated_wingwall_direction_vector.Y, 0)

        # ----------------- view text label
        view_label = AllplanBasisElements.TextElement(self.wingwall.common_props,
                                                      self.text_props,
                                                      self.label_wingwall_section_view,
                                                      base_point + AllplanGeo.Vector2D(AllplanGeo.Point2D.GetDistance(self.wingwall.footer_key_points['Right_End'], self.wingwall.footer_key_points['Left_End']) / 2.0, -self.label_offset_wingwall_section_view))

        #----------------- view element
        view_ele = AllplanBasisElements.ViewSectionElement()
        view_ele.GeneralSectionProperties = view_props
        view_ele.ViewMatrix               = RotationAngles(-90, 90 + self.wingwall.skew_wingwall_angle, 0).get_rotation_matrix()
        view_ele.TextElements             = [view_label]
        view_ele.DimensionElements        = self.__get_wingwall_section_view_dims()
        view_ele.ReinforcementLabels      = self.__get_wingwall_section_view_reinforcement_labels()
        view_ele.SectionDefinitionData    = section_def_data

        #----------------- view_ele leaders
        self.__create_wingwall_section_view_leaders()

        #----------------- append view_ele
        self.view_ele_list.append(view_ele)

    def __create_isometric_view(self):
        """
        Method for wingwall isometric view generation
        """

        # ----------------- wouldn't create view if it was disabled
        if not self.is_isometric_view_enabled: return

        # ----------------- get BBox points
        min, max = self.wingwall.bounding_box

        matrix = AllplanGeo.Matrix3D(0.70710678118654757, 0.40824829046386302, -0.57735026918962573, 0.00000000000000000,
                                    -0.70710678118654757, 0.40824829046386302, -0.57735026918962573,  0.00000000000000000,
                                     0.00000000000000000, 0.81649658092772615, 0.57735026918962573, 0.00000000000000000,
                                     0.00000000000000000, 0.00000000000000000, 0.00000000000000000, 0.00000000000000000)

        # ----------------- calculate y-value correction based on transformed polyhedron
        transformed_geo_body = self.wingwall.geo_body * matrix
        transformed_footer_left_start_point = transformed_geo_body.GetVertex(25)[1]
        transformed_footer_left_middle_point = transformed_geo_body.GetVertex(28)[1]
        calculated_y_value_correction = abs(transformed_footer_left_middle_point.Y) - abs(transformed_footer_left_start_point.Y)

        # ----------------- calculate base point
        base_point = AllplanGeo.Point2D(self.position_isometric_view.X, self.position_isometric_view.Y + calculated_y_value_correction)

         # ----------------- general section properties
        sec_props = self.__get_general_view_props(True)
        sec_props.PlacementPoint = base_point

        # ----------------- section definition data
        section_def_data = AllplanBasisElements.SectionDefinitionData()

        # ----------------- section body
        section_def_data.SectionBody = AllplanGeo.Polyhedron3D.CreateCuboid(min, max)

        # ----------------- section clipping path
        section_path = AllplanGeo.Polyline2D()
        section_path += AllplanGeo.Point2D(min.X, min.Y)
        section_path += AllplanGeo.Point2D(max.X, min.Y)
        section_path += AllplanGeo.Point2D(max.X, max.Y)
        section_path += AllplanGeo.Point2D(min.X, max.Y)
        section_path += AllplanGeo.Point2D(min.X, min.Y)

        section_def_data.ClippingPath    = section_path
        section_def_data.DirectionVector = AllplanGeo.Vector3D(0.707, 0.707, -0.707)

        # ----------------- view text label
        view_label = AllplanBasisElements.TextElement(self.wingwall.common_props,
                                                      self.text_props,
                                                      self.label_isometric_view,
                                                      self.position_isometric_view + AllplanGeo.Vector2D(abs(max.X - min.X) / 2.0, -self.label_offset_isometric_view))

        #----------------- view element
        view_ele = AllplanBasisElements.ViewSectionElement()
        view_ele.GeneralSectionProperties = sec_props
        view_ele.ViewMatrix = matrix
        view_ele.TextElements = [view_label]
        view_ele.SectionDefinitionData    = section_def_data

        #----------------- append view_ele
        self.view_ele_list.append(view_ele)

    def __get_plan_view_dims(self):
        """
        Method creates dimension lines for plan view

        Returns:
            list - list of dimension lines
        """

        dims = []


        # ----------------- Stem part footer width
        self.dim_prop.LeadingCharacter = self.wall_stem_footer_width_dimension_text_plan_view + " "
        dims.append(self.__get_dimension_line_by_key_points(AllplanGeo.Point3D(self.wingwall.footer_key_points['Left_Start'].X, self.wingwall.footer_key_points['Left_Start'].Y, 0.0),
                                                            AllplanGeo.Point3D(self.wingwall.footer_key_points['Right_Start'].X, self.wingwall.footer_key_points['Right_Start'].Y, 0.0),
                                                            self.wingwall.stem_perpendicular_direction,
                                                            self.wingwall.stem_direction * -self.wall_stem_footer_width_dimension_offset_plan_view))

        # ----------------- Stem part footer length (right)
        self.dim_prop.LeadingCharacter = self.right_stem_footer_length_dimension_text_plan_view + " "
        dims.append(self.__get_dimension_line_by_key_points(AllplanGeo.Point3D(self.wingwall.footer_key_points['Right_Start'].X, self.wingwall.footer_key_points['Right_Start'].Y, 0.0),
                                                            AllplanGeo.Point3D(self.wingwall.footer_key_points['Right_Middle'].X, self.wingwall.footer_key_points['Right_Middle'].Y, 0.0),
                                                            self.wingwall.stem_direction,
                                                            self.wingwall.stem_perpendicular_direction * self.right_stem_footer_length_dimension_offset_plan_view))

        # ----------------- Stem part footer length (left)
        self.dim_prop.LeadingCharacter = self.left_stem_footer_length_dimension_text_plan_view + " "
        dims.append(self.__get_dimension_line_by_key_points(AllplanGeo.Point3D(self.wingwall.footer_key_points['Left_Start'].X, self.wingwall.footer_key_points['Left_Start'].Y, 0.0),
                                                            AllplanGeo.Point3D(self.wingwall.footer_key_points['Left_Middle'].X, self.wingwall.footer_key_points['Left_Middle'].Y, 0.0),
                                                            self.wingwall.stem_direction,
                                                            self.wingwall.stem_perpendicular_direction * -self.left_stem_footer_length_dimension_offset_plan_view))

        # ----------------- Stem front footer width
        self.dim_prop.LeadingCharacter = self.front_stem_footer_width_dimension_text_plan_view + " "
        dims.append(self.__get_dimension_line_by_key_points(AllplanGeo.Point3D(self.wingwall.footer_key_points['Left_Start'].X, self.wingwall.footer_key_points['Left_Start'].Y, 0.0),
                                                            AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_Start'].X, self.wingwall.wall_key_points['Left_Start'].Y, 0.0),
                                                            self.wingwall.stem_perpendicular_direction,
                                                            self.wingwall.stem_direction * -self.front_stem_footer_width_dimension_offset_plan_view))

        # ----------------- Wingwall part footer width
        self.dim_prop.LeadingCharacter = self.wingwall_footer_width_dimension_text_plan_view + " "
        dims.append(self.__get_dimension_line_by_key_points(AllplanGeo.Point3D(self.wingwall.footer_key_points['Left_End'].X, self.wingwall.footer_key_points['Left_End'].Y, 0.0),
                                                            AllplanGeo.Point3D(self.wingwall.footer_key_points['Right_End'].X, self.wingwall.footer_key_points['Right_End'].Y, 0.0),
                                                            self.wingwall.wingwall_perpendicular_direction,
                                                            self.wingwall.wingwall_direction * -self.wingwall_footer_width_dimension_offset_plan_view))

        # ----------------- Wingwall part footer length (right)
        self.dim_prop.LeadingCharacter = self.right_wingwall_footer_length_dimension_text_plan_view + " "
        dims.append(self.__get_dimension_line_by_key_points(AllplanGeo.Point3D(self.wingwall.footer_key_points['Right_Middle'].X, self.wingwall.footer_key_points['Right_Middle'].Y, 0.0),
                                                            AllplanGeo.Point3D(self.wingwall.footer_key_points['Right_End'].X, self.wingwall.footer_key_points['Right_End'].Y, 0.0),
                                                            self.wingwall.wingwall_direction,
                                                            self.wingwall.wingwall_perpendicular_direction * self.right_wingwall_footer_length_dimension_offset_plan_view))

        # ----------------- Wingwall part footer length (left)
        self.dim_prop.LeadingCharacter = self.left_wingwall_footer_length_dimension_text_plan_view + " "
        dims.append(self.__get_dimension_line_by_key_points(AllplanGeo.Point3D(self.wingwall.footer_key_points['Left_Middle'].X, self.wingwall.footer_key_points['Left_Middle'].Y, 0.0),
                                                            AllplanGeo.Point3D(self.wingwall.footer_key_points['Left_End'].X, self.wingwall.footer_key_points['Left_End'].Y, 0.0),
                                                            self.wingwall.wingwall_direction,
                                                            self.wingwall.wingwall_perpendicular_direction * -self.left_wingwall_footer_length_dimension_offset_plan_view))

        # ----------------- Stem part length
        self.dim_prop.LeadingCharacter = self.stem_wall_length_dimension_text_plan_view + " "
        dims.append(self.__get_dimension_line_by_key_points(AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_Start'].X, self.wingwall.wall_key_points['Left_Start'].Y, 0.0),
                                                            AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_Stem_Start'].X, self.wingwall.wall_key_points['Left_Stem_Start'].Y, 0.0),
                                                            self.wingwall.stem_direction,
                                                            self.wingwall.stem_perpendicular_direction * -self.stem_wall_length_dimension_offset_plan_view))

        # ----------------- Wingwall part length
        self.dim_prop.LeadingCharacter = self.wingwall_length_dimension_text_plan_view + " "
        dims.append(self.__get_dimension_line_by_key_points(AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_Stem_Start'].X, self.wingwall.wall_key_points['Left_Stem_Start'].Y, 0.0),
                                                            AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_End'].X, self.wingwall.wall_key_points['Left_End'].Y, 0.0),
                                                            self.wingwall.wingwall_direction,
                                                            self.wingwall.wingwall_perpendicular_direction * -self.wingwall_length_dimension_offset_plan_view))

        # ----------------- Wingwall part overhang length (right)
        self.dim_prop.LeadingCharacter = self.wall_coping_overhang_dimension_text_plan_view + " "
        dims.append(self.__get_dimension_line_by_key_points(AllplanGeo.Point3D(self.wingwall.wall_key_points['Right_End'].X, self.wingwall.wall_key_points['Right_End'].Y, 0.0),
                                                            AllplanGeo.Point3D(self.wingwall.wall_key_points['Right_Coping_Overhang_End'].X, self.wingwall.wall_key_points['Right_Coping_Overhang_End'].Y, 0.0),
                                                            self.wingwall.wingwall_direction,
                                                            self.wingwall.wingwall_perpendicular_direction * self.wall_coping_overhang_dimension_offset_plan_view))

        # ----------------- Wingwall front footer width
        self.dim_prop.LeadingCharacter = self.front_wingwall_footer_width_dimension_text_plan_view + " "
        dims.append(self.__get_dimension_line_by_key_points(AllplanGeo.Point3D(self.wingwall.footer_key_points['Left_End'].X, self.wingwall.footer_key_points['Left_End'].Y, 0.0),
                                                            AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_End'].X, self.wingwall.wall_key_points['Left_End'].Y, 0.0),
                                                            self.wingwall.wingwall_perpendicular_direction,
                                                            self.wingwall.wingwall_direction * -self.front_wingwall_footer_width_dimension_offset_plan_view))

        return dims

    def __create_wingwall_section_view_leaders(self):

        # ----------------- keyed construction joint
        keyed_construction_joint_leader = WingwallLeaderSymbol(self.wingwall.doc,
                                         self.position_wingwall_section_view + AllplanGeo.Vector2D(self.wingwall.wingwall_footer_width - self.wingwall.front_wingwall_footer_width - self.wingwall.wall_thickness / 2.0, self.wingwall.footer_depth + self.wingwall.keyed_construction_joint_height),
                                         AllplanGeo.Vector2D(self.keyed_joint_offset_wingwall_section_view_X, self.keyed_joint_offset_wingwall_section_view_Y),
                                         self.keyed_joint_text_wingwall_section_view.upper(),
                                         AllplanBasisElements.TextAlignment.eRightBottom)

        self.view_ele_list.extend(keyed_construction_joint_leader.create_element())

        # ----------------- wingwall heel
        wingwall_heel = WingwallLeaderSymbol(self.wingwall.doc,
                                         self.position_wingwall_section_view,
                                         AllplanGeo.Vector2D(self.heel_offset_wingwall_section_view_X, self.heel_offset_wingwall_section_view_Y),
                                         self.heel_text_wingwall_section_view.upper(),
                                         AllplanBasisElements.TextAlignment.eRightBottom)

        self.view_ele_list.extend(wingwall_heel.create_element())

        # ----------------- wingwall toe
        wingwall_toe = WingwallLeaderSymbol(self.wingwall.doc,
                                         self.position_wingwall_section_view + AllplanGeo.Vector2D(self.wingwall.wingwall_footer_width, 0),
                                         AllplanGeo.Vector2D(self.toe_offset_wingwall_section_view_X, self.toe_offset_wingwall_section_view_Y),
                                         self.toe_text_wingwall_section_view.upper(),
                                         AllplanBasisElements.TextAlignment.eLeftBottom)

        self.view_ele_list.extend(wingwall_toe.create_element())

    def __create_stem_wall_section_view_leaders(self):

        # ----------------- keyed construction joint
        keyed_construction_joint_leader = WingwallLeaderSymbol(self.wingwall.doc,
                                         self.position_stemwall_section_view + AllplanGeo.Vector2D(self.wingwall.front_stem_footer_width + self.wingwall.wall_thickness / 2.0, self.wingwall.footer_depth + self.wingwall.keyed_construction_joint_height),
                                         AllplanGeo.Vector2D(self.keyed_joint_offset_stemwall_section_view_X, self.keyed_joint_offset_stemwall_section_view_Y),
                                         self.keyed_joint_text_stemwall_section_view.upper(),
                                         AllplanBasisElements.TextAlignment.eRightBottom)

        self.view_ele_list.extend(keyed_construction_joint_leader.create_element())

        # ----------------- wingwall heel
        wingwall_heel = WingwallLeaderSymbol(self.wingwall.doc,
                                         self.position_stemwall_section_view + AllplanGeo.Vector2D(self.wingwall.wall_stem_footer_width, 0),
                                         AllplanGeo.Vector2D(self.heel_offset_stemwall_section_view_X, self.heel_offset_stemwall_section_view_Y),
                                         self.heel_text_stemwall_section_view.upper(),
                                         AllplanBasisElements.TextAlignment.eLeftBottom)

        self.view_ele_list.extend(wingwall_heel.create_element())

        # ----------------- wingwall toe
        wingwall_toe = WingwallLeaderSymbol(self.wingwall.doc,
                                         self.position_stemwall_section_view,
                                         AllplanGeo.Vector2D(self.toe_offset_stemwall_section_view_X, self.toe_offset_stemwall_section_view_Y),
                                         self.toe_text_stemwall_section_view.upper(),
                                         AllplanBasisElements.TextAlignment.eRightBottom)

        self.view_ele_list.extend(wingwall_toe.create_element())

    def __get_stem_wall_section_view_dims(self):
        """
        Method creates dimension lines for stemwall section view

        Returns:
            list - list of dimension lines
        """
        dims = []

        # ----------------- footer depth
        self.dim_prop.LeadingCharacter = self.footer_depth_dimension_text_stemwall_section_view + " "
        dims.append(self.__get_dimension_line_by_key_points(AllplanGeo.Point3D(self.wingwall.footer_key_points['Left_Start'].X, 0.0, 0.0),
                                                            AllplanGeo.Point3D(self.wingwall.footer_key_points['Left_Start'].X, 0.0, self.wingwall.footer_depth),
                                                            AllplanGeo.Vector2D(0, 1),
                                                            AllplanGeo.Vector2D(-1, 0) * self.footer_depth_dimension_offset_stemwall_section_view))

        # ----------------- footer width
        self.dim_prop.LeadingCharacter = self.footer_width_dimension_text_stemwall_section_view + " "
        dims.append(self.__get_dimension_line_by_key_points(AllplanGeo.Point3D(self.wingwall.footer_key_points['Left_Start'].X, self.wingwall.footer_key_points['Left_Start'].Y, 0.0),
                                                            AllplanGeo.Point3D(self.wingwall.footer_key_points['Right_Start'].X, self.wingwall.footer_key_points['Right_Start'].Y, 0.0),
                                                            AllplanGeo.Vector2D(1, 0),
                                                            AllplanGeo.Vector2D(0, -1) * self.footer_width_dimension_offset_stemwall_section_view))

        # ----------------- front footer width
        self.dim_prop.LeadingCharacter = self.front_footer_width_dimension_text_stemwall_section_view + " "
        dims.append(self.__get_dimension_line_by_key_points(AllplanGeo.Point3D(self.wingwall.footer_key_points['Left_Start'].X, self.wingwall.footer_key_points['Left_Start'].Y, self.wingwall.footer_depth),
                                                            AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_Start'].X, self.wingwall.wall_key_points['Left_Start'].Y, self.wingwall.footer_depth),
                                                            AllplanGeo.Vector2D(1, 0),
                                                            AllplanGeo.Vector2D(0, 1) * self.front_footer_width_dimension_offset_stemwall_section_view))

        # ----------------- height
        self.dim_prop.LeadingCharacter = self.wall_height_dimension_text_stemwall_section_view + " "
        dims.append(self.__get_dimension_line_by_key_points(AllplanGeo.Point3D(self.wingwall.wall_key_points['Right_Start'].X, 0.0, self.wingwall.footer_depth),
                                                            AllplanGeo.Point3D(self.wingwall.wall_key_points['Right_Start'].X, 0.0, self.wingwall.footer_depth + self.wingwall.wall_height),
                                                            AllplanGeo.Vector2D(0, 1),
                                                            AllplanGeo.Vector2D(1, 0) * self.wall_height_dimension_offset_stemwall_section_view))

        # ----------------- coping height
        self.dim_prop.LeadingCharacter = self.wall_coping_height_dimension_text_stemwall_section_view + " "
        dims.append(self.__get_dimension_line_by_key_points(AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_Coping_Start'].X, 0.0, self.wingwall.footer_depth + self.wingwall.wall_height - self.wingwall.wall_coping_height),
                                                            AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_Coping_Start'].X, 0.0, self.wingwall.footer_depth + self.wingwall.wall_height),
                                                            AllplanGeo.Vector2D(0, 1),
                                                            AllplanGeo.Vector2D(-1, 0) * self.wall_coping_height_dimension_offset_stemwall_section_view))

        # ----------------- coping overhang
        self.dim_prop.LeadingCharacter = self.wall_coping_overhang_dimension_text_stemwall_section_view + " "
        dims.append(self.__get_dimension_line_by_key_points(AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_Coping_Start'].X, 0.0, self.wingwall.footer_depth + self.wingwall.wall_height - self.wingwall.wall_coping_height),
                                                            AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_Start'].X, 0.0, self.wingwall.footer_depth + self.wingwall.wall_height - self.wingwall.wall_coping_height),
                                                            AllplanGeo.Vector2D(1, 0),
                                                            AllplanGeo.Vector2D(0, -1) * self.wall_coping_overhang_dimension_offset_stemwall_section_view))

        # ----------------- thickness
        self.dim_prop.LeadingCharacter = self.wall_thickness_dimension_text_stemwall_section_view + " "
        dims.append(self.__get_dimension_line_by_key_points(AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_Start'].X, 0.0, self.wingwall.footer_depth + self.wingwall.wall_height),
                                                            AllplanGeo.Point3D(self.wingwall.wall_key_points['Right_Start'].X, 0.0, self.wingwall.footer_depth + self.wingwall.wall_height),
                                                            AllplanGeo.Vector2D(1, 0),
                                                            AllplanGeo.Vector2D(0, 1) * self.wall_thickness_dimension_offset_stemwall_section_view))


        # ----------------- elevation top
        self.elev_prop.LeadingCharacter = self.top_elevation_text_stemwall_section_view + " "
        dims.append(self.__get_elevation_line_by_key_points(AllplanGeo.Point3D(self.wingwall.footer_key_points['Right_Start'].X, self.wingwall.footer_key_points['Right_Start'].Y, 0),
                                                    AllplanGeo.Point3D(self.wingwall.footer_key_points['Right_Start'].X, self.wingwall.footer_key_points['Right_Start'].Y, self.wingwall.footer_depth + self.wingwall.wall_height),
                                                    AllplanGeo.Vector2D(0, 1),
                                                    AllplanGeo.Vector2D(1, 0) * self.top_elevation_offset_stemwall_section_view))

        # ----------------- elevation bottom
        self.elev_prop.LeadingCharacter = self.bottom_elevation_text_stemwall_section_view + " "
        dims.append(self.__get_elevation_line_by_key_points(AllplanGeo.Point3D(self.wingwall.footer_key_points['Right_Start'].X, self.wingwall.footer_key_points['Right_Start'].Y, 0),
                                                    AllplanGeo.Point3D(self.wingwall.footer_key_points['Right_Start'].X, self.wingwall.footer_key_points['Right_Start'].Y, 0),
                                                    AllplanGeo.Vector2D(0, 1),
                                                    AllplanGeo.Vector2D(1, 0) * self.bottom_elevation_offset_stemwall_section_view))

        return dims

    def __get_wingwall_section_view_dims(self):
        """
        Method creates dimension lines for wingwall section view

        Returns:
            list - list of dimension lines
        """
        dims = []

        # ----------------- footer depth
        self.dim_prop.LeadingCharacter = self.footer_depth_dimension_text_wingwall_section_view + " "
        dims.append(self.__get_dimension_line_by_key_points(AllplanGeo.Point3D(self.wingwall.footer_key_points['Right_End'].X, self.wingwall.footer_key_points['Right_End'].Y, 0.0),
                                                            AllplanGeo.Point3D(self.wingwall.footer_key_points['Right_End'].X, self.wingwall.footer_key_points['Right_End'].Y, self.wingwall.footer_depth),
                                                            AllplanGeo.Vector2D(0, 1),
                                                            AllplanGeo.Vector2D(1, 0) * self.footer_depth_dimension_offset_wingwall_section_view))


        # ----------------- footer width
        self.dim_prop.LeadingCharacter = self.footer_width_dimension_text_wingwall_section_view + " "
        dims.append(self.__get_dimension_line_by_key_points(AllplanGeo.Point3D(self.wingwall.footer_key_points['Left_End'].X, self.wingwall.footer_key_points['Left_End'].Y, 0.0),
                                                            AllplanGeo.Point3D(self.wingwall.footer_key_points['Right_End'].X, self.wingwall.footer_key_points['Right_End'].Y, 0.0),
                                                            AllplanGeo.Vector2D(1, 0),
                                                            AllplanGeo.Vector2D(0, -1) * self.footer_width_dimension_offset_wingwall_section_view))

        # ----------------- front footer width
        self.dim_prop.LeadingCharacter = self.front_footer_width_dimension_text_wingwall_section_view + " "
        dims.append(self.__get_dimension_line_by_key_points(AllplanGeo.Point3D(self.wingwall.footer_key_points['Left_End'].X, self.wingwall.footer_key_points['Left_End'].Y, self.wingwall.footer_depth),
                                                            AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_End'].X, self.wingwall.wall_key_points['Left_End'].Y, self.wingwall.footer_depth),
                                                            AllplanGeo.Vector2D(1, 0),
                                                            AllplanGeo.Vector2D(0, 1) * self.front_footer_width_dimension_offset_wingwall_section_view))

        # ----------------- height
        self.dim_prop.LeadingCharacter = self.wall_height_dimension_text_wingwall_section_view + " "
        dims.append(self.__get_dimension_line_by_key_points(AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_End'].X, self.wingwall.wall_key_points['Left_End'].Y, self.wingwall.footer_depth),
                                                            AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_End'].X, self.wingwall.wall_key_points['Left_End'].Y, self.wingwall.footer_depth + self.wingwall.wall_height_end),
                                                            AllplanGeo.Vector2D(0, 1),
                                                            AllplanGeo.Vector2D(-1, 0) * self.wall_height_dimension_offset_wingwall_section_view))

        # ----------------- thickness
        self.dim_prop.LeadingCharacter = self.wall_thickness_dimension_text_wingwall_section_view + " "
        dims.append(self.__get_dimension_line_by_key_points(AllplanGeo.Point3D(self.wingwall.wall_key_points['Left_End'].X, self.wingwall.wall_key_points['Left_End'].Y, self.wingwall.footer_depth + self.wingwall.wall_height),
                                                            AllplanGeo.Point3D(self.wingwall.wall_key_points['Right_End'].X, self.wingwall.wall_key_points['Right_End'].Y, self.wingwall.footer_depth + self.wingwall.wall_height),
                                                            AllplanGeo.Vector2D(1, 0),
                                                            AllplanGeo.Vector2D(0, 1) * self.wall_thickness_dimension_offset_wingwall_section_view))

        # ----------------- elevation top
        self.elev_prop.LeadingCharacter = self.top_elevation_text_wingwall_section_view + " "
        dims.append(self.__get_elevation_line_by_key_points(AllplanGeo.Point3D(self.wingwall.footer_key_points['Left_Start'].X, self.wingwall.footer_key_points['Left_Start'].Y, 0),
                                                    AllplanGeo.Point3D(self.wingwall.footer_key_points['Left_Start'].X, self.wingwall.footer_key_points['Left_Start'].Y, self.wingwall.footer_depth + self.wingwall.wall_height_end),
                                                    AllplanGeo.Vector2D(0, 1),
                                                    AllplanGeo.Vector2D(1, 0) * self.top_elevation_offset_wingwall_section_view))

        # ----------------- elevation bottom
        self.elev_prop.LeadingCharacter = self.bottom_elevation_text_wingwall_section_view + " "
        dims.append(self.__get_elevation_line_by_key_points(AllplanGeo.Point3D(self.wingwall.footer_key_points['Left_Start'].X, self.wingwall.footer_key_points['Left_Start'].Y, 0),
                                                    AllplanGeo.Point3D(self.wingwall.footer_key_points['Left_Start'].X, self.wingwall.footer_key_points['Left_Start'].Y, 0),
                                                    AllplanGeo.Vector2D(0, 1),
                                                    AllplanGeo.Vector2D(1, 0) * self.bottom_elevation_offset_wingwall_section_view))

        return dims

    def __get_stem_wall_section_view_reinforcement_labels(self):
        """
        Method creates reinforcement labels for stem wall section view

        Returns:
            list - list of reinforcement labels
        """
        labels = AllplanReinf.ReinforcementLabelList()

        if not self.wingwall.is_reinforcement_included:
            return labels

        # ----------------- wall L shaped
        if self.wingwall.is_wingwall_L_shaped_front_reinforcement_included:
            labels.append(AllplanReinf.ReinforcementLabel(AllplanReinf.Bar,
                                                      AllplanReinf.LabelWithPointer ,
                                                      self.wingwall.stem_wall_L_shaped_bars_position,
                                                      self.label_prop,
                                                      1,
                                                      0.4,
                                                      AllplanGeo.Vector2D(self.wall_L_shaped_offset_stemwall_section_view.X, self.wall_L_shaped_offset_stemwall_section_view.Y),
                                                      AllplanGeo.Angle()))

        # ----------------- footer longitudinal
        if self.wingwall.is_wingwall_footer_longitudinal_reinforcement_included:
            labels.append(AllplanReinf.ReinforcementLabel(AllplanReinf.Bar,
                                                      AllplanReinf.LabelWithPointer ,
                                                      self.wingwall.stem_wall_footer_longitudinal_bars_position,
                                                      self.label_prop,
                                                      1,
                                                      0.4,
                                                      AllplanGeo.Vector2D(self.footer_longitudinal_offset_stemwall_section_view.X, self.footer_longitudinal_offset_stemwall_section_view.Y),
                                                      AllplanGeo.Angle()))
        # ----------------- wall longitudinal
        if self.wingwall.is_wingwall_longitudinal_front_reinforcement_included:
            labels.append(AllplanReinf.ReinforcementLabel(AllplanReinf.Bar,
                                                      AllplanReinf.LabelWithPointer ,
                                                      self.wingwall.stem_wall_longitudinal_bars_position,
                                                      self.label_prop,
                                                      1,
                                                      0.4,
                                                      AllplanGeo.Vector2D(self.wall_longitudinal_offset_stemwall_section_view.X, self.wall_longitudinal_offset_stemwall_section_view.Y),
                                                      AllplanGeo.Angle()))

        # ----------------- coping longitudinal
        if self.wingwall.is_wingwall_coping_longitudinal_reinforcement_included:
            labels.append(AllplanReinf.ReinforcementLabel(AllplanReinf.Bar,
                                                      AllplanReinf.LabelWithPointer ,
                                                      self.wingwall.stem_wall_coping_longitudinal_bars_position,
                                                      self.label_prop,
                                                      1,
                                                      0.4,
                                                      AllplanGeo.Vector2D(self.coping_longitudinal_offset_stemwall_section_view.X, self.coping_longitudinal_offset_stemwall_section_view.Y),
                                                      AllplanGeo.Angle()))

        # ----------------- coping stirrup
        if self.wingwall.is_wingwall_coping_stirrup_reinforcement_included:
            labels.append(AllplanReinf.ReinforcementLabel(AllplanReinf.Bar,
                                                      AllplanReinf.LabelWithPointer ,
                                                      self.wingwall.stem_wall_coping_stirrup_bars_position,
                                                      self.label_prop,
                                                      1,
                                                      0.4,
                                                      AllplanGeo.Vector2D(self.coping_stirrup_offset_stemwall_section_view.X, self.coping_stirrup_offset_stemwall_section_view.Y),
                                                      AllplanGeo.Angle()))

        return labels

    def __get_wingwall_section_view_reinforcement_labels(self):
        """
        Method creates reinforcement labels for wingwall section view

        Returns:
            list - list of reinforcement labels
        """
        labels = AllplanReinf.ReinforcementLabelList()

        if not self.wingwall.is_reinforcement_included:
            return labels

        # ----------------- wall L shaped
        if self.wingwall.is_wingwall_L_shaped_front_reinforcement_included:
            labels.append(AllplanReinf.ReinforcementLabel(AllplanReinf.Bar,
                                                      AllplanReinf.LabelWithPointer ,
                                                      self.wingwall.wingwall_L_shaped_bars_position_first,
                                                      self.label_prop,
                                                      1,
                                                      0.4,
                                                      AllplanGeo.Vector2D(self.wall_L_shaped_offset_wingwall_section_view.X, self.wall_L_shaped_offset_wingwall_section_view.Y),
                                                      AllplanGeo.Angle()))

        # #----------------- wall longitudinal
        if self.wingwall.is_wingwall_longitudinal_front_reinforcement_included:
            labels.append(AllplanReinf.ReinforcementLabel(AllplanReinf.Bar,
                                                      AllplanReinf.LabelWithPointer ,
                                                      self.wingwall.wingwall_longitudinal_bars_position_first,
                                                      self.label_prop,
                                                      1,
                                                      0.4,
                                                      AllplanGeo.Vector2D(self.wall_longitudinal_offset_wingwall_section_view.X, self.wall_longitudinal_offset_wingwall_section_view.Y),
                                                      AllplanGeo.Angle()))

        #----------------- coping longitudinal
        if self.wingwall.is_wingwall_coping_longitudinal_reinforcement_included:
            labels.append(AllplanReinf.ReinforcementLabel(AllplanReinf.Bar,
                                                      AllplanReinf.LabelWithPointer ,
                                                      self.wingwall.wingwall_coping_longitudinal_bars_position,
                                                      self.label_prop,
                                                      1,
                                                      0.4,
                                                      AllplanGeo.Vector2D(self.coping_longitudinal_offset_wingwall_section_view.X, self.coping_longitudinal_offset_wingwall_section_view.Y),
                                                      AllplanGeo.Angle()))

        #----------------- coping stirrup
        if self.wingwall.is_wingwall_coping_stirrup_reinforcement_included:
            labels.append(AllplanReinf.ReinforcementLabel(AllplanReinf.Bar,
                                                      AllplanReinf.LabelWithPointer ,
                                                      self.wingwall.wingwall_coping_stirrup_bars_position,
                                                      self.label_prop,
                                                      1,
                                                      0.4,
                                                      AllplanGeo.Vector2D(self.coping_stirrup_offset_wingwall_section_view.X, self.coping_stirrup_offset_wingwall_section_view.Y),
                                                      AllplanGeo.Angle()))

        return labels

    def __get_stemwall_section_view_minmax_3D(self):
        """
        Method calculates Min/max box 3D for the stem wall section view

        Returns:
            Min/max box 3D for the stem wall section view
        """

        # ----------------- min point 3D
        min = AllplanGeo.Point3D(self.wingwall.footer_key_points['Left_Start'].X, self.wingwall.footer_key_points['Left_Start'].Y, 0.0)

        # ----------------- max point 3D
        maxZ = self.wingwall.footer_depth

        if self.wingwall.wall_height > self.wingwall.wall_height_end:
            maxZ += self.wingwall.wall_height
        else:
            maxZ += self.wingwall.wall_height_end

        max = AllplanGeo.Point3D(self.wingwall.footer_key_points['Right_Middle'].X, self.wingwall.footer_key_points['Right_Middle'].Y, maxZ)

        # -------------- minmax
        return AllplanGeo.MinMax3D(min, max)

    def __get_wingwall_section_view_minmax_3D(self):
        """
        Method calculates Min/max box 3D for the wingwall section view

        Returns:
            Min/max box 3D for the stem wall section view
        """

        # ----------------- min point 3D
        min = AllplanGeo.Point3D(self.wingwall.footer_key_points['Left_End'].X, self.wingwall.footer_key_points['Left_End'].Y, 0.0)

        # ----------------- max point 3D
        maxZ = self.wingwall.footer_depth

        if self.wingwall.wall_height > self.wingwall.wall_height_end:
            maxZ += self.wingwall.wall_height
        else:
            maxZ += self.wingwall.wall_height_end

        wingwall_start_pnt = self.wingwall.footer_key_points['Right_End']  + self.wingwall.wingwall_direction * self.wingwall.wingwall_length

        max = AllplanGeo.Point3D(wingwall_start_pnt.X, wingwall_start_pnt.Y, maxZ)

        # -------------- minmax
        return AllplanGeo.MinMax3D(min, max)

    def __get_stemwall_section_view_minmax_2D(self):
        """
        Method calculates Min/max box 2D for the stem wall section view

        Returns:
            Min/max box 2D for the stem wall section view
        """
        minmax_3D = self.__get_stemwall_section_view_minmax_3D()

        return AllplanGeo.MinMax2D(AllplanGeo.Point2D(minmax_3D.Min.X, minmax_3D.Min.Y), AllplanGeo.Point2D(minmax_3D.Max.X, minmax_3D.Max.Y))

    def __get_wingwall_section_view_minmax_2D(self):
        """
        Method calculates Min/max box 2D for the wingwall section view

        Returns:
            Min/max box 2D for the stem wall section view
        """
        minmax_3D = self.__get_wingwall_section_view_minmax_3D()

        return AllplanGeo.MinMax2D(AllplanGeo.Point2D(minmax_3D.Min.X, minmax_3D.Min.Y), AllplanGeo.Point2D(minmax_3D.Max.X, minmax_3D.Max.Y))

    def __get_plan_view_minmax_3D(self):
        """
        Method calculates Min/max box 3D for the plan view

        Returns:
            Min/max box 3D for the plan view
        """

        # ----------------- min point 3D
        min = AllplanGeo.Point3D(self.wingwall.footer_key_points['Left_Start'].X, self.wingwall.footer_key_points['Left_Start'].Y, 0.0)

        # ----------------- max point 3D
        maxZ = self.wingwall.footer_depth

        if self.wingwall.wall_height > self.wingwall.wall_height_end:
            maxZ += self.wingwall.wall_height
        else:
            maxZ += self.wingwall.wall_height_end

        maxY = 0.0

        if self.wingwall.footer_key_points['Left_End'].Y < self.wingwall.wall_key_points['Left_Coping_Overhang_End'].Y:
            maxY = self.wingwall.footer_key_points['Left_End'].Y
        else:
            maxY = self.wingwall.wall_key_points['Left_Coping_Overhang_End'].Y

        max = AllplanGeo.Point3D(self.wingwall.footer_key_points['Right_End'].X, maxY, maxZ)

        # -------------- minmax
        return AllplanGeo.MinMax3D(min, max)

    def __get_plan_view_minmax_2D(self):
        """
        Method calculates Min/max box 2D for the plan view

        Returns:
            Min/max box 2D for the plan view
        """
        minmax_3D = self.__get_plan_view_minmax_3D()

        return AllplanGeo.MinMax2D(AllplanGeo.Point2D(minmax_3D.Min.X, minmax_3D.Min.Y), AllplanGeo.Point2D(minmax_3D.Max.X, minmax_3D.Max.Y))

    def __get_elevation_line_by_key_points(self, pointStart, pointEnd, lineDirection, marginDirection):
        """
        Create elavation

        Args:
            pointStart:         start elavation point.
            pointEnd:           end elavation point.
            lineDirection:      dimension line direction.
            marginDirection:    dimension label margin direction

        Returns:
            Elevation element (AllplanBasisElements.ElevationElement)
        """

        elav_points = []

        elav_points = AllplanGeo.Point3DList()
        elav_points.append(pointStart)
        elav_points.append(pointEnd)

        return AllplanBasisElements.ElevationElement(elav_points, marginDirection,
                                                     lineDirection, self.elev_prop)

    def __get_dimension_line_by_key_points(self, pointStart, pointEnd, lineDirection, marginDirection):
        """
        Create dimension

        Args:
            pointStart:         start dimension point.
            pointEnd:           end dimension point.
            lineDirection:      dimension line direction.
            marginDirection:    dimension label margin direction

        Returns:
            Dimension line element (AllplanBasisElements.DimensionLineElement)
        """

        dims = []

        dim_points = AllplanGeo.Point3DList()
        dim_points.append(pointStart)
        dim_points.append(pointEnd)

        return AllplanBasisElements.DimensionLineElement(dim_points, marginDirection, lineDirection, self.dim_prop)