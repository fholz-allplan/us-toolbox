import NemAll_Python_Geometry as AllplanGeo

from .abstract_classes.RightSided import RightSided
from .elements.connector.ConnectorLeft import ConnectorLeft
from .elements.connector.ConnectorRight import ConnectorRight
from .elements.Model import Model
from .elements.pillar.PillarLeft import PillarLeft
from .elements.pillar.PillarRight import PillarRight
from .elements.stiffener.StiffenerLeft import StiffenerLeft
from .elements.stiffener.StiffenerRight import StiffenerRight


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


def modify_element_property(build_ele, name, value):
    """
    Modify property of element

    Args:
        build_ele:  the building element.
        name:       the name of the property.
        value:      new value for property.

    Returns:
        True/False if palette refresh is necessary
    """
    return True


def create_element(build_ele, doc):
    """
    Creation of element

    Args:
        build_ele: the building element.
        doc:       input document
    """

    # SET SHIFT VECTOR
    RightSided.set_shift_vector(
        build_ele.XHandleOffset.value, build_ele.ZHandleOffset.value
    )

    # ----------------------------------------  MODEL ----------------------------------------------
    model = Model(
        build_ele.XHandleOffset.value,
        build_ele.ZHandleOffset.value,
        "ChannelBeam",
        build_ele.get_params_list(),
        build_ele.get_hash(),
        build_ele.pyp_file_name,
        build_ele.ZRotationAngle.value,
        build_ele.CreateAsPythonPartCheckbox.value,
    )
    # Set and Update Element reference point
    model.reference_point = AllplanGeo.Point3D(0, 0, 0)
    model.update_reference_point(model.local_point)

    # -------------------------------------  PILLAR LEFT ---------------------------------------------
    pillar_left = PillarLeft(
        build_ele.LeftBeamHeight.value,
        build_ele.LeftBeamFlangeThickness.value,
        build_ele.LeftBeamWebThickness.value,
        build_ele.LeftBeamZOffset.value,
        build_ele.LeftBeamXOffset.value,
        build_ele.LeftStiffenerPlateWidth.value,
    )
    # Set and Update Element reference point
    pillar_left.reference_point = AllplanGeo.Point3D(model.reference_point)
    pillar_left.update_reference_point(pillar_left.local_point)

    # -------------------------------------  PILLAR RIGHT -------------------------------------------
    pillar_right = PillarRight(
        build_ele.RightBeamHeight.value,
        build_ele.RightBeamFlangeThickness.value,
        build_ele.RightBeamWebThickness.value,
        build_ele.RightBeamZOffset.value,
        build_ele.RightBeamXOffset.value,
        build_ele.RightStiffenerPlateWidth.value,
        build_ele.LeftBeamSameAsRightCheckbox.value,
    )
    # Set and Update Element reference point
    pillar_right.reference_point = AllplanGeo.Move(
        model.reference_point, pillar_right.get_shift_vector()
    )
    pillar_right.update_reference_point(pillar_right.local_point)

    # -------------------------------------  STIFFENER LEFT -------------------------------------------
    stiffener_left = StiffenerLeft(
        pillar_left.height - pillar_left.flange_thickness * 2,
        build_ele.LeftStiffenerPlateWidth.value,
        build_ele.LeftStiffenerPlateThickness.value,
        {
            "inner_width": build_ele.LeftStiffenerPlateInnerSlopeWidth.value,
            "inner_height": build_ele.LeftStiffenerPlateInnerSlopeHeight.value,
            "top_outer_width": build_ele.LeftStiffenerPlateTopOuterSlopeWidth.value,
            "top_outer_height": build_ele.LeftStiffenerPlateTopOuterSlopeHeight.value,
            "bot_outer_width": build_ele.LeftStiffenerPlateBottomOuterSlopeWidth.value,
            "bot_outer_height": build_ele.LeftStiffenerPlateBottomOuterSlopeHeight.value,
        },
        pillar_left.web_thickness,
        build_ele.LeftOuterStiffenerCheckbox.value,
    )
    # Set and Update Element reference point
    stiffener_left.reference_point = AllplanGeo.Move(
        pillar_left.reference_point,
        AllplanGeo.Vector3D(
            pillar_left.web_thickness / 2, 0, pillar_left.flange_thickness
        ),
    )
    stiffener_left.update_reference_point(stiffener_left.local_point)

    # -------------------------------------  STIFFENER RIGHT -------------------------------------------
    stiffener_right = StiffenerRight(
        pillar_right.height - pillar_right.flange_thickness * 2,
        build_ele.RightStiffenerPlateWidth.value,
        build_ele.RightStiffenerPlateThickness.value,
        {
            "inner_width": build_ele.RightStiffenerPlateInnerSlopeWidth.value,
            "inner_height": build_ele.RightStiffenerPlateInnerSlopeHeight.value,
            "top_outer_width": build_ele.RightStiffenerPlateTopOuterSlopeWidth.value,
            "top_outer_height": build_ele.RightStiffenerPlateTopOuterSlopeHeight.value,
            "bot_outer_width": build_ele.RightStiffenerPlateBottomOuterSlopeWidth.value,
            "bot_outer_height": build_ele.RightStiffenerPlateBottomOuterSlopeHeight.value,
        },
        pillar_right.web_thickness,
        build_ele.RightOuterStiffenerCheckbox.value,
        build_ele.RightStiffenerSameAsLeft.value,
    )
    # Set and Update Element reference point
    stiffener_right.reference_point = AllplanGeo.Move(
        pillar_right.reference_point,
        AllplanGeo.Vector3D(
            -pillar_right.web_thickness / 2, 0, pillar_right.flange_thickness
        ),
    )
    stiffener_right.update_reference_point(stiffener_right.local_point)

    # ----------------------------------------  CONNECTOR LEFT ------------------------------------------------
    connector_left = ConnectorLeft(
        build_ele.ConnectorPlateHeightLeft.value,
        build_ele.ConnectorPlateWidthLeft.value,
        build_ele.ConnectorPlateThicknessLeft.value,
    )
    # Set and Update Element reference point
    connector_left.reference_point = AllplanGeo.Move(
        stiffener_left.reference_point,
        AllplanGeo.Vector3D(
            pillar_left.offset_web, stiffener_left.thickness, pillar_left.offset_flange
        ),
    )
    connector_left.update_reference_point(connector_left.local_point)

    # ----------------------------------------  CONNECTOR RIGHT ------------------------------------------------
    connector_right = ConnectorRight(
        build_ele.ConnectorPlateHeightRight.value,
        build_ele.ConnectorPlateWidthRight.value,
        build_ele.ConnectorPlateThicknessRight.value,
        build_ele.LeftConnectorPlateSameAsRightCheckbox.value,
    )
    # Set and Update Element reference point
    connector_right.reference_point = AllplanGeo.Move(
        stiffener_right.reference_point,
        AllplanGeo.Vector3D(
            -pillar_right.offset_web + stiffener_right.width,
            stiffener_right.thickness,
            pillar_right.offset_flange,
        ),
    )
    connector_right.update_reference_point(connector_right.local_point)

    # ---------------------------------------- BUILDING CONSTRUCTOR ------------------------------------------------
    model.add_internal_element(pillar_left)
    model.add_internal_element(pillar_right)

    pillar_left.add_internal_element(stiffener_left)
    pillar_right.add_internal_element(stiffener_right)

    stiffener_left.add_internal_element(connector_left)
    stiffener_right.add_internal_element(connector_right)

    # ------ Building everything ------
    model_ele_list = []
    model_ele_list.extend(model.build())

    return model_ele_list, None


def on_control_event(build_ele, event_id):
    """
    On control event

    Args:
        build_ele:  the building element.
        event_id:   event id of control.

    Returns:
        True/False if palette refresh is necessary
    """
    print("Buttons.py (on_control_event called, eventId: ", event_id, ")")
    return True


class ChannelBeam:
    def __init__(self, build_ele):
        self.build_ele = build_ele

    def create(self):
        model_ele_list = []
        print("ChannelBeam is created.")

        return model_ele_list, None
