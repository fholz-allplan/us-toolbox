import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_AllplanSettings as AllplanSettings

from StdReinfShapeBuilder.RotationAngles import RotationAngles
from PythonPart import View2D3D, PythonPart

print('Load LibraryElement.py')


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
    element = LibraryElement(doc)

    return element.create(build_ele)


class LibraryElement():
    """
    Definition of class LibraryElement
    """

    def __init__(self, doc):
        """
        Initialisation of class LibraryElement

        Args:
            doc: input document
        """

        self.model_ele_list = []
        self.handle_list = []
        self.document = doc


    def create(self, build_ele):
        """
        Create the elements

        Args:
            build_ele:  the building element.

        Returns:
            tuple  with created elements and handles.
        """

        self.create_polyhedron(build_ele)
        self.create_smart_symbol(build_ele)

        return (self.model_ele_list, self.handle_list)


    def create_polyhedron(self, build_ele):
        """
        Create the reinforcement by using local shape creation

        Args:
            build_ele:  the building element.
        """

        polyhed = AllplanGeo.Polyhedron3D.CreateCuboid(5000, 3000, 2000)

        com_prop = AllplanBaseElements.CommonProperties()
        com_prop.GetGlobalProperties()

        self.model_ele_list.append(AllplanBasisElements.ModelElement3D(com_prop, polyhed))

        return polyhed


    def create_smart_symbol(self, build_ele):
        """
        Create the smart symbol

        Args:
            build_ele:  the building element.
        """

        library_ele_list = []


        #----------------- symbol

        placement_mat = RotationAngles(build_ele.SymbolRotationAngleX.value,
                                       build_ele.SymbolRotationAngleY.value,
                                       build_ele.SymbolRotationAngleZ.value).get_rotation_matrix()

        placement_mat.SetTranslation(AllplanGeo.Vector3D(build_ele.SymbolPlacement.value))

        path = build_ele.SymbolPath.value

        if path.find(":") == -1:
            path = AllplanSettings.AllplanPaths.GetEtcPath() + build_ele.SymbolPath.value

        lib_ele_prop = AllplanBasisElements.LibraryElementProperties(path, "",
                                                                     build_ele.SymbolElement.value,
                                                                     AllplanBasisElements.LibraryElementType.eSymbol, placement_mat)

        library_ele_list.append(AllplanBasisElements.LibraryElement(lib_ele_prop))


        #----------------- smart symbol

        placement_mat = RotationAngles(build_ele.SmartSymbolRotationAngleX.value,
                                       build_ele.SmartSymbolRotationAngleY.value,
                                       build_ele.SmartSymbolRotationAngleZ.value).get_rotation_matrix()

        placement_mat.SetTranslation(AllplanGeo.Vector3D(build_ele.SmartSymbolPlacement.value))

        path = build_ele.SmartSymbolPath.value

        if path.find(":") == -1:
            path = AllplanSettings.AllplanPaths.GetEtcPath() + build_ele.SmartSymbolPath.value

        lib_ele_prop = AllplanBasisElements.LibraryElementProperties(path, "",
                                                                     build_ele.SmartSymbolElement.value,
                                                                     AllplanBasisElements.LibraryElementType.eSmartSymbol, placement_mat)

        library_ele_list.append(AllplanBasisElements.LibraryElement(lib_ele_prop))


        #----------------- point fixture

        placement_mat = RotationAngles(build_ele.PointFixtureRotationAngleX.value,
                                       build_ele.PointFixtureRotationAngleY.value,
                                       build_ele.PointFixtureRotationAngleZ.value).get_rotation_matrix()

        placement_mat.SetTranslation(AllplanGeo.Vector3D(build_ele.PointFixturePlacement.value))

        fixture = build_ele.PointFixture.value

        lib_ele_prop = AllplanBasisElements.LibraryElementProperties(fixture.GetPath(), fixture.GetGroup(), fixture.GetElement(),
                                                                     AllplanBasisElements.LibraryElementType.eFixture, placement_mat)

        library_ele_list.append(AllplanBasisElements.LibraryElement(lib_ele_prop))


        #----------------- line fixture

        placement_mat = RotationAngles(build_ele.LineFixtureRotationAngleX.value,
                                       build_ele.LineFixtureRotationAngleY.value,
                                       build_ele.LineFixtureRotationAngleZ.value).get_rotation_matrix()

        placement_mat.SetTranslation(AllplanGeo.Vector3D(build_ele.LineFixturePlacement.value))

        fixture = build_ele.LineFixture.value

        lib_ele_prop = AllplanBasisElements.LibraryElementProperties(fixture.GetPath(), fixture.GetGroup(), fixture.GetElement(),
                                                                     AllplanBasisElements.LibraryElementType.eFixture, placement_mat)

        fixture_pol = AllplanGeo.Polyline3D()
        fixture_pol += AllplanGeo.Point3D()
        fixture_pol += AllplanGeo.Point3D(1500, 0, 0)
        fixture_pol += AllplanGeo.Point3D(2500, 1000, 0)

        lib_ele_prop.SetPolyline(fixture_pol)

        library_ele_list.append(AllplanBasisElements.LibraryElement(lib_ele_prop))


        #----------------- plane fixture

        placement_mat = RotationAngles(build_ele.PlaneFixtureRotationAngleX.value,
                                       build_ele.PlaneFixtureRotationAngleY.value,
                                       build_ele.PlaneFixtureRotationAngleZ.value).get_rotation_matrix()

        placement_mat.SetTranslation(AllplanGeo.Vector3D(build_ele.PlaneFixturePlacement.value))

        fixture = build_ele.PlaneFixture.value

        lib_ele_prop = AllplanBasisElements.LibraryElementProperties(fixture.GetPath(), fixture.GetGroup(), fixture.GetElement(),
                                                                     AllplanBasisElements.LibraryElementType.eFixture, placement_mat)

        fixture_pol = AllplanGeo.Polyline3D()
        fixture_pol += AllplanGeo.Point3D()
        fixture_pol += AllplanGeo.Point3D(2000, 0, 0)
        fixture_pol += AllplanGeo.Point3D(2000, 1000, 0)
        fixture_pol += AllplanGeo.Point3D(1000, 700, 0)

        lib_ele_prop.SetPolyline(fixture_pol)

        library_ele_list.append(AllplanBasisElements.LibraryElement(lib_ele_prop))


        #----------------- fixture from the product directory

        placement_mat = RotationAngles(build_ele.ProductFixtureRotationAngleX.value,
                                       build_ele.ProductFixtureRotationAngleY.value,
                                       build_ele.ProductFixtureRotationAngleZ.value).get_rotation_matrix()

        placement_mat.SetTranslation(AllplanGeo.Vector3D(build_ele.ProductFixturePlacement.value))

        path = build_ele.ProductFixturePath.value

        if path.find(":") == -1:
            path = AllplanSettings.AllplanPaths.GetStdPath() + build_ele.ProductFixturePath.value

        lib_ele_prop = AllplanBasisElements.LibraryElementProperties(path,
                                                                     build_ele.ProductFixtureGroup.value,
                                                                     build_ele.ProductFixtureElement.value,
                                                                     AllplanBasisElements.LibraryElementType.eFixture, placement_mat)

        library_ele_list.append(AllplanBasisElements.LibraryElement(lib_ele_prop))


        #----------------- stand-alone elements

        if not build_ele.IsPythonPart.value:
            self.model_ele_list.extend(library_ele_list)

            return


        #----------------- create the PythonPart

        views = [View2D3D (self.model_ele_list)]

        pythonpart = PythonPart ("LibraryElement",
                                 parameter_list   = build_ele.get_params_list(),
                                 hash_value       = build_ele.get_hash(),
                                 python_file      = build_ele.pyp_file_name,
                                 views            = views,
                                 library_elements = library_ele_list)

        self.model_ele_list = pythonpart.create()
