# Initial development – Allbau Software GmbH, http://www.allplan-tools.de
from abc import ABC, abstractmethod
from math import radians
from copy import deepcopy

import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_Utility as AllplanUtil

ViewMatTypes = {'top': AllplanGeo.eProjectionMatrixType.TOP_2D,
                'front': AllplanGeo.eProjectionMatrixType.FRONT_2D,
                'back': AllplanGeo.eProjectionMatrixType.REAR_2D,
                'left': AllplanGeo.eProjectionMatrixType.LEFT_2D,
                'right': AllplanGeo.eProjectionMatrixType.RIGHT_2D,
                'bottom': AllplanGeo.eProjectionMatrixType.BOTTOM_2D}

SectionDirections = {'top': AllplanGeo.Vector3D(0, 0, -1),
                     'front': AllplanGeo.Vector3D(0, 1, 0),
                     'back': AllplanGeo.Vector3D(0, -1, 0),
                     'left': AllplanGeo.Vector3D(1, 0, 0),
                     'right': AllplanGeo.Vector3D(-1, 0, 0),
                     'bottom': AllplanGeo.Vector3D(0, 0, 1)}


class ViewBuilder:
    """
    Класс AllplanBasisElements.AssociativeViewElement() не пригоден для использования здесь
    Нужно Использовать AllplanBasisElements.ViewSectionElement()

    Класс предоставляет построитель видов для переданного экземпляра.
    Виды стандартных проекций могут быть построены для любого объекта.
    Если проекция не стандартная, то объект должен предоставить
    реализацию метода для получения матрицы проекции по названию проекции.
    Для полученния видов с размерами, класс переданного экземпляра должен
    предоставить реализацию интерфейса ViewDimensionsInterface

    """
    placement_angles = {'top': 0,
                        'front': 0,
                        'back': 180,
                        'left': -90,
                        'right': 90}

    def __init__(self, instance_ref):
        self.instance = instance_ref
        self.view_props = AllplanBasisElements.SectionGeneralProperties(True)
        self.view_mat = AllplanGeo.Matrix3D(ViewMatTypes['top'])
        self.drawing_file_number = AllplanUtil.VecIntList()
        self.drawing_file_number.append(AllplanBaseElements.DrawingFileService.GetActiveFileNumber())
        self.dim_prop = AllplanBasisElements.DimensionProperties(self.instance.GetInstanceDocument(),
                                                                 AllplanBasisElements.Dimensioning.eDimensionLine)
        self.view_ele = None
        self._exclude_layers = AllplanUtil.VecUShortList()

        self.view_label_font_height = 5
        self.view_label_font_height_width_rel = 1.25

        self.view_label_text_prop = AllplanBasisElements.TextProperties()
        self.view_label_text_prop.Alignment = AllplanBasisElements.TextAlignment.eMiddleTop
        self.view_label_text_prop.Height = self.view_label_font_height
        self.view_label_text_prop.Width = self.view_label_text_prop.Height/self.view_label_font_height_width_rel

        self.view_label_placement_point = None

        self.com_prop = AllplanBaseElements.CommonProperties()
        self.com_prop.GetGlobalProperties()

    def exclude_layers(self, layers_to_exclude):
        """
        TODO
        :param layers_to_exclude: list(int) layers to exclude
        :return:
        """
        assert isinstance(layers_to_exclude, AllplanUtil.VecUShortList)
        self._exclude_layers.extend(layers_to_exclude)

    def _get_view_props(self, placement_pnt, placement_pnt_type):
        view_prop = AllplanBasisElements.SectionGeneralProperties(True)

        # ----------------- initialize the section and view properties
        view_format_props = view_prop.FormatProperties
        view_filter_props = view_prop.FilterProperties
        view_label_props = view_prop.LabelingProperties

        # ----------------- section format properties
        view_format_props.IsEliminationOn = False
        view_format_props.EliminationAngle = 22

        # ----------------- labeling properties
        view_label_props.HeadingOn = False

        # ----------------- section drawing files properties
        view_draw_files_props = AllplanBasisElements.SectionDrawingFilesProperties()
        view_draw_files_props.DrawingNumbers = self.drawing_file_number

        # ----------------- section filter properties
        view_filter_props.DrawingFilesProperties = view_draw_files_props

        # ----------------- section layers prop
        layer_props = AllplanBasisElements.SectionLayerProperties()
        #  if need to exclude some layers
        if len(self._exclude_layers) > 0:
            layer_props.SetLayerProperties(
                AllplanBasisElements.SectionLayerProperties.eVisibilityFilterMode_CUSTOM,
                True,  # <- if true next layer list filtered out from consideration
                self._exclude_layers)

        view_filter_props.LayerProperties = layer_props

        # -----------------Set general section properties
        view_prop = AllplanBasisElements.SectionGeneralProperties(True)

        view_prop.Status = AllplanBasisElements.SectionGeneralProperties.State.Hidden
        view_prop.ShowSectionBody = True
        view_prop.FormatProperties = view_format_props
        view_prop.FilterProperties = view_filter_props
        view_prop.LabelingProperties = view_label_props
        view_prop.PlacementPointType = placement_pnt_type
        view_prop.PlacementPoint = placement_pnt

        return view_prop

    def get_view_element(
            self,
            proj_str,
            placement_pnt,
            placement_pnt_type=AllplanBasisElements.SectionGeneralProperties.PlacementPointPosition.TopLeft,
            view_name=None):

        self.view_ele = None  # <- Clear if has something

        self.view_props = self._get_view_props(placement_pnt, placement_pnt_type)

        # Получить матрицу для проекции
        self.view_mat = self._get_view_matrix(proj_str)

        self.view_props.PlacementAngle = radians(0)  # <- Без поворота вида/сечения

        self.view_ele = AllplanBasisElements.ViewSectionElement()
        self.view_ele.GeneralSectionProperties = self.view_props

        self._get_dims(proj_name=proj_str)
        self._get_view_name(view_name, proj_str, placement_pnt)

        self.view_ele.ViewMatrix = self.view_mat
        # TODO

        # view_ele.ReinforcementLabels = labels

        return self.view_ele

    def _get_view_matrix(self, proj_str):
        if proj_str in ViewMatTypes.keys():
            # Если проекция стандартная - то взять готовую
            return AllplanGeo.Matrix3D(ViewMatTypes[proj_str])
        else:
            # Если проекция не стандартная то запросить матрицу в объекте
            return self.instance.GetProjectionMatrix(proj_str)

    def _get_dims(self, proj_name):
        self.set_dims(self.instance.GetProjectionDims(proj_name))

    def set_dims(self, dim_data):
        self.clear_dims()
        dim_list = []
        try:
            for dim_points, offs_vec, dir_vec in dim_data:
                if len(dim_points) < 2:
                    raise ValueError('Not enough points. Need 2 points at least')
                if not isinstance(offs_vec, AllplanGeo.Vector2D):
                    raise ValueError('offset vector is not of Vector2D type')
                if not isinstance(dir_vec, AllplanGeo.Vector2D):
                    raise ValueError('direction vector is not of Vector2D type')

                # ---------- Check data structure for dimensions ----------
                dim_nodes = AllplanGeo.Point3DList()
                if not isinstance(dim_points, AllplanGeo.Point3DList):
                    for point in dim_points:
                        dim_nodes.append(point)
                else:
                    dim_nodes = dim_points
                # ---------- Create dim line and add to list  ----------
                dim_line = AllplanBasisElements.DimensionLineElement(dim_nodes,
                                                                     offs_vec,
                                                                     dir_vec,
                                                                     self.dim_prop)
                dim_list.append(dim_line)

        except ValueError as e:
            print(e)
            raise Exception(e)

        # ---------- Set list of dim lines to view ----------
        self.view_ele.DimensionElements = dim_list

    def clear_dims(self):
        if self.view_ele:
            self.view_ele.DimensionElements.clear()

    def _get_view_name(self, view_name, proj_str, placement_pnt):
        if not view_name:
            return

        if view_name == 'default':
            name_str = (proj_str + ' view').upper()
        else:
            name_str = view_name.capitalize()

        # Check view label placement point assignment
        if not self.view_label_placement_point:
            x, y, z = self.instance.GetXYZSize()

            if proj_str in ['top', 'front', 'back', 'bottom']:
                add_x = x / 2
            else:
                add_x = y / 2

            if self.view_ele.DimensionElements:
                min_y = min([dim_ele.GetPlacementVector().Y for dim_ele in self.view_ele.DimensionElements])
            else:
                min_y = 0
            self.view_label_placement_point = placement_pnt + AllplanGeo.Vector2D(add_x, min_y)

        # Create label
        view_label = AllplanBasisElements.TextElement(self.com_prop,
                                                      self.view_label_text_prop,
                                                      name_str,
                                                      self.view_label_placement_point)  # <- TODO Here
        self.view_ele.TextElements = [view_label]


class SectionBuilder(ViewBuilder):
    """
        Класс предоставляет построитель разрезов для переданного экземпляра.
        Объект должен предоставлять методы для получения многоугольника
        разреза, для переданного названия проекции.
        Виды стандартных проекций могут быть построены для любого объекта.
        Если проекция не стандартная, то объект должен предоставить
        реализацию метода для получения матрицы проекции по имени разреза.
        Для полученния видов с размерами, класс переданного экземпляра должен
        предоставить реализацию интерфейса ViewDimensionsInterface

        """
    def __init__(self, instance_ref):
        super().__init__(instance_ref)

    def get_section_element(
            self,
            proj_str,
            placement_pnt,
            placement_pnt_type=AllplanBasisElements.SectionGeneralProperties.PlacementPointPosition.TopLeft,
            view_name=None):

        self.view_ele = super().get_view_element(proj_str, placement_pnt, placement_pnt_type, view_name)

        section_def_data = AllplanBasisElements.SectionDefinitionData()
        section_def_data.SectionBody = self.instance.GetSectionBody(proj_str)
        section_def_data.DirectionVector = self._get_section_direction_vector(proj_str)
        section_def_data.ClippingPath = self.instance.GetClippingPath(proj_str)

        self.view_ele.SectionDefinitionData = section_def_data

        return self.view_ele

    def _get_section_direction_vector(self, proj_str):
        if proj_str in SectionDirections.keys():
            return SectionDirections[proj_str]
        else:
            return self.instance.GetDirectionVector(proj_str)

    def set_reinf_labels(self, labels):
        self.view_ele.ReinforcementLabels = labels


class DimensionsInterface(ABC):
    """
    Абстрактный класс определяющий методы, которые должен реализовать класс,
    экземпляры которого долджны быть отражены в видах с размерами с помощью
    построителя видов ViewBuilder.

    Может поднимать исключения:
        NotImplementedError
    """

    @abstractmethod
    def GetProjectionDims(self, proj_name):
        """
        Абстрактный метод для получения точек простановки размеров.
        Возвращает список размерных точек, вектор отступа, направляющий вектор
        :param proj_name:
        :return:        AllplanGeo.Point3DList, AllplanGeo.Vector2D, AllplanGeo.Vector2D
        """
        raise NotImplementedError(
            'Implement method GetProjectionDims in %s' % self.__class__.__name__)

    @abstractmethod
    def GetProjectionElevations(self, proj_name):
        raise NotImplementedError(
            'Implement method GetProjectionElevations in %s' % self.__class__.__name__)


class ViewDimensionsInterface(DimensionsInterface):
    """
    Абстрактный класс определяющий методы, которые должен реализовать класс,
    экземпляры которого долджны быть отражены в видах с размерами с помощью
    построителя видов ViewBuilder.

    Может поднимать исключения:
        NotImplementedError
    """

    @abstractmethod
    def GetInstanceDocument(self):
        raise NotImplementedError(
            'Implement method GetInstanceDocument in %s' % self.__class__.__name__)

    @abstractmethod
    def GetXYZSize(self):
        raise NotImplementedError(
            'Implement method GetXYZSize in %s' % self.__class__.__name__)

    @abstractmethod
    def GetProjectionMatrix(self, proj_name):
        raise NotImplementedError(
            'Implement method GetProjectionMatrix in %s' % self.__class__.__name__)


class SectionDimensionsInterface(ViewDimensionsInterface):
    """
    Абстрактный класс определяющий методы, которые должен реализовать класс,
    экземпляры которого долджны быть отражены в разрезах с размерами с помощью
    построителя разрезов SectionBuilder.

    Может поднимать исключения:
        NotImplementedError
    """

    @abstractmethod
    def GetSectionBody(self, proj_name):
        raise NotImplementedError(
            'Implement method GetSectionBody in %s' % self.__class__.__name__)

    def GetClippingPath(self, proj_name):
        raise NotImplementedError(
            'Implement method GetClippingPath in %s' % self.__class__.__name__)

    def GetDirectionVector(self, proj_name):
        raise NotImplementedError(
            'Implement method GetDirectionVector in %s' % self.__class__.__name__)


class DimLineData:
    """
    Класс данных для построения размерных линий. Хорошо подходит для использования
    в качестве возвращаемого значения в реализации метода GetProjectionDims
    интерфейса ViewDimensionsInterface.
    """
    def __init__(self):
        self.dim_points_list = []
        self.offs_vec_list = []
        self.dir_vec_list = []
        self.counter = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.counter < len(self.dim_points_list):
            self.counter += 1
            return self.dim_points_list[self.counter-1],\
                   self.offs_vec_list[self.counter-1],\
                   self.dir_vec_list[self.counter-1]
        else:
            raise StopIteration

    @staticmethod
    def copy(another):
        if isinstance(another, DimLineData):
            new_obj = DimLineData()
            for points, offs_vec, dir_vec in another:
                new_obj.dim_points_list.append([AllplanGeo.Point3D(pnt) for pnt in points])
                new_obj.offs_vec_list.append(AllplanGeo.Vector2D(offs_vec))
                new_obj.dir_vec_list.append(AllplanGeo.Vector2D(dir_vec))

            return new_obj

    def push_back(self, point_list, offs_vec, dir_vec):
        self.dim_points_list.append(point_list)
        self.offs_vec_list.append(offs_vec)
        self.dir_vec_list.append(dir_vec)

    def extend(self, other):
        self.dim_points_list.extend(other.dim_points_list)
        self.offs_vec_list.extend(other.offs_vec_list)
        self.dir_vec_list.extend(other.dir_vec_list)

    def insert_points(self, points_list, chain_index):
        """Вставить точки в размерную цепь заданную индексом"""
        print(f'Args in insert_points: {points_list}; {chain_index}')
        if (chain_index < len(self.offs_vec_list)) and points_list:
            self.dim_points_list[chain_index].extend(points_list)

    def is_empty(self):
        return len(self.dim_points_list) == 0

    def __repr__(self):
        """
        General object info
        """
        description = '<%s>\n' \
                      '   dim_point_list          = %s\n' \
                      '   offs_vec_list           = %s\n' \
                      '   dir_vec_list            = %s\n' \
                      % (self.__class__.__name__,
                         self.dim_points_list,
                         self.offs_vec_list,
                         self.dir_vec_list)

        return description
