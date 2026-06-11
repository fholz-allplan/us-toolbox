# Initial development – Allbau Software GmbH, http://www.allplan-tools.de
"""
Example Script for StirrupPlacement
"""
import math
import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_Reinforcement as AllplanReinf
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements

import AllbauLibrary.StdReinfShapeBuilder.GeneralReinfShapeBuilder as GeneralShapeBuilder
import AllbauLibrary.StdReinfShapeBuilder.LinearBarPlacementBuilder as LinearBarBuilder

from AllbauLibrary.StdReinfShapeBuilder.ConcreteCoverProperties import ConcreteCoverProperties
from AllbauLibrary.StdReinfShapeBuilder.ReinforcementShapeProperties import ReinforcementShapeProperties
from AllbauLibrary.StdReinfShapeBuilder.RotationAngles import RotationAngles


from .StirrupSettings import StirrupSettings
from .StirrupPlacementSettings import StirrupPlacementSettings
from .Stirrup import Stirrup

print('Loading script: StirrupPlacement.py')

class StirrupPlacement():

    def __init__(self):
        self.com_prop = AllplanBaseElements.CommonProperties()
        self.com_prop.GetGlobalProperties()

    def create_reinforcement_by_count(self, sett):
        """
        Create the stirrup placement by count
        Returns: created stirrup reinforcement
        """
        stirrups = []
        element = Stirrup()
        if sett == None:
            return stirrups
        #left end
        #area 1
        placement_end_1 = sett.concrete_cover_start + (sett.bars_amount_area_1 - 1) * sett.spacing_area_1
        max_length_1 = placement_end_1 + sett.concrete_cover_end + sett.diameter_area_1

        if max_length_1 > sett.length:
            bars_amount_area_1 = math.floor((sett.length - sett.concrete_cover_start - sett.concrete_cover_end - sett.diameter_area_1) / sett.spacing_area_1) + 1
        else:
            bars_amount_area_1 = sett.bars_amount_area_1

        if bars_amount_area_1 <= 0:
            return stirrups
        placement_start_point = AllplanGeo.Point3D(0, 0, 0)
        placement_end_point   = AllplanGeo.Point3D(0, placement_end_1, 0)

        settings = StirrupSettings(sett.total_width, sett.width, sett.height, placement_start_point, placement_end_point,
                                   sett.concrete_cover[0], sett.concrete_grade, sett.concrete_cover_start,
                                   sett.diameter_area_1, sett.bending_roller, sett.steel_grade, sett.spacing_area_1, 
                                   sett.stirrup_type, sett.hook_length, bars_amount_area_1,
                                   sett.offset)
        stirrups = element.create_reinforcement_from_by_dist_count(settings)
        #area 2
        placement_end_2 = placement_end_1 + sett.bars_amount_area_2 * sett.spacing_area_2
        max_length_2 = placement_end_2 + sett.concrete_cover_end + sett.diameter_area_2

        if max_length_2 > sett.length:
            bars_amount_area_2 = math.floor((sett.length - placement_end_1 - sett.concrete_cover_end - sett.diameter_area_2) / sett.spacing_area_2)
        else:
            bars_amount_area_2 = sett.bars_amount_area_2

        if bars_amount_area_2 <= 0:
            return stirrups
        placement_start_point = placement_end_point
        placement_end_point   = AllplanGeo.Point3D(0, placement_end_2, 0)

        settings = StirrupSettings(sett.total_width, sett.width, sett.height, placement_start_point, placement_end_point,
                                   sett.concrete_cover[1], sett.concrete_grade, sett.spacing_area_2,
                                   sett.diameter_area_2, sett.bending_roller, sett.steel_grade, sett.spacing_area_2, 
                                   sett.stirrup_type, sett.hook_length, bars_amount_area_2,
                                   sett.offset)
        stirrups.extend(element.create_reinforcement_from_by_dist_count(settings))


        #right end
        #area 5
        placement_end_5 = sett.length

        bars_amount_area_5 = math.floor((sett.length - placement_end_2 - sett.concrete_cover_end) / sett.spacing_area_5)
        if bars_amount_area_5 > sett.bars_amount_area_5:
            bars_amount_area_5 = sett.bars_amount_area_5

        start_5 = sett.length - sett.concrete_cover_end - (bars_amount_area_5 - 1) * sett.spacing_area_5 - sett.diameter_area_5
        if bars_amount_area_5 <= 0:
            return stirrups
        placement_start_point = AllplanGeo.Point3D(0, start_5, 0)
        placement_end_point   = AllplanGeo.Point3D(0, placement_end_5, 0)

        settings = StirrupSettings(sett.total_width, sett.width, sett.height, placement_start_point, placement_end_point,
                                   sett.concrete_cover[4], sett.concrete_grade, 0,
                                   sett.diameter_area_5, sett.bending_roller, sett.steel_grade, sett.spacing_area_5, 
                                   sett.stirrup_type, sett.hook_length, bars_amount_area_5,
                                   sett.offset)
        stirrups.extend(element.create_reinforcement_from_by_dist_count(settings))
        #area 4
        placement_end_4 = sett.length

        bars_amount_area_4 = math.floor((start_5 - placement_end_2 - sett.spacing_area_4) / sett.spacing_area_4)
        if bars_amount_area_4 > sett.bars_amount_area_4:
            bars_amount_area_4 = sett.bars_amount_area_4
        
        start_4 = start_5 - bars_amount_area_4 * sett.spacing_area_4

        if bars_amount_area_4 <= 0:
            return stirrups
        placement_start_point = AllplanGeo.Point3D(0, start_4, 0)
        placement_end_point   = AllplanGeo.Point3D(0, placement_end_4, 0)

        settings = StirrupSettings(sett.total_width, sett.width, sett.height, placement_start_point, placement_end_point,
                                   sett.concrete_cover[3], sett.concrete_grade, 0,
                                   sett.diameter_area_4, sett.bending_roller, sett.steel_grade, sett.spacing_area_4, 
                                   sett.stirrup_type, sett.hook_length, bars_amount_area_4,
                                   sett.offset)
        stirrups.extend(element.create_reinforcement_from_by_dist_count(settings))


        #center
        #area 3
        placement_start_point = AllplanGeo.Point3D(0, placement_end_2, 0)
        placement_end_point   = AllplanGeo.Point3D(0, start_4, 0)

        settings = StirrupSettings(sett.total_width, sett.width, sett.height, placement_start_point, placement_end_point,
                                   sett.concrete_cover[2], sett.concrete_grade, sett.spacing_area_3,
                                   sett.diameter_area_3, sett.bending_roller, sett.steel_grade, sett.spacing_area_3, 
                                   sett.stirrup_type, sett.hook_length, 0,
                                   sett.offset)
        stirrups.extend(element.create_reinforcement_from_to_by_dist(settings))
        
        return stirrups

    def create_reinforcement_from_to_by_dist(self, sett, zones_data):
        """
        Create the stirrup placement from to by dist
        Returns: created stirrup reinforcement
        """
        stirrups = []
        element = Stirrup()
        if sett == None:
            return stirrups
        #left end
        #area 1
        if not sett.placeArea1:
            sett.length_area_1 = 0
        placement_end_1 = sett.concrete_cover_start + sett.length_area_1 + sett.diameter_area_1
        max_length_1 = placement_end_1 + sett.concrete_cover_end

        if max_length_1 > sett.length:
            placement_end_1 = sett.length - sett.concrete_cover_end

        if placement_end_1 <= 0:
            return stirrups

        settings = StirrupSettings(sett.total_width, sett.width, sett.height, None, None,
                                   sett.concrete_cover[0], sett.concrete_grade, 0,
                                   sett.diameter_area_1, sett.bending_roller, sett.steel_grade, sett.spacing_area_1, 
                                   sett.stirrup_type, sett.hook_length, 0,
                                   sett.offset, sett.two_stirrups_connection_type)
        if sett.length_area_1 != 0:
            stirrups = self.create_reinforcement_by_zones_direct(sett.concrete_cover_start, placement_end_1, settings, zones_data)


        #area 2
        if not sett.placeArea2:
            sett.length_area_2 = 0
        placement_start_2 = placement_end_1 - sett.diameter_area_1
        placement_end_2 = placement_start_2 + sett.length_area_2 + sett.diameter_area_2
        max_length_2 = placement_end_2 + sett.concrete_cover_end

        if max_length_2 > sett.length:
            placement_end_2 = sett.length - sett.concrete_cover_end

        if placement_end_2 <= 0:
            return stirrups

        if len(stirrups) != 0 and stirrups[-1].GetBarCount() != 0:
            placement_start_2 += sett.spacing_area_2


        settings = StirrupSettings(sett.total_width, sett.width, sett.height, None, None,
                                   sett.concrete_cover[1], sett.concrete_grade, 0,
                                   sett.diameter_area_2, sett.bending_roller, sett.steel_grade, sett.spacing_area_2, 
                                   sett.stirrup_type, sett.hook_length, 0,
                                   sett.offset, sett.two_stirrups_connection_type)
        if sett.length_area_2 != 0:
            stirrups.extend(self.create_reinforcement_by_zones_direct(placement_start_2, placement_end_2, settings, zones_data))


        #right end
        #area 5
        if not sett.placeArea5:
            sett.length_area_5 = 0
        placement_end_5 = sett.length - sett.concrete_cover_end
        start_5 = sett.length - sett.concrete_cover_end - sett.length_area_5 - sett.diameter_area_5

        if len(stirrups) != 0 and stirrups[-1].GetBarCount() != 0 and start_5 < placement_end_2 - sett.diameter_area_5:
            start_5 = placement_end_2
        

        settings = StirrupSettings(sett.total_width, sett.width, sett.height, None, None,
                                   sett.concrete_cover[4], sett.concrete_grade, 0,
                                   sett.diameter_area_5, sett.bending_roller, sett.steel_grade, sett.spacing_area_5, 
                                   sett.stirrup_type, sett.hook_length, 0,
                                   sett.offset, sett.two_stirrups_connection_type)
        if sett.length_area_5 != 0:
            stirrups.extend(self.create_reinforcement_by_zones_reverse(start_5, placement_end_5, settings, zones_data, LinearBarBuilder.StartEndPlacementRule.AdditionalCoverLeft))


        #area 4
        if not sett.placeArea4:
            sett.length_area_4 = 0
        placement_end_4 = start_5 + sett.diameter_area_5

        start_4 = placement_end_4 - sett.length_area_4 - sett.diameter_area_4
        if start_4 < placement_end_2 - sett.diameter_area_2 / 2 - sett.diameter_area_4 / 2:
            start_4 = placement_end_2 - sett.diameter_area_2 / 2 - sett.diameter_area_4 / 2
        
        if placement_end_4 - start_4 < 0:
            return stirrups

        if sett.length_area_5 != 0:
            placement_end_4 -= sett.spacing_area_4

        settings = StirrupSettings(sett.total_width, sett.width, sett.height, None, None,
                                   sett.concrete_cover[3], sett.concrete_grade, 0,
                                   sett.diameter_area_4, sett.bending_roller, sett.steel_grade, sett.spacing_area_4, 
                                   sett.stirrup_type, sett.hook_length, 0,
                                   sett.offset, sett.two_stirrups_connection_type)
        if sett.length_area_4 != 0:
            stirrups.extend(self.create_reinforcement_by_zones_reverse(start_4, placement_end_4, settings, zones_data, LinearBarBuilder.StartEndPlacementRule.AdditionalCoverLeft))


        #center
        #area 3
        if start_4 - placement_end_2 < 0:
            return stirrups

        if sett.length_area_2 == 0:
            placement_end_2 -= sett.diameter_area_2

        if sett.length_area_4 == 0:
            start_4 += sett.diameter_area_4

        settings = StirrupSettings(sett.total_width, sett.width, sett.height, None, None,
                                   sett.concrete_cover[2], sett.concrete_grade, 0,
                                   sett.diameter_area_3, sett.bending_roller, sett.steel_grade, sett.spacing_area_3, 
                                   sett.stirrup_type, sett.hook_length, 0,
                                   sett.offset, sett.two_stirrups_connection_type)

        if sett.placeArea3:
            stirrups.extend(self.create_reinforcement_by_zones_direct(placement_end_2, start_4, settings, zones_data, LinearBarBuilder.StartEndPlacementRule.AdditionalCover))
        
        return stirrups

    def create_reinforcement_by_zones_direct(self, start, end, sett, zones_data, mode = LinearBarBuilder.StartEndPlacementRule.AdditionalCoverRight):
        stirrups = []
        element = Stirrup()
        acc = 0
        for zone in zones_data:
            acc += zone.length
            if zone.width == 0:
                if end < acc:
                    break
                else:
                    start = acc if acc > start else start
                    continue
            if start < acc:
                length = min(end, acc) - start
                if length > 0:
                    if sett.two_stirrups_connection_type and zone.width2 != 0.0:
                        stirrups.extend(self.create_single_placement(element, zone, start, min(end, acc), length, sett, mode))
                    else:
                        stirrups.extend(self.create_separate_placement(element, zone, start, min(end, acc), length, sett, mode))
                        
                    start = stirrups[-1].GetEndPoint().Y + sett.distance - sett.diameter / 2
                    if end < acc:
                        break
                else:
                    break
        return stirrups

    def create_reinforcement_by_zones_reverse(self, start, end, sett, zones_data, mode = LinearBarBuilder.StartEndPlacementRule.AdditionalCoverRight):
        stirrups = []
        element = Stirrup()
        acc = 0
        for zone in zones_data:
            acc += zone.length

        zones_data_reverse = reversed(zones_data)
        for zone in zones_data_reverse:
            acc -= zone.length
            if zone.width == 0:
                if start > acc:
                    break
                else:
                    end = acc if acc < end else end
                    continue
            if end > acc:
                length = end - max(start, acc)
                if length > 0:
                    if sett.two_stirrups_connection_type and zone.width2 != 0.0:
                        stirrups.extend(self.create_single_placement(element, zone, max(start, acc), end, length, sett, mode))
                    else:
                        stirrups.extend(self.create_separate_placement(element, zone, max(start, acc), end, length, sett, mode))

                    end = stirrups[-1].GetStartPoint().Y - sett.distance + sett.diameter / 2
                    if start > acc:
                        break
                else:
                    break
        return stirrups

    def create_single_placement(self, stirrup_element, zone, start, end, length, sett, mode):
        sett.offset = 0
        sett.placement_start_point = AllplanGeo.Point3D(0, start, 0)
        sett.placement_end_point   = AllplanGeo.Point3D(0, end, 0)
        sett.placement_end_point.Y = sett.placement_end_point.Y + 1 if length == sett.diameter else sett.placement_end_point.Y
        left_width = zone.offset2
        left_height = zone.height
        left_bottom_level = zone.bottom_level
        right_width = zone.width2 - (zone.width - zone.offset2)
        right_height = zone.height2
        right_bottom_level = zone.bottom_level2
        return stirrup_element.create_double_placement_reinforcement_from_to_by_dist(sett, left_width, left_height, left_bottom_level, right_width, right_height, right_bottom_level, mode)

    def create_separate_placement(self, stirrup_element, zone, start, end, length, sett, mode):
        stirrups = []

        sett.placement_start_point = AllplanGeo.Point3D(0, start, zone.bottom_level)
        sett.placement_end_point   = AllplanGeo.Point3D(0, end, zone.bottom_level)
        sett.placement_end_point.Y = sett.placement_end_point.Y + 1 if length == sett.diameter else sett.placement_end_point.Y
        sett.offset = zone.offset
        sett.width = zone.width
        sett.height = zone.height
        stirrups.extend(stirrup_element.create_reinforcement_from_to_by_dist(sett, mode))

        if zone.width2 != 0.0: #for 2 ledge location with different height or bottom level
            sett.placement_start_point = AllplanGeo.Point3D(0, start + zone.offset_by_length2, zone.bottom_level2)
            sett.placement_end_point   = AllplanGeo.Point3D(0, end + zone.offset_by_length2, zone.bottom_level2)
            sett.placement_end_point.Y = sett.placement_end_point.Y + 1 if length == sett.diameter else sett.placement_end_point.Y
            sett.offset = zone.offset2
            sett.width = zone.width2
            sett.height = zone.height2
            stirrups.extend(stirrup_element.create_reinforcement_from_to_by_dist(sett, mode))

        return stirrups
                    


class ZoneData():
    def __init__(self, length, offset, width, height, bottom_level, offset2 = 0.0, width2 = 0.0, height2 = 0.0, bottom_level2 = 0.0, offset_by_length2 = 0.0):
        self.length       = length
        self.offset       = offset
        self.width        = width
        self.height       = height
        self.bottom_level = bottom_level

        self.offset2       = offset2
        self.width2        = width2
        self.height2       = height2
        self.bottom_level2 = bottom_level2

        self.offset_by_length2 = offset_by_length2