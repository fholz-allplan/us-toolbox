# Initial development – Allbau Software GmbH, http://www.allplan-tools.de
"""
Example Script for Stirrup
"""

import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_Reinforcement as AllplanReinf
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements

import AllbauLibrary.StdReinfShapeBuilder.GeneralReinfShapeBuilder as GeneralShapeBuilder
import AllbauLibrary.StdReinfShapeBuilder.LinearBarPlacementBuilder as LinearBarBuilder

from AllbauLibrary.StdReinfShapeBuilder.ConcreteCoverProperties import ConcreteCoverProperties
from AllbauLibrary.StdReinfShapeBuilder.ReinforcementShapeProperties import ReinforcementShapeProperties
from AllbauLibrary.StdReinfShapeBuilder.RotationAngles import RotationAngles


print('Loading script: DapReinf.py')

class DapReinf():

    def __init__(self, build_ele, support_height, support_length, beam_width, beam_height, left_outcut_width, right_outcut_width, bending_roller, steel_grade, matrix, swap_left_right = False):
        self.support_height = support_height
        self.support_length = support_length
        self.beam_width = beam_width
        self.beam_height = beam_height
        self.left_outcut_width = left_outcut_width
        self.right_outcut_width = right_outcut_width

        #values for the head-reinforcement:
        #stirrups
        self.stirrup_diameter                     =build_ele.Stirrup_Diameter.value
        self.stirrup_distance                     =build_ele.Stirrup_Distance.value

        #slip_in_bracket - horizontal
        self.slip_in_bracket_hor_diameter         =build_ele.Slip_In_Bracket_Hor_Diameter.value
        self.slip_in_bracket_hor_distance         =build_ele.Slip_In_Bracket_Hor_Distance.value
        self.slip_in_bracket_hor_length           =build_ele.Slip_In_Bracket_Hor_Length.value

        #slip_in_bracket - vertical
        self.slip_in_bracket_ver_diameter         =build_ele.Slip_In_Bracket_Ver_Diameter.value
        self.slip_in_bracket_ver_piece            =build_ele.Slip_In_Bracket_Ver_Piece.value
        self.slip_in_bracket_ver_length_top       =build_ele.Slip_In_Bracket_Ver_Length_Top.value
        self.slip_in_bracket_ver_length_bottom    =build_ele.Slip_In_Bracket_Ver_Length_Bottom.value

        #oncrete cover
        self.concretecoverbottom                    =build_ele.ConcreteCoverBottom.value
        self.concretecovertop                       =build_ele.ConcreteCoverTop.value
        self.concretecoverstart                     =build_ele.ConcreteCoverStart.value

        if swap_left_right:
            self.concretecoverleft                  =build_ele.ConcreteCoverRight.value
            self.concretecoverright                 =build_ele.ConcreteCoverLeft.value
        else:
            self.concretecoverleft                  =build_ele.ConcreteCoverLeft.value
            self.concretecoverright                 =build_ele.ConcreteCoverRight.value

        self.bending_roller = bending_roller
        self.steel_grade = steel_grade
        
        self.matrix = matrix

        self.com_prop = AllplanBaseElements.CommonProperties()
        self.com_prop.GetGlobalProperties()

    def create_reinforcement(self):
        reinf_ele_list = []
        stem_width = self.beam_width - self.left_outcut_width - self.right_outcut_width

        #head reinforcement
        #closed stirrups - vertical
        concrete_cover_props = ConcreteCoverProperties(self.concretecoverleft, self.concretecoverright, self.concretecovertop, self.concretecoverbottom)

        model_angles = RotationAngles(0, -90, 90)

        shapes = []

        shape_props = ReinforcementShapeProperties.rebar(self.stirrup_diameter, self.bending_roller, self.steel_grade, -1, AllplanReinf.BendingShapeType.Stirrup)

        shape = GeneralShapeBuilder.create_stirrup(stem_width, self.beam_height - self.support_height, 
                                                   model_angles,
                                                   shape_props,
                                                   concrete_cover_props,
                                                   AllplanReinf.StirrupType.Normal)

        shape.Rotate(RotationAngles(0, 90, 0))

        shapes.append(shape)

        for i in range(len(shapes)):
            if shapes[i].IsValid():
                    reinf = LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(1, shapes[i],
                                                 AllplanGeo.Point3D(-self.beam_width/2 + self.left_outcut_width, 0, self.support_height),
                                                 AllplanGeo.Point3D(-self.beam_width/2 + self.left_outcut_width, self.support_length, self.support_height), 
                                                 self.concretecoverstart, 0,self.stirrup_distance,
                                                 LinearBarBuilder.StartEndPlacementRule.AdditionalCover,
                                                 True)
                    reinf.Transform(self.matrix)
                    reinf_ele_list.append(reinf)


        #horizontal slip_in_brackets      
        model_angles = RotationAngles(0, 0, 0)
        shape_props = ReinforcementShapeProperties.rebar(self.slip_in_bracket_hor_diameter, self.bending_roller, self.steel_grade, -1, AllplanReinf.BendingShapeType.OpenStirrup)

        concrete_cover_props = ConcreteCoverProperties(self.concretecoverleft, self.concretecoverright,0.,self.concretecoverstart)
                          
        start_hook = end_hook = -1 

        shape = GeneralShapeBuilder.create_open_stirrup(stem_width - self.stirrup_diameter * 2, self.slip_in_bracket_hor_length + self.support_length , 
                                                        model_angles,
                                                        shape_props,
                                                        concrete_cover_props,
                                                        start_hook,
                                                        end_hook,
                                                        AllplanGeo.Angle(),
                                                        AllplanGeo.Angle())

        shapes.append(shape)

        placement_start_point   = AllplanGeo.Point3D(-self.beam_width/2 + self.left_outcut_width + self.stirrup_diameter, 0, self.support_height + self.slip_in_bracket_hor_diameter)
        placement_end_point     = AllplanGeo.Point3D(-self.beam_width/2 + self.left_outcut_width + self.stirrup_diameter, 0, self.beam_height- self.slip_in_bracket_hor_diameter)

        if shape.IsValid():
            reinf = LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                                          1, shape,
                                          placement_start_point,
                                          placement_end_point,
                                          self.concretecoverbottom,
                                          self.concretecovertop,
                                          self.slip_in_bracket_hor_distance)
            reinf.Transform(self.matrix)
            reinf_ele_list.append(reinf)

            

        #vertical slip_in_brackets # Geometrie von der Seite
        #
        start_pnt   = self.slip_in_bracket_ver_length_top  + self.support_length - self.concretecoverstart - self.slip_in_bracket_ver_diameter / 2.# unten
        thickness1  = self.beam_height - self.support_height - self.concretecoverbottom - self.concretecovertop - 2  * self.stirrup_diameter - 1 * self.slip_in_bracket_ver_diameter
        end_pnt     = self.slip_in_bracket_ver_length_bottom  + self.support_length - self.concretecoverstart  - self.slip_in_bracket_ver_diameter / 2.# oben

        length1    = 1000
        length2    = 1000
        thickness2 = 2000
        angle1     = 0
        angle2     = 90
        rot_angle = AllplanGeo.Angle()

        rot_angle.SetDeg(angle1)
        bottom_line1 = AllplanGeo.Line2D(AllplanGeo.Point2D(), AllplanGeo.Point2D(length1, 0))
        bottom_line1 = AllplanGeo.Rotate(bottom_line1, rot_angle)
        err, top_line1 = AllplanGeo.Offset(thickness1, bottom_line1)
        top_line1.Reverse()

        bottom_line2 = AllplanGeo.Line2D(AllplanGeo.Point2D(length2, 0), AllplanGeo.Point2D())
        rot_angle.SetDeg(angle2)
        bottom_line2 = AllplanGeo.Rotate(bottom_line2, rot_angle)
        err, top_line2 = AllplanGeo.Offset(thickness2, bottom_line2)
        top_line2.Reverse()

        intersect, pnt = AllplanGeo.IntersectionCalculusEx(top_line1, top_line2)
        top_line1.EndPoint = pnt
        top_line2.StartPoint = pnt

        #shape-rotation
        toModelAngleX = 90
        toModelAngleY = 0 
        toModelAngleZ = 90


        shape_props = ReinforcementShapeProperties.rebar(self.slip_in_bracket_ver_diameter, self.bending_roller, self.steel_grade, -1, AllplanReinf.BendingShapeType.Stirrup)

        concrete_cover_props = ConcreteCoverProperties(0, 0 ,0 ,self.concretecoverstart + self.slip_in_bracket_hor_diameter)

        shape = self.create_link_shape_in_wall1(bottom_line1,
                                                top_line1,
                                                bottom_line2,
                                                top_line2,
                                                shape_props,
                                                concrete_cover_props,
                                                start_pnt,
                                                end_pnt)

        #Rotate the shape to the model
        shape.Rotate(RotationAngles(toModelAngleX, toModelAngleY, toModelAngleZ))

        shape.Move(AllplanGeo.Vector3D(0 , 0, self.concretecoverbottom + self.slip_in_bracket_ver_diameter /2.))

        shapes.append(shape)

        start_x = -self.beam_width/2 + self.left_outcut_width + self.stirrup_diameter + self.slip_in_bracket_hor_diameter
        end_x = self.beam_width/2 - self.right_outcut_width - self.stirrup_diameter - self.slip_in_bracket_hor_diameter

        if shape.IsValid():
            reinf =  LinearBarBuilder.create_linear_bar_placement_from_to_by_count(
                                    1,
                                    shape,
                                    AllplanGeo.Point3D(start_x, 0, self.support_height + self.stirrup_diameter),
                                    AllplanGeo.Point3D(end_x, 0, self.support_height + self.stirrup_diameter),
                                    self.concretecoverright,
                                    self.concretecoverleft,
                                    self.slip_in_bracket_ver_piece,True)
            reinf.Transform(self.matrix)
            reinf_ele_list.append(reinf)

            
        return reinf_ele_list

    def create_link_shape_in_wall1(self, bottom_line1, top_line1, bottom_line2, top_line2,
                               shape_props, concrete_cover_props, start_length, end_length):

        """
        Create the link shape in the first wall

                        |       |
                        |       |
                        |       |
                        |       |
                        |       |
                        |       |
                        |       |
                        |       |
                        |       |
                        |       ------------------------------------
                        |  ----------------------------
                        |  |
                        |  ----------------------------
                        |-------------------------------------------

        Return: Bar shape in world coordinates

        Parameter:  bottom_line1          Bottom line of the first wall
                    top_line1             Top line of the first wall
                    bottom_line2          Bottom line of the second wall
                    top_line2             Top line of the second wall
                    shape_props           Shape properties
                    concrete_cover_props  Concrete cover at the sides
                    start_length          Length of the start side
                    end_length            Length of the end side
        """

        del top_line2

        shape_builder = AllplanReinf.ReinforcementShapeBuilder()

        shape_builder.AddSides([(concrete_cover_props.top),
                                (top_line1, concrete_cover_props.left),
                                (bottom_line2, concrete_cover_props.bottom),
                                (bottom_line1, concrete_cover_props.right),
                                (concrete_cover_props.top) ])

        shape_builder.SetSideLengthStart(start_length)
        shape_builder.SetSideLengthEnd(end_length)

        return shape_builder.CreateShape(shape_props)