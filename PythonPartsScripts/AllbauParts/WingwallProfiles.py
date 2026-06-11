import NemAll_Python_Geometry as AllplanGeo

class WingwallProfile:
    """
    Definition of class helper for Wingwall profiles
    """

    @staticmethod
    def get_main_profile_3D(refPoint, wingwall, height):
        """
        Returns:
            AllplanGeo.Polygon3D - main wingwall 3D profile
        """
        profile3D = AllplanGeo.Polygon3D()
        profile3D += refPoint
        profile3D += AllplanGeo.Point3D(refPoint.X, refPoint.Y, refPoint.Z + height - wingwall.wall_coping_height)
        profile3D += AllplanGeo.Point3D(refPoint.X - wingwall.wall_coping_overhang, refPoint.Y, refPoint.Z + height - wingwall.wall_coping_height)
        profile3D += AllplanGeo.Point3D(refPoint.X - wingwall.wall_coping_overhang, refPoint.Y, refPoint.Z + height)
        profile3D += AllplanGeo.Point3D(refPoint.X + wingwall.wall_thickness, refPoint.Y, refPoint.Z + height)
        profile3D += AllplanGeo.Point3D(refPoint.X + wingwall.wall_thickness, refPoint.Y, refPoint.Z)
        profile3D += refPoint

        return profile3D

    @staticmethod
    def get_coping_overhang_profile_3D(refPoint, wingwall, height):
        """
        Returns:
            AllplanGeo.Polygon3D - wingwall coping overhang 3D profile
        """
        profile3D = AllplanGeo.Polygon3D()
        profile3D += refPoint
        profile3D += AllplanGeo.Point3D(refPoint.X - wingwall.wall_coping_overhang, refPoint.Y, refPoint.Z)
        profile3D += AllplanGeo.Point3D(refPoint.X - wingwall.wall_coping_overhang, refPoint.Y, refPoint.Z + height)
        profile3D += AllplanGeo.Point3D(refPoint.X + wingwall.wall_thickness, refPoint.Y, refPoint.Z + height)
        profile3D += AllplanGeo.Point3D(refPoint.X + wingwall.wall_thickness, refPoint.Y, refPoint.Z)
        profile3D += refPoint

        return profile3D
