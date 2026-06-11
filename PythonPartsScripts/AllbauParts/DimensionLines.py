import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_IFW_Input as AllplanIFW
import math
import os

from PythonPart import View2D3D, PythonPart
from BuildingElementService import BuildingElementService
from BuildingElementPaletteService import BuildingElementPaletteService
from BuildingElementListService import BuildingElementListService

print('Load DimensionLines.py')


# Method for checking the supported versions
def check_allplan_version(build_ele, version):
    """
    Check the current Allplan version

    Args:
        build_ele: the building element.
        version:   the current Allplan version

    Returns:
        True/False if version is supported by this script
    """

    return True


def create_element(build_ele, doc):
    """
    Creation of element (only necessary for the library preview)

    Args:
        build_ele: the building element.
        doc:       input document
    """

    del build_ele

    dim_prop = AllplanBasisElements.DimensionProperties(doc, AllplanBasisElements.Dimensioning.eDimensionLine)

    dim_prop.TextHeightDimensionNumber = 3
    dim_prop.FontIDDimensionNumber = 3
    dim_prop.LeadingCharacter = ""
    dim_prop.TailingCharacters = ""
    dim_prop.TextLocation = AllplanBasisElements.TextLocation.eBASIS_DIM_TOP_CENTER

    dim_points = AllplanGeo.Point3DList()
    dim_points.append(AllplanGeo.Point3D())
    dim_points.append(AllplanGeo.Point3D(1000, 0, 0))

    dim_line_x = AllplanBasisElements.DimensionLineElement(dim_points,
                                                           AllplanGeo.Vector2D(0, -1500), AllplanGeo.Vector2D(1000, 0),
                                                           dim_prop)

    return ([dim_line_x], None, None)


# def move_handle(build_ele, handle_prop, input_pnt, doc):
#     """
#     Modify the element geometry by handles

#     Args:
#         build_ele:  the building element.
#         handle_prop handle properties
#         input_pnt:  input point
#         doc:        input document
#     """
#     return create_element(build_ele, doc)


def create_interactor(coord_input, pyp_path, show_pal_close_btn, str_table_service, build_ele_list, build_ele_composite,
                      control_props_list, modify_uuid_list):
    """
    Create the interactor

    Args:
        coord_input:        coordinate input
        pyp_path:           path of the pyp file
        str_table_service:  string table service
    """

    return DimensionLines(coord_input, pyp_path, str_table_service, build_ele_list, build_ele_composite,
                          control_props_list, modify_uuid_list)


class DimensionLines():
    """
    Implementation of the pi_plates class
    """

    def __init__(self, coord_input, pyp_path, str_table_service, build_ele_list, build_ele_composite,
                 control_props_list, modify_uuid_list):
        """
        Initialisation of class pi_plates_geo

        Args:
            doc: Input document
        """
        self.m_model_ele_list = []
        self.m_handle_list = []

        self.preview_ele_list = []
        self.model_ele_list = []
        self.text_ele_list = []
        self.build_ele_list = build_ele_list
        self.build_ele_composite = build_ele_composite
        self.control_props_list = control_props_list
        self.modify_uuid_list = modify_uuid_list
        self.build_ele_service = BuildingElementService()

        self.coord_input = coord_input
        self.pyp_path = pyp_path
        self.str_table_service = str_table_service
        self.drawing_mode = False
        self.placement_point_input = True
        self.placement_point = AllplanGeo.Point3D()
        self.current_point = AllplanGeo.Point3D()
        # for aligned mode
        self.start_point_vector_input = False
        self.start_point_vector = AllplanGeo.Point3D()
        self.end_point_vector_input = False
        self.end_point_vector = AllplanGeo.Point3D()
        # for direct mode
        self.first_point_input = False
        self.first_point = AllplanGeo.Point3D()
        self.second_point = None
        # ----------------
        self.deletion_mode = False
        self.point_to_delete = AllplanGeo.Point3D()
        self.add_mode = False
        self.point_to_add = AllplanGeo.Point3D()
        # ----------------

        self.palette_service = BuildingElementPaletteService(self.build_ele_list, self.build_ele_composite,
                                                             "",
                                                             self.control_props_list, "DimensionLinesInteractor")
        self.palette_service.show_palette("DimensionLinesInteractor")
        # ------------------------------------
        self.document = self.coord_input.GetInputViewDocument()

        self.com_prop = AllplanBaseElements.CommonProperties()
        self.dim_prop = AllplanBasisElements.DimensionProperties(
            self.document, AllplanBasisElements.Dimensioning.eDimensionLine)

        self.dim_prop_text_height_default = self.dim_prop.TextHeightDimensionNumber
        self.dim_prop_text_location_default = self.dim_prop.TextLocation
        self.dim_prop_leading_character_default = self.dim_prop.LeadingCharacter
        self.dim_prop_tailing_character_default = self.dim_prop.TailingCharacters
        self.dim_prop.TextHeightDimensionNumber = 0.002

        self.dim_points = AllplanGeo.Point3DList()

        # get user properties
        self.set_common_properties(self.build_ele_list[0])

        # list of text boxes
        self.ele_list = []
        # list for previous text elements
        self.ele_list_prev = []
        # only unique dimension points
        self.dim_points_unique = []
        # Define common style properties
        self.common_props = AllplanBaseElements.CommonProperties()
        self.common_props.GetGlobalProperties()
        # Define text properties
        self.text_prop = AllplanBasisElements.TextProperties()
        # The label of the text on previous step
        self.prev_text_label     = ""
        self.dim_points_set      = set()

        if self.build_ele_list[0].IsCreated.value:
            self.create_element()
        else:
            self.load_defaults_from_file()
            self.set_common_properties(self.build_ele_list[0])
            self.start_points_input()

    def modify_element_property(self, page, name, value):
        """
        Modify property of element

        Args:
            page:   the page of the property
            name:   the name of the property.
            value:  new value for property.
        """
        print("Modified:" + name + "=" + str(value))
        update_palette = self.palette_service.modify_element_property(page, name, value)

        # update user properties
        self.set_common_properties(self.build_ele_list[0])

        if self.build_ele_list[0].IsDrawing.value == True:
            if name == "RadioGroupPlacementMode":
                self.clean_before_new_line()
                self.start_points_input()

        if update_palette:
            self.palette_service.update_palette(-1, False)

        self.create_element()

    def start_points_input(self, upd_palette = True):
        self.drawing_mode = True
        self.build_ele_list[0].IsDrawing.value = True

        if self.placement_mode == 3:
            self.first_point_input = True
            self.placement_point_input = False
            self.coord_input.InitNextPointInput(AllplanIFW.InputStringConvert("Select first point"))
        else:
            self.placement_point_input = True
            self.first_point_input = False
            self.coord_input.InitNextPointInput(AllplanIFW.InputStringConvert("Select placement point"))
        if upd_palette:
            self.palette_service.update_palette(-1, True)

    def on_cancel_function(self):
        """
        Check for input function cancel in case of ESC

        Returns:
            True/False for success.
        """
        if self.drawing_mode:
            self.clean_before_new_line()

            self.create()
            self.palette_service.update_palette(-1, True)
            self.coord_input.InitNextPointInput(AllplanIFW.InputStringConvert(""))

            return False

        if self.deletion_mode:
            self.deletion_mode = False
            self.coord_input.InitNextPointInput(AllplanIFW.InputStringConvert(""))
            return False

        if self.add_mode:
            self.add_mode = False
            self.coord_input.InitNextPointInput(AllplanIFW.InputStringConvert(""))
            return False

        ele_list = self.model_ele_list
        if ele_list:
            self.build_ele_list[0].IsCreated.value = True
            self.build_ele_list[0].IsDrawing.value = False
            pythonpart = PythonPart("Dimension Line",
                                    parameter_list  = BuildingElementListService.get_params_list(self.build_ele_list),
                                    hash_value      = BuildingElementListService.get_hash(self.build_ele_list),
                                    python_file     = self.build_ele_list[0].pyp_file_name,
                                    views           = [View2D3D(ele_list)],
                                    matrix          = AllplanGeo.Matrix3D())

            AllplanBaseElements.CreateElements(self.coord_input.GetInputViewDocument(),
                                                AllplanGeo.Matrix3D(),
                                                pythonpart.create(), self.modify_uuid_list, None)
        self.save_defaults_to_file()
        self.palette_service.close_palette()

        return True

    def create_element(self):
        try:
            self.create()
        except Exception:
            return

    def on_preview_draw(self):
        """
        Handles the preview draw event
        """
        if self.drawing_mode:
            if self.placement_point_input or self.first_point_input:
                return

            input_pnt = self.coord_input.GetCurrentPoint(self.first_point).GetPoint()

            self.draw_preview(input_pnt)
        elif self.deletion_mode or self.add_mode:
            return
        else:
            if self.model_ele_list:
                AllplanBaseElements.DrawElementPreview(self.coord_input.GetInputViewDocument(),
                                                    AllplanGeo.Matrix3D(),
                                                    self.model_ele_list, False, None)

    def on_mouse_leave(self):
        """
        Handles the mouse leave event
        """
        self.on_preview_draw()

    def process_mouse_msg(self, mouse_msg, pnt, msg_info):
        """
        Process the mouse message event

        Args:
            mouse_msg:  the mouse message.
            pnt:        the input point in view coordinates
            msg_info:   additional message info.

        Returns:
            True/False for success.
        """

        input_pnt = self.coord_input.GetInputPoint(mouse_msg, pnt, msg_info,
                                                   self.placement_point, not self.placement_point).GetPoint()

        if self.drawing_mode or self.deletion_mode or self.add_mode:
            # define kind of input_pnt
            self.define_input_point_kind(input_pnt)

        else:
            if self.model_ele_list:
                AllplanBaseElements.DrawElementPreview(self.coord_input.GetInputViewDocument(),
                                                       AllplanGeo.Matrix3D(),
                                                       self.model_ele_list, False, None)

        if self.coord_input.IsMouseMove(mouse_msg):
            return True

        if self.drawing_mode:
            if self.placement_mode == 3:
                if self.first_point_input:
                    self.first_point_input = False
                    self.second_point_input = True
                    self.placement_point = input_pnt
                    self.first_point = input_pnt
                    self.build_ele_list[0].DimensionPoints.value += AllplanGeo.Point2D(self.first_point)
                    self.build_ele_list[0].PlacementPoint.value = AllplanGeo.Point2D(self.placement_point)
                    self.coord_input.InitNextPointInput(AllplanIFW.InputStringConvert("Select second point"))
                elif self.second_point_input:
                    self.second_point_input = False
                    self.placement_point_input = True
                    self.second_point = input_pnt
                    self.build_ele_list[0].DimensionPoints.value += AllplanGeo.Point2D(self.second_point)
                    self.coord_input.InitNextPointInput(AllplanIFW.InputStringConvert("Select through point"))
                elif self.placement_point_input:
                    self.placement_point_input = False
                    self.dim_points.append(self.second_point)
                    self.build_ele_list[0].PlacementPoint.value = AllplanGeo.Point2D(self.placement_point)
                    self.coord_input.InitNextPointInput(AllplanIFW.InputStringConvert("Select next point"))
                else:
                    self.current_point = input_pnt
                    self.build_ele_list[0].DimensionPoints.value += AllplanGeo.Point2D(self.current_point)
                    self.coord_input.InitNextPointInput(AllplanIFW.InputStringConvert("Select next point"))
            else:
                if self.placement_point_input:
                    self.placement_point_input = False
                    self.build_ele_list[0].PlacementPoint.value = AllplanGeo.Point2D(self.placement_point)

                    if self.placement_mode == 2:
                        self.start_point_vector_input = True
                        self.coord_input.InitNextPointInput(AllplanIFW.InputStringConvert("Select start point of vector"))
                    else:
                        self.first_point_input = True
                        self.coord_input.InitNextPointInput(AllplanIFW.InputStringConvert("Select dimension point"))

                # for aligned mode
                elif self.start_point_vector_input:
                    self.start_point_vector_input = False
                    self.end_point_vector_input = True
                    self.coord_input.InitNextPointInput(AllplanIFW.InputStringConvert("Select end point of vector"))
                elif self.end_point_vector_input:
                    self.end_point_vector_input = False
                    self.first_point_input = True
                    self.coord_input.InitNextPointInput(AllplanIFW.InputStringConvert("Select dimension point"))
                # -------------------------------------

                elif self.first_point_input:
                    self.first_point_input = False
                    self.build_ele_list[0].DimensionPoints.value += AllplanGeo.Point2D(self.first_point)
                    self.coord_input.InitNextPointInput(AllplanIFW.InputStringConvert("Select dimension point"))
                else:
                    self.current_point = input_pnt
                    self.build_ele_list[0].DimensionPoints.value += AllplanGeo.Point2D(self.current_point)
                    self.coord_input.InitNextPointInput(AllplanIFW.InputStringConvert("Select dimension point"))

        elif self.deletion_mode:
            self.coord_input.InitNextPointInput(AllplanIFW.InputStringConvert("Select point to delete"))
            self.delete_point(self.point_to_delete)
            return True
        elif self.add_mode:
            self.coord_input.InitNextPointInput(AllplanIFW.InputStringConvert("Select point to add"))
            self.add_point(self.point_to_add)
            return True

        self.palette_service.update_palette(-1, True)
        return True

    def on_control_event(self, event_id):
        """
        On control event

        Args:
            event_id: event id of control.
        """

        # when click on button "Create"
        if event_id == 1001:
            self.clean_before_new_line()
            self.build_ele_list[0].PlacementPoint.value = AllplanGeo.Point2D(0, 0)
            self.build_ele_list[0].DirectionVector.value = AllplanGeo.Vector2D(0, 0)
            self.build_ele_list[0].DimensionPoints.value.Clear()
            self.dim_points = AllplanGeo.Point3DList()

            self.start_points_input()

            return

        # when click on button "Delete"
        if event_id == 1002:
            self.enable_delete_mode()
            return

        # when click on button "Add"
        if event_id == 1003:
            self.enable_add_mode()
            return

        return True

    def create_text_label(self, length, coords, angle=AllplanGeo.Angle(0.), text_alignment=AllplanBasisElements.TextAlignment.eMiddleMiddle):
        # Common text props
        common_props = AllplanBaseElements.CommonProperties()
        # common_props.GetGlobalProperties()
        common_props.Color = self.text_color
        # Text props
        text_prop = self.text_prop
        text_prop.HasBackgroundColor = True
        text_prop.BackgroundColor = self.text_background_color

        text_prop.HasTextFrame = True
        text_prop.TextFrameColor = self.text_background_color
        text_prop.FirstColor = self.text_background_color
        text_prop.SecondColor = self.text_background_color
        text_prop.TextFrameStroke = 1

        text_angle = angle
        if self.horizontally_lock:
            text_angle = AllplanGeo.Angle(0.)
        text_prop.TextAngle = text_angle
        text_prop.Alignment = text_alignment
        text_prop.Font = self.text_font
        text_prop.Height = self.text_height
        text_prop.Width = self.text_height

        if self.dimension_mode == 0:
            text = self.get_decimal_length_text(length)
        elif self.dimension_mode == 1:
            text = self.get_fraction_length_text(length, True)
        else:
            text = self.get_fraction_length_text(length, False)

        return AllplanBasisElements.TextElement(common_props, text_prop, text, AllplanGeo.Point2D(coords[0], coords[1]))

    def get_decimal_length_text(self, length):
        feet_length = length * 0.00328084
        rounded_feet_length = round(feet_length, self.maximum_decimal_numbers)
        # round until minimum decimal numbers
        j = 0
        for i in range(self.maximum_decimal_numbers - 1):
            new_float = round(feet_length, self.maximum_decimal_numbers - (i+1))
            if rounded_feet_length == new_float:
                rounded_feet_length = new_float
                j = i
            else:
                break
        text = str(abs(rounded_feet_length))

        # Add zeros
        decimal_part = text[(text.index(".")+1):]
        zeros_number = self.minimum_decimal_numbers - len(decimal_part)

        if(zeros_number > 0):
            for i in range(zeros_number):
                text += '0'
        
        if (self.minimum_decimal_numbers == 0 and decimal_part == "0") or self.maximum_decimal_numbers == 0:
            text = text[:(text.index("."))]

        return text + "'"

    def get_fraction_length_text(self, length, has_feet):
        text = ""
        inches_length = length * 0.03937007874
        whole_inch, leftover, denominator = self.tofrac(inches_length, self.fraction_denominator)
        if has_feet and whole_inch > 11:
            feet, whole_inch = divmod(whole_inch, 12)
            text += str(feet) + "'-"
        text += str(whole_inch)
        if leftover:
            text += " " + str(leftover) + "/" + str(denominator)
        text += "\""
        return text

    def tofrac(self, x, largest_denominator=32):
        """Return triple (i, j, k) where x ~= i + j/k.

        x >= 0 is required.
        i, j and k are integers >= 0, and k is > 0.
        j and k have no factors in common, unless j is 0.

        Optional argument largest_denominator (default 32) should be a
        power of 2, and is the largest value k can have.
        """

        if not x >= 0:
            raise ValueError("x must be >= 0")
        scaled = int(round(x * largest_denominator))
        whole, leftover = divmod(scaled, largest_denominator)
        if leftover:
            while leftover % 2 == 0:
                leftover >>= 1
                largest_denominator >>= 1
        return whole, leftover, largest_denominator

    def draw_preview(self, input_pnt):
        """
        Draw the preview

        Args:
            input_pnt:  Input point
        """
        if self.current_point not in self.dim_points:
            self.dim_points.append(self.current_point)
        dim_points = AllplanGeo.Point3DList()
        dim_points.extend(self.dim_points)
        # check if point is already added
        if input_pnt not in dim_points and input_pnt:
            dim_points.append(input_pnt)

        self.draw_elements(dim_points, input_pnt)

    def draw_elements(self, dim_points, input_pnt=None):
        placement_vector = self.placement_point - self.first_point
        placement_vector_x, placement_vector_y, _ = placement_vector.Values()

        direction_vector = self.get_direction_vector(input_pnt)
        self.build_ele_list[0].DirectionVector.value = direction_vector

        placement_vector = AllplanGeo.Vector2D(placement_vector_x, placement_vector_y)
        dim_line_x = AllplanBasisElements.DimensionLineElement(dim_points, placement_vector,
                                                               direction_vector, self.dim_prop)

        self.dim_prop.LeadingCharacter = ""
        self.dim_prop.TailingCharacters = ""

        seen = set()
        dim_2d_points_for_text = [AllplanGeo.Point2D(x) for x in dim_points if not ((x.X, x.Y) in seen or seen.add((x.X, x.Y)))]
        try:
            self.text_ele_list = self.create_dim_text(dim_2d_points_for_text, AllplanGeo.Point2D(self.placement_point), direction_vector)
        except Exception:
            pass
        
        self.model_ele_list = [dim_line_x]
        self.model_ele_list.extend(self.text_ele_list)
        AllplanBaseElements.DrawElementPreview(self.coord_input.GetInputViewDocument(),
                                               AllplanGeo.Matrix3D(),
                                               self.model_ele_list, False, None)

    def get_direction_vector(self, input_pnt = None):
        direction_vector = AllplanGeo.Vector2D()
        if self.placement_mode == 0:
            # horizontal mode
            direction_vector = AllplanGeo.Vector2D(1, 0)
        elif self.placement_mode == 1:
            # vertical mode
            direction_vector = AllplanGeo.Vector2D(0, 1)
        elif self.placement_mode == 2:
            # aligned mode
            aligned_placement_vector = self.end_point_vector - self.start_point_vector
            aligned_placement_vector_x, aligned_placement_vector_y, _ = aligned_placement_vector.Values()
            direction_vector = AllplanGeo.Vector2D(aligned_placement_vector_x, aligned_placement_vector_y)
            if direction_vector.IsZero():
                direction_vector = self.build_ele_list[0].DirectionVector.value
        elif self.placement_mode == 3:
            # direct mode
            if self.second_point:
                second_point = self.second_point
            else:
                second_point = input_pnt

            if second_point and self.first_point:
                if self.placement_point_input:
                    dim_points = AllplanGeo.Point3DList()
                    dim_points.append(self.first_point)
                    dim_points.append(second_point)

                direction_vector = AllplanGeo.Vector2D(AllplanGeo.Point2D(self.first_point),
                                                   AllplanGeo.Point2D(second_point))
            else:
                direction_vector = self.build_ele_list[0].DirectionVector.value

        return direction_vector

    def create(self):
        """
        Create dim lines and texts
        """
        dim_props = AllplanBasisElements.DimensionProperties(self.dim_prop)
        dim_props.TextHeightDimensionNumber = 0.002

        if self.build_ele_list[0].DimensionPoints.value.Count() < 2:
            return
        dim_points = AllplanGeo.Point3DList()
        dim_2d_points = self.build_ele_list[0].DimensionPoints.value.Points
        for pnt in dim_2d_points:
            dim_points.append(AllplanGeo.Point3D(pnt))
        direction_vector = self.build_ele_list[0].DirectionVector.value
        placement_vector = AllplanGeo.Vector2D(dim_2d_points[0], self.build_ele_list[0].PlacementPoint.value)

        dim_line_x = AllplanBasisElements.DimensionLineElement(dim_points, placement_vector,
                                                               direction_vector, dim_props)

        dim_props.LeadingCharacter = ""
        dim_props.TailingCharacters = ""

        self.text_ele_list = self.create_dim_text(dim_2d_points, self.build_ele_list[0].PlacementPoint.value, direction_vector)

        self.model_ele_list = [dim_line_x]
        self.model_ele_list.extend(self.text_ele_list)
        AllplanBaseElements.DrawElementPreview(self.coord_input.GetInputViewDocument(),
                                               AllplanGeo.Matrix3D(),
                                               self.model_ele_list, False, None)

    def sort_dim_points(self, dim_points, placement_point, direction_vector):
        """
        Sort 2D dimension points based on direction vector
        """
        dir_vec = direction_vector
        dir_vec.Normalize()

        dim_pnt_tuple_list = []
        for pnt in dim_points:
            pnt_on_line = self.get_point_on_infinite_line(placement_point, dir_vec, pnt)
            dim_pnt_tuple_list.append((pnt_on_line, pnt))

        if dir_vec.X == 0: # sort by Y-axis
            sorted_tuple_list = sorted(dim_pnt_tuple_list, key=lambda tuple: tuple[0].Y)

        else: # sort by X-axis
            sorted_tuple_list = sorted(dim_pnt_tuple_list, key=lambda tuple: tuple[0].X)

        return [pnt_tuple[1] for pnt_tuple in sorted_tuple_list]

    def create_dim_text(self, dim_points, placement_point, direction_vector):
        """
        Create dim texts
        """
        dim_texts = []
        dim_points = self.sort_dim_points(dim_points, placement_point, direction_vector)
        for i in range(len(dim_points) - 1):
            # Get points on infinite line defined by origin and direction vector
            pnt1 = self.get_point_on_infinite_line(placement_point, direction_vector, dim_points[i])
            pnt2 = self.get_point_on_infinite_line(placement_point, direction_vector, dim_points[i + 1])

            # Calculate length
            line_length = pnt1.GetDistance(pnt2)

            text_coord, text_angle, text_alignment = self.get_text_by_text_location(self.dim_prop_text_location_default, pnt1, pnt2)

            text_label = self.create_text_label(line_length, (text_coord.X, text_coord.Y), text_angle, text_alignment)
            dim_texts.append(text_label)
        return dim_texts

    def get_point_on_infinite_line(self, origin, direction, point):
        """
            Get Point2D by making perpendicular from some point
            to infinite line defined by origin and direction.
        """
        dir_vec = AllplanGeo.Vector2D(direction)

        dir_vec.Normalize()
        lhs = AllplanGeo.Vector2D(point - origin)

        dotP = AllplanGeo.Vector2D.DotProduct(lhs, dir_vec)
        return origin + dir_vec * dotP

    def get_text_by_text_location(self, location, pnt1, pnt2):
        """
            Get text coordinates, text angle and text alignment
            based on dimension property TextLocation
        """
        line_length = pnt1.GetDistance(pnt2)
        move_vec = AllplanGeo.Vector2D(pnt1, pnt2)
        move_vec.Normalize(line_length / 2.)
        text_coord = pnt1 + move_vec
        text_angle = move_vec.GetAngle()
        text_alignment = AllplanBasisElements.TextAlignment.eMiddleMiddle

        dir_vec = move_vec
        dir_vec.Normalize()

        offset = self.text_offset
        diagonal_offset = math.sqrt(offset*offset + offset*offset)

        if location == AllplanBasisElements.TextLocation.eBASIS_DIM_BOTTOM_CENTER:
            if self.horizontally_lock:
                text_alignment = AllplanBasisElements.TextAlignment.eMiddleTop
                if text_angle.GetDeg() == 90 or text_angle.GetDeg() == 270:
                    text_alignment = AllplanBasisElements.TextAlignment.eLeftMiddle
                if text_angle.GetDeg() > 0 and text_angle.GetDeg() < 90:
                    text_alignment = AllplanBasisElements.TextAlignment.eLeftTop
                if text_angle.GetDeg() > 270 and text_angle.GetDeg() < 360:
                    text_alignment = AllplanBasisElements.TextAlignment.eRightTop
            else:
                text_alignment = AllplanBasisElements.TextAlignment.eMiddleTop
            move_vec = self.rotate_vector2d(dir_vec, -math.pi/2)
            move_vec.Normalize(self.text_prop.Height * offset)
            text_coord = text_coord + move_vec
        if location == AllplanBasisElements.TextLocation.eBASIS_DIM_BOTTOM_LEFT:
            if self.horizontally_lock:
                text_alignment = AllplanBasisElements.TextAlignment.eLeftTop
                if text_angle.GetDeg() == 90 or text_angle.GetDeg() == 270:
                    text_alignment = AllplanBasisElements.TextAlignment.eLeftBottom
                if text_angle.GetDeg() > 0 and text_angle.GetDeg() < 90:
                    text_alignment = AllplanBasisElements.TextAlignment.eLeftTop
                if text_angle.GetDeg() > 270 and text_angle.GetDeg() < 360:
                    text_alignment = AllplanBasisElements.TextAlignment.eRightTop
            else:
                text_alignment = AllplanBasisElements.TextAlignment.eLeftTop
            text_coord = pnt1
            move_vec = self.rotate_vector2d(dir_vec, -math.pi/4)
            move_vec.Normalize(self.text_prop.Height * diagonal_offset)
            text_coord = text_coord + move_vec
        if location == AllplanBasisElements.TextLocation.eBASIS_DIM_BOTTOM_RIGHT:
            if self.horizontally_lock:
                text_alignment = AllplanBasisElements.TextAlignment.eRightTop
                if text_angle.GetDeg() == 90 or text_angle.GetDeg() == 270:
                    text_alignment = AllplanBasisElements.TextAlignment.eLeftTop
                if text_angle.GetDeg() > 0 and text_angle.GetDeg() < 90:
                    text_alignment = AllplanBasisElements.TextAlignment.eLeftTop
                if text_angle.GetDeg() > 270 and text_angle.GetDeg() < 360:
                    text_alignment = AllplanBasisElements.TextAlignment.eRightTop
            else:
                text_alignment = AllplanBasisElements.TextAlignment.eRightTop
            text_coord = pnt2
            move_vec = self.rotate_vector2d(dir_vec, -math.pi*3/4)
            move_vec.Normalize(self.text_prop.Height * diagonal_offset)
            text_coord = text_coord + move_vec
        if location == AllplanBasisElements.TextLocation.eBASIS_DIM_CENTER:
            text_alignment = AllplanBasisElements.TextAlignment.eMiddleMiddle
        if location == AllplanBasisElements.TextLocation.eBASIS_DIM_CENTER_LEFT:
            text_alignment = AllplanBasisElements.TextAlignment.eLeftMiddle
            text_coord = pnt1
            move_vec = dir_vec
            move_vec.Normalize(self.text_prop.Height * offset)
            text_coord = text_coord + move_vec
        if location == AllplanBasisElements.TextLocation.eBASIS_DIM_CENTER_RIGHT:
            text_alignment = AllplanBasisElements.TextAlignment.eRightMiddle
            text_coord = pnt2
            move_vec = self.rotate_vector2d(dir_vec, math.pi)
            move_vec.Normalize(self.text_prop.Height * offset)
            text_coord = text_coord + move_vec
        if location == AllplanBasisElements.TextLocation.eBASIS_DIM_TOP_CENTER:
            if self.horizontally_lock:
                text_alignment = AllplanBasisElements.TextAlignment.eMiddleBottom
                if text_angle.GetDeg() == 90 or text_angle.GetDeg() == 270:
                    text_alignment = AllplanBasisElements.TextAlignment.eRightMiddle
                if text_angle.GetDeg() > 0 and text_angle.GetDeg() < 90:
                    text_alignment = AllplanBasisElements.TextAlignment.eRightBottom
                if text_angle.GetDeg() > 270 and text_angle.GetDeg() < 360:
                    text_alignment = AllplanBasisElements.TextAlignment.eLeftBottom
            else:
                text_alignment = AllplanBasisElements.TextAlignment.eMiddleBottom
            move_vec = self.rotate_vector2d(dir_vec, math.pi/2)
            move_vec.Normalize(self.text_prop.Height * offset)
            text_coord = text_coord + move_vec
        if location == AllplanBasisElements.TextLocation.eBASIS_DIM_TOP_LEFT:
            if self.horizontally_lock:
                text_alignment = AllplanBasisElements.TextAlignment.eLeftBottom
                if text_angle.GetDeg() == 90 or text_angle.GetDeg() == 270:
                    text_alignment = AllplanBasisElements.TextAlignment.eRightBottom
                if text_angle.GetDeg() > 0 and text_angle.GetDeg() < 90:
                    text_alignment = AllplanBasisElements.TextAlignment.eRightBottom
                if text_angle.GetDeg() > 270 and text_angle.GetDeg() < 360:
                    text_alignment = AllplanBasisElements.TextAlignment.eLeftBottom
            else:
                text_alignment = AllplanBasisElements.TextAlignment.eLeftBottom
            text_coord = pnt1
            move_vec = self.rotate_vector2d(dir_vec, math.pi/4)
            move_vec.Normalize(self.text_prop.Height * diagonal_offset)
            text_coord = text_coord + move_vec
        if location == AllplanBasisElements.TextLocation.eBASIS_DIM_TOP_RIGHT:
            if self.horizontally_lock:
                text_alignment = AllplanBasisElements.TextAlignment.eRightBottom
                if text_angle.GetDeg() == 90 or text_angle.GetDeg() == 270:
                    text_alignment = AllplanBasisElements.TextAlignment.eRightTop
                if text_angle.GetDeg() > 0 and text_angle.GetDeg() < 90:
                    text_alignment = AllplanBasisElements.TextAlignment.eRightBottom
                if text_angle.GetDeg() > 270 and text_angle.GetDeg() < 360:
                    text_alignment = AllplanBasisElements.TextAlignment.eLeftBottom
            else:
                text_alignment = AllplanBasisElements.TextAlignment.eRightBottom
            text_coord = pnt2
            move_vec = self.rotate_vector2d(dir_vec, math.pi*3/4)
            move_vec.Normalize(self.text_prop.Height * diagonal_offset)
            text_coord = text_coord + move_vec

        return text_coord, text_angle, text_alignment

    def rotate_vector2d(self, vector, rad_angle):
        x = vector.X
        y = vector.Y
        cs = math.cos(rad_angle)
        sn = math.sin(rad_angle)

        px = x * cs - y * sn
        py = x * sn + y * cs

        return AllplanGeo.Vector2D(px, py)

    def set_common_properties(self, build_ele):
        """
        import all parameters from the pallete

        Args:
            build_ele:  the building element.
        """
        # User menu inputs
        self.placement_mode = build_ele.RadioGroupPlacementMode.value
        self.dimension_mode = build_ele.RadioGroupDimensionMode.value
        self.minimum_decimal_numbers = build_ele.MinimumDecimalNumbers.value
        self.maximum_decimal_numbers = build_ele.MaximumDecimalNumbers.value
        self.fraction_denominator = build_ele.FractionDenominator.value
        self.horizontally_lock = build_ele.HorizontallyLockCheckBox.value

        # Text inputs
        self.text_font = build_ele.TextFontId.value
        self.text_height = build_ele.TextHeight.value
        self.text_offset = build_ele.TextOffset.value
        self.text_color = build_ele.TextColor.value
        self.text_background_color = build_ele.BackgroundColor.value

    def save_defaults_to_file(self, Filename = os.path.dirname(os.path.abspath(__file__)) + "\\" +"DimensionLinesDefault.txt"):
        file = open(Filename, "w")
        file.write(str(self.build_ele_list[0].RadioGroupDimensionMode.value) + "\n")
        file.write(str(self.build_ele_list[0].MinimumDecimalNumbers.value) + "\n")
        file.write(str(self.build_ele_list[0].MaximumDecimalNumbers.value) + "\n")
        file.write(str(self.build_ele_list[0].HorizontallyLockCheckBox.value) + "\n")
        file.write(str(self.build_ele_list[0].TextFontId.value) + "\n")
        file.write(str(self.build_ele_list[0].TextHeight.value) + "\n")
        file.write(str(self.build_ele_list[0].TextOffset.value) + "\n")
        file.write(str(self.build_ele_list[0].TextColor.value) + "\n")
        file.write(str(self.build_ele_list[0].BackgroundColor.value) + "\n")
        file.write(str(self.build_ele_list[0].FractionDenominator.value) + "\n")
        file.close()

    def load_defaults_from_file(self, Filename = os.path.dirname(os.path.abspath(__file__)) + "\\" +"DimensionLinesDefault.txt"):
        if os.path.exists(Filename):
            f = open(Filename, "r")
            f_content = f.readlines()
            f.close()
            try:
                self.build_ele_list[0].RadioGroupDimensionMode.value = int(f_content[0].rstrip())
                self.build_ele_list[0].MinimumDecimalNumbers.value = int(f_content[1].rstrip())
                self.build_ele_list[0].MaximumDecimalNumbers.value = int(f_content[2].rstrip())
                self.build_ele_list[0].HorizontallyLockCheckBox.value = int(f_content[3].rstrip())
                self.build_ele_list[0].TextFontId.value = int(f_content[4].rstrip())
                self.build_ele_list[0].TextHeight.value = float(f_content[5].rstrip())
                self.build_ele_list[0].TextOffset.value = float(f_content[6].rstrip())
                self.build_ele_list[0].TextColor.value = int(f_content[7].rstrip())
                self.build_ele_list[0].BackgroundColor.value = int(f_content[8].rstrip())
                self.build_ele_list[0].FractionDenominator.value = int(f_content[9].rstrip())
            except Exception:
                print("Error while loading default settings")
                return

    def clean_before_new_line(self):
        # clean current line points
        AllplanBaseElements.ClearElementPreview()
        self.drawing_mode = False
        self.build_ele_list[0].IsDrawing.value = False
        self.model_ele_list = []
        self.placement_point_input = True
        self.placement_point = AllplanGeo.Point3D()
        self.first_point_input = False
        self.first_point = AllplanGeo.Point3D()
        self.second_point_input = False
        self.second_point = None

    def draw_vector_preview(self, input_pnt):
        """
        Draw the preview

        Args:
            input_pnt:  Input point
        """
        com_prop = AllplanBaseElements.CommonProperties()
        # green color
        com_prop.Color = 4

        line = AllplanGeo.Line2D(AllplanGeo.Point2D(self.start_point_vector), AllplanGeo.Point2D(input_pnt))

        self.model_ele_list = [AllplanBasisElements.ModelElement2D(com_prop, line)]

        AllplanBaseElements.DrawElementPreview(self.coord_input.GetInputViewDocument(),
                                               AllplanGeo.Matrix3D(),
                                               self.model_ele_list, False, None)

    def define_input_point_kind(self, input_pnt):
        if self.deletion_mode:
            self.point_to_delete = input_pnt
            if self.model_ele_list:
                AllplanBaseElements.DrawElementPreview(self.coord_input.GetInputViewDocument(),
                                                       AllplanGeo.Matrix3D(),
                                                       self.model_ele_list, False, None)
        elif self.add_mode:
            self.point_to_add = input_pnt
            if self.model_ele_list:
                AllplanBaseElements.DrawElementPreview(self.coord_input.GetInputViewDocument(),
                                                       AllplanGeo.Matrix3D(),
                                                       self.model_ele_list, False, None)
        # ----------------- Set the placement point
        elif self.placement_point_input and not self.placement_mode == 3:
            self.placement_point = input_pnt
        # ----------------- Set vector points (for aligned mode)
        elif self.start_point_vector_input:
            self.start_point_vector = input_pnt

        elif self.end_point_vector_input:
            # draw vector preview
            self.draw_vector_preview(input_pnt)
            self.end_point_vector = input_pnt
        # ----------------- Set first point of DL
        elif self.first_point_input:
            self.first_point = input_pnt
            self.current_point = input_pnt
        # ----------------- Draw next point of DL
        else:
            if self.placement_point_input and self.placement_mode == 3:
                self.placement_point = input_pnt
            self.draw_preview(input_pnt)

    def get_all_points_on_infinite_line(self, placement_point, direction_vector, dim_points):
        # find reflection of every chosen point on dimension line

        points_arr = AllplanGeo.Point3DList()
        for point in dim_points:
            reflected_point = self.get_point_on_infinite_line(placement_point, direction_vector, AllplanGeo.Point2D(point))
            points_arr.append(AllplanGeo.Point3D(reflected_point))

        return points_arr

    def enable_delete_mode(self):
        self.coord_input.InitNextPointInput(AllplanIFW.InputStringConvert("Select point to delete"))
        self.deletion_mode = True
        self.placement_point_input = False

    def enable_add_mode(self):
        self.coord_input.InitNextPointInput(AllplanIFW.InputStringConvert("Select point to add"))
        self.add_mode = True
        self.placement_point_input = False

    def delete_point(self, input_pnt):
        INPUT_RADIUS = 50

        if not len(self.dim_points) and self.build_ele_list[0].DimensionPoints.value.Count():
            for point in self.build_ele_list[0].DimensionPoints.value.Points:
                self.dim_points.append(AllplanGeo.Point3D(point))

        # self.dim_points are points on the object
        # dim_line_points are points on dimension line itself
        placement_point = self.build_ele_list[0].PlacementPoint.value
        dim_line_points = self.get_all_points_on_infinite_line(AllplanGeo.Point2D(placement_point),
                                                               self.get_direction_vector(),
                                                               self.dim_points)

        res = any(point.GetDistance(input_pnt) < INPUT_RADIUS for point in dim_line_points)

        if res and len(dim_line_points) > 2:
            reduced_dim_points = AllplanGeo.Point3DList()
            # we can`t delete element from Point3DList by index or directly
            # so create additional list without deleted point
            for i, item in enumerate(dim_line_points):
                if item.GetDistance(input_pnt) > INPUT_RADIUS:
                    reduced_dim_points.append(self.dim_points[i])

            self.dim_points = reduced_dim_points
            self.build_ele_list[0].DimensionPoints.value.Clear()
            for point in reduced_dim_points:
                self.build_ele_list[0].DimensionPoints.value += AllplanGeo.Point2D(point)

            self.draw_elements(reduced_dim_points)
            self.create()

    def add_point(self, input_pnt):
        self.dim_points.append(input_pnt)
        self.build_ele_list[0].DimensionPoints.value += AllplanGeo.Point2D(input_pnt)

        self.draw_elements(self.dim_points)
        self.create()

