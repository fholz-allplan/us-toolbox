import math

import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_Reinforcement as AllplanReinf
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_AllplanSettings as AllplanSettings
import NemAll_Python_Utility as AllplanUtility
import GeometryValidate as GeometryValidate
from FileNameService import FileNameService

from HandleDirection import HandleDirection
from HandleProperties import HandleProperties

import StdReinfShapeBuilder.GeneralReinfShapeBuilder as GeneralShapeBuilder
import StdReinfShapeBuilder.ProfileReinfShapeBuilder as ProfileShapeBuilder
import StdReinfShapeBuilder.LinearBarPlacementBuilder as LinearBarBuilder
from StdReinfShapeBuilder.ConcreteCoverProperties import ConcreteCoverProperties
from StdReinfShapeBuilder.ReinforcementShapeProperties import ReinforcementShapeProperties
from StdReinfShapeBuilder.RotationAngles import RotationAngles

from PythonPart import View2D3D, PythonPart

def check_allplan_version(build_ele, version):
    # Delete unused arguments
    del build_ele
    del version
    # Support all versions
    return True

def create_element(build_ele, doc):
    element = Cone(doc)
    return element.create(build_ele)

def move_handle(build_ele, handle_prop, input_pnt, doc):
    build_ele.change_property(handle_prop, input_pnt)
    return create_element(build_ele, doc)

class Cone():
    def __init__(self, doc):
        self.model_ele_list = []
        self.handle_list = []
        self.document = doc

    def create(self, build_ele):
        self.prebenched_manhole(build_ele)
        return (self.model_ele_list, self.handle_list)

    def prebenched_manhole(self, build_ele):
        library_ele_list = []

        # extract palette parameter values
        x_offset   = build_ele.xOffset.value
        y_offset   = build_ele.yOffset.value
        
        rotation   = build_ele.Rotation.value
        rotation_in_radians = rotation / 180 * math.pi
        
        orientation   = build_ele.Orientation.value
        orientation_in_radians = orientation / 180 * math.pi    

        rotation_y   = build_ele.RotationY.value
        rotation_y_in_radians = rotation_y / 180 * math.pi    
        
        create_as_pp   = build_ele.CreateAsPP.value
        central_orientation   = build_ele.CentralOrientation.value
        
        # common properties
        com_prop = AllplanBaseElements.CommonProperties()
        com_prop.GetGlobalProperties()

        # create main body
        if create_as_pp:
            main_body = AllplanGeo.BRep3D.CreateCylinder(AllplanGeo.AxisPlacement3D(), 10., 10.)
            self.model_ele_list.append(AllplanBasisElements.ModelElement3D(com_prop, main_body))

        line = AllplanGeo.Line3D(0,0,0,0,0,1)
        angle = AllplanGeo.Angle(rotation_in_radians)
        orientation_angle = AllplanGeo.Angle(orientation_in_radians)
        
        line_y = AllplanGeo.Line3D(0,0,0,1,0,0)
        rotation_y_angle = AllplanGeo.Angle(rotation_y_in_radians)
        
        transform_matricies = []
        transform_matrix = AllplanGeo.Matrix3D()
        transform_matrix.Rotation(line, orientation_angle)        
        transform_matrix.Translate(AllplanGeo.Vector3D(x_offset, y_offset, 0.))
        transform_matricies.append(transform_matrix)
        
        transform_matrix = AllplanGeo.Matrix3D()
        if central_orientation:
            orientation_angle.Deg += 90
        transform_matrix.Rotation(line, orientation_angle)
        transform_matrix.Translate(AllplanGeo.Vector3D(-x_offset, y_offset, 0.))
        transform_matricies.append(transform_matrix)
        
        transform_matrix = AllplanGeo.Matrix3D()
        if central_orientation:
            orientation_angle.Deg += 90
        transform_matrix.Rotation(line, orientation_angle)
        transform_matrix.Translate(AllplanGeo.Vector3D(-x_offset, -y_offset, 0.))
        transform_matricies.append(transform_matrix)
        
        transform_matrix = AllplanGeo.Matrix3D()
        if central_orientation:
            orientation_angle.Deg += 90
        transform_matrix.Rotation(line, orientation_angle)
        transform_matrix.Translate(AllplanGeo.Vector3D(x_offset, -y_offset, 0.))
        transform_matricies.append(transform_matrix)        
        
        
        for transform_matrix in transform_matricies:
            transform_matrix.Rotation(line_y, rotation_y_angle)
            transform_matrix.Rotation(line, angle)
 
        if build_ele.IsCrosshair.value or (build_ele.LibraryElementType.value == "SmartSymbol" and build_ele.SmartSymbolPath.value == "") or (build_ele.LibraryElementType.value == "Fixture" and build_ele.FixturePath.value == ""):
            line1 = AllplanGeo.Line3D(AllplanGeo.Point3D(0.,-100.,0.),AllplanGeo.Point3D(0., 100., 0.))
            line2 = AllplanGeo.Line3D(AllplanGeo.Point3D(-100., 0.,0.),AllplanGeo.Point3D(100., 0., 0.))
            
            for transform_matrix in transform_matricies:
                line1a = AllplanGeo.Transform(line1, transform_matrix)
                self.model_ele_list.append(AllplanBasisElements.ModelElement3D(com_prop, line1a))
                
                line2a = AllplanGeo.Transform(line2, transform_matrix)
                self.model_ele_list.append(AllplanBasisElements.ModelElement3D(com_prop, line2a))
        else:
            for transform_matrix in transform_matricies:
                
                if build_ele.LibraryElementType.value == "SmartSymbol":                
                    lib_ele_prop = AllplanBasisElements.LibraryElementProperties(build_ele.SmartSymbolPath.value, AllplanBasisElements.LibraryElementType.eSmartSymbol, transform_matrix)
                if build_ele.LibraryElementType.value == "Fixture":  
                    fixture_path = FileNameService.get_global_standard_path(build_ele.FixturePath.value)
                    lib_ele_prop = AllplanBasisElements.LibraryElementProperties("", "", "", fixture_path, AllplanBasisElements.LibraryElementType.eFixtureSingleFile, transform_matrix)
                     
                library_ele_list.append(AllplanBasisElements.LibraryElement(lib_ele_prop))


        # handle for x direction
        handle1 = HandleProperties("Pipe1ProjectionHandle",
                                   AllplanGeo.Point3D((x_offset) * math.cos(rotation_in_radians), (x_offset) * math.sin(rotation_in_radians), 0.),
                                   AllplanGeo.Point3D(0., 0., 0.),
                                   [("xOffset", HandleDirection.point_dir)],
                                   HandleDirection.point_dir,
                                   True)
        self.handle_list.append(handle1)
        
        # handle for rotation
        handle1 = HandleProperties("Pipe1AngleHandle",
                                   AllplanGeo.Point3D((x_offset + 300.) * math.cos(rotation_in_radians), (x_offset + 300.) * math.sin(rotation_in_radians), 0.),
                                   AllplanGeo.Point3D(0., 0., 0.),
                                   [("Rotation", HandleDirection.angle)],
                                   HandleDirection.angle,
                                   False)
        self.handle_list.append(handle1)

        # handle for y direction
        handle1 = HandleProperties("Pipe2ProjectionHandle",
                                   AllplanGeo.Point3D((y_offset) * math.cos(rotation_in_radians + math.pi / 2.), (y_offset) * math.sin(rotation_in_radians + math.pi / 2.), 0.),
                                   AllplanGeo.Point3D(0., 0., 0.),
                                   [("yOffset", HandleDirection.point_dir)],
                                   HandleDirection.point_dir,
                                   True)
        self.handle_list.append(handle1)
        
        # create python part
        views = [View2D3D (self.model_ele_list)]

        pythonpart = PythonPart ("LifterPlacement",
                                 parameter_list     = build_ele.get_params_list(),
                                 hash_value         = build_ele.get_hash(),
                                 python_file        = build_ele.pyp_file_name,
                                 views              = views,
                                 library_elements = library_ele_list)

        if create_as_pp:
            self.model_ele_list = pythonpart.create()
        else:        
            self.model_ele_list.extend(library_ele_list)
