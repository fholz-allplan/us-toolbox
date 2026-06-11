import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_Utility as AllplanUtility


from StdReinfShapeBuilder.RotationAngles import RotationAngles

from ..Manhole.ManholeEnums import eViewRepresentation


class AssoView:
    """
    Class of Associative view for ManholePart object
    """
    view_mat_dict = {'Top': RotationAngles(0, 0, 0).get_rotation_matrix(),
                     'Front': RotationAngles(-90, 0, 0).get_rotation_matrix(),
                     'Back': RotationAngles(-90, 180, 0).get_rotation_matrix(),
                     'Left': RotationAngles(-90, 90, 0).get_rotation_matrix(),
                     'Right': RotationAngles(-90, -90, 0).get_rotation_matrix(),
                     }

    view_label_text_prop = AllplanBasisElements.TextProperties()
    view_label_common_prop = AllplanBaseElements.CommonProperties()

    def __init__(self, element, pnt=AllplanGeo.Point2D(), proj='Front', viewfilter=eViewRepresentation.eAll):
        """
        Constructor
        :param element:         ManholePart - Ref to caller
        :param pnt:             NemAll_Python_Geometry.Point2D - View base point
        :param proj:            string - Projection type
        :param viewfilter:      eViewRepresentation - View filter enum value
        """
        self.scale = element.doc.GetScalingFactor()
        self.element = element
        self.cur_fm_num = self.element.manhole.cur_fm_num
        self.dim_prop = AllplanBasisElements.DimensionProperties(self.element.doc,
                                                                 AllplanBasisElements.Dimensioning.eDimensionLine)
        # ----------------- general section properties
        gen_sec_props = self.__get_general_sect_props(pnt)

        # ----------------- section definition data
        section_def_data = AllplanBasisElements.SectionDefinitionData()
        section_def_data.SectionBody = self.element.get_section_body()
        section_def_data.ClippingPath = self.element.get_clipping_path(0.75 * self.element.step_ver)
        section_def_data.DirectionVector = AllplanGeo.Vector3D(0, 1, 0)  # <-- View direction

        definition_properties = AllplanBasisElements.SectionDefinitionProperties()

        # ----------------- Setting clip_path height properties
        clip_path_prop = definition_properties.ClippingPathProperties

        clip_path_prop.IsHeightFromElementOn = False
        self.min_lev, self.max_lev = self.element.get_min_max_level()
        self.top_coord = pnt.Y + element.height

        clip_path_prop.BottomLevel = self.min_lev
        clip_path_prop.TopLevel = self.max_lev

        # ----------------- reinit
        definition_properties = AllplanBasisElements.SectionDefinitionProperties()
        definition_properties.ClippingPathProperties = clip_path_prop

        section_def_data.DefinitionProperties = definition_properties

        # ----------------- view element
        self.asso = AllplanBasisElements.ViewSectionElement()

        self.asso.GeneralSectionProperties = gen_sec_props
        self.asso.ViewMatrix = __class__.view_mat_dict[proj]
        self.asso.SectionDefinitionData = section_def_data

        # ----------------- Dimensions
        z_dims = []
        if getattr(element, 'get_dim_points_z', None):
            z_dims = self.add_z_dims(element.get_dim_points_z())

        x_dims = []
        if getattr(element, 'get_dim_points_x', None):
            x_dims = self.add_x_dims(element.get_dim_points_x())

        dims = z_dims + x_dims
        if dims:
            self.asso.DimensionElements = dims

    def get_asso(self):
        """
        Method returns Associative view object and its top coord
        :return:    NemAll_Python_BasisElements.ViewSectionElement - View object,
                    float - top coordinate of the view
        """
        return self.asso, self.top_coord

    def __get_general_sect_props(self, pnt):
        """
        Method initialize the section and view properties from default ones

        :param pnt:         NemAll_Python_Geometry.Point2D - View base point
        :return:            NemAll_Python_BasisElements.SectionGeneralProperties - general view properties
        """

        view_props = AllplanBasisElements.SectionGeneralProperties(True)

        view_format_props = view_props.FormatProperties
        view_filter_props = view_props.FilterProperties
        view_label_props = view_props.LabelingProperties
        view_vis_hidden_props = view_props.VisibleHiddenEdgesProperties

        # ----------------- section format properties
        view_format_props.IsEliminationOn = False
        view_format_props.EliminationAngle = 60

        # ----------------- labeling properties
        view_label_props.HeadingOn = False

        # ----------------- section drawing files properties
        view_draw_files_props = AllplanBasisElements.SectionDrawingFilesProperties()

        drawing_file_number = AllplanUtility.VecIntList()
        drawing_file_number.append(self.cur_fm_num)

        view_draw_files_props.DrawingNumbers = drawing_file_number

        # ----------------- section filter properties
        view_filter_props.DrawingFilesProperties = view_draw_files_props

        # ----------------- Visible and hidden edges properties
        view_vis_hidden_props.IsVisibleEdgesOn = False

        # ----------------- general section properties
        view_props = AllplanBasisElements.SectionGeneralProperties(True)

        view_props.Status = AllplanBasisElements.SectionGeneralProperties.State.Hidden
        view_props.ShowSectionBody = True
        view_props.FormatProperties = view_format_props
        view_props.FilterProperties = view_filter_props
        view_props.LabelingProperties = view_label_props
        view_props.VisibleHiddenEdgesProperties = view_vis_hidden_props
        view_props.PlacementPoint = pnt
        view_props.PlacementPointType = 6 # AllplanBasisElements.SectionGeneralProperties.PlacementPointPosition.BottomCenter

        return view_props

    def add_z_dims(self, points):
        """
        Method creates vertical dimension lines
        :param points:      NemAll_Python_Geometry.Point3DList() - list of dimension points
        :return:            list - list of dimension lines
        """
        dims = []
        if points:  # <== Empty point list will crush Allplan
            dim_line_z = AllplanBasisElements.DimensionLineElement(points,
                                                                   AllplanGeo.Vector2D(-10*self.scale, 0),
                                                                   AllplanGeo.Vector2D(0, 1000),
                                                                   self.dim_prop)
            dims.append(dim_line_z)
        return dims

    def add_x_dims(self, points):
        """
        Method creates horizontal dimension lines
        :param points:      NemAll_Python_Geometry.Point3DList() - list of dimension points
        :return:            list - list of dimension lines
        """
        dims = []
        if points:  # <== Empty point list will crush Allplan
            dim_line_x = AllplanBasisElements.DimensionLineElement(points,
                                                                   AllplanGeo.Vector2D(0, -10 * self.scale),
                                                                   AllplanGeo.Vector2D(1000, 0),
                                                                   self.dim_prop)
            dims.append(dim_line_x)
        return dims