"""
Example Script for texture mapping
"""

import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements

print('Load TextureMapping.py')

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

def create_element(build_ele, doc):
    """
    Creation of element

    Args:
        build_ele: the building element.
        doc:       input document
    """
    element = TextureMappingExample(doc)
    return element.create(build_ele)

def move_handle(build_ele, handle_prop, input_pnt, doc):
    """
    Modify the element geometry by handles

    Args:
        build_ele:  the building element.
        handle_prop handle properties
        input_pnt:  input point
        doc:        input document
    """
    build_ele.change_property(handle_prop, input_pnt)
    return create_element(build_ele, doc)

class TextureMappingExample():
    """
    Definition of class TextureMappingExample
    """

    def __init__(self, doc):
        """
        Initialisation of class TextureMappingExample

        Args:
            doc: input document
        """

        self.model_ele_list = []
        self.handle_list = None
        self.document = doc

        self.com_prop = AllplanBaseElements.CommonProperties()
        self.com_prop.GetGlobalProperties()

        self.translation = AllplanGeo.Vector3D(0, 0, 0)

        self.texture = None
        self.mapping_type = AllplanBasisElements.TextureMappingType.eCube
        self.mapping_angle = AllplanGeo.Angle()
        self.xscale = 1.0
        self.yscale = 1.0
        self.xoffset = 0.0
        self.yoffset = 0.0
        self.reference_face = 0
        self.reference_edge = 0

    def create(self, build_ele):
        """
        Create the elements

        Args:
            build_ele:  the building element.

        Returns:
            tuple  with created elements and handles.
        """
        self.texture = AllplanBasisElements.TextureDefinition(build_ele.Texture.value)
        self.mapping_type = self.mapping_type_converter(build_ele.MappingType.value)
        self.mapping_angle.Deg = build_ele.MappingAngle.value
        self.xscale = build_ele.XScale.value
        self.yscale = build_ele.YScale.value
        self.xoffset = build_ele.XOffset.value
        self.yoffset = build_ele.YOffset.value
        self.reference_face = build_ele.ReferenceFace.value
        self.reference_edge = build_ele.ReferenceEdge.value

        self.translation = AllplanGeo.Vector3D(0, 0, 0)
        self.create_cube3d()

        self.translation = AllplanGeo.Vector3D(2000, 0, 0)
        self.create_wall3d()

        self.translation = AllplanGeo.Vector3D(4000, 0, 0)
        self.create_roof3d()

        self.translation = AllplanGeo.Vector3D(6000, 0, 0)
        self.create_cube3d()

        self.translation = AllplanGeo.Vector3D(8000, 0, 0)
        self.create_cylinder3d()

        self.translation = AllplanGeo.Vector3D(10000, 0, 0)
        self.create_cone3d()

        self.translation = AllplanGeo.Vector3D(12000, 0, 0)
        self.create_ellipsoid3d()

        return (self.model_ele_list, self.handle_list)

    def create_texture_mapping(self):
        """
        Create texture mapping
        """
        mapping = AllplanBasisElements.TextureMapping ()
        mapping.MappingType = self.mapping_type
        mapping.MappingAngle = self.mapping_angle.Rad
        mapping.XScale = self.xscale
        mapping.YScale = self.yscale
        mapping.XOffset = self.xoffset
        mapping.YOffset = self.yoffset
        mapping.ReferenceFace = self.reference_face
        mapping.ReferenceEdge = self.reference_edge
        return mapping

    def translate(self, element, trans_vector):
        """
        Translate element by translation vector
        """
        matrix = AllplanGeo.Matrix3D()
        matrix.Translate(trans_vector)
        return AllplanGeo.Transform(element, matrix)

    def mapping_type_converter(self, argument):
        """
        Converter for mapping type
        """
        switcher = {
            "eCube": AllplanBasisElements.TextureMappingType.eCube,
            "eWall": AllplanBasisElements.TextureMappingType.eWall,
            "eRoof": AllplanBasisElements.TextureMappingType.eRoof,
            "eGround": AllplanBasisElements.TextureMappingType.eGround,
            "eCylinder": AllplanBasisElements.TextureMappingType.eCylinder,
            "eSphere": AllplanBasisElements.TextureMappingType.eSphere,
            }
        return switcher.get(argument, 1)

    def create_element(self, geo):
        """
        Create element in Allplan
        """
        geo_translate = self.translate(geo, self.translation)
        self.model_ele_list.append(AllplanBasisElements.ModelElement3D(
            self.com_prop, self.texture, self.create_texture_mapping(), geo_translate))

    def create_cube3d(self):
        """
        Create a cube
        """
        point1 = AllplanGeo.Point3D(0,0,0)
        point2 = AllplanGeo.Point3D(1000,3000,2000)
        cube = AllplanGeo.Polyhedron3D.CreateCuboid(point1, point2)
        self.create_element(cube)

    def create_wall3d(self):
        """
        Create a wall
        """
        point1 = AllplanGeo.Point3D(0,0,0)
        point2 = AllplanGeo.Point3D(1000,100,2000)
        cube = AllplanGeo.Polyhedron3D.CreateCuboid(point1, point2)
        self.create_element(cube)

    def create_roof3d(self):
        """
        Create a wedge
        """
        rail = AllplanGeo.Line3D(0, 0, 0, 0, 1000, 0)

        polyline = AllplanGeo.Polyline3D()
        polyline += AllplanGeo.Point3D(0, 0, 0)
        polyline += AllplanGeo.Point3D(500, 0, 1000)
        polyline += AllplanGeo.Point3D(1000, 0, 0)
        polyline += AllplanGeo.Point3D(0, 0, 0)

        err, brep = AllplanGeo.CreateSweptBRep3D(polyline,rail, False, None)
        if not err and brep.IsValid:
            print(brep)
            self.create_element(brep)

    def create_ellipsoid3d(self):
        """
        Create an ellipsoid
        """
        ellipsoid = AllplanGeo.Ellipsoid3D(500, 500, 500)
        self.create_element(ellipsoid)

    def create_cylinder3d(self):
        """
        Create a cylinder
        """
        cylinder = AllplanGeo.Cylinder3D(500, 500, AllplanGeo.Point3D(0, 0, 1000))
        self.create_element(cylinder)

    def create_cone3d(self):
        """
        Create a cone
        """
        cone = AllplanGeo.Cone3D(1000, 200, AllplanGeo.Point3D(0, 0, 1000))
        self.create_element(cone)
