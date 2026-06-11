import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_Geometry as AllplanGeo

from PythonPart import PythonPart, View2D3D
from NemAll_Python_Geometry import Polyhedron3D, MakeSubtraction, eGeometryErrorCode
from ..abstract_classes.ElementInterface import ElementInterface
from ..abstract_classes.displayable.ElementCreatable import ElementCreatable
from ..abstract_classes.displayable.ElementRemovable import ElementRemovable

from typing import List
# from NemAll_Python_Geometry import MakeUnion, MakeSubtraction


class Model(ElementInterface):
    def __init__(
        self,
        spacing,
        offset,
        pp_name,
        params_list,
        hash_value,
        python_file,
        angle=0,
        is_pp=True,
    ):
        super().__init__()
        self.__spacing = spacing
        self.__offset = offset
        self.__pp_name = pp_name
        self.__params_list = params_list
        self.__hash = hash_value
        self.__python_file = python_file
        self.__angle = angle
        self.__is_pp = is_pp

    @property
    def spacing(self):
        return self.__spacing

    @property
    def offset(self):
        return self.__offset

    def get_model_ele_list(self, model_obj_list):
        polyhedron_list = self.__rotate(self.__subtract_removable(model_obj_list))
        model_3d_list = []
        for geometry in polyhedron_list:
            model_3d_list.append(
                AllplanBasisElements.ModelElement3D(self.com_prop, geometry)
            )
        return self.__create_PP(model_3d_list)

    def __subtract_removable(self, model_obj_list) -> List[Polyhedron3D]:
        creatable: List[Polyhedron3D] = list()
        removable: List[Polyhedron3D] = list()

        for element_type, polyhedron in model_obj_list:
            if isinstance(element_type, ElementCreatable):
                creatable.append(polyhedron)
            elif isinstance(element_type, ElementRemovable):
                removable.append(polyhedron)

        for i in range(len(creatable)):
            for removable_polyhedron in removable:
                err, polyhedron = MakeSubtraction(creatable[i], removable_polyhedron)
                if err == eGeometryErrorCode.eOK:
                    creatable[i] = polyhedron

        return creatable

    def __rotate(self, model_ele_list):
        rot_mat = AllplanGeo.Matrix3D()
        rot_mat.Rotation(
            AllplanGeo.Line3D(AllplanGeo.Point3D(), AllplanGeo.Point3D(0, 0, 1000)),
            self.__degree(self.__angle),
        )
        new_ele_list = []
        for ele in model_ele_list:
            ele = AllplanGeo.Transform(ele, rot_mat)
            new_ele_list.append(ele)

        return new_ele_list

    def __create_PP(self, model_ele_list):
        """
        PythonPart with attributes creation method

        Args:

        Returns:
            Model elements list
        """
        if self.__is_pp:
            views = [View2D3D(model_ele_list)]

            pythonpart = PythonPart(
                self.__pp_name,
                parameter_list=self.__params_list,
                hash_value=self.__hash,
                python_file=self.__python_file,
                views=views,
            )

            model_ele_list = pythonpart.create()

        return model_ele_list

    def __degree(self, angle):
        rot_angle = AllplanGeo.Angle()
        rot_angle.SetDeg(angle)

        return rot_angle

    def __str__(self):
        return "Model"
