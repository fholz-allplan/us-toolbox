# Initial development – Allbau Software GmbH, http://www.allplan-tools.de
import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_BaseElements as AllplanBaseElements


def bspline3D_to_polyline3D(bspline_input):
    """
    Returns polyline3d from given bspline3d
    :param bspline_input:
    :return:
    """
    assert isinstance(bspline_input, AllplanGeo.BSpline3D)
    poly = AllplanGeo.Polyline3D()
    for point in bspline_input.Points:
        poly += point
    return poly


def get_3d_ele(geo, color):
    prop = AllplanBaseElements.CommonProperties()
    prop.Color = color

    _, polyhedron = AllplanGeo.CreatePolyhedron(geo, AllplanGeo.ApproximationSettings(
        AllplanGeo.eApproximationSettingsType.ASET_BREP_TESSELATION, 0.5))

    # return AllplanBasisElements.ModelElement3D(prop, geo)
    return AllplanBasisElements.ModelElement3D(prop, polyhedron)



def get_2d_ele(geo, color):
    prop = AllplanBaseElements.CommonProperties()
    prop.Color = color
    return AllplanBasisElements.ModelElement2D(prop, geo)
