# Initial development – Allbau Software GmbH, http://www.allplan-tools.de
"""
Cross frame module that creates main view
"""

import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_Utility as AllplanUtility

from StdReinfShapeBuilder.RotationAngles import RotationAngles

import math

class CrossFrameViewBuilder:
    """
    Definition of class for Associative views for Cross Frame Diaphragm object
    """

    view_mat_dict = {'Top': RotationAngles(0, 0, 0).get_rotation_matrix(),
                     'Front': RotationAngles(-90, 0, 0).get_rotation_matrix(),
                     'Back': RotationAngles(-90, 180, 0).get_rotation_matrix(),
                     'Left': RotationAngles(-90, 90, 0).get_rotation_matrix(),
                     'Right': RotationAngles(-90, -90, 0).get_rotation_matrix(),
                     }

    def __init__(self, cross_frame):
        self.view_ele_list = []
        self.model_ele_list = []

        self.cross_frame = cross_frame

        # Get section points
        max_x = 0
        max_y = 0
        max_z = 0
        min_x = 0
        min_y = 0
        min_z = 0
        geometries = [ele.GetGeometryObject() for ele in cross_frame.model_ele_list if isinstance(ele.GetGeometryObject(), AllplanGeo.Polyhedron3D)]

        for geometry in geometries:
            if len(geometry.GetVertices()) > 0:
                new_max_x = max([pnt.X for pnt in geometry.GetVertices()])
                max_x = new_max_x if new_max_x > max_x else max_x

                new_max_y = max([pnt.Y for pnt in geometry.GetVertices()])
                max_y = new_max_y if new_max_y > max_y else max_y

                new_max_z = max([pnt.Z for pnt in geometry.GetVertices()])
                max_z = new_max_z if new_max_z > max_z else max_z

                new_min_x = min([pnt.X for pnt in geometry.GetVertices()])
                min_x = new_min_x if new_min_x < min_x else min_x

                new_min_y = min([pnt.Y for pnt in geometry.GetVertices()])
                min_y = new_min_y if new_min_y < min_y else min_y

                new_min_z = min([pnt.Z for pnt in geometry.GetVertices()])
                min_z = new_min_z if new_min_z < min_z else min_z

        self.base_point = AllplanGeo.Point2D(0, 500)

        self.section_pnt1 = AllplanGeo.Point2D(min_x, min_y)
        self.section_pnt2 = AllplanGeo.Point2D(min_x, max_y)
        self.section_pnt3 = AllplanGeo.Point2D(max_x, max_y)
        self.section_pnt4 = AllplanGeo.Point2D(max_x, min_y)

        self.z_rotation = cross_frame.get_degree_angle(cross_frame.z_rotation)

        self.section_pnt1 = AllplanGeo.Rotate(self.section_pnt1, self.z_rotation)
        self.section_pnt2 = AllplanGeo.Rotate(self.section_pnt2, self.z_rotation)
        self.section_pnt3 = AllplanGeo.Rotate(self.section_pnt3, self.z_rotation)
        self.section_pnt4 = AllplanGeo.Rotate(self.section_pnt4, self.z_rotation)

        self.base_point = AllplanGeo.Move(self.base_point, AllplanGeo.Vector2D(0, max([pnt.Y for pnt in [self.section_pnt1, self.section_pnt2, self.section_pnt3, self.section_pnt4]])))

        self.min_lev = min_z if min_z != 0 else -10
        self.max_lev = max_z if max_z != 0 else 10

        self.create()

    def create(self):
        """
            Create view element with dimensions, other signs
        """
        view_ele_list = []

        com_prop = AllplanBaseElements.CommonProperties()
        com_prop.GetGlobalProperties()

        self.dim_prop = AllplanBasisElements.DimensionProperties(self.cross_frame.doc,
                                                                 AllplanBasisElements.Dimensioning.eDimensionLine)
        self.text_prop = AllplanBasisElements.TextProperties()
        self.text_prop.Alignment = AllplanBasisElements.TextAlignment.eMiddleMiddle

        # ----------------- general section properties
        gen_sec_props = self.__get_general_sect_props()

        # ----------------- Front View Creation
        front_sec_props = gen_sec_props

        base_point = self.base_point

        # ----------------- section definition data
        section_def_data = AllplanBasisElements.SectionDefinitionData()

        # ----------------- get section body
        section_def_data.SectionBody = self.__get_section_body()

        # ----------------- get clipping path
        section_path = AllplanGeo.Polyline2D()
        section_path += self.section_pnt1
        section_path += self.section_pnt2
        section_path += self.section_pnt3
        section_path += self.section_pnt4
        section_path += self.section_pnt1
        section_def_data.ClippingPath = section_path
        section_def_data.DirectionVector = AllplanGeo.Rotate(
                                                             AllplanGeo.Vector3D(0, 1, 0),
                                                             AllplanGeo.Axis3D(AllplanGeo.Point3D(0,0,0), AllplanGeo.Vector3D(0,0,1)),
                                                             self.z_rotation
                                                            )  # <-- View direction

        definition_properties = AllplanBasisElements.SectionDefinitionProperties()

        # ----------------- Setting clip_path height properties
        clip_path_prop = definition_properties.ClippingPathProperties

        clip_path_prop.IsHeightFromElementOn = False

        clip_path_prop.BottomLevel = self.min_lev
        clip_path_prop.TopLevel = self.max_lev

        # ----------------- reinit
        definition_properties = AllplanBasisElements.SectionDefinitionProperties()
        definition_properties.ClippingPathProperties = clip_path_prop
        definition_properties.IsSectionBodyOn = True

        section_def_data.DefinitionProperties = definition_properties

        dim_lines = self.__create_dimensions()

        view_ele = AllplanBasisElements.ViewSectionElement()

        front_sec_props.PlacementPoint = base_point
        front_sec_props.PlacementPointType = AllplanBasisElements.SectionGeneralProperties.PlacementPointPosition.TopLeft

        view_mat = RotationAngles(0, 0, -self.z_rotation.GetDeg()).get_rotation_matrix() * \
                   AllplanGeo.Matrix3D(self.__class__.view_mat_dict['Front'])

        view_ele.GeneralSectionProperties = front_sec_props
        view_ele.ViewMatrix               = view_mat
        view_ele.TextElements             = []
        view_ele.DimensionElements        = dim_lines
        view_ele.SectionDefinitionData    = section_def_data

        view_ele_list.append(view_ele)

        self.view_ele_list = view_ele_list

        model_ele_list = []

        self.model_ele_list = model_ele_list

    def __get_section_body(self):
        """
        Method creates section body for main view
        """
        sect_body = None

        start_polygon = AllplanGeo.Polygon3D()
        start_polygon += AllplanGeo.Point3D(self.section_pnt1.X, self.section_pnt1.Y, self.min_lev)
        start_polygon += AllplanGeo.Point3D(self.section_pnt2.X, self.section_pnt2.Y, self.min_lev)
        start_polygon += AllplanGeo.Point3D(self.section_pnt3.X, self.section_pnt3.Y, self.min_lev)
        start_polygon += AllplanGeo.Point3D(self.section_pnt4.X, self.section_pnt4.Y, self.min_lev)
        start_polygon += AllplanGeo.Point3D(self.section_pnt1.X, self.section_pnt1.Y, self.min_lev)

        end_polygon = AllplanGeo.Move(start_polygon, AllplanGeo.Vector3D(0, 0, self.max_lev))

        err, sect_body = AllplanGeo.CreatePolyhedron(start_polygon, end_polygon)

        return sect_body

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
        view_props.PlacementPointType = AllplanBasisElements.SectionGeneralProperties.PlacementPointPosition.TopLeft

        return view_props

    def create_welding_symbols(self, weld_symbol_data_list):
        model_ele_list = []
        for data in weld_symbol_data_list:
            weld_symbol = WeldSymbol(data["weld_symbol_settings_data"], self.cross_frame.doc, data["start_pnts"], data["end_pnt"])
            model_ele_list.extend(weld_symbol.create_element())

        return model_ele_list

    def create_type_symbols(self):
        symbols = []

        return symbols

    def __create_dimensions(self):
        dimensions = []

        # X offset for left beam to connection beams
        dim_points = AllplanGeo.Point3DList()

        dim_points.append(AllplanGeo.Point3D(self.cross_frame.left_beam_web_thickness/2., 0, -self.cross_frame.left_beam_flange_thickness))
        dim_points.append(AllplanGeo.Point3D(self.cross_frame.left_beam_web_thickness/2. + self.cross_frame.left_beam_x_offset, 0, -self.cross_frame.left_beam_flange_thickness))

        dim_line = self.create_rotated_dim(dim_points, AllplanGeo.Vector2D(0, self.cross_frame.left_beam_flange_thickness + 100), AllplanGeo.Vector2D(1, 0),
                                                               self.dim_prop)
        dimensions.append(dim_line)

        # Z offset for left beam to connection beams
        dim_points = AllplanGeo.Point3DList()

        dim_points.append(AllplanGeo.Point3D(self.cross_frame.left_beam_web_thickness/2., 0, -self.cross_frame.left_beam_flange_thickness))
        dim_points.append(AllplanGeo.Point3D(self.cross_frame.left_beam_web_thickness/2., 0, -self.cross_frame.left_beam_flange_thickness - self.cross_frame.left_beam_z_offset))

        dim_line = self.create_rotated_dim(dim_points, AllplanGeo.Vector2D(self.cross_frame.left_beam_stiffener_plate_data["width"] + 100, 0), AllplanGeo.Vector2D(0, 1),
                                                               self.dim_prop)
        dimensions.append(dim_line)

        # Entry length for beam

        # Left beam depth
        dim_points = AllplanGeo.Point3DList()

        dim_points.append(
            AllplanGeo.Point3D(
                0,
                0,
                0,
            )
        )
        dim_points.append(
            AllplanGeo.Point3D(
                0,
                0,
                -self.cross_frame.left_beam_height,
            )
        )

        dim_prop = AllplanBasisElements.DimensionProperties(self.dim_prop)
        dim_prop.TailingCharacters = " " + self.cross_frame.left_beam_depth_add_text

        dim_line = self.create_rotated_dim(
            dim_points,
            AllplanGeo.Vector2D(-self.cross_frame.left_beam_stiffener_plate_data["width"] - 200, 0),
            AllplanGeo.Vector2D(0, 1),
            dim_prop,
        )
        dimensions.append(dim_line)

        # Right beam depth
        dim_points = AllplanGeo.Point3DList()

        dim_points.append(
            AllplanGeo.Point3D(
                self.cross_frame.x_offset,
                0,
                self.cross_frame.z_offset,
            )
        )
        dim_points.append(
            AllplanGeo.Point3D(
                self.cross_frame.x_offset,
                0,
                self.cross_frame.z_offset - self.cross_frame.right_beam_height,
            )
        )

        dim_prop = AllplanBasisElements.DimensionProperties(self.dim_prop)
        dim_prop.TailingCharacters = " " + self.cross_frame.right_beam_depth_add_text

        dim_line = self.create_rotated_dim(
            dim_points,
            AllplanGeo.Vector2D(self.cross_frame.right_beam_stiffener_plate_data["width"] + 200, 0),
            AllplanGeo.Vector2D(0, 1),
            dim_prop,
        )
        dimensions.append(dim_line)

        # Beam spacing
        dim_points = AllplanGeo.Point3DList()

        dim_points.append(
            AllplanGeo.Point3D(
                self.cross_frame.x_offset,
                0,
                0,
            )
        )
        dim_points.append(
            AllplanGeo.Point3D(
                0,
                0,
                0,
            )
        )

        dim_prop = AllplanBasisElements.DimensionProperties(self.dim_prop)
        dim_prop.TailingCharacters = " " + self.cross_frame.beam_spacing_add_text

        add_dist = abs(max(0, -(self.cross_frame.left_beam_height - self.cross_frame.right_beam_height + self.cross_frame.z_offset)))

        dim_line = self.create_rotated_dim(
            dim_points,
            AllplanGeo.Vector2D(0, -self.cross_frame.left_beam_height - add_dist -300),
            AllplanGeo.Vector2D(1, 0),
            dim_prop,
        )
        dimensions.append(dim_line)

        # Height between connection beams

        dim_points = AllplanGeo.Point3DList()

        if self.cross_frame.top_bar:
            max_beam_z = max([pnt.Z for pnt in self.cross_frame.top_beam_element.GetGeometryObject().GetVertices() if pnt.X < self.cross_frame.x_offset/2.])
        else:
            max_beam_z = max([pnt.Z for pnt in self.cross_frame.left_angled_beam_element.GetGeometryObject().GetVertices() if pnt.X < self.cross_frame.x_offset/2.])

        min_beam_z = min([pnt.Z for pnt in self.cross_frame.bot_beam_element.GetGeometryObject().GetVertices() if pnt.X < self.cross_frame.x_offset/2.])

        dim_points.append(AllplanGeo.Point3D(self.cross_frame.left_beam_web_thickness/2. + 50, 0, min_beam_z))
        dim_points.append(AllplanGeo.Point3D(self.cross_frame.left_beam_web_thickness/2. + 50, 0, max_beam_z))

        add_dist = self.cross_frame.left_beam_stiffener_plate_data["width"] if self.cross_frame.left_outer_stiffener_plate else 0

        dim_line = self.create_rotated_dim(dim_points, AllplanGeo.Vector2D(-self.cross_frame.left_beam_web_thickness - add_dist - 100, 0), AllplanGeo.Vector2D(0, 1),
                                                               self.dim_prop)
        dimensions.append(dim_line)

        # Z offset central stiffener plate

        # Fascia girder connection beam bolt distance, start, end offset
        if self.cross_frame.connection_type == 1 and (not self.cross_frame.left_connector_plates or not self.cross_frame.right_connector_plates):
            beam_start = self.cross_frame.bot_beam_start_pnt
            beam_end = self.cross_frame.bot_beam_end_pnt
            dim_points = AllplanGeo.Point3DList()
            if not self.cross_frame.left_connector_plates:
                dim_points.append(beam_start)

                dist = 0
                beam_vec = AllplanGeo.Vector3D(beam_start, beam_end)
                dist = self.cross_frame.connection_beam_fascia_bolt_start
                beam_vec.Normalize(dist)

                if self.cross_frame.connection_beam_fascia_bolt_number == 1:
                    dist+= self.cross_frame.connection_beam_fascia_bolt_distance/2.
                    beam_vec.Normalize(dist)
                    dim_points.append(beam_start + beam_vec)
                    dist+= self.cross_frame.connection_beam_fascia_bolt_distance/2.

                else:
                    dim_points.append(beam_start + beam_vec)
                    for num in range( self.cross_frame.connection_beam_fascia_bolt_number - 1):
                        dist += (self.cross_frame.bot_beam_start_entry_length - self.cross_frame.connection_beam_fascia_bolt_start -self.cross_frame.connection_beam_fascia_bolt_end) / (self.cross_frame.connection_beam_fascia_bolt_number - 1)
                        beam_vec.Normalize(dist)
                        dim_points.append(beam_start + beam_vec)

                dist += self.cross_frame.connection_beam_fascia_bolt_end
                beam_vec.Normalize(dist)
                dim_points.append(beam_start + beam_vec)
            elif not self.cross_frame.right_connector_plates:
                dim_points.append(beam_end)

                dist = 0
                beam_vec = AllplanGeo.Vector3D(beam_end, beam_start)
                dist = self.cross_frame.connection_beam_fascia_bolt_start
                beam_vec.Normalize(dist)

                if self.cross_frame.connection_beam_fascia_bolt_number == 1:
                    dist+= self.cross_frame.connection_beam_fascia_bolt_distance/2.
                    beam_vec.Normalize(dist)
                    dim_points.append(beam_end + beam_vec)
                    dist+= self.cross_frame.connection_beam_fascia_bolt_distance/2.

                else:
                    dim_points.append(beam_end + beam_vec)
                    for num in range( self.cross_frame.connection_beam_fascia_bolt_number - 1):
                        dist += (self.cross_frame.bot_beam_start_entry_length - self.cross_frame.connection_beam_fascia_bolt_start -self.cross_frame.connection_beam_fascia_bolt_end) / (self.cross_frame.connection_beam_fascia_bolt_number - 1)
                        beam_vec.Normalize(dist)
                        dim_points.append(beam_end + beam_vec)

                dist += self.cross_frame.connection_beam_fascia_bolt_end
                beam_vec.Normalize(dist)
                dim_points.append(beam_end + beam_vec)

            offset_vec = AllplanGeo.Vector2D(beam_vec.Z, -beam_vec.X)
            offset_vec.Normalize(200)

            dir_vec = AllplanGeo.Vector2D(beam_vec.X, beam_vec.Z)

            dim_line = self.create_rotated_dim(dim_points, offset_vec, dir_vec,
                                                                self.dim_prop)
            dimensions.append(dim_line)


        # Connection beam bolt distance, start, end offset
        if self.cross_frame.connection_type == 1:
            dim_points = AllplanGeo.Point3DList()
            if self.cross_frame.left_connector_plates:
                beam_start = self.cross_frame.left_angled_beam_start_pnt
                beam_end = self.cross_frame.left_angled_beam_end_pnt
                dim_points.append(beam_start)

                dist = 0
                beam_vec = AllplanGeo.Vector3D(beam_start, beam_end)
                dist = self.cross_frame.connection_beam_bolt_start
                beam_vec.Normalize(dist)

                if self.cross_frame.connection_beam_bolt_number == 1:
                    dist+= (self.cross_frame.left_lean_beam_entry_data["left_end_right_offset"] - self.cross_frame.connection_beam_bolt_start -self.cross_frame.connection_beam_bolt_end)/2.
                    beam_vec.Normalize(dist)
                    dim_points.append(beam_start + beam_vec)
                    dist+= (self.cross_frame.left_lean_beam_entry_data["left_end_right_offset"] - self.cross_frame.connection_beam_bolt_start -self.cross_frame.connection_beam_bolt_end)/2.

                else:
                    dim_points.append(beam_start + beam_vec)
                    for num in range( self.cross_frame.connection_beam_bolt_number - 1):
                        dist += (self.cross_frame.left_lean_beam_entry_data["left_end_right_offset"] - self.cross_frame.connection_beam_bolt_start -self.cross_frame.connection_beam_bolt_end) / (self.cross_frame.connection_beam_bolt_number - 1)
                        beam_vec.Normalize(dist)
                        dim_points.append(beam_start + beam_vec)

                dist += self.cross_frame.connection_beam_bolt_end
                beam_vec.Normalize(dist)
                dim_points.append(beam_start + beam_vec)
                offset_vec = AllplanGeo.Vector2D(-beam_vec.Z, beam_vec.X)
                offset_vec.Normalize(200)

                dir_vec = AllplanGeo.Vector2D(beam_vec.X, beam_vec.Z)

                dim_line = self.create_rotated_dim(dim_points, offset_vec, dir_vec,
                                                                    self.dim_prop)
                dimensions.append(dim_line)
            else:
                beam_start = self.cross_frame.right_angled_beam_start_pnt
                beam_end = self.cross_frame.right_angled_beam_end_pnt
                dim_points.append(beam_end)

                dist = 0
                beam_vec = AllplanGeo.Vector3D(beam_end, beam_start)
                dist = self.cross_frame.connection_beam_bolt_start
                beam_vec.Normalize(dist)

                if self.cross_frame.connection_beam_bolt_number == 1:
                    dist += (self.cross_frame.right_lean_beam_entry_data["right_end_left_offset"] - self.cross_frame.connection_beam_bolt_start -self.cross_frame.connection_beam_bolt_end)/2.
                    beam_vec.Normalize(dist)
                    dim_points.append(beam_end + beam_vec)
                    dist += (self.cross_frame.right_lean_beam_entry_data["right_end_left_offset"] - self.cross_frame.connection_beam_bolt_start -self.cross_frame.connection_beam_bolt_end)/2.

                else:
                    dim_points.append(beam_end + beam_vec)
                    for num in range( self.cross_frame.connection_beam_bolt_number - 1):
                        dist += (self.cross_frame.right_lean_beam_entry_data["right_end_left_offset"] - self.cross_frame.connection_beam_bolt_start -self.cross_frame.connection_beam_bolt_end) / (self.cross_frame.connection_beam_bolt_number - 1)
                        beam_vec.Normalize(dist)
                        dim_points.append(beam_end + beam_vec)

                dist += self.cross_frame.connection_beam_bolt_end
                beam_vec.Normalize(dist)
                dim_points.append(beam_end + beam_vec)
                offset_vec = AllplanGeo.Vector2D(beam_vec.Z, -beam_vec.X)
                offset_vec.Normalize(200)

                dir_vec = AllplanGeo.Vector2D(beam_vec.X, beam_vec.Z)

                dim_line = self.create_rotated_dim(dim_points, offset_vec, dir_vec,
                                                                    self.dim_prop)
                dimensions.append(dim_line)

        # Connector plate bolt edge distance, step x, step y,
        if self.cross_frame.right_connector_plates:
            edge_offset = self.cross_frame.right_top_connector_plate_bolts_data["edge_offset"]
            number_x = self.cross_frame.right_top_connector_plate_bolts_data["number_x"]
            number_y = self.cross_frame.right_top_connector_plate_bolts_data["number_y"]
            pnt1 = AllplanGeo.Point3D(
                self.cross_frame.x_offset - self.cross_frame.right_beam_web_thickness / 2. - self.cross_frame.right_beam_stiffener_plate_data["width"], 0,
                self.cross_frame.z_offset - self.cross_frame.right_beam_flange_thickness - self.cross_frame.right_beam_z_offset -
                self.cross_frame.right_top_connector_plate_data["height"])
            pnt2 = AllplanGeo.Point3D(self.cross_frame.x_offset - self.cross_frame.right_beam_web_thickness / 2. - self.cross_frame.right_beam_x_offset,
                                          0,
                                          self.cross_frame.z_offset - self.cross_frame.right_beam_flange_thickness - self.cross_frame.right_beam_z_offset)
            placement_space_x = pnt2.X - pnt1.X - edge_offset*2
            placement_space_y = pnt2.Z - pnt1.Z - edge_offset*2

            step_x = placement_space_x / (number_x - 1)  if number_x > 1 else placement_space_x / 2.
            step_y = placement_space_y / (number_y - 1) if number_y > 1 else placement_space_y / 2.

            # Edge offset
            dim_points = AllplanGeo.Point3DList()
            dim_points.append(pnt1 + AllplanGeo.Vector3D(0, 0, edge_offset))
            dim_points.append(pnt1 + AllplanGeo.Vector3D(edge_offset, 0, edge_offset))

            dim_prop = AllplanBasisElements.DimensionProperties(self.dim_prop)
            dim_prop.TailingCharacters = " " + self.cross_frame.right_bolt_edge_distance_add_text

            dim_line = self.create_rotated_dim(dim_points, AllplanGeo.Vector2D(0,-edge_offset - 100), AllplanGeo.Vector2D(1,0),
                                                                dim_prop)
            dimensions.append(dim_line)

            # step_x
            dim_points = AllplanGeo.Point3DList()
            dim_points.append(pnt1 + AllplanGeo.Vector3D(edge_offset, 0, edge_offset))
            dim_points.append(pnt1 + AllplanGeo.Vector3D(edge_offset + step_x, 0, edge_offset))

            dim_line = self.create_rotated_dim(dim_points, AllplanGeo.Vector2D(0,-edge_offset - 100), AllplanGeo.Vector2D(1,0),
                                                                self.dim_prop)
            dimensions.append(dim_line)
            # step_z
            dim_points = AllplanGeo.Point3DList()
            dim_points.append(pnt1 + AllplanGeo.Vector3D(edge_offset, 0, edge_offset))
            dim_points.append(pnt1 + AllplanGeo.Vector3D(edge_offset, 0, edge_offset + step_y))

            dim_prop = AllplanBasisElements.DimensionProperties(self.dim_prop)
            dim_prop.TailingCharacters = " " + self.cross_frame.right_bolt_pitch_add_text

            dim_line = self.create_rotated_dim(dim_points, AllplanGeo.Vector2D(placement_space_x +  100, 0), AllplanGeo.Vector2D(0,1),
                                                                dim_prop)
            dimensions.append(dim_line)
        elif self.cross_frame.left_connector_plates:
            edge_offset = self.cross_frame.left_top_connector_plate_bolts_data["edge_offset"]
            number_x = self.cross_frame.left_top_connector_plate_bolts_data["number_x"]
            number_y = self.cross_frame.left_top_connector_plate_bolts_data["number_y"]
            pnt1 = AllplanGeo.Point3D(self.cross_frame.left_beam_web_thickness / 2. + self.cross_frame.left_beam_x_offset, 0,
                                          -self.cross_frame.left_top_connector_plate_data[
                                              "height"] - self.cross_frame.left_beam_flange_thickness - self.cross_frame.left_beam_z_offset)
            pnt2 = AllplanGeo.Point3D(
                self.cross_frame.left_beam_web_thickness / 2. + self.cross_frame.left_beam_stiffener_plate_data["width"], 0,
                - self.cross_frame.left_beam_flange_thickness - self.cross_frame.left_beam_z_offset)
            placement_space_x = pnt2.X - pnt1.X - edge_offset*2
            placement_space_y = pnt2.Z - pnt1.Z - edge_offset*2

            step_x = placement_space_x / (number_x - 1)  if number_x > 1 else placement_space_x / 2.
            step_y = placement_space_y / (number_y - 1) if number_y > 1 else placement_space_y / 2.

            # Edge offset
            dim_points = AllplanGeo.Point3DList()
            dim_points.append(pnt1 + AllplanGeo.Vector3D(0, 0, edge_offset))
            dim_points.append(pnt1 + AllplanGeo.Vector3D(edge_offset, 0, edge_offset))

            dim_prop = AllplanBasisElements.DimensionProperties(self.dim_prop)
            dim_prop.TailingCharacters = " " + self.cross_frame.left_bolt_edge_distance_add_text

            dim_line = self.create_rotated_dim(dim_points, AllplanGeo.Vector2D(0,-edge_offset - 100), AllplanGeo.Vector2D(1,0),
                                                                dim_prop)
            dimensions.append(dim_line)

            # step_x
            dim_points = AllplanGeo.Point3DList()
            dim_points.append(pnt1 + AllplanGeo.Vector3D(edge_offset, 0, edge_offset))
            dim_points.append(pnt1 + AllplanGeo.Vector3D(edge_offset + step_x, 0, edge_offset))

            dim_line = self.create_rotated_dim(dim_points, AllplanGeo.Vector2D(0,-edge_offset - 100), AllplanGeo.Vector2D(1,0),
                                                                self.dim_prop)
            dimensions.append(dim_line)
            # step_z
            dim_points = AllplanGeo.Point3DList()
            dim_points.append(pnt1 + AllplanGeo.Vector3D(edge_offset, 0, edge_offset))
            dim_points.append(pnt1 + AllplanGeo.Vector3D(edge_offset, 0, edge_offset + step_y))

            dim_prop = AllplanBasisElements.DimensionProperties(self.dim_prop)
            dim_prop.TailingCharacters = " " + self.cross_frame.left_bolt_pitch_add_text

            dim_line = self.create_rotated_dim(dim_points, AllplanGeo.Vector2D(-edge_offset - 100, 0), AllplanGeo.Vector2D(0,1),
                                                                dim_prop)
            dimensions.append(dim_line)

        return dimensions

    def create_rotated_dim(self, dim_pnts, offset_vec, dir_vec, dim_prop):
        """
        Get DimensionLineElement with rotated dim_pnts (Not offset and direction vector)
        """
        for i, dim_pnt in enumerate(dim_pnts):
            dim_pnts[i] = AllplanGeo.Rotate(dim_pnt, self.z_rotation)

        return AllplanBasisElements.DimensionLineElement(dim_pnts, offset_vec, dir_vec,
                                                         dim_prop)


class WeldSymbol():
    def __init__(self, data, document, start_pnts, end_pnt):
        self.document = document

        self.model_ele_list = []

        self.start_points = start_pnts
        self.end_point   = end_pnt

        self.weld_type = data["weld_type"]
        self.location = data["location"]
        self.groove_type = data["groove_type"]

        self.weld_around = data["weld_around"]
        self.field_weld = data["field_weld"]

        self.ref_length = 10
        self.text_scale = 1

        self.show_size = data["show_size"]
        self.weld_size = data["weld_size"]
        self.weld_size0 = data["weld_size0"]
        self.groove_size = data["groove_size"]
        self.groove_size0 = data["groove_size0"]

        self.show_length = data["show_length"]
        self.weld_length = data["weld_length"]
        self.weld_length0 = data["weld_length0"]

        self.show_pitch = data["show_pitch"]
        self.weld_pitch = data["weld_pitch"]
        self.weld_pitch0 = data["weld_pitch0"]

        self.tail_note = data["tail_note"]

        self.com_prop = AllplanBaseElements.CommonProperties()

    def create_element(self):
        """
        Draw the preview
        """



        scaling_factor = self.document.GetScalingFactor()
        length = self.ref_length
        refLength = length * scaling_factor

        # Arrow Line
        for pt in self.start_points:
            pt1 = AllplanGeo.Point2D(pt)
            pt2 = AllplanGeo.Point2D(self.end_point)

            line1 = AllplanGeo.Line2D(pt1, pt2)
            self.model_ele_list.append(AllplanBasisElements.ModelElement2D(self.com_prop, line1))

            dir = 1
            if self.start_points[0].X > self.end_point.X:
                dir = -1

            # Arrow Head
            a = 15*(math.pi/180)
            d = refLength*0.1
            dx = pt2.X - pt1.X
            dy = pt2.Y - pt1.Y
            angle = math.atan2(dx,dy)
            angle1 = angle + a
            angle2 = angle - a
            ah1 = AllplanGeo.Point2D(pt1.X + math.sin(angle1)*d, pt1.Y + math.cos(angle1)*d)
            ah2 = AllplanGeo.Point2D(pt1.X + math.sin(angle2)*d, pt1.Y + math.cos(angle2)*d)
            arrow = AllplanGeo.Polygon2D()
            arrow += pt1
            arrow += ah1
            arrow += ah2
            arrow += pt1
            props = AllplanBasisElements.FillingProperties()
            props.FirstColor = AllplanBasisElements.ARGB (0, 0, 0, 0)
            self.model_ele_list.append(AllplanBasisElements.FillingElement(self.com_prop, props, arrow))
            self.model_ele_list.append(AllplanBasisElements.ModelElement2D(self.com_prop, arrow))

        # Reference Line
        pt3 = AllplanGeo.Point2D(pt2.X + refLength*dir, pt2.Y)
        line2 = AllplanGeo.Line2D(pt2, pt3)
        self.model_ele_list.append(AllplanBasisElements.ModelElement2D(self.com_prop, line2))

        # Weld Symbol
        w = refLength * 0.175
        h = w

        midX = pt2.X + (pt3.X - pt2.X)*0.5
        midPoint = AllplanGeo.Point2D(midX - w*0.25, pt2.Y)

        if self.weld_type == "Fillet":
            if self.location != "NA":
                p1 = AllplanGeo.Point2D(midPoint.X - w*0.5, midPoint.Y)
                p2 = AllplanGeo.Point2D(midPoint.X + w*0.5, midPoint.Y)
                if self.location == "Other":
                    p3 = AllplanGeo.Point2D(p1.X, midPoint.Y + h)
                else:
                    p3 = AllplanGeo.Point2D(p1.X, midPoint.Y - h)

                line3 = AllplanGeo.Line2D(p2, p3)
                self.model_ele_list.append(AllplanBasisElements.ModelElement2D(self.com_prop, line3))
                line4 = AllplanGeo.Line2D(p1, p3)
                self.model_ele_list.append(AllplanBasisElements.ModelElement2D(self.com_prop, line4))

                if self.location == "Both":
                    p3 = AllplanGeo.Point2D(p1.X, midPoint.Y + h)
                    line5 = AllplanGeo.Line2D(p2, p3)
                    self.model_ele_list.append(AllplanBasisElements.ModelElement2D(self.com_prop, line5))
                    line6 = AllplanGeo.Line2D(p1, p3)
                    self.model_ele_list.append(AllplanBasisElements.ModelElement2D(self.com_prop, line6))

        r = w*0.5
        if self.weld_type == "Spot":
            if self.location == "Arrow":
                p3 = AllplanGeo.Point2D(midPoint.X, midPoint.Y - r)
            if self.location == "Other":
                p3 = AllplanGeo.Point2D(midPoint.X, midPoint.Y + r)
            if self.location == "NA":
                p3 = AllplanGeo.Point2D(midPoint.X, midPoint.Y)

            if self.location != "Both":
                circle = AllplanGeo.Arc2D(p3, r, r, math.pi / 2, 0, math.pi * 2, True)
                self.model_ele_list.append(AllplanBasisElements.ModelElement2D(self.com_prop, circle))

        if self.weld_type == "Back":
            if self.location == "Arrow":
                circle = AllplanGeo.Arc2D(midPoint, r, r, math.pi, 0, math.pi, True)
                self.model_ele_list.append(AllplanBasisElements.ModelElement2D(self.com_prop, circle))
            if self.location == "Other":
                circle = AllplanGeo.Arc2D(midPoint, r, r, 0, 0, math.pi, True)
                self.model_ele_list.append(AllplanBasisElements.ModelElement2D(self.com_prop, circle))

        if self.weld_type == "Groove":
            if self.groove_type == "Square":
                p1 = AllplanGeo.Point2D(midPoint.X - w*0.25, midPoint.Y)
                p2 = AllplanGeo.Point2D(midPoint.X + w*0.25, midPoint.Y)
                p3 = AllplanGeo.Point2D(p1.X, midPoint.Y - h)
                p4 = AllplanGeo.Point2D(p2.X, midPoint.Y - h)
                p5 = AllplanGeo.Point2D(p1.X, midPoint.Y + h)
                p6 = AllplanGeo.Point2D(p2.X, midPoint.Y + h)
                if self.location == "Arrow" or self.location == "Both" or self.location == "NA":
                    line1 = AllplanGeo.Line2D(p1, p3)
                    self.model_ele_list.append(AllplanBasisElements.ModelElement2D(self.com_prop, line1))
                    line2 = AllplanGeo.Line2D(p2, p4)
                    self.model_ele_list.append(AllplanBasisElements.ModelElement2D(self.com_prop, line2))
                if self.location == "Other" or self.location == "Both" or self.location == "NA":
                    line3 = AllplanGeo.Line2D(p1, p5)
                    self.model_ele_list.append(AllplanBasisElements.ModelElement2D(self.com_prop, line3))
                    line4 = AllplanGeo.Line2D(p2, p6)
                    self.model_ele_list.append(AllplanBasisElements.ModelElement2D(self.com_prop, line4))

            if self.groove_type == "V":
                w1 = w*0.75
                p1 = AllplanGeo.Point2D(midPoint.X - w1, midPoint.Y - w1)
                p2 = AllplanGeo.Point2D(midPoint.X + w1, midPoint.Y - w1)
                p3 = AllplanGeo.Point2D(p1.X, midPoint.Y + w1)
                p4 = AllplanGeo.Point2D(p2.X, midPoint.Y + w1)
                if self.location == "Arrow" or self.location == "Both":
                    line1 = AllplanGeo.Line2D(midPoint, p1)
                    self.model_ele_list.append(AllplanBasisElements.ModelElement2D(self.com_prop, line1))
                    line2 = AllplanGeo.Line2D(midPoint, p2)
                    self.model_ele_list.append(AllplanBasisElements.ModelElement2D(self.com_prop, line2))
                if self.location == "Other" or self.location == "Both":
                    line3 = AllplanGeo.Line2D(midPoint, p3)
                    self.model_ele_list.append(AllplanBasisElements.ModelElement2D(self.com_prop, line3))
                    line4 = AllplanGeo.Line2D(midPoint, p4)
                    self.model_ele_list.append(AllplanBasisElements.ModelElement2D(self.com_prop, line4))

            if self.groove_type == "Bevel":
                p1 = AllplanGeo.Point2D(midPoint.X - w*0.5, midPoint.Y)
                p2 = AllplanGeo.Point2D(p1.X, midPoint.Y + w)
                p3 = AllplanGeo.Point2D(p1.X + w, midPoint.Y + w)
                p4 = AllplanGeo.Point2D(p1.X, midPoint.Y - w)
                p5 = AllplanGeo.Point2D(p1.X + w, midPoint.Y - w)
                if self.location == "Other" or self.location == "Both":
                    line1 = AllplanGeo.Line2D(p1, p2)
                    self.model_ele_list.append(AllplanBasisElements.ModelElement2D(self.com_prop, line1))
                    line2 = AllplanGeo.Line2D(p1, p3)
                    self.model_ele_list.append(AllplanBasisElements.ModelElement2D(self.com_prop, line2))
                if self.location == "Arrow" or self.location == "Both":
                    line3 = AllplanGeo.Line2D(p1, p4)
                    self.model_ele_list.append(AllplanBasisElements.ModelElement2D(self.com_prop, line3))
                    line4 = AllplanGeo.Line2D(p1, p5)
                    self.model_ele_list.append(AllplanBasisElements.ModelElement2D(self.com_prop, line4))

            if self.groove_type == "U":
                r = w*0.6
                p1 = AllplanGeo.Point2D(midPoint.X, midPoint.Y + h*0.4)
                p2 = AllplanGeo.Point2D(midPoint.X, midPoint.Y - h*0.4)
                p3 = AllplanGeo.Point2D(midPoint.X, p1.Y + r)
                p4 = AllplanGeo.Point2D(midPoint.X, p2.Y - r)
                if self.location == "Other" or self.location == "Both":
                    line1 = AllplanGeo.Line2D(midPoint, p1)
                    self.model_ele_list.append(AllplanBasisElements.ModelElement2D(self.com_prop, line1))
                    arc = AllplanGeo.Arc2D(p3, r, r, math.pi, 0, math.pi, True)
                    self.model_ele_list.append(AllplanBasisElements.ModelElement2D(self.com_prop, arc))
                if self.location == "Arrow" or self.location == "Both":
                    line1 = AllplanGeo.Line2D(midPoint, p2)
                    self.model_ele_list.append(AllplanBasisElements.ModelElement2D(self.com_prop, line1))
                    arc = AllplanGeo.Arc2D(p4, r, r, 0, 0, math.pi, True)
                    self.model_ele_list.append(AllplanBasisElements.ModelElement2D(self.com_prop, arc))

            if self.groove_type == "J":
                r = w*0.6
                pm = AllplanGeo.Point2D(midPoint.X - r*0.5, midPoint.Y)
                p1 = AllplanGeo.Point2D(midPoint.X - r*0.5, midPoint.Y + h)
                p2 = AllplanGeo.Point2D(midPoint.X - r*0.5, midPoint.Y - h)
                if self.location == "Other" or self.location == "Both":
                    line1 = AllplanGeo.Line2D(pm, p1)
                    self.model_ele_list.append(AllplanBasisElements.ModelElement2D(self.com_prop, line1))
                    arc = AllplanGeo.Arc2D(p1, r, r, math.pi*1.5, 0, math.pi/2, True)
                    self.model_ele_list.append(AllplanBasisElements.ModelElement2D(self.com_prop, arc))
                if self.location == "Arrow" or self.location == "Both":
                    line1 = AllplanGeo.Line2D(pm, p2)
                    self.model_ele_list.append(AllplanBasisElements.ModelElement2D(self.com_prop, line1))
                    arc = AllplanGeo.Arc2D(p2, r, r, 0, 0, math.pi/2, True)
                    self.model_ele_list.append(AllplanBasisElements.ModelElement2D(self.com_prop, arc))

            if self.groove_type == "FlareV":
                r = w*0.65
                w1 = r*0.35
                p1 = AllplanGeo.Point2D(midPoint.X - w1*0.5 - r, midPoint.Y)
                p2 = AllplanGeo.Point2D(midPoint.X + w1*0.5 + r, midPoint.Y)
                if self.location == "Arrow" or self.location == "Both":
                    arc = AllplanGeo.Arc2D(p1, r, r, math.pi*1.5, 0, math.pi/2, True)
                    self.model_ele_list.append(AllplanBasisElements.ModelElement2D(self.com_prop, arc))
                    arc = AllplanGeo.Arc2D(p2, r, r, math.pi, 0, math.pi/2, True)
                    self.model_ele_list.append(AllplanBasisElements.ModelElement2D(self.com_prop, arc))
                if self.location == "Other" or self.location == "Both":
                    arc = AllplanGeo.Arc2D(p1, r, r, 0, 0, math.pi/2, True)
                    self.model_ele_list.append(AllplanBasisElements.ModelElement2D(self.com_prop, arc))
                    arc = AllplanGeo.Arc2D(p2, r, r, math.pi/2, 0, math.pi/2, True)
                    self.model_ele_list.append(AllplanBasisElements.ModelElement2D(self.com_prop, arc))

            if self.groove_type == "FlareBevel":
                r = w*0.65
                w1 = r*0.35
                w2 = (r + w1)/2
                p1 = AllplanGeo.Point2D(midPoint.X - w2*0.5, midPoint.Y)
                p2 = AllplanGeo.Point2D(p1.X + w2*2, midPoint.Y)
                p3 = AllplanGeo.Point2D(p1.X, midPoint.Y + r)
                p4 = AllplanGeo.Point2D(p1.X, midPoint.Y - r)
                if self.location == "Arrow" or self.location == "Both":
                    line1 = AllplanGeo.Line2D(p1, p4)
                    self.model_ele_list.append(AllplanBasisElements.ModelElement2D(self.com_prop, line1))
                    arc = AllplanGeo.Arc2D(p2, r, r, math.pi, 0, math.pi/2, True)
                    self.model_ele_list.append(AllplanBasisElements.ModelElement2D(self.com_prop, arc))
                if self.location == "Other" or self.location == "Both":
                    line1 = AllplanGeo.Line2D(p1, p3)
                    self.model_ele_list.append(AllplanBasisElements.ModelElement2D(self.com_prop, line1))
                    arc = AllplanGeo.Arc2D(p2, r, r, math.pi/2, 0, math.pi/2, True)
                    self.model_ele_list.append(AllplanBasisElements.ModelElement2D(self.com_prop, arc))

        # Weld All-Around
        if self.weld_around == True:
            warCircle = AllplanGeo.Arc2D(pt2, r*0.65, r*0.65, math.pi / 2, 0, math.pi * 2, True)
            self.model_ele_list.append(AllplanBasisElements.ModelElement2D(self.com_prop, warCircle))

        # Field Weld
        if self.field_weld == True:
            p4 = AllplanGeo.Point2D(pt2.X, pt2.Y + h)
            fw_line1 = AllplanGeo.Line2D(pt2, p4)
            self.model_ele_list.append(AllplanBasisElements.ModelElement2D(self.com_prop, fw_line1))
            p5 = AllplanGeo.Point2D(p4.X + w*0.5*dir, p4.Y - h*0.2)
            p6 = AllplanGeo.Point2D(p4.X, p4.Y - h*0.4)
            polygon = AllplanGeo.Polygon2D()
            polygon += p4
            polygon += p5
            polygon += p6
            polygon += p4
            props = AllplanBasisElements.FillingProperties()
            props.FirstColor = AllplanBasisElements.ARGB (0, 0, 0, 0)
            self.model_ele_list.append(AllplanBasisElements.FillingElement(self.com_prop, props, polygon))
            self.model_ele_list.append(AllplanBasisElements.ModelElement2D(self.com_prop, polygon))

        # Tail information if NOTE added
        text_prop = AllplanBasisElements.TextProperties()
        th = length*0.1 * self.text_scale
        tw = th*0.75
        if self.tail_note != "":
            text_prop.Height = th
            text_prop.Width = tw
            if dir>0:
                text_prop.Alignment = AllplanBasisElements.TextAlignment.eLeftMiddle
            else:
                text_prop.Alignment = AllplanBasisElements.TextAlignment.eRightMiddle
            text_prop.Type = AllplanBasisElements.TextType.eNormalText
            tnp = AllplanGeo.Point2D(pt3.X + w*0.5*dir, pt3.Y)
            self.model_ele_list.append(AllplanBasisElements.TextElement(self.com_prop, text_prop, self.tail_note, tnp))
            # Add extra lines on end of ref line
            tnp1 = AllplanGeo.Point2D(pt3.X + w*0.5*dir, pt3.Y + w*0.5)
            tnp2 = AllplanGeo.Point2D(pt3.X + w*0.5*dir, pt3.Y - w*0.5)
            tn_line1 = AllplanGeo.Line2D(pt3, tnp1)
            self.model_ele_list.append(AllplanBasisElements.ModelElement2D(self.com_prop, tn_line1))
            tn_line2 = AllplanGeo.Line2D(pt3, tnp2)
            self.model_ele_list.append(AllplanBasisElements.ModelElement2D(self.com_prop, tn_line2))

        # Left Hand Note
        txt = ""
        if self.show_size == True:
            if self.location == "Arrow" or self.location == "Both":
                txt = self.weld_size
                if self.weld_type == "Groove" and self.groove_size != "":
                    txt = txt + "(" + self.groove_size + ")"
                text_prop.Height = th
                text_prop.Width = tw
                text_prop.Alignment = AllplanBasisElements.TextAlignment.eMiddleTop
                text_prop.Type = AllplanBasisElements.TextType.eNormalText
                sp1 = AllplanGeo.Point2D(midPoint.X - refLength*0.25, pt3.Y - h*0.2)
                self.model_ele_list.append(AllplanBasisElements.TextElement(self.com_prop, text_prop, txt, sp1))
            if self.location == "Other" or self.location == "Both":
                txt = self.weld_size0
                if self.weld_type == "Groove" and self.groove_size0 != "":
                    txt = txt + "(" + self.groove_size0 + ")"
                text_prop.Height = th
                text_prop.Width = tw
                text_prop.Alignment = AllplanBasisElements.TextAlignment.eMiddleBottom
                text_prop.Type = AllplanBasisElements.TextType.eNormalText
                sp2 = AllplanGeo.Point2D(midPoint.X - refLength*0.25, pt3.Y + h*0.2)
                self.model_ele_list.append(AllplanBasisElements.TextElement(self.com_prop, text_prop, txt, sp2))

        # Right Hand Note
        txt = ""
        if self.show_length == True:
            if self.location == "Arrow" or self.location == "Both":
                txt = self.weld_length
                if self.show_pitch == True:
                    txt = txt + "-" + self.weld_pitch
                text_prop.Height = th
                text_prop.Width = tw
                text_prop.Alignment = AllplanBasisElements.TextAlignment.eMiddleTop
                text_prop.Type = AllplanBasisElements.TextType.eNormalText
                lp1 = AllplanGeo.Point2D(midPoint.X + refLength*0.3, pt3.Y - h*0.2)
                self.model_ele_list.append(AllplanBasisElements.TextElement(self.com_prop, text_prop, txt, lp1))
            if self.location == "Other" or self.location == "Both":
                txt = self.weld_length0
                if self.show_pitch == True:
                    txt = txt + "-" + self.weld_pitch0
                text_prop.Height = th
                text_prop.Width = tw
                text_prop.Alignment = AllplanBasisElements.TextAlignment.eMiddleBottom
                text_prop.Type = AllplanBasisElements.TextType.eNormalText
                lp2 = AllplanGeo.Point2D(midPoint.X + refLength*0.3, pt3.Y + h*0.2)
                self.model_ele_list.append(AllplanBasisElements.TextElement(self.com_prop, text_prop, txt, lp2))

        return self.model_ele_list

class SpecialSizeSymbol():
    def __init__(self, document, start_pnt, end_pnt, text):
        self.document = document

        self.model_ele_list = []

        self.start_point = start_pnt
        self.end_point   = end_pnt

        self.txt = text

        self.ref_length = 10
        self.text_scale = 1

        self.com_prop = AllplanBaseElements.CommonProperties()

    def create_element(self):
        """
            Create elements
        """
        scaling_factor = self.document.GetScalingFactor()
        length = self.ref_length
        refLength = length * scaling_factor

        # Arrow Line
        pt1 = AllplanGeo.Point2D(self.start_point)
        pt2 = AllplanGeo.Point2D(self.end_point)

        line1 = AllplanGeo.Line2D(pt1, pt2)
        self.model_ele_list.append(AllplanBasisElements.ModelElement2D(self.com_prop, line1))

        dir = 1
        if self.start_point.X > self.end_point.X:
            dir = -1

        # Arrow Head
        a = 15*(math.pi/180)
        d = refLength*0.1
        dx = pt2.X - pt1.X
        dy = pt2.Y - pt1.Y
        angle = math.atan2(dx,dy)
        angle1 = angle + a
        angle2 = angle - a
        ah1 = AllplanGeo.Point2D(pt1.X + math.sin(angle1)*d, pt1.Y + math.cos(angle1)*d)
        ah2 = AllplanGeo.Point2D(pt1.X + math.sin(angle2)*d, pt1.Y + math.cos(angle2)*d)
        arrow = AllplanGeo.Polygon2D()
        arrow += pt1
        arrow += ah1
        arrow += ah2
        arrow += pt1
        props = AllplanBasisElements.FillingProperties()
        props.FirstColor = AllplanBasisElements.ARGB (0, 0, 0, 0)
        self.model_ele_list.append(AllplanBasisElements.FillingElement(self.com_prop, props, arrow))
        self.model_ele_list.append(AllplanBasisElements.ModelElement2D(self.com_prop, arrow))

        # Reference Line
        pt3 = AllplanGeo.Point2D(pt2.X + refLength*dir, pt2.Y)
        line2 = AllplanGeo.Line2D(pt2, pt3)
        self.model_ele_list.append(AllplanBasisElements.ModelElement2D(self.com_prop, line2))

        # Weld Symbol
        w = refLength * 0.175
        h = w

        midX = pt2.X + (pt3.X - pt2.X)*0.5
        midPoint = AllplanGeo.Point2D(midX - w*0.25, pt2.Y)
        text_prop = AllplanBasisElements.TextProperties()
        th = length*0.1 * self.text_scale
        tw = th*0.75

        # Left Hand Note
        txt = self.txt
        text_prop.Height = th
        text_prop.Width = tw
        text_prop.Alignment = AllplanBasisElements.TextAlignment.eMiddleBottom
        text_prop.Type = AllplanBasisElements.TextType.eNormalText
        sp2 = AllplanGeo.Point2D(midPoint.X - refLength*0.25, pt3.Y + h*0.2)
        self.model_ele_list.append(AllplanBasisElements.TextElement(self.com_prop, text_prop, txt, sp2))

        return self.model_ele_list