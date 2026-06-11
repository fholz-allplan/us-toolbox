import re
import math
import webbrowser
from ..part_version import *

import NemAll_Python_AllplanSettings as AllplanSettings
import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_Utility as AllplanUtil
import NemAll_Python_Reinforcement as AllplanReinf

import StdReinfShapeBuilder.ProfileReinfShapeBuilder as ProfileShapeBuilder
import StdReinfShapeBuilder.GeneralReinfShapeBuilder as GeneralShapeBuilder
import StdReinfShapeBuilder.LinearBarPlacementBuilder as LinearBarBuilder

from StdReinfShapeBuilder.ReinforcementShapeProperties import ReinforcementShapeProperties

from PythonPart import View2D3D, PythonPart, PythonPartGroup

from ..Manhole.ManholeFunc import *
from ..Manhole.ManholePart import *
from ..Manhole.Holes import *
from ..Manhole.ManholeEnums import ePartConnectionType
from ..Manhole.FlatTable import *

MM_INCH = 25.4

# Mandatory func
def check_allplan_version(build_ele, version):
    """
    Check the current Allplan version

    Args:
        build_ele: the building element.
        version:   the current Allplan version

    Returns:
        True/False if version is supported by this script
    """

    # Delete unused arguments
    del build_ele
    del version

    # Support all versions
    return True
    
def on_control_event(build_ele, event_id):
    APP_name = 'Manhole'
    
    if event_id == 1000:
        print("event fired: ", event_id)
        webbrowser.open(manhole_youtube)
        return True
    elif event_id == 2000:
        print("event fired: ", event_id)
        webbrowser.open(
            'mailto:' + email_address + '?subject=' + email_subject + APP_name + ' ' + manhole_version + '&body=' + email_body)
        return True

    else:
        print("unknown event id ", event_id)

    return False


def modify_element_property(build_ele, name, value):
    """
    Modify property of element

    Args:
        build_ele:  the building element.
        name:       the name of the property.
        value:      new value for property.

    Returns:
        True/False if palette refresh is necessary
    """
    print('\nParameter has been changed:\n\t' + f'name: {name} = {value}')
    # disable pylint warning for unused arguments

    if name == 'UpDiam':
        print(build_ele.ConeType)
        if value >= build_ele.LowDiam.value:
            build_ele.UpDiam.value = build_ele.LowDiam.value
            build_ele.ConeType.value = 'Concentric'
            return True

    elif name == 'LowDiam':
        if value <= build_ele.UpDiam.value:
            build_ele.UpDiam.value = value
            build_ele.ConeType.value = 'Concentric'
            return True

    elif name == 'TotalHeight':
        build_ele.TotalHeight.value = value
        return True

    elif name == 'MeshGroup':
        build_ele.TotalHeight.value = value
        return True

    return False


def create_element(build_ele, doc):
    """
    Creation of element

    Args:
        build_ele: the building element.
        doc:       input document

    Returns:
            tuple  with created elements, handles and (optional) reinforcement.
    """

    print('Create_element function starts')

    manhole = Manhole(build_ele, doc)
    manhole.create()
    # manhole.create_as_pp_group()
    return manhole.model_ele_list, [], manhole.reinf_ele_list  # [Elements], [Handles], [Reinforcement]


class Manhole:

    table_ver_align = {'Bottom': eVerAlign.Bottom,
                       'Middle': eVerAlign.Middle,
                       'Top': eVerAlign.Top}
    table_hor_align = {'Left': eHorAlign.Left,
                       'Middle': eHorAlign.Middle,
                       'Right': eHorAlign.Right}

    def __init__(self, build_ele, doc):
        """
        Constructor
        :param build_ele:   object BuildingElement
        :param doc:         object NemAll_Python_IFW_ElementAdapter.DocumentAdapter
        """
        self.doc = doc
        self.model_ele_list = []
        self.reinf_ele_list = []
        self.parts = []
        self.build_ele = build_ele
        self.cur_fm_num = get_current_model_file_num()
        self.create_as = build_ele.RadioGroupCreateAs.value
        self.bCreate_views = build_ele.CreateViews.value
        self.lower_diameter = build_ele.LowDiam.value
        self.upper_diameter = build_ele.UpDiam.value
        self.wall_thickness = build_ele.WallThickness.value
        self.height_split = build_ele.HeightSplit.value
        self.slab_height = build_ele.SlabHeight.value
        self.slab_extension = build_ele.SlabExtension.value
        self.cone_type = build_ele.ConeType.value
        self.cone_lip_thickness = build_ele.LipThickness.value
        self.ring_height = build_ele.RingHeight.value
        self.ring_count = build_ele.RingCount.value

        # Joint
        self.joint_type = self.__get_joint_type(build_ele.JointType.value)
        self.joint_length = build_ele.JointLength.value
        self.joint_depth = build_ele.JointDepth.value
        self.joint_slope = build_ele.JointSlope.value

        # Views
        self.view_ele_list = []
        self.view_base_pnt = AllplanGeo.Point2D(build_ele.ViewBasePnt.value)
        self.view_offset_vec = AllplanGeo.Vector2D(build_ele.ViewOffsetVec.value)

        # Get parts height from text string
        self.foundation_input, self.riser_input, self.cone_input = self.parse_height()

        self.total_height = build_ele.TotalHeight.value

        self.holes_cover = self.build_ele.HoleCover.value
        self.holes_list = []
        if build_ele.HolesCnt.value > 0:
            #  Generation of Hole derived objects
            for d, bot, angle in build_ele.HolesData.value:
                self.holes_list.append(self.define_round_hole(d, bot, angle, False))
            for width, height, bot, angle in build_ele.RHolesData.value:
                self.holes_list.append(self.define_rect_hole(width, height, bot, angle, False))

        # Holes table
        self.bCreate_hole_table = self.build_ele.CreateHolesTable.value
        self.table = self.init_hole_table()
        self.cell_padding = list(self.build_ele.Padding.value[0])
        self.table_vertical_al = self.build_ele.VerticalAlignment.value
        self.table_horizontal_al = self.build_ele.HorizontalAlignment.value

        # style_props
        self.com_prop = AllplanBaseElements.CommonProperties()
        if build_ele.UseGlobalProperties.value == 1:
            self.com_prop.GetGlobalProperties()
        else:
            self.com_prop.Color = build_ele.Color.value
            self.com_prop.ColorByLayer = build_ele.ColorByLayer.value
            self.com_prop.Pen = build_ele.Pen.value
            self.com_prop.PenByLayer = build_ele.PenByLayer.value
            self.com_prop.Stroke = build_ele.Stroke.value
            self.com_prop.StrokeByLayer = build_ele.StrokeByLayer.value
            self.com_prop.Layer = build_ele.Layer.value
            self.com_prop.use_global_props = build_ele.UseGlobalProperties.value
            self.com_prop.use_help_construction = build_ele.UseHelpConstruction.value

        self.with_reinf = self.build_ele.CreateReinf.value
        self.reinf_mode = self.build_ele.ReinforcementMode.value
        self.basic_reinf_shape = None  # <-- field stores basic reinf ring for using in subparts        
        
        self.convert_to_solid =  build_ele.ConvertToSolid.value
        self.approximation =  build_ele.Approximation.value

    def define_round_hole(self, d, bot, angle, input_as_str=True):
        if input_as_str:
            hole = RoundHole(len_convert(d), len_convert(bot), angle)
            bot_str = bot
            d_str = d
        else:
            hole = RoundHole(d, bot, angle)
            bot_str = dec_to_frac_inch(bot/MM_INCH)
            d_str = dec_to_frac_inch(d/MM_INCH)
        hole_dict = hole.description_dict()
        hole_dict['type'] = 'Round'
        hole_dict['size'] = d_str
        hole_dict['bottom_level'] = bot_str
        hole_dict['angle'] = str(round(angle, 3))
        hole.set_description_dict(hole_dict)
        return hole

    def define_rect_hole(self, width, height, bot, angle, input_as_str=True):
        if input_as_str:
            hole = RectangularHole(len_convert(width), len_convert(height), len_convert(bot), angle)
            width_str = width
            height_str = height
            bot_str = bot
        else:
            hole = RectangularHole(width, height, bot, angle)
            width_str = dec_to_frac_inch(width/MM_INCH)
            height_str = dec_to_frac_inch(height/MM_INCH)
            bot_str = dec_to_frac_inch(bot/MM_INCH)

        hole_dict = hole.description_dict()
        hole_dict['type'] = 'Rectangular'
        hole_dict['size'] = width_str + '/' + height_str
        hole_dict['bottom_level'] = bot_str
        hole_dict['angle'] = str(round(angle, 3))
        hole.set_description_dict(hole_dict)
        return hole

    @timing_decorator
    def create(self):
        """
        Main creation method.

        """
        self.parts = self.create_parts()
        for part in self.parts:
            part.create()
            self.model_ele_list.extend(part.model_ele_list)
            if self.with_reinf:
                self.reinf_ele_list.extend(part.reinf_ele_list)

            if self.create_view():
                top_coord = part.create_view(self.view_base_pnt)
                self.view_ele_list.extend(part.views)
                self.view_base_pnt = AllplanGeo.Point2D(self.view_base_pnt.X, top_coord) + self.view_offset_vec
                if getattr(part, 'slab_ext_len', None):
                    self.view_base_pnt = self.view_base_pnt + AllplanGeo.Vector2D(part.slab_ext_len, 0)

        if self.bCreate_hole_table:
            self.draw_hole_table()

        if self.create_as == 1:
            self.create_pp()
        else:
            self.model_ele_list += self.reinf_ele_list
            self.model_ele_list += self.view_ele_list

    def create_as_pp_group(self):
        """
        Creation manhole as group of pythonparts
        :return:
        """
        self.parts = self.create_parts()

        parts_pp_list = []
        for part in self.parts:
            part.create()

            part_pp = part.create_pp(return_pp=True)

            print(part_pp)
            print(self.build_ele.get_hash())

            parts_pp_list.append(part_pp)

        pythonpartgroup = PythonPartGroup("Manhole", self.build_ele.get_params_list(),
                                          self.build_ele.get_hash(),
                                          self.build_ele.pyp_file_name,
                                          parts_pp_list)

        self.model_ele_list = pythonpartgroup.create()

    def __repr__(self):
        """
        General object info
        """
        description = '<%s>\n'\
            '   lower_diameter          = %s\n'\
            '   upper_diameter          = %s\n'\
            '   wall_thickness          = %s\n'\
            '   height_split            = %s\n'\
            '   total_height            = %s\n'\
            '   slab_height             = %s\n'\
            '   slab_extension          = %s\n' \
            '   cone_type               = %s\n' \
            '   ring_height             = %s\n' \
            '   holes_list              = %s\n' \
            % (self.__class__.__name__,
               self.lower_diameter,
               self.upper_diameter,
               self.wall_thickness,
               self.height_split,
               self.total_height,
               self.slab_height,
               self.slab_extension,
               self.cone_type,
               self.ring_height,
               self.holes_list)

        return description

    def create_parts(self):
        """
        Generation of ManholeParts
        :return: list - List of ManholePart derived objects
        """
        parts = []
        cur_pnt = AllplanGeo.Point3D()

        if self.foundation_input:
            parts.append(ManholeFoundation(self.doc, self, cur_pnt, self.foundation_input[1], self.with_reinf))
            cur_pnt = cur_pnt + AllplanGeo.Vector3D(0, 0, self.foundation_input[1])

        if self.riser_input:
            for riser_type in reversed(self.riser_input):
                for part_num in range(riser_type[0]):
                    parts.append(ManholeRiser(self.doc, self, cur_pnt, riser_type[1], self.with_reinf))
                    cur_pnt = cur_pnt + AllplanGeo.Vector3D(0, 0, riser_type[1])
        
        if self.cone_input:
            parts.append(ManholeCone(self.doc, self, cur_pnt, self.cone_input[1], self.with_reinf))
            cur_pnt = cur_pnt + AllplanGeo.Vector3D(0, 0, self.cone_input[1])

            if self.ring_count > 0:
                for i in range(self.ring_count):
                    parts.append(ManholeRing(self.doc, self, cur_pnt, self.ring_height, self.with_reinf))
                    cur_pnt = cur_pnt + AllplanGeo.Vector3D(0, 0, self.ring_height)

        # calc total height and palette update
        total_height_value = cur_pnt.Z + self.slab_height
        modify_element_property(self.build_ele, 'TotalHeight', total_height_value)

        return parts

    def create_pp(self):
        """
        PythonPart creation method

        """

        views = [View2D3D(self.model_ele_list)]

        pythonpart = PythonPart(str(self.__class__.__name__),
                                parameter_list=self.build_ele.get_params_list(),
                                hash_value=self.build_ele.get_hash(),
                                python_file=self.build_ele.pyp_file_name,
                                reinforcement=self.reinf_ele_list,
                                views=views)

        self.model_ele_list = pythonpart.create()
        self.model_ele_list.extend(self.view_ele_list)

    def create_view(self):
        """
        Check if view generation is needed
        :return: True if user set appropriate checkbox as True at GUI
        """
        if self.bCreate_views:
            return True

    def parse_height(self, is_imperial=AllplanSettings.ImperialUnitService.IsImperialUnit()):
        """
        Get height data from regular expression for height
        :return: tuple of tuples: ((count, len), [(count2, len2), ...] (count, len))
        """
        foundation_input = None
        riser_input = []
        cone_input = None

        len_list = parse_length_string(self.height_split, is_imperial)
        print(len_list)
        while len(len_list) > 1:

            if not cone_input:
                # get cone part height
                cone_input = check_unique_part_result(len_list.pop())
                continue

            # add risers height
            riser_input.append(len_list.pop())

        # add foundation part
        foundation_input = check_unique_part_result(len_list.pop())

        return foundation_input, riser_input, cone_input

    def __get_joint_type(self, type_str):
        """
        Helper method to get enum value of joint type by string value
        :param type_str:        str - input string from GUI
        :return:                ePartConnectionType - value from ePartConnectionType enum
        """

        type_dict = {'Interior': ePartConnectionType.INT,
                     'Exterior': ePartConnectionType.EXT,
                     'Symmetric': ePartConnectionType.SYM}
        return type_dict[type_str]

    def get_basic_reinf_ring_shape(self):
        """
        The service method returns the basic shape of the reinforcement ring for
        manhole part's cylinder shell
        :return:   NemAll_Python_Reinforcement.BendingShape - reinforcement ring shape
        """

        if not self.basic_reinf_shape:
            # get the profile
            r = 0.5 * self.lower_diameter + self.build_ele.Cover.value + self.build_ele.dVer.value + 0.5 * self.build_ele.dHor.value
            # define Arc path in XY plane
            arc = AllplanGeo.Arc3D(
                AllplanGeo.Point3D(),  # center
                r,  # minor
                r,  # major
                0,  # start angle
                2 * math.pi,  # delta angle
                True)  # counterclockwise

            overlap_len = self.build_ele.Overlap.value
            overlap_arc = get_overlap_arc(arc, overlap_len)
            profile = create_reinf_ring_profile(arc, 36, overlap_arc)
            
            # define shape properties
            shape_props = ReinforcementShapeProperties.rebar(self.build_ele.dHor.value,
                                                             get_bending_roller(self.build_ele.SteelGrade.value,
                                                                                self.build_ele.dHor.value),
                                                             self.build_ele.SteelGrade.value,
                                                             self.build_ele.ConcrGrade.value,
                                                             AllplanReinf.BendingShapeType.CircleStirrup)

            rotation_matrix = AllplanGeo.Matrix3D()

            # define shape
            shape = ProfileShapeBuilder.create_profile_stirrup(profile,
                                                               rotation_matrix,
                                                               shape_props,
                                                               0,
                                                               AllplanReinf.StirrupType.FullCircle)
            self.basic_reinf_shape = shape

        return self.basic_reinf_shape

    def get_overlap_arc(arc, overlap_len):
        """
        Function builds overlapping arc part from given arc and length
        :param arc:             NemAll_Python_Geometry.Arc3D - source arc
        :param overlap_len:     float - length of overlapping arc
        :return:
        """
        assert isinstance(arc, AllplanGeo.Arc3D)
        overlap_angle = overlap_len / arc.GetMajorRadius()
        return AllplanGeo.Arc3D(
            arc.GetCenter(),  # center
            arc.GetMajorRadius(),  # minor
            arc.GetMajorRadius(),  # major
            0,  # start angle
            overlap_angle,  # delta angle
            True)  # counterclockwise
            
    def get_basic_mesh_shape(self, mesh_type, mesh_bending_dir=AllplanReinf.MeshBendingDirection.LongitudinalBars):

        if not self.basic_reinf_shape:
            # get the profile
            r = 0.5 * self.lower_diameter + self.build_ele.Cover.value + self.build_ele.dVer.value + 0.5 * self.build_ele.dHor.value
            # define Arc path in XY plane
            arc = AllplanGeo.Arc3D(
                AllplanGeo.Point3D(),  # center
                r,  # minor
                r,  # major
                0,  # start angle
                2 * math.pi,  # delta angle
                True)  # counterclockwise

            overlap_len = self.build_ele.Overlap.value
            overlap_arc = get_overlap_arc(arc, overlap_len)
            profile = create_reinf_ring_profile(arc, 18)

            shape_props = ReinforcementShapeProperties.mesh(mesh_type, mesh_bending_dir,
                                                            5,  # <- This is up to user
                                                            -1,
                                                            AllplanReinf.BendingShapeType.Freeform)

            rotation_matrix = AllplanGeo.Matrix3D()

            # define shape
            shape = ProfileShapeBuilder.create_profile_stirrup(profile,
                                                               rotation_matrix,
                                                               shape_props,
                                                               0,
                                                               AllplanReinf.StirrupType.FullCircle)

            self.basic_reinf_shape = shape

        return self.basic_reinf_shape

    def draw_hole_table(self):
        """
        Add elements of the table to model elements list
        :return:
        """
        valid_holes = [hole for hole in self.holes_list if hole.is_valid()]
        if len(valid_holes):
            self.table.Rows = len(valid_holes)
        else:
            return

        for i in range(len(valid_holes)):
            desc_dict = valid_holes[i].description_dict()
            for j, key in zip(range(self.table.Cols), desc_dict):
                print("desc_dict", j, key,  desc_dict[key])
                self.table[i][j] = desc_dict[key]
                self.table[i][j].padding = Padding(*self.cell_padding)

        print(self.table_hor_align[self.table_horizontal_al])
        print(self.table_ver_align[self.table_vertical_al])
        self.table.HorizontalAlignment = self.table_hor_align[self.table_horizontal_al]
        self.table.VerticalAlignment = self.table_ver_align[self.table_vertical_al]

        self.model_ele_list.extend(self.table.draw_table())
        self.model_ele_list.append(self.draw_table_name())

    def draw_table_name(self):
        """
        Draw table name
        :return:    NemAll_Python_BasisElements.TextElement
        """
        text_prop = AllplanBasisElements.TextProperties()
        text_prop.Height = self.build_ele.TableNameFontHeight.value
        text_prop.Width = self.build_ele.TableNameFontHeight.value/1.2
        text_prop.Alignment = AllplanBasisElements.TextAlignment.eMiddleBottom
        text = self.build_ele.TableName.value

        x = self.table.base_pnt.X + 0.5*sum(self.table.cols_size_list)*self.table.Scale
        y = self.table.base_pnt.Y + 2*self.table.Scale

        return AllplanBasisElements.TextElement(self.com_prop,
                                                text_prop,
                                                text,
                                                AllplanGeo.Point2D(x, y))

    def init_hole_table(self):
        """
        Initialization of AllplanTable object
        :return:    AllplanTable - empty AllplanTable object
        """
        table = AllplanTable(1, 4)
        table.base_pnt = self.build_ele.TableBasePnt.value
        table.Scale = self.doc.GetScalingFactor()

        table.header_height = self.build_ele.TableHeaderHeight.value
        table.header_names = list(self.build_ele.ColumnNames.value[0])
        table.rows_size_list = [self.build_ele.RowHeight.value] * table.Rows
        table.cols_size_list = list(self.build_ele.ColumnSizes.value[0])

        table.header_text_prop.Height = self.build_ele.TableHeaderFontHeight.value
        table.header_text_prop.Width = self.build_ele.TableHeaderFontHeight.value / 1.2

        table.text_prop.Height = self.build_ele.TableRowFontHeight.value
        table.text_prop.Width = self.build_ele.TableRowFontHeight.value/1.2

        return table
