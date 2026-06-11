"""
Script for Column_Geo_Found.py
"""

import NemAll_Python_Geometry as AllplanGeo
import GeometryValidate as GeometryValidate
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_Reinforcement as AllplanReinf

from PythonPart import View2D3D, PythonPart
from BuildingElementListService import BuildingElementListService

import StdReinfShapeBuilder.GeneralReinfShapeBuilder as GeneralShapeBuilder
import StdReinfShapeBuilder.LinearBarPlacementBuilder as LinearBarBuilder

from StdReinfShapeBuilder.ConcreteCoverProperties import ConcreteCoverProperties
from StdReinfShapeBuilder.ReinforcementShapeProperties import ReinforcementShapeProperties
from StdReinfShapeBuilder.RotationAngles import RotationAngles

from  .PP_Interpret_Basics import Select_Basics

print('Load BlockFound_Geo_Body.py')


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


def create_element(build_ele_list, build_ele_composite, doc):
    """
    Creation of Volume

    Args:
        build_ele_list:  the building elements
        doc:             input document
    """
    element = found_geo(doc)

    return element.create(build_ele_list, build_ele_composite)



def move_handle(build_ele_list, build_ele_composite, handle_prop, input_pnt, doc):
    """
    Handler for move handle

    Args:
        build_ele_list:  the building element list
        handle:          selected handle.
        dist_pnt:        distance to original place.
        prop_names:      corresponding properties.
        doc:             input document
    """

    build_ele_list[handle_prop.build_ele_index_list[0]].change_property(handle_prop, input_pnt)

    element = found_geo(doc)

    return create_element(build_ele_list, build_ele_composite, doc)


class found_geo():
    """
    Definition of class column_geo
    """

    def __init__(self, doc):
        """
        Initialisation of class column_geo

        Args:
            doc: Input document
        """
        self.m_model_ele_list = []
        self.m_handle_list = []
        self.document = doc

#       initialise the geometrie parameter - increment
        self.lengthincrement = []
        self.widthincrement=[]
        self.thickincrement=[]

        self.incrementwithchamfer=[]
        self.thickincrementchamfer=[]

        self.incrementchamfereccentric=[]
        self.eccentric_incrementchamfer_x=[]
        self.eccentric_incrementchamfer_y=[]


    def create(self, build_ele_list, build_ele_composite):
        """
        Create the elements

        Args:
            build_ele:  the building element.

        Returns:
            tuple  with created elements, handles and reinforcement.
        """
        #print('Create the block_foundation')

        if self.import_parameter_list(build_ele_list) == False:
            return (self.m_model_ele_list, self.m_handle_list)

        if self.create_geometry() == False:
            return (self.m_model_ele_list, self.m_handle_list)

        build_ele_list_indx = 2
        if build_ele_list[build_ele_list_indx].WithReinforcement.value:
            if self.create_reinf_found(build_ele_list) == False:
                return (self.m_model_ele_list, self.m_handle_list)


        #Transformation
        if self.transform_model() == False:
            return (self.m_model_ele_list, self.m_handle_list)  
                  
        return (self.m_model_ele_list, self.m_handle_list)


    def import_parameter_list(self, build_ele_list):
        """
        import all parameters from the pallete

        Args:
            build_ele:  the building element.
        """

        #------------------ assign the geometry parameter        
        Select_Basics.import_geometry_values(self, build_ele_list)
        
        build_ele = build_ele_list[0]

        #------------------ assign the geometrie parameter - block foundation
        self.length                 = build_ele.Length.value
        self.width                  = build_ele.Width.value
        self.thickness              = build_ele.Thickness.value

        #------------------ assign the style parameter
        self.editor                 = build_ele.__Editor__.value
        self.interpreter            = build_ele.__Interpreter__.value        

        #------------------ calculate the geometrie parameter
        self.abs_refpkt_x           = self.local_refpkt_x + self.offset_refpkt_x
        self.abs_refpkt_y           = self.local_refpkt_y + self.offset_refpkt_y
        self.abs_refpkt_z           = self.local_refpkt_z + self.offset_refpkt_z

        #------------------ assign the location movement: manufacture <--> cursor
        self.ref_pnt_x              = self.length / 2
        self.ref_pnt_y              = self.width / 2
        self.ref_pnt_z              = self.abs_refpkt_z

        #------------------- calculate the geometrie parameter
        self.height_from            = self.local_refpkt_z
        self.height_to              = self.height_from - self.thickness

        #------------------ assign the geometrie parameter - body-chamfer
        self.bodywithchamfer        = build_ele.BodyWithChamfer.value

        self.bodychamferwidthlong   = build_ele.BodyChamferWidthLong.value
        self.bodychamferheigthlong  = build_ele.BodyChamferHeigthLong.value
        self.bodychamferwidthtrans  = build_ele.BodyChamferWidthTrans.value
        self.bodychamferheigthtrans = build_ele.BodyChamferHeigthTrans.value


        #------------------ assign the geometrie parameter - sleeve
        self.withsleeve             = build_ele.WithSleeve.value
        self.sleeveeccentric        = build_ele.SleeveEccentric.value

        self.eccentric_sleeve_x     = build_ele.Eccentric_Sleeve_X.value
        self.eccentric_sleeve_y     = build_ele.Eccentric_Sleeve_Y.value

        if self.sleeveeccentric == False:
            self.eccentric_sleeve_x = 0
            self.eccentric_sleeve_y = 0

        self.sleeveslopexy          = build_ele.SleeveSlopeXY.value

        self.lengthsleeve           = build_ele.LengthSleeve.value
        self.widthsleeve            = build_ele.WidthSleeve.value
        self.heigthsleeve           = build_ele.HeigthSleeve.value
        self.centerinsleeve         = build_ele.Center_In_Sleeve.value

        #------------------ assign the geometrie parameter - increment
        self.withincrement                  = build_ele.WithIncrement.value
        self.incrementpieces                = build_ele.IncrementPieces.value


        for ianz in range(1,self.incrementpieces + 1):
            self.lengthincrement.append(eval("build_ele.LengthIncrement" + str(ianz) + "." + "value"))
            self.widthincrement.append(eval("build_ele.WidthIncrement" + str(ianz) + "." + "value"))
            self.thickincrement.append(eval("build_ele.ThickIncrement" + str(ianz) + "." + "value"))
            self.incrementwithchamfer.append(eval("build_ele.IncrementWithChamfer" + str(ianz) + "." + "value"))
            self.thickincrementchamfer.append(eval("build_ele.ThickIncrementChamfer" + str(ianz) + "." + "value"))
            self.incrementchamfereccentric.append(eval("build_ele.IncrementChamferEccentric" + str(ianz) + "." + "value"))
            self.eccentric_incrementchamfer_x.append(eval("build_ele.Eccentric_IncrementChamfer_X" + str(ianz) + "." + "value"))
            self.eccentric_incrementchamfer_y.append(eval("build_ele.Eccentric_IncrementChamfer_Y" + str(ianz) + "." + "value"))

            if self.incrementchamfereccentric[ianz-1] == False:
                self.eccentric_incrementchamfer_x[ianz-1]= 0
                self.eccentric_incrementchamfer_y[ianz-1]= 0


        #------------------ assign the geometrie parameter - baseplate
        self.withplate              = build_ele.WithPlate.value
        self.plateeccentric         = build_ele.PlateEccentric.value

        self.eccentric_plate_x      = build_ele.Eccentric_Plate_X.value
        self.eccentric_plate_y      = build_ele.Eccentric_Plate_Y.value

        if self.plateeccentric == False:
            self.eccentric_plate_x = 0
            self.eccentric_plate_y = 0

        self.lengthplate            = build_ele.LengthPlate.value
        self.widthplate             = build_ele.WidthPlate.value
        self.heigthplate            = build_ele.HeigthPlate.value

        #------------------ assign the style parameter
        Select_Basics.import_design_values(self, build_ele_list) 
        
        #------------------ assign the material parameter
        
        build_ele = build_ele_list[2]
        self.concrete_cover         = build_ele.ConcreteCover.value
        self.bending_roller         = build_ele.BendingRoller.value
        self.concrete_grade         = build_ele.ConcreteGrade.value
        self.steel_grade            = build_ele.SteelGrade.value


        #cColumn-Bottom: Stirrup area 1
        self.length_stir_1          = build_ele.Length_Stir_1.value
        self.diameter_stir_1        = build_ele.Diameter_Stir_1.value
        self.distance_stir_1        = build_ele.Distance_Stir_1.value

        #Column-Bottom: Stirrup area 2
        self.length_stir_2          = build_ele.Length_Stir_2.value
        self.diameter_stir_2        = build_ele.Diameter_Stir_2.value
        self.distance_stir_2        = build_ele.Distance_Stir_2.value

        #Column-Bottom: Stirrup area 3
        self.length_stir_3          = build_ele.Length_Stir_3.value
        self.diameter_stir_3        = build_ele.Diameter_Stir_3.value
        self.distance_stir_3        = build_ele.Distance_Stir_3.value

        #Overlapping
        self.overlapping_longbar    = build_ele.Overlapping_LongBar.value

        #------------------ stirrup: placement II/III
        self.checkboxvbII_III       = build_ele.CheckBoxVBII_III.value


        # determine the global positionnumber
        if self.editor == True or self.interpreter == True:
            self.start_bar_pos = 1
        else:
            self.start_bar_pos = 1

    def create_geometry(self):
        """
        Create the element geometries
        """

        baselevel_z_top     = self.thickness
        baselevel_z_bottom  = baselevel_z_top

        #set the properties
        com_prop = Select_Basics.create_com_prop(self)

        #------------------ create the geometry - column
        #Top-Polygon
        traverse1  = AllplanGeo.Polygon3D()
        traverse1 += AllplanGeo.Point3D(0, 0, 0)
        traverse1 += AllplanGeo.Point3D(self.length , 0, 0)
        traverse1 += AllplanGeo.Point3D(self.length , self.width , 0)
        traverse1 += AllplanGeo.Point3D(0, self.width , 0)
        traverse1 += AllplanGeo.Point3D(0, 0 , 0)

        if not GeometryValidate.is_valid(traverse1):
            return False

        #Bottom-Polygon
        traverse2  = AllplanGeo.Polygon3D()
        traverse2 += AllplanGeo.Point3D(0, 0, 0 - self.thickness)
        traverse2 += AllplanGeo.Point3D(self.length , 0, 0 - self.thickness)
        traverse2 += AllplanGeo.Point3D(self.length , self.width , 0 - self.thickness)
        traverse2 += AllplanGeo.Point3D(0, self.width , 0 - self.thickness)
        traverse2 += AllplanGeo.Point3D(0, 0 , 0 - self.thickness)

        if not GeometryValidate.is_valid(traverse2):
            return False

        err, polyhedron = AllplanGeo.CreatePolyhedron(traverse1, traverse2)

        #chamfer?
        if self.bodywithchamfer == True:
            if self.bodychamferwidthlong != 0.  and self.bodychamferheigthlong  != 0. :
                #------------------ create the geometry - chamfer - longitudinal[0,0,0]
                #first-Polygon: y-z plane (start)
                traverse7  = AllplanGeo.Polygon3D()
                traverse7 += AllplanGeo.Point3D(0, 0, 0 )
                traverse7 += AllplanGeo.Point3D(0, 0, self.bodychamferheigthlong )
                traverse7 += AllplanGeo.Point3D(0, self.bodychamferwidthlong,  self.bodychamferheigthlong)
                traverse7 += AllplanGeo.Point3D(0, 0, 0 )

                if not GeometryValidate.is_valid(traverse7):
                    return False

                #second-Polygon: y-z plane (end)
                traverse8  = AllplanGeo.Polygon3D()
                traverse8 += AllplanGeo.Point3D(self.length, 0, 0 )
                traverse8 += AllplanGeo.Point3D(self.length, 0, self.bodychamferheigthlong )
                traverse8 += AllplanGeo.Point3D(self.length, self.bodychamferwidthlong,  self.bodychamferheigthlong)
                traverse8 += AllplanGeo.Point3D(self.length, 0, 0 )

                if not GeometryValidate.is_valid(traverse8):
                    return False

                err, polyhedronIV = AllplanGeo.CreatePolyhedron(traverse7, traverse8)
                        
                #move the polyhedron-parts in the correct local position and create the polyhedron            
                polyhedronIV = AllplanGeo.Move( polyhedronIV, AllplanGeo.Vector3D(0 ,0, - self.bodychamferheigthlong))

                err, polyhedron = AllplanGeo.MakeSubtraction(polyhedron, polyhedronIV)

                angle_z = AllplanGeo.Angle()
                angle_z.Deg = 180.
                rot_mat = AllplanGeo.Matrix3D()
                rot_mat.SetRotation(AllplanGeo.Line3D(AllplanGeo.Point3D( 0, 0, 0), AllplanGeo.Point3D( 0, 0, 1000)), angle_z)

                polyhedronIV = AllplanGeo.Transform(polyhedronIV, rot_mat)
        
                if not GeometryValidate.is_valid(polyhedronIV):                                
                   return False

                #move the polyhedron-parts in the correct local position and create the polyhedron            
                polyhedronIV = AllplanGeo.Move( polyhedronIV, AllplanGeo.Vector3D(self.length, self.width, 0))

                err, polyhedron = AllplanGeo.MakeSubtraction(polyhedron, polyhedronIV)

            if self.bodychamferwidthtrans != 0. and self.bodychamferheigthtrans != 0. :
                #------------------ create the geometry - chamfer - transversal[0,0,0]
                #first-Polygon: x-z plane (start)
                traverse9  = AllplanGeo.Polygon3D()
                traverse9 += AllplanGeo.Point3D(0, 0, 0)
                traverse9 += AllplanGeo.Point3D(0, 0, self.bodychamferheigthtrans)
                traverse9 += AllplanGeo.Point3D(self.bodychamferwidthtrans, 0,  self.bodychamferheigthtrans)
                traverse9 += AllplanGeo.Point3D(0, 0, 0)

                if not GeometryValidate.is_valid(traverse7):
                    return False

                #second-Polygon: x-z plane (end)
                traverse10  = AllplanGeo.Polygon3D()
                traverse10 += AllplanGeo.Point3D(0, self.width, 0)
                traverse10 += AllplanGeo.Point3D(0, self.width, self.bodychamferheigthtrans)
                traverse10 += AllplanGeo.Point3D(self.bodychamferwidthtrans, self.width, self.bodychamferheigthtrans)
                traverse10 += AllplanGeo.Point3D(0, self.width, 0)

                if not GeometryValidate.is_valid(traverse8):
                    return False

                err, polyhedronV = AllplanGeo.CreatePolyhedron(traverse9, traverse10)
                        
                #move the polyhedron-parts in the correct local position and create the polyhedron            
                polyhedronV = AllplanGeo.Move( polyhedronV, AllplanGeo.Vector3D(0, 0, - self.bodychamferheigthtrans))

                err, polyhedron = AllplanGeo.MakeSubtraction(polyhedron, polyhedronV)

                angle_z = AllplanGeo.Angle()
                angle_z.Deg = 180.
                rot_mat = AllplanGeo.Matrix3D()
                rot_mat.SetRotation(AllplanGeo.Line3D(AllplanGeo.Point3D( 0, 0, 0), AllplanGeo.Point3D( 0, 0, 1000)), angle_z)

                polyhedronV = AllplanGeo.Transform(polyhedronV, rot_mat)
        
                if not GeometryValidate.is_valid(polyhedronV):                                
                   return False

                #move the polyhedron-parts in the correct local position and create the polyhedron            
                polyhedronV = AllplanGeo.Move( polyhedronV, AllplanGeo.Vector3D(self.length, self.width, 0))

                err, polyhedron = AllplanGeo.MakeSubtraction(polyhedron, polyhedronV)

        #sleeve?
        if self.withsleeve == True:
            #------------------ create the geometry - column in global-point [0,0,0]
            #first-Polygon: x-y plane (Bottom)
            traverse3  = AllplanGeo.Polygon3D()
            traverse3 += AllplanGeo.Point3D(0, 0, 0 - self.heigthsleeve)
            traverse3 += AllplanGeo.Point3D(self.lengthsleeve, 0, 0 - self.heigthsleeve)
            traverse3 += AllplanGeo.Point3D(self.lengthsleeve, self.widthsleeve, 0 - self.heigthsleeve)
            traverse3 += AllplanGeo.Point3D(0, self.widthsleeve, 0 - self.heigthsleeve)
            traverse3 += AllplanGeo.Point3D(0, 0, 0 - self.heigthsleeve)

            if not GeometryValidate.is_valid(traverse3):
                return False

            #second-Polygon: y-z plane (Top)
            traverse4  = AllplanGeo.Polygon3D()
            traverse4 += AllplanGeo.Point3D(- self.sleeveslopexy,- self.sleeveslopexy, 0)
            traverse4 += AllplanGeo.Point3D(self.lengthsleeve + self.sleeveslopexy, - self.sleeveslopexy, 0)
            traverse4 += AllplanGeo.Point3D(self.lengthsleeve + self.sleeveslopexy, self.widthsleeve + self.sleeveslopexy, 0)
            traverse4 += AllplanGeo.Point3D(- self.sleeveslopexy, self.widthsleeve + self.sleeveslopexy, 0 )
            traverse4 += AllplanGeo.Point3D(- self.sleeveslopexy, - self.sleeveslopexy, 0)

            if not GeometryValidate.is_valid(traverse4):
                return False

            err, polyhedronII = AllplanGeo.CreatePolyhedron(traverse3, traverse4)
                        
            #move the polyhedron-parts in the correct local position and create the polyhedron            
            polyhedronII = AllplanGeo.Move( polyhedronII, AllplanGeo.Vector3D((self.length - self.lengthsleeve) / 2. + self.eccentric_sleeve_x ,(self.width - self.widthsleeve) / 2.+ self.eccentric_sleeve_y, 0) )

            err, polyhedron = AllplanGeo.MakeSubtraction(polyhedron, polyhedronII)


        #increment with chamfer? - increments?

        for ianz in range(0,self.incrementpieces):

            if self.withincrement == True: 
                #increment with chamfer?
                if self.incrementwithchamfer[ianz] == True: 
                    #------------------ create the geometry - column in global-point [0,0,0]
                    baselevel_z_top     = baselevel_z_bottom
                    baselevel_z_bottom  = baselevel_z_top + self.thickincrementchamfer[ianz]

                    #first-Polygon: x-y plane (Top) is bottom from block foundation (traverse2)

                    #second-Polygon: x-y plane (Bottom)
                    traverse13  = AllplanGeo.Polygon3D()
                    traverse13 += AllplanGeo.Point3D(0, 0, - baselevel_z_bottom)
                    traverse13 += AllplanGeo.Point3D(self.lengthincrement[ianz], 0, - baselevel_z_bottom)
                    traverse13 += AllplanGeo.Point3D(self.lengthincrement[ianz], self.widthincrement[ianz], - baselevel_z_bottom)
                    traverse13 += AllplanGeo.Point3D(0, self.widthincrement[ianz], - baselevel_z_bottom )
                    traverse13 += AllplanGeo.Point3D(0, 0, - baselevel_z_bottom)

                    traverse13 = AllplanGeo.Move( traverse13, AllplanGeo.Vector3D((self.length - self.lengthincrement[ianz]) / 2. + self.eccentric_incrementchamfer_x[ianz]  ,(self.width - self.widthincrement[ianz]) / 2.+ self.eccentric_incrementchamfer_y[ianz], 0) )

                    err, polyhedronVII = AllplanGeo.CreatePolyhedron(traverse2, traverse13)
                        
                    err, polyhedron = AllplanGeo.MakeUnion(polyhedron, polyhedronVII)

                #increments?
                #------------------ create the geometry - column in global-point [0,0,0]
                baselevel_z_top     = baselevel_z_bottom
                baselevel_z_bottom  = baselevel_z_top + self.thickincrement[ianz]

                #first-Polygon: x-y plane (Top)
                traverse11  = AllplanGeo.Polygon3D()
                traverse11 += AllplanGeo.Point3D(0, 0, 0 - baselevel_z_top)
                traverse11 += AllplanGeo.Point3D(self.lengthincrement[ianz], 0, 0 - baselevel_z_top)
                traverse11 += AllplanGeo.Point3D(self.lengthincrement[ianz], self.widthincrement[ianz], 0 - baselevel_z_top)
                traverse11 += AllplanGeo.Point3D(0, self.widthincrement[ianz], 0 - baselevel_z_top)
                traverse11 += AllplanGeo.Point3D(0, 0, 0 - baselevel_z_top)

                if not GeometryValidate.is_valid(traverse11):
                    return False

                #second-Polygon: x-y plane (Bottom)
                traverse12  = AllplanGeo.Polygon3D()
                traverse12 += AllplanGeo.Point3D(0, 0, - baselevel_z_bottom)
                traverse12 += AllplanGeo.Point3D(self.lengthincrement[ianz], 0, - baselevel_z_bottom)
                traverse12 += AllplanGeo.Point3D(self.lengthincrement[ianz], self.widthincrement[ianz], - baselevel_z_bottom)
                traverse12 += AllplanGeo.Point3D(0, self.widthincrement[ianz], - baselevel_z_bottom )
                traverse12 += AllplanGeo.Point3D(0, 0, - baselevel_z_bottom)

                if not GeometryValidate.is_valid(traverse12):
                    return False

                err, polyhedronVI = AllplanGeo.CreatePolyhedron(traverse11, traverse12)

                #save the basic-polygon for the next increment:
                #first-Polygon: x-y plane (Top) is bottom from block foundation (traverse2)
                traverse2  = AllplanGeo.Polygon3D()
                traverse2 += AllplanGeo.Point3D(0, 0, - baselevel_z_bottom)
                traverse2 += AllplanGeo.Point3D(self.lengthincrement[ianz], 0, - baselevel_z_bottom)
                traverse2 += AllplanGeo.Point3D(self.lengthincrement[ianz], self.widthincrement[ianz], - baselevel_z_bottom)
                traverse2 += AllplanGeo.Point3D(0, self.widthincrement[ianz], - baselevel_z_bottom )
                traverse2 += AllplanGeo.Point3D(0, 0, - baselevel_z_bottom)
                #move the traverse2 in the correct local position            
                traverse2 = AllplanGeo.Move( traverse2, AllplanGeo.Vector3D((self.length - self.lengthincrement[ianz]) / 2. + self.eccentric_incrementchamfer_x[ianz] ,(self.width - self.widthincrement[ianz]) / 2.+ self.eccentric_incrementchamfer_y[ianz], 0) )

                                        
                #move the polyhedron-parts in the correct local position and create the polyhedron            
                polyhedronVI = AllplanGeo.Move( polyhedronVI, AllplanGeo.Vector3D((self.length - self.lengthincrement[ianz]) / 2. + self.eccentric_incrementchamfer_x[ianz] ,(self.width - self.widthincrement[ianz]) / 2.+ self.eccentric_incrementchamfer_y[ianz], 0) )

                err, polyhedron = AllplanGeo.MakeUnion(polyhedron, polyhedronVI)



        #baseplate?
        if self.withplate == True: 
            #------------------ create the geometry - column in global-point [0,0,0]
            baselevel_z_top     = baselevel_z_bottom
            baselevel_z_bottom  = baselevel_z_top + self.heigthplate

            #first-Polygon: x-y plane (Top)
            traverse5  = AllplanGeo.Polygon3D()
            traverse5 += AllplanGeo.Point3D(0, 0, 0 - baselevel_z_top)
            traverse5 += AllplanGeo.Point3D(self.lengthplate, 0, 0 - baselevel_z_top)
            traverse5 += AllplanGeo.Point3D(self.lengthplate, self.widthplate, 0 - baselevel_z_top)
            traverse5 += AllplanGeo.Point3D(0, self.widthplate, 0 - baselevel_z_top)
            traverse5 += AllplanGeo.Point3D(0, 0, 0 - baselevel_z_top)

            if not GeometryValidate.is_valid(traverse5):
                return False

            #second-Polygon: x-y plane (Bottom)
            traverse6  = AllplanGeo.Polygon3D()
            traverse6 += AllplanGeo.Point3D(0, 0, - baselevel_z_bottom)
            traverse6 += AllplanGeo.Point3D(self.lengthplate, 0, - baselevel_z_bottom)
            traverse6 += AllplanGeo.Point3D(self.lengthplate, self.widthplate, - baselevel_z_bottom)
            traverse6 += AllplanGeo.Point3D(0, self.widthplate, - baselevel_z_bottom )
            traverse6 += AllplanGeo.Point3D(0, 0, - baselevel_z_bottom)

            if not GeometryValidate.is_valid(traverse6):
                return False

            err, polyhedronIII = AllplanGeo.CreatePolyhedron(traverse5, traverse6)
                        
            #move the polyhedron-parts in the correct local position and create the polyhedron            
            polyhedronIII = AllplanGeo.Move( polyhedronIII, AllplanGeo.Vector3D((self.length - self.lengthplate) / 2. + self.eccentric_plate_x ,(self.width - self.widthplate) / 2.+ self.eccentric_plate_y, 0) )

            err, polyhedron = AllplanGeo.MakeUnion(polyhedron, polyhedronIII)

        #move the polyhedron-parts in the correct local position and create the final polyhedron
        if self.centerinsleeve == True:
            polyhedron = AllplanGeo.Move( polyhedron, AllplanGeo.Vector3D(- self.ref_pnt_x - self.eccentric_sleeve_x , - self.ref_pnt_y - self.eccentric_sleeve_y , 0) )
        else:
            polyhedron = AllplanGeo.Move( polyhedron, AllplanGeo.Vector3D(- self.ref_pnt_x, - self.ref_pnt_y, 0) )


        self.m_model_ele_list.append(AllplanBasisElements.ModelElement3D(com_prop, polyhedron))

        return True


    def transform_model(self):

 #       # model: move to the referenzpoint (local)
 #       AllplanBaseElements.ElementTransform(AllplanGeo.Vector3D(
 #                                            - self.ref_pnt_x,
 #                                            - self.ref_pnt_y,
 #                                            - self.ref_pnt_z),
 #                                            0,
 #                                            0,
 #                                            0,
 #                                            self.m_model_ele_list)   
         
        # model: rotate around the referenzpoint
        AllplanBaseElements.ElementTransform(AllplanGeo.Vector3D(),
                                             self.rot_x,
                                             self.rot_y,
                                             self.rot_z,
                                             self.m_model_ele_list)        
        
        # model: final move to the placement point (global)
        AllplanBaseElements.ElementTransform(AllplanGeo.Vector3D(
                                             self.abs_refpkt_x,
                                             self.abs_refpkt_y,
                                             self.abs_refpkt_z),
                                             0,
                                             0,
                                             0,
                                             self.m_model_ele_list)  
              

                       

    def create_reinf_found(self, build_ele_list):
        """
        Create the reinforcement by using local shape creation

        Args:
            build_ele:  the building element.
        """
        #get the polyhedron
        polyhedron = self.m_model_ele_list[0].GetGeometryObject()


        #palcement area I
        if self.checkboxvbII_III == 0:

            #---- create the local shape for the x-z section
            shape_props = ReinforcementShapeProperties.rebar(self.diameter_stir_1, self.bending_roller, self.steel_grade, -1, AllplanReinf.BendingShapeType.LongitudinalBar)

            shape_builder = AllplanReinf.ReinforcementShapeBuilder()

            shape_builder.AddPoints([(AllplanGeo.Point2D( - self.thickness,0  ), self.concrete_cover),
                                     (AllplanGeo.Point2D(0, 0), self.concrete_cover),
                                     (AllplanGeo.Point2D(0, self.length), self.concrete_cover),
                                     (AllplanGeo.Point2D( - self.thickness, self.length), self.concrete_cover),
                                     (self.concrete_cover)])

            shape_builder.SetAnchorageHookStart(90)
            shape_builder.SetHookStart(self.overlapping_longbar,90,AllplanReinf.HookType.eAnchorage)
            shape_builder.SetAnchorageHookEnd(90)
            shape_builder.SetHookEnd(self.overlapping_longbar,90,AllplanReinf.HookType.eAnchorage)

            shape = shape_builder.CreateShape(shape_props)

            if shape.IsValid() == False:
                return

            #---- rotate the shape orthogonal to the placement direction
            shape.Rotate(RotationAngles(90, 90, self.rot_z))

            #---- create the placement (move the shape to the start point of the placement by "global_move = True")
            self.m_model_ele_list.append(
                LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                    self.start_bar_pos, shape,
                    polyhedron[1],
                    polyhedron[2],
                    self.concrete_cover, self.concrete_cover, self.distance_stir_1,
                    LinearBarBuilder.StartEndPlacementRule.AdditionalCover,
                    True))

            #---- create the local shape for the y-z section 
            shape_props = ReinforcementShapeProperties.rebar(self.diameter_stir_1, self.bending_roller, self.steel_grade, -1, AllplanReinf.BendingShapeType.LongitudinalBar)

            shape_builder = AllplanReinf.ReinforcementShapeBuilder()

            shape_builder.AddPoints([(AllplanGeo.Point2D( - self.thickness, 0), self.concrete_cover + self.diameter_stir_1),
                                     (AllplanGeo.Point2D(0, 0), self.concrete_cover + self.diameter_stir_1) ,
                                     (AllplanGeo.Point2D(0, self.width), self.concrete_cover + self.diameter_stir_1),
                                     (AllplanGeo.Point2D( - self.thickness, self.width), self.concrete_cover + self.diameter_stir_1),
                                     (self.concrete_cover + self.diameter_stir_1)])

            shape_builder.SetAnchorageHookStart(90)
            shape_builder.SetHookStart(self.overlapping_longbar,90,AllplanReinf.HookType.eAnchorage)
            shape_builder.SetAnchorageHookEnd(90)
            shape_builder.SetHookEnd(self.overlapping_longbar,90,AllplanReinf.HookType.eAnchorage)

            shape = shape_builder.CreateShape(shape_props)

            if shape.IsValid() == False:
                return


            #---- rotate the shape orthogonal to the placement direction
            shape.Rotate(RotationAngles(-90, 90, self.rot_z + 90))

            #---- create the placement (move the shape to the start point of the placement by "global_move = True")
            self.m_model_ele_list.append(
                LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                    self.start_bar_pos, shape,
                    polyhedron[2],
                    polyhedron[4],
                    self.concrete_cover, self.concrete_cover, self.distance_stir_1,
                    LinearBarBuilder.StartEndPlacementRule.AdditionalCover,
                    True))

        #return

        #palcement area II_III
        if self.checkboxvbII_III == 1:

            #bars in y-z plane
            #definition bar
            points = [AllplanGeo.Point2D(- self.thickness, 0 ),
                      AllplanGeo.Point2D(0, 0),
                      AllplanGeo.Point2D(0, self.length),
                      AllplanGeo.Point2D( - self.thickness, self.length),
                      ]

            model_angles = RotationAngles(0, 90, -90 + self.rot_z)           
            concrete_cover_props = ConcreteCoverProperties.all(self.concrete_cover)
            shapes = []

            shape_props = ReinforcementShapeProperties.rebar(self.diameter_stir_1, self.bending_roller, self.steel_grade, -1, AllplanReinf.BendingShapeType.LongitudinalBar)

            shape = GeneralShapeBuilder.create_freeform_shape_with_hooks(points,
                                                                             model_angles,
                                                                             shape_props,
                                                                             self.concrete_cover)
            shapes.append(shape)

            shape_props = ReinforcementShapeProperties.rebar(self.diameter_stir_2, self.bending_roller, self.steel_grade, -1, AllplanReinf.BendingShapeType.LongitudinalBar)
            shape = GeneralShapeBuilder.create_freeform_shape_with_hooks(points,
                                                                             model_angles,
                                                                             shape_props,
                                                                             self.concrete_cover)
            shapes.append(shape)

            shape_props = ReinforcementShapeProperties.rebar(self.diameter_stir_3, self.bending_roller, self.steel_grade, -1, AllplanReinf.BendingShapeType.LongitudinalBar)
            shape = GeneralShapeBuilder.create_freeform_shape_with_hooks(points,
                                                                             model_angles,
                                                                             shape_props,
                                                                             self.concrete_cover)
            shapes.append(shape)

            value_list = [(self.length_stir_1, self.distance_stir_1, self.diameter_stir_1),
                          (0, self.distance_stir_2, self.diameter_stir_2),
                          (self.length_stir_3, self.distance_stir_3, self.diameter_stir_3)
                         ]

            place_points = LinearBarBuilder.calculate_length_of_regions(value_list,
                                                                        polyhedron[1],polyhedron[2],
                                                                        self.concrete_cover,
                                                                        self.concrete_cover)

            #---- create the placement (move the shape to the start point of the placement by "global_move = True")
            for i in range(len(shapes)):
                if shapes[i].IsValid():              
                    self.m_model_ele_list.append(
                        LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                            self.start_bar_pos, shapes[i],
                            place_points[i][0],
                            place_points[i][1],
                            0, 0,
                            value_list[i][1]))


            #bars in x-z plane
            #definition bar
            points = [AllplanGeo.Point2D(- self.thickness, 0 ),
                      AllplanGeo.Point2D(0, 0),
                      AllplanGeo.Point2D(0, self.width),
                      AllplanGeo.Point2D( - self.thickness, self.width),
                      ]

            model_angles = RotationAngles(90, 90, -90 + self.rot_z)           
            
            concrete_cover_props = ConcreteCoverProperties.all(self.concrete_cover)
            shapes = []

            shape_props = ReinforcementShapeProperties.rebar(self.diameter_stir_1, self.bending_roller, self.steel_grade, -1, AllplanReinf.BendingShapeType.LongitudinalBar)

            shape = GeneralShapeBuilder.create_freeform_shape_with_hooks(points,
                                                                             model_angles,
                                                                             shape_props,
                                                                             self.concrete_cover)
            shapes.append(shape)


            shape_props = ReinforcementShapeProperties.rebar(self.diameter_stir_2, self.bending_roller, self.steel_grade, -1, AllplanReinf.BendingShapeType.LongitudinalBar)
            shape = GeneralShapeBuilder.create_freeform_shape_with_hooks(points,
                                                                             model_angles,
                                                                             shape_props,
                                                                             self.concrete_cover)
            shapes.append(shape)

            shape_props = ReinforcementShapeProperties.rebar(self.diameter_stir_3, self.bending_roller, self.steel_grade, -1, AllplanReinf.BendingShapeType.LongitudinalBar)
            shape = GeneralShapeBuilder.create_freeform_shape_with_hooks(points,
                                                                             model_angles,
                                                                             shape_props,
                                                                             self.concrete_cover)
            shapes.append(shape)

            #placement line with 3 areas
            value_list = [(self.length_stir_1, self.distance_stir_1, self.diameter_stir_1),
                          (0, self.distance_stir_2, self.diameter_stir_2),
                          (self.length_stir_3, self.distance_stir_3, self.diameter_stir_3)
                         ]

            place_points = LinearBarBuilder.calculate_length_of_regions(value_list,
                                                                        #AllplanGeo.Point3D(-self.length/2, -self.width/2, 0),  AllplanGeo.Point3D(-self.length/2, self.width/2,  0),
                                                                        polyhedron[2],polyhedron[4],
                                                                        self.concrete_cover,
                                                                        self.concrete_cover)

            #---- create the placement (move the shape to the start point of the placement by "global_move = True")
            for i in range(len(shapes)):
                if shapes[i].IsValid():
                    self.m_model_ele_list.append(
                        LinearBarBuilder.create_linear_bar_placement_from_to_by_dist(
                            self.start_bar_pos, shapes[i],                           
                            place_points[i][0],
                            place_points[i][1],
                            0, 0,
                            value_list[i][1]))

            return True



