# Initial development – Allbau Software GmbH, http://www.allplan-tools.de

import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_Reinforcement as AllplanReinf
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_Utility as AllplanUtil

import AllbauLibrary.StdReinfShapeBuilder.GeneralReinfShapeBuilder as GeneralShapeBuilder
import AllbauLibrary.StdReinfShapeBuilder.LinearBarPlacementBuilder as LinearBarBuilder

from AllbauLibrary.StdReinfShapeBuilder.ConcreteCoverProperties import ConcreteCoverProperties
from AllbauLibrary.StdReinfShapeBuilder.ReinforcementShapeProperties import ReinforcementShapeProperties
from AllbauLibrary.StdReinfShapeBuilder.RotationAngles import RotationAngles


class TendonBarPlacementHelper():
    def __init__(self):
        pass

    def create_single_tendon_bar_placement(self, spline, diameter, concrete_grade, steel_grade, bending_roller, points_number):
        polyline = self.approximate_spline(spline, points_number)

        br = AllplanUtil.VecDoubleList()
        br.append(bending_roller)

        shape = AllplanReinf.BendingShape(polyline, br, diameter, steel_grade, concrete_grade, AllplanReinf.BendingShapeType.Freeform)

        bar_placement = AllplanReinf.BarPlacement(1, 1, AllplanGeo.Vector3D(), AllplanGeo.Point3D(), AllplanGeo.Point3D(), shape)
        return [bar_placement]

    def create_series_tendon_bar_placement(self, spline, diameter, concrete_grade, steel_grade, bending_roller, count, spacing, direction, points_number):
        bar_placements = []

        polyline = self.approximate_spline(spline, points_number)

        br = AllplanUtil.VecDoubleList()
        br.append(bending_roller)

        shape = AllplanReinf.BendingShape(polyline, br, diameter, steel_grade, concrete_grade, AllplanReinf.BendingShapeType.Freeform)

        dist = -(count - 1) * spacing / 2.
        for _i in range(count):
            bar_placement = AllplanReinf.BarPlacement(1, 1, AllplanGeo.Vector3D(), AllplanGeo.Point3D(), AllplanGeo.Point3D(), shape)
            offset_vector = AllplanGeo.Vector3D(direction)
            offset_vector.Normalize(dist)
            bar_placement.Move(offset_vector)
            bar_placements.append(bar_placement)
            dist += spacing

        return bar_placements
   
    def approximate_spline(self, spline, points_number):
        polyline = AllplanGeo.Polyline3D()
        for i in range(len(spline.Points) - 1):
            for j in range(points_number + 1):
                spline_point = spline.CalculatePoint(i + j / points_number)
                if polyline.Points:
                    if spline_point == polyline.GetLastPoint():
                        continue
                polyline += spline_point

        return polyline