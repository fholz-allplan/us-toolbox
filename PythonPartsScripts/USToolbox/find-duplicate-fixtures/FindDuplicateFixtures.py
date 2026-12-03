"""Find duplicate fixtures in a window selection and mark them with red squares.

Fixtures (point, line and area) are duplicates when they are at the same spot by any of the
checked "Compare by" options:
    * Insertion point: the x_/y_/z_coordinate attributes (163/164/165) are within the
      tolerance distance
    * Extents center: the plan (XY) centers of their extents are within the tolerance distance
    * Overlapping extents: their plan extents overlap by more than the tolerance

The comparison ignores fixture type, name and geometry unless "Same-named fixtures only" is
checked; the name is read from the selectable "Name attribute" (default 507),
which also receives "Duplicate fixtures" on the marker squares. After each selection the result is reported, red
squares are created around every duplicate group (on confirmation) and the selection restarts.
ESC ends the tool.
"""
from __future__ import annotations

import itertools
import math
from typing import Any

import NemAll_Python_AllplanSettings as AllplanSettings
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_IFW_ElementAdapter as AllplanEleAdapter
import NemAll_Python_Utility as AllplanUtil

from BaseScriptObject import BaseScriptObject, BaseScriptObjectData
from BuildingElement import BuildingElement
from CreateElementResult import CreateElementResult
from ScriptObjectInteractors.MultiElementSelectInteractor import MultiElementSelectInteractor, \
    MultiElementSelectInteractorResult
from ScriptObjectInteractors.OnCancelFunctionResult import OnCancelFunctionResult

DEFAULT_NAME_ATTRIBUTE_ID = 507
MARKER_NAME = "Duplicate fixtures"
COORDINATE_ATTRIBUTE_IDS = (163, 164, 165)     # x_coordinate, y_coordinate, z_coordinate


def check_allplan_version(_build_ele: BuildingElement, version: float) -> bool:
    return float(version) >= 2025.0


def create_script_object(build_ele: BuildingElement,
                         script_object_data: BaseScriptObjectData) -> BaseScriptObject:
    return FindDuplicateFixtures(build_ele, script_object_data)


FIXTURE_KINDS = {
    "Point": (AllplanEleAdapter.PointFixture_TypeUUID, AllplanEleAdapter.CadastralPointFixture_TypeUUID),
    "Line":  (AllplanEleAdapter.LineFixture_TypeUUID, AllplanEleAdapter.CadastralLineFixture_TypeUUID),
    "Area":  (AllplanEleAdapter.PlaneFixture_TypeUUID, AllplanEleAdapter.CadastralPlaneFixture_TypeUUID),
}
FIXTURE_TYPE_UUIDS = [uuid for uuids in FIXTURE_KINDS.values() for uuid in uuids]


def _fixture_kind(ele: AllplanEleAdapter.BaseElementAdapter) -> str | None:
    for kind, type_uuids in FIXTURE_KINDS.items():
        if any(ele == type_uuid for type_uuid in type_uuids):
            return kind
    return None


class FixtureInfo:
    """Data of one fixture needed for the comparison."""

    def __init__(self, ele: AllplanEleAdapter.BaseElementAdapter, kind: str, name_attr_id: int):
        self.ele = ele
        self.kind = kind
        self.uuid = str(ele.GetModelElementUUID())
        attributes = _read_attributes(ele)
        self.box = _min_max(ele)
        self.center = None if self.box is None else \
            ((self.box[0][0] + self.box[1][0]) / 2, (self.box[0][1] + self.box[1][1]) / 2, 0.0)
        raw_coords = tuple(attributes.get(attr_id) for attr_id in COORDINATE_ATTRIBUTE_IDS)
        self.origin = _coordinates_in_mm(raw_coords, self.center)
        self.name = str(attributes.get(name_attr_id) or "") or _placement_name(ele) or ele.GetDisplayName()



def _read_attributes(ele: AllplanEleAdapter.BaseElementAdapter) -> dict[int, Any]:
    """Attributes of the element, including the computed ones (e.g. the coordinates)."""
    attributes: dict[int, Any] = {}
    for read_state in (AllplanBaseElements.eAttibuteReadState.ReadAll,
                       AllplanBaseElements.eAttibuteReadState.ReadAllAndComputable):
        try:
            attributes.update(dict(ele.GetAttributes(read_state)))
        except Exception:
            continue
    return attributes


def _coordinates_in_mm(raw: tuple, center: tuple[float, float, float] | None
                       ) -> tuple[float, float, float] | None:
    """x_/y_/z_coordinate attribute values in mm.

    The attribute unit is not fixed, so if the plan extents are known the scale (mm or m)
    that puts the point closest to the extents center is used. A blank z_coordinate is 0.
    """
    try:
        x, y = float(raw[0]), float(raw[1])
    except (TypeError, ValueError):
        return None
    try:
        z = float(raw[2])
    except (TypeError, ValueError):
        z = 0.0
    candidates = [(x * scale, y * scale, z * scale) for scale in (1.0, 1000.0)]
    if center is None:
        return candidates[0]
    return min(candidates, key=lambda pnt: math.dist(pnt[:2], center[:2]))


def _placement_name(ele: AllplanEleAdapter.BaseElementAdapter) -> str:
    try:
        return str(AllplanBaseElements.GetElement(ele).GetFixturePlacementProperties().Name or "")
    except Exception:
        return ""


def _min_max(ele: AllplanEleAdapter.BaseElementAdapter):
    try:
        box = AllplanBaseElements.GetMinMaxBox(AllplanEleAdapter.BaseElementAdapterList([ele]))
        if box.Max.X >= box.Min.X and box.Max.Y >= box.Min.Y:
            return (box.Min.X, box.Min.Y, box.Min.Z), (box.Max.X, box.Max.Y, box.Max.Z)
    except Exception:
        pass
    return None


def _boxes_overlap(box_a, box_b, tol: float) -> bool:
    return all(min(box_a[1][i], box_b[1][i]) - max(box_a[0][i], box_b[0][i]) > tol for i in (0, 1))


MODE_INSERTION = "Insertion point"
MODE_CENTER = "Extents center"
MODE_OVERLAP = "Overlapping extents"


def _compare_point(info: FixtureInfo, mode: str):
    return info.center if mode == MODE_CENTER else info.origin


def _marker_point(info: FixtureInfo, modes: list[str]):
    for mode in modes:
        if mode != MODE_OVERLAP and (pnt := _compare_point(info, mode)) is not None:
            return pnt
    return info.origin or info.center


def group_duplicates(infos: list[FixtureInfo], tol: float, modes: list[str],
                     same_name: bool) -> tuple[list[list[FixtureInfo]], list[FixtureInfo]]:
    """Returns (duplicate groups, fixtures that could not be checked).

    Fixtures are duplicates when any of the given compare modes matches.
    """
    parent = list(range(len(infos)))
    checked: set[int] = set()

    def find(i: int) -> int:
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    def join(i: int, j: int):
        if not same_name or infos[i].name == infos[j].name:
            parent[find(i)] = find(j)

    for mode in modes:
        if mode == MODE_OVERLAP:
            usable = [i for i, info in enumerate(infos) if info.box is not None]
            checked.update(usable)
            for n, i in enumerate(usable):
                for j in usable[n + 1:]:
                    if _boxes_overlap(infos[i].box, infos[j].box, tol):
                        join(i, j)
            continue

        cells: dict[tuple[int, int, int], list[int]] = {}
        for i, info in enumerate(infos):
            if (pnt := _compare_point(info, mode)) is None:
                continue
            checked.add(i)
            cx, cy, cz = (math.floor(v / tol) for v in pnt)
            for dx, dy, dz in itertools.product((-1, 0, 1), repeat=3):
                for j in cells.get((cx + dx, cy + dy, cz + dz), []):
                    other = _compare_point(infos[j], mode)
                    if other is not None and math.dist(pnt, other) <= tol:
                        join(i, j)
            cells.setdefault((cx, cy, cz), []).append(i)

    groups: dict[int, list[FixtureInfo]] = {}
    for i in checked:
        groups.setdefault(find(i), []).append(infos[i])
    skipped = [info for i, info in enumerate(infos) if i not in checked]
    return [group for group in groups.values() if len(group) > 1], skipped


def create_markers(groups: list[list[FixtureInfo]], modes: list[str], size: float,
                   name_attr_id: int) -> list[AllplanBasisElements.AllplanElement]:
    """One red square of the given side length, centered on each duplicate location."""
    common_props = AllplanSettings.AllplanGlobalSettings.GetCurrentCommonProperties()
    common_props.ColorByLayer = False
    common_props.Color = AllplanBaseElements.GetIdByColor(AllplanBasisElements.ARGB(255, 0, 0, 255))
    half = max(size, 1.0) / 2

    markers: list[AllplanBasisElements.AllplanElement] = []
    for group in groups:
        points = [pnt for info in group if (pnt := _marker_point(info, modes)) is not None]
        if not points:
            continue
        cx, cy, cz = (sum(values) / len(values) for values in zip(*points))

        square = AllplanGeo.Polyline3D()
        for dx, dy in ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1)):
            square += AllplanGeo.Point3D(cx + dx * half, cy + dy * half, cz)
        marker = AllplanBasisElements.ModelElement3D(common_props, square)

        name_attr = AllplanBaseElements.AttributeString(name_attr_id, MARKER_NAME)
        marker.SetAttributes(AllplanBaseElements.Attributes([AllplanBaseElements.AttributeSet([name_attr])]))
        markers.append(marker)
    return markers


class FindDuplicateFixtures(BaseScriptObject):

    def __init__(self, build_ele: BuildingElement, script_object_data: BaseScriptObjectData):
        super().__init__(script_object_data)
        self.build_ele = build_ele
        self.selection = MultiElementSelectInteractorResult()

    def start_input(self):
        self.script_object_interactor = MultiElementSelectInteractor(
            self.selection, FIXTURE_TYPE_UUIDS, "Select the fixtures to check (window selection)")

    def start_next_input(self):
        self.check_selection(self.selection.sel_elements)
        self.selection = MultiElementSelectInteractorResult()
        self.start_input()

    def check_selection(self, elements: AllplanEleAdapter.BaseElementAdapterList):
        b = self.build_ele
        tol = max(b.Tolerance.value, 1e-6)
        modes = [mode for mode, checked in ((MODE_INSERTION, b.CompareInsertion.value),
                                            (MODE_CENTER, b.CompareCenter.value),
                                            (MODE_OVERLAP, b.CompareOverlap.value)) if checked]
        if not modes:
            AllplanUtil.ShowMessageBox("Check at least one \"Compare by\" option.", AllplanUtil.MB_OK)
            return
        same_name = b.SameNameOnly.value
        name_attr_id = int(b.NameAttribute.value or 0) or DEFAULT_NAME_ATTRIBUTE_ID

        infos: list[FixtureInfo] = []
        seen: set[str] = set()
        for ele in elements:
            if (kind := _fixture_kind(ele)) is None or ele.IsDeleted():
                continue
            if (uuid := str(ele.GetModelElementUUID())) in seen:
                continue
            seen.add(uuid)
            infos.append(FixtureInfo(ele, kind, name_attr_id))

        groups, skipped = group_duplicates(infos, tol, modes, same_name)

        scanned = dict.fromkeys(FIXTURE_KINDS, 0)
        flagged = dict.fromkeys(FIXTURE_KINDS, 0)
        for info in infos:
            scanned[info.kind] += 1
        for group in groups:
            for info in group:
                flagged[info.kind] += 1
        total_dups = sum(len(group) - 1 for group in groups)

        lines = [f"Duplicate fixture check ({', '.join(modes).lower()}, tolerance {tol:g} mm"
                 + (", same-named fixtures only)" if same_name else ")"), ""]
        lines += [f"{kind} fixtures: {scanned[kind]} selected, {flagged[kind]} flagged" for kind in FIXTURE_KINDS]
        lines += ["", f"Total duplicates: {total_dups} (in {len(groups)} locations, "
                      f"{sum(flagged.values())} fixtures flagged)"]
        if skipped:
            lines.append(f"Fixtures that could not be checked: {len(skipped)}")

        if not groups:
            AllplanUtil.ShowMessageBox("\n".join(lines), AllplanUtil.MB_OK)
            return

        markers = create_markers(groups, modes, b.MarkerSize.value, name_attr_id)
        lines += ["", f"Place {len(markers)} red marker squares around the duplicates?"]
        if AllplanUtil.ShowMessageBox("\n".join(lines), AllplanUtil.MB_OKCANCEL) == 1:     # IDOK
            AllplanBaseElements.CreateElements(self.document, AllplanGeo.Matrix3D(), markers, [], None)

    def on_cancel_function(self) -> OnCancelFunctionResult:
        self.script_object_interactor = None
        return OnCancelFunctionResult.CANCEL_INPUT

    def execute(self) -> CreateElementResult:
        return CreateElementResult()
