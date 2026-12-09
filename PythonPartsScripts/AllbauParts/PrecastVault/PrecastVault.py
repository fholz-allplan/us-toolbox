# Initial development – Allbau Software GmbH, http://www.allplan-tools.de
import webbrowser
from ..part_version import *

import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_Utility as AllplanUtil
from PythonPart import View2D3D, PythonPart

from AllbauLibrary.StdReinfShapeBuilder.RotationAngles import RotationAngles
from ..CommonGeometry.AxisSystem import AxisSystem
from ..CommonGeometry.MatrixProviders import BoxMatrixProvider
from ..CommonGeometry.GeometryConversionTools import get_3d_ele, get_2d_ele
from ..Manhole.ManholeEnums import ePartConnectionType
from ..Manhole.ManholeFunc import *

from ..PrecastVault.VaultPart import *
from ..PrecastVault.PartReinforcement import *
from ..PrecastVault.VaultFoundationPart import *
from ..PrecastVault.VaultFoundationSlab import *
from ..PrecastVault.VaultTopSlab import *
from ..PrecastVault.VaultTopPart import *
from ..PrecastVault.Baffle import Baffle
from ..CommonGeometry.Holes import *
from ..CommonViews.ViewsUtils import *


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

    Returns:
            tuple  with created elements, handles and (optional) reinforcement.
    """

    print('Create_element function starts')

    pvault = PrecastVault(build_ele, doc)
    pvault.create()

    # [Elements], [Handles], [Reinforcement]
    return pvault.model_ele_list, [], pvault.reinf_ele_list


def on_control_event(build_ele, event_id):
    APP_name = 'Vault'

    if event_id == 1000:
        print("event fired: ", event_id)
        webbrowser.open(vault_youtube)
        return True
    elif event_id == 2000:
        print("event fired: ", event_id)
        webbrowser.open(
            'mailto:' + email_address + '?subject=' + email_subject + APP_name + ' ' + vault_version + '&body=' + email_body)
        return True

    else:
        print("unknown event id ", event_id)

    return False


def _pval(build_ele, name, default=None):
    """Value of an optional palette parameter (older palettes do not define the v2 parameters)."""
    try:
        param = getattr(build_ele, name, None)
    except AttributeError:
        param = None
    return param.value if param is not None else default


def _legacy_fixture_spec(build_ele, name):
    fixture = _pval(build_ele, name)
    if fixture is None:
        return None
    return (fixture.GetPath(), fixture.GetGroup(), fixture.GetElement())


def _fixture_spec(build_ele, path_name, legacy_name=None):
    """Library file path (v2 palette) or legacy Fixture tuple (original palette)."""
    path = _pval(build_ele, path_name)
    if path is not None:
        return str(path)
    if legacy_name:
        return _legacy_fixture_spec(build_ele, legacy_name)
    return None


WALL_NAMES = {'Front wall': 'front', 'Back wall': 'back', 'Left wall': 'left', 'Right wall': 'right'}


def inner_wall_frames(length, width):
    """
    Inner wall faces in vault coordinates (origin = inner bottom center, z = 0 top of bottom slab).
    side -> ((center x, center y), tangent U, inward normal N, wall length)
    U follows the BoxMatrixProvider wall x axis.
    """
    return {
        'front': ((0., -width / 2.), (1., 0., 0.), (0., 1., 0.), length),
        'back': ((0., width / 2.), (-1., 0., 0.), (0., -1., 0.), length),
        'left': ((-length / 2., 0.), (0., -1., 0.), (1., 0., 0.), width),
        'right': ((length / 2., 0.), (0., 1., 0.), (-1., 0., 0.), width),
    }


def wall_point(frame, u, z):
    """Point on the inner wall face, u measured from the wall center along U."""
    (cx, cy), tangent, _, _ = frame
    return (cx + u * tangent[0], cy + u * tangent[1], z)


def wall_u(frame, x, y):
    (cx, cy), tangent, _, _ = frame
    return (x - cx) * tangent[0] + (y - cy) * tangent[1]


def centered_positions(count, spacing):
    """count positions with the given spacing, centered on 0."""
    return [(k - (count - 1) / 2.) * spacing for k in range(max(0, count))]


def unistrut_segments(z_bottom, z_top, offset, blockers, joints=(), min_len=1.0):
    """
    Vertical segments from z_bottom + offset to z_top - offset, split at the part joints and
    interrupted by (zmin, zmax) openings; held back by offset at every end.
    """
    breaks = [z_bottom] + sorted(j for j in joints if z_bottom + 1e-6 < j < z_top - 1e-6) + [z_top]
    segments = [(a + offset, b - offset) for a, b in zip(breaks, breaks[1:])]
    for zmin, zmax in blockers:
        cut_a, cut_b = zmin - offset, zmax + offset
        trimmed = []
        for a, b in segments:
            if cut_b <= a or cut_a >= b:
                trimmed.append((a, b))
                continue
            if cut_a > a:
                trimmed.append((a, cut_a))
            if cut_b < b:
                trimmed.append((cut_b, b))
        segments = trimmed
    return [(a, b) for a, b in segments if b - a > min_len]


def wall_fixture_axes(tangent, normal, rot_x_deg=0., rot_z_deg=0.):
    """
    World X and Z axes of a fixture placed on an inner wall face.
    The fixture is used as modeled in plan: local X along the wall, local Y into the vault, local Z up;
    then rotated about its local X (rot_x) and local Z (rot_z): R = Rz * Rx.
    """
    ax, az = math.radians(rot_x_deg), math.radians(rot_z_deg)
    cx, sx, cz, sz = math.cos(ax), math.sin(ax), math.cos(az), math.sin(az)

    def rot(v):
        v = (v[0], cx * v[1] - sx * v[2], sx * v[1] + cx * v[2])
        return (cz * v[0] - sz * v[1], sz * v[0] + cz * v[1], v[2])

    up = (0., 0., 1.)

    def to_world(v):
        return tuple(v[0] * tangent[i] + v[1] * normal[i] + v[2] * up[i] for i in range(3))

    return to_world(rot((1., 0., 0.))), to_world(rot((0., 0., 1.)))


def vault_corner_points(mode, length, width, t_long, t_short, ledge_long, ledge_short,
                        t_bottom, t_top, joints, has_top_slab, split_bottom, split_top):
    """
    Interior and/or exterior vertical-edge corner points at the bottom and top of each precast piece.
    joints: inner z levels [0, j1, ..., H] of the wall parts. mode: 'Interior', 'Exterior' or 'Both'.
    """
    wall = (length / 2. + t_short, width / 2. + t_long)
    base = (wall[0] + ledge_short, wall[1] + ledge_long)
    inner = (length / 2., width / 2.)
    exterior, interior = [], []
    count = len(joints) - 1
    if split_bottom:
        exterior += [(-t_bottom, base), (0., base)]
    for k in range(count):
        z_bot, z_top = joints[k], joints[k + 1]
        exterior.append((z_bot, wall) if (k > 0 or split_bottom) else (-t_bottom, base))
        exterior.append((z_top + t_top, wall) if (k == count - 1 and has_top_slab and not split_top)
                        else (z_top, wall))
        interior += [(z_bot, inner), (z_top, inner)]
    if has_top_slab and split_top and count > 0:
        exterior += [(joints[-1], wall), (joints[-1] + t_top, wall)]

    levels = []
    if mode in ('Interior', 'Both'):
        levels += interior
    if mode in ('Exterior', 'Both'):
        levels += exterior
    points, seen = [], set()
    for z, (hx, hy) in levels:
        for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            pnt = (sx * hx, sy * hy, z)
            key = tuple(round(c, 3) for c in pnt)
            if key not in seen:
                seen.add(key)
                points.append(pnt)
    return points


def _hole_extra_params(prefix):
    """Per-opening v2 parameters copied to newly added openings."""
    names = [f'{prefix}HoleArray', f'{prefix}HoleArrayCntX', f'{prefix}HoleArraySpcX',
             f'{prefix}HoleArrayCntY', f'{prefix}HoleArraySpcY', f'{prefix}HoleEncl',
             f'{prefix}HoleEnclWidth', f'{prefix}HoleEnclHeight', f'{prefix}HoleEnclDepth',
             f'{prefix}EnclConcreteRbGroup', f'{prefix}EnclRecessRbGroup',
             f'{prefix}HoleReplBars', f'{prefix}HoleReplQty', f'{prefix}HoleReplProj',
             f'{prefix}HoleDiagBars', f'{prefix}HoleDiagQty', f'{prefix}HoleDiagSpc', f'{prefix}HoleDiagLap',
             f'{prefix}HoleAlignBars', f'{prefix}HoleAlignQty', f'{prefix}HoleAlignSpc', f'{prefix}HoleAlignLap']
    if prefix == 'Round':
        names += ['RoundHolePipeD', 'RoundHoleInvert', 'RoundHoleOffset']
    return names


def modify_element_property(build_ele, name, value, hole_info=None):
    """
    Modify property of element

    Args:
        build_ele:  the building element.
        name:       the name of the property.
        value:      new value for property.

    Returns:
        True/False if palette refresh is necessary
    """
    print('\nParameter has been changed:\n\t' + f'name: {name} = {value}')

    if name == 'Height':
        build_ele.Height.value = value
        return True

    if name == 'Length':
        build_ele.Length.value = value
        return True
    print('val', value)
    print('name', name)
    if hole_info:
        getattr(build_ele, hole_info[1] + "Hole" + hole_info[0] + str(hole_info[2])).value = value
    # if name.find('[') != -1:
    #     # Get array parameter name
    #     param_name = name[:name.find('[')]
    #     param = getattr(build_ele, param_name)
    #     # Get indexes
    #     row_index = int(name[name.find('[') + 1: name.find(']')])
    #     col_index = int(name[name.find('(') + 1: name.find(')')])
    #     # extract gui row and assign new value
    #     row = list(param.value[row_index])
    #     row[col_index] = value
    #     # set changed row to gui
    #     param.value[row_index] = tuple(row)
    #     return True

    if name == "AddTopSlab":
        build_ele.AddTopSlab.value = value
        return True

    if name == "BottomPartSameAsTopCheckbox":
        build_ele.ThicknessBottom.value                     = build_ele.ThicknessTop.value
        build_ele.SplitBottom.value                         = build_ele.SplitTop.value
        build_ele.AddTopMat_BS.value                        = build_ele.AddTopMat_TS.value
        build_ele.ReinfMeshTypeFoundSlab.value              = build_ele.ReinfMeshTypeTopSlab.value
        build_ele.DX_BS.value                               = build_ele.DX_TS.value
        build_ele.StepX_BS.value                            = build_ele.StepX_TS.value
        build_ele.DY_BS.value                               = build_ele.DY_TS.value
        build_ele.StepY_BS.value                            = build_ele.StepY_TS.value
        build_ele.BarCover_BS.value                         = build_ele.BarCover_TS.value
        build_ele.PlacementCoverZ_BS.value                  = build_ele.PlacementCoverZ_TS.value
        build_ele.CenterBottomSlabReinf.value               = build_ele.CenterTopSlabReinf.value
        build_ele.BSXBPCoverData.value                      = build_ele.TSXBPCoverData.value
        build_ele.BSYBPCoverData.value                      = build_ele.TSYBPCoverData.value
        build_ele.BotDir_BS.value                           = build_ele.BotDir_TS.value
        build_ele.AddBotAngMesh.value                       = build_ele.AddTopAngMesh.value
        build_ele.ReinfMeshTypeFoundSlabBotMat.value        = build_ele.ReinfMeshTypeTopSlabTopMat.value
        build_ele.DX_BS_TopMat.value                        = build_ele.DX_TS_TopMat.value
        build_ele.StepX_BS_TopMat.value                     = build_ele.StepX_TS_TopMat.value
        build_ele.DY_BS_TopMat.value                        = build_ele.DY_TS_TopMat.value
        build_ele.StepY_BS_TopMat.value                     = build_ele.StepY_TS_TopMat.value
        build_ele.FoundationPartConfiguration.value         = build_ele.TopPartConfiguration.value
        build_ele.HorizontalLegBottomSlabReinf.value        = build_ele.HorizontalLegTopSlabReinf.value
        build_ele.VerticalLegBottomSlabReinf.value          = build_ele.VerticalLegTopSlabReinf.value
        build_ele.LapBottomSlabReinf.value                  = build_ele.LapTopSlabReinf.value
        build_ele.LBarDiameterBottomSlabReinf.value         = build_ele.LBarDiameterTopSlabReinf.value
        build_ele.BottomPartSameAsTopCheckbox.value = value
        return True

    if build_ele.BottomPartSameAsTopCheckbox.value == True:
        if name == "ThicknessTop":
            build_ele.ThicknessBottom.value                 = build_ele.ThicknessTop.value
        if name == "SplitTop":
            build_ele.SplitBottom.value                     = build_ele.SplitTop.value
        if name == "AddTopMat_TS":
            build_ele.AddTopMat_BS.value                    = build_ele.AddTopMat_TS.value
        if name == "ReinfMeshTypeTopSlab":
            build_ele.ReinfMeshTypeFoundSlab.value          = build_ele.ReinfMeshTypeTopSlab.value
        if name == "DX_TS":
            build_ele.DX_BS.value                           = build_ele.DX_TS.value
        if name == "StepX_TS":
            build_ele.StepX_BS.value                        = build_ele.StepX_TS.value
        if name == "DY_TS":
            build_ele.DY_BS.value                           = build_ele.DY_TS.value
        if name == "StepY_TS":
            build_ele.StepY_BS.value                        = build_ele.StepY_TS.value
        if name == "BarCover_TS":
            build_ele.BarCover_BS.value                     = build_ele.BarCover_TS.value
        if name == "PlacementCoverZ_TS":
            build_ele.PlacementCoverZ_BS.value              = build_ele.PlacementCoverZ_TS.value
        if name == "CenterTopSlabReinf":
            build_ele.CenterBottomSlabReinf.value           = build_ele.CenterTopSlabReinf.value
        if name == "TSXBPCoverData":
            build_ele.BSXBPCoverData.value                  = build_ele.TSXBPCoverData.value
        if name == "TSYBPCoverData":
            build_ele.BSYBPCoverData.value                  = build_ele.TSYBPCoverData.value
        if name == "BotDir_TS":
            build_ele.BotDir_BS.value                       = build_ele.BotDir_TS.value
        if name == "AddTopAngMesh":
            build_ele.AddBotAngMesh.value                   = build_ele.AddTopAngMesh.value
        if name == "ReinfMeshTypeTopSlabTopMat":
            build_ele.ReinfMeshTypeFoundSlabBotMat.value    = build_ele.ReinfMeshTypeTopSlabTopMat.value
        if name == "DX_TS_TopMat":
            build_ele.DX_BS_TopMat.value                    = build_ele.DX_TS_TopMat.value
        if name == "StepX_TS_TopMat":
            build_ele.StepX_BS_TopMat.value                 = build_ele.StepX_TS_TopMat.value
        if name == "DY_TS_TopMat":
            build_ele.DY_BS_TopMat.value                    = build_ele.DY_TS_TopMat.value
        if name == "StepY_TS_TopMat":
            build_ele.StepY_BS_TopMat.value                 = build_ele.StepY_TS_TopMat.value
        if name == "TopPartConfiguration":
            build_ele.FoundationPartConfiguration.value     = build_ele.TopPartConfiguration.value
        if name == "HorizontalLegTopSlabReinf":
            build_ele.HorizontalLegBottomSlabReinf.value    = build_ele.HorizontalLegTopSlabReinf.value
        if name == "VerticalLegTopSlabReinf":
            build_ele.VerticalLegBottomSlabReinf.value      = build_ele.VerticalLegTopSlabReinf.value
        if name == "LapTopSlabReinf":
            build_ele.LapBottomSlabReinf.value              = build_ele.LapTopSlabReinf.value
        if name == "LBarDiameterTopSlabReinf":
            build_ele.LBarDiameterBottomSlabReinf.value     = build_ele.LBarDiameterTopSlabReinf.value

    return False


class PrecastVault(SectionDimensionsInterface):
    def __init__(self, build_ele, doc):
        """
        Constructor
        :param build_ele:   object BuildingElement
        :param doc:         object NemAll_Python_IFW_ElementAdapter.DocumentAdapter
        """
        self.model_ele_list = []
        self.handle_list = []
        self.reinf_ele_list = []
        self.library_ele_list = []
        self.views_list = []
        self.build_ele = build_ele
        self.doc = doc
        self.parts = []
        self.create_as = build_ele.RadioGroupCreateAs.value
        self.lifters_data = dict()

        # ---------- Joints Dimensions ----------
        self.joint_type = self.__get_joint_type(build_ele.JointType.value)
        self.joint_length = build_ele.JointLength.value
        self.joint_depth = build_ele.JointDepth.value
        self.joint_slope = build_ele.JointSlope.value

        # ---------- Inner Dimensions ----------
        self.height_split = build_ele.HeightSplit.value
        self.height = build_ele.Height.value
        self.width = build_ele.Width.value
        self.length = build_ele.Length.value
        self.riser_input = self.parse_height()

        # ---------- Slabs Dimensions ----------
        self.bot_same_as_top = build_ele.BottomPartSameAsTopCheckbox.value
        self.isTopSlab = build_ele.AddTopSlab.value
        self.top_slab_thickness = build_ele.ThicknessTop.value
        self.bottom_slab_thickness = build_ele.ThicknessBottom.value
        self.dropkey_depth = build_ele.DropkeyDepth.value
        self.dropkey_width = build_ele.DropkeyWidth.value
        self.ledge_length_long = build_ele.LedgeLengthLong.value
        self.ledge_length_short = build_ele.LedgeLengthShort.value
        self.split_bottom = build_ele.SplitBottom.value
        self.split_top = build_ele.SplitTop.value
        self.top_y = build_ele.DX_TS.value
        self.top_x = build_ele.DY_TS.value
        self.top_dir = build_ele.BotDir_TS.value
        self.bot_y = build_ele.DX_BS.value
        self.bot_x = build_ele.DY_BS.value
        self.bot_dir = build_ele.BotDir_BS.value
        # center slab reinforcement if one layer
        if build_ele.AddTopMat_BS.value:
            build_ele.CenterBottomSlabReinf.value = False

        if build_ele.AddTopMat_TS.value:
            build_ele.CenterTopSlabReinf.value = False

        if build_ele.CenterTopSlabReinf.value and not build_ele.AddTopMat_TS.value:
            if self.top_dir == 'Y':
                self.build_ele.PlacementCoverZ_TS.value = self.top_slab_thickness / 2 - self.top_y
            else:
                self.build_ele.PlacementCoverZ_TS.value = self.top_slab_thickness / 2 - self.top_x
        if build_ele.CenterBottomSlabReinf.value and not build_ele.AddTopMat_BS.value:
            if self.bot_dir == 'Y':
                self.build_ele.PlacementCoverZ_BS.value = self.bottom_slab_thickness / 2 - self.bot_x
            else:
                self.build_ele.PlacementCoverZ_BS.value = self.bottom_slab_thickness / 2 - self.bot_y



        # ---------- Walls Dimensions ----------
        self.wall_thickness_long = build_ele.WallThicknessLong.value
        self.wall_thickness_short = build_ele.WallThicknessShort.value
        self.vert_bar_size = build_ele.DX_W.value
        self.hori_bar_size = build_ele.DY_W.value
        self.wall_inn_dir = build_ele.BotDir_W.value
        if build_ele.CenterWallReinf.value:
            if self.wall_inn_dir == 'Vertical':
                if self.wall_thickness_long < self.wall_thickness_short:
                    self.build_ele.PlacementCoverZ_W.value = self.wall_thickness_long / 2 - self.vert_bar_size
                elif self.wall_thickness_short <= self.wall_thickness_long:
                    self.build_ele.PlacementCoverZ_W.value = self.wall_thickness_short / 2 - self.vert_bar_size
            else:
                if self.wall_thickness_long < self.wall_thickness_short:
                    self.build_ele.PlacementCoverZ_W.value = self.wall_thickness_long / 2 - self.hori_bar_size
                elif self.wall_thickness_short <= self.wall_thickness_long:
                    self.build_ele.PlacementCoverZ_W.value = self.wall_thickness_short / 2 - self.hori_bar_size

        # ---------- Baffles ----------
        self.has_baffle = build_ele.bAddBaffles.value
        self.baffle_thickness = 0
        if self.has_baffle:
            self.baffle_list = list()
            self.baffle_count = build_ele.BafflesCount.value
            self.baffle_thickness = build_ele.BaffleThickness.value
            self.baffle_height = build_ele.BaffleHeight.value
            self.baffle_slot_width = build_ele.SlotWidth.value
            self.baffle_slot_depth_floor = build_ele.SlotDepthFloor.value
            self.baffle_slot_depth_walls = build_ele.SlotDepthWalls.value
            self.baffle_slot_height_type = build_ele.bFloorToCeilingSlot.value
            self.baffle_wall_to_slot_ext = build_ele.BaffleToSlotExt.value
            self._baffle_slot_height = None

            self.baffle_dist_list = list()
            for i in range(len(self.build_ele.BafflesDistance.value)):
                self.baffle_dist_list.append(
                    self.build_ele.BafflesDistance.value[i][0])

        # ---------- Common Properties ----------
        self.com_prop = AllplanBaseElements.CommonProperties()
        if build_ele.UseGlobalProperties.value == 1:
            self.com_prop.GetGlobalProperties()
        else:
            self.com_prop.Color = build_ele.Color.value
            self.com_prop.ColorByLayer = build_ele.ColorByLayer.value
            self.com_prop.Pen = build_ele.Pen.value
            self.com_prop.PenByLayer = build_ele.PenByLayer.value
            self.com_prop.Stroke = build_ele.Stroke.value
            self.com_prop.StrokeByLayer = build_ele.StrokeByLayer.value
            self.com_prop.Layer = build_ele.Layer.value
            self.com_prop.use_global_props = build_ele.UseGlobalProperties.value
            self.com_prop.use_help_construction = build_ele.UseHelpConstruction.value
        self.rcom_prop = AllplanBaseElements.CommonProperties(self.com_prop)
        self.rcom_prop.Layer = build_ele.RLayer.value

        # ---------- Lifters Properties ----------
        self.lifters_data['include_lifters'] = self.build_ele.bAddLifters.value
        self.lifters_data['include_pull_steel'] = self.build_ele.bAddPullSteel.value
        self.lifters_data['pull_iron_placement'] = _pval(build_ele, 'PullIronPlacement', 'Slab')
        self.lifters_data['pull_steel_spec'] = _fixture_spec(build_ele, 'PullIronFixturePath', 'PullSteelProp')
        if self.build_ele.FixtureCatalog.value == 0:  # From library
            self.lifters_data['fixture_spec'] = _fixture_spec(build_ele, 'LifterFixturePath', 'LifterFixtureProp')
        else:  # From Manufacturer's catalog
            path = self.build_ele.ProductFixturePath.value
            if path.find(":") == -1:
                path = AllplanSettings.AllplanPaths.GetStdPath() + build_ele.ProductFixturePath.value
            self.lifters_data['fixture_spec'] = (path,
                                                 self.build_ele.ProductFixtureGroup.value,
                                                 self.build_ele.ProductFixtureElement.value)
        if self.lifters_data['include_lifters'] and not self.lifters_data['fixture_spec']:
            print("Vault: lifters enabled but no lifter fixture selected")
        if self.lifters_data['include_pull_steel'] and not self.lifters_data['pull_steel_spec']:
            print("Vault: pull irons enabled but no pull iron fixture selected")

        self.lifters_data['lifters_input_mode'] = self.build_ele.SlabLiftersDistanceInputMode.value
        self.lifters_data['lifters_x'] = self.build_ele.SlabLiftersDistanceFromShortSide.value
        self.lifters_data['lifters_y'] = self.build_ele.SlabLiftersDistanceFromLongSide.value
        self.lifters_data['lifters_center'] = self.build_ele.SlabCenterWallLiftersDistance.value
        self.lifters_data['rot_angle'] = self.build_ele.RotAngle.value
        if self.lifters_data['lifters_input_mode'] == 'Fraction of length':
            self.lifters_data['lifters_x'] = self.build_ele.SlabLiftersFractDistanceFromShortSide.value * (
                        self.length + 2 * self.wall_thickness_short)
            self.lifters_data['lifters_y'] = self.build_ele.SlabLiftersFractDistanceFromLongSide.value * (
                        self.width + 2 * self.wall_thickness_long)
            # self.lifters_data['lifters_center'] = self.build_ele.SlabCenterWallLiftersFracDistance.value
        self.lifters_data['lifters_wall_rule'] = self.build_ele.WallLiftersIncludeTo.value
        self.lifters_data['lifters_wall_distance'] = self.build_ele.WallLiftersDistanceFromTop.value
        self.lifters_data['lifters_wall_face'] = self.build_ele.WallLiftersFace.value
        self.lifters_data['foundation_lifters'] = self.build_ele.FoundationLifters.value

        PrecastVaultPart.someattr = ""

        # ------------- Holes Data -------------
        self.round_holes_count = self.build_ele.RoundHolesCnt.value
        self.rect_holes_count = self.build_ele.RectHolesCnt.value
        self.hole_data, self.hole_data_dict, self.holes_sides, self.hole_recess = self.read_holes_input(build_ele)

        # ------------- Terminators Data -------------
        self.terminators_data = []
        self.read_terminator_input(build_ele)


        # ------------- Useful Values-------------
        self.total_height = self.height + \
            self.top_slab_thickness + self.bottom_slab_thickness
        self.total_length = self.length + 2 * \
            self.wall_thickness_short + 2 * self.ledge_length_short
        self.total_width = self.width + 2 * \
            self.wall_thickness_long + 2 * self.ledge_length_long

        # ------------- Reinforcement Data -------------
        self.with_reinf = build_ele.CreateReinf.value
        self.reinforcement_mode = build_ele.ReinforcementMode.value
        if self.reinforcement_mode == 0:
            self.with_mesh = False
        elif self.reinforcement_mode == 1:
            self.with_mesh = True

        # self.concrete_grade = build_ele.ConcrGrade.value
        # self.steel_grade = build_ele.SteelGrade.value

        if self.with_reinf:
            self.pm = RPosEnumerator(self.doc)
            self.pm.trace = False

            self.concrete_grade = build_ele.ConcrGrade.value
            self.steel_grade = build_ele.SteelGrade.value

            if self.reinforcement_mode == 1:
                self.mesh_bending_dir = build_ele.MeshBendingDir.value

            self.wall_reinf_input = self.read_wall_reinforcement_input()
            self.wall_reinf_layer_input = {
                'reinf_layer': self.build_ele.WallReinfLayer.value,
                'front_wall_layer': self.build_ele.FrontWallReinfLayer.value,
                'back_wall_layer': self.build_ele.BackWallReinfLayer.value,
                'left_wall_layer': self.build_ele.LeftWallReinfLayer.value,
                'right_wall_layer': self.build_ele.RightWallReinfLayer.value
            }
            print("self.wall_reinf_layer_input: ", self.wall_reinf_layer_input)

            self.wall_mesh_input = self.read_wall_mesh_input()
            self.top_slab_reinf_input = self.read_top_slab_reinforcement_input()
            self.bot_slab_reinf_input = self.read_bot_slab_reinforcement_input()
            self.hole_cover = self.build_ele.HoleCover.value
            self.min_rebar_segment = self.build_ele.MinRebarSegment.value
            # Replacement / supplemental bars are configured per opening (see read_holes_input)
            self.with_replacement_bars = self.reinforcement_mode == 0 and any(h.repl for h in self.hole_data)
            self.replacement_bars_multiplier = 1
            self.with_supplemental_bars = any(h.sup_diag or h.sup_align for h in self.hole_data)
            self.sup_bars_count = 1
            self.sup_bars_step = 0.
            self.sup_bars_dia = _pval(build_ele, 'D_Sup', 16.0)
            self.sup_bars_min_segment = _pval(build_ele, 'MinSupplSegment', 304.8)
            # Baffles reinforcement
            self.baffle_d = build_ele.D_Baffle.value
            self.baffle_step = build_ele.StepBaffle.value
            self.baffle_placement_cov = build_ele.StartEndPlacementCoverBaffle.value
            self.baffle_bar_cov = build_ele.BarStartEndCoverBaffle.value
            # Mesh reinforcement
            if self.with_mesh:
                self.wall_mesh_input = self.read_wall_mesh_input()
                self.top_cover_raiser_mesh = build_ele.TopCoverRaiserMesh.value
                self.bottom_cover_raiser_mesh = build_ele.BottomCoverRaiserMesh.value
                self.concrete_cover_raiser_mesh = build_ele.ConcreteCoverRaiserMesh.value
                self.second_layer_raiser_mesh = build_ele.SecondLayerRaiserMesh.value
                self.second_layer_cover_raiser_mesh = build_ele.SecondLayerCoverRaiserMesh.value
                self.wall_reinf_diameter_raiser_mesh = build_ele.WallReinfDiameterRaiserMesh.value
                self.bending_roller = build_ele.BendingRoller.value
                self.wall_ext_mesh_type = build_ele.WallExtMeshType.value
                self.mesh_overlap = self.build_ele.MeshOverlap.value
                #Corner mesh
                self.wall_corner_ext_mesh_type = self.build_ele.CornerExtMeshType.value
                self.short_side_length_corner_mesh = self.build_ele.ShortSideRaiserCornerMeshLength.value
                self.long_side_length_corner_mesh = self.build_ele.LongSideRaiserCornerMeshLength.value

                # check if mesh is within baffle
                if build_ele.StartCoverBaffle.value > self.baffle_thickness:
                    build_ele.StartCoverBaffle.value = self.baffle_thickness

                build_ele.EndCoverBaffle.value = self.baffle_thickness - build_ele.StartCoverBaffle.value
                self.baffle_cover_dict = {
                    "top": build_ele.TopMeshCoverBaffle.value,
                    "bottom": build_ele.BottomMeshCoverBaffle.value,
                    "left": build_ele.LeftMeshCoverBaffle.value,
                    "right": build_ele.RightMeshCoverBaffle.value,
                    "start": build_ele.StartCoverBaffle.value,
                    "end": build_ele.EndCoverBaffle.value,
                }
                self.baffle_mesh_type = build_ele.BaffleMeshType.value

        #self.mesh_reinforcement = self.create_reinf_meshes(x1, y11, y12, skew_in_degrees, xAdjustment, LAdjustment)
        # ------------- Views input -------------
        self.with_views = build_ele.bCreateViews.value
        self.view_init_vec = build_ele.InitialViewOffsetVector.value
        self.view_offs_vec = build_ele.NextViewOffsetVector.value
        self.view_label_font_size = build_ele.ViewLabelFontSize.value
        self.view_label_font_height_width_rel = build_ele.FontHeightWidthRel.value
        self.view_dim_line_offs = build_ele.DimLineOffset.value

        # ------------- Dimension Points -------------
        self.dim_points_x = []
        self.dim_points_y = []
        self.dim_points_z = []
        self.total_height_points = []
        self.total_length_points = []
        self.total_width_points = []
        # ------------- Copies with holes ------------
        getattr(build_ele, 'RoundHoleCopyFromMe1').value = True
        self.__make_round_holes_copies(build_ele)
        getattr(build_ele, 'RectHoleCopyFromMe1').value = True
        self.__make_rect_holes_copies(build_ele)


    def __repr__(self):
        """
        General object info
        """
        description = '<%s>\n' \
                      '   height                 = %s\n' \
                      '   width                  = %s\n' \
                      '   length                 = %s\n' \
                      '   top_slab_thickness     = %s\n' \
                      '   bottom_slab_thickness  = %s\n' \
                      '   dropkey_depth          = %s\n' \
                      '   dropkey_width          = %s\n' \
                      '   ledge_length_long      = %s\n' \
                      '   ledge_length_short     = %s\n' \
                      '   split_bottom           = %s\n' \
                      '   joint_type             = %s\n' \
                      '   joint_length           = %s\n' \
                      '   joint_depth            = %s\n' \
                      '   joint_slope            = %s\n' \
                      '   wall_thickness_long    = %s\n' \
                      '   wall_thickness_short   = %s\n' \
                      % (self.__class__,
                         self.height,
                         self.width,
                         self.length,
                         self.top_slab_thickness,
                         self.bottom_slab_thickness,
                         self.dropkey_depth,
                         self.dropkey_width,
                         self.ledge_length_long,
                         self.ledge_length_short,
                         self.split_bottom,
                         self.joint_type,
                         self.joint_length,
                         self.joint_depth,
                         self.joint_slope,
                         self.wall_thickness_long,
                         self.wall_thickness_short)
        return description

    def read_terminator_input(self, build_ele):

        for prefix, count, hole_type in (('Round', self.round_holes_count, 'RoundHoleFree'),
                                         ('Rect', self.rect_holes_count, 'RectangularHoleFree')):
            for i in range(1, count + 1):
                terminator_data = {
                    'enable': bool(getattr(build_ele, f'Terminator{prefix}Hole{i}').value),
                    'number': int(getattr(build_ele, f'{prefix}HoleTerminatorNumber{i}').value),
                    'spec': _fixture_spec(build_ele, f'{prefix}HoleTerminatorPath{i}',
                                          f'{prefix}HoleTerminatorProp{i}'),
                    # The original palette placed terminators on the inside face
                    'face': _pval(build_ele, f'{prefix}HoleFixtureFace{i}', 'Inside'),
                    'rot_h': _pval(build_ele, f'{prefix}HoleFixtureRotH{i}', 0.),
                    'rot_n': _pval(build_ele, f'{prefix}HoleFixtureRotN{i}', 0.),
                    'hole_type': hole_type
                }
                if terminator_data['enable'] and not terminator_data['spec']:
                    print(f"Vault: terminator enabled for {prefix.lower()} opening {i} but no fixture selected")
                self.terminators_data.append(terminator_data)

    def read_holes_input(self, build_ele):
        """
        Hole data reader from building element
        :return:
        """
        holes_data = []
        hole_recess = dict()
        holes_data_dict = {'front': [],
                           'right': [],
                           'back': [],
                           'left': [],
                           'top': [],
                           'bottom': []}
        holes_sides = dict()

        factory = HoleFactory(self.build_ele, self.length,
                              self.width, self.height - self.dropkey_depth, 'left')
        elevation_mode = _pval(build_ele, 'HeightInputMode', 'Simple height split') == 'Elevations'

        def depth_values(side, depth_in, gui_depth_name, concrete_cover_side):
            """(con_cov, depth, length, center_Z) or None when the hole is outside of the member."""
            con_cov = self.get_side_con_cov(side)
            depth = con_cov - (depth_in or con_cov)
            if depth > con_cov:
                if gui_depth_name:
                    getattr(build_ele, gui_depth_name).value = 0
                return None
            if depth == con_cov:
                return None
            if depth < 0 and gui_depth_name:
                getattr(build_ele, gui_depth_name).value = con_cov

            # 1: concrete starts outside; 0: concrete starts inside
            if concrete_cover_side == 1:
                center_Z = 0
            elif concrete_cover_side == 0:
                center_Z = depth
            else:
                raise Exception("No such Concrete radio button!")
            return con_cov, depth, con_cov - depth, center_Z

        with_reinf = bool(_pval(build_ele, 'CreateReinf', False))
        bars_mode = _pval(build_ele, 'ReinforcementMode', 0) == 0

        def reinf_settings(prefix, i):
            """Per-opening (replacement, diagonal supplemental, aligned supplemental) settings or None."""
            if not with_reinf:
                return None, None, None
            repl = None
            if bars_mode and _pval(build_ele, f'{prefix}HoleReplBars{i}', False):
                repl = {'qty': max(1, int(_pval(build_ele, f'{prefix}HoleReplQty{i}', 1))),
                        'proj': max(0., _pval(build_ele, f'{prefix}HoleReplProj{i}', 0.))}

            def sup(kind):
                if not _pval(build_ele, f'{prefix}Hole{kind}Bars{i}', False):
                    return None
                return {'qty': max(1, int(_pval(build_ele, f'{prefix}Hole{kind}Qty{i}', 1))),
                        'step': max(0., _pval(build_ele, f'{prefix}Hole{kind}Spc{i}', 50.8)),
                        'overlap': max(0., _pval(build_ele, f'{prefix}Hole{kind}Lap{i}', 304.8))}

            return repl, sup('Diag'), sup('Align')

        def register(hole, side, dv, recess_type, concrete_cover_side, is_enclosure=False, reinf=(None, None, None)):
            con_cov, depth = dv[0], dv[1]
            hole.repl, hole.sup_diag, hole.sup_align = reinf
            hole.recess_type = recess_type
            hole.concrete_cover_side = concrete_cover_side
            hole.side = side
            hole.con_cov = con_cov
            hole.depth = depth
            hole.is_enclosure = is_enclosure
            if not hole.is_valid():
                return
            holes_data.append(hole)
            holes_data_dict[side].append(hole)
            holes_sides[hole] = side
            # 0 - Full; 1 - Partial; 2 - None
            hole_recess[hole] = {0: con_cov, 1: None, 2: 0}.get(recess_type)

        def array_input(prefix, i):
            if not _pval(build_ele, f'{prefix}HoleArray{i}', False):
                return 1, 1, 0., 0.
            return (max(1, int(_pval(build_ele, f'{prefix}HoleArrayCntX{i}', 1))),
                    max(1, int(_pval(build_ele, f'{prefix}HoleArrayCntY{i}', 1))),
                    _pval(build_ele, f'{prefix}HoleArraySpcX{i}', 0.),
                    _pval(build_ele, f'{prefix}HoleArraySpcY{i}', 0.))

        def add_openings(prefix, i, side, size_w, size_h, x, y, depth_vals, recess_type,
                         concrete_cover_side, make_hole, gui_y=True):
            """Parent opening, its array copies and the optional encompassing opening."""
            factory.matrix_config(side)
            factory.gui_parameters_dict['x'] = x
            factory.gui_parameters_dict['y'] = y if gui_y else None
            reinf = reinf_settings(prefix, i)
            parent = make_hole(x, y)
            register(parent, side, depth_vals, recess_type, concrete_cover_side, reinf=reinf)
            if not parent.is_valid():
                return
            members = [parent]
            base_x, base_y = factory.last_xy

            cnt_x, cnt_y, spc_x, spc_y = array_input(prefix, i)
            factory.gui_parameters_dict = {'x': None, 'y': None}
            for iy in range(cnt_y):
                for ix in range(cnt_x):
                    if ix == 0 and iy == 0:
                        continue
                    px, py = base_x + ix * spc_x, base_y + iy * spc_y
                    if not factory.fits(size_w, size_h, px, py):
                        print(f"Vault: {prefix.lower()} opening {i} array copy ({ix + 1}, {iy + 1}) "
                              "is outside of the member - skipped")
                        continue
                    copy = make_hole(px, py)
                    register(copy, side, depth_vals, recess_type, concrete_cover_side, reinf=reinf)
                    members.append(copy)

            if _pval(build_ele, f'{prefix}HoleArray{i}', False) and _pval(build_ele, f'{prefix}HoleEncl{i}', False):
                enc_w = _pval(build_ele, f'{prefix}HoleEnclWidth{i}', 0.)
                enc_h = _pval(build_ele, f'{prefix}HoleEnclHeight{i}', 0.)
                if enc_w <= 0 or enc_h <= 0:
                    return
                center_x = base_x + size_w / 2 + (cnt_x - 1) * spc_x / 2
                center_y = base_y + size_h / 2 + (cnt_y - 1) * spc_y / 2
                ex, ey = center_x - enc_w / 2, center_y - enc_h / 2
                if not factory.fits(enc_w, enc_h, ex, ey):
                    print(f"Vault: encompassing opening of {prefix.lower()} opening {i} "
                          "is outside of the member - skipped")
                    return
                enc_ccs = _pval(build_ele, f'{prefix}EnclConcreteRbGroup{i}', 0)
                enc_dv = depth_values(side, _pval(build_ele, f'{prefix}HoleEnclDepth{i}', 0.),
                                      f'{prefix}HoleEnclDepth{i}', enc_ccs)
                if enc_dv is None:
                    return
                enclosure = factory.rect_hole(enc_w, enc_h, ex, ey, i, enc_dv[2], enc_dv[3])
                register(enclosure, side, enc_dv, _pval(build_ele, f'{prefix}EnclRecessRbGroup{i}', 0),
                         enc_ccs, is_enclosure=True, reinf=reinf)
                if enclosure.is_valid():
                    # Supplemental bars go around the encompassing opening only
                    for hole in members:
                        hole.sup_diag = hole.sup_align = None

        for i in range(1, self.round_holes_count + 1):
            side = getattr(build_ele, f'RoundHoleMember{i}').value.split()[0].lower()
            d = getattr(build_ele, f'RoundHoleDiameter{i}').value
            x = getattr(build_ele, f'RoundHoleX{i}').value
            y = getattr(build_ele, f'RoundHoleY{i}').value
            depth_in = getattr(build_ele, f'RoundHoleDepth{i}').value
            recess_type = getattr(build_ele, f'RoundAddRecessRbGroup{i}').value
            concrete_cover_side = getattr(build_ele, f'RoundAddConcreteRbGroup{i}').value

            pipe_mode = elevation_mode and side in ('front', 'back', 'left', 'right') and \
                _pval(build_ele, f'RoundHolePipeD{i}') is not None
            if pipe_mode:
                pipe_d = _pval(build_ele, f'RoundHolePipeD{i}', 0.)
                offset = _pval(build_ele, f'RoundHoleOffset{i}', 0.)
                if pipe_d <= 0 or self.bottom_elevation is None:
                    continue
                d = pipe_d + 2 * offset
                y = _pval(build_ele, f'RoundHoleInvert{i}', 0.) - offset - self.bottom_elevation
                factory.matrix_config(side)
                max_y = factory.max_xy()[1] or 0.
                if y < 0 or y > max_y - d:
                    print(f"Vault: pipe opening {i} (elevation {y:.1f} above bottom) does not fit "
                          "in the wall height - skipped")
                    continue

            dv = depth_values(side, depth_in, f'RoundHoleDepth{i}', concrete_cover_side)
            if dv is None:
                continue

            def make_round(px, py, d=d, i=i, dv=dv):
                return factory.round_hole(d, px, py, i, dv[2], dv[3])

            add_openings('Round', i, side, d, d, x, y, dv, recess_type, concrete_cover_side,
                         make_round, gui_y=not pipe_mode)

        for i in range(1, self.rect_holes_count + 1):
            side = getattr(build_ele, f'RectHoleMember{i}').value.split()[0].lower()
            width = getattr(build_ele, f'RectHoleWidth{i}').value
            height = getattr(build_ele, f'RectHoleHeight{i}').value
            x = getattr(build_ele, f'RectHoleX{i}').value
            y = getattr(build_ele, f'RectHoleY{i}').value
            depth_in = getattr(build_ele, f'RectHoleDepth{i}').value
            recess_type = getattr(build_ele, f'RectAddRecessRbGroup{i}').value
            concrete_cover_side = getattr(build_ele, f'RectAddConcreteRbGroup{i}').value

            dv = depth_values(side, depth_in, f'RectHoleDepth{i}', concrete_cover_side)
            if dv is None:
                continue

            def make_rect(px, py, width=width, height=height, i=i, dv=dv):
                return factory.rect_hole(width, height, px, py, i, dv[2], dv[3])

            add_openings('Rect', i, side, width, height, x, y, dv, recess_type, concrete_cover_side, make_rect)

        return holes_data, holes_data_dict, holes_sides, hole_recess

    def get_side_con_cov(self, side):
        if side == "top":
            return self.top_slab_thickness + self.dropkey_depth
        elif side == "bottom":
            return self.bottom_slab_thickness
        elif side == "front":
            return self.wall_thickness_long
        elif side == "back":
            return self.wall_thickness_long
        elif side == "left":
            return self.wall_thickness_short
        elif side == "right":
            return self.wall_thickness_short
        else:
            raise Exception("No such side!")

    def read_wall_reinforcement_input(self):
        reinf_input = dict()
        reinf_input['single_mat_mode'] = not self.build_ele.bWallInnerMat.value
        reinf_input['single_mat_mode_base'] = not self.build_ele.bFWallInnerMat.value
        reinf_input['d_x'] = self.build_ele.DX_W.value
        reinf_input['d_y'] = self.build_ele.DY_W.value
        reinf_input['step_x'] = self.build_ele.StepX_W.value
        reinf_input['step_y'] = self.build_ele.StepY_W.value
        # Inner wall mat
        reinf_input['d_x_inn'] = self.build_ele.DX_InnMat.value
        reinf_input['d_y_inn'] = self.build_ele.DY_InnMat.value
        reinf_input['step_x_inn'] = self.build_ele.StepX_InnMat.value
        reinf_input['step_y_inn'] = self.build_ele.StepY_InnMat.value

        reinf_input['x_bar_cover'] = [
            self.build_ele.BarCover_W.value, self.build_ele.BarCover_W.value]
        reinf_input['y_bar_cover'] = [
            self.build_ele.BarCover_W.value, self.build_ele.BarCover_W.value]

        reinf_input['x_placement_cover_long'] = list(
            self.build_ele.LWVBPCoverData.value[0])
        reinf_input['y_placement_cover_long'] = list(
            self.build_ele.LWHBPCoverData.value[0])

        reinf_input['x_placement_cover_short'] = list(
            self.build_ele.SWVBPCoverData.value[0])
        reinf_input['y_placement_cover_short'] = list(
            self.build_ele.SWHBPCoverData.value[0])

        reinf_input['z_cover'] = self.build_ele.PlacementCoverZ_W.value
        reinf_input['bot_dir'] = eDir.Y if self.build_ele.BotDir_W.value == 'Horizontal' else eDir.X

        reinf_input['u_bar_checkbox'] = self.build_ele.bUseUbars.value
        reinf_input['l_bar_checkbox'] = self.build_ele.bAddLbars.value
        reinf_input['horizontal_bar_checkbox'] = self.build_ele.WallHorizontalHooks.value
        reinf_input['wrap_bar_hook_len'] = self.build_ele.WrapBarHookLen.value
        reinf_input['l_bar_ancorage_len'] = self.build_ele.AncLen.value
        reinf_input['horizontal_bar_hook_len'] = self.build_ele.HorizontalBarHookLength.value \
            if self.build_ele.WallHorizontalHooks.value \
            else 0
        reinf_input['use_U_bars'] = self.build_ele.bUseUbars.value
        reinf_input['reinf_layer'] = self.build_ele.WallReinfLayer.value

        return reinf_input

    def read_wall_mesh_input(self):
        mesh_input = dict()
        mesh_input['top_cover_raiser_mesh'] = self.build_ele.TopCoverRaiserMesh.value
        mesh_input['bottom_cover_raiser_mesh'] = self.build_ele.BottomCoverRaiserMesh.value
        mesh_input['concrete_cover_raiser_mesh'] = self.build_ele.ConcreteCoverRaiserMesh.value
        mesh_input['second_layer_raiser_mesh'] = self.build_ele.SecondLayerRaiserMesh.value
        mesh_input['second_layer_cover_raiser_mesh'] = self.build_ele.SecondLayerCoverRaiserMesh.value
        mesh_input['wall_reinf_diameter_raiser_mesh'] = self.build_ele.WallReinfDiameterRaiserMesh.value
        mesh_input['bending_roller'] = self.build_ele.BendingRoller.value
        mesh_input['wall_ext_mesh_type'] = self.build_ele.WallExtMeshType.value
        mesh_input['mesh_overlap'] = self.build_ele.MeshOverlap.value
        #Corner mesh
        mesh_input['wall_corner_ext_mesh_type'] = self.build_ele.CornerExtMeshType.value
        mesh_input['short_side_length_corner_mesh'] = self.build_ele.ShortSideRaiserCornerMeshLength.value
        mesh_input['long_side_length_corner_mesh'] = self.build_ele.LongSideRaiserCornerMeshLength.value

        return mesh_input

    def read_top_slab_reinforcement_input(self):
        reinf_input = dict()
        reinf_input['d_x'] = self.build_ele.DX_TS.value
        reinf_input['d_y'] = self.build_ele.DY_TS.value
        reinf_input['step_x'] = self.build_ele.StepX_TS.value
        reinf_input['step_y'] = self.build_ele.StepY_TS.value
        reinf_input['x_bar_cover'] = [self.build_ele.BarCover_TS.value, self.build_ele.BarCover_TS.value]
        reinf_input['y_bar_cover'] = [self.build_ele.BarCover_TS.value, self.build_ele.BarCover_TS.value]
        reinf_input['bar_cover_top_w'] = self.build_ele.BarCover_TSW.value
        reinf_input['mesh_type'] = self.build_ele.ReinfMeshTypeTopSlab.value
        reinf_input['mesh_bending_dir'] = self.build_ele.MeshBendingDir.value
        reinf_input['mesh_overlap'] = self.build_ele.MeshOverlap.value

        reinf_input['x_placement_cover'] = list(
            self.build_ele.TSXBPCoverData.value[0])
        reinf_input['y_placement_cover'] = list(
            self.build_ele.TSYBPCoverData.value[0])

        reinf_input['z_cover'] = self.build_ele.PlacementCoverZ_TS.value
        reinf_input['bot_dir'] = eDir.X if self.build_ele.BotDir_TS.value == "Y" else eDir.Y
        reinf_input['top_mat'] = self.build_ele.AddTopMat_TS.value
        reinf_input['top_mat_mesh_type'] = self.build_ele.ReinfMeshTypeTopSlabTopMat.value
        reinf_input['top_mat_d_x'] = self.build_ele.DX_TS_TopMat.value
        reinf_input['top_mat_d_y'] = self.build_ele.DY_TS_TopMat.value
        reinf_input['top_mat_step_x'] = self.build_ele.StepX_TS_TopMat.value
        reinf_input['top_mat_step_y'] = self.build_ele.StepY_TS_TopMat.value

        reinf_input['top_ang_mesh'] = self.build_ele.AddTopAngMesh.value
        reinf_input['top_ang_mesh_mesh_type'] = self.build_ele.ReinfMeshTypeTopAngle.value
        reinf_input['top_ang_mesh_wall_length'] = self.build_ele.WallLengthTopSlabAngMesh.value
        reinf_input['top_ang_mesh_slab_length'] = self.build_ele.SlabLengthTopSlabAngMesh.value

        reinf_input['bar_config'] = self.build_ele.TopPartConfiguration.value
        reinf_input['L_bar_d'] = self.build_ele.LBarDiameterTopSlabReinf.value
        reinf_input['horizontal_leg_length'] = self.build_ele.HorizontalLegTopSlabReinf.value
        reinf_input['vertical_leg_length'] = self.build_ele.VerticalLegTopSlabReinf.value
        reinf_input['overlap_length'] = self.build_ele.LapTopSlabReinf.value

        reinf_input["reinf_layer"] = self.build_ele.TopSlabReinfLayer.value
        reinf_input["reinf_layer_top_mat"] = self.build_ele.TopSlabTopMatReinfLayer.value

        return reinf_input

    def read_bot_slab_reinforcement_input(self):
        reinf_input = dict()
        reinf_input['d_x'] = self.build_ele.DX_BS.value
        reinf_input['d_y'] = self.build_ele.DY_BS.value
        reinf_input['step_x'] = self.build_ele.StepX_BS.value
        reinf_input['step_y'] = self.build_ele.StepY_BS.value
        reinf_input['x_bar_cover'] = [self.build_ele.BarCover_BS.value, self.build_ele.BarCover_BS.value]
        reinf_input['y_bar_cover'] = [self.build_ele.BarCover_BS.value, self.build_ele.BarCover_BS.value]
        reinf_input['bar_cover_bot_w'] = self.build_ele.BarCover_BSW.value
        reinf_input['mesh_type'] = self.build_ele.ReinfMeshTypeFoundSlab.value
        reinf_input['mesh_bending_dir'] = self.build_ele.MeshBendingDir.value
        reinf_input['mesh_overlap'] = self.build_ele.MeshOverlap.value

        reinf_input['x_placement_cover'] = list(
            self.build_ele.BSXBPCoverData.value[0])
        reinf_input['y_placement_cover'] = list(
            self.build_ele.BSYBPCoverData.value[0])

        reinf_input['z_cover'] = self.build_ele.PlacementCoverZ_BS.value
        reinf_input['bot_dir'] = eDir.X if self.build_ele.BotDir_BS.value == 'Y' else eDir.Y
        reinf_input['top_mat_mesh_type'] = self.build_ele.ReinfMeshTypeFoundSlabBotMat.value
        reinf_input['top_mat'] = self.build_ele.AddTopMat_BS.value
        reinf_input['top_mat_d_x'] = self.build_ele.DX_BS_TopMat.value
        reinf_input['top_mat_d_y'] = self.build_ele.DY_BS_TopMat.value
        reinf_input['top_mat_step_x'] = self.build_ele.StepX_BS_TopMat.value
        reinf_input['top_mat_step_y'] = self.build_ele.StepY_BS_TopMat.value

        reinf_input['bot_ang_mesh'] = self.build_ele.AddBotAngMesh.value
        reinf_input['bot_ang_mesh_mesh_type'] = self.build_ele.ReinfMeshTypeBotAngle.value
        reinf_input['bot_ang_mesh_wall_length'] = self.build_ele.WallLengthBotSlabAngMesh.value
        reinf_input['bot_ang_mesh_slab_length'] = self.build_ele.SlabLengthBotSlabAngMesh.value

        reinf_input['bar_config'] = self.build_ele.FoundationPartConfiguration.value
        reinf_input['L_bar_d'] = self.build_ele.LBarDiameterBottomSlabReinf.value
        reinf_input['horizontal_leg_length'] = self.build_ele.HorizontalLegBottomSlabReinf.value
        reinf_input['vertical_leg_length'] = self.build_ele.VerticalLegBottomSlabReinf.value
        reinf_input['overlap_length'] = self.build_ele.LapBottomSlabReinf.value

        reinf_input["reinf_layer"] = self.build_ele.FoundationReinfLayer.value
        reinf_input["reinf_layer_top_mat"] = self.build_ele.FoundationTopMatReinfLayer.value

        return reinf_input

    @timing_decorator
    def create(self):
        """
        Main creation method.

        """
        #self.parts = self.create_parts()

        if self.has_baffle:
            self.create_baffles()
        if self.with_reinf and self.has_baffle:
            if self.reinforcement_mode == 0:
                for baffle in self.baffle_list:
                    baffle.add_reinforcement(self.baffle_d, self.baffle_step,
                                             self.baffle_placement_cov, self.baffle_bar_cov)
                    self.reinf_ele_list.extend(baffle.reinf_ele_list)
            elif self.reinforcement_mode == 1:
                for baffle in self.baffle_list:
                    baffle.add_mesh_reinforcement(self.concrete_grade,
                                                  self.steel_grade, self.baffle_mesh_type, self.baffle_cover_dict, self.mesh_bending_dir, self.mesh_overlap, self)
                    self.reinf_ele_list.extend(baffle.reinf_ele_list)

        #created_parts = []
        #for part in self.parts:
        #    part.create()
        #    created_parts.append(part.model_ele_list)

        '''for hole in self.hole_data:
            recess = self.hole_recess[hole]
            # Partial
            if recess == None:
                continue
            # No recess
            elif recess == 0:
                if isinstance(hole, RoundHole):
                    hole.diameter = 0
                else:
                    hole.width = 0
            # Full
            else:
                hole.center_Z = 0
                hole.length = recess
        self.parts = self.create_parts()'''
        self.parts = self.create_parts()

        for i in range(len(self.parts)):
            self.parts[i].create()
            self.model_ele_list.extend(self.parts[i].model_ele_list)
            self.library_ele_list.extend(self.parts[i].library_ele_list)
            if self.with_reinf:
                if not self.with_mesh:
                    self.reinf_ele_list.extend(self.parts[i].reinf_ele_list)
                elif self.with_mesh:
                    self.reinf_ele_list.extend(self.parts[i].mesh_ele_list)
                    self.reinf_ele_list.extend(self.parts[i].reinf_ele_list)


        self.library_ele_list.extend(self.create_terminators())
        self.library_ele_list.extend(self.create_wall_fixtures())

        if self.with_views:
            self.create_views()

        # for placement in self.reinf_ele_list:
        #     placement.SetCommonProperties(self.rcom_prop)

        if self.create_as == 1:  # <-- Create as PythonPart
            self.create_pp()
        else:
            self.model_ele_list.extend(self.library_ele_list)
            self.model_ele_list.extend(self.reinf_ele_list)

        if self.views_list:
            self.model_ele_list.extend(self.views_list)

    def create_parts(self):
        """
        Generation of VaultParts
        :return: list - List of VaultPart derived objects
        """

        # Init attributes for class PrecastVaultPart
        PrecastVaultPart.vault = self
        PrecastVaultPart.with_mesh = self.with_mesh
        PrecastVaultPart.with_reinf = self.with_reinf
        PrecastVaultPart.doc = self.doc
        PrecastVaultPart.terminators_data = self.terminators_data
        PrecastVaultPart.lifters_data = self.lifters_data

        # Init attributes for class VaultPartReinforcement
        if self.with_reinf:
            VaultPartReinforcement.layer_reinf_input = self.wall_reinf_layer_input

        parts = []
        cur_pnt = AllplanGeo.Point3D()
        bottom_part = True
        top_part = False

        # get total riser count
        total_risers_cnt = sum([data[0] for data in self.riser_input])
        if total_risers_cnt == 1 and not self.split_bottom:
            self.split_top = True
        cur_riser = 0
        for riser_data in self.riser_input:
            for part_num in range(riser_data[0]):
                cur_riser += 1
                bj, tj = self.__joint_conditions(cur_riser, total_risers_cnt)

                if cur_riser == total_risers_cnt:
                    top_part = True
                # ---------- Standard risers ----------
                if not (bottom_part or top_part):
                    part = VaultPartReinforcement(cur_pnt, riser_data[1])
                    part.bottom_joint, part.top_joint = bj, tj
                    if self.with_reinf:
                        part.set_reinf_parameters(self.wall_reinf_input)
                        if self.with_mesh:
                            part.set_mesh_parameters(self.wall_mesh_input)
                    parts.append(part)

                # ---------- Foundation ----------
                if bottom_part:
                    if not self.split_bottom:
                        part = PrecastVaultFoundationPart(cur_pnt, riser_data[1])
                        part.bottom_joint, part.top_joint = bj, tj

                        if self.with_reinf:
                            part.set_reinf_parameters(self.wall_reinf_input)
                            part.set_slab_parameters(self.bot_slab_reinf_input)
                            part.l_bar_anc_len = self.build_ele.AncLen.value
                            if self.with_mesh:
                                part.set_mesh_parameters(self.wall_mesh_input)
                        parts.append(part)
                    else:
                        slab_part = PrecastVaultFoundationSlab(cur_pnt, 0)
                        if self.with_reinf:
                            slab_part.set_reinf_parameters(
                                self.bot_slab_reinf_input)
                        parts.append(slab_part)

                        if not (top_part and not self.split_top):
                            part = VaultPartReinforcement(cur_pnt, riser_data[1])

                            part.bottom_joint, part.top_joint = bj, tj
                            if self.with_reinf:
                                part.set_reinf_parameters(self.wall_reinf_input)
                                if self.with_mesh:
                                    part.set_mesh_parameters(self.wall_mesh_input)
                            parts.append(part)

                    bottom_part = False
                # ---------- Top slab ----------
                if top_part:
                    if self.isTopSlab == False:
                        part = VaultPartReinforcement(cur_pnt, riser_data[1])
                        part.bottom_joint, part.top_joint = bj, tj
                        if self.with_reinf:
                            part.set_reinf_parameters(self.wall_reinf_input)
                            if self.with_mesh:
                                part.set_mesh_parameters(self.wall_mesh_input)
                        parts.append(part)
                    elif self.split_top:
                        if self.isTopSlab:
                            top_slab = PrecastVaultTopSlab(cur_pnt + AllplanGeo.Vector3D(0, 0, riser_data[1]), self.top_slab_thickness)
                            if self.with_reinf:
                                top_slab.set_reinf_parameters(self.top_slab_reinf_input)
                            parts.append(top_slab)

                        if cur_riser != 1: # if not bottom part

                            part = VaultPartReinforcement(cur_pnt, riser_data[1])
                            part.bottom_joint, part.top_joint = bj, tj
                            if self.with_reinf:
                                part.set_reinf_parameters(self.wall_reinf_input)
                                if self.with_mesh:
                                    part.set_mesh_parameters(self.wall_mesh_input)
                            parts.append(part)
                    else:
                        part = PrecastVaultTopPart(cur_pnt, riser_data[1])
                        part.bottom_joint, part.top_joint = bj, tj

                        if self.with_reinf:
                            part.set_reinf_parameters(self.wall_reinf_input)
                            part.set_slab_parameters(self.top_slab_reinf_input)
                            part.l_bar_anc_len = self.build_ele.AncLen.value
                            if self.with_mesh:
                                part.set_mesh_parameters(self.wall_mesh_input)
                        parts.append(part)

                    top_part = False

                cur_pnt = cur_pnt + AllplanGeo.Vector3D(0, 0, riser_data[1])

        return parts

    def inner_face_opening_ranges(self, side, frame):
        """(umin, umax, zmin, zmax) of openings on the wall that reach the inner face."""
        ranges = []
        for hole in self.hole_data_dict.get(side, []):
            if getattr(hole, 'center_Z', 0) > 1e-6:
                continue
            p1, p2 = hole.get_coord_range()
            u1, u2 = wall_u(frame, p1.X, p1.Y), wall_u(frame, p2.X, p2.Y)
            ranges.append((min(u1, u2), max(u1, u2), min(p1.Z, p2.Z), max(p1.Z, p2.Z)))
        return ranges

    def wall_fixture(self, spec, frame, u, z, rot_x=0., rot_z=0.):
        x_axis, z_axis = wall_fixture_axes(frame[1], frame[2], rot_x, rot_z)
        placement = AllplanGeo.AxisPlacement3D(AllplanGeo.Point3D(*wall_point(frame, u, z)),
                                               AllplanGeo.Vector3D(*x_axis),
                                               AllplanGeo.Vector3D(*z_axis))
        return make_library_element(spec, placement.GetTransformationMatrix())

    def create_wall_fixtures(self):
        """Unistruts, wall pull irons and ladder rungs on the inner wall faces."""
        elements = []
        build_ele = self.build_ele
        ceiling = self.height - (self.dropkey_depth if self.isTopSlab else 0.)
        frames = inner_wall_frames(self.length, self.width)

        # ---------- Unistrut ----------
        if _pval(build_ele, 'bAddUnistrut', False):
            spec = _pval(build_ele, 'UnistrutFixturePath', '')
            count = int(_pval(build_ele, 'UnistrutQuantity', 0))
            spacing = _pval(build_ele, 'UnistrutSpacing', 0.)
            offset = _pval(build_ele, 'UnistrutOffset', 0.)
            if not spec:
                print("Vault: Unistrut enabled but no Unistrut fixture (.lfx) selected")
            else:
                for side, frame in frames.items():
                    openings = self.inner_face_opening_ranges(side, frame)
                    for u in centered_positions(count, spacing):
                        if abs(u) > frame[3] / 2. + 1e-6:
                            print(f"Vault: Unistrut at {u:.1f} is outside of the {side} wall - skipped")
                            continue
                        blockers = [(zmin, zmax) for umin, umax, zmin, zmax in openings
                                    if umin - offset <= u <= umax + offset]
                        for z0, z1 in unistrut_segments(0., ceiling, offset, blockers, self.part_joints()):
                            polyline = AllplanGeo.Polyline3D()
                            polyline += AllplanGeo.Point3D(*wall_point(frame, u, z0))
                            polyline += AllplanGeo.Point3D(*wall_point(frame, u, z1))
                            ele = make_library_element(spec, AllplanGeo.Matrix3D(), polyline)
                            if ele is not None:
                                elements.append(ele)

        # ---------- Pull irons on walls ----------
        if self.lifters_data.get('include_pull_steel') and \
                self.lifters_data.get('pull_iron_placement') == 'Wall' and self.lifters_data.get('pull_steel_spec'):
            z = _pval(build_ele, 'PullIronWallHeight', 0.)
            spacing = _pval(build_ele, 'PullIronWallSpacing', 0.)
            rot_x = _pval(build_ele, 'PullIronRotX', 0.)
            rot_z = _pval(build_ele, 'PullIronRotZ', 0.)
            if z > ceiling:
                print("Vault: pull iron height is above the inner height")
            for name, side in (('PullIronFront', 'front'), ('PullIronBack', 'back'),
                               ('PullIronLeft', 'left'), ('PullIronRight', 'right')):
                if not _pval(build_ele, name, False):
                    continue
                frame = frames[side]
                for u in centered_positions(2, spacing):
                    if abs(u) > frame[3] / 2. + 1e-6:
                        print(f"Vault: pull iron spacing exceeds the {side} wall length - skipped")
                        continue
                    ele = self.wall_fixture(self.lifters_data['pull_steel_spec'], frame, u, z, rot_x, rot_z)
                    if ele is not None:
                        elements.append(ele)

        # ---------- Ladder ----------
        if _pval(build_ele, 'bAddLadder', False):
            spec = _pval(build_ele, 'LadderFixturePath', '')
            frame = frames[WALL_NAMES.get(_pval(build_ele, 'LadderWall', 'Front wall'), 'front')]
            spacing = _pval(build_ele, 'LadderSpacing', 0.)
            z = _pval(build_ele, 'LadderFirstRung', 0.)
            u = _pval(build_ele, 'LadderOffset', 0.)
            rot_x = _pval(build_ele, 'LadderRotX', 0.)
            rot_z = _pval(build_ele, 'LadderRotZ', 0.)
            if not spec:
                print("Vault: ladder enabled but no rung fixture selected")
            elif spacing <= 0:
                print("Vault: ladder spacing must be greater than 0")
            elif abs(u) > frame[3] / 2.:
                print("Vault: ladder offset is outside of the wall")
            else:
                # Rungs continue while below the ceiling, so the top rung is less than one spacing below it
                if z >= ceiling - 1e-6:
                    print("Vault: first rung is too high - no ladder rungs created")
                while z < ceiling - 1e-6:
                    ele = self.wall_fixture(spec, frame, u, z, rot_x, rot_z)
                    if ele is not None:
                        elements.append(ele)
                    z += spacing

        elements.extend(self.create_dimension_point_fixtures())
        return elements

    def part_joints(self):
        """Inner z levels of the joints between the stacked wall parts (excluding bottom and top)."""
        joints, z = [], 0.
        for count, length in self.riser_input:
            for _ in range(count):
                z += length
                joints.append(z)
        return joints[:-1]

    def create_dimension_point_fixtures(self):
        """Dimension point fixtures at opening corners/circles (outside face) and vault corners."""
        build_ele = self.build_ele
        elements = []

        def place(spec, pnt, x_axis=None, z_axis=None):
            if x_axis is None:
                mat = AllplanGeo.Matrix3D()
                mat.Translate(AllplanGeo.Vector3D(pnt.X, pnt.Y, pnt.Z))
            else:
                mat = AllplanGeo.AxisPlacement3D(pnt, x_axis, z_axis).GetTransformationMatrix()
            ele = make_library_element(spec, mat)
            if ele is not None:
                elements.append(ele)

        rect_on = _pval(build_ele, 'DimPtRectCorners', False)
        rect_spec = _pval(build_ele, 'DimPtRectFixturePath', '')
        circle_mode = _pval(build_ele, 'DimPtCircle', 'None')
        circle_spec = _pval(build_ele, 'DimPtCircleFixturePath', '')
        if rect_on and not rect_spec:
            print("Vault: opening corner dimension points enabled but no fixture selected")
        if circle_mode != 'None' and not circle_spec:
            print("Vault: round opening dimension points enabled but no fixture selected")

        for hole in self.hole_data:
            if self.holes_sides[hole] == 'top' and not self.isTopSlab:
                continue
            hole_mat = AllplanGeo.Matrix3D(hole.matrix)
            x_axis = AllplanGeo.Transform(AllplanGeo.Vector3D(1, 0, 0), hole_mat)
            z_axis = AllplanGeo.Transform(AllplanGeo.Vector3D(0, 0, 1), hole_mat)
            zf = hole.con_cov
            if isinstance(hole, RectangularHoleFree) and rect_on and rect_spec:
                hw, hh = hole.width / 2., hole.height / 2.
                local = [(-hw, -hh), (hw, -hh), (hw, hh), (-hw, hh)]
                spec = rect_spec
            elif isinstance(hole, RoundHoleFree) and circle_mode != 'None' and circle_spec:
                r = hole.diameter / 2.
                local = [(0., 0.)] if circle_mode == 'Center' else [(-r, 0.), (r, 0.), (0., -r), (0., r)]
                spec = circle_spec
            else:
                continue
            for lx, ly in local:
                place(spec, AllplanGeo.Transform(AllplanGeo.Point3D(lx, ly, zf), hole_mat), x_axis, z_axis)

        corner_mode = _pval(build_ele, 'DimPtVaultCorners', 'None')
        if corner_mode != 'None':
            corner_spec = _pval(build_ele, 'DimPtCornerFixturePath', '')
            if not corner_spec:
                print("Vault: vault corner dimension points enabled but no fixture selected")
            else:
                joints = [0.] + self.part_joints() + [self.height]
                for x, y, z in vault_corner_points(
                        corner_mode, self.length, self.width, self.wall_thickness_long, self.wall_thickness_short,
                        self.ledge_length_long, self.ledge_length_short, self.bottom_slab_thickness,
                        self.top_slab_thickness, joints, bool(self.isTopSlab), bool(self.split_bottom),
                        bool(self.split_top)):
                    place(corner_spec, AllplanGeo.Point3D(x, y, z))
        return elements

    def create_terminators(self):
        terminators = []

        angles = {
            'front': (90., 0., 90.),
            'back': (90., 0., -90.),
            'left': (90., 0., 0.),
            'right': (90, 0., 180.),
            'top': (180., 0, 0),
            'bottom': (0, 0, 0)
        }

        #     TERMINATORS
        print('VAULT HOLE DATA')
        print(str(len(self.hole_data)))
        for i, hole in enumerate(self.hole_data):
            terminators.extend(self.add_lifters_to_openings(i, hole, angles))
        return terminators

    def get_opening_terminator(self, hole):
        """Enabled terminator data of the opening or None."""
        if getattr(hole, 'is_enclosure', False):
            return None
        terminator = None
        for terminator_obj in self.terminators_data:
            if terminator_obj['number'] == hole.number and terminator_obj['hole_type'] == hole.__class__.__name__:
                terminator = terminator_obj
        # if top slab is disabled there are no terminators on it
        top_slab_check = self.holes_sides[hole] == 'top' and self.isTopSlab == 0
        if terminator is None or top_slab_check or not terminator['enable'] or not terminator['spec']:
            return None
        return terminator

    def add_lifters_to_openings(self, i, hole, angles):
        """
        Opening fixture (terminator). The base orientation points the fixture Z into the vault on the
        inside face; on the outside face it is turned 180 deg about the opening's in-plane vertical axis.
        """
        terminator = self.get_opening_terminator(hole)
        if terminator is None:
            return []
        angle = angles[self.holes_sides[hole]]
        outside = terminator['face'] == 'Outside'
        hole_mat = AllplanGeo.Matrix3D(hole.matrix)
        pnt = AllplanGeo.Transform(AllplanGeo.Point3D(0, 0, hole.con_cov if outside else 0.), hole_mat)
        axis_v = AllplanGeo.Transform(AllplanGeo.Vector3D(0, 1, 0), hole_mat)
        axis_n = AllplanGeo.Transform(AllplanGeo.Vector3D(0, 0, 1), hole_mat)

        placement_mat = RotationAngles(angle[0], angle[1], angle[2]).get_rotation_matrix()
        placement_mat.Rotation(AllplanGeo.Line3D(AllplanGeo.Point3D(0, 0, 0), AllplanGeo.Point3D(0, 0, 1)), AllplanGeo.Angle(math.pi/2.))
        placement_mat.Translate(AllplanGeo.Vector3D(AllplanGeo.Point3D(), pnt))
        rot_h = terminator['rot_h'] + (180. if outside else 0.)
        if abs(rot_h) > 1e-9:
            placement_mat.Rotation(AllplanGeo.Line3D(pnt, pnt + axis_v), AllplanGeo.Angle(math.radians(rot_h)))
        if abs(terminator['rot_n']) > 1e-9:
            placement_mat.Rotation(AllplanGeo.Line3D(pnt, pnt + axis_n),
                                   AllplanGeo.Angle(math.radians(terminator['rot_n'])))

        library_el = make_library_element(terminator['spec'], placement_mat)
        return [library_el] if library_el else []

    def opening_centers_points(self, x1, y1, z1, x2, y2, z2):
            center_x = x1 - (x1 - x2) / 2
            center_y = y1 - (y1 - y2) / 2
            center_z = z1 - (z1 - z2) / 2
            return AllplanGeo.Point3D(center_x, center_y, center_z)

    def create_baffles(self):
        # ------------ Prepare axis and move to start position ------------
        axis = AllplanGeo.Polyline3D()
        axis += AllplanGeo.Point3D(0, -0.5 * self.width, 0)
        axis += AllplanGeo.Point3D(0, 0.5 * self.width, 0)
        axis = AllplanGeo.Move(axis, AllplanGeo.Vector3D(-0.5 * self.length, 0, 0))

        # ------------ Fill Baffle list ------------
        axis_x = 0
        for dist in self.baffle_dist_list:
            axis_x += dist
            wall_axis = AllplanGeo.Move(axis, AllplanGeo.Vector3D(axis_x, 0, 0))

            baffle = Baffle(wall_axis, self.baffle_thickness, self.baffle_height, self.reinforcement_mode, axis_x, self.build_ele.BaffleReinfLayer.value)
            if self.with_reinf:
                baffle.set_pos_enumerator(self.pm)
            baffle.set_baffle_slot(self.baffle_slot_width,
                                   self.baffle_slot_depth_floor,
                                   self.baffle_slot_depth_walls,
                                   self.get_baffle_slot_height(),
                                   self.baffle_wall_to_slot_ext)

            self.baffle_list.append(baffle)
            axis_x += self.baffle_thickness

        for baffle in self.baffle_list:
            _, polyhedron = AllplanGeo.CreatePolyhedron(baffle.get_geo(), AllplanGeo.ApproximationSettings(
                AllplanGeo.eApproximationSettingsType.ASET_BREP_TESSELATION, 0.5))
            self.model_ele_list.append(AllplanBasisElements.ModelElement3D(self.com_prop, polyhedron))

    def create_pp(self):
        """
        PythonPart creation method

        """
        views = [View2D3D(self.model_ele_list)]

        pythonpart = PythonPart(str(self.__class__.__name__),
                                parameter_list=self.build_ele.get_params_list(),
                                hash_value=self.build_ele.get_hash(),
                                python_file=self.build_ele.pyp_file_name,
                                reinforcement=self.reinf_ele_list,
                                library_elements=self.library_ele_list,
                                views=views)

        self.model_ele_list = pythonpart.create()

    def create_views(self):
        # ---------- Common data ----------
        hor_offs = {'top': self.total_length,
                    'front': self.total_length,
                    'right': self.total_width,
                    'back': self.total_length,
                    'left': self.total_width}
        view_x = -0.5 * self.total_length

        # ---------- Init View Builder ----------
        asso_builder = ViewBuilder(self)
        excl_layers = AllplanUtil.VecUShortList()
        excl_layers.append(self.rcom_prop.Layer)
        # <- exclude reinforcement layer
        asso_builder.exclude_layers(excl_layers)
        asso_builder.view_label_font_height = self.view_label_font_size
        asso_builder.view_label_font_height_width_rel = self.view_label_font_height_width_rel

        # ---------- Get Views ----------
        placement_point = AllplanGeo.Point2D(
            view_x, -self.width) + self.view_init_vec
        for proj_name in hor_offs.keys():
            if proj_name == 'top':
                asso_builder.view_label_placement_point = (AllplanGeo.Point2D(view_x, -self.width) +
                                                           self.view_init_vec +
                                                           AllplanGeo.Vector2D(self.total_length * 0.5,
                                                                               -2 * self.view_dim_line_offs - self.bottom_slab_thickness))

            view_ele = asso_builder.get_view_element(
                proj_name, placement_point, view_name='default')

            self.views_list.append(view_ele)
            asso_builder.view_label_placement_point = None
            placement_point = placement_point + self.view_offs_vec + \
                AllplanGeo.Vector2D(hor_offs[proj_name], 0)

        # ---------- Init Section Builder ----------
        sect_builder = SectionBuilder(self)
        sect_builder.view_label_font_height = self.view_label_font_size
        sect_builder.view_label_font_height_width_rel = self.view_label_font_height_width_rel

        if not self.with_reinf:
            return

        # ---------- Get sections ----------
        placement_point = AllplanGeo.Point2D(view_x, -self.width) + self.view_init_vec + AllplanGeo.Vector2D(0, -self.total_height - 4000)
        for proj_name, v_name in zip(['front', 'right'], ['1-1', '2-2']):
            if proj_name == 'right':
                sect_builder.view_label_placement_point = (placement_point +
                                                           AllplanGeo.Vector2D(-0.5 * self.total_width,
                                                                               -2 * self.view_dim_line_offs - self.bottom_slab_thickness))
            sect_ele = sect_builder.get_section_element(proj_name, placement_point, view_name=v_name)

            sect_builder.clear_dims()

            sect_builder.set_dims(self.get_reinf_sections_dims(proj_name))

            # rlabels = self.get_reinf_labels(proj_name, placement_point)
            # if rlabels:
            #     sect_builder.set_reinf_labels(rlabels)

            self.views_list.append(sect_ele)
            sect_builder.view_label_placement_point = None
            placement_point = placement_point + self.view_offs_vec + AllplanGeo.Vector2D(
                hor_offs[proj_name] + self.total_width, 0)

    def create_reinf_meshes(self, x1, y11, y12, skew_in_degrees, xAdjustment, LAdjustment):
        """
        create reinforcements(either bars or meshes)

        Args:
            x1: x value to wall end point
            y11: y value to top slab end point
            y12: y value to the bottom slab end point
            skew_in_degrees: skew in degrees
            xAdjustment: x adjustments in case of the skew
            LAdjustment: L adjustments in case of the skew

        Returns:
            list of reinforcement meshes
        """
        reinforcement = []

    def get_reinf_sections_dims(self, proj_str):
        proj_dim_data = DimLineData()
        for num, part in enumerate(self.parts):
            part_dim_data = part.get_reinf_sections_dims(proj_str)
            if part_dim_data:
                for points, offs, dirs in part_dim_data:
                    proj_dim_data.push_back(points, offs, dirs)

        return proj_dim_data

    def get_reinf_labels(self, proj_str, placement_pnt):

        foundation = self.parts[0]
        labels = foundation.get_reinf_labels(proj_str, placement_pnt)

        for i in range(1, len(self.parts) - 1):
            riser = self.parts[i]
            riser_labels = riser.get_reinf_labels(proj_str, placement_pnt)
            labels.extend(riser_labels)

        top_slab = self.parts[-1]
        top_labels = top_slab.get_reinf_labels(proj_str, placement_pnt)
        labels.extend(top_labels)

        return labels

    def parse_height(self, is_imperial=AllplanSettings.ImperialUnitService.IsImperialUnit()):
        """
        Get height data from regular expression for height
        :return: tuple of tuples: ((count, len), [(count2, len2), ...] (count, len))
        """

        parts_len = parse_length_string(self.height_split, is_imperial)
        # Next if needed to prevent height change during joints creation
        if len(parts_len) > 1:
            first_part = list(parts_len[0])
            last_part = list(parts_len[-1])
            first_part[1] += self.joint_depth
            last_part[1] -= self.joint_depth
            parts_len[0] = tuple(first_part)
            parts_len[-1] = tuple(last_part)

        required = self.elevation_height()
        if required is not None:
            parts_len = self.fit_parts_to_height(parts_len, required)

        self.height = sum(data[0] * data[1] for data in parts_len)
        modify_element_property(self.build_ele, 'Height', self.height)
        return parts_len

    def lowest_pipe_invert(self):
        """Lowest pipe invert of round wall openings (array rows included); None if there is none."""
        build_ele = self.build_ele
        inverts = []
        for i in range(1, int(_pval(build_ele, 'RoundHolesCnt', 0)) + 1):
            member = _pval(build_ele, f'RoundHoleMember{i}') or ''
            side = member.split()[0].lower() if member else ''
            pipe_d = _pval(build_ele, f'RoundHolePipeD{i}', 0) or 0
            if side not in ('front', 'back', 'left', 'right') or pipe_d <= 0:
                continue
            invert = _pval(build_ele, f'RoundHoleInvert{i}', 0)
            if _pval(build_ele, f'RoundHoleArray{i}', False):
                rows = max(1, int(_pval(build_ele, f'RoundHoleArrayCntY{i}', 1)))
                invert += min(0., (rows - 1) * _pval(build_ele, f'RoundHoleArraySpcY{i}', 0))
            inverts.append(invert)
        return min(inverts) if inverts else None

    def elevation_height(self):
        """
        Inner height required by the elevation inputs (top of bottom slab to underside of top slab,
        or to top of wall without top slab). Sets self.bottom_elevation. None in simple height mode.
        """
        build_ele = self.build_ele
        self.bottom_elevation = None
        if _pval(build_ele, 'HeightInputMode', 'Simple height split') != 'Elevations':
            return None

        if _pval(build_ele, 'BottomElevMode', 'Bottom elevation') == 'Bottom elevation':
            bottom = _pval(build_ele, 'BottomElevation', 0.)
        else:
            invert = self.lowest_pipe_invert()
            if invert is None:
                print("Vault: no pipe inverts on wall openings - using simple height split")
                return None
            bottom = invert - _pval(build_ele, 'DistBelowInvert', 152.4)
            if _pval(build_ele, 'ComputedBottomElevation') is not None:
                build_ele.ComputedBottomElevation.value = bottom

        self.bottom_elevation = bottom
        top_slab = build_ele.ThicknessTop.value if build_ele.AddTopSlab.value else 0.
        required = _pval(build_ele, 'TopElevation', 0.) - top_slab - bottom
        if required <= 0:
            print(f"Vault: top elevation is not above the bottom elevation (height {required:.1f}) "
                  "- using simple height split")
            return None
        return required

    @staticmethod
    def fit_parts_to_height(parts_len, required):
        """Top (last) riser absorbs the difference between the height split and the required height."""
        parts = [tuple(p) for p in parts_len]
        count, length = parts[-1]
        if count > 1:
            parts[-1] = (count - 1, length)
            parts.append((1, length))
        residual = required - sum(n * l for n, l in parts)
        parts[-1] = (1, parts[-1][1] + residual)
        if parts[-1][1] <= 0:
            print(f"Vault: height split exceeds the elevation height {required:.1f} - using one riser")
            return [(1, required)]
        return parts

    def __get_joint_type(self, type_str):
        """
        Helper method to get enum value of joint type by string value
        """
        type_dict = {'Interior': ePartConnectionType.INT,
                     'Exterior': ePartConnectionType.EXT,
                     'Symmetric': ePartConnectionType.SYM}
        return type_dict[type_str]

    def __joint_conditions(self, current, total):
        """
        Joint condition selector
        :param current:     int - current analyzing part
        :param total:       int - total part count
        :return:            tuple(bool, bool) - tuple of conditions (bottom, top)
        """
        bot = True
        top = True
        # bottom
        if current == 1:
            bot = False

        # top
        if current == total:
            top = False

        return bot, top

    def __factory_coord_sys_show(self):
        hole_factory = HoleFactory(
            self.build_ele, self.length, self.width, self.height - self.dropkey_depth, 'top')
        # - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
        for string in 'Top slab|Bottom slab|Front wall|Back wall|Left wall|Right wall'.split('|'):
            hole_factory.matrix_config(config_str=string.split()[0].lower())
            mock_elements = hole_factory.mock_geo()
            self.model_ele_list.extend(mock_elements)
        # - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -

    def trace(self, name):
        """
        Print given value
        :param name:    string - variable to trace
        :return:
        """
        # print(f'{name}: {eval(name)}')

    def GetXYZSize(self):
        return self.total_length, self.total_width, self.total_height

    def GetProjectionDims(self, proj_name):

        dim_data = DimLineData()

        # ============================================================================================================
        if proj_name == 'top':
            # ---------- X Direction ----------
            self._fill_dim_data_plan_x(dim_data)

            # ---------- Y Direction ----------
            self._fill_dim_data_plan_y(dim_data)

        # ============================================================================================================
        elif proj_name == 'front':
            # ---------- X Direction ----------
            self._fill_dim_data_x(dim_data)

            # ---------- Z Direction ----------
            self._fill_dim_data_z(dim_data, proj_name)

        # ============================================================================================================
        elif proj_name == 'right':
            # ---------- Y Direction ----------
            self._fill_dim_data_y(dim_data)

            # ---------- Z Direction ----------
            self._fill_dim_data_z(dim_data, proj_name)

        # ============================================================================================================
        elif proj_name == 'back':
            # ---------- X Direction ----------
            self._fill_dim_data_x(dim_data)

            # ---------- Z Direction ----------
            self._fill_dim_data_z(dim_data, proj_name)

        # ============================================================================================================
        elif proj_name == 'left':
            # ---------- Y Direction ----------
            self._fill_dim_data_y(dim_data)

            # ---------- Z Direction ----------
            self._fill_dim_data_z(dim_data, proj_name)

        # ============================================================================================================
        if self.hole_data_dict[proj_name]:
            dim_data = DimLineData.copy(dim_data)
            self._fill_holes(dim_data, proj_name)

        return dim_data

    def GetProjectionMatrix(self, proj_name):
        """
        Returns view matrix for given projection name
        :param proj_name:
        :return:
        """
        pass

    def get_baffle_slot_height(self):
        if not self._baffle_slot_height:
            if self.baffle_slot_height_type:
                self._baffle_slot_height = self.height
            else:
                self._baffle_slot_height = min(filter(lambda height: height >= self.baffle_height,
                                                      [part.center.Z + part.height for part in self.parts]))

        return self._baffle_slot_height

    def __make_round_holes_copies(self, build_ele):
        round_hole_data = dict()
        copy_from_index = 1
        for i in range(self.round_holes_count, 0, -1):
            flag = getattr(build_ele, 'RoundHoleCopyFromMe' + str(i)).value
            if flag:
                round_hole_data["side"] = getattr(build_ele, 'RoundHoleMember' + str(i)).value
                round_hole_data["d"] = getattr(build_ele, 'RoundHoleDiameter' + str(i)).value
                round_hole_data["x"] = getattr(build_ele, 'RoundHoleX' + str(i)).value
                round_hole_data["y"] = getattr(build_ele, 'RoundHoleY' + str(i)).value
                round_hole_data["depth"] = getattr(build_ele, 'RoundHoleDepth' + str(i)).value
                round_hole_data["recess_type"] = getattr(build_ele, 'RoundAddRecessRbGroup' + str(i)).value
                round_hole_data["concrete_cover_side"] = getattr(build_ele, 'RoundAddConcreteRbGroup' + str(i)).value
                round_hole_data["extra"] = {name: _pval(build_ele, name + str(i)) for name in _hole_extra_params('Round')}
                copy_from_index = i
                break

        for i in range(copy_from_index, self.round_holes_count + 1):
            getattr(build_ele, 'RoundHoleMember' + str(i)).value = round_hole_data["side"]
            getattr(build_ele, 'RoundHoleDiameter' + str(i)).value = round_hole_data["d"]
            getattr(build_ele, 'RoundHoleX' + str(i)).value = round_hole_data["x"]
            getattr(build_ele, 'RoundHoleY' + str(i)).value = round_hole_data["y"]
            getattr(build_ele, 'RoundHoleDepth' + str(i)).value = round_hole_data["depth"]
            getattr(build_ele, 'RoundAddRecessRbGroup' + str(i)).value = round_hole_data["recess_type"]
            getattr(build_ele, 'RoundAddConcreteRbGroup' + str(i)).value = round_hole_data["concrete_cover_side"]
            for name, value in round_hole_data.get("extra", {}).items():
                if value is not None and _pval(build_ele, name + str(i)) is not None:
                    getattr(build_ele, name + str(i)).value = value
            getattr(build_ele, 'RoundHoleCopyFromMe' + str(i)).value = True

    def __make_rect_holes_copies(self, build_ele):
        rect_hole_data = dict()
        copy_from_index = 1
        for i in range(self.rect_holes_count, 0, -1):
            flag = getattr(build_ele, 'RectHoleCopyFromMe' + str(i)).value
            if flag:
                rect_hole_data["side"] = getattr(build_ele, 'RectHoleMember' + str(i)).value
                rect_hole_data["width"] = getattr(build_ele, 'RectHoleWidth' + str(i)).value
                rect_hole_data["height"] = getattr(build_ele, 'RectHoleHeight' + str(i)).value
                rect_hole_data["x"] = getattr(build_ele, 'RectHoleX' + str(i)).value
                rect_hole_data["y"] = getattr(build_ele, 'RectHoleY' + str(i)).value
                rect_hole_data["depth"] = getattr(build_ele, 'RectHoleDepth' + str(i)).value
                rect_hole_data["recess_type"] = getattr(build_ele, 'RectAddRecessRbGroup' + str(i)).value
                rect_hole_data["concrete_cover_side"] = getattr(build_ele, 'RectAddConcreteRbGroup' + str(i)).value
                rect_hole_data["extra"] = {name: _pval(build_ele, name + str(i)) for name in _hole_extra_params('Rect')}
                copy_from_index = i
                break
        for i in range(copy_from_index, self.rect_holes_count + 1):
            getattr(build_ele, 'RectHoleMember' + str(i)).value = rect_hole_data["side"]
            getattr(build_ele, 'RectHoleWidth' + str(i)).value = rect_hole_data["width"]
            getattr(build_ele, 'RectHoleHeight' + str(i)).value = rect_hole_data["height"]
            getattr(build_ele, 'RectHoleX' + str(i)).value = rect_hole_data["x"]
            getattr(build_ele, 'RectHoleY' + str(i)).value = rect_hole_data["y"]
            getattr(build_ele, 'RectHoleDepth' + str(i)).value = rect_hole_data["depth"]
            getattr(build_ele, 'RectAddRecessRbGroup' + str(i)).value = rect_hole_data["recess_type"]
            getattr(build_ele, 'RectAddConcreteRbGroup' + str(i)).value = rect_hole_data["concrete_cover_side"]
            for name, value in rect_hole_data.get("extra", {}).items():
                if value is not None and _pval(build_ele, name + str(i)) is not None:
                    getattr(build_ele, name + str(i)).value = value
            getattr(build_ele, 'RectHoleCopyFromMe' + str(i)).value = True

    def _get_parts_z_dim_points(self):
        if not self.dim_points_z:
            self.dim_points_z.append(AllplanGeo.Point3D(
                0, 0, -self.bottom_slab_thickness))
            self.dim_points_z.append(AllplanGeo.Point3D(0, 0, 0))

            part_z = 0
            for part in self.parts:
                part_z += part.height
                if part.top_joint and (self.joint_type == ePartConnectionType.EXT or
                                       self.joint_type == ePartConnectionType.SYM):
                    self.dim_points_z.append(AllplanGeo.Point3D(
                        0, 0, part_z - self.joint_depth))
                else:
                    self.dim_points_z.append(AllplanGeo.Point3D(0, 0, part_z))

        if self.has_baffle:
            self.dim_points_z.append(
                AllplanGeo.Point3D(0, 0, self.baffle_height))

        return self.dim_points_z

    def _get_parts_x_dim_points(self):
        if not self.dim_points_x:
            self.dim_points_x.append(
                AllplanGeo.Point3D(-self.total_length * 0.5, 0, 0))
            self.dim_points_x.append(
                AllplanGeo.Point3D(-self.length * 0.5, 0, 0))
            self.dim_points_x.append(
                AllplanGeo.Point3D(self.length * 0.5, 0, 0))
            self.dim_points_x.append(
                AllplanGeo.Point3D(self.total_length * 0.5, 0, 0))

            if self.ledge_length_short > 0:
                self.dim_points_x.append(
                    AllplanGeo.Point3D(-self.total_length * 0.5 + self.ledge_length_short, 0, 0))
                self.dim_points_x.append(AllplanGeo.Point3D(
                    self.total_length * 0.5 - self.ledge_length_short, 0, 0))

            if self.has_baffle:
                cur_x = -self.length * 0.5
                for dist in self.baffle_dist_list:
                    cur_x += dist
                    self.dim_points_x.append(AllplanGeo.Point3D(cur_x, 0, 0))
                    cur_x += self.baffle_thickness
                    self.dim_points_x.append(AllplanGeo.Point3D(cur_x, 0, 0))

        return self.dim_points_x

    def _get_parts_y_dim_points(self):
        if not self.dim_points_y:
            self.dim_points_y.append(
                AllplanGeo.Point3D(0, -self.total_width * 0.5, 0))
            self.dim_points_y.append(
                AllplanGeo.Point3D(0, -self.width * 0.5, 0))
            self.dim_points_y.append(
                AllplanGeo.Point3D(0, self.width * 0.5, 0))
            self.dim_points_y.append(
                AllplanGeo.Point3D(0, self.total_width * 0.5, 0))

            if self.ledge_length_long > 0:
                self.dim_points_y.append(AllplanGeo.Point3D(
                    0, -self.total_width * 0.5 + self.ledge_length_long, 0))
                self.dim_points_y.append(AllplanGeo.Point3D(
                    0, self.total_width * 0.5 - self.ledge_length_long, 0))
        return self.dim_points_y

    def _get_total_height_dim_points(self):
        if not self.total_height_points:
            self.total_height_points.append(
                AllplanGeo.Point3D(0, 0, -self.bottom_slab_thickness))
            self.total_height_points.append(AllplanGeo.Point3D(
                0, 0, -self.bottom_slab_thickness + self.total_height))
        return self.total_height_points

    def _get_total_length_dim_points(self):
        if not self.total_length_points:
            self.total_length_points.append(
                AllplanGeo.Point3D(-self.total_length * 0.5, 0, 0))
            self.total_length_points.append(
                AllplanGeo.Point3D(self.total_length * 0.5, 0, 0))
        return self.total_length_points

    def _get_total_width_dim_points(self):
        if not self.total_width_points:
            self.total_width_points.append(
                AllplanGeo.Point3D(0, -self.total_width * 0.5, 0))
            self.total_width_points.append(
                AllplanGeo.Point3D(0, self.total_width * 0.5, 0))
        return self.total_width_points

    def _fill_dim_data_x(self, out_dim_data):
        dir_vec = AllplanGeo.Vector2D(1000, 0)
        offs_vec1 = AllplanGeo.Vector2D(
            0, -self.view_dim_line_offs - self.bottom_slab_thickness)
        out_dim_data.push_back(
            self._get_parts_x_dim_points(), offs_vec1, dir_vec)

        # Total Length Chain
        offs_vec2 = AllplanGeo.Vector2D(0, -2 * self.view_dim_line_offs - self.bottom_slab_thickness)
        out_dim_data.push_back(self._get_total_length_dim_points(), offs_vec2, dir_vec)

    def _fill_dim_data_y(self, out_dim_data):
        dir_vec = AllplanGeo.Vector2D(1000, 0)
        offs_vec1 = AllplanGeo.Vector2D(
            0, -self.view_dim_line_offs - self.bottom_slab_thickness)
        out_dim_data.push_back(
            self._get_parts_y_dim_points(), offs_vec1, dir_vec)

        # Total Width Chain
        offs_vec2 = AllplanGeo.Vector2D(0, -2 * self.view_dim_line_offs - self.bottom_slab_thickness)
        out_dim_data.push_back(self._get_total_width_dim_points(), offs_vec2, dir_vec)

    def _fill_dim_data_z(self, out_dim_data, proj_name):
        dir_vec = AllplanGeo.Vector2D(0, 1000)
        if proj_name in ['front', 'back']:
            base_offs = 0.5 * self.total_length
        else:
            base_offs = 0.5 * self.total_width

        offs_vec1 = AllplanGeo.Vector2D(
            -self.view_dim_line_offs - base_offs, 0)
        out_dim_data.push_back(
            self._get_parts_z_dim_points(), offs_vec1, dir_vec)

        # Total Height Chain
        offs_vec2 = AllplanGeo.Vector2D(-2 * self.view_dim_line_offs - base_offs, 0)
        out_dim_data.push_back(self._get_total_height_dim_points(), offs_vec2, dir_vec)

    def _fill_dim_data_plan_x(self, out_dim_data):
        dir_vec = AllplanGeo.Vector2D(1000, 0)
        offs_vec1 = AllplanGeo.Vector2D(0, -self.view_dim_line_offs - 0.5 * self.total_width)
        out_dim_data.push_back(self._get_parts_x_dim_points(), offs_vec1, dir_vec)

        # Total Length Chain
        offs_vec2 = AllplanGeo.Vector2D(0, -2 * self.view_dim_line_offs - 0.5 * self.total_width)
        out_dim_data.push_back(self._get_total_length_dim_points(), offs_vec2, dir_vec)

    def _fill_dim_data_plan_y(self, out_dim_data):
        dir_vec = AllplanGeo.Vector2D(0, 1000)
        offs_vec1 = AllplanGeo.Vector2D(-self.view_dim_line_offs - 0.5 * self.total_length, 0)
        out_dim_data.push_back(self._get_parts_y_dim_points(), offs_vec1, dir_vec)

        # Total Width Chain
        offs_vec2 = AllplanGeo.Vector2D(-2 * self.view_dim_line_offs - 0.5 * self.total_length, 0)
        out_dim_data.push_back(self._get_total_width_dim_points(), offs_vec2, dir_vec)

    def _fill_holes(self, out_dim_data, proj_name):
        """
        Insert dimension nodes from holes to dimensions chain
        :param out_dim_data:
        :return:
        """
        for hole in self.hole_data_dict[proj_name]:
            hole_dim_data = hole.GetProjectionDims(proj_name)
            # print(hole_dim_data)

            if not hole_dim_data.is_empty():
                out_dim_data.insert_points(hole_dim_data.dim_points_list[0], 0)
                out_dim_data.insert_points(hole_dim_data.dim_points_list[1], 2)

    def GetProjectionElevations(self, proj_name):
        return []

    def GetInstanceDocument(self):
        return self.doc

    def GetClippingPath(self, proj_name):
        path = AllplanGeo.Polyline2D()
        if proj_name == 'front':
            path += AllplanGeo.Point2D(-0.5 * self.total_length, -0.5 * self.width)
            path += AllplanGeo.Point2D(0.5 * self.total_length, -0.5 * self.width)
            path += AllplanGeo.Point2D(0.5 * self.total_length, 0.5 * self.width)
            path += AllplanGeo.Point2D(-0.5 * self.total_length, 0.5 * self.width)

        elif proj_name == 'right':
            path += AllplanGeo.Point2D(-0.5 * self.length, -0.5 * self.total_width)
            path += AllplanGeo.Point2D(0.5 * self.length, -0.5 * self.total_width)
            path += AllplanGeo.Point2D(0.5 * self.length, 0.5 * self.total_width)
            path += AllplanGeo.Point2D(-0.5 * self.length, 0.5 * self.total_width)

        if path.Count() > 0:
            path += path.StartPoint

        return path

    def GetDirectionVector(self, proj_name):
        pass

    def GetSectionBody(self, proj_name):
        cuboid = None
        proj_z = self.total_height - self.bottom_slab_thickness
        if proj_name == 'front':
            cuboid = AllplanGeo.Polyhedron3D.CreateCuboid(
                AllplanGeo.Point3D(-0.5 * self.total_length, -0.5 * self.width, -self.bottom_slab_thickness),
                AllplanGeo.Point3D(0.5 * self.total_length, 0.5 * self.width, proj_z))
        elif proj_name == 'right':
            cuboid = AllplanGeo.Polyhedron3D.CreateCuboid(
                AllplanGeo.Point3D(-0.5 * self.length, -0.5 * self.total_width, -self.bottom_slab_thickness),
                AllplanGeo.Point3D(0.5 * self.length, 0.5 * self.total_width, proj_z))

        return cuboid


class HoleFactory:
    # mat transformation:    x     y    z  angleX, angleY, angleZ

    def __init__(self, build_ele, length, width, height, mat_config_str):
        self.build_ele = build_ele
        self.length = length
        self.width = width
        self.height = height
        self.config_str = mat_config_str
        self.matrix_provider = BoxMatrixProvider(
            self.length, self.width, self.height)
        self.matrix = self.matrix_provider.get_matrix(mat_config_str)
        # Fields for GUI notifications
        self.gui_parameters_dict = {'x': None, 'y': None}
        # Lower-left local position of the last created hole after clamping
        self.last_xy = (0., 0.)

    def max_xy(self):
        return self.__max_x(), self.__max_y()

    def fits(self, size_x, size_y, x, y, tol=1e-6):
        """True if a size_x * size_y opening at lower-left (x, y) lies inside the current member face."""
        max_x, max_y = self.max_xy()
        return -tol <= x <= max_x - size_x + tol and -tol <= y <= max_y - size_y + tol

    def matrix_config(self, config_str):
        self.config_str = config_str
        self.matrix = self.matrix_provider.get_matrix(config_str)

    def round_hole(self, d, input_x, input_y, number, length, center_Z):

        round_hole = RoundHoleFree(
            d, number, length, center_Z, 0, 0, 0, AllplanGeo.Matrix3D(self.matrix))
        x, y = self.check_XY_round(input_x, input_y, d, number)
        self.last_xy = (x, y)

        # create translation vector
        vec = AllplanGeo.Vector3D(x + d / 2, y + d / 2, 0)
        # transform vector to local matrix
        vec = AllplanGeo.Transform(vec, AllplanGeo.Matrix3D(self.matrix))
        # translate local matrix by local vector
        round_hole.matrix.Translate(vec)
        return round_hole

    def rect_hole(self, width, height, input_x, input_y, number, length, center_Z):

        rect_hole = RectangularHoleFree(
            width, height, 0, number, length, center_Z, 0, 0, AllplanGeo.Matrix3D(self.matrix))
        x, y = self.check_XY_rect(input_x, input_y, width, height, number)
        self.last_xy = (x, y)

        vec = AllplanGeo.Vector3D(x + width / 2, y + height / 2, 0)
        vec = AllplanGeo.Transform(vec, AllplanGeo.Matrix3D(self.matrix))
        rect_hole.matrix.Translate(vec)
        return rect_hole

    def mock_geo(self):
        axis_sys = AxisSystem(self.matrix)
        return axis_sys.model_ele_list

    def __max_x(self):
        # print(f'__max_x input: {self.config_str}')
        if self.config_str in ['front', 'back', 'top', 'bottom']:
            return self.length
        elif self.config_str in ['right', 'left']:
            return self.width

    def __max_y(self):
        if self.config_str in ['front', 'back', 'left', 'right']:
            return self.height
        elif self.config_str in ['bottom', 'top']:
            return self.width

    def check_XY_round(self, input_x, input_y, d, number):
        x = input_x
        y = input_y

        x_notify = False
        y_notify = False

        # Valid input
        if (0 <= input_x <= self.__max_x() - d) and (0 <= input_y <= self.__max_y() - d):
            return x, y

        # invalid input correction
        if input_x > self.__max_x() - d:
            x = self.__max_x() - d
            x_notify = True

        if input_y > self.__max_y() - d:
            y = self.__max_y() - d
            y_notify = True

        if x < 0:
            x = 0
            x_notify = True
        if y < 0:
            y = 0
            y_notify = True

        # GUI Notification
        print(self.gui_parameters_dict['x'])
        if x_notify and (self.gui_parameters_dict['x'] is not None) and self.build_ele:
            modify_element_property(
                self.build_ele, self.gui_parameters_dict['x'], x, ("X", "Round", number))
        print(self.gui_parameters_dict['y'])
        if y_notify and (self.gui_parameters_dict['y'] is not None) and self.build_ele:
            modify_element_property(
                self.build_ele, self.gui_parameters_dict['y'], y, ("Y", "Round", number))

        return x, y

    def check_XY_rect(self, input_x, input_y, width, height, number):
        x = input_x
        y = input_y

        x_notify = False
        y_notify = False

        # Valid input
        if (0 <= input_x <= self.__max_x() - width) and (0 <= input_y <= self.__max_y() - height):
            return x, y

        # invalid input correction
        if input_x > self.__max_x() - width:
            x = self.__max_x() - width
            x_notify = True

        if input_y > self.__max_y() - height:
            y = self.__max_y() - height
            y_notify = True

        if x < 0:
            x = 0
            x_notify = True
        if y < 0:
            y = 0
            y_notify = True

        # GUI Notification
        if x_notify and (self.gui_parameters_dict['x'] is not None) and self.build_ele:
            modify_element_property(
                self.build_ele, self.gui_parameters_dict['x'], x, ("X", "Rect", number))

        if y_notify and (self.gui_parameters_dict['y'] is not None) and self.build_ele:
            modify_element_property(
                self.build_ele, self.gui_parameters_dict['y'], y, ("Y", "Rect", number))

        return x, y

    def reset(self):
        self.gui_parameters_dict = {'x': None, 'y': None}
        self.matrix = AllplanGeo.Matrix3D()
