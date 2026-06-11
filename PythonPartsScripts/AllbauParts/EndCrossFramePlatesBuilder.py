# Initial development – Allbau Software GmbH, http://www.allplan-tools.de
"""
Script for building different stiffener plates.
"""

import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_Geometry as AllplanGeo


class CentralStiffenerPlate:
    def __init__(self, data):
        self.geometry = None
        self.width = data["width"]
        self.height = data["height"]
        self.thickness = data["thickness"]
        self.left_slope_width = data["left_slope_width"]
        self.left_slope_height = data["left_slope_height"]
        self.right_slope_width = data["right_slope_width"]
        self.right_slope_height = data["right_slope_height"]
        self.create()

    def create(self):
        start_polygon = AllplanGeo.Polygon3D()
        start_polygon += AllplanGeo.Point3D(0, 0, 0)
        start_polygon += AllplanGeo.Point3D(0, 0, self.height - self.left_slope_height)
        start_polygon += AllplanGeo.Point3D(self.left_slope_width, 0, self.height)
        start_polygon += AllplanGeo.Point3D(
            self.width - self.right_slope_width, 0, self.height
        )
        start_polygon += AllplanGeo.Point3D(
            self.width, 0, self.height - self.right_slope_height
        )
        start_polygon += AllplanGeo.Point3D(self.width, 0, 0)
        start_polygon += AllplanGeo.Point3D(0, 0, 0)

        end_polygon = AllplanGeo.Move(
            start_polygon, AllplanGeo.Vector3D(0, self.thickness, 0)
        )

        err, self.geometry = AllplanGeo.CreatePolyhedron(start_polygon, end_polygon)
        self.geometry = AllplanGeo.Move(
            self.geometry, AllplanGeo.Vector3D(-self.width / 2.0, 0, 0)
        )
        return self.geometry

    def create_3D_model_element(self, com_prop, insert_point, rotation_on_y_axis_rad):
        self.geometry = AllplanGeo.Move(self.geometry, AllplanGeo.Vector3D(insert_point))
        self.geometry = AllplanGeo.Rotate(
            self.geometry,
            AllplanGeo.Axis3D(insert_point, AllplanGeo.Vector3D(0, 1, 0)),
            AllplanGeo.Angle(rotation_on_y_axis_rad),
        )
        return AllplanBasisElements.ModelElement3D(com_prop, self.geometry)


class SideStiffenerPlate:
    def __init__(self, data):
        self.geometry = None
        self.width = data["width"]
        self.height = data["height"]
        self.thickness = data["thickness"]
        self.inner_slope_width = data["inner_slope_width"]
        self.inner_slope_height = data["inner_slope_height"]
        self.top_outer_slope_width = data["top_outer_slope_width"]
        self.top_outer_slope_height = data["top_outer_slope_height"]
        self.bot_outer_slope_width = data["bot_outer_slope_width"]
        self.bot_outer_slope_height = data["bot_outer_slope_height"]
        self.create()

    def create(self):
        start_polygon = AllplanGeo.Polygon3D()
        start_polygon += AllplanGeo.Point3D(0, 0, self.inner_slope_height)
        start_polygon += AllplanGeo.Point3D(0, 0, self.height - self.inner_slope_height)
        start_polygon += AllplanGeo.Point3D(self.inner_slope_width, 0, self.height)
        start_polygon += AllplanGeo.Point3D(
            self.width - self.top_outer_slope_width, 0, self.height
        )
        start_polygon += AllplanGeo.Point3D(
            self.width, 0, self.height - self.top_outer_slope_height
        )
        start_polygon += AllplanGeo.Point3D(self.width, 0, self.bot_outer_slope_height)
        start_polygon += AllplanGeo.Point3D(self.width - self.bot_outer_slope_width, 0, 0)
        start_polygon += AllplanGeo.Point3D(self.inner_slope_width, 0, 0)
        start_polygon += AllplanGeo.Point3D(0, 0, self.inner_slope_height)

        end_polygon = AllplanGeo.Move(
            start_polygon, AllplanGeo.Vector3D(0, self.thickness, 0)
        )

        err, self.geometry = AllplanGeo.CreatePolyhedron(start_polygon, end_polygon)
        return self.geometry

    def create_3D_model_element(self, com_prop, insert_point):
        self.geometry = AllplanGeo.Move(self.geometry, AllplanGeo.Vector3D(insert_point))
        return AllplanBasisElements.ModelElement3D(com_prop, self.geometry)

    def mirror_geometry_on_y_axis(self):
        self.geometry = AllplanGeo.Mirror(
            self.geometry,
            AllplanGeo.Axis2D(AllplanGeo.Point2D(0, 0), AllplanGeo.Vector2D(0, 1)),
        )


class ConnectorPlate:
    def __init__(self, data):
        self.geometry = None
        self.width = data["width"]
        self.height = data["height"]
        self.thickness = data["thickness"]
        self.create()

    def create_3D_model_element(self, com_prop, insert_point):
        self.geometry = AllplanGeo.Move(self.geometry, AllplanGeo.Vector3D(insert_point))
        return AllplanBasisElements.ModelElement3D(com_prop, self.geometry)

    def create(self):
        start_polygon = AllplanGeo.Polygon3D()
        start_polygon += AllplanGeo.Point3D(0, 0, 0)
        start_polygon += AllplanGeo.Point3D(0, 0, self.height)
        start_polygon += AllplanGeo.Point3D(self.width, 0, self.height)
        start_polygon += AllplanGeo.Point3D(self.width, 0, 0)
        start_polygon += AllplanGeo.Point3D(0, 0, 0)

        end_polygon = AllplanGeo.Move(
            start_polygon, AllplanGeo.Vector3D(0, -self.thickness, 0)
        )

        err, self.geometry = AllplanGeo.CreatePolyhedron(start_polygon, end_polygon)
        return self.geometry
