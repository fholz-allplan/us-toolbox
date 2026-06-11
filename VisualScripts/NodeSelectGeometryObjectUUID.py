"""
Script for NodeSelectGeometryObject
"""

import NemAll_Python_IFW_Input as AllplanIFW
import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_IFW_ElementAdapter as ElementAdapter

from NodeUtil import NodeBaseInteractor, NodeBase, NodeObjectUtil, NodeInitData

NodeBase.trace_node_name('NodeSelectGeometryObject')

def create_node(init_data):
    """
    Create the interactor

    Args:
        init_data:  data for the node initialization
    """

    return NodeSelectGeometryObject(init_data)


class NodeSelectGeometryObject(NodeBaseInteractor):
    """
    Definition of class NodeSelectGeometryObject
    """

    def __init__(self, init_data: NodeInitData):
        """
        Initialization of class NodeSelectGeometryObject

        Args:
            init_data:  data for the node initialization
        """

        super().__init__(init_data)

        geo_types = []
        geo_eles  = []
        geo_uuid  = []
        geo_model = []

        build_ele = self.build_ele

        doc = self.coord_input.GetInputViewDocument()


        #----------------- use the old geometry

        uuid_list          = NodeObjectUtil.create_objects_list(build_ele.AssociativeObjectUUID.value)
        use_model_geo_list = NodeObjectUtil.create_objects_list(build_ele.UseModelGeometry.value)

        if not build_ele.AssociativeObject.value:
            obj_list = NodeObjectUtil.create_objects_list(build_ele.Object.value)

            if obj_list and not uuid_list:
                build_ele.AssociativeObjectUUID.value = [""] * len(obj_list)

            if obj_list and not use_model_geo_list:
                build_ele.UseModelGeometry.value = [False] * len(obj_list)

            return


        #----------------- get the new associative geometry

        if not use_model_geo_list:
            use_model_geo_list = [False] * len(uuid_list)

        for obj_uuid, use_model_geo in zip(uuid_list, use_model_geo_list):
            obj_uuid = ElementAdapter.GUID.FromString(obj_uuid)

            ele = ElementAdapter.BaseElementAdapter.FromGUID(obj_uuid, doc)

            if not ele.IsNull():
                if use_model_geo:
                    sel_geo_ele = NodeObjectUtil.create_objects_list(ele.GetModelGeometry())
                else:
                    sel_geo_ele = NodeObjectUtil.create_objects_list(ele.GetGeometry())

                count = len(geo_eles)

                for geo_ele in sel_geo_ele:
                    if isinstance(geo_ele, (AllplanGeo.Polyhedron3D, AllplanGeo.BRep3D)) and not geo_ele.IsValid():
                        continue

                    geo_eles.append(geo_ele)

                    geo_type = str(geo_ele)
                    geo_type = geo_type[0 : geo_type.find("(")]

                    geo_types.append(geo_type)

                if count < len(geo_eles):
                    geo_uuid.append(str(obj_uuid))
                    geo_model.append(use_model_geo)

        build_ele.Object.value                = geo_eles
        build_ele.ObjectType.value            = geo_types
        build_ele.AssociativeObjectUUID.value = geo_uuid
        build_ele.UseModelGeometry.value      = geo_model


    def start(self) -> bool:
        """
        Start the interactor

        Returns:
            True:  input started
            False: input is complete
        """

        if self.build_ele.Executed.value:
            self.execute()
            return False

        self._reset()

        NodeBaseInteractor.start(self)

        self.coord_input.InitFirstElementInput(AllplanIFW.InputStringConvert(self.display_text))

        return True


    def _reset(self):
        """
        Reset the input data
        """

        build_ele = self.build_ele

        build_ele.Executed.value = False

        build_ele.ObjectType.value            = []
        build_ele.Object.value                = []
        build_ele.AssociativeObjectUUID.value = []
        build_ele.UseModelGeometry.value      = []
        build_ele.ShowObject.value            = []


    def on_cancel_function(self) -> bool:
        """
        Check for input function cancel in case of ESC

        Returns:
            True/False for success.
        """

        if self.build_ele.Object.value:
            self.build_ele.Executed.value = True

        return True


    def process_mouse_msg(self,
                          mouse_msg: int,
                          pnt      : AllplanGeo.Point2D,
                          msg_info : AllplanIFW.AddMsgInfo) -> bool:
        """
        Process the mouse message event

        Args:
            mouse_msg:  the mouse message.
            pnt:        the input point in view coordinates
            msg_info:   additional message info.

        Returns:
            True/False for success.
        """

        #----------------- select the object

        build_ele = self.build_ele

        self.coord_input.SelectElement(mouse_msg, pnt, msg_info, True, True, True)

        if self.coord_input.IsMouseMove(mouse_msg):
            return True

        sel_ele = self.coord_input.GetSelectedElement()

        if sel_ele.IsNull():
            return True


        #----------------- get the geometry

        sel_geo_ele = self.coord_input.GetSelectedGeometryElement()

        if not sel_geo_ele:
            sel_geo_ele = sel_ele.GetModelGeometry()

        if not sel_geo_ele:
            return True

        obj_uuid = sel_ele.GetModelElementUUID()


        #----------------- add the geometry

        sel_geo_ele = NodeObjectUtil.create_objects_list(sel_geo_ele)

        for geo_ele in sel_geo_ele:
            build_ele.Object.value.append(geo_ele)

            geo_type = str(geo_ele)
            geo_type = geo_type[0 : geo_type.find("(")]

            build_ele.ObjectType.value.append(geo_type)
            build_ele.ShowObject.value.append(False)

        build_ele.UseModelGeometry.value.append(len(sel_geo_ele) > 1)
        build_ele.AssociativeObjectUUID.value.append(str(obj_uuid))


        #----------------- draw the preview and set the input state

        self.draw_preview()

        self.enable_need_update()

        if build_ele.ObjectCount.value and build_ele.ObjectCount.value == len(build_ele.AssociativeObjectUUID.value):
            build_ele.Executed.value = True
            return True

        second_display_text = self.get_string_table_entry("1228", "Select the next object / enter Esc to end selection")

        self.coord_input.InitNextElementInput(AllplanIFW.InputStringConvert(second_display_text))

        return True


    def draw_preview(self):
        """
        Draw the preview
        """

        self.execute()


    def _create_output(self):
        """ execute the node """

        self._set_node_output(self.build_ele.Object)
