"""
Script for PP_Warped_Slab_Basics.py
"""

import NemAll_Python_Geometry as AllplanGeo
import GeometryValidate as GeometryValidate
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_Reinforcement as AllplanReinf
import NemAll_Python_Utility as AllplanUtil
import NemAll_Python_IFW_ElementAdapter as AllplanElementAdapter
from BuildingElementParameterListUtil import BuildingElementParameterListUtil as ParameterListUtil
import GeometryValidate as GeometryValidate

from StdReinfShapeBuilder.ConcreteCoverProperties import ConcreteCoverProperties
from StdReinfShapeBuilder.ReinforcementShapeProperties import ReinforcementShapeProperties
from StdReinfShapeBuilder.RotationAngles import RotationAngles
from StdReinfShapeBuilder.BarShapePlacementUtil import BarShapePlacementUtil
import StdReinfShapeBuilder.LinearBarPlacementBuilder as LinearBarBuilder
import StdReinfShapeBuilder.DoubleTeeBeamReinfShapeBuilder as DoubleTeeBeamShapeBuilder
import StdReinfShapeBuilder.BarShapePlacementUtil as BarUtil
import StdReinfShapeBuilder.MeshPlacementBuilder as MeshPlacementBuilder
from StdReinfShapeBuilder.LinearBarPlacementBuilder import StartEndPlacementRule  

from  .PP_Interpret_Basics import Select_Basics
from  .PP_Interpret_Basics import Transform_Basics
from  .PP_Interpret_Basics import PP_Interpret_Util
from  .PP_Interpret_Basics import Select_Elements
from  .PP_Interpret_Basics import Model_Body

import math

class Warped_Slab_Fixtures:
    def create_fixtures(self, build_ele_list, idx = 3):
        """
        Create the fixtures in the geometry

        Args:
            build_ele:  the building element.
        """
        # right from PL1
        fixture_para_list_right = [["RightConnectionFixture","RightConnections", 90.],["LeftConnectionFixture", "LeftConnections", -90.],["LifterFixture","Lifters", 90.],["StemBearingFixture","StemBearingStart", -90.],["StemBearingFixture","StemBearingEnd", 90.]]
        # left from PL1
        fixture_para_list_left = [["RightConnectionFixture","RightConnections", -90.],["LeftConnectionFixture", "LeftConnections", 90.],["LifterFixture","Lifters", 90.],["StemBearingFixture","StemBearingStart", -90.],["StemBearingFixture","StemBearingEnd", 90.]]
 
        self.fixturerotationanglex = 0.
        self.fixturerotationangley = 0.

        direction = eval("build_ele_list[" + str(int(idx)) + "].BaseLineDirection.value")
        if direction == 1:
          fixture_para_list = fixture_para_list_right
        else:
          fixture_para_list = fixture_para_list_left
 
        self.fixturerotationanglex = 0.
        self.fixturerotationangley = 0.

        for _ in fixture_para_list:
            fixture = eval("build_ele_list[" + str(int(idx)) + "]." + _[0] + ".value")
            fixture_ref_list =  AllplanGeo.Matrix3DList()

            for indx in range(1, len(_), 2):
                fixture_point =  []
                fixture_point = eval("build_ele_list[" + str(int(idx)) + "]." + _[indx] + ".value")
                self.fixturerotationanglez =  _[indx + 1] 

                #----------------- point fixture
                for __ in fixture_point:
                    #placement_mat - rotation
                    placement_mat = RotationAngles(self.fixturerotationanglex,
                                                    self.fixturerotationangley,
                                                    self.fixturerotationanglez).get_rotation_matrix()
                    #placement_mat - scaling
                    placement_mat.Scaling(self.fixturescalex, self.fixturescaley, self.fixturescalez)  

                    #placement_mat - translation
                    placement_mat.Translate(AllplanGeo.Vector3D(  __.X , __.Y , __.Z ))

                    fixture_ref_list.append(placement_mat)

            lib_ele_prop = AllplanBasisElements.LibraryElementProperties(fixture.GetPath(), fixture.GetGroup(), fixture.GetElement(),
                                                                            AllplanBasisElements.LibraryElementType.eFixture, fixture_ref_list)

            self.m_model_ele_list.append(AllplanBasisElements.LibraryElement(lib_ele_prop))

        return self.m_model_ele_list


class Warped_Slab_Basics:
    def alloc_warped_slabs_fixture_values(self):
        """
        allocation warped slabs fixture values
        """              
        #------------------ calculate the geometrie parameter
        self.fixturescalex = 1.
        self.fixturescaley = 1.
        self.fixturescalez = 1.
        self.fixturerotationanglex = 0.
        self.fixturerotationangley = 0.
        self.fixturerotationanglez = 0.


    def alloc_warped_slabs_geo_values(self, build_ele_list, idx = 0):
        """
        allocation warped slabs geo values
        """              
        #------------------ calculate the geometrie parameter
        build_ele = build_ele_list[idx]
        self.overall_length     = build_ele.OverallLengthFromPlacement.value
        self.overall_width      = build_ele.OverallWidth.value
        self.flange_depth       = build_ele.FlangeDepth.value
        self.left_flange_width  = build_ele.LeftFlangeWidth.value
        self.right_flange_width = build_ele.RightFlangeWidth.value

        #for subtraction-body - reccess
        self.overall_depth      = build_ele.OverallDepth.value

        self.warp_angle = 0.

        self.fillet_2_chamfer   = build_ele.Fillet2Chamfer.value

    def alloc_warped_slabs_geo_values_recess(self, idx = 0):
        """
        allocation warped slabs geo values - recess
        corner-nr. in anticlockwise direction
        """              
        #------------------ calculate the geometrie parameter
        build_ele = self.build_ele_list[idx]

        recess_list_exist  = [0] * 4
        recess_list_values = [0] * 8

        direction = eval("self.build_ele_list[" + str(int(idx)) + "].BaseLineDirection.value")

        if direction == 1:
            if build_ele.RecessLengthStartRight.value > 0.0 and build_ele.RecessWidthStartRight.value > 0.0:
                recess_list_exist[0]  = 1
                recess_list_values[0] = build_ele.RecessLengthStartRight.value
                recess_list_values[1] = build_ele.RecessWidthStartRight.value

            if build_ele.RecessLengthStartLeft.value > 0.0 and build_ele.RecessWidthStartLeft.value > 0.0:
                recess_list_exist[1]  = 1
                recess_list_values[2] = build_ele.RecessLengthStartLeft.value
                recess_list_values[3] = build_ele.RecessWidthStartLeft.value

            if build_ele.RecessLengthEndLeft.value > 0.0 and build_ele.RecessWidthEndLeft.value > 0.0:
                recess_list_exist[2]  = 1
                recess_list_values[4] = build_ele.RecessLengthEndLeft.value
                recess_list_values[5] = build_ele.RecessWidthEndLeft.value

            if build_ele.RecessLengthEndRight.value > 0.0 and build_ele.RecessWidthEndRight.value > 0.0:
                recess_list_exist[3]  = 1
                recess_list_values[6] = build_ele.RecessLengthEndRight.value
                recess_list_values[7] = build_ele.RecessWidthEndRight.value
        else:
            if build_ele.RecessLengthStartLeft.value > 0.0 and build_ele.RecessWidthStartLeft.value > 0.0:
                recess_list_exist[0]  = 1
                recess_list_values[0] = build_ele.RecessLengthStartLeft.value
                recess_list_values[1] = build_ele.RecessWidthStartLeft.value
            if build_ele.RecessLengthStartRight.value > 0.0 and build_ele.RecessWidthStartRight.value > 0.0:
                recess_list_exist[1]  = 1
                recess_list_values[2] = build_ele.RecessLengthStartRight.value
                recess_list_values[3] = build_ele.RecessWidthStartRight.value
            if build_ele.RecessLengthEndRight.value > 0.0 and build_ele.RecessWidthEndRight.value > 0.0:
                recess_list_exist[2]  = 1
                recess_list_values[4] = build_ele.RecessLengthEndRight.value
                recess_list_values[5] = build_ele.RecessWidthEndRight.value
            if build_ele.RecessLengthEndLeft.value > 0.0 and build_ele.RecessWidthEndLeft.value > 0.0:
                recess_list_exist[3]  = 1
                recess_list_values[6] = build_ele.RecessLengthEndLeft.value
                recess_list_values[7] = build_ele.RecessWidthEndLeft.value

        return recess_list_exist, recess_list_values


    def alloc_warped_slabs_geo_values_notch(self, idx = 0):
        """
        allocation warped slabs geo values - notch
        corner-nr. in anticlockwise direction
        #------------------ calculate the geometrie parameter
        """   
        build_ele = self.build_ele_list[idx]

        notch_list_exist  = [0] * 4
        notch_list_values = [0] * 16 #width, height, chamfer, offset per site

        direction = eval("self.build_ele_list[" + str(int(idx)) + "].BaseLineDirection.value")

        if direction == 1:
            if build_ele.StemNotchWidthStartRight.value > 0.0 and build_ele.StemNotchHeightStartRight.value > 0.0:
                notch_list_exist[0]  = 1
                notch_list_values[0] = build_ele.StemNotchWidthStartRight.value
                notch_list_values[1] = build_ele.StemNotchHeightStartRight.value
                notch_list_values[2] = build_ele.StemNotchChamferStartRight.value
                notch_list_values[3] = build_ele.StemNotchOffsetStartRight.value

            if build_ele.StemNotchWidthStartLeft.value > 0.0 and build_ele.StemNotchHeightStartLeft.value > 0.0:
                notch_list_exist[1]  = 1
                notch_list_values[4] = build_ele.StemNotchWidthStartLeft.value
                notch_list_values[5] = build_ele.StemNotchHeightStartLeft.value
                notch_list_values[6] = build_ele.StemNotchChamferStartLeft.value
                notch_list_values[7] = build_ele.StemNotchOffsetStartLeft.value

            if build_ele.StemNotchWidthEndLeft.value > 0.0 and build_ele.StemNotchHeightEndLeft.value > 0.0:
                notch_list_exist[2]   = 1
                notch_list_values[8]  = build_ele.StemNotchWidthEndLeft.value
                notch_list_values[9]  = build_ele.StemNotchHeightEndLeft.value
                notch_list_values[10] = build_ele.StemNotchChamferEndLeft.value
                notch_list_values[11] = build_ele.StemNotchOffsetEndLeft.value

            if build_ele.StemNotchWidthEndRight.value > 0.0 and build_ele.StemNotchHeightEndRight.value > 0.0:
                notch_list_exist[3]   = 1
                notch_list_values[12] = build_ele.StemNotchWidthEndRight.value
                notch_list_values[13] = build_ele.StemNotchHeightEndRight.value
                notch_list_values[14] = build_ele.StemNotchChamferEndRight.value
                notch_list_values[15] = build_ele.StemNotchOffsetEndRight.value


        else:
            if build_ele.StemNotchWidthStartLeft.value > 0.0 and build_ele.StemNotchHeightStartLeft.value > 0.0:
                notch_list_exist[0]  = 1
                notch_list_values[0] = build_ele.StemNotchWidthStartLeft.value
                notch_list_values[1] = build_ele.StemNotchHeightStartLeft.value
                notch_list_values[2] = build_ele.StemNotchChamferStartLeft.value
                notch_list_values[3] = build_ele.StemNotchOffsetStartLeft.value

            if build_ele.StemNotchWidthStartRight.value > 0.0 and build_ele.StemNotchHeightStartRight.value > 0.0:
                notch_list_exist[1]  = 1
                notch_list_values[4] = build_ele.StemNotchWidthStartRight.value
                notch_list_values[5] = build_ele.StemNotchHeightStartRight.value
                notch_list_values[6] = build_ele.StemNotchChamferStartRight.value
                notch_list_values[7] = build_ele.StemNotchOffsetStartRight.value

            if build_ele.StemNotchWidthEndRight.value > 0.0 and build_ele.StemNotchHeightEndRight.value > 0.0:
                notch_list_exist[2]   = 1
                notch_list_values[8]  = build_ele.StemNotchWidthEndRight.value
                notch_list_values[9]  = build_ele.StemNotchHeightEndRight.value
                notch_list_values[10] = build_ele.StemNotchChamferEndRight.value
                notch_list_values[11] = build_ele.StemNotchOffsetEndRight.value

            if build_ele.StemNotchWidthEndLeft.value > 0.0 and build_ele.StemNotchHeightEndLeft.value > 0.0:
                notch_list_exist[3]   = 1
                notch_list_values[12] = build_ele.StemNotchWidthEndLeft.value
                notch_list_values[13] = build_ele.StemNotchHeightEndLeft.value
                notch_list_values[14] = build_ele.StemNotchChamferEndLeft.value
                notch_list_values[15] = build_ele.StemNotchOffsetEndLeft.value

        return notch_list_exist, notch_list_values


    def create_unwarped_slab_recess(self, indx, model):
        """
        create the recesses in unwarped slabs
        """
        #calculate the recess parameter   
        recess_list_exist, recess_list_values = Warped_Slab_Basics.alloc_warped_slabs_geo_values_recess(self, indx)

        recess_exist = 0
        for idx in range(0, 4):# durchlauf ecke.1-4
            if recess_list_exist[idx] == 1:
                point1 = AllplanGeo.Point3D(0, 0, 0) 
                if idx == 0:
                    point2 = AllplanGeo.Point3D(recess_list_values [idx + 1],recess_list_values [idx], self.overall_depth + self.height)
                    recess_cuboid = AllplanGeo.Polyhedron3D.CreateCuboid(point1, point2)
                    recess_cuboid = AllplanGeo.Move( recess_cuboid, AllplanGeo.Vector3D(0,self.overall_width - recess_list_values [idx], - self.overall_depth) )
                elif idx == 1:
                    point2 = AllplanGeo.Point3D(recess_list_values [idx + 2],recess_list_values [idx + 1], self.overall_depth + self.height)
                    recess_cuboid = AllplanGeo.Polyhedron3D.CreateCuboid(point1, point2)
                    recess_cuboid = AllplanGeo.Move( recess_cuboid, AllplanGeo.Vector3D(0,  0, - self.overall_depth) )
                elif idx == 2:
                    point2 = AllplanGeo.Point3D(recess_list_values [idx + 3],recess_list_values [idx + 2], self.overall_depth + self.height)
                    recess_cuboid = AllplanGeo.Polyhedron3D.CreateCuboid(point1, point2)
                    recess_cuboid = AllplanGeo.Move( recess_cuboid, AllplanGeo.Vector3D(self.overall_length - recess_list_values [idx + 3],0 , - self.overall_depth) )
                elif idx == 3:
                    point2 = AllplanGeo.Point3D(recess_list_values [idx + 4],recess_list_values [idx + 3], self.overall_depth + self.height)
                    recess_cuboid = AllplanGeo.Polyhedron3D.CreateCuboid(point1, point2)
                    recess_cuboid = AllplanGeo.Move( recess_cuboid, AllplanGeo.Vector3D(self.overall_length - recess_list_values [idx + 4],self.overall_width - recess_list_values [idx + 3] , - self.overall_depth) )

                #brep3d ?
                if self.switch_brep3d_polyhedron  == 1:
                    err, recess_cuboid = AllplanGeo.CreateBRep3D(recess_cuboid)

                err, model = AllplanGeo.MakeSubtraction(model, recess_cuboid)

        # if recess exist --> sum > 0
        recess_exist = sum(recess_list_exist)

        return model, recess_exist, recess_list_exist, recess_list_values
     

    def create_profile_doubleteebeam(self, build_ele_list, idx = 0):
        """
        create the profile for the doubleteebeam

        Args:
            build_ele:  the building element.
        """
        build_ele = build_ele_list[idx]


        flange_depth    = build_ele.FlangeDepth.value
        stem_top_width  = build_ele.StemTopWidth.value
        stem_base_width = build_ele.StemBaseWidth.value
        depth           = build_ele.OverallDepth.value


        #----------------- left stem points

        flange_top_left      = AllplanGeo.Point3D()
        left_flange_base     = flange_top_left + AllplanGeo.Point3D(build_ele.FlangeDraft.value, -flange_depth, 0)
        left_stem_top_left   = flange_top_left + AllplanGeo.Point3D(build_ele.LeftFlangeWidth.value - stem_top_width / 2, -flange_depth, 0)
        left_stem_top_right  = left_stem_top_left + AllplanGeo.Point3D(stem_top_width, 0, 0)
        left_stem_base_left  = flange_top_left + AllplanGeo.Point3D(build_ele.LeftFlangeWidth.value - stem_base_width / 2, - depth, 0)
        left_stem_base_right = left_stem_base_left + AllplanGeo.Point3D(stem_base_width, 0, 0)


        #----------------- right stem points

        flange_top_right      = AllplanGeo.Point3D(self.overall_width, 0,0)
        flange_base_right     = flange_top_right - AllplanGeo.Point3D(build_ele.FlangeDraft.value, flange_depth, 0)
        right_stem_top_right  = flange_top_right - AllplanGeo.Point3D(build_ele.RightFlangeWidth.value - stem_top_width / 2, flange_depth, 0)
        right_stem_top_left   = right_stem_top_right - AllplanGeo.Point3D(stem_top_width, 0, 0)
        right_stem_base_right = flange_top_right - AllplanGeo.Point3D(build_ele.RightFlangeWidth.value - stem_base_width / 2, depth, 0)
        right_stem_base_left  = right_stem_base_right - AllplanGeo.Point3D(stem_base_width, 0, 0)


        #----------------- profile lines

        top_line               = AllplanGeo.Line3D(flange_top_left, flange_top_right)
        right_flange_line      = AllplanGeo.Line3D(flange_top_right, flange_base_right)
        right_flange_base_line = AllplanGeo.Line3D(flange_base_right, right_stem_top_right)
        right_stem_right_line  = AllplanGeo.Line3D(right_stem_top_right, right_stem_base_right)
        right_stem_base_line   = AllplanGeo.Line3D(right_stem_base_right, right_stem_base_left)
        right_stem_left_line   = AllplanGeo.Line3D(right_stem_base_left, right_stem_top_left)
        flange_base_line       = AllplanGeo.Line3D(right_stem_top_left, left_stem_top_right)
        left_stem_right_line   = AllplanGeo.Line3D(left_stem_top_right, left_stem_base_right)
        left_stem_base_line    = AllplanGeo.Line3D(left_stem_base_right, left_stem_base_left)
        left_stem_left_line    = AllplanGeo.Line3D(left_stem_base_left, left_stem_top_left)
        left_flange_base_line  = AllplanGeo.Line3D(left_stem_top_left, left_flange_base)
        left_flange_line       = AllplanGeo.Line3D(left_flange_base, flange_top_left)
          
        #----------------- local function for the fillet creation

        path = []
        stem_left_path = []
        stem_right_path = []

        def create_fillet(self, line1, line2, radius, stem_pos_path = 0):
            # stem_pos_path = 0 nicht speichern,-1-linkes stemprofil, + 1 rechtes stemprofil
            if not radius:
                if AllplanGeo.CalcLength(line1):
                    path.append(line1)

                    create_stem_profile_line(line1, line2, stem_pos_path, stem_left_path, stem_right_path, False)

                return line2

            err, line1, line2, fillet = AllplanGeo.FilletCalculus3D.Calculate(line1, line2, radius)

            if err:
                if AllplanGeo.CalcLength(line1):
                    path.append(line1)

                    create_stem_profile_line(line1, line2, stem_pos_path, stem_left_path, stem_right_path, False)

                return line2

            if AllplanGeo.CalcLength(line1):
                path.append(line1)

                create_stem_profile_line(line1, line2, stem_pos_path, stem_left_path, stem_right_path, False)
 
            if AllplanGeo.CalcLength(fillet):
                if self.fillet_2_chamfer == False:

                    path.append(fillet)

                    if stem_pos_path > 0:
                        stem_right_path.append(fillet)
                    elif stem_pos_path < 0:
                        stem_left_path.append(fillet)
                                         
                else:
                    
                    startpoint = AllplanGeo.Arc3D.GetStartPoint(fillet)
                    endpoint = AllplanGeo.Arc3D.GetEndPoint(fillet)
                    line1 = AllplanGeo.Line3D(startpoint,endpoint)
                    path.append(line1)

                    create_stem_profile_line(line1, line2, stem_pos_path, stem_left_path, stem_right_path, False)

            return line2

        #----------------- local function for the chamfer creation

        def create_chamfer(line1, line2, chamfer, right_dir, top_dir, stem_pos_path = 0):
            ref_pnt = line2.StartPoint

            dist1 = chamfer if right_dir else -chamfer
            dist2 = chamfer if top_dir  else -chamfer

            chamfer_line = AllplanGeo.Line3D(ref_pnt + AllplanGeo.Point3D(dist1, 0, 0),
                                             ref_pnt + AllplanGeo.Point3D(0, dist2, 0))

            found, intersect_pnt = AllplanGeo.IntersectionCalculusEx(line1, chamfer_line)

            if found:
                line1.EndPoint = intersect_pnt

            found, intersect_pnt = AllplanGeo.IntersectionCalculusEx(line2, chamfer_line)

            if found:
                line2.StartPoint = intersect_pnt

            path.extend([line1, AllplanGeo.Line3D(line1.EndPoint, line2.StartPoint)])

            create_stem_profile_line(line1, line2, stem_pos_path, stem_left_path, stem_right_path, True)

            return line2


        def create_stem_profile_line(line1, line2, stem_pos_path, stem_left_path, stem_right_path, is_chamfer):
            if is_chamfer:
                #chamfer
                if stem_pos_path > 0:
                    stem_right_path.extend([line1, AllplanGeo.Line3D(line1.EndPoint, line2.StartPoint)])
                elif stem_pos_path < 0:
                    stem_left_path.extend([line1, AllplanGeo.Line3D(line1.EndPoint, line2.StartPoint)])
            else:
                #fillet
                if stem_pos_path > 0:
                    stem_right_path.append(line1)
                elif stem_pos_path < 0:
                    stem_left_path.append(line1)

            return

        #----------------- create the final profile

        flange_top_fillet  = 0.
        flange_base_fillet = 0.
        flange_chamfer     = 0.
        stem_top_fillet    = 0.
        stem_base_fillet   = 0.
        stem_top_chamfer   = 0.
        stem_base_chamfer  = 0.
        #create reinforcement profile
        right_flange_line      = create_fillet(self, top_line, right_flange_line, flange_top_fillet)

        right_flange_base_line = create_fillet(self, right_flange_line, right_flange_base_line, flange_base_fillet)

        right_stem_right_line  = create_fillet(self, right_flange_base_line, right_stem_right_line, stem_top_fillet)
                                 
        right_stem_base_line   = create_fillet(self, right_stem_right_line, right_stem_base_line, stem_base_fillet) 

        right_stem_left_line   = create_fillet(self, right_stem_base_line, right_stem_left_line, stem_base_fillet) 

        flange_base_line       = create_fillet(self, right_stem_left_line, flange_base_line, stem_top_fillet) 

        left_stem_right_line   = create_fillet(self, flange_base_line, left_stem_right_line, stem_top_fillet) 

        left_stem_base_line    = create_fillet(self, left_stem_right_line, left_stem_base_line, stem_base_fillet) 

        left_stem_left_line    = create_fillet(self, left_stem_base_line, left_stem_left_line, stem_base_fillet) 

        left_flange_base_line  = create_fillet(self, left_stem_left_line, left_flange_base_line, stem_top_fillet) 

        left_flange_line       = create_fillet(self, left_flange_base_line, left_flange_line, flange_base_fillet) 

        top_line               = create_fillet(self, left_flange_line, path[0], flange_top_fillet)

        path[0] = top_line

        self.profile_reinf = AllplanGeo.Path3D()

        for path_ele in path:
            self.profile_reinf += path_ele


        # create gemetry profile:chamfer-fillet
        #----------------- profile lines

        top_line               = AllplanGeo.Line3D(flange_top_left, flange_top_right)
        right_flange_line      = AllplanGeo.Line3D(flange_top_right, flange_base_right)
        right_flange_base_line = AllplanGeo.Line3D(flange_base_right, right_stem_top_right)
        right_stem_right_line  = AllplanGeo.Line3D(right_stem_top_right, right_stem_base_right)
        right_stem_base_line   = AllplanGeo.Line3D(right_stem_base_right, right_stem_base_left)
        right_stem_left_line   = AllplanGeo.Line3D(right_stem_base_left, right_stem_top_left)
        flange_base_line       = AllplanGeo.Line3D(right_stem_top_left, left_stem_top_right)
        left_stem_right_line   = AllplanGeo.Line3D(left_stem_top_right, left_stem_base_right)
        left_stem_base_line    = AllplanGeo.Line3D(left_stem_base_right, left_stem_base_left)
        left_stem_left_line    = AllplanGeo.Line3D(left_stem_base_left, left_stem_top_left)
        left_flange_base_line  = AllplanGeo.Line3D(left_stem_top_left, left_flange_base)
        left_flange_line       = AllplanGeo.Line3D(left_flange_base, flange_top_left)

        flange_top_fillet  = build_ele.FlangeTopFillet.value
        flange_base_fillet = build_ele.FlangeBaseFillet.value
        flange_chamfer     = build_ele.FlangeChamfer.value
        stem_top_fillet    = build_ele.StemTopFillet.value
        stem_base_fillet   = build_ele.StemBaseFillet.value
        stem_top_chamfer   = build_ele.StemTopChamfer.value
        stem_base_chamfer  = build_ele.StemBaseChamfer.value


        path = []
        stem_left_path = []
        stem_right_path = []
        right_flange_line      = create_fillet(self, top_line, right_flange_line, flange_top_fillet)

        right_flange_base_line = create_fillet(self, right_flange_line, right_flange_base_line, flange_base_fillet) if not flange_chamfer else \
                                 create_chamfer(right_flange_line, right_flange_base_line, flange_chamfer, False, True)

        right_stem_right_line  = create_fillet(self, right_flange_base_line, right_stem_right_line, stem_top_fillet, 1) if not stem_top_chamfer else \
                                 create_chamfer(right_flange_base_line, right_stem_right_line, stem_top_chamfer, True, False, 1)

        right_stem_base_line   = create_fillet(self, right_stem_right_line, right_stem_base_line, stem_base_fillet, 1) if not stem_base_chamfer else \
                                 create_chamfer(right_stem_right_line, right_stem_base_line, stem_base_chamfer, False, True, 1)

        right_stem_left_line   = create_fillet(self, right_stem_base_line, right_stem_left_line, stem_base_fillet, 1) if not stem_base_chamfer else \
                                 create_chamfer(right_stem_base_line, right_stem_left_line, stem_base_chamfer, True, True, 1)

        flange_base_line       = create_fillet(self, right_stem_left_line, flange_base_line, stem_top_fillet, 1) if not stem_top_chamfer else \
                                 create_chamfer(right_stem_left_line, flange_base_line, stem_top_chamfer, False, False, 1)

        left_stem_right_line   = create_fillet(self, flange_base_line, left_stem_right_line, stem_top_fillet, -1) if not stem_top_chamfer else \
                                 create_chamfer(flange_base_line, left_stem_right_line, stem_top_chamfer, True, False, -1)

        left_stem_base_line    = create_fillet(self, left_stem_right_line, left_stem_base_line, stem_base_fillet, -1) if not stem_base_chamfer else \
                                 create_chamfer(left_stem_right_line, left_stem_base_line, stem_base_chamfer, False, True, -1)

        left_stem_left_line    = create_fillet(self, left_stem_base_line, left_stem_left_line, stem_base_fillet, -1) if not stem_base_chamfer else \
                                 create_chamfer(left_stem_base_line, left_stem_left_line, stem_base_chamfer, True, True, -1)

        left_flange_base_line  = create_fillet(self, left_stem_left_line, left_flange_base_line, stem_top_fillet, -1) if not stem_top_chamfer else \
                                 create_chamfer(left_stem_left_line, left_flange_base_line, stem_top_chamfer, False, False, -1)

        left_flange_line       = create_fillet(self, left_flange_base_line, left_flange_line, flange_base_fillet) if not flange_chamfer else \
                                 create_chamfer(left_flange_base_line, left_flange_line, flange_chamfer, True, True)

        top_line               = create_fillet(self, left_flange_line, path[0], flange_top_fillet)

        path[0] = top_line

        self.profile_start = AllplanGeo.Path3D()

        for path_ele in path:
            self.profile_start += path_ele

        #stem-profiles. close profile
        #left
        last_point_start = AllplanGeo.Point3D(stem_left_path[-1].GetEndPoint())
        last_poind_end = AllplanGeo.Point3D(stem_left_path[0].GetEndPoint())
        stem_left_path[0].SetStartPoint(AllplanGeo.Point3D(last_point_start))
        stem_left_path[0].SetEndPoint(AllplanGeo.Point3D(last_poind_end))

        self.stem_left_profile = AllplanGeo.Path3D()

        for path_ele in stem_left_path:
            self.stem_left_profile += path_ele

        #right
        last_point_start = AllplanGeo.Point3D(stem_right_path[-1].GetEndPoint())
        last_poind_end = AllplanGeo.Point3D(stem_right_path[0].GetEndPoint())
        stem_right_path[0].SetStartPoint(AllplanGeo.Point3D(last_point_start))
        stem_right_path[0].SetEndPoint(AllplanGeo.Point3D(last_poind_end))

        self.stem_right_profile = AllplanGeo.Path3D()

        for path_ele in stem_right_path:
            self.stem_right_profile += path_ele



    def create_unwarped_slab_model(self):
        """
        create the unwarped slab model
        """
        # create start profile
        start_profile = AllplanGeo.Path3D(self.profile_start)

        if self.fillet_2_chamfer == True:   #create polyhedron
            self.switch_brep3d_polyhedron = 0

        #move 2 referenzpoint/centre line
        trans_mat = AllplanGeo.Matrix3D()
        trans_mat.Translate(AllplanGeo.Vector3D( 0. , 0., 0. ))
        trans_profile_start = AllplanGeo.Transform(start_profile, trans_mat)

        # transform path3d_2_polyline3d
        if self.switch_brep3d_polyhedron == 0:
            #----------------- create Path3D --> Polgygon3D
            trans_profile_start_poly_line = AllplanGeo.Path3D.DefinitionPoints(trans_profile_start) #Polyline3D
            start_pnt = AllplanGeo.Path3D.FirstDefinitionPoint(trans_profile_start)
            trans_profile_start_poly_gon = AllplanGeo.Polygon3D()
            lk = 0
            for elem in trans_profile_start_poly_line:
                trans_profile_start_poly_gon += elem
                lk += 1
                if lk == AllplanGeo.Polyline3D.LineCount(trans_profile_start_poly_line):
                    trans_profile_start_poly_gon += start_pnt
                    break
        else: #brep
            # move 2 centre line
            trans_mat = AllplanGeo.Matrix3D()
            trans_mat.Translate(AllplanGeo.Vector3D( 0. , 0., self.overall_length ))
            trans_profile_end = AllplanGeo.Transform(trans_profile_start, trans_mat)
                        
        #----------------- create double tee beam volume
        if self.switch_brep3d_polyhedron == 0: 
            # create end_polygon
            trans_mat = AllplanGeo.Matrix3D()
            trans_mat.Translate(AllplanGeo.Vector3D( 0., 0., self.overall_length ))
            trans_profile_end_poly_gon = AllplanGeo.Transform(trans_profile_start_poly_gon, trans_mat)
            print("CreatePolyhedron") 
            err, beam = AllplanGeo.CreatePolyhedron(trans_profile_start_poly_gon, trans_profile_end_poly_gon)
        else:
            print("CreateLoftedBRep3D") 
            err, beam = AllplanGeo.CreateLoftedBRep3D([trans_profile_start , trans_profile_end], [],
                                                        True, True, False, False)
        if not GeometryValidate.is_valid(beam):
            return False 

        #Originallage unworped PP in x-Richtung   
        beam = AllplanGeo.Transform(beam, self.rot_mat_create)  # ab hier stimmen die z-Werte nicht mehr; Platten in sich gerade, aber Profile nicht komplett horizontal

        return beam

    def create_unwarped_slab_model_stem_offsets(self, beam):
        """
        create the stem-offsets on the unwarped slab model
        """

        for i_ele in range(0,len(self.build_ele_list)):

            if self.build_ele_list[i_ele].element_id == "DoubleTeeBeam1___":
                #select the values

                #speichern für bearing-fixtures
                self.stem_offset_start_left  = self.build_ele_list[i_ele].StemOffsetStartLeft.value
                self.stem_offset_start_right = self.build_ele_list[i_ele].StemOffsetStartRight.value
                self.stem_offset_end_left    = self.build_ele_list[i_ele].StemOffsetEndLeft.value
                self.stem_offset_end_right   = self.build_ele_list[i_ele].StemOffsetEndRight.value

           #     self.overall_length_from_placement = self.build_ele_list[i_ele].OverallLengthFromPlacement.value

                #speichern für stem-notches
                self.stem_top_width         = self.build_ele_list[i_ele].StemTopWidth.value
                self.base_line_direction    = self.build_ele_list[i_ele].BaseLineDirection.value
                #Belegung vorhanden?
                if self.stem_offset_start_left == 0. and self.stem_offset_start_right == 0. and self.stem_offset_end_left == 0. and self.stem_offset_end_right == 0. :
                    return  False, beam

                #werte > 0 abzug < 0 zuaddieren
                # für links / für rechts
                err = True

                # span direction
                if self.build_ele_list[i_ele].BaseLineDirection.value > 0: #<!-- PL2 right from PL1: +1; PL2 left from PL1: -1 -->
                    #Subtracion - shorter - positive values
                    if self.stem_offset_start_left > 0:
                        err, beam = Warped_Slab_Basics.create_stem_offset_complete_body(self, beam, self.stem_left_profile, self.stem_offset_start_left, False) 
                                          
                    if self.stem_offset_start_right > 0:  
                        err, beam = Warped_Slab_Basics.create_stem_offset_complete_body(self, beam, self.stem_right_profile, self.stem_offset_start_right, False)
                                              
                    if self.stem_offset_end_left > 0:    
                        err, beam = Warped_Slab_Basics.create_stem_offset_complete_body(self, beam, self.stem_left_profile, self.stem_offset_end_left, False, self.overall_length - self.stem_offset_end_left)
                                                                                               
                    if self.stem_offset_end_right > 0:   
                        err, beam = Warped_Slab_Basics.create_stem_offset_complete_body(self, beam, self.stem_right_profile, self.stem_offset_end_right, False, self.overall_length - self.stem_offset_end_right)
                                            
                    #Addition-longer-negaitve values
                    if self.stem_offset_start_left < 0:
                        err, beam = Warped_Slab_Basics.create_stem_offset_complete_body(self, beam, self.stem_left_profile, self.stem_offset_start_left, True)
                           
                    if self.stem_offset_start_right < 0:
                        err, beam = Warped_Slab_Basics.create_stem_offset_complete_body(self, beam, self.stem_right_profile, self.stem_offset_start_right, True)                
                           
                    if self.stem_offset_end_left < 0:      
                        err, beam = Warped_Slab_Basics.create_stem_offset_complete_body(self, beam, self.stem_left_profile, self.stem_offset_end_left, True, self.overall_length - self.stem_offset_end_left)
                                                       
                    if self.stem_offset_end_right < 0:    
                        err, beam = Warped_Slab_Basics.create_stem_offset_complete_body(self, beam, self.stem_right_profile, self.stem_offset_end_right, True, self.overall_length - self.stem_offset_end_right)

                else: 
                    #Subtracion - shorter - positive values
                    if self.stem_offset_start_left > 0:
                        err, beam = Warped_Slab_Basics.create_stem_offset_complete_body(self, beam, self.stem_right_profile, self.stem_offset_start_left, False) 
                                          
                    if self.stem_offset_start_right > 0:  
                        err, beam = Warped_Slab_Basics.create_stem_offset_complete_body(self, beam, self.stem_left_profile, self.stem_offset_start_right, False)
                                              
                    if self.stem_offset_end_left > 0:    
                        err, beam = Warped_Slab_Basics.create_stem_offset_complete_body(self, beam, self.stem_right_profile, self.stem_offset_end_left, False, self.overall_length - self.stem_offset_end_left)
                                                                                               
                    if self.stem_offset_end_right > 0:   
                        err, beam = Warped_Slab_Basics.create_stem_offset_complete_body(self, beam, self.stem_left_profile, self.stem_offset_end_right, False, self.overall_length - self.stem_offset_end_right)
                                            
                    #Addition-longer-negaitve values
                    if self.stem_offset_start_left < 0:
                        err, beam = Warped_Slab_Basics.create_stem_offset_complete_body(self, beam, self.stem_right_profile, self.stem_offset_start_left, True)
                           
                    if self.stem_offset_start_right < 0:
                        err, beam = Warped_Slab_Basics.create_stem_offset_complete_body(self, beam, self.stem_left_profile, self.stem_offset_start_right, True)                
                           
                    if self.stem_offset_end_left < 0:      
                        err, beam = Warped_Slab_Basics.create_stem_offset_complete_body(self, beam, self.stem_right_profile, self.stem_offset_end_left, True, self.overall_length - self.stem_offset_end_left)
                                                       
                    if self.stem_offset_end_right < 0:    
                        err, beam = Warped_Slab_Basics.create_stem_offset_complete_body(self, beam, self.stem_left_profile, self.stem_offset_end_right, True, self.overall_length - self.stem_offset_end_right)
                                                        
        return  err, beam


    def create_stem_offset_polyhedron(self, stem_profile, stem_offset, offset_x = 0.):
        """
        create the stem offset body as polyhedron
        """
        #----------------- create Path3D --> Polgygon3D
        start_polygon_right = Transform_Basics.path3d_2_polygon3d(stem_profile)

        #----------------- create path                          
        path = Warped_Slab_Basics.set_stem_offset_path(stem_offset)

        #----------------- create the polyhedron
        err, polyhedron = AllplanGeo.CreatePolyhedron(start_polygon_right, path)

        return polyhedron


    def create_stem_offset_brep3d(self, stem_profile, stem_offset, offset_x = 0.):
        """
        create the stem offset body as brep3d
        """
        trans_mat = AllplanGeo.Matrix3D()
        trans_mat.Translate(AllplanGeo.Vector3D( 0. , 0., 0. ))
        brep_start_profile = AllplanGeo.Transform(stem_profile, trans_mat)

        trans_mat = AllplanGeo.Matrix3D()
        trans_mat.Translate(AllplanGeo.Vector3D( 0., 0.,stem_offset))
        brep_end_profile = AllplanGeo.Transform(brep_start_profile, trans_mat)

        err, polyhedron = AllplanGeo.CreateLoftedBRep3D([brep_start_profile, brep_end_profile], [],
                                                    True, True, False, False)
        return polyhedron


    def create_unwarped_slab_model_stem_notch(self, indx, model):
        """
        create the stem notch by subtraction body
        """
        #calculate the notch parameter   
        notch_list_exist, notch_list_values = Warped_Slab_Basics.alloc_warped_slabs_geo_values_notch(self, indx)

        #Belegung vorhanden?
        # if notch exist --> sum > 0
        notch_exist = sum(notch_list_exist)
        if notch_exist == 0:
            return model, notch_exist, notch_list_exist, notch_list_values

        def create_notch(self, notch_list_values, idx):
            #create subtraction-notch by 2 points
            point1 = AllplanGeo.Point3D(0, 0, 0) 
            point2 = AllplanGeo.Point3D(notch_list_values [idx * 4 ], self.stem_top_width, notch_list_values [idx * 4 + 1])
            notch_cuboid = AllplanGeo.Polyhedron3D.CreateCuboid(point1, point2)

            return notch_cuboid


        def create_offset(notch_cuboid, notch_list_values, idx, use_local_point, body_use_direction, z_plane_dir):
            #cut notch by plane - offsets
            if use_local_point == False:
                plane_refpoint3d = AllplanGeo.Point3D(notch_list_values [idx * 4], 0., 0.)
            else:
                plane_refpoint3d = AllplanGeo.Point3D(0., 0., 0.)

            plane_vec_3d = AllplanGeo.Vector3D(notch_list_values [idx * 4 + 1], 0., notch_list_values [idx * 4 + 3] * z_plane_dir)

            if body_use_direction == 0:
                notch_cuboid = Model_Body.plane_clip_polyhedron(notch_cuboid, plane_refpoint3d, plane_vec_3d, 0)
            else:
                notch_cuboid = Model_Body.plane_clip_polyhedron(notch_cuboid, plane_refpoint3d, plane_vec_3d, 1)

            return notch_cuboid


        def create_chamfer(self, notch_cuboid, notch_list_values, idx, use_local_point, body_use_direction, z_plane_dir):
            #cut notch by plane - chamfer

            #create axis
            axis_refpoint3d = AllplanGeo.Point3D(0., self.stem_top_width / 2., notch_list_values [idx * 4  + 1] )
            axis_vec_3d = AllplanGeo.Vector3D(1000, 0., 0.)

            #create plane
            if use_local_point == False:
                plane_refpoint3d = AllplanGeo.Point3D(notch_list_values [idx * 4] , self.stem_top_width / 2.  , 0.)
            else:
                plane_refpoint3d = AllplanGeo.Point3D(0., 0., 0.)

            plane_vec_3d = AllplanGeo.Vector3D(notch_list_values [idx * 4 + 1], 0., notch_list_values [idx * 4 + 3] * z_plane_dir )

            piercing_point_0 = Transform_Basics.set_points_of_intersection_axis3d_plane3d(axis_refpoint3d, axis_vec_3d, plane_refpoint3d, plane_vec_3d) # Schnittpunkt von OK-Stem-Auflager mit geradem/schrägem vertikalem Abschluss

            #find piercing point
            plane_chamfer_refpoint3d = AllplanGeo.Point3D(piercing_point_0)
            plane_chamfer_refpoint3d.X = plane_chamfer_refpoint3d.X - notch_list_values [idx * 4 + 2] * z_plane_dir
            plane_chamfer_vec_3d = AllplanGeo.Vector3D(1000.,0., 1000. * z_plane_dir )

            # chamfer side
            notch_cuboid = Model_Body.plane_clip_polyhedron(notch_cuboid, plane_chamfer_refpoint3d, plane_chamfer_vec_3d, body_use_direction)

            return notch_cuboid


        for idx in range(0, 4):# durchlauf ecke.1-4

            if notch_list_exist[idx] == 1:

                # span direction
                if self.base_line_direction  > 0: #<!-- PL2 right from PL1: +1; PL2 left from PL1: -1 -->

                    #width, height, chamfer, offset form end of notch
                    if idx == 0:
                        #----------------- create the subtraction notch
                        notch_cuboid = create_notch(self, notch_list_values, idx)

                        #----------------- cut the polyhedron by planes
                        #offset ?
                        if notch_list_values [idx * 4 + 3] > 0.:
                            notch_cuboid = create_offset(notch_cuboid, notch_list_values, idx, False, 0, 1.)

                        #chamfer ?
                        if notch_list_values [idx * 4 + 2] > 0.:
                            notch_cuboid = create_chamfer(self, notch_cuboid, notch_list_values, idx, False, 0, 1.)

                        # move the polyhedron to correkt position
                        notch_cuboid = AllplanGeo.Move(notch_cuboid, AllplanGeo.Vector3D(self.stem_offset_start_right, self.overall_width - self.right_flange_width - self.stem_top_width / 2. ,  - self.overall_depth) )

                        #brep3d ?
                        if self.switch_brep3d_polyhedron  == 1:
                            err, notch_cuboid = AllplanGeo.CreateBRep3D(notch_cuboid)

                        err, model = AllplanGeo.MakeSubtraction(model, notch_cuboid)

                    elif idx == 1:
                        #----------------- create the subtraction notch
                        notch_cuboid = create_notch(self, notch_list_values, idx)

                        #----------------- cut the polyhedron by planes
                        #offset ?
                        if notch_list_values [idx * 4 + 3] > 0.:
                            notch_cuboid = create_offset(notch_cuboid, notch_list_values, idx, False, 0, 1.)

                        #chamfer ?
                        if notch_list_values [idx * 4 + 2] > 0.:
                            notch_cuboid = create_chamfer(self, notch_cuboid, notch_list_values, idx, False, 0, 1.)

                        # move the polyhedron to correkt position
                        notch_cuboid = AllplanGeo.Move(notch_cuboid, AllplanGeo.Vector3D(self.stem_offset_start_left, self.left_flange_width - self.stem_top_width / 2., - self.overall_depth) )

                        #brep3d ?
                        if self.switch_brep3d_polyhedron  == 1:
                            err, notch_cuboid = AllplanGeo.CreateBRep3D(notch_cuboid)

                        err, model = AllplanGeo.MakeSubtraction(model, notch_cuboid)

                    elif idx == 2:
                        #----------------- create the subtraction notch
                        notch_cuboid = create_notch(self, notch_list_values, idx)

                        #----------------- cut the polyhedron by planes
                        #offset ?
                        if notch_list_values [idx * 4 + 3] > 0.:
                            notch_cuboid = create_offset(notch_cuboid, notch_list_values, idx, True, 1, -1)

                       #chamfer ?
                        if notch_list_values [idx * 4 + 2] > 0.:
                            notch_cuboid = create_chamfer(self, notch_cuboid, notch_list_values, idx, True, 1, -1.)
                          
                        # move the polyhedron to correkt position
                        notch_cuboid = AllplanGeo.Move(notch_cuboid, AllplanGeo.Vector3D(self.overall_length - self.stem_offset_end_left - notch_list_values [idx * 4 ],  self.left_flange_width - self.stem_top_width / 2. ,  - self.overall_depth) )

                        #brep3d ?
                        if self.switch_brep3d_polyhedron  == 1:
                            err, notch_cuboid = AllplanGeo.CreateBRep3D(notch_cuboid)

                        err, model = AllplanGeo.MakeSubtraction(model, notch_cuboid)

                    elif idx == 3:
                        #----------------- create the subtraction notch
                        notch_cuboid = create_notch(self, notch_list_values, idx)

                        #----------------- cut the polyhedron by planes
                        #offset ?
                        if notch_list_values [idx * 4 + 3] > 0.:
                            notch_cuboid = create_offset(notch_cuboid, notch_list_values, idx, True, 1, -1.)

                       #chamfer ?
                        if notch_list_values [idx * 4 + 2] > 0.:
                            notch_cuboid = create_chamfer(self, notch_cuboid, notch_list_values, idx, True, 1, -1.)

                        # move the polyhedron to correkt position
                        notch_cuboid = AllplanGeo.Move(notch_cuboid, AllplanGeo.Vector3D(self.overall_length - self.stem_offset_end_right - notch_list_values [idx * 4 ],  self.overall_width - self.right_flange_width - self.stem_top_width / 2. ,  - self.overall_depth) )
 
                        #brep3d ?
                        if self.switch_brep3d_polyhedron  == 1:
                            err, notch_cuboid = AllplanGeo.CreateBRep3D(notch_cuboid)

                        err, model = AllplanGeo.MakeSubtraction(model, notch_cuboid)
                else:
                    if idx == 0:
                        #----------------- create the subtraction notch
                        notch_cuboid = create_notch(self, notch_list_values, idx)

                        #----------------- cut the polyhedron by planes
                        #offset ?
                        if notch_list_values [idx * 4 + 3] > 0.:
                            notch_cuboid = create_offset(notch_cuboid, notch_list_values, idx, False, 0, 1.)

                        #chamfer ?
                        if notch_list_values [idx * 4 + 2] > 0.:
                            notch_cuboid = create_chamfer(self, notch_cuboid, notch_list_values, idx, False, 0, 1.)

                        # move the polyhedron to correkt position
                        notch_cuboid = AllplanGeo.Move(notch_cuboid, AllplanGeo.Vector3D(self.stem_offset_start_left, self.overall_width - self.right_flange_width - self.stem_top_width / 2. ,  - self.overall_depth) )

                        #brep3d ?
                        if self.switch_brep3d_polyhedron  == 1:
                            err, notch_cuboid = AllplanGeo.CreateBRep3D(notch_cuboid)

                        err, model = AllplanGeo.MakeSubtraction(model, notch_cuboid)

                    elif idx == 1:
                        #----------------- create the subtraction notch
                        notch_cuboid = create_notch(self, notch_list_values, idx)

                        #----------------- cut the polyhedron by planes
                        #offset ?
                        if notch_list_values [idx * 4 + 3] > 0.:
                            notch_cuboid = create_offset(notch_cuboid, notch_list_values, idx, False, 0, 1.)

                        #chamfer ?
                        if notch_list_values [idx * 4 + 2] > 0.:
                            notch_cuboid = create_chamfer(self, notch_cuboid, notch_list_values, idx, False, 0, 1.)

                        # move the polyhedron to correkt position
                        notch_cuboid = AllplanGeo.Move(notch_cuboid, AllplanGeo.Vector3D(self.stem_offset_start_right, self.left_flange_width - self.stem_top_width / 2., - self.overall_depth) )

                        #brep3d ?
                        if self.switch_brep3d_polyhedron  == 1:
                            err, notch_cuboid = AllplanGeo.CreateBRep3D(notch_cuboid)

                        err, model = AllplanGeo.MakeSubtraction(model, notch_cuboid)

                    elif idx == 2:
                        #----------------- create the subtraction notch
                        notch_cuboid = create_notch(self, notch_list_values, idx)

                        #----------------- cut the polyhedron by planes
                        #offset ?
                        if notch_list_values [idx * 4 + 3] > 0.:
                            notch_cuboid = create_offset(notch_cuboid, notch_list_values, idx, True, 1, -1.)

                       #chamfer ?
                        if notch_list_values [idx * 4 + 2] > 0.:
                            notch_cuboid = create_chamfer(self, notch_cuboid, notch_list_values, idx, True, 1, -1.)
                         
                        # move the polyhedron to correkt position
                        notch_cuboid = AllplanGeo.Move(notch_cuboid, AllplanGeo.Vector3D(self.overall_length - self.stem_offset_end_right - notch_list_values [idx * 4 ],  self.left_flange_width - self.stem_top_width / 2. ,  - self.overall_depth) )

                        #brep3d ?
                        if self.switch_brep3d_polyhedron  == 1:
                            err, notch_cuboid = AllplanGeo.CreateBRep3D(notch_cuboid)

                        err, model = AllplanGeo.MakeSubtraction(model, notch_cuboid)

                    elif idx == 3:
                        #----------------- create the subtraction notch
                        notch_cuboid = create_notch(self, notch_list_values, idx)

                        #----------------- cut the polyhedron by planes
                        #offset ?
                        if notch_list_values [idx * 4 + 3] > 0.:
                            #----------------- cut the polyhedron by planes
                            notch_cuboid = create_offset(notch_cuboid, notch_list_values, idx, True, 1,-1.)

                       #chamfer ?
                        if notch_list_values [idx * 4 + 2] > 0.:
                            notch_cuboid = create_chamfer(self, notch_cuboid, notch_list_values, idx, True, 1, -1.)
 
                        # move the polyhedron to correkt position
                        notch_cuboid = AllplanGeo.Move(notch_cuboid, AllplanGeo.Vector3D(self.overall_length - self.stem_offset_end_left - notch_list_values [idx * 4 ],  self.overall_width - self.right_flange_width - self.stem_top_width / 2. ,  - self.overall_depth) )
 
                        #brep3d ?
                        if self.switch_brep3d_polyhedron  == 1:
                            err, notch_cuboid = AllplanGeo.CreateBRep3D(notch_cuboid)

                        err, model = AllplanGeo.MakeSubtraction(model, notch_cuboid)
                
                           
        return model, notch_exist, notch_list_exist, notch_list_values


        



    def create_stem_offset_complete_body(self, beam, stem_profile, stem_offset, is_union, offset_x = 0.):
        """
        create the stem offset body as polyhedron
        """
        if self.switch_brep3d_polyhedron == 0: 
            polyhedron = Warped_Slab_Basics.create_stem_offset_polyhedron(self, stem_profile, stem_offset, offset_x)
        else:
            polyhedron = Warped_Slab_Basics.create_stem_offset_brep3d(self, stem_profile, stem_offset, offset_x)

        if not GeometryValidate.is_valid(polyhedron):
            return False 

        #Originallage unwarped PP in x-Richtung   
        polyhedron = AllplanGeo.Transform(polyhedron, self.rot_mat_create)  


  #      rot_mat = RotationAngles(0., 0., 90.).get_rotation_matrix()
  #
  #      polyhedron = AllplanGeo.Transform(polyhedron, rot_mat)  


        # move polyhedron
        polyhedron = AllplanGeo.Move(polyhedron, AllplanGeo.Vector3D(offset_x, 0., 0.))

        if is_union:
            err, beam = AllplanGeo.MakeUnion(beam, polyhedron)
        else:
            err, beam = AllplanGeo.MakeSubtraction(beam, polyhedron)

        return  err, beam


    def set_stem_offset_path(path_line):
        """
        set path for stem_offset-profile
        """
        path = AllplanGeo.Polyline3D()
        path += AllplanGeo.Point3D(0., 0., 0.)
        path += AllplanGeo.Point3D(0., 0., path_line)

        return path


    def create_unwarped_slab_model_wash(self, beam):
        """
        create the washes on the unwarped slab model
        """

        for i_ele in range(0,len(self.build_ele_list)):

            if self.build_ele_list[i_ele].element_id == "DoubleTeeBeam1___":
                #select the values
                beam_number = self.build_ele_list[i_ele].BeamNumber.value

                overall_width = self.build_ele_list[i_ele].OverallWidth.value
                overall_length_from_placement = self.build_ele_list[i_ele].OverallLengthFromPlacement.value

                # save for recesses
                self.height = self.build_ele_list[i_ele].Height.value
                height = self.build_ele_list[i_ele].Height.value

                # no washes
                if height == 0. :
                    return True, beam

                width_left = self.build_ele_list[i_ele].WidthLeft.value
                width_right = self.build_ele_list[i_ele].WidthRight.value
                width_line1 = self.build_ele_list[i_ele].WidthLine1.value
                width_line2 = self.build_ele_list[i_ele].WidthLine2.value

                #offsets: 0-nein / 1-ja
                offset1l_exist = self.build_ele_list[i_ele].Offset1LExist.value 
                offset1r_exist = self.build_ele_list[i_ele].Offset1RExist.value
                offset2l_exist = self.build_ele_list[i_ele].Offset2LExist.value
                offset2r_exist = self.build_ele_list[i_ele].Offset2RExist.value

                offset1l = self.build_ele_list[i_ele].Offset1l.value
                offset1r = self.build_ele_list[i_ele].Offset1r.value
                offset2l = self.build_ele_list[i_ele].Offset2l.value
                offset2r = self.build_ele_list[i_ele].Offset2r.value

                #direction
                overall_width = self.build_ele_list[i_ele].OverallWidth.value
                
                # span direction
                if self.build_ele_list[i_ele].BaseLineDirection.value > 0: #<!-- PL2 right from PL1: +1; PL2 left from PL1: -1 -->

                    #direction = + 1:
                    #1. Element

                    if beam_number == 1 :
                        
                        if width_line1 > 0.:
                            beam = Warped_Slab_Basics.create_long_wash_complete(self, beam, width_line1, height, overall_width, 0., 0., 0. )

                        if width_left > 0.:
                            beam = Warped_Slab_Basics.create_long_wash_complete(self, beam, width_left, height, overall_length_from_placement, 90., overall_length_from_placement, 0.)

                        if width_line2 > 0.:
                            beam = Warped_Slab_Basics.create_long_wash_complete(self, beam, width_line2, height, overall_width, 180., overall_length_from_placement, overall_width)

                            #----------------- create the offsets
                            #mögliche varianten: zur PL1: offset1r, zur PL2:offset2r
                            if offset2r > 0. and offset2r_exist == 1:  
                                beam = Warped_Slab_Basics.create_long_wash_complete(self, beam, width_line2, height, offset2r, -90., overall_length_from_placement - offset2r, overall_width)

                                #----------------- fill the corner
                                beam = Warped_Slab_Basics.create_corner_wash_complete(self, beam, width_line2, height, 180., overall_length_from_placement - offset2r, overall_width)

                            if offset1r > 0. and offset1r_exist == 1: 
                                beam = Warped_Slab_Basics.create_long_wash_complete(self, beam, width_line1, height, offset1r, -90., 0., overall_width)

                                #----------------- fill the corner
                                beam = Warped_Slab_Basics.create_corner_wash_complete(self, beam, width_line1, height, 270., offset1r, overall_width)
                        

                    #letztes Element
                    elif beam_number < 0:

                        if width_line1 > 0.:
                            beam = Warped_Slab_Basics.create_long_wash_complete(self, beam, width_line1, height, overall_width, 0., 0., 0.)

                            if offset1r > 0. and offset1r_exist == 1:  
                                beam = Warped_Slab_Basics.create_long_wash_complete(self, beam, width_line1, height, offset1r, -90., 0., overall_width)

                                #----------------- fill the corner
                                beam = Warped_Slab_Basics.create_corner_wash_complete(self, beam, width_line1, height, 270., offset1r, overall_width)

                            #mögliche varianten: zur PL1: offset1l, zur PL2:offset2l
                            if offset1l < 0. and offset1l_exist == 1:   
                                beam = Warped_Slab_Basics.create_long_wash_complete(self, beam, width_line1, height, offset1l, 90., 0., 0.)

                                #----------------- fill the corner
                                beam = Warped_Slab_Basics.create_corner_wash_complete(self, beam, width_line1, height, 0., abs(offset1l), 0.)

                        if width_right > 0.:
                            beam = Warped_Slab_Basics.create_long_wash_complete(self, beam, width_right, height, overall_length_from_placement, -90., 0., overall_width)

                        if width_line2 > 0.:
                            beam = Warped_Slab_Basics.create_long_wash_complete(self, beam, width_line2, height, overall_width, 180., overall_length_from_placement, overall_width)

                            #mögliche varianten: zur PL1: offset1r, zur PL2:offset2r
                            if offset2r > 0. and offset2r_exist == 1:  
                                beam = Warped_Slab_Basics.create_long_wash_complete(self, beam, width_line2, height, offset2r, -90., overall_length_from_placement - offset2r, overall_width)

                                #----------------- fill the corner
                                beam = Warped_Slab_Basics.create_corner_wash_complete(self, beam, width_line2, height, 180., overall_length_from_placement - offset2r, overall_width)

                            #mögliche varianten: zur PL1: offset1l, zur PL2:offset2l
                            if offset2l < 0. and offset2l_exist == 1:  
                                beam = Warped_Slab_Basics.create_long_wash_complete(self, beam, width_line2, height, abs(offset2l), 90., overall_length_from_placement, 0.)

                                #----------------- fill the corner
                                beam = Warped_Slab_Basics.create_corner_wash_complete(self, beam, width_line2, height, 90., overall_length_from_placement - abs(offset2l), 0.)

                        if beam_number == -1: #only one element

                            if width_left > 0.:
                                beam = Warped_Slab_Basics.create_long_wash_complete(self, beam, width_left, height, overall_length_from_placement, 90., overall_length_from_placement, 0.)



                    #restliche elemente - normale elemente von 2 - (n-1)
                    else:
                        if width_line1 > 0.:
                            beam = Warped_Slab_Basics.create_long_wash_complete(self, beam, width_line1, height, overall_width, 0., 0., 0.)

                            #mögliche varianten: zur PL1: offset1l, zur PL2:offset2l
                            if offset1l < 0. and offset1l_exist == 1:  
                                beam = Warped_Slab_Basics.create_long_wash_complete(self, beam, width_line1, height, offset1l, 90., 0., 0.)

                                #----------------- fill the corner
                                beam = Warped_Slab_Basics.create_corner_wash_complete(self, beam, width_line1, height, 0., abs(offset1l), 0.)

                            if offset1r > 0. and offset1r_exist == 1:  
                                beam = Warped_Slab_Basics.create_long_wash_complete(self, beam, width_line1, height, offset1r, -90., 0., overall_width)

                                #----------------- fill the corner
                                beam = Warped_Slab_Basics.create_corner_wash_complete(self, beam, width_line1, height, 270., offset1r, overall_width)

                        if width_line2 > 0.:
                            beam = Warped_Slab_Basics.create_long_wash_complete(self, beam, width_line2, height, overall_width, 180., overall_length_from_placement, overall_width)

                            #mögliche varianten: zur PL1: offset1l, zur PL2:offset2l
                            if offset2l < 0. and offset2l_exist == 1:  
                                beam = Warped_Slab_Basics.create_long_wash_complete(self, beam, width_line2, height, abs(offset2l), 90., overall_length_from_placement, 0.)

                                #----------------- fill the corner
                                beam = Warped_Slab_Basics.create_corner_wash_complete(self, beam, width_line2, height, 90., overall_length_from_placement - abs(offset2l), 0.)

                            #mögliche varianten: zur PL1: offset1r, zur PL2:offset2r
                            if offset2r > 0. and offset2r_exist == 1: 
                                beam = Warped_Slab_Basics.create_long_wash_complete(self, beam, width_line2, height, offset2r, -90., overall_length_from_placement - offset2r, overall_width)

                                #----------------- fill the corner
                                beam = Warped_Slab_Basics.create_corner_wash_complete(self, beam, width_line2, height, 180., overall_length_from_placement - offset2r, overall_width)
                                     
                else:
                    #direction = - 1:
                    #1. Element
                    if beam_number == 1 :
                        if width_line1 > 0.:
                            beam = Warped_Slab_Basics.create_long_wash_complete(self, beam, width_line1, height, overall_width, 0., 0., 0.)

                            if offset1r > 0. and offset1r_exist == 1: 
                                beam = Warped_Slab_Basics.create_long_wash_complete(self, beam, width_line1, height, offset1r, 90., offset1r, 0.)

                                #----------------- fill the corner
                                beam = Warped_Slab_Basics.create_corner_wash_complete(self, beam, width_line1, height, 0., offset1r, 0.)

                        if width_left > 0.:
                            beam = Warped_Slab_Basics.create_long_wash_complete(self, beam, width_left, height, overall_length_from_placement, -90., 0., overall_width)

                        if width_line2 > 0.:
                            beam = Warped_Slab_Basics.create_long_wash_complete(self, beam, width_line2, height, overall_width, 180., overall_length_from_placement, overall_width)

                            #----------------- create the offsets
                            #mögliche varianten: zur PL1: offset1r, zur PL2:offset2r
                            if offset2r > 0. and offset2r_exist == 1:   
                                beam = Warped_Slab_Basics.create_long_wash_complete(self, beam, width_line2, height, offset2r, 90., overall_length_from_placement, 0.)

                                #----------------- fill the corner
                                beam = Warped_Slab_Basics.create_corner_wash_complete(self, beam, width_line2, height, 90., overall_length_from_placement - offset2r, 0.)

                    #letztes Element
                    elif beam_number < 0:

                        if width_line1 > 0.:
                            beam = Warped_Slab_Basics.create_long_wash_complete(self, beam, width_line1, height, overall_width, 0., 0., 0.)

                            #mögliche varianten: zur PL1: offset1l, zur PL2:offset2l
                            if offset1l < 0. and offset1l_exist == 1:  
                                beam = Warped_Slab_Basics.create_long_wash_complete(self, beam, width_line1, height, offset1l, -90.,abs(offset1l), overall_width)

                                #----------------- fill the corner
                                beam = Warped_Slab_Basics.create_corner_wash_complete(self, beam, width_line1, height, -90., abs(offset1l), overall_width)

                        if width_right > 0.:
                            beam = Warped_Slab_Basics.create_long_wash_complete(self, beam, width_right, height, overall_length_from_placement, 90., overall_length_from_placement, 0.)

                        if width_line2 > 0.:
                            beam = Warped_Slab_Basics.create_long_wash_complete(self, beam, width_line2, height, overall_width, 180., overall_length_from_placement, overall_width)

                            #mögliche varianten: zur PL1: offset1r, zur PL2:offset2r
                            
                            #mögliche varianten: zur PL1: offset1l, zur PL2:offset2l
                            if offset2l < 0. and offset2l_exist == 1:  
                                beam = Warped_Slab_Basics.create_long_wash_complete(self, beam, width_line2, height, abs(offset2l), -90., overall_length_from_placement - abs(offset2l), overall_width)

                                #----------------- fill the corner
                                beam = Warped_Slab_Basics.create_corner_wash_complete(self, beam, width_line2, height, 180., overall_length_from_placement - abs(offset2l), overall_width)


                    #restliche elemente
                    else:

                        if width_line1 > 0.:
                            beam = Warped_Slab_Basics.create_long_wash_complete(self, beam, width_line1, height, overall_width, 0., 0., 0.)

                            #mögliche varianten: zur PL1: offset1l, zur PL2:offset2l
                            if offset1l < 0. and offset1l_exist == 1:  
                                beam = Warped_Slab_Basics.create_long_wash_complete(self, beam, width_line1, height, offset1l, -90.,abs(offset1l), overall_width)

                                #----------------- fill the corner
                                beam = Warped_Slab_Basics.create_corner_wash_complete(self, beam, width_line1, height, -90., abs(offset1l), overall_width)

                            if offset1r > 0. and offset1r_exist == 1:   
                                beam = Warped_Slab_Basics.create_long_wash_complete(self, beam, width_line1, height, offset1r, 90., offset1r, 0.)

                                #----------------- fill the corner
                                beam = Warped_Slab_Basics.create_corner_wash_complete(self, beam, width_line1, height, 0., offset1r, 0.)

                        if width_line2 > 0.:
                            beam = Warped_Slab_Basics.create_long_wash_complete(self, beam, width_line2, height, overall_width, 180., overall_length_from_placement, overall_width)

                            #mögliche varianten: zur PL1: offset1l, zur PL2:offset2l
                            if offset2l < 0. and offset2l_exist == 1: 
                                beam = Warped_Slab_Basics.create_long_wash_complete(self, beam, width_line2, height, abs(offset2l), -90., overall_length_from_placement - abs(offset2l), overall_width)

                                #----------------- fill the corner
                                beam = Warped_Slab_Basics.create_corner_wash_complete(self, beam, width_line2, height, 180., overall_length_from_placement - abs(offset2l), overall_width)

                            #----------------- create the offsets
                            #mögliche varianten: zur PL1: offset1r, zur PL2:offset2r
                            if offset2r > 0. and offset2r_exist == 1:   
                                beam = Warped_Slab_Basics.create_long_wash_complete(self, beam, width_line2, height, offset2r, 90., overall_length_from_placement, 0.) 

                                #----------------- fill the corner
                                beam = Warped_Slab_Basics.create_corner_wash_complete(self, beam, width_line2, height, 90., overall_length_from_placement - offset2r, 0.)

        return True, beam

###############################################

    def set_profil_wash(width, height):
        """
        set profile for 4 points
        """

        profil = AllplanGeo.Polygon3D()
        profil += AllplanGeo.Point3D()
        profil += AllplanGeo.Point3D(width, 0., 0.)
        profil += AllplanGeo.Point3D(0., 0., height)
        profil += AllplanGeo.Point3D()

        return profil


    def set_wash_path(path_line):
        """
        set path for wash-profile
        """
        path = AllplanGeo.Polyline3D()
        path += AllplanGeo.Point3D(0., 0., 0.)
        path += AllplanGeo.Point3D(0., path_line, 0.)

        return path


    def create_long_wash(width_profile, height_profile, path_line, z_rot, move_x, move_y):
        """
        create long wash profile
        """
        #----------------- create profile
        profil = Warped_Slab_Basics.set_profil_wash(width_profile, height_profile)
        if not GeometryValidate.is_valid(profil):
            return
                            
        #----------------- create path                          
        path = Warped_Slab_Basics.set_wash_path(path_line)

        #----------------- create the polyhedron
        err, polyhedron = AllplanGeo.CreatePolyhedron(profil, path)
        if not GeometryValidate.is_valid(polyhedron):
            return False 

        # rotate polyhedron
        polyhedron = Transform_Basics.rot_polyhedron3D(polyhedron, 0., 0., z_rot)

        # move polyhedron
        polyhedron = AllplanGeo.Move(polyhedron, AllplanGeo.Vector3D(move_x ,move_y, 0.))
                            
        return polyhedron


###############################################
    def set_corner_base_pol_l(width_line):
        """
        set base_polygon for corner left side
        """
        base_pol = AllplanGeo.Polygon2D()
        base_pol += AllplanGeo.Point2D(0., 0.)
        base_pol += AllplanGeo.Point2D(width_line, width_line)
        base_pol += AllplanGeo.Point2D( 0.,width_line)
        base_pol += AllplanGeo.Point2D(0., 0.)

        return base_pol


    def set_corner_plane_l(width_line, height):
        """
        set base_polygon for corner left side
        """
        plane_pnt1 = AllplanGeo.Point3D(0., 0., height)
        plane_pnt2 = AllplanGeo.Point3D(0., width_line, 0.)
        plane_pnt3 = AllplanGeo.Point3D(width_line, width_line, 0.)
        plane = AllplanGeo.Plane3D(plane_pnt1, plane_pnt2, plane_pnt3)

        return plane


    def set_corner_base_pol_r(width_line):
        """
        set base_polygon for corner right side
        """
        base_pol = AllplanGeo.Polygon2D()
        base_pol += AllplanGeo.Point2D(0., 0.)
        base_pol += AllplanGeo.Point2D(width_line, 0. )
        base_pol += AllplanGeo.Point2D(width_line, width_line)
        base_pol += AllplanGeo.Point2D(0., 0.)

        return base_pol


    def set_corner_plane_r(width_line, height):
        """
        set base_polygon for corner left side
        """
        plane_pnt1 = AllplanGeo.Point3D(0., 0., height)
        plane_pnt2 = AllplanGeo.Point3D(width_line, 0., 0.)
        plane_pnt3 = AllplanGeo.Point3D(width_line, width_line, 0.)
        plane = AllplanGeo.Plane3D(plane_pnt1, plane_pnt2, plane_pnt3)

        return plane


    def create_corner_wash(direction, width_profile, height_profile, z_rot, move_x, move_y):
        """
        create corner wash profile

        direction:          1 - left corner-tetraeder
                            2 - right corner-tetraeder
        """
        #I. Tetraeder
        #----------------- create the base polygon
        if direction == 1:
            base_pol = Warped_Slab_Basics.set_corner_base_pol_l(width_profile)
        else:
            base_pol = Warped_Slab_Basics.set_corner_base_pol_r(width_profile)

        if not GeometryValidate.is_valid(base_pol):
            return

        area = AllplanGeo.PolygonalArea2D()
        area += base_pol

        if direction == 1:
            #plane 1
            plane1 = Warped_Slab_Basics.set_corner_plane_l(width_profile, 0.)
            #plane 2
            plane2 = Warped_Slab_Basics.set_corner_plane_l(width_profile, height_profile)
        else:
            #plane 1
            plane1 = Warped_Slab_Basics.set_corner_plane_r(width_profile, 0.)
            #plane 2
            plane2 = Warped_Slab_Basics.set_corner_plane_r(width_profile, height_profile)

        solid = AllplanGeo.ClippedSweptSolid3D()
        solid.SetBottomPlane(plane1)
        solid.SetTopPlane(plane2)

        solid.SetSweptArea(area)

        #----------------- create the polyhedron
        err, polyhedron = AllplanGeo.CreatePolyhedron(solid)
        if not GeometryValidate.is_valid(polyhedron):
            return False

        # rotate polyhedron
        polyhedron = Transform_Basics.rot_polyhedron3D(polyhedron,0., 0., z_rot)

        # move polyhedron
        polyhedron = AllplanGeo.Move(polyhedron, AllplanGeo.Vector3D(move_x, move_y, 0.))

        return polyhedron


    def create_corner_wash_complete(self, beam, width_profile, height_profile, z_rot, move_x, move_y):
        """
        create corner wash profile

        direction:          1 - left corner-tetraeder
                            2 - right corner-tetraeder
        """

        #----------------- fill the corner

        #left
        polyhedron = Warped_Slab_Basics.create_corner_wash(1, width_profile, height_profile, z_rot, move_x, move_y)
        #brep3d ?
        if self.switch_brep3d_polyhedron  == 1:
            err, polyhedron = AllplanGeo.CreateBRep3D(polyhedron)
        err, beam = AllplanGeo.MakeUnion(beam, polyhedron)

        #right
        polyhedron = Warped_Slab_Basics.create_corner_wash(2, width_profile, height_profile, z_rot, move_x, move_y)
        #brep3d ?
        if self.switch_brep3d_polyhedron  == 1:
            err, polyhedron = AllplanGeo.CreateBRep3D(polyhedron)
        err, beam = AllplanGeo.MakeUnion(beam, polyhedron)

        return beam


    def create_long_wash_complete(self, beam, width_profile, height_profile, path_line, z_rot, move_x, move_y):
        """
        create long wash profile

        """
        polyhedron = Warped_Slab_Basics.create_long_wash(width_profile, height_profile, path_line, z_rot, move_x,move_y)
        #brep3d ?
        if self.switch_brep3d_polyhedron  == 1:
            err, polyhedron = AllplanGeo.CreateBRep3D(polyhedron)
        err, beam = AllplanGeo.MakeUnion(beam, polyhedron)

        return beam
#################################################################################################################################

    def set_reinforcement_basic_values(self,build_ele_list, idx = 2):
        """
        set reinforcement values - warped slabs
        """

        build_ele = build_ele_list[idx] 
          
        self.bending_roller             = build_ele.BendingRoller.value
        self.concrete_grade             = build_ele.ConcreteGrade.value
        self.steel_grade                = build_ele.SteelGrade.value
        self.column_pices               = build_ele.ColumnPices.value
        self.row_pices                  = build_ele.RowPices.value

        #------------------ assign the tendon parameter: row(1...6), column(1...3)
        self.dist_column12              = build_ele.DistColumn12.value
        self.dist_column23              = build_ele.DistColumn23.value

        self.row_distance_field = []
        self.row_diameter_field = []

        for row in range(1,11):
            for column in range(1,4):
                row_abst = eval("build_ele.DistButtom80" + str(int(column)) + str(int(row)) + ".value")
                row_dia = eval("build_ele.Diameter80" + str(int(column)) + str(int(row)) + ".value")

                self.row_distance_field.append(row_abst)
                self.row_diameter_field.append(row_dia)


    def set_area_reinforcement_condition_values(self):
        """
        set area reinforcement values for selecion - unwarped slabs
        """
        #conditions for selecting area reinforcement
        self.cond_area_reinf_recess_exist   = 0     #exist recess
        self.cond_area_reinf_reinf_type     = 1     #bars
        self.cond_area_reinf_reinf_id_3     = 3     #shape 3 - bars 0°
        self.cond_area_reinf_reinf_id_4     = 4     #shape 4 - bars 0°
        self.cond_area_reinf_reinf_id_390   = 390   #shape 3 - bars 90°
        self.cond_area_reinf_reinf_id_490   = 490   #shape 4 - bars 90°


    def compare_2_list(list_1, list_2):
        """
        compare two lists: identical or not
                            
        Args:
            list_1:     the first list
            list_2:     the second list

        Returns:
            list        list with different elements
        """

        not_found_list = []

        for _ in list_1:
            ret = _ in list_2
            if ret == False:
                not_found_list.append(_)

        return not_found_list


    def compare_attr_list_warped_slabs(list_ws, list_uws):
        """
        compare two attribue lists: warbed slab <--> unwarped slab

        Args:
            list_ws:    the attribute list warped slab
            list_uws:   the attribute list unwarped slab
        """
        reorg_unwarped_slab = False

        for _ in list_ws:
            _[0] = _[0] + '='
            for __ in list_uws:
                if __[0].__contains__("=") != True:
                    __[0] = __[0] + '='
                if __[0].__contains__(_[0]) == True:
                    if _[1] != __[1]:
                        reorg_unwarped_slab = True
                        return reorg_unwarped_slab         

        return reorg_unwarped_slab


    def compare_matrix_4x4_trans(mat_a, mat_b):
        """
        compare the translation-vector of two 4x4-matrixes of identity

        Returns:
        result      True - equal / False - not equal
        """    
        
        trans_a = mat_a.GetTranslationVector()
        trans_b = mat_b.GetTranslationVector()

        if trans_a == trans_b:
            return True

        return False


    def compare_matrix_4x4_trans_new(mat_a, mat_b, decimal_place):
        """
        compare the translation-vector of two 4x4-matrixes of identity

        Returns:
        result      True - equal / False - not equal
        """    
        
        trans_a = mat_a.GetTranslationVector()
        trans_b = mat_b.GetTranslationVector()

        trans_a_x, trans_a_y, _ = trans_a.GetCoords()
        trans_b_x, trans_b_y, _ = trans_b.GetCoords()

        if round(trans_a_x, decimal_place) == round(trans_b_x, decimal_place) and round(trans_a_y, decimal_place) == round(trans_b_y, decimal_place):
            return True

        return False

    def compare_attr_list_warped_slabs_check(list_ws, list_uws):
        """
        compare two attribue lists: warbed slab <--> unwarped slab

        Args:
            list_ws:    the attribute list warped slab
            list_uws:   the attribute list unwarped slab
        """
        change_list = []
        change_list.append(["--parameter----------ws_value-------------uws_value-------"])
        change_list_temp = []

        for _ in list_ws :
            _[0] = _[0] + '='

            for __ in list_uws:

                if __[0].__contains__("=") != True:
                    __[0] = __[0] + '='

                # save for list
                if __[0].__contains__("MarkNumber=") == True:
                    tmp_marknumber = __[1]
                if __[0].__contains__("MarkNumberText=") == True:
                    tmp_marknumbertext = __[1]

                if __[0].__contains__(_[0]) == True:
                    if _[1] != __[1]:
                        tmp_str =[ _[0]  + ": " +  _[1] + " "+ __[1] ]
                        change_list_temp.append(tmp_str)



        # save the result in list
        if len(change_list_temp) > 0:
            change_list.append(["Parameter for Position: ", tmp_marknumbertext, tmp_marknumber])
            change_list.extend(change_list_temp)

        return False, change_list   


    def compare_matrix_4x4_trans_check(mat_a, mat_b, change_list):
        """
        compare the translation-vector of two 4x4-matirixes of identity

        Returns:
        result      True - equal / False - not equal
        """    
        change_list_temp = []        
        trans_a = mat_a.GetTranslationVector()
        trans_b = mat_b.GetTranslationVector()

        if trans_a == trans_b:
            return True, change_list

        change_list_temp.append((trans_a , trans_b))
        change_list.extend(change_list_temp)

        return False, change_list


    def compare_matrix_4x4_trans_check_new(mat_a, mat_b, change_list, decimal_place):
        """
        compare the translation-vector of two 4x4-matirixes of identity

        Returns:
        result      True - equal / False - not equal
        """    
        change_list_temp = []    

        trans_a = mat_a.GetTranslationVector()
        trans_b = mat_b.GetTranslationVector()

        trans_a_x, trans_a_y, _ = trans_a.GetCoords()
        trans_b_x, trans_b_y, _ = trans_b.GetCoords()

        if round(trans_a_x, decimal_place) == round(trans_b_x, decimal_place) and round(trans_a_y, decimal_place) == round(trans_b_y, decimal_place):         
            return True, change_list

        change_list_temp.append((trans_a , trans_b))
        change_list.extend(change_list_temp)

        return False, change_list


    def compare_matrix_4x4_trans_x_y_check(mat_a, mat_b, decimal_place):
        """
        compare the translation-vector of two 4x4-matirixes of identity

        Args:
            mat_a:          first Matrix           
            mat_b:          second matrix
            decimal_place:  digits after decimal point

        Returns:
        result      True - equal / False - not equal
        """      

        trans_a = mat_a.GetTranslationVector()
        trans_b = mat_b.GetTranslationVector()

        trans_a_x, trans_a_y, _ = trans_a.GetCoords()
        trans_b_x, trans_b_y, _ = trans_b.GetCoords()

        if round(trans_a_x, decimal_place) == round(trans_b_x, decimal_place) and round(trans_a_y, decimal_place) == round(trans_b_y, decimal_place):
            return True

        return False


    def check_uws_exist(self):
        """
        exist uws 
 
        Returns:
        UUID_list_uws:      list with uws-elements
        """      

        #list with all existing unwarped slabs
        UUID_list_uws = []
        for element_uws in AllplanBaseElements.ElementsSelectService.SelectAllElements(self.coord_input.GetInputViewDocument()):

            if element_uws == AllplanElementAdapter.PythonPart_TypeUUID:
                success, _ , parameter_uws = AllplanBaseElements.PythonPartService.GetParameter(element_uws)

                if ParameterListUtil.get_value(parameter_uws,"ElementID") == "8001": # PP slab?
                    UUID_list_uws.append([ParameterListUtil.get_value(parameter_uws,"UUID"), ParameterListUtil.get_value(parameter_uws,"GUIDParent")]) #UUID-uws, GUIDParent

        return UUID_list_uws


    def check_ws_exist(self):
        """
        exist ws 
 
        Returns:
        UUID_list_ws:      list with ws-elements
        """      

        #list with all existing warped slabs
        UUID_list_ws = []
        for element_ws in AllplanBaseElements.ElementsSelectService.SelectAllElements(self.coord_input.GetInputViewDocument()):

            if element_ws == AllplanElementAdapter.SubPythonPart_TypeUUID: 
                success, _, parameter_ws = AllplanBaseElements.PythonPartService.GetParameter(element_ws)

                #select the group data UUID
                pyp_group_ele = AllplanElementAdapter.BaseElementAdapterParentElementService.GetParentElement(element_ws)
                group_model_uuid = str(pyp_group_ele.GetModelElementUUID()) #placement-UUID

                UUID_list_ws.append([ParameterListUtil.get_value(parameter_ws,"UUID"), group_model_uuid])    #UUID-ws, GUIDParent

        return UUID_list_ws


    def get_ws_minmaxbox_3d(self, GUIDParent, placement_mat):
        """
        calculate the 3d-min-max-box for a Parent-placement 

        Args:
        GUIDParent:     calculate for the elements of this placement GUIDParent the MinMaxBox

        Returns:
        MinMaxBox:      MinMax-Value for the GUIDParent-Placement
        """      
        #calculate angels from matrix
        x_rot , _ , _ = Transform_Basics.get_angel_matrix(placement_mat)

        #aufsammeln aller Subelemente einer Verlegung
        element_list_ws = AllplanElementAdapter.BaseElementAdapterList()

        for element_ws in AllplanBaseElements.ElementsSelectService.SelectAllElements(self.coord_input.GetInputViewDocument()):

            if element_ws == AllplanElementAdapter.SubPythonPart_TypeUUID: 

                #select the group data UUID
                pyp_group_ele = AllplanElementAdapter.BaseElementAdapterParentElementService.GetParentElement(element_ws)
                group_model_uuid = str(pyp_group_ele.GetModelElementUUID()) #placement-UUID

                #gehört das Subelement zu der Verlegung
                if GUIDParent == group_model_uuid:
                    element_list_ws.append(element_ws)

        x_rot , _ , _ = Transform_Basics.get_angel_matrix(placement_mat)
        x_rot = x_rot * - 1.
        x_rot = math.degrees(x_rot) - 90.

        return AllplanBaseElements.GetMinMaxBox(element_list_ws, x_rot, 1), x_rot

#################################
# reinforcement
#################################

    def create_reinforcement(self, build_ele_list, idx = 2):
        """
        Create the reinforcement elements

        Args:
            build_ele:    the building element.
        """

        #----------------- Create the reinforcement
        build_ele = build_ele_list[idx]
        param_dict  = build_ele.get_parameter_dict()
        position    = 1

        #----------------- Create the reinforcement elements

        reinf_def_list = build_ele.get_reinforcement_definition_list()

        shape_place_util = BarUtil.BarShapePlacementUtil()

        param_dict["ShapePlaceUtil"] = shape_place_util

        reinf_ele_list = []
        counter_stem = 0

        for reinf_def in reinf_def_list:
            reinf_def.set_parameter_dictionary(param_dict)
 
            condition = reinf_def.get_attribute("Condition","True")

            if condition.find("is_shape_created") != -1:
                condition = condition.replace("is_shape_created","ShapePlaceUtil.is_shape_created")

            if not eval(condition, param_dict):
                reinf_def.set_parameter_dictionary(None)
                continue

            shape_name = reinf_def.get_attribute("ShapeName")

            if reinf_def.get_attribute("Diameter"):
                diameter   = reinf_def.get_value("Diameter")

            if reinf_def.get_attribute("Distance"):
                distance   = reinf_def.get_value("Distance")

            if reinf_def.get_attribute("Count"):
                count      = reinf_def.get_value("Count")
            reinf_id   = int(reinf_def.get_attribute("ReinfID", 0))

            reinf_type = reinf_def.get_value("ReinfType", 0) # 1-bars - 2- meshes

            mesh_type  = reinf_def.get_value("MeshType")

            if reinf_def.get_attribute("MeshDir"):
                mesh_dir_value  = reinf_def.get_value("MeshDir",0)
                
            placement  = reinf_def.get_attribute("Placement", "")
            layer_name = reinf_def.get_value("Layer")
            layer_mesh = reinf_def.get_value("LayerMesh")

            concrete_cover_props = ConcreteCoverProperties()

            concrete_cover_props.from_reinforcement_definition(reinf_def)

            #------------------area reinforcement
            #conditions for selecting area reinforcement
            #0° - QE - shape 3/4
            if    self.recess_exist != self.cond_area_reinf_recess_exist and \
                  reinf_type == self.cond_area_reinf_reinf_type and \
                  reinf_id == self.cond_area_reinf_reinf_id_3 \
                  or \
                  self.recess_exist != self.cond_area_reinf_recess_exist and \
                  reinf_type == self.cond_area_reinf_reinf_type and \
                  reinf_id == self.cond_area_reinf_reinf_id_4:
                    idir = 1
                    reinforcement_cover_top     = reinf_def.get_value("ReinforcementCoverTop")
                    reinforcement_cover_bottom  = reinf_def.get_value("ReinforcementCoverBottom")
                    reinforcement_cover_left    = reinf_def.get_value("ReinforcementCoverLeft") 
                    reinforcement_cover_right   = reinf_def.get_value("ReinforcementCoverRight")
                    placement_cover_left        = reinf_def.get_value("PlacementCoverLeft")
                    placement_cover_right       = reinf_def.get_value("PlacementCoverRight")
                    diameter_save = diameter

                    reinf_ele_list.extend(Warped_Slab_Basics.create_area_reinforcement(self, self.build_ele_list, 
                                                                                       diameter, distance, 
                                                                                       reinforcement_cover_top,
                                                                                       reinforcement_cover_bottom,
                                                                                       reinforcement_cover_left,
                                                                                       reinforcement_cover_right,
                                                                                       placement_cover_left,
                                                                                       placement_cover_right,
                                                                                       reinf_id,
                                                                                       position,
                                                                                       layer_name,
                                                                                       idx, idir))

            #90° - LE - shape 3/4
            elif  self.recess_exist != self.cond_area_reinf_recess_exist and \
                  reinf_type == self.cond_area_reinf_reinf_type and \
                  reinf_id == self.cond_area_reinf_reinf_id_390 \
                  or \
                  self.recess_exist != self.cond_area_reinf_recess_exist and \
                  reinf_type == self.cond_area_reinf_reinf_type and \
                  reinf_id == self.cond_area_reinf_reinf_id_490:
                    idir = 2
                    reinforcement_cover_top     = reinf_def.get_value("ReinforcementCoverTop")
                    reinforcement_cover_bottom  = reinf_def.get_value("ReinforcementCoverBottom")
                    reinforcement_cover_left    = reinf_def.get_value("ReinforcementCoverLeft") 
                    reinforcement_cover_right   = reinf_def.get_value("ReinforcementCoverRight")
                    placement_cover_left        = reinf_def.get_value("PlacementCoverLeft")
                    placement_cover_right       = reinf_def.get_value("PlacementCoverRight")

                    #used for area reinforcement
                    reinf_level_crossbar        = reinf_def.get_value("ReinfLevelCrossBar")
                    #reinforcement_cover_top - only used by shape 3
                    if reinf_level_crossbar == 0:       #lage 1
                        reinforcement_cover_top = reinforcement_cover_top + diameter_save / 2. 
                    elif reinf_level_crossbar == 1:     #lage 2
                        reinforcement_cover_top = reinforcement_cover_top - diameter_save / 2.
                    #reinforcement_cover_bottom - only used by shape 4
                    if reinf_level_crossbar == 0:       #lage 1
                        reinforcement_cover_bottom = reinforcement_cover_bottom + diameter_save / 2
                    elif reinf_level_crossbar == 1:     #lage 2
                        reinforcement_cover_bottom = reinforcement_cover_bottom - diameter_save / 2.

                    reinf_ele_list.extend(Warped_Slab_Basics.create_area_reinforcement(self, self.build_ele_list, 
                                                                                       diameter, distance, 
                                                                                       reinforcement_cover_top,
                                                                                       reinforcement_cover_bottom,
                                                                                       reinforcement_cover_left,
                                                                                       reinforcement_cover_right,
                                                                                       placement_cover_left,
                                                                                       placement_cover_right,
                                                                                       reinf_id,
                                                                                       position,
                                                                                       layer_name,
                                                                                       idx, idir))

            #----------------- longitudinal bars
            else:
                if shape_name == "longitudional_bar":
                    if reinf_type == 1: #bars
                        reinforcement_cover_top     = reinf_def.get_value("ReinforcementCoverTop")
                        reinforcement_cover_bottom  = reinf_def.get_value("ReinforcementCoverBottom")
                        reinforcement_cover_left    = reinf_def.get_value("ReinforcementCoverLeft") 
                        reinforcement_cover_right   = reinf_def.get_value("ReinforcementCoverRight")
                        placement_cover_left        = reinf_def.get_value("PlacementCoverLeft")
                        placement_cover_right       = reinf_def.get_value("PlacementCoverRight")

                        concrete_cover_props = ConcreteCoverProperties(reinforcement_cover_left,reinforcement_cover_right,reinforcement_cover_top,reinforcement_cover_bottom)

                        placement_line_local, _, _ = \
                            shape_place_util.get_placement(reinf_def, param_dict, diameter, RotationAngles(0, 0, 0))

                        shape_props = ReinforcementShapeProperties.rebar(diameter, -1, self.steel_grade, -1,
                                                                         AllplanReinf.BendingShapeType.LongitudinalBar)

                        start_pnt = AllplanGeo.Point3D(placement_line_local.StartPoint)
                        if reinf_id == 5901 or reinf_id == 5902:
                            start_pnt = AllplanGeo.Point3D()                   

                        shape = DoubleTeeBeamShapeBuilder.create_longitudional_bar(0, self.overall_length, start_pnt,
                                                                           shape_props, concrete_cover_props)

                        self.countdistance = reinf_def.get_value("CountDistance")  

                        start_place_pnt = AllplanGeo.Point3D(0,self.overall_width ,0)
                        end_place_pnt = AllplanGeo.Point3D(0,0,0)

                        if reinf_id == 5901 or reinf_id == 5902:
                                start_place_pnt = AllplanGeo.Point3D(0,placement_line_local.StartPoint.X - diameter,placement_line_local.StartPoint.Y)
                                end_place_pnt = AllplanGeo.Point3D(0,placement_line_local.EndPoint.X,placement_line_local.EndPoint.Y)

                        if self.countdistance == 1.:  #count                                          
                            placement = \
                                LinearBarBuilder.create_linear_bar_placement_from_to_by_count(
                                    position, 
                                    shape,
                                    start_place_pnt, 
                                    end_place_pnt,
                                    placement_cover_left, 
                                    placement_cover_right,
                                    count)

                            position += 1

                            reinf_ele_list.append(placement)
                            Select_Basics.create_com_prop_layer_reinf(reinf_ele_list, layer_name)

                        elif self.countdistance == 0: #distance 
                                distance_rule = StartEndPlacementRule.AdaptDistance
                                if reinf_def.get_attribute("DistanceRule"):
                                    distance_rule_value = reinf_def.get_value("DistanceRule")

                                    if distance_rule_value == 0:
                                        distance_rule = StartEndPlacementRule.AdditionalCover
                                    else:
                                        distance_rule = StartEndPlacementRule.AdaptDistance

                                placement = \
                                    LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                                        position, 
                                        shape,
                                        start_place_pnt, 
                                        end_place_pnt,
                                        placement_cover_left, 
                                        placement_cover_right,
                                        distance,
                                        distance_rule,
                                        True)

                                position += 1

                                reinf_ele_list.append(placement)
                                Select_Basics.create_com_prop_layer_reinf(reinf_ele_list, layer_name)

                        elif self.countdistance == 2: #distance(diffrent) + count 
                                # 1 x column
                                if self.column_pices == 1:

                                    start_place_pnt_local = AllplanGeo.Point3D(start_place_pnt)

                                    #middle column
                                    placement = Warped_Slab_Basics.create_reinforcement_tendon(self, position, count, start_place_pnt_local, concrete_cover_props, 1, 0)
                                    reinf_ele_list.extend(placement) 

                                # 2 x column
                                if self.column_pices == 2:
                                    counter_stem = counter_stem + 1  
                                                                          
                                    #left column
                                    if counter_stem == 1:
                                        start_place_pnt_local = AllplanGeo.Point3D(start_place_pnt)
                                        start_place_pnt_local.Y = start_place_pnt_local.Y + self.dist_column12 / 2.
                                    if counter_stem == 2:
                                        start_place_pnt_local = AllplanGeo.Point3D(start_place_pnt)
                                        start_place_pnt_local.Y = start_place_pnt_local.Y - self.dist_column12 / 2.

                                    placement = Warped_Slab_Basics.create_reinforcement_tendon(self, position, count, start_place_pnt_local, concrete_cover_props, 1, 0)
                                    reinf_ele_list.extend(placement) 

                                    #right column
                                    if counter_stem == 1:
                                        start_place_pnt_local = AllplanGeo.Point3D(start_place_pnt)
                                        start_place_pnt_local.Y = start_place_pnt_local.Y - self.dist_column12 / 2.
                                    if counter_stem == 2:
                                        start_place_pnt_local = AllplanGeo.Point3D(start_place_pnt)
                                        start_place_pnt_local.Y = start_place_pnt_local.Y + self.dist_column12 / 2.

                                    placement = Warped_Slab_Basics.create_reinforcement_tendon(self, position, count, start_place_pnt_local, concrete_cover_props, 2, 0)
                                    reinf_ele_list.extend(placement) 

                                 # 3 x column
                                if self.column_pices == 3:
                                    counter_stem = counter_stem + 1  
                                                                          
                                    #left column
                                    if counter_stem == 1:
                                        start_place_pnt_local = AllplanGeo.Point3D(start_place_pnt)
                                        start_place_pnt_local.Y = start_place_pnt_local.Y + self.dist_column12
                                    if counter_stem == 2:
                                        start_place_pnt_local = AllplanGeo.Point3D(start_place_pnt)
                                        start_place_pnt_local.Y = start_place_pnt_local.Y - self.dist_column12

                                    placement = Warped_Slab_Basics.create_reinforcement_tendon(self, position, count, start_place_pnt_local, concrete_cover_props, 1, 0)
                                    reinf_ele_list.extend(placement) 

                                    #middle column
                                    start_place_pnt_local = AllplanGeo.Point3D(start_place_pnt)

                                    placement = Warped_Slab_Basics.create_reinforcement_tendon(self, position, count, start_place_pnt_local, concrete_cover_props, 2, 0)
                                    reinf_ele_list.extend(placement) 

                                   #right column
                                    if counter_stem == 1:
                                        start_place_pnt_local = AllplanGeo.Point3D(start_place_pnt)
                                        start_place_pnt_local.Y = start_place_pnt_local.Y - self.dist_column23
                                    if counter_stem == 2:
                                        start_place_pnt_local = AllplanGeo.Point3D(start_place_pnt)
                                        start_place_pnt_local.Y = start_place_pnt_local.Y + self.dist_column23 

                                    placement = Warped_Slab_Basics.create_reinforcement_tendon(self, position, count, start_place_pnt_local, concrete_cover_props, 3, 1)
                                    #position += 1                                                                             
                                    reinf_ele_list.extend(placement)                                                            

                                position += 1
                                Select_Basics.create_com_prop_layer_reinf(reinf_ele_list, layer_name)


                #----------------- horizontal bars / cross bars(stirrups, ...)

                else:
                    shape_call = getattr(DoubleTeeBeamShapeBuilder, "create_" + shape_name)

                    bending_shape_type_str = reinf_def.get_attribute("BendingShapeType")

                    bending_shape_type = AllplanReinf.BendingShapeType.__dict__[bending_shape_type_str]

                    reinforcement_cover_top     = reinf_def.get_value("ReinforcementCoverTop")
                    reinforcement_cover_bottom  = reinf_def.get_value("ReinforcementCoverBottom")

                    reinforcement_cover_left    = reinf_def.get_value("ReinforcementCoverLeft") 
                    reinforcement_cover_right   = reinf_def.get_value("ReinforcementCoverRight")
                    placement_cover_left        = reinf_def.get_value("PlacementCoverLeft")
                    placement_cover_right       = reinf_def.get_value("PlacementCoverRight")
                    if reinf_def.get_attribute("PlacementLength"):
                        placement_length        = reinf_def.get_value("PlacementLength")

                    concrete_cover_props = ConcreteCoverProperties(placement_cover_left,placement_cover_right,reinforcement_cover_top,reinforcement_cover_bottom)
                    if reinf_id == 3 or reinf_id == 4:  #Shape 3 / 4
                        concrete_cover_props = ConcreteCoverProperties(reinforcement_cover_left,reinforcement_cover_right,reinforcement_cover_top,reinforcement_cover_bottom)
 
                    self.countdistance = reinf_def.get_value("CountDistance")  

                    if reinf_type == 1: # bars
                        shape_props = ReinforcementShapeProperties.rebar(diameter, self.bending_roller, self.steel_grade, -1,
                                                                         bending_shape_type)
                    else: #meshes
                       shape_props = ReinforcementShapeProperties.mesh(mesh_type, AllplanReinf.MeshBendingDirection(mesh_dir_value),  self.bending_roller, -1,
                                                                        bending_shape_type)


                    shape = shape_call(self.profile_reinf, RotationAngles(0, 0, 0),  
                                       shape_props, concrete_cover_props
                                       )
                    if not shape.IsValid():
                        break
                    shape_place_util.add_shape(reinf_id, shape)

                    #first save - then rotate!                
                    shape.Transform(self.rot_mat_create)

                    # shape 5/1,5/2    #use only the shape - shape for longbars - 1 tendonlayer
                    if shape_name  == "doubletee_beam_shape_type_4_6_m" or shape_name  == "doubletee_beam_shape_type_8_10_m":
                        pass

                    else:


                        if reinf_type == 1: #bars
                            if self.countdistance:  #count
                                placement = \
                                    LinearBarBuilder.create_linear_bar_placement_from_to_by_count(
                                        position, 
                                        shape,
                                        AllplanGeo.Point3D(0,0,0), 
                                        AllplanGeo.Point3D(self.overall_length,0,0),
                                        placement_cover_left, 
                                        placement_cover_right,
                                        count)

                                position += 1

                                reinf_ele_list.append(placement)
                                Select_Basics.create_com_prop_layer_reinf(reinf_ele_list, layer_name)


                            else:   #distance 
                                distance_rule = StartEndPlacementRule.AdaptDistance
                                if reinf_def.get_attribute("DistanceRule"):
                                    distance_rule_value = reinf_def.get_value("DistanceRule")

                                    if distance_rule_value == 0:
                                        distance_rule = StartEndPlacementRule.AdditionalCover
                                    else:
                                        distance_rule = StartEndPlacementRule.AdaptDistance

                                placement = \
                                    LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                                        position, 
                                        shape,
                                        AllplanGeo.Point3D(0,0,0), 
                                        AllplanGeo.Point3D(self.overall_length,0,0),
                                        placement_cover_left, 
                                        placement_cover_right,
                                        distance,
                                        distance_rule)

                                position += 1

                                reinf_ele_list.append(placement)
                                Select_Basics.create_com_prop_layer_reinf(reinf_ele_list, layer_name)

                        else: # meshes
                            
                            if reinf_id != 3 and reinf_id != 4 and reinf_id != 811 and reinf_id != 812 and reinf_id != 911 and reinf_id != 912: 
                                #Mesh-Length
                                start_pnt   = AllplanGeo.Point3D(AllplanGeo.Point3D(reinforcement_cover_left, 0, 0.))
                                end_pnt     = AllplanGeo.Point3D(AllplanGeo.Point3D(self.overall_length - reinforcement_cover_right, 0, 0.))

                                if reinf_id == 141 or reinf_id == 261:     #Shape 4 / 6 + 2 meshes(left mesh)
                                    start_pnt   = AllplanGeo.Point3D(AllplanGeo.Point3D(reinforcement_cover_left, 0, 0.))
                                    end_pnt     = AllplanGeo.Point3D(AllplanGeo.Point3D(reinforcement_cover_left + placement_length, 0, 0.))

                                elif reinf_id == 142 or reinf_id == 262:   #Shape 4 / 6 + 2 meshes(right mesh)
                                    start_pnt   = AllplanGeo.Point3D(AllplanGeo.Point3D(self.overall_length - reinforcement_cover_right - placement_length, 0, 0.))
                                    end_pnt     = AllplanGeo.Point3D(AllplanGeo.Point3D(self.overall_length - reinforcement_cover_right, 0, 0.))

                                elif reinf_id == 1101 or reinf_id == 281:   #Shape 1 + 2 meshes(left mesh)  / 3_7_11 + 2 meshes(left mesh)
                                    start_pnt   = AllplanGeo.Point3D(AllplanGeo.Point3D(reinforcement_cover_left, 0, 0.))
                                    end_pnt     = AllplanGeo.Point3D(AllplanGeo.Point3D(reinforcement_cover_left + placement_length, 0, 0.))

                                elif reinf_id == 1102 or reinf_id == 282:   #Shape 1 + 2 meshes(right mesh) / 3_7_11 + 2 meshes(right mesh)
                                    start_pnt   = AllplanGeo.Point3D(AllplanGeo.Point3D(self.overall_length - reinforcement_cover_right - placement_length, 0, 0.))
                                    end_pnt     = AllplanGeo.Point3D(AllplanGeo.Point3D(self.overall_length - reinforcement_cover_right, 0, 0.))
                                
                                MeshPlacementBuilder.create_mesh_placement_by_points([(shape,0)],
                                                                                        start_pnt, 
                                                                                        end_pnt,
                                                                                        position,
                                                                                        0, 
                                                                                        0,
                                                                                        reinf_ele_list)

                                Select_Basics.create_com_prop_layer_reinf(reinf_ele_list, layer_mesh)

                                position += 1

                            else:
                                overlap_long    = reinf_def.get_value("OverlapLong")
                                overlap_trans   = reinf_def.get_value("OverlapTrans")
                                mesh_cover_edge = reinf_def.get_value("MeshCoverEdge")

                                # shape with recesses
                                if reinf_id > 800:
                                    plane_mesh_placement = Warped_Slab_Basics.create_mesh_placement_by_polygon_strip(self, mesh_type, 0., 0., mesh_cover_edge, reinforcement_cover_top, reinforcement_cover_bottom, reinf_id, layer_mesh, placement_length)
                                  
                                else:
                                    plane_mesh_placement = Warped_Slab_Basics.create_mesh_placement_by_polygon(self, mesh_type, overlap_long, overlap_trans, mesh_cover_edge, reinforcement_cover_top, reinforcement_cover_bottom, reinf_id, layer_mesh)
                               
                                reinf_ele_list.extend(plane_mesh_placement)
                                Select_Basics.create_com_prop_layer_reinf(reinf_ele_list, layer_mesh)

                                position += 1

                

                reinf_def.set_parameter_dictionary(None)

        #für PREVIEW notwendig
        adress_model_ele_list = Select_Elements.scan_model_ele_list(self.m_model_ele_list)
        symbol_ele_list = []
        if len(adress_model_ele_list[3]) > 0:   # LibraryElement - 3
            for _ in adress_model_ele_list[3]:
                symbol_ele_list.extend(self.m_model_ele_list[_:_ + 1]) 

        if self.with3dbody != True:
            self.m_model_ele_list = self.m_model_ele_list_reserve[:]
            self.m_model_ele_list.extend(symbol_ele_list)
            self.m_model_ele_list.extend(reinf_ele_list)

        else:
            self.m_model_ele_list = reinf_ele_list[:]

        return 
################################
    def create_mesh_placement_by_polygon_strip(self, mesh_type, overlap_long, overlap_trans, co_co_mesh, reinforcement_cover_top, reinforcement_cover_bottom, reinf_id, layer_mesh, placement_length):
        """
        Create the plane mesh placement for shape 8 / 9
        """

        reinf_ele_list = []

        #Koordinaten aller Matten - Globalkoordinaten -2D
        reinf_mesh_corner_points = [] #AllplanGeo.Points2D

        mesh_length, mesh_width = AllplanReinf.ReinforcementShapeBuilder.GetMeshData(mesh_type).GetDimensions()
        if reinf_id == 811 or reinf_id == 911:   #Shape 8 / 9 + 2 meshes(left mesh)  
            start_x = 0.
            start_y = 0.
            min_x = start_x
            min_y = start_y 
            max_x = start_x + placement_length  + co_co_mesh
            max_y = start_y + self.overall_width

        if reinf_id == 812 or reinf_id == 912:   #Shape 8 / 9 + 2 meshes(right mesh)
            start_x = self.overall_length - placement_length - co_co_mesh
            start_y = 0.
            min_x = start_x
            min_y = start_y 
            max_x = start_x + placement_length + co_co_mesh
            max_y = start_y + self.overall_width 
 
        if reinf_id == 811 or reinf_id == 911:   #type 6 
            tmp_corner_points = Warped_Slab_Basics.create_mesh_placement_corner_points_type(self, 8911, min_y, max_y, min_x, max_x, co_co_mesh, overlap_long, overlap_trans)

        if reinf_id == 812 or reinf_id == 912:   #type 5
            tmp_corner_points = Warped_Slab_Basics.create_mesh_placement_corner_points_type(self, 8912, min_y, max_y, min_x, max_x, co_co_mesh, overlap_long, overlap_trans)

        reinf_mesh_corner_points.append(tmp_corner_points)
        
        for indx in reinf_mesh_corner_points:

            #transform polyline2d_2_polygon2d
            polyline_2d = Transform_Basics.point2d_2_polyline2d(indx)

            #transform polyline2d_2_polygon3d
            polygon_area_3d = Transform_Basics.polyline2d_2_polygon3d(polyline_2d)
            minmax, err = AllplanGeo.CalcMinMax(polyline_2d)
            mesh_len = minmax.Max.X - minmax.Min.X
            mesh_wid = minmax.Max.Y - minmax.Min.Y

            # mesh_len, mesh_wid - only for the mesh-cutting list
            plane_mesh_placement = AllplanReinf.PlaneMeshPlacement(1,
                                                                    AllplanReinf.ReinforcementShapeBuilder.GetMeshData(mesh_type),
                                                                    mesh_len, mesh_wid,
                                                                    polygon_area_3d)

            rot_angles = RotationAngles(0.,-180.,-90.)
            plane_mesh_placement.Transform(rot_angles.get_rotation_matrix())

            #move - concrete-cover
            if reinf_id < 900:
                delta_z = reinforcement_cover_top
            else:
                delta_z = + self.flange_depth - reinforcement_cover_bottom
            plane_mesh_placement.Move(AllplanGeo.Vector3D(0., 0., - delta_z))

            reinf_ele_list.append(plane_mesh_placement)
            Select_Basics.create_com_prop_layer_reinf(reinf_ele_list, layer_mesh)

        return reinf_ele_list



    def create_mesh_placement_by_polygon(self, mesh_type, overlap_long, overlap_trans, co_co_mesh, reinforcement_cover_top, reinforcement_cover_bottom, reinf_id, layer_mesh):
        """
        Create the plane mesh placement for shape 3 / 4
        """
        reinf_ele_list = []

        mesh_length, mesh_width = AllplanReinf.ReinforcementShapeBuilder.GetMeshData(mesh_type).GetDimensions()
        
        # anzahl matten in l-Q
        anz_long = self.overall_length / mesh_length
        if anz_long != int(anz_long) : 
            anz_long = int(anz_long + 1)
        else:
            anz_long = int(anz_long)

        anz_trans = self.overall_width / mesh_width
        if anz_trans != int(anz_trans) : 
            anz_trans = int(anz_trans + 1)
        else:
            anz_trans = int(anz_trans)

        ######varaiante mit symetrisch verteilten Matten
        #max n Matten-quer / m Matten längs
        place_len = self.overall_length / anz_long
        place_tran = self.overall_width / anz_trans


       #Matten-Breite-Länge auf Rechenmatte setzen
        mesh_width = place_tran
        mesh_length = place_len

        #Koordinaten aller Matten - Globalkoordinaten -2D
        reinf_mesh_corner_points = [] #AllplanGeo.Points2D

        #1-zeilen-(2.reihenwaeise)-Mattenspannrichtung-längs
        start_x = 0.
        start_y = 0.


        for idx_line in range(0, anz_trans):
            min_y = start_y 
            max_y = start_y + mesh_width

            start_x = 0.

            for i_col in range(0, anz_long):
                min_x = start_x
                max_x = start_x + mesh_length

                start_x = start_x + mesh_length

                #L:1-Q:1
                if anz_long == 1 and anz_trans == 1:    #type 1
                    tmp_corner_points = Warped_Slab_Basics.create_mesh_placement_corner_points_type(self, 1, min_x, max_x, min_y, max_y, co_co_mesh, overlap_long, overlap_trans)

                #L:2-Q:1
                if anz_long == 2 and anz_trans == 1:
                    if idx_line == 0 and i_col == 0:#unten      #type 5
                        tmp_corner_points = Warped_Slab_Basics.create_mesh_placement_corner_points_type(self, 5, min_x, max_x, min_y, max_y, co_co_mesh, overlap_long, overlap_trans)

                    if idx_line == 0 and i_col == 1:#unten      #type 6
                        tmp_corner_points = Warped_Slab_Basics.create_mesh_placement_corner_points_type(self, 6, min_x, max_x, min_y, max_y, co_co_mesh, overlap_long, overlap_trans)

                #L:>2-Q:1
                if anz_long > 2 and anz_trans == 1:
                     if idx_line == 0 and i_col == 0:#1.slab        #type 5
                        tmp_corner_points = Warped_Slab_Basics.create_mesh_placement_corner_points_type(self, 5, min_x, max_x, min_y, max_y, co_co_mesh, overlap_long, overlap_trans)

                     if idx_line == 0 and i_col > 0  and  i_col < anz_long - 1:#2. - n-1.slab     #type 13
                        tmp_corner_points = Warped_Slab_Basics.create_mesh_placement_corner_points_type(self, 13, min_x, max_x, min_y, max_y, co_co_mesh, overlap_long, overlap_trans)

                     if idx_line == 0 and i_col == anz_long - 1:#n.slab     #type 6
                        tmp_corner_points = Warped_Slab_Basics.create_mesh_placement_corner_points_type(self, 6, min_x, max_x, min_y, max_y, co_co_mesh, overlap_long, overlap_trans)

                #L:1-Q:2
                if anz_long == 1 and anz_trans == 2:
                    if idx_line == 0 and i_col == 0:#unten      #type 2
                        tmp_corner_points = Warped_Slab_Basics.create_mesh_placement_corner_points_type(self, 2, min_x, max_x, min_y, max_y, co_co_mesh, overlap_long, overlap_trans)
 
                    if idx_line == 1 and i_col == 0:#oben       #type 3
                        tmp_corner_points = Warped_Slab_Basics.create_mesh_placement_corner_points_type(self, 3, min_x, max_x, min_y, max_y, co_co_mesh, overlap_long, overlap_trans)

                #L:1-Q:>2
                if anz_long == 1 and anz_trans > 2:
                    if idx_line == 0 and i_col == 0:#links      #type 2
                        tmp_corner_points = Warped_Slab_Basics.create_mesh_placement_corner_points_type(self, 2, min_x, max_x, min_y, max_y, co_co_mesh, overlap_long, overlap_trans)

                    if idx_line > 0 and idx_line < anz_trans - 1 and i_col == 0:#mitte      #type 4
                        tmp_corner_points = Warped_Slab_Basics.create_mesh_placement_corner_points_type(self, 4, min_x, max_x, min_y, max_y, co_co_mesh, overlap_long, overlap_trans)

                    if idx_line == anz_trans - 1 and i_col == 0:#rechts       #type 3
                        tmp_corner_points = Warped_Slab_Basics.create_mesh_placement_corner_points_type(self, 3, min_x, max_x, min_y, max_y, co_co_mesh, overlap_long, overlap_trans)

                #L:2-Q:2
                if anz_long == 2 and anz_trans == 2:
                    if idx_line == 1 and i_col == 0:#links-oben     #type 8
                        tmp_corner_points = Warped_Slab_Basics.create_mesh_placement_corner_points_type(self, 8, min_x, max_x, min_y, max_y, co_co_mesh, overlap_long, overlap_trans)

                    if idx_line == 0 and i_col == 0:#links-unten        #type 7
                        tmp_corner_points = Warped_Slab_Basics.create_mesh_placement_corner_points_type(self, 7, min_x, max_x, min_y, max_y, co_co_mesh, overlap_long, overlap_trans)

                    if idx_line == 0 and i_col == 1:#rechts-unten       #type 9
                        tmp_corner_points = Warped_Slab_Basics.create_mesh_placement_corner_points_type(self, 9, min_x, max_x, min_y, max_y, co_co_mesh, overlap_long, overlap_trans)

                    if idx_line == 1 and i_col == 1:#rechts-oben        #type 10
                        tmp_corner_points = Warped_Slab_Basics.create_mesh_placement_corner_points_type(self, 10, min_x, max_x, min_y, max_y, co_co_mesh, overlap_long, overlap_trans)

                #L:>2-Q:2
                if anz_long > 2 and anz_trans == 2:
                    if idx_line == 0 and i_col == 0:#links-unten        #type 7
                        tmp_corner_points = Warped_Slab_Basics.create_mesh_placement_corner_points_type(self, 7, min_x, max_x, min_y, max_y, co_co_mesh, overlap_long, overlap_trans)

                    if idx_line == 0 and i_col > 0 and i_col < anz_long - 1 :#mitte-unten       #type 14
                        tmp_corner_points = Warped_Slab_Basics.create_mesh_placement_corner_points_type(self, 14, min_x, max_x, min_y, max_y, co_co_mesh, overlap_long, overlap_trans)

                    if idx_line == 0 and i_col == anz_long - 1:#rechts-unten        #type 9
                        tmp_corner_points = Warped_Slab_Basics.create_mesh_placement_corner_points_type(self, 9, min_x, max_x, min_y, max_y, co_co_mesh, overlap_long, overlap_trans)

                    if idx_line == 1 and i_col == 0:#links-oben     #type 8
                        tmp_corner_points = Warped_Slab_Basics.create_mesh_placement_corner_points_type(self, 8, min_x, max_x, min_y, max_y, co_co_mesh, overlap_long, overlap_trans)
 
                    if idx_line == 1 and i_col > 0 and i_col < anz_long - 1 :#mitte-oben        #type 15
                        tmp_corner_points = Warped_Slab_Basics.create_mesh_placement_corner_points_type(self, 15, min_x, max_x, min_y, max_y, co_co_mesh, overlap_long, overlap_trans)

                    if idx_line == 1 and i_col == anz_long - 1:#rechts-oben     #type 10
                        tmp_corner_points = Warped_Slab_Basics.create_mesh_placement_corner_points_type(self, 10, min_x, max_x, min_y, max_y, co_co_mesh, overlap_long, overlap_trans)

                #L:2-Q:>2
                if anz_long == 2 and anz_trans > 2:
                    if idx_line == 0 and i_col == 0:#links-unten        #type 7
                        tmp_corner_points = Warped_Slab_Basics.create_mesh_placement_corner_points_type(self, 7, min_x, max_x, min_y, max_y, co_co_mesh, overlap_long, overlap_trans)

                    if idx_line > 0 and idx_line < anz_trans - 1 and i_col == 0:#links-mitte        #type 11
                        tmp_corner_points = Warped_Slab_Basics.create_mesh_placement_corner_points_type(self, 11, min_x, max_x, min_y, max_y, co_co_mesh, overlap_long, overlap_trans)

                    if idx_line == anz_trans - 1 and i_col == 0:#links-oben     #type 8
                        tmp_corner_points = Warped_Slab_Basics.create_mesh_placement_corner_points_type(self, 8, min_x, max_x, min_y, max_y, co_co_mesh, overlap_long, overlap_trans)

                    if idx_line == 0 and i_col == anz_long - 1 and i_col == 1:#rechts-unten        #type 9
                        tmp_corner_points = Warped_Slab_Basics.create_mesh_placement_corner_points_type(self, 9, min_x, max_x, min_y, max_y, co_co_mesh, overlap_long, overlap_trans)

                    if idx_line > 0 and idx_line < anz_trans - 1 and i_col == 1:#rechts-mitte        #type 12
                        tmp_corner_points = Warped_Slab_Basics.create_mesh_placement_corner_points_type(self, 12, min_x, max_x, min_y, max_y, co_co_mesh, overlap_long, overlap_trans)

                    if idx_line == anz_trans - 1 and i_col == 1:#rechts-oben     #type 10
                        tmp_corner_points = Warped_Slab_Basics.create_mesh_placement_corner_points_type(self, 10, min_x, max_x, min_y, max_y, co_co_mesh, overlap_long, overlap_trans)
 
                 #L:>3-Q:>3
                if anz_long > 2 and anz_trans > 2:
                    if idx_line == 0 and i_col == 0:#links-unten        #type 7
                        tmp_corner_points = Warped_Slab_Basics.create_mesh_placement_corner_points_type(self, 7, min_x, max_x, min_y, max_y, co_co_mesh, overlap_long, overlap_trans)

                    if idx_line == 0 and i_col > 0 and i_col < anz_long - 1 :#mitte-unten       #type 14
                        tmp_corner_points = Warped_Slab_Basics.create_mesh_placement_corner_points_type(self, 14, min_x, max_x, min_y, max_y, co_co_mesh, overlap_long, overlap_trans)

                    if idx_line == 0 and i_col == anz_long - 1:#rechts-unten        #type 9
                        tmp_corner_points = Warped_Slab_Basics.create_mesh_placement_corner_points_type(self, 9, min_x, max_x, min_y, max_y, co_co_mesh, overlap_long, overlap_trans)

                    if idx_line > 0 and idx_line < anz_trans - 1 and i_col == 0:#links-mitte        #type 11
                        tmp_corner_points = Warped_Slab_Basics.create_mesh_placement_corner_points_type(self, 11, min_x, max_x, min_y, max_y, co_co_mesh, overlap_long, overlap_trans)
 
                    if idx_line > 0 and idx_line < anz_trans - 1 and  i_col > 0 and i_col < anz_long - 1:#links-mitte        #type 16
                        tmp_corner_points = Warped_Slab_Basics.create_mesh_placement_corner_points_type(self, 16, min_x, max_x, min_y, max_y, co_co_mesh, overlap_long, overlap_trans)

                    if idx_line > 0 and idx_line < anz_trans - 1 and i_col == anz_long - 1:#rechts-mitte        #type 12
                        tmp_corner_points = Warped_Slab_Basics.create_mesh_placement_corner_points_type(self, 12, min_x, max_x, min_y, max_y, co_co_mesh, overlap_long, overlap_trans)

                    if idx_line == anz_trans - 1 and i_col == 0:#links-oben     #type 8
                        tmp_corner_points = Warped_Slab_Basics.create_mesh_placement_corner_points_type(self, 8, min_x, max_x, min_y, max_y, co_co_mesh, overlap_long, overlap_trans)

                    if idx_line == anz_trans - 1  and i_col > 0 and i_col < anz_long - 1 :#mitte-oben        #type 15
                        tmp_corner_points = Warped_Slab_Basics.create_mesh_placement_corner_points_type(self, 15, min_x, max_x, min_y, max_y, co_co_mesh, overlap_long, overlap_trans)

                    if idx_line == anz_trans - 1 and i_col == anz_long - 1:#rechts-oben     #type 10
                        tmp_corner_points = Warped_Slab_Basics.create_mesh_placement_corner_points_type(self, 10, min_x, max_x, min_y, max_y, co_co_mesh, overlap_long, overlap_trans)

                reinf_mesh_corner_points.append(tmp_corner_points)
                    

              #  tmp_corner_points = []

            start_y = start_y + mesh_width
        

        
        for indx in reinf_mesh_corner_points:

            #transform polyline2d_2_polygon2d
            polyline_2d = Transform_Basics.point2d_2_polyline2d(indx)

            #transform polyline2d_2_polygon3d
            polygon_area_3d = Transform_Basics.polyline2d_2_polygon3d(polyline_2d)

            minmax, err = AllplanGeo.CalcMinMax(polyline_2d)
            mesh_len = minmax.Max.X - minmax.Min.X
            mesh_wid = minmax.Max.Y - minmax.Min.Y

            plane_mesh_placement = AllplanReinf.PlaneMeshPlacement(1,
                                                                    AllplanReinf.ReinforcementShapeBuilder.GetMeshData(mesh_type),
                                                                    mesh_len, mesh_wid,
                                                                    polygon_area_3d)
            #move - concrete-cover
            if reinf_id == 3:
                delta_z = reinforcement_cover_top
            else:
                delta_z = + self.flange_depth - reinforcement_cover_bottom
            plane_mesh_placement.Move(AllplanGeo.Vector3D(0., 0., - delta_z))

            reinf_ele_list.append(plane_mesh_placement)
            Select_Basics.create_com_prop_layer_reinf(reinf_ele_list, layer_mesh)


        return reinf_ele_list


    def create_mesh_placement_corner_points_type(self, type, min_x, max_x, min_y, max_y, co_co_mesh, overlap_long, overlap_trans): 
        """
        Create the plane mesh placement corner points selected by types
        """

        tmp_corner_points = []

        if type == 1:
            diff_x1 = self.recess_list_values[3]  
            diff_y1 = self.recess_list_values[2]
            diff_x2 = self.recess_list_values[5]  
            diff_y2 = self.recess_list_values[4]
            diff_x3 = self.recess_list_values[1]  
            diff_y3 = self.recess_list_values[0]
            diff_x4 = self.recess_list_values[7]  
            diff_y4 = self.recess_list_values[6]
            tmp_corner_points.append(AllplanGeo.Point2D(min_x + co_co_mesh, min_y + co_co_mesh + diff_y1))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x + co_co_mesh + diff_x1, min_y + co_co_mesh + diff_y1))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x + co_co_mesh + diff_x1, min_y + co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x - co_co_mesh - diff_x2, min_y + co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x - co_co_mesh - diff_x2, min_y + co_co_mesh + diff_y2))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x - co_co_mesh, min_y + co_co_mesh  + diff_y2))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x - co_co_mesh, max_y - diff_y4 - co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x - co_co_mesh - diff_x4, max_y - diff_y4 - co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x - co_co_mesh - diff_x4, max_y - co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x + co_co_mesh + diff_x3, max_y - co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x + co_co_mesh + diff_x3, max_y - diff_y3 - co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x + co_co_mesh, max_y - diff_y3 - co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x + co_co_mesh, min_y + co_co_mesh + diff_y1))

        if type == 2:
            diff_x1 = self.recess_list_values[3]  
            diff_y1 = self.recess_list_values[2]
            diff_x2 = self.recess_list_values[5]  
            diff_y2 = self.recess_list_values[4]
            tmp_corner_points.append(AllplanGeo.Point2D(min_x + co_co_mesh, min_y + co_co_mesh + diff_y1))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x + co_co_mesh + diff_x1, min_y + co_co_mesh + diff_y1))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x + co_co_mesh + diff_x1, min_y + co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x - co_co_mesh - diff_x2, min_y + co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x - co_co_mesh - diff_x2, min_y + co_co_mesh + diff_y2))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x - co_co_mesh, min_y + co_co_mesh  + diff_y2))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x - co_co_mesh, max_y + overlap_trans / 2.))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x + co_co_mesh, max_y + overlap_trans / 2.))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x + co_co_mesh, min_y + co_co_mesh + diff_y1))
 
        if type == 3:
            diff_x1 = self.recess_list_values[1]  
            diff_y1 = self.recess_list_values[0]
            diff_x2 = self.recess_list_values[7]  
            diff_y2 = self.recess_list_values[6]
            tmp_corner_points.append(AllplanGeo.Point2D(min_x + co_co_mesh, min_y + co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x - co_co_mesh, min_y + co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x - co_co_mesh, max_y - diff_y2 - co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x - co_co_mesh - diff_x2, max_y - diff_y2 - co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x - co_co_mesh - diff_x2, max_y - co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x + co_co_mesh + diff_x1, max_y - co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x + co_co_mesh + diff_x1, max_y - diff_y1 - co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x + co_co_mesh, max_y - diff_y1 - co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x + co_co_mesh, min_y + co_co_mesh))

        if type == 4:
            tmp_corner_points.append(AllplanGeo.Point2D(min_x + co_co_mesh, min_y - overlap_trans / 2.))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x - co_co_mesh, min_y - overlap_trans / 2.))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x - co_co_mesh, max_y + overlap_trans / 2.))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x + co_co_mesh, max_y + overlap_trans / 2.))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x + co_co_mesh, min_y - overlap_trans / 2.))

        if type == 5:
            diff_x1 = self.recess_list_values[3]  
            diff_y1 = self.recess_list_values[2]
            diff_x2 = self.recess_list_values[1]  
            diff_y2 = self.recess_list_values[0]
            tmp_corner_points.append(AllplanGeo.Point2D(min_x + co_co_mesh, min_y + co_co_mesh + diff_y1))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x + co_co_mesh + diff_x1, min_y + co_co_mesh + diff_y1))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x + co_co_mesh + diff_x1, min_y + co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x + overlap_long / 2., min_y + co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x + overlap_long / 2., max_y - co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x + co_co_mesh + diff_x2, max_y - co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x + co_co_mesh + diff_x2, max_y - diff_y2 - co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x + co_co_mesh, max_y - diff_y2 - co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x + co_co_mesh, min_y + co_co_mesh + diff_y1))

        if type == 6:
            diff_x1 = self.recess_list_values[5]  
            diff_y1 = self.recess_list_values[4]
            diff_x2 = self.recess_list_values[7]  
            diff_y2 = self.recess_list_values[6]
            tmp_corner_points.append(AllplanGeo.Point2D(min_x - overlap_long / 2., min_y + co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x - co_co_mesh - diff_x1, min_y + co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x - co_co_mesh - diff_x1, min_y + co_co_mesh + diff_y1))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x - co_co_mesh, min_y + co_co_mesh  + diff_y1))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x - co_co_mesh, max_y - diff_y2 - co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x - co_co_mesh - diff_x2, max_y - diff_y2 - co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x - co_co_mesh - diff_x2, max_y - co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x - overlap_long / 2., max_y - co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x - overlap_long / 2., min_y + co_co_mesh))

        if type == 7:
            diff_x = self.recess_list_values[3]  
            diff_y = self.recess_list_values[2]
            tmp_corner_points.append(AllplanGeo.Point2D(min_x + co_co_mesh, min_y + diff_y + co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x + diff_x + co_co_mesh, min_y + diff_y + co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x + diff_x + co_co_mesh, min_y + co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x + overlap_long / 2., min_y + co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x + overlap_long / 2., max_y + overlap_trans / 2.))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x + co_co_mesh, max_y + overlap_trans / 2.))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x + co_co_mesh, min_y + diff_y + co_co_mesh))

        if type == 8:
            diff_x = self.recess_list_values[1]  
            diff_y = self.recess_list_values[0]
            tmp_corner_points.append(AllplanGeo.Point2D(min_x + co_co_mesh, min_y - overlap_trans / 2.))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x + overlap_long / 2., min_y - overlap_trans / 2.))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x + overlap_long / 2., max_y - co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x + diff_x + co_co_mesh, max_y - co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x + diff_x + co_co_mesh, max_y - diff_y - co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x + co_co_mesh, max_y - diff_y - co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x + co_co_mesh, min_y - overlap_trans / 2.))

        if type == 9:
            diff_x = self.recess_list_values[5]  
            diff_y = self.recess_list_values[4]
            tmp_corner_points.append(AllplanGeo.Point2D(min_x - overlap_long / 2., min_y + co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x - diff_x - co_co_mesh, min_y + co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x - diff_x - co_co_mesh, min_y + diff_y + co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x - co_co_mesh, min_y + diff_y + co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x - co_co_mesh, max_y + overlap_trans / 2.))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x - overlap_long / 2., max_y + overlap_trans / 2.))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x - overlap_long / 2., min_y + co_co_mesh))

        if type == 10:
            diff_x = self.recess_list_values[7]  
            diff_y = self.recess_list_values[6]
            tmp_corner_points.append(AllplanGeo.Point2D(min_x - overlap_long / 2., min_y - overlap_trans / 2.))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x - co_co_mesh, min_y - overlap_trans / 2.))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x - co_co_mesh, max_y - diff_y - co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x - diff_x - co_co_mesh, max_y - diff_y - co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x - diff_x - co_co_mesh, max_y - co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x - overlap_long / 2., max_y - co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x - overlap_long / 2., min_y - overlap_trans / 2.))

        if type == 11:
            tmp_corner_points.append(AllplanGeo.Point2D(min_x + co_co_mesh, min_y - overlap_trans / 2.))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x + overlap_long / 2., min_y - overlap_trans / 2.))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x + overlap_long / 2., max_y + overlap_trans / 2.))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x + co_co_mesh,  max_y + overlap_trans / 2.))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x + co_co_mesh, min_y - overlap_trans / 2.))

        if type == 12:
            tmp_corner_points.append(AllplanGeo.Point2D(min_x - overlap_long / 2., min_y - overlap_trans / 2.))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x - co_co_mesh, min_y - overlap_trans / 2.))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x - co_co_mesh, max_y + overlap_trans / 2.))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x - overlap_long / 2.,  max_y + overlap_trans / 2.))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x - overlap_long / 2., min_y - overlap_trans / 2.))

        if type == 13:
            tmp_corner_points.append(AllplanGeo.Point2D(min_x - overlap_long / 2., min_y + co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x + overlap_long / 2., min_y + co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x + overlap_long / 2., max_y - co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x - overlap_long / 2., max_y - co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x - overlap_long / 2., min_y + co_co_mesh))

        if type == 14:
            tmp_corner_points.append(AllplanGeo.Point2D(min_x - overlap_long / 2., min_y + co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x + overlap_long / 2., min_y + co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x + overlap_long / 2., max_y + overlap_trans / 2.))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x - overlap_long / 2., max_y + overlap_trans / 2.))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x - overlap_long / 2., min_y + co_co_mesh))

        if type == 15:
            tmp_corner_points.append(AllplanGeo.Point2D(min_x - overlap_long / 2., min_y - overlap_trans / 2.))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x + overlap_long / 2., min_y - overlap_trans / 2.))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x + overlap_long / 2., max_y - co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x - overlap_long / 2., max_y - co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x - overlap_long / 2., min_y - overlap_trans / 2.))

        if type == 16:
            tmp_corner_points.append(AllplanGeo.Point2D(min_x - overlap_long / 2., min_y - overlap_trans / 2.))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x + overlap_long / 2., min_y - overlap_trans / 2.))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x + overlap_long / 2., max_y + overlap_trans / 2.))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x - overlap_long / 2., max_y + overlap_trans / 2.))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x - overlap_long / 2., min_y - overlap_trans / 2.))

        if type == 8911:
            diff_x1 = self.recess_list_values[2]  
            diff_y1 = self.recess_list_values[3]
            diff_x2 = self.recess_list_values[0]  
            diff_y2 = self.recess_list_values[1]
            tmp_corner_points.append(AllplanGeo.Point2D(min_x + co_co_mesh, min_y + co_co_mesh + diff_y1))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x + co_co_mesh + diff_x1, min_y + co_co_mesh + diff_y1))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x + co_co_mesh + diff_x1, min_y + co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x - co_co_mesh - diff_x2, min_y + co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x - co_co_mesh - diff_x2, min_y + co_co_mesh + diff_y2))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x - co_co_mesh, min_y + co_co_mesh  + diff_y2))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x - co_co_mesh, max_y + overlap_trans / 2.))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x + co_co_mesh, max_y + overlap_trans / 2.))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x + co_co_mesh, min_y + co_co_mesh + diff_y1))

        if type == 8912:
            diff_x1 = self.recess_list_values[4]  
            diff_y1 = self.recess_list_values[5]
            diff_x2 = self.recess_list_values[6]  
            diff_y2 = self.recess_list_values[7]
            tmp_corner_points.append(AllplanGeo.Point2D(min_x + co_co_mesh, min_y))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x - co_co_mesh, min_y))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x - co_co_mesh, max_y - diff_y2 - co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x - co_co_mesh - diff_x2, max_y - diff_y2 - co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(max_x - co_co_mesh - diff_x2, max_y - co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x + co_co_mesh + diff_x1, max_y - co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x + co_co_mesh + diff_x1, max_y - diff_y1 - co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x + co_co_mesh, max_y - diff_y1 - co_co_mesh))
            tmp_corner_points.append(AllplanGeo.Point2D(min_x + co_co_mesh, min_y))



        return tmp_corner_points


    def create_reinforcement_tendon(self, position, count, start_place_pnt_local, concrete_cover_props, start_nr, range_offset):

        placement_tendon = []

        for ianz in range(start_nr, ( count + range_offset ) * 3, 3):
            shape_props = ReinforcementShapeProperties.rebar(self.row_diameter_field[ianz - 1], self.bending_roller, self.steel_grade, -1, AllplanReinf.BendingShapeType.LongitudinalBar)

            start_place_pnt_local.Z = start_place_pnt_local.Z + self.row_distance_field[ianz - 1]
            shape = DoubleTeeBeamShapeBuilder.create_long_bar(0, self.overall_length, start_place_pnt_local,
                                                                        shape_props, concrete_cover_props)

            placement = AllplanReinf.BarPlacement(position, 1, 
                                                    AllplanGeo.Vector3D(), 
                                                    start_place_pnt_local,
                                                    start_place_pnt_local, 
                                                    shape)

            placement_tendon.append(placement)

        return placement_tendon
        

 
#################################
 #area reinforcement
########################################
 #   def create_area_reinforcement_polyline(self, recess_list_exist, recess_list_values):
    def create_area_reinforcement_polyline(self):
        """
        create the polyline for area reinforcement
        """
        #create the bypass-polyline for area reinforcement
        polyline = AllplanGeo.Polyline2D()

        for idx in range(0, 4):# durchlauf ecke.1-4
            if idx == 0:
                if self.recess_list_exist[idx] == 1:
                    polyline  += AllplanGeo.Point2D(self.recess_list_values [idx + 1], 0.)
                    startpoint = AllplanGeo.Point2D(self.recess_list_values [idx + 1], 0.)

                    polyline += AllplanGeo.Point2D(self.recess_list_values [idx + 1], self.recess_list_values [idx])
                    polyline += AllplanGeo.Point2D(0.                               , self.recess_list_values [idx])
                else:
                    polyline += AllplanGeo.Point2D(0., 0.)
                    startpoint = AllplanGeo.Point2D(0., 0.)

            if idx == 1:
                if self.recess_list_exist[idx] == 1:
                    polyline += AllplanGeo.Point2D(0.                                , self.overall_width - self.recess_list_values [idx + 1])
                    polyline += AllplanGeo.Point2D(self.recess_list_values [idx + 2] , self.overall_width - self.recess_list_values [idx + 1])
                    polyline += AllplanGeo.Point2D(self.recess_list_values [idx + 2] , self.overall_width)
                else:
                    polyline += AllplanGeo.Point2D(0., self.overall_width)

            if idx == 2:
                if self.recess_list_exist[idx] == 1:
                    polyline += AllplanGeo.Point2D(self.overall_length - self.recess_list_values [idx + 3]   , self.overall_width)
                    polyline += AllplanGeo.Point2D(self.overall_length - self.recess_list_values [idx + 3]   , self.overall_width - self.recess_list_values [idx + 2])
                    polyline += AllplanGeo.Point2D(self.overall_length                                       , self.overall_width - self.recess_list_values [idx + 2])
                else:
                    polyline += AllplanGeo.Point2D(self.overall_length, self.overall_width)

            if idx == 3:
                if self.recess_list_exist[idx] == 1:
                    polyline += AllplanGeo.Point2D(self.overall_length                                       , self.recess_list_values [idx + 3])
                    polyline += AllplanGeo.Point2D(self.overall_length - self.recess_list_values [idx + 4]   , self.recess_list_values [idx + 3])
                    polyline += AllplanGeo.Point2D(self.overall_length - self.recess_list_values [idx + 4]   , 0.)
                else:
                    polyline += AllplanGeo.Point2D(self.overall_length, 0.)
        
        # Endpunkt == Startpunkt
        polyline += startpoint

        #place the geo-model to the position for reinf-rules-congruent
        self.polyline_area = AllplanGeo.Polyline2D()
        hlp_pnt = AllplanGeo.Point2D()
        fact = -1.
        dist_x = self.overall_width

        for idx in range(0, polyline.LineCount() + 1):
            hlp_pnt = polyline.GetPoint(idx)
            hlp_pnt.Y = hlp_pnt.Y * fact + dist_x
            self.polyline_area += hlp_pnt

        return 


    def create_area_reinforcement(self, build_ele_list, 
                                    diameter, distance,
                                    reinforcement_cover_top,
                                    reinforcement_cover_bottom,
                                    reinforcement_cover_left,
                                    reinforcement_cover_right,
                                    placement_cover_left,
                                    placement_cover_right,
                                    reinf_id,
                                    pos_nr,
                                    layer_name,
                                    idx = 2, idir = 1):
        """
        Create the area reinforcement elements

        Args:
            build_ele_list:    the building element.
        """

        #----------------- Create the reinforcement
        build_ele_list[idx].bar_max_length = []
        bar_max_length = build_ele_list[idx].BarMaxLength.value
        overlap        = build_ele_list[idx].BarOverlap.value

        if overlap == 0:
            settings = AllplanReinf.ReinforcementSettings

            anchorage_service = AllplanReinf.AnchorageLengthService()

            anchorage_service.CalculateBar(settings.GetConcreteGrade(),settings.GetSteelGrade(),
                                           diameter, False, 0, 10.)

            overlap = anchorage_service.GetAnchorageLength()

            build_ele_list[idx].BarOverlap.value = overlap

        old_bar_max_length = getattr(build_ele_list[idx], "old_bar_max_length", None)

        if old_bar_max_length != None  and  old_bar_max_length != bar_max_length:
            build_ele_list[idx].bar_max_length = []

        build_ele_list[idx].old_bar_max_length = bar_max_length

        reinf_ele_list = []

        # two directions
        if idir == 1:       # QE
            dir_line = AllplanGeo.Line2D(0.,0.,0.,1000.) # QE
        elif  idir == 2:    # LE
            dir_line = AllplanGeo.Line2D(0.,0.,1000.,0.) # LE
            
        #----------------- get the local coordinates of the polygon (base is the direction line)

        minmax = AllplanGeo.MinMax2D()

        loc_poly = AllplanGeo.Polyline2D()

        y_sections = []

        eps = 0.001

        for i in range(self.polyline_area.Count()):
            pnt = AllplanGeo.TransformCoord.PointLocal(dir_line, self.polyline_area.GetPoint(i))
            minmax   += pnt
            loc_poly += pnt

            insert = False

            for j in range(len(y_sections)):
                if abs(pnt.Y - y_sections[j]) < eps:
                    insert = True
                    break

                elif pnt.Y < y_sections[j]:
                    insert = True

                    y_sections.insert(j,pnt.Y)

                    break

            if not insert:
                y_sections.append(pnt.Y)

        x_start = minmax.GetMin().X
        x_end   = minmax.GetMax().X

        #----------------- calculate the placements

        shape_props = ReinforcementShapeProperties.rebar(diameter, self.bending_roller, self.steel_grade, -1,
                                                            AllplanReinf.BendingShapeType.LongitudinalBar)

        old_bar_max_length = []
        old_bar_max_length.extend(build_ele_list[idx].bar_max_length)

        build_ele_list[idx].bar_max_length.clear()

        max_length_index = 0

        for i_sect in range(len(y_sections) - 1):
            y_start = y_sections[i_sect] + placement_cover_left + diameter / 2
            y_end = y_sections[i_sect + 1] - placement_cover_right - diameter / 2

            place_length = y_end - y_start

            #----------------- calculate the start end end bar line

            bar_lines = []

            while True:
                intersect_pnt = []

                intersect_line = AllplanGeo.Line2D(x_start, y_start, x_end, y_start)

                for i in range(loc_poly.Count() - 1):
                    result, inter_pnt = AllplanGeo.IntersectionCalculus(loc_poly.GetLine(i), intersect_line)

                    if result:
                        intersect_pnt.append(inter_pnt)

                if len(intersect_pnt) > 1:
                    bar_pnt1 = AllplanGeo.TransformCoord.PointGlobal(dir_line, intersect_pnt[0])
                    bar_pnt2 = AllplanGeo.TransformCoord.PointGlobal(dir_line, intersect_pnt[1])

                    # used by shape 3
                    if reinf_id == self.cond_area_reinf_reinf_id_3 or reinf_id == self.cond_area_reinf_reinf_id_390: 
                        bar_pnt1.Z = - ( reinforcement_cover_top + diameter / 2)
                        bar_pnt2.Z = - ( reinforcement_cover_top + diameter / 2)
                    # used by shape 4
                    if reinf_id == self.cond_area_reinf_reinf_id_4 or reinf_id == self.cond_area_reinf_reinf_id_490: 
                        bar_pnt1.Z = - self.flange_depth + ( reinforcement_cover_bottom + diameter / 2)
                        bar_pnt2.Z = - self.flange_depth + ( reinforcement_cover_bottom + diameter / 2)

                    bar_line = AllplanGeo.Line3D(bar_pnt1, bar_pnt2)  
                    bar_line.TrimStart(reinforcement_cover_left)
                    bar_line.TrimEnd(reinforcement_cover_right)

                    bar_lines.append(bar_line)

                if y_start == y_end:
                    break

                y_start = y_end

            if len(bar_lines) == 2:
                place_vec_bottom = AllplanGeo.Vector3D(bar_lines[0].StartPoint, bar_lines[1].StartPoint)
                place_vec_top    = AllplanGeo.Vector3D(bar_lines[0].EndPoint, bar_lines[1].EndPoint)

                start_len = AllplanGeo.CalcLength(bar_lines[0])
                end_len   = AllplanGeo.CalcLength(bar_lines[1])

                max_length = bar_max_length if max_length_index >= len(old_bar_max_length) else \
                                old_bar_max_length[max_length_index]

                count = int(place_length / distance)

                #----------------- cut the placements

                while start_len > max_length  or  end_len > max_length:
                        
                    count = int(place_length / distance)
                    if start_len < max_length:
                        if count == 0: break

                        bar_line1, bar_line2, delta_vec_bottom, delta_vec_top, poly_count = \
                            Warped_Slab_Basics.get_poly_bar_lines(self, bar_lines[0], bar_lines[1], max_length,
                                                    place_vec_bottom, place_vec_top, count, True)

                        placement = Warped_Slab_Basics.append_polygonal_placement(self, bar_line1, bar_line2, shape_props, poly_count + 1, pos_nr)
                        reinf_ele_list.extend(placement)
                        Select_Basics.create_com_prop_layer_reinf(reinf_ele_list, layer_name)

                        bar_line2.StartPoint = bar_line2.StartPoint + delta_vec_bottom
                        bar_line2.EndPoint   = bar_line2.EndPoint + delta_vec_top

                        bar_lines[0] = bar_line2

                        start_len = AllplanGeo.CalcLength(bar_line2)

                        count -= poly_count - 1

                    elif end_len < max_length:
                        if count == 0: break
                        bar_line1, bar_line2, delta_vec_bottom, delta_vec_top, poly_count = \
                            Warped_Slab_Basics.get_poly_bar_lines(self, bar_lines[1], bar_lines[0], max_length,
                                                    place_vec_bottom, place_vec_top, count, False)

                        placement = Warped_Slab_Basics.append_polygonal_placement(self,bar_line1, bar_line2, shape_props, poly_count + 1, pos_nr)
                        reinf_ele_list.extend(placement)
                        Select_Basics.create_com_prop_layer_reinf(reinf_ele_list, layer_name)

                        bar_line1.StartPoint = bar_line1.StartPoint - delta_vec_bottom
                        bar_line1.EndPoint   = bar_line1.EndPoint - delta_vec_top

                        bar_lines[1] = bar_line1

                        end_len = AllplanGeo.CalcLength(bar_line1)

                        count -= poly_count - 1

 
                    #----------------- create the placement

                    place_start_pnt = bar_lines[0].StartPoint
                    place_end_pnt   = bar_lines[1].StartPoint

                    shape1, start_len = Warped_Slab_Basics.cut_shape_pol_from_bar_line(self, start_len, bar_lines[0],
                                                                            shape_props, max_length)

                    bar_lines[1].TrimStart(max_length)

                    end_len -= max_length

                    reinf_ele_list.append(
                        AllplanReinf.BarPlacement(pos_nr, count + 1, place_vec_bottom / count,
                                                    place_start_pnt, place_end_pnt, shape1))
                    pos_nr += 1
                    Select_Basics.create_com_prop_layer_reinf(reinf_ele_list, layer_name)

                    bar_lines[0].TrimStart(-overlap)
                    bar_lines[1].TrimStart(-overlap)

                    start_len += overlap
                    end_len   += overlap


                    #----------------- next max length

                    build_ele_list[idx].bar_max_length.append(max_length)

                    max_length_index += 1

                    max_length = bar_max_length if max_length_index >= len(old_bar_max_length) else \
                                    old_bar_max_length[max_length_index]


                #----------------- rest placement

                if abs(AllplanGeo.CalcLength(bar_lines[0]) - AllplanGeo.CalcLength(bar_lines[1])) > eps:
                    placement = Warped_Slab_Basics.append_polygonal_placement(self, bar_lines[0], bar_lines[1], shape_props, count + 1, pos_nr)
                    reinf_ele_list.extend(placement)                                                            
                    Select_Basics.create_com_prop_layer_reinf(reinf_ele_list, layer_name)

                else:
                    place_start_pnt = bar_lines[0].StartPoint
                    place_end_pnt   = bar_lines[1].StartPoint

                    shape, _ = Warped_Slab_Basics.cut_shape_pol_from_bar_line(self, start_len, bar_lines[0],
                                                                                shape_props, max_length)
                    reinf_ele_list.append(
                        AllplanReinf.BarPlacement(pos_nr, count + 1, place_vec_bottom / count,
                                                    place_start_pnt, place_end_pnt, shape))

                    pos_nr += 1
                    Select_Basics.create_com_prop_layer_reinf(reinf_ele_list, layer_name)


        return reinf_ele_list


    def append_polygonal_placement(self, bar_line1, bar_line2, shape_props, count, pos_nr):
        """
        append the polygonal placement to the list

        Args:
            bar_line1:      first bar line
            bar_line2:      second bar line
            shape_props:    shape properties
            count:          bar count
            pos_nr:         position number
        """
        placement_bar = []

        br_list = AllplanUtil.VecDoubleList()

        shape_pol1 = AllplanGeo.Polyline3D()
        shape_pol1 += bar_line1.StartPoint
        shape_pol1 += bar_line1.EndPoint

        shape_pol2 = AllplanGeo.Polyline3D()
        shape_pol2 += bar_line2.StartPoint
        shape_pol2 += bar_line2.EndPoint

        shape1 = AllplanReinf.BendingShape(shape_pol1, br_list, shape_props.diameter,
                                           shape_props.steel_grade, -1,
                                           AllplanReinf.BendingShapeType.LongitudinalBar)

        shape2 = AllplanReinf.BendingShape(shape_pol2, br_list, shape_props.diameter,
                                           shape_props.steel_grade, -1,
                                           AllplanReinf.BendingShapeType.LongitudinalBar)

        placement = AllplanReinf.BarPlacement(pos_nr, count, shape1, shape2)

        placement_bar.append(placement)

        pos_nr += 1

        return placement_bar


    def cut_shape_pol_from_bar_line(self, bar_line_length, bar_line, shape_props, max_length):
        """
        cut the shape polyline from the bar line

        Args:
            bar_line_length: current length of the bar line
            bar_line:        bar line
            shape_props:     shape properties
            max_length:      max bar length
        """

        length = bar_line_length

        if length > max_length:
            length = max_length

        bar_line_length -= max_length

        br_list = AllplanUtil.VecDoubleList()

        shape_pol = AllplanGeo.Polyline3D()
        shape_pol += bar_line.StartPoint

        if bar_line_length > 0:
            bar_line.TrimStart(length)

            shape_pol += bar_line.StartPoint
        else:
            shape_pol += bar_line.EndPoint

        return (AllplanReinf.BendingShape(shape_pol, br_list, shape_props.diameter,
                                          shape_props.steel_grade, -1,
                                          AllplanReinf.BendingShapeType.LongitudinalBar),
                bar_line_length)


    def get_poly_bar_lines(self, bar_line, bar_line2, max_length,
                           place_vec_bottom, place_vec_top, count, is_start_line):
        """
        get the bar lines for the left and right side of a polygonal section

        Args:
            bar_line:           bar line with the mininmal length
            bar_line2:          bar line with the maximal length
            max_length:         max bar length
            place_vec_bottom:   placement vector at the bottom of the placement
            place_vec_top:      placement vector at the top of the placement
            count:              bar count
            is_start_line:      bar line with the minimal length is the start line: true/false
        """

        end_pnt_max_len1 = AllplanGeo.TransformCoord.PointGlobal(bar_line, max_length)
        end_pnt_max_len2 = AllplanGeo.TransformCoord.PointGlobal(bar_line2, max_length)

        line1 = AllplanGeo.Line3D(end_pnt_max_len1, end_pnt_max_len2)
        line2 = AllplanGeo.Line3D(bar_line.EndPoint, bar_line2.EndPoint)

        _, inter_pnt = AllplanGeo.IntersectionCalculus(line1, line2)

        delta_vec_bottom = place_vec_bottom / count
        delta_vec_top    = place_vec_top / count

        if is_start_line:
            pnt_max_len_vec = AllplanGeo.Vector3D(bar_line.EndPoint, inter_pnt)

            move_count = int(pnt_max_len_vec.GetLength() / delta_vec_top.GetLength())

            return (bar_line,
                    AllplanGeo.Line3D(bar_line.StartPoint + delta_vec_bottom * move_count,
                                      bar_line.EndPoint + delta_vec_top * move_count),
                    delta_vec_bottom,
                    delta_vec_top,
                    move_count)

        else:
            pnt_max_len_vec = AllplanGeo.Vector3D(inter_pnt, bar_line.EndPoint)

            move_count = int(pnt_max_len_vec.GetLength() / delta_vec_top.GetLength())

            return (AllplanGeo.Line3D(bar_line.StartPoint - delta_vec_bottom * move_count,
                                      bar_line.EndPoint - delta_vec_top * move_count),
                    bar_line,
                    delta_vec_bottom,
                    delta_vec_top,
                    move_count)


#########################
# Waped Slab Interactor #
#########################      
                    
class Warped_Slab_IA:
    def create_geometry(self):
        """
        Create the element geometries

        Args:
            build_ele:  the building element.
        """

        self.m_model_ele_list           = []

        #create the unwarped slab model
        beam_uws = Warped_Slab_Basics.create_unwarped_slab_model(self)
        if not GeometryValidate.is_valid(beam_uws):                                
           return False

        #create the washes on top
        err, beam_uws = Warped_Slab_Basics.create_unwarped_slab_model_wash(self, beam_uws)
        if not GeometryValidate.is_valid(beam_uws):                                
           return False

        #create the stem offsets
        err, beam_uws = Warped_Slab_Basics.create_unwarped_slab_model_stem_offsets(self, beam_uws)
        if not GeometryValidate.is_valid(beam_uws):                                
           return False

        #create the stem notch
        beam_uws, self.notch_exist, self.notch_list_exist, self.notch_list_values= Warped_Slab_Basics.create_unwarped_slab_model_stem_notch(self, 3, beam_uws)
        if not GeometryValidate.is_valid(beam_uws):                                
           return False

        #calculate the recess parameter   
        beam, self.recess_exist, self.recess_list_exist, self.recess_list_values  = Warped_Slab_Basics.create_unwarped_slab_recess(self, 3, beam_uws)
        if not GeometryValidate.is_valid(beam):                                
           return False

        Warped_Slab_Basics.create_area_reinforcement_polyline(self)

        #set the properties
        com_prop = Select_Basics.create_com_prop(self)  

        self.m_model_ele_list.append(AllplanBasisElements.ModelElement3D(com_prop, beam))

        #volumen erstellen
        polyhed = self.m_model_ele_list[0].GetGeometryObject()
        err = PP_Interpret_Util.set_volume_weight_surface(self, polyhed, 1)

        # create gravity point for sync-parameter
        PP_Interpret_Util.set_gravity_point_sync(self, polyhed, 3)

        # ----center_of_gravity
        self.gravity_coord_ele_list = PP_Interpret_Util.set_gravity_point(self, polyhed, 1)
        if self.gravity_coord_ele_list:
            self.m_model_ele_list.extend(self.gravity_coord_ele_list)

        #copy form original model_ele_list
        self.m_model_ele_list_reserve = self.m_model_ele_list[:]    #lassen, damit was da ist zu modifizieren
        # for 2. loop
        self.m_model_ele_list_reserve_without_reinf = self.m_model_ele_list[:]    #lassen, damit was da ist zu modifizieren

        #refresh palette with new values
  #      self.palette_service.update_palette(-1, True)

        if self.with3dbody: #without body,only reinforcement
            self.m_model_ele_list = []

        return True



    def import_parameter_list(self, build_ele_list, idx_bas = 1, idx_geo = 3, idx_des = 2, idx_reinf = 5):
        """
        import all parameters from the pallete

        Args:
            build_ele:  the building element.
        """

#------------------ assign the geometric parameter
        Select_Basics.import_model_values(self, build_ele_list, idx_bas)  

#------------------ assign the geometry parameter  
        Select_Basics.import_geometry_values(self, build_ele_list, idx_geo) 

        #------------------ calculate the geometrie parameter
        Warped_Slab_Basics.alloc_warped_slabs_geo_values(self, build_ele_list, idx_geo)

        #------------------ calculate the geometrie parameter
        Select_Basics.create_geometry_values_abs_ref(self)

        #------------------ assign the imperial unit parameter
        Select_Basics.alloc_imperial_unit_values(self, build_ele_list, idx_bas)

        #------------------ assign the style parameter
        Select_Basics.import_design_values(self, build_ele_list, idx_des) 

        #------------------ assign the filling parameter
        Select_Basics.import_filling_values(self, build_ele_list, idx_des)  
          
        #------------------ assign the reinforcement parameter
        Warped_Slab_Basics.set_reinforcement_basic_values(self, build_ele_list, idx_reinf)
