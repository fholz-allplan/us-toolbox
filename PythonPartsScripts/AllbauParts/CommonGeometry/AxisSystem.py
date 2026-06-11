# Initial development – Allbau Software GmbH, http://www.allplan-tools.de
import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements


class AxisSystem:
    def __init__(self, matrix=AllplanGeo.Matrix3D()):
        self.matrix = matrix
        self.model_ele_list = []
        self.com_props = AllplanBaseElements.CommonProperties()
        self._colorX = 6
        self._colorY = 4
        self._colorZ = 7
        self._create_geo()

    def _create_geo(self):
        p1 = AllplanGeo.Point3D()
        lineX = AllplanGeo.Transform(AllplanGeo.Line3D(p1, AllplanGeo.Vector3D(1000, 0, 0)), self.matrix)
        lineY = AllplanGeo.Transform(AllplanGeo.Line3D(p1, AllplanGeo.Vector3D(0, 1000, 0)), self.matrix)
        lineZ = AllplanGeo.Transform(AllplanGeo.Line3D(p1, AllplanGeo.Vector3D(0, 0, 1000)), self.matrix)
        for line, color in zip([lineX, lineY, lineZ], [self._colorX, self._colorY, self._colorZ]):
            self.com_props.Color = color

            _, polyhedron = AllplanGeo.CreatePolyhedron(line, AllplanGeo.ApproximationSettings(
                AllplanGeo.eApproximationSettingsType.ASET_BREP_TESSELATION, 0.5))
            main_geometry = AllplanBasisElements.ModelElement3D(self.com_props, polyhedron)

            self.model_ele_list.append(main_geometry)
            # self.model_ele_list.append(AllplanBasisElements.ModelElement3D(self.com_props, line))