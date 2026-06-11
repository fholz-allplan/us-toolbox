import math

import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_Reinforcement as AllplanReinf
import NemAll_Python_Utility as AllplanUtility
from PythonPart import PythonPart, View2D3D
from StdReinfShapeBuilder.RotationAngles import RotationAngles


class BoxCulvertView:
    """
    Definition of class for Associative views for BoxCulvert object
    """

    view_dict = {
        "Top": RotationAngles(0, 0, 0).get_rotation_matrix(),
        "Front": RotationAngles(-90, 0, 0).get_rotation_matrix(),
        "Back": RotationAngles(-90, 180, 0).get_rotation_matrix(),
        "Left": RotationAngles(-90, 90, 0).get_rotation_matrix(),
        "Right": RotationAngles(-90, -90, 0).get_rotation_matrix(),
    }

    def __init__(self, box_culvert):
        """
        Constructor

        Args:
            box_culvert : BoxCulvert - Ref to caller
        """
        pass

    def create_sections_and_views(self, build_ele):
        """
        Create the views
        """

        dim_points_z = AllplanGeo.Point3DList()

        dim_points_z.append(AllplanGeo.Point3D())
        dim_points_z.append(AllplanGeo.Point3D(0, 0, self.height))

        elevation_points_z = AllplanGeo.Point3DList()

        elevation_points_z.append(AllplanGeo.Point3D())
        elevation_points_z.append(AllplanGeo.Point3D())
        elevation_points_z.append(AllplanGeo.Point3D(0, 0, self.height))

        text_prop = AllplanBasisElements.TextProperties()

        elevation_prop = AllplanBasisElements.DimensionProperties(
            self.document, AllplanBasisElements.Dimensioning.eElevation
        )

        elevation_prop.ElevationBaseOffset = 5000

        # ----------------- label properties

        label_prop = AllplanReinf.ReinforcementLabelProperties()

        label_prop.ShowBarDiameter = True
        label_prop.ShowBarCount = True
        label_prop.ShowBarDistance = True

        # ----------------- initialize the section and view properties

        view_props = AllplanBasisElements.SectionGeneralProperties(True)

        view_format_props = view_props.FormatProperties
        view_filter_props = view_props.FilterProperties
        view_label_props = view_props.LabelingProperties

        # ----------------- section format properties

        view_format_props.IsEliminationOn = True
        view_format_props.EliminationAngle = 22

        # ----------------- labeling properties

        view_label_props.HeadingOn = False

        # ----------------- section drawing files properties

        view_draw_files_props = AllplanBasisElements.SectionDrawingFilesProperties()

        drawing_file_number = AllplanUtility.VecIntList()
        drawing_file_number.append(
            AllplanBaseElements.DrawingFileService.GetActiveFileNumber()
        )

        view_draw_files_props.DrawingNumbers = drawing_file_number

        # ----------------- section filter properties

        view_filter_props.DrawingFilesProperties = view_draw_files_props

        # ----------------- general section properties

        view_props = AllplanBasisElements.SectionGeneralProperties(True)

        view_props.Status = AllplanBasisElements.SectionGeneralProperties.State.Hidden
        view_props.ShowSectionBody = True
        view_props.FormatProperties = view_format_props
        view_props.FilterProperties = view_filter_props
        view_props.LabelingProperties = view_label_props

        # ----------------- front view

        view_label = AllplanBasisElements.TextElement(
            self.common_prop, text_prop, "Front view", AllplanGeo.Point2D(0, -1700)
        )

        dim_line_z = AllplanBasisElements.DimensionLineElement(
            dim_points_z,
            AllplanGeo.Vector2D(-500, 0),
            AllplanGeo.Vector2D(0, 1000),
            self.dim_prop,
        )

        elevation_z = AllplanBasisElements.ElevationElement(
            elevation_points_z,
            AllplanGeo.Vector2D(self.length + 500, 0),
            AllplanGeo.Vector2D(0, 1000),
            elevation_prop,
        )

        label1 = AllplanReinf.ReinforcementLabel(
            AllplanReinf.Bar,
            AllplanReinf.LabelWithPointer,
            1,
            label_prop,
            5,
            0.4,
            AllplanGeo.Vector2D(300, 0),
            AllplanGeo.Angle(),
        )
        label2 = AllplanReinf.ReinforcementLabel(
            AllplanReinf.Bar,
            AllplanReinf.LabelWithDimensionLine,
            2,
            label_prop,
            False,
            -600,
        )

        labels = AllplanReinf.ReinforcementLabelList()

        labels.append(label1)
        labels.append(label2)

        view_ele = AllplanBasisElements.ViewSectionElement()

        front_view_place_pnt = AllplanGeo.Point2D(0, -self.height - 2000)

        view_props.PlacementPoint = front_view_place_pnt
        view_props.PlacementPointType = (
            AllplanBasisElements.SectionGeneralProperties.PlacementPointPosition.TopLeft
        )

        view_ele.GeneralSectionProperties = view_props
        view_ele.ViewMatrix = RotationAngles(-90, 0, 0).get_rotation_matrix()
        view_ele.TextElements = [view_label]
        view_ele.DimensionElements = [dim_line_z, elevation_z]
        view_ele.ReinforcementLabels = labels

        view_ele_list = [view_ele]

        # ----------------- right view

        view_label = AllplanBasisElements.TextElement(
            self.common_prop,
            text_prop,
            "Right view",
            AllplanGeo.Point2D(self.length + 3000, self.width + 300),
        )

        dim_line_z = AllplanBasisElements.DimensionLineElement(
            dim_points_z,
            AllplanGeo.Vector2D(0, -500),
            AllplanGeo.Vector2D(-1000, 0),
            self.dim_prop,
        )

        label1 = AllplanReinf.ReinforcementLabel(
            AllplanReinf.Bar,
            AllplanReinf.LabelWithDimensionLine,
            1,
            label_prop,
            False,
            600,
        )
        label2 = AllplanReinf.ReinforcementLabel(
            AllplanReinf.Bar,
            AllplanReinf.LabelWithPointer,
            2,
            label_prop,
            2,
            0.4,
            AllplanGeo.Vector2D(300, 0),
            AllplanGeo.Angle(),
        )

        labels = AllplanReinf.ReinforcementLabelList()

        labels.append(label1)
        labels.append(label2)

        view_ele = AllplanBasisElements.ViewSectionElement()

        view_props.PlacementPoint = AllplanGeo.Point2D(self.length + 3000, 0)
        view_props.PlacementAngle = math.radians(90)

        view_ele.GeneralSectionProperties = view_props
        view_ele.ViewMatrix = RotationAngles(0, -90, 0).get_rotation_matrix()
        view_ele.TextElements = [view_label]
        view_ele.DimensionElements = [dim_line_z]
        view_ele.ReinforcementLabels = labels

        view_ele_list.append(view_ele)

        # ----------------- isometric view

        view_label = AllplanBasisElements.TextElement(
            self.common_prop,
            text_prop,
            "Isometric view",
            AllplanGeo.Point2D(self.length + 3000, -1700),
        )

        view_ele = AllplanBasisElements.ViewSectionElement()

        dist_fac = math.sin(30.0 / 180.0 * math.pi) * 0.77

        view_props.PlacementPoint = AllplanGeo.Point2D(
            self.length + 3000,
            -self.height * 0.77 - self.width * dist_fac - self.length * dist_fac - 2000,
        )
        view_props.PlacementAngle = 0

        view_ele.GeneralSectionProperties = view_props

        view_ele.ViewMatrix = AllplanGeo.Matrix3D(
            0.70710678118654757,
            0.40824829046386302,
            -0.57735026918962573,
            0.00000000000000000,
            -0.70710678118654757,
            0.40824829046386302,
            -0.57735026918962573,
            0.00000000000000000,
            0.00000000000000000,
            0.81649658092772615,
            0.57735026918962573,
            0.00000000000000000,
            0.00000000000000000,
            0.00000000000000000,
            0.00000000000000000,
            0.00000000000000000,
        )
        view_ele.TextElements = [view_label]

        view_ele_list.append(view_ele)

        # ----------------- front view with section body

        view_label = AllplanBasisElements.TextElement(
            self.common_prop,
            text_prop,
            "Section B-B",
            front_view_place_pnt + AllplanGeo.Point2D(0, -1500),
        )

        dim_line_z = AllplanBasisElements.DimensionLineElement(
            dim_points_z,
            AllplanGeo.Vector2D(-500, 0),
            AllplanGeo.Vector2D(0, 1000),
            self.dim_prop,
        )

        label1 = AllplanReinf.ReinforcementLabel(
            AllplanReinf.Bar,
            AllplanReinf.LabelWithPointer,
            1,
            label_prop,
            5,
            0.4,
            AllplanGeo.Vector2D(300, 0),
            AllplanGeo.Angle(),
        )
        label2 = AllplanReinf.ReinforcementLabel(
            AllplanReinf.Bar,
            AllplanReinf.LabelWithDimensionLine,
            2,
            label_prop,
            False,
            -600,
        )

        labels = AllplanReinf.ReinforcementLabelList()

        labels.append(label1)
        labels.append(label2)

        sect_ele = AllplanBasisElements.ViewSectionElement()

        sect_angle = AllplanGeo.Angle()
        sect_angle.Deg = -90

        view_props.PlacementPoint = front_view_place_pnt + AllplanGeo.Point2D(
            -100, -self.height - 2000
        )
        view_props.PlacementAngle = 0
        view_props.ShowSectionBody = True

        sect_ele.GeneralSectionProperties = view_props
        sect_ele.ViewMatrix = RotationAngles(-90, 0, 0).get_rotation_matrix()
        sect_ele.TextElements = [view_label]
        sect_ele.DimensionElements = [dim_line_z]
        sect_ele.ReinforcementLabels = labels

        section_def_data = AllplanBasisElements.SectionDefinitionData()

        section_def_data.SectionBody = AllplanGeo.Polyhedron3D.CreateCuboid(
            AllplanGeo.Point3D(-100, 1000, -100),
            AllplanGeo.Point3D(self.length + 100, 1500, self.height + 100),
        )

        section_path = AllplanGeo.Polyline2D()
        section_path += AllplanGeo.Point2D(-100, 1000)
        section_path += AllplanGeo.Point2D(self.length + 100, 1000)
        section_path += AllplanGeo.Point2D(self.length + 100, 1500)
        section_path += AllplanGeo.Point2D(-100, 1500)
        section_path += AllplanGeo.Point2D(-100, 1000)

        section_def_data.ClippingPath = section_path
        section_def_data.DirectionVector = AllplanGeo.Vector3D(0, 1, 0)

        sect_ele.SectionDefinitionData = section_def_data

        view_ele_list.append(sect_ele)

        if not build_ele.IsPythonPart.value:
            self.model_ele_list.extend(self.reinf_ele_list)
            self.model_ele_list.extend(view_ele_list)

            return

        # ----------------- create the PythonPart

        views = [View2D3D(self.model_ele_list)]

        pythonpart = PythonPart(
            "LibraryElement",
            parameter_list=build_ele.get_params_list(),
            hash_value=build_ele.get_hash(),
            python_file=build_ele.pyp_file_name,
            views=views,
            reinforcement=self.reinf_ele_list,
        )

        self.model_ele_list = pythonpart.create()

        self.model_ele_list.extend(view_ele_list)
