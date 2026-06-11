# Initial development – Allbau Software GmbH, http://www.allplan-tools.de

import types
import math

import NemAll_Python_Geometry as AllplanGeo
import GeometryValidate as GeometryValidate
from AllbauLibrary.StdReinfShapeBuilder.RotationAngles import RotationAngles
from .Column_Geo_Corbel_neu import corbel_geo
from .Column_Geo_Corbel_neu import ConcreteCover


class CorbelBuilder:
    def __init__(self, data, column_width, column_length, left_slope, right_slope, build_ele, build_ele_style):
        self.corbels        = []
        self.reinf_ele_list = []
        self.build_ele      = build_ele
        self.build_ele_style= build_ele_style
        self.data           = data
        self.column_width   = column_width
        self.column_length  = column_length
        self.left_slope     = left_slope
        self.right_slope    = right_slope

        self.left_bottom_connect    = data["left_bottom_connect"]
        self.right_bottom_connect   = data["right_bottom_connect"]
        self.right_top_connect      = data["right_top_connect"]
        self.left_top_connect       = data["left_top_connect"]

        if self.left_bottom_connect and data["left_build"] and data["bottom_build"]:
            self.data["left_left_clipping"] = -self.data["bottom_width"]
            self.data["bottom_right_clipping"] = -self.data["left_width"]
        if self.right_bottom_connect and data["right_build"] and data["bottom_build"]:
            self.data["bottom_left_clipping"] = -self.data["right_width"]
            self.data["right_right_clipping"] = -self.data["bottom_width"]
        if self.right_top_connect and data["right_build"] and data["top_build"]:
            self.data["right_left_clipping"] = -self.data["top_width"]
            self.data["top_right_clipping"] = -self.data["right_width"]
        if self.left_top_connect and data["left_build"] and data["top_build"]:
            self.data["top_left_clipping"] = -self.data["left_width"]
            self.data["left_right_clipping"] = -self.data["top_width"]
        
        stirrup_concrete_cover_front       = build_ele_style.StirrupConcreteCoverFront.value
        stirrup_concrete_cover_back        = build_ele_style.StirrupConcreteCoverBack.value
        stirrup_concrete_cover_left        = build_ele_style.StirrupConcreteCoverLeft.value
        stirrup_concrete_cover_right       = build_ele_style.StirrupConcreteCoverRight.value
        self.stirrup_concrete_cover        = ConcreteCover(stirrup_concrete_cover_left, stirrup_concrete_cover_right, stirrup_concrete_cover_front, stirrup_concrete_cover_back, 0, 0)

        
    def create_corbel(self):
        geo_right = geo_left = geo_top = geo_bottom = None
        data = self.data

        right_angle = math.atan(self.right_slope / self.column_length)
        left_angle = math.atan(self.left_slope / self.column_length)

        right_width = math.sqrt(self.right_slope * self.right_slope + self.column_length * self.column_length) - data["right_left_clipping"] - data["right_right_clipping"]
        left_width = math.sqrt(self.left_slope * self.left_slope + self.column_length * self.column_length) - data["left_left_clipping"] - data["left_right_clipping"]

        top_width = self.column_width - data["top_left_clipping"] - data["top_right_clipping"]
        bottom_width = self.column_width - data["bottom_left_clipping"] - data["bottom_right_clipping"]

        placement_mat_right = RotationAngles(0, 0, math.degrees(right_angle)).get_rotation_matrix()
        placement_mat_right.SetTranslation(AllplanGeo.Vector3D(self.column_width - math.sin(right_angle) * data["right_right_clipping"], math.cos(right_angle) * data["right_right_clipping"], 0))

        placement_mat_left = RotationAngles(0, 0, 180 - math.degrees(left_angle)).get_rotation_matrix()
        placement_mat_left.SetTranslation(AllplanGeo.Vector3D(self.left_slope - math.sin(left_angle) * data["left_right_clipping"], self.column_length - math.cos(left_angle) * data["left_right_clipping"], 0))

        placement_mat_top = RotationAngles(0, 0, 90).get_rotation_matrix()
        placement_mat_top.SetTranslation(AllplanGeo.Vector3D(self.column_width - self.right_slope - data["top_right_clipping"], self.column_length, 0))

        placement_mat_bottom = RotationAngles(0, 0, 270).get_rotation_matrix()
        placement_mat_bottom.SetTranslation(AllplanGeo.Vector3D(data["bottom_right_clipping"], 0, 0))
        part_reinf = self._fill_part_reinf(self.build_ele)

        #one-sided or two-sided left and right
        if (data["right_build"] and data["left_build"] and data["right_height"] == data["left_height"] and 
                data["right_haunch_height"] == data["left_haunch_height"] and self.left_slope == 0 and self.right_slope == 0 and
                data["right_left_clipping"] == data["left_right_clipping"] and data["right_right_clipping"] == data["left_left_clipping"] 
                and (not self.build_ele.UseDifferentReinforcementSettings.value or (self.build_ele.UseDifferentReinforcementSettings.value 
                and part_reinf["Right"]["WebLoopsHorizontal"] and part_reinf["Left"]["WebLoopsHorizontal"]))):
            geo_right  = self.create_single_corbel(data["top_level"], data["right_width"], right_width, self.column_width, data["right_height"], data["right_haunch_height"], placement_mat_right, None, "Right", True, reinf_sett = part_reinf["Right"])
            geo_left   = self.create_single_corbel(data["top_level"], data["left_width"], left_width, self.column_width, data["left_height"], data["left_haunch_height"], placement_mat_left, data["right_width"], "Left", reinf_sett = part_reinf["Left"])
        elif (data["right_build"] and data["left_build"] and data["right_height"] == data["left_height"] and 
                data["right_haunch_height"] == data["left_haunch_height"] and self.left_slope == self.right_slope and
                data["right_left_clipping"] == data["left_right_clipping"] and data["right_right_clipping"] == data["left_left_clipping"] 
                and (not self.build_ele.UseDifferentReinforcementSettings.value or (self.build_ele.UseDifferentReinforcementSettings.value 
                and part_reinf["Right"]["WebLoopsHorizontal"] and part_reinf["Left"]["WebLoopsHorizontal"]))):
            geo_right  = self.create_single_corbel(data["top_level"], data["right_width"], right_width, self.column_width, data["right_height"], data["right_haunch_height"], placement_mat_right, None, "Right", True, self.left_slope, self.right_slope, reinf_sett = part_reinf["Right"])
            geo_left   = self.create_single_corbel(data["top_level"], data["left_width"], left_width, self.column_width, data["left_height"], data["left_haunch_height"], placement_mat_left, 0, "Left", False, self.left_slope, self.right_slope, True, reinf_sett = part_reinf["Left"])
        else:
            if data["right_build"]: 
                geo_right  = self.create_single_corbel(data["top_level"], data["right_width"], right_width, self.column_width, data["right_height"], data["right_haunch_height"], placement_mat_right, 0, "Right", True, self.left_slope, self.right_slope, reinf_sett = part_reinf["Right"])
            if data["left_build"]:
                geo_left   = self.create_single_corbel(data["top_level"], data["left_width"], left_width, self.column_width, data["left_height"], data["left_haunch_height"], placement_mat_left, 0, "Left", False, self.left_slope, self.right_slope, reinf_sett = part_reinf["Left"])
        
        #one-sided or two-sided top and bottom  
        if (data["top_build"] and data["bottom_build"] and data["top_height"] == data["bottom_height"] and 
                data["top_haunch_height"] == data["bottom_haunch_height"] and self.left_slope == 0 and self.right_slope == 0 and
                data["top_left_clipping"] == data["bottom_right_clipping"] and data["top_right_clipping"] == data["bottom_left_clipping"] 
                and (not self.build_ele.UseDifferentReinforcementSettings.value or (self.build_ele.UseDifferentReinforcementSettings.value 
                and part_reinf["Top"]["WebLoopsHorizontal"] and part_reinf["Bottom"]["WebLoopsHorizontal"]))):
            geo_top    = self.create_single_corbel(data["top_level"], data["top_width"], top_width, self.column_length, data["top_height"], data["top_haunch_height"], placement_mat_top, data["bottom_width"], "Top", reinf_sett = part_reinf["Top"])
            geo_bottom = self.create_single_corbel(data["top_level"], data["bottom_width"], bottom_width, self.column_length, data["bottom_height"], data["bottom_haunch_height"], placement_mat_bottom, None, "Bottom", True, reinf_sett = part_reinf["Bottom"])
        else:
            if data["top_build"]:
                left_slope = max(self.left_slope - data["top_left_clipping"], 0)
                right_slope = max(self.right_slope - data["top_right_clipping"], 0)
                geo_top    = self.create_single_corbel(data["top_level"], data["top_width"], top_width - self.left_slope - self.right_slope, self.column_length, data["top_height"], data["top_haunch_height"], placement_mat_top, 0, "Top", reinf_sett = part_reinf["Top"])
            if data["bottom_build"]:
                left_slope = max(self.left_slope - data["bottom_right_clipping"], 0)
                right_slope = max(self.right_slope - data["bottom_left_clipping"], 0)
                geo_bottom = self.create_single_corbel(data["top_level"], data["bottom_width"], bottom_width, self.column_length, data["bottom_height"], data["bottom_haunch_height"], placement_mat_bottom, 0, "Bottom", True, left_slope, right_slope, reinf_sett = part_reinf["Bottom"])

        return self.corbels

    def _fill_part_reinf(self, build_ele):
        part_reinf = {}
       
        for elem in ["Left", "Right", "Top", "Bottom"]:
            if elem == "Right" or elem == "Bottom":
                concrete_cover_sides_main = self.get_concrete_cover(build_ele, "MainReinforcement" + elem, True)
                concrete_cover_sides_web_loops = self.get_concrete_cover(build_ele, "WebLoopsHorizontal" + elem, True)
                concrete_cover_sides_erection = self.get_concrete_cover(build_ele, "ErectionBarsVertical" + elem, True)
                concrete_cover_sides_erection_cantilever = self.get_concrete_cover(build_ele, "ErectionBarsVerticalCantilever" + elem, True)
            else:
                concrete_cover_sides_main = self.get_concrete_cover(build_ele, "MainReinforcement" + elem, False)
                concrete_cover_sides_web_loops = self.get_concrete_cover(build_ele, "WebLoopsHorizontal" + elem, False)
                concrete_cover_sides_erection = self.get_concrete_cover(build_ele, "ErectionBarsVertical" + elem, False)
                concrete_cover_sides_erection_cantilever = self.get_concrete_cover(build_ele, "ErectionBarsVerticalCantilever" + elem, False)
            br_loop = []    
            for idx in range(1,5):
                br_loop.append(eval("build_ele.BendingRoller_Loop" "%1s" %idx + elem +".value"))
            br_stir_ver_struc = []
            for idx in range(1,4):
                br_stir_ver_struc.append(eval("build_ele.BendingRoller_Stir_Ver_Structural" "%1s" %idx + elem +".value"))

            part_reinf[elem] = {"MainReinforcement" : getattr(build_ele, "MainReinforcementCheckbox" + elem).value,
                                "WebLoopsHorizontal" : getattr(build_ele, "WebLoopsHorizontalCheckbox" + elem).value, 
                                "ErectionBarsVertical" : getattr(build_ele, "ErectionBarsVerticalCheckbox" + elem).value, 
                                "ErectionBarsVerticalCantilever" : getattr(build_ele, "ErectionBarsVerticalCantileverCheckbox" + elem).value,
                                
                                "Loop_Pices" : getattr(build_ele, "Loop_Pices" + elem).value,
                                "Distance_Between_Loops" : getattr(build_ele, "Distance_Between_Loops" + elem).value,
                                "Loop_Pices_Level" : getattr(build_ele, "Loop_Pices_Level" + elem).value,
                                "Space_Loops" : getattr(build_ele, "Space_Loops" + elem).value,
                                "Anchorage_Length_Loop" : getattr(build_ele, "Anchorage_Length_Loop" + elem).value,
                                "BarDiameter_Loop" : getattr(build_ele, "BarDiameter_Loop" + elem).value,
                                "Concrete_Cover_Sides_Main" : concrete_cover_sides_main,
                                "BendingRoller_Loop" : br_loop,

                                "Distance_Stir_Hor" : getattr(build_ele, "Distance_Stir_Hor" + elem).value, 
                                "BarDiameter_Stir_Hor" : getattr(build_ele, "BarDiameter_Stir_Hor" + elem).value, 
                                "BendingRoller_Stir_Hor" : getattr(build_ele, "BendingRoller_Stir_Hor" + elem).value,
                                "Concrete_Cover_Sides_Web_Loops" : concrete_cover_sides_web_loops,

                                "BarDiameter_Stir_Ver" : getattr(build_ele, "BarDiameter_Stir_Ver" + elem).value, 
                                "BendingRoller_Stir_Ver" : getattr(build_ele, "BendingRoller_Stir_Ver" + elem).value, 
                                "Distance_Stir_Ver" : getattr(build_ele, "Distance_Stir_Ver" + elem).value,
                                "Concrete_Cover_Sides_Erection" : concrete_cover_sides_erection,

                                "BarDiameter_Stir_Ver_Structural" : getattr(build_ele, "BarDiameter_Stir_Ver_Structural" + elem).value, 
                                "SideLengthEndMountStir" : getattr(build_ele, "SideLengthEndMountStir" + elem).value, 
                                "SideLengthStartMountStir" : getattr(build_ele, "SideLengthStartMountStir" + elem).value,
                                "Concrete_Cover_Sides_Erection_Cantilever" : concrete_cover_sides_erection_cantilever,
                                "BendingRoller_Stir_Ver_Structural" : br_stir_ver_struc,
                                }
        return part_reinf

    def create_single_corbel(self, top_level, length, width, column_length, thickness, haunchheight, placement_mat, add_stirrup_length, side, swap_left_right = False, left_slope = 0, right_slope = 0, combined_corbel_reinf = False, reinf_sett={}):
        corbel_element = corbel_geo(None)
        self.set_style(corbel_element)

        corbel_element.length = length
        corbel_element.width = width
        corbel_element.thickness = thickness
        corbel_element.haunchheight = haunchheight
        corbel_element.column_length = column_length
        corbel_element.real_column_length = self.column_length
        corbel_element.real_column_width = self.column_width
        corbel_element.real_left_slope = self.left_slope
        corbel_element.real_right_slope = self.right_slope
        corbel_element.left_clipping = 0
        corbel_element.right_clipping = 0
        corbel_element.stirrup_concrete_cover = self.stirrup_concrete_cover

        #geometry
        cuted_geometry = False
        cuted_geometry, left_clipping, right_clipping = self.check_for_cut_geometry(side, thickness, haunchheight, length) # Check by user inputs
        if cuted_geometry and self.left_slope == 0 and self.right_slope == 0: 
            corbel_element.create_cutted_geometry(left_clipping, right_clipping)
        else:
            corbel_element.create_geometry()
        
        if len(corbel_element.m_model_ele_list) == 0:
            return
        geo = corbel_element.m_model_ele_list[0].GetGeometryObject()
        placement_mat.Translate(AllplanGeo.Vector3D(0, 0, top_level - thickness))
        geo = AllplanGeo.Transform(geo, placement_mat)
        self.corbels.append(geo)

        #reinforcement
        self.create_corbel_reinf(corbel_element, placement_mat, add_stirrup_length, swap_left_right, side, left_slope, right_slope, combined_corbel_reinf, reinf_sett)
        return

    def create_corbel_reinf(self, corbel_element, placement_mat, add_stirrup_length, swap_left_right, side, left_slope, right_slope, combined_corbel_reinf, reinf_sett):
        build_ele = self.build_ele

        # Check for negative clipping values
        if side == "Left":
            if self.data["left_left_clipping"] < 0:
                corbel_element.width += self.data["left_left_clipping"]
            if self.data["left_right_clipping"] < 0:
                corbel_element.width += self.data["left_right_clipping"]
                placement_mat.SetTranslation(AllplanGeo.Vector3D(self.left_slope, self.column_length, self.data["top_level"] - self.data["left_height"]))
        if side == "Right":
            if self.data["right_left_clipping"] < 0:
                corbel_element.width += self.data["right_left_clipping"]
            if self.data["right_right_clipping"] < 0:
                corbel_element.width += self.data["right_right_clipping"]
                placement_mat.SetTranslation(AllplanGeo.Vector3D(self.column_width, 0, self.data["top_level"] - self.data["right_height"]))
        if side == "Bottom":
            if self.data["bottom_left_clipping"] < 0:
                corbel_element.width += self.data["bottom_left_clipping"]
                right_slope = self.right_slope
            if self.data["bottom_right_clipping"] < 0:
                corbel_element.width += self.data["bottom_right_clipping"]
                left_slope = self.left_slope
                placement_mat.SetTranslation(AllplanGeo.Vector3D(0, 0, self.data["top_level"] - self.data["bottom_height"]))
        if side == "Top":
            if self.data["top_left_clipping"] < 0:
                corbel_element.width += self.data["top_left_clipping"]
            if self.data["top_right_clipping"] < 0:
                corbel_element.width += self.data["top_right_clipping"]
                placement_mat.SetTranslation(AllplanGeo.Vector3D(self.column_width - self.right_slope, self.column_length, self.data["top_level"] - self.data["top_height"]))

        corbel_element.m_model_ele_list = []
        corbel_element.placement_mat    = placement_mat
        corbel_element.steel_grade      = build_ele.SteelGrade.value
        corbel_element.side_type        = side
        corbel_element.left_slope       = left_slope
        corbel_element.right_slope      = right_slope

        #Corbel-MainReinforcement-direct: loops
        if build_ele.UseDifferentReinforcementSettings.value:
            corbel_element.concrete_cover_sides = reinf_sett["Concrete_Cover_Sides_Main"]
            corbel_element.loop_pices = reinf_sett["Loop_Pices"]
            corbel_element.distance_between_loops = reinf_sett["Distance_Between_Loops"]
            corbel_element.loop_pices_level = reinf_sett["Loop_Pices_Level"]
            corbel_element.space_loops = reinf_sett["Space_Loops"]
            corbel_element.anchorage_length_loop = reinf_sett["Anchorage_Length_Loop"]
            corbel_element.bardiameter_loop = reinf_sett["BarDiameter_Loop"]
            corbel_element.br_loop = reinf_sett["BendingRoller_Loop"]
        else:
            corbel_element.concrete_cover_sides = self.get_concrete_cover(build_ele, "MainReinforcement", swap_left_right)
            corbel_element.loop_pices = build_ele.Loop_Pices.value
            corbel_element.distance_between_loops = build_ele.Distance_Between_Loops.value
            corbel_element.loop_pices_level = build_ele.Loop_Pices_Level.value
            corbel_element.space_loops = build_ele.Space_Loops.value
            corbel_element.anchorage_length_loop = build_ele.Anchorage_Length_Loop.value
            corbel_element.bardiameter_loop = build_ele.BarDiameter_Loop.value
            corbel_element.br_loop = []
            for idx in range(1,5):
                corbel_element.br_loop.append(eval("build_ele.BendingRoller_Loop" "%1s" %idx +".value"))
        if self.left_slope != 0 or self.right_slope != 0:
            corbel_element.loop_pices_level = 1
        corbel_element.start_bar_pos = 1
        corbel_element.rot_z = 0
        corbel_element.parent = False
        corbel_element.width_loop = corbel_element.width - corbel_element.concrete_cover_sides.left - corbel_element.concrete_cover_sides.right
        corbel_element.layer_direct = self.build_ele_style.Layer.value
        corbel_element.combined_corbels = combined_corbel_reinf
        if side == "Left":
            corbel_element.left_clipping = max(0, self.data["left_left_clipping"])
            corbel_element.right_clipping = max(0, self.data["left_right_clipping"])
            if combined_corbel_reinf:
                corbel_element.right_width = self.data["right_width"]
        if side == "Right":
            corbel_element.left_clipping = max(0, self.data["right_right_clipping"])
            corbel_element.right_clipping = max(0, self.data["right_left_clipping"])

        build_ele_list = self.create_fake_build_ele_list()
        if build_ele.UseDifferentReinforcementSettings.value:
            if reinf_sett["MainReinforcement"]:
                corbel_element.create_reinforcement_loops(build_ele_list)
        else:
            if build_ele.MainReinforcementCheckbox.value:
                corbel_element.create_reinforcement_loops(build_ele_list)
        #Corbel-WebLoopsHorizontalReinforcement: stirrups-horizontal
        if build_ele.UseDifferentReinforcementSettings.value:
            corbel_element.concrete_cover_sides = reinf_sett["Concrete_Cover_Sides_Web_Loops"]
            corbel_element.distance_stir_hor = reinf_sett["Distance_Stir_Hor"]
            corbel_element.bardiameter_stir_hor = reinf_sett["BarDiameter_Stir_Hor"]
            corbel_element.bendingroller_stir_hor = reinf_sett["BendingRoller_Stir_Hor"]
        else:
            corbel_element.concrete_cover_sides = self.get_concrete_cover(build_ele, "WebLoopsHorizontal", swap_left_right)
            corbel_element.distance_stir_hor = build_ele.Distance_Stir_Hor.value
            corbel_element.bardiameter_stir_hor = build_ele.BarDiameter_Stir_Hor.value
            corbel_element.bendingroller_stir_hor = build_ele.BendingRoller_Stir_Hor.value

        corbel_element.ref_pnt_z = corbel_element.thickness
        corbel_element.layer_stir_hor = self.build_ele_style.Layer.value
        if add_stirrup_length != None:
            buff = corbel_element.column_length
            corbel_element.column_length += add_stirrup_length
            if build_ele.UseDifferentReinforcementSettings.value:
                if reinf_sett["WebLoopsHorizontal"]:
                    corbel_element.create_reinforcement_stirrup(build_ele_list)
            else:
                if build_ele.WebLoopsHorizontalCheckbox.value:
                    corbel_element.create_reinforcement_stirrup(build_ele_list)
            corbel_element.column_length = buff
        #Corbel-ErectionBarsVerticalReinforcement: stirrups-vertical
        if build_ele.UseDifferentReinforcementSettings.value:
            corbel_element.concrete_cover_sides = reinf_sett["Concrete_Cover_Sides_Erection"]
            corbel_element.bardiameter_stir_ver = reinf_sett["BarDiameter_Stir_Ver"]
            corbel_element.bendingroller_stir_ver = reinf_sett["BendingRoller_Stir_Ver"]
            corbel_element.distance_stir_ver = reinf_sett["Distance_Stir_Ver"]
        else:
            corbel_element.concrete_cover_sides = self.get_concrete_cover(build_ele, "ErectionBarsVertical", swap_left_right)
            corbel_element.bardiameter_stir_ver = build_ele.BarDiameter_Stir_Ver.value
            corbel_element.bendingroller_stir_ver = build_ele.BendingRoller_Stir_Ver.value
            corbel_element.distance_stir_ver = build_ele.Distance_Stir_Ver.value
        corbel_element.layer_stir_ver = self.build_ele_style.Layer.value

        if corbel_element.length - corbel_element.concrete_cover_sides.left - corbel_element.concrete_cover_sides.right - corbel_element.bardiameter_stir_ver / 2 >= 0:
            if build_ele.UseDifferentReinforcementSettings.value:
                if reinf_sett["ErectionBarsVertical"]:
                    corbel_element.create_mounting_stirrup(build_ele_list)
            else:
                if build_ele.ErectionBarsVerticalCheckbox.value:
                    corbel_element.create_mounting_stirrup(build_ele_list)
        #Corbel-ErectionBarsVerticalCantileverReinforcement: stirrups-vertical-structural 
        if build_ele.UseDifferentReinforcementSettings.value:
            corbel_element.concrete_cover_sides = reinf_sett["Concrete_Cover_Sides_Erection_Cantilever"]
            corbel_element.bardiameter_stir_ver_struc = reinf_sett["BarDiameter_Stir_Ver_Structural"]
            corbel_element.sidelength_end_mountstir = reinf_sett["SideLengthEndMountStir"]
            corbel_element.sidelength_start_mountstir = reinf_sett["SideLengthStartMountStir"]
            corbel_element.br_stir_ver_struc = reinf_sett["BendingRoller_Stir_Ver_Structural"]
        else:
            corbel_element.concrete_cover_sides = self.get_concrete_cover(build_ele, "ErectionBarsVerticalCantilever", swap_left_right)
            corbel_element.bardiameter_stir_ver_struc = build_ele.BarDiameter_Stir_Ver_Structural.value
            corbel_element.sidelength_end_mountstir = build_ele.SideLengthEndMountStir.value
            corbel_element.sidelength_start_mountstir = build_ele.SideLengthStartMountStir.value
            corbel_element.br_stir_ver_struc = []
            for idx in range(1,4):
                corbel_element.br_stir_ver_struc.append(eval("build_ele.BendingRoller_Stir_Ver_Structural" "%1s" %idx +".value"))
        corbel_element.layer_stir_ver_mount = self.build_ele_style.Layer.value
        if build_ele.UseDifferentReinforcementSettings.value:
            if reinf_sett["ErectionBarsVerticalCantilever"]:
                corbel_element.create_structural_mounting_stirrup(build_ele_list)
        else:
            if build_ele.ErectionBarsVerticalCantileverCheckbox.value:
                corbel_element.create_structural_mounting_stirrup(build_ele_list)

        for bar in corbel_element.m_model_ele_list:
            bar.Transform(placement_mat)
        self.reinf_ele_list.extend(corbel_element.m_model_ele_list)

        return

    def create_fake_build_ele_list(self):
        build_ele_list = []
        build_ele_list.append(None)
        build_ele_list.append(None)
        obj = types.SimpleNamespace()
        obj.Width_Loop = types.SimpleNamespace()
        obj.Width_Loop.value = None
        build_ele_list.append(obj)
        return build_ele_list
    
    def set_style(self, corbel_element):
        corbel_element.layer                      = self.build_ele_style.Layer.value
        corbel_element.pen                        = self.build_ele_style.Pen.value
        corbel_element.stroke                     = self.build_ele_style.Stroke.value
        corbel_element.color                      = self.build_ele_style.Color.value
        #set the style by layer
        corbel_element.pen_by_layer               = self.build_ele_style.PenByLayer.value
        corbel_element.stroke_by_layer            = self.build_ele_style.StrokeByLayer.value
        corbel_element.color_by_layer             = self.build_ele_style.ColorByLayer.value
        #set the helpconstruction           
        corbel_element.helpconstruction           = None
        return

    def get_concrete_cover(self, build_ele, part_name, swap_left_right):
        if not build_ele.UseDifferentCover.value:
            part_name = ""
        left = getattr(build_ele, "ConcreteCoverLeft" + part_name).value
        right = getattr(build_ele, "ConcreteCoverRight" + part_name).value
        front = getattr(build_ele, "ConcreteCoverFront" + part_name).value
        back = getattr(build_ele, "ConcreteCoverBack" + part_name).value
        top = getattr(build_ele, "ConcreteCoverTop" + part_name).value
        bottom = getattr(build_ele, "ConcreteCoverBottom" + part_name).value

        if swap_left_right:
            left, right = right, left
        concrete_cover = ConcreteCover(left, right, front, back, top, bottom)
        return concrete_cover

    def check_for_cut_geometry(self, side, height, haunchheight, length):
        left_clipping = 0
        right_clipping = 0
        is_cutted = False
        
        #if side == "Left":
        #    if self.data["left_left_clipping"] < 0:
        #        #Check right clip with left clip of neighboring corbel
        #        if self.data["bottom_build"] and height == self.data["bottom_height"] and haunchheight == self.data["bottom_haunch_height"]\
        #            and length == self.data["bottom_width"] == abs(self.data["left_left_clipping"]) == abs(self.data["bottom_right_clipping"]):
        #            left_clipping = self.data["left_left_clipping"]
        #            is_cutted = True
        #    if self.data["left_right_clipping"] < 0:
        #        #Check right clip with left clip of neighboring corbel
        #        if self.data["top_build"] and height == self.data["top_height"] and haunchheight == self.data["top_haunch_height"]\
        #            and length == self.data["top_width"] == abs(self.data["left_right_clipping"]) == abs(self.data["top_left_clipping"]):
        #            right_clipping = self.data["left_right_clipping"]
        #            is_cutted = True
        #if side == "Right":
        #    if self.data["right_left_clipping"] < 0:
        #        #Check right clip with left clip of neighboring corbel
        #        if self.data["top_build"] and height == self.data["top_height"] and haunchheight == self.data["top_haunch_height"]\
        #            and length == self.data["top_width"] == abs(self.data["right_left_clipping"]) == abs(self.data["top_right_clipping"]):
        #            left_clipping = self.data["right_left_clipping"]
        #            is_cutted = True
        #    if self.data["right_right_clipping"] < 0:
        #        #Check right clip with left clip of neighboring corbel
        #        if self.data["bottom_build"] and height == self.data["bottom_height"] and haunchheight == self.data["bottom_haunch_height"]\
        #            and length == self.data["bottom_width"] == abs(self.data["right_right_clipping"]) == abs(self.data["bottom_left_clipping"]):
        #            right_clipping = self.data["right_right_clipping"]
        #            is_cutted = True
        #if side == "Bottom":
        #    if self.data["bottom_left_clipping"] < 0:
        #        #Check left clip with right clip of neighboring corbel
        #        if self.data["right_build"] and height == self.data["right_height"] and haunchheight == self.data["right_haunch_height"]\
        #            and length == self.data["right_width"] == abs(self.data["bottom_left_clipping"]) == abs(self.data["right_right_clipping"]):
        #            left_clipping = self.data["bottom_left_clipping"]
        #            is_cutted = True
        #    if self.data["bottom_right_clipping"] < 0:
        #        #Check right clip with left clip of neighboring corbel
        #        if self.data["left_build"] and height == self.data["left_height"] and haunchheight == self.data["left_haunch_height"]\
        #            and length == self.data["left_width"] == abs(self.data["bottom_right_clipping"]) == abs(self.data["left_left_clipping"]):
        #            right_clipping = self.data["bottom_right_clipping"]
        #            is_cutted = True
        #if side == "Top":
        #    if self.data["top_left_clipping"] < 0:
        #        #Check left clip with right clip of neighboring corbel
        #        if self.data["left_build"] and height == self.data["left_height"] and haunchheight == self.data["left_haunch_height"]\
        #            and length == self.data["left_width"] == abs(self.data["top_left_clipping"]) == abs(self.data["left_right_clipping"]):
        #            left_clipping = self.data["top_left_clipping"]
        #            is_cutted = True
        #    if self.data["top_right_clipping"] < 0:
        #        #Check right clip with left clip of neighboring corbel
        #        if self.data["right_build"] and height == self.data["right_height"] and haunchheight == self.data["right_haunch_height"]\
        #            and length == self.data["right_width"] == abs(self.data["top_right_clipping"]) == abs(self.data["right_left_clipping"]):
        #            right_clipping = self.data["top_right_clipping"]
        #            is_cutted = True
        
        if side == "Left":
            if self.left_bottom_connect and self.data["left_build"] and self.data["bottom_build"]:
                left_clipping = -self.data["bottom_width"]
                is_cutted = True
            if self.left_top_connect and self.data["left_build"] and self.data["top_build"]:
                right_clipping = -self.data["top_width"]
                is_cutted = True
        if side == "Right":
            if self.right_top_connect and self.data["right_build"] and self.data["top_build"]:
                left_clipping = -self.data["top_width"]
                is_cutted = True
            if self.right_bottom_connect and self.data["right_build"] and self.data["bottom_build"]:
                right_clipping = -self.data["bottom_width"]
                is_cutted = True
        if side == "Bottom":
            if self.right_bottom_connect and self.data["right_build"] and self.data["bottom_build"]:
                left_clipping = -self.data["right_width"]
                is_cutted = True
            if self.left_bottom_connect and self.data["left_build"] and self.data["bottom_build"]:
                right_clipping = -self.data["left_width"]
                is_cutted = True
        if side == "Top":
            if self.left_top_connect and self.data["left_build"] and self.data["top_build"]:
                left_clipping = -self.data["left_width"]
                is_cutted = True
            if self.right_top_connect and self.data["right_build"] and self.data["top_build"]:
                right_clipping = -self.data["right_width"]
                is_cutted = True


        return is_cutted, left_clipping, right_clipping