# Initial development – Allbau Software GmbH, http://www.allplan-tools.de
import math

import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_Geometry as AllplanGeo
from typing import Any, List

import abc
from typing import Any, List


class WingwallLeaderBaseElement(abc.ABC):
    def __init__(self) -> None:
        self.model_ele_list: List[Any] = []
        pass

    abc.abstractmethod

    def create_element(self) -> List[Any]:
        raise NotImplementedError(
            "Implement method create_element in %s" % self.__class__.__name__
        )


class WingwallLeaderSymbol(WingwallLeaderBaseElement):
    def __init__(self, document, start_pnt, end_pnt_shift_vector, text, alignment):
        super().__init__()
        self.document = document

        self.start_point = start_pnt
        self.end_point = start_pnt + end_pnt_shift_vector

        self.txt = text
        self.alignment = alignment

        self.ref_length = 20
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
        self.model_ele_list.append(
            AllplanBasisElements.ModelElement2D(self.com_prop, line1)
        )

        # Arrow Head
        a = 15 * (math.pi / 180)
        d = refLength * 0.1
        dx = pt2.X - pt1.X
        dy = pt2.Y - pt1.Y
        angle = math.atan2(dx, dy)
        angle1 = angle + a
        angle2 = angle - a
        ah1 = AllplanGeo.Point2D(
            pt1.X + math.sin(angle1) * d, pt1.Y + math.cos(angle1) * d
        )
        ah2 = AllplanGeo.Point2D(
            pt1.X + math.sin(angle2) * d, pt1.Y + math.cos(angle2) * d
        )
        arrow = AllplanGeo.Polygon2D()
        arrow += pt1
        arrow += ah1
        arrow += ah2
        arrow += pt1
        props = AllplanBasisElements.FillingProperties()
        props.FirstColor = AllplanBasisElements.ARGB(0, 0, 0, 0)
        self.model_ele_list.append(
            AllplanBasisElements.FillingElement(self.com_prop, props, arrow)
        )
        self.model_ele_list.append(
            AllplanBasisElements.ModelElement2D(self.com_prop, arrow)
        )

        # Weld Symbol
        text_prop = AllplanBasisElements.TextProperties()
        th = length * 0.1 * self.text_scale
        tw = th * 0.75

        # Left Hand Note
        txt = self.txt
        text_prop.Height = th
        text_prop.Width = tw
        text_prop.Alignment = self.alignment
        text_prop.Type = AllplanBasisElements.TextType.eNormalText
        self.model_ele_list.append(
            AllplanBasisElements.TextElement(self.com_prop, text_prop, txt, pt2)
        )

        return self.model_ele_list
