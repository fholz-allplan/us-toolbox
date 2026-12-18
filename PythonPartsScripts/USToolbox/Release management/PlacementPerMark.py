""" Give every bar placement in the open drawing files its own bar mark.

Click "Separate marks" in the palette. All elements of the open drawing files are scanned
(select all). For every mark shared by more than one placement, the first placement in
geometric order (min X, then Y, then Z) keeps the mark and every other placement receives a
new, unused mark, so afterwards no two placements share a mark.

Allplan ignores a changed position number on an existing placement, so each placement that
needs a new mark is recreated. First every placement is probed: a test copy with the new mark
is created, compared with the original and deleted again; placements without a matching copy
are kept unchanged. Then, in one transaction and one undo step, the probed originals are
deleted and their copies are created, and the attributes of each original are written to its
copy. Labels of recreated placements are not copied.

Placements inside a PythonPart are skipped unless "Include bars inside PythonParts" is checked,
because the PythonPart would restore the old bars when it is regenerated.

A diagnostic log is written to PlacementPerMark.log next to this script on every run.
"""

from __future__ import annotations

import time

from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import TYPE_CHECKING, Any, Callable

import NemAll_Python_BaseElements as AllplanBaseEle
import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_IFW_ElementAdapter as AllplanEleAdapter
import NemAll_Python_IFW_Input as AllplanIFW
import NemAll_Python_Reinforcement as AllplanReinf
import NemAll_Python_Utility as AllplanUtil

from BaseScriptObject import BaseScriptObject, BaseScriptObjectData
from BuildingElementAttributeList import BuildingElementAttributeList
from CreateElementResult import CreateElementResult

from ScriptObjectInteractors.OnCancelFunctionResult import OnCancelFunctionResult

if TYPE_CHECKING:
    from __BuildingElementStubFiles.PlacementPerMarkBuildingElement import \
        PlacementPerMarkBuildingElement as BuildingElement  # type: ignore
else:
    from BuildingElement import BuildingElement

print('Load PlacementPerMark.py')

MB_OK = 0x0

SEPARATE_EVENT_ID = 1000

DEBUG    = False            # True: write PlacementPerMark.log with step timers and diagnostics
LOG_PATH = Path(__file__).with_name("PlacementPerMark.log")

MAX_HIERARCHY_DEPTH = 20

DEFINITION_TYPES = [AllplanEleAdapter.BarsDefinition_TypeUUID,
                    AllplanEleAdapter.BarsAreaDefinition_TypeUUID]

PLACEMENT_TYPES = [getattr(AllplanEleAdapter, name) for name in
                   ("BarsLinearPlacement_TypeUUID",
                    "BarsLinearMultiPlacement_TypeUUID",
                    "BarsAreaPlacement_TypeUUID",
                    "BarsCircularPlacement_TypeUUID",
                    "BarsEndBendingPlacement_TypeUUID",
                    "BarsRotationalPlacement_TypeUUID",
                    "BarsRotationalSolidPlacement_TypeUUID",
                    "BarsSpiralPlacement_TypeUUID",
                    "BarsTangentionalPlacement_TypeUUID",
                    "BarsSchemaPlacement_TypeUUID",
                    "BarsSchemaCircularPlacement_TypeUUID")
                   if hasattr(AllplanEleAdapter, name)]

PYTHONPART_TYPES = [getattr(AllplanEleAdapter, name) for name in
                    ("PythonPart_TypeUUID", "PythonPartGroup_TypeUUID")
                    if hasattr(AllplanEleAdapter, name)]

GEOMETRY_TOLERANCE = 1.0      # mm

# system attributes that belong to the element itself and must not be copied
ELEMENT_OWN_ATTRIBUTES = {10,       # Allright_Comp_ID
                          12,       # Component ID
                          583,      # Mark number, script reinforcement
                          1319}     # OBJ_ID


def _location(ele: AllplanEleAdapter.BaseElementAdapter) -> str:
    """ drawing file and layer of an element, for the log """

    try:
        drawing_file = ele.GetDrawingfileNumber()
    except Exception:                                   # pylint: disable=broad-except
        drawing_file = "?"

    try:
        layer = ele.GetCommonProperties().Layer
    except Exception:                                   # pylint: disable=broad-except
        layer = "?"

    return f"drawing file {drawing_file}, layer {layer}"


def _file_and_layer(ele: AllplanEleAdapter.BaseElementAdapter) -> tuple[int, int]:
    """ drawing file number and layer ID of an element, 0 when not readable """

    try:
        drawing_file = ele.GetDrawingfileNumber()
    except Exception:                                   # pylint: disable=broad-except
        drawing_file = 0

    try:
        layer = ele.GetCommonProperties().Layer
    except Exception:                                   # pylint: disable=broad-except
        layer = 0

    return drawing_file, layer


def _inside_pythonpart(ele: AllplanEleAdapter.BaseElementAdapter) -> bool:
    current = ele

    for _ in range(MAX_HIERARCHY_DEPTH):
        current = AllplanEleAdapter.BaseElementAdapterParentElementService.GetParentElement(current)

        if current.IsNull():
            return False

        if _is_type(current, PYTHONPART_TYPES):
            return True

    return False

def check_allplan_version(_build_ele: BuildingElement,
                          _version  : str) -> bool:
    """ Check the current Allplan version

    Args:
        _build_ele: building element with the parameter properties
        _version:   the current Allplan version

    Returns:
        True
    """

    return True


def create_script_object(build_ele         : BuildingElement,
                         script_object_data: BaseScriptObjectData) -> BaseScriptObject:
    """ Creation of the script object

    Args:
        build_ele:          building element with the parameter properties
        script_object_data: script object data

    Returns:
        created script object
    """

    return PlacementPerMark(build_ele, script_object_data)


def _is_type(ele: AllplanEleAdapter.BaseElementAdapter, type_uuids: list[Any]) -> bool:
    return any(ele == type_uuid for type_uuid in type_uuids)


def _type_name(ele: AllplanEleAdapter.BaseElementAdapter) -> str:
    try:
        return ele.GetElementAdapterType().GetTypeName()
    except Exception:                                   # pylint: disable=broad-except
        return "?"


def resolve(ele: AllplanEleAdapter.BaseElementAdapter) \
        -> tuple[AllplanEleAdapter.BaseElementAdapter | None, AllplanEleAdapter.BaseElementAdapter | None]:
    """ Walk up the hierarchy to find the placement and the bars definition of an element

    Args:
        ele: any reinforcement element (representation line, representation, placement, ...)

    Returns:
        (placement, definition); each can be None
    """

    chain   = []
    current = ele

    for _ in range(MAX_HIERARCHY_DEPTH):
        if current.IsNull():
            break

        if _is_type(current, DEFINITION_TYPES):
            placement = next((item for item in chain if _is_type(item, PLACEMENT_TYPES)), chain[-1] if chain else None)
            return placement, current

        chain.append(current)
        current = AllplanEleAdapter.BaseElementAdapterParentElementService.GetParentElement(current)

    placement = next((item for item in chain if _is_type(item, PLACEMENT_TYPES)), None)

    return placement, None


def read_mark(placement : AllplanEleAdapter.BaseElementAdapter,
              definition: AllplanEleAdapter.BaseElementAdapter | None,
              origin    : AllplanEleAdapter.BaseElementAdapter) -> tuple[int, str]:
    """ Read the mark number, trying several API routes

    Returns:
        (mark, name of the route that worked); mark is 0 when nothing worked
    """

    reader = AllplanEleAdapter.ReinforcementPropertiesReader

    routes: list[tuple[str, Callable[[], int]]] = [
        ("Reader(placement)",        lambda: reader.GetPositionNumber(placement)),
        ("BarPositionData(def)",     lambda: AllplanReinf.BarPositionData(definition).Position if definition else 0),
        ("Reader(definition)",       lambda: reader.GetPositionNumber(definition) if definition else 0),
        ("ReaderRepr(origin)",       lambda: reader.GetPositionNumberFromRepresentation(origin)),
        ("BarPositionData(placement)", lambda: AllplanReinf.BarPositionData(placement).Position),
        ("GetElement(placement)",    lambda: AllplanBaseEle.GetElement(placement).GetPositionNumber()),  # pyright: ignore[reportAttributeAccessIssue]
    ]

    for name, route in routes:
        try:
            mark = int(route())
        except Exception:                               # pylint: disable=broad-except
            continue

        if mark > 0:
            return mark, name

    return 0, "none"


@dataclass
class PlacementInfo:
    """ data of one bar placement """

    adapter      : AllplanEleAdapter.BaseElementAdapter
    uuid         : str
    mark         : int
    sort_key     : tuple[float, float, float]
    in_pythonpart: bool = False
    drawing_file : int  = 0
    layer        : int  = 0


@dataclass
class RenumberResult:
    """ result of one run """

    changed           : list[tuple[int, int]]      = field(default_factory = list)
    failed            : list[tuple[int, int, str]] = field(default_factory = list)
    attribute_problems: list[tuple[int, int, str]] = field(default_factory = list)
    location_problems : list[tuple[int, int, str]] = field(default_factory = list)


@dataclass
class ChangePlan:
    """ planned renumbering """

    changes: list[tuple[PlacementInfo, int]] = field(default_factory = list)
    skipped: list[PlacementInfo]             = field(default_factory = list)


class PlacementPerMark(BaseScriptObject):
    """ Give every bar placement its own mark. Terminate with ESC.
    """

    def __init__(self,
                 build_ele         : BuildingElement,
                 script_object_data: BaseScriptObjectData):
        """ Default constructor

        Args:
            build_ele:          building element with the parameter properties
            script_object_data: script object data
        """

        super().__init__(script_object_data)

        self.build_ele = build_ele
        self.log_lines: list[str] = []
        self.known_uuids: set[str] = set()
        self.start_time = time.perf_counter()
        self.last_time  = self.start_time

    def lap(self, step: str):
        """ log the time of a step and the total time since the button was clicked """

        if not DEBUG:
            return

        now = time.perf_counter()

        self.log(f"[time] {now - self.last_time:7.2f} s  (total {now - self.start_time:7.2f} s)  {step}")

        self.last_time = now

    def execute(self) -> CreateElementResult:
        """ Nothing is created, the PythonPart only modifies existing reinforcement

        Returns:
            empty result
        """

        return CreateElementResult()

    def on_control_event(self, event_id: int) -> bool:
        """ Run the separation when the palette button is clicked

        Args:
            event_id: event id of the clicked button

        Returns:
            False, the palette does not need an update
        """

        if event_id == SEPARATE_EVENT_ID:
            self.log_lines  = []
            self.start_time = self.last_time = time.perf_counter()

            try:
                self.separate()
            except Exception as ex:                     # pylint: disable=broad-except
                self.log(f"ERROR: {ex!r}")
                AllplanUtil.ShowMessageBox(f"Separate marks failed:\n{ex}", MB_OK)
            finally:
                self.write_log()

        return False

    def on_cancel_function(self) -> OnCancelFunctionResult:
        """ ESC terminates the PythonPart

        Returns:
            cancel the input
        """

        return OnCancelFunctionResult.CANCEL_INPUT

    # ------------------------------------------------------------------ logging

    def log(self, text: str):
        """ add a line to the trace and the log file """

        if DEBUG:
            print(text)

        self.log_lines.append(text)

    def write_log(self):
        """ write the log file next to the script """

        if not DEBUG:
            return

        try:
            LOG_PATH.write_text("\n".join(self.log_lines), encoding = "utf-8")
        except OSError as ex:
            print(f"Cannot write {LOG_PATH}: {ex}")

    # ------------------------------------------------------------------ collection

    @staticmethod
    def _sort_key(adapter: AllplanEleAdapter.BaseElementAdapter) -> tuple[float, float, float]:
        try:
            min_max = AllplanBaseEle.GetMinMaxBox(AllplanEleAdapter.BaseElementAdapterList([adapter]))  # pyright: ignore[reportAttributeAccessIssue]
            pnt     = min_max.Min
            return (round(pnt.X, 3), round(pnt.Y, 3), round(pnt.Z, 3))
        except Exception:                               # pylint: disable=broad-except
            return (0.0, 0.0, 0.0)

    def _all_placement_uuids(self) -> set[str]:
        """ UUIDs of all bar placements in the open drawing files """

        uuids: set[str] = set()

        for ele in AllplanBaseEle.ElementsSelectService.SelectAllElements(self.document):
            for item in [ele, *AllplanEleAdapter.BaseElementAdapterChildElementsService.GetChildModelElementsFromTree(ele)]:
                placement, _ = resolve(item)

                if placement is not None:
                    uuids.add(str(placement.GetElementUUID()))

        return uuids

    def collect_groups(self) -> dict[int, list[PlacementInfo]]:
        """ collect all bar placements of the open drawing files, grouped by mark

        Returns:
            mark -> placements (sorted geometrically)
        """

        all_elements = AllplanBaseEle.ElementsSelectService.SelectAllElements(self.document)

        candidates = list(all_elements)

        for ele in all_elements:
            if _is_type(ele, DEFINITION_TYPES) or _is_type(ele, PLACEMENT_TYPES):
                candidates.extend(AllplanEleAdapter.BaseElementAdapterChildElementsService.GetChildModelElementsFromTree(ele))

        type_counts  = Counter(_type_name(ele) for ele in candidates)
        route_counts = Counter()
        no_mark      = Counter()

        placements: dict[str, PlacementInfo] = {}

        for ele in candidates:
            placement, definition = resolve(ele)

            if placement is None:
                continue

            uuid = str(placement.GetElementUUID())

            if uuid in placements:
                continue

            mark, route = read_mark(placement, definition, ele)

            if mark <= 0:
                no_mark[_type_name(placement)] += 1
                continue

            route_counts[route] += 1
            placements[uuid] = PlacementInfo(placement, uuid, mark, self._sort_key(placement),
                                             _inside_pythonpart(placement), *_file_and_layer(placement))

        self.log(f"Elements scanned: {len(candidates)}")

        self.known_uuids = set(placements)
        self.log("Types: " + ", ".join(f"{name}={count}" for name, count in type_counts.most_common()))
        self.log(f"Placements with mark: {len(placements)}; mark read via: {dict(route_counts)}")

        if no_mark:
            self.log(f"Placements without readable mark: {dict(no_mark)}")

        groups: dict[int, list[PlacementInfo]] = {}

        for info in placements.values():
            groups.setdefault(info.mark, []).append(info)

        for members in groups.values():
            members.sort(key = lambda info: (info.sort_key, info.uuid))

        self.log("Marks: " + ", ".join(f"{mark} x{len(groups[mark])}" for mark in sorted(groups)))

        for location, count in Counter(_location(info.adapter) for info in placements.values()).items():
            self.log(f"  {count} placement(s) on {location}")

        return groups

    # ------------------------------------------------------------------ renumbering

    @staticmethod
    def plan_changes(groups             : dict[int, list[PlacementInfo]],
                     next_mark          : int,
                     include_pythonparts: bool) -> ChangePlan:
        """ one placement of each mark keeps it, all others get new marks

        A placement inside a PythonPart is preferred as the keeper when PythonPart bars are
        not processed, because its mark cannot be changed permanently.

        Args:
            groups:              mark -> placements, sorted
            next_mark:           first unused mark
            include_pythonparts: process placements inside PythonParts

        Returns:
            planned changes and skipped placements
        """

        plan = ChangePlan()

        for mark in sorted(groups):
            members = groups[mark]

            if len(members) < 2:
                continue

            keeper = members[0]

            if not include_pythonparts:
                keeper = next((info for info in members if info.in_pythonpart), keeper)

            for info in members:
                if info is keeper:
                    continue

                if info.in_pythonpart and not include_pythonparts:
                    plan.skipped.append(info)
                    continue

                plan.changes.append((info, next_mark))
                next_mark += 1

        return plan

    def separate(self):
        """ give every placement its own mark """

        groups = self.collect_groups()

        self.lap("scan")

        if not groups:
            self.log("No bar placements with a mark were found in the open drawing files.")
            AllplanUtil.ShowMessageBox("\n".join([self.log_lines[-1], *self._log_hint()]), MB_OK)
            return

        include_pythonparts = bool(self.build_ele.IncludePythonParts.value)

        next_mark = max(AllplanReinf.ReinforcementUtil.GetNextBarPositionNumber(self.document), max(groups) + 1)
        plan      = self.plan_changes(groups, next_mark, include_pythonparts)
        total     = sum(len(members) for members in groups.values())

        self.lap("plan")

        skipped_lines = [f"SKIPPED mark {info.mark}: placement is inside a PythonPart" for info in plan.skipped]
        skipped_box   = [f"Skipped (inside PythonPart): mark {mark} x{count}"
                         for mark, count in sorted(Counter(info.mark for info in plan.skipped).items())]

        if not plan.changes:
            if plan.skipped:
                self._report(f"Nothing renumbered. {len(plan.skipped)} placement(s) inside PythonParts share a mark "
                             "(check 'Include bars inside PythonParts' to process them):", skipped_lines, skipped_box)
            else:
                self.log(f"All {total} placement(s) already have their own mark.")
                AllplanUtil.ShowMessageBox(self.log_lines[-1], MB_OK)
            return

        if self.build_ele.DryRun.value:
            lines = [f"Mark {info.mark} -> {new_mark}, {len(self._read_attributes(info.adapter))} attributes to copy"
                     + (" (inside PythonPart)" if info.in_pythonpart else "")
                     for info, new_mark in plan.changes]
            box   = [f"Mark {line}" for line in self._compact([(info.mark, new) for info, new in plan.changes])]
            self._report(f"Dry run - nothing changed. {len(plan.changes)} of {total} placement(s) would be "
                         "recreated with a new mark:", lines + skipped_lines, box + skipped_box)
            return

        result = self._apply(plan.changes)

        self.log("Rescan after the run:")
        after = self.collect_groups()
        lost  = [(old, new) for old, new in result.changed if new not in after]

        total_after = sum(len(members) for members in after.values())

        self.lap("rescan")

        if total_after < total:
            self.log(f"{total - total_after} placement(s) missing after the run ({total} before, {total_after} after)")

        if lost:
            result.failed.extend((old, new, "copy missing after the run") for old, new in lost)
            result.changed = [item for item in result.changed if item not in lost]

        lines  = [f"Mark {old} -> {new}" for old, new in result.changed]
        lines += [f"FAILED mark {old} -> {new}: {reason}" for old, new, reason in result.failed]
        lines += [f"ATTRIBUTES mark {old} -> {new}: {note}" for old, new, note in result.attribute_problems]
        lines += [f"LOCATION mark {old} -> {new}: {note}" for old, new, note in result.location_problems]

        box  = [f"Mark {line}" for line in self._compact(result.changed)]
        box += [f"FAILED {line}" for line in self._compact([(old, new) for old, new, _ in result.failed])]
        box += [f"Attributes incomplete: {line}" for line in
                self._compact([(old, new) for old, new, _ in result.attribute_problems])]
        box += [f"Wrong drawing file/layer: {line}" for line in
                self._compact([(old, new) for old, new, _ in result.location_problems])]

        header = f"{len(result.changed)} of {len(plan.changes)} placement(s) recreated with a new mark"

        if result.failed:
            header += f", {len(result.failed)} failed"

        if plan.skipped:
            header += f", {len(plan.skipped)} skipped"

        if lost or total_after < total:
            header += f".\nBARS ARE MISSING ({total} placements before, {total_after} after) - " \
                      "press Undo (Ctrl+Z) twice to restore the original placements"
        elif result.changed:
            header += ". Attributes were copied" + (" with problems" if result.attribute_problems else "") + \
                      ". Labels of recreated placements must be placed again"

        self._report(header + ":", lines + skipped_lines, box + skipped_box)

    # ------------------------------------------------------------------ recreation

    @staticmethod
    def _bar_geometry(bar: Any) -> tuple[list[AllplanGeo.Point3D], AllplanGeo.Vector3D, AllplanGeo.Vector3D, int, float,
                                         list[AllplanGeo.Point3D], float]:
        """ global geometry of a bar placement object

        Returns:
            (global points of the first bar, distance vector as stored, distance vector rotated
             by the placement matrix, bar count, diameter, global points of the last bar of a
             polygonal placement or of the rotation axis, rotation angle in degrees)
        """

        matrix = bar.GetPlacementMatrix()

        def global_points(shape: Any) -> list[AllplanGeo.Point3D]:
            shape = AllplanReinf.BendingShape(shape)
            shape.Transform(matrix)

            polyline = shape.GetShapePolyline()

            return [polyline.GetPoint(index) for index in range(polyline.Count())]

        shape    = AllplanReinf.BendingShape(bar.GetBendingShape())
        dist_vec = bar.GetDistanceVector()
        extra    : list[AllplanGeo.Point3D] = []
        angle    = 0.0

        if bar.IsPolygonalPlacement():
            extra = global_points(bar.GetEndBendingShape())
        elif bar.IsRotationalPlacement():
            axis  = bar.GetRotationAxis()
            extra = [axis.GetStartPoint() * matrix, axis.GetEndPoint() * matrix]
            angle = bar.GetRotationAngle().Deg

        return global_points(shape), dist_vec, dist_vec * matrix, bar.GetBarCount(), shape.GetDiameter(), extra, angle

    @staticmethod
    def _same_geometry(original: Any, created: Any) -> str:
        """ compare two bar placement objects

        Returns:
            empty string when equal, otherwise the difference
        """

        pnts_1, dist_1, dist_rot_1, count_1, dia_1, extra_1, angle_1 = PlacementPerMark._bar_geometry(original)
        pnts_2, dist_2, dist_rot_2, count_2, dia_2, extra_2, angle_2 = PlacementPerMark._bar_geometry(created)

        def differs(points_1: list[AllplanGeo.Point3D], points_2: list[AllplanGeo.Point3D]) -> bool:
            return len(points_1) != len(points_2) or any(pnt_1.GetDistance(pnt_2) > GEOMETRY_TOLERANCE
                                                         for pnt_1, pnt_2 in zip(points_1, points_2))

        if max(count_1, 1) != max(count_2, 1):
            return f"bar count {count_2} instead of {count_1}"

        if abs(dia_1 - dia_2) > 0.01:
            return f"diameter {dia_2} instead of {dia_1}"

        if differs(pnts_1, pnts_2):
            return "first bar is at a different location"

        if original.IsPolygonalPlacement() and differs(extra_1, extra_2):
            return "last bar is at a different location"

        if original.IsRotationalPlacement() and (differs(extra_1, extra_2) or abs(angle_1 - angle_2) > 0.01):
            return "rotation axis or angle differs"

        if not original.IsPolygonalPlacement() and not original.IsRotationalPlacement() and count_1 > 1 \
                and (dist_rot_1 - dist_rot_2).GetLength() > GEOMETRY_TOLERANCE \
                and (dist_1 - dist_2).GetLength() > GEOMETRY_TOLERANCE:
            return "bar spacing differs"

        return ""

    @staticmethod
    def _drawn_boxes(adapter: AllplanEleAdapter.BaseElementAdapter) -> list[tuple[float, ...]]:
        """ boxes (min x, y, z, max x, y, z) of the bars as Allplan draws them, one per representation
        (a placement can be drawn in several views) """

        def points_of(line: AllplanEleAdapter.BaseElementAdapter) -> list[tuple[float, float, float]]:
            try:
                geo = line.GetModelGeometry()
            except Exception:                           # pylint: disable=broad-except
                return []

            if hasattr(geo, "Count") and hasattr(geo, "GetPoint"):
                pnts = [geo.GetPoint(index) for index in range(geo.Count())]
            elif hasattr(geo, "StartPoint") and hasattr(geo, "EndPoint"):
                pnts = [geo.StartPoint, geo.EndPoint]
            else:
                return []

            return [(pnt.X, pnt.Y, getattr(pnt, "Z", 0.0)) for pnt in pnts]

        def box(points: list[tuple[float, float, float]]) -> tuple[float, ...]:
            return tuple(min(axis) for axis in zip(*points)) + tuple(max(axis) for axis in zip(*points))

        def children(ele: AllplanEleAdapter.BaseElementAdapter) -> list[AllplanEleAdapter.BaseElementAdapter]:
            try:
                return list(AllplanEleAdapter.BaseElementAdapterChildElementsService.GetChildModelElementsFromTree(ele))
            except Exception:                           # pylint: disable=broad-except
                return []

        boxes: list[tuple[float, ...]] = []

        for representation in children(adapter):
            if _type_name(representation).startswith("BarsRepresentation_"):
                points = [pnt for line in children(representation) if "BarsRepresentationLine" in _type_name(line)
                          for pnt in points_of(line)]

                if points:
                    boxes.append(box(points))

        if not boxes:
            points = [pnt for line in children(adapter) if "BarsRepresentationLine" in _type_name(line)
                      for pnt in points_of(line)]

            if points:
                boxes.append(box(points))

        return boxes

    @staticmethod
    def _same_drawn_bars(original: AllplanEleAdapter.BaseElementAdapter, created: AllplanEleAdapter.BaseElementAdapter) -> bool:
        """ every drawing of the created bars matches a drawing of the original bars """

        boxes_1 = PlacementPerMark._drawn_boxes(original)
        boxes_2 = PlacementPerMark._drawn_boxes(created)

        return bool(boxes_1) and bool(boxes_2) and \
            all(any(all(abs(val_1 - val_2) <= GEOMETRY_TOLERANCE for val_1, val_2 in zip(box_1, box_2)) for box_1 in boxes_1)
                for box_2 in boxes_2)

    @staticmethod
    def _extents(adapter: AllplanEleAdapter.BaseElementAdapter) -> tuple[AllplanGeo.Point3D, AllplanGeo.Point3D] | None:
        try:
            min_max = AllplanBaseEle.GetMinMaxBox(AllplanEleAdapter.BaseElementAdapterList([adapter]))  # pyright: ignore[reportAttributeAccessIssue]
            return min_max.Min, min_max.Max
        except Exception:                               # pylint: disable=broad-except
            return None

    @staticmethod
    def _describe(bar: Any, adapter: AllplanEleAdapter.BaseElementAdapter) -> str:
        """ geometry details for the log """

        def first_last(shape: Any) -> str:
            polyline = AllplanReinf.BendingShape(shape).GetShapePolyline()
            count    = polyline.Count()

            return f"{polyline.GetPoint(0)} .. {polyline.GetPoint(count - 1)}" if count else "no points"

        matrix = bar.GetPlacementMatrix()
        box    = PlacementPerMark._extents(adapter)

        try:
            end_shape = first_last(bar.GetEndBendingShape())
        except Exception as ex:                         # pylint: disable=broad-except
            end_shape = repr(ex)

        return (f"count {bar.GetBarCount()}, matrix origin {AllplanGeo.Point3D() * matrix}, "
                f"matrix identity {matrix.IsIdentity()}, start shape (stored) {first_last(bar.GetBendingShape())}, "
                f"end shape (stored) {end_shape}, start/end point {bar.GetStartPoint()} / {bar.GetEndPoint()}, "
                f"model extents {box[0] if box else '?'} .. {box[1] if box else '?'}, "
                f"drawn bars {[tuple(round(val, 1) for val in box) for box in PlacementPerMark._drawn_boxes(adapter)]}")

    @staticmethod
    def _compensated(sent: Any, created: Any) -> Any:
        """ Allplan moves the shape points of a created polygonal placement (straight bars get half a
        diameter shorter at each end). Build a placement whose points are moved the other way, so the
        created placement ends up where the original is.

        Args:
            sent:    the placement object that was created (global shapes, identity matrix)
            created: the placement object read back from the model

        Returns:
            compensated placement object, None if the shapes cannot be matched point by point
        """

        def compensate(shape_sent: Any, shape_created: Any) -> Any:
            poly_sent    = shape_sent.GetShapePolyline()
            poly_created = shape_created.GetShapePolyline()

            if poly_sent.Count() != poly_created.Count() or not poly_sent.Count():
                return None

            points = []

            for index in range(poly_sent.Count()):
                pnt_sent    = poly_sent.GetPoint(index)
                pnt_created = poly_created.GetPoint(index)
                points.append(pnt_sent + (pnt_sent - pnt_created))

            shape = AllplanReinf.BendingShape(shape_sent)
            shape.SetShapePolyline(AllplanGeo.Polyline3D(points))

            return shape

        if not created.GetPlacementMatrix().IsIdentity():
            return None

        start_shape = compensate(sent.GetBendingShape(), created.GetBendingShape())
        end_shape   = compensate(sent.GetEndBendingShape(), created.GetEndBendingShape())

        if start_shape is None or end_shape is None:
            return None

        bar = AllplanReinf.BarPlacement(sent.GetPositionNumber(), sent.GetBarCount(), start_shape, end_shape)
        bar.SetCommonProperties(sent.GetCommonProperties())

        return bar

    @staticmethod
    def _candidates(original: Any, new_mark: int) -> list[tuple[str, Any]]:
        """ placement objects to try for the recreation, best first """

        candidates: list[tuple[str, Any]] = []

        copy = AllplanReinf.BarPlacement(original)
        copy.SetPositionNumber(new_mark)
        candidates.append(("copy", copy))

        matrix  = original.GetPlacementMatrix()
        shape   = AllplanReinf.BendingShape(original.GetBendingShape())
        count   = max(original.GetBarCount(), 1)        # single bars can report 0 bars
        start   = AllplanGeo.Point3D() * matrix
        props   = original.GetCommonProperties()

        shape.Transform(matrix)

        def add(name: str, bar: Any):
            bar.SetCommonProperties(props)
            candidates.append((name, bar))

        if original.IsPolygonalPlacement():
            end_shape = AllplanReinf.BendingShape(original.GetEndBendingShape())
            end_shape.Transform(matrix)

            add("global polygonal", AllplanReinf.BarPlacement(new_mark, count, shape, end_shape))
            add("stored polygonal", AllplanReinf.BarPlacement(new_mark, count,
                                                               AllplanReinf.BendingShape(original.GetBendingShape()),
                                                               AllplanReinf.BendingShape(original.GetEndBendingShape())))

            return candidates

        if original.IsRotationalPlacement():
            axis = original.GetRotationAxis()
            axis = AllplanGeo.Line3D(axis.GetStartPoint() * matrix, axis.GetEndPoint() * matrix)

            add("global rotational", AllplanReinf.BarPlacement(new_mark, count, axis, original.GetRotationAngle(), shape))

            return candidates

        for name, dist_vec in (("global", original.GetDistanceVector()),
                               ("global rotated", original.GetDistanceVector() * matrix)):
            end = start + dist_vec * max(count - 1, 0)
            add(name, AllplanReinf.BarPlacement(new_mark, count, dist_vec, start, end, AllplanReinf.BendingShape(shape)))

        return candidates

    @staticmethod
    def _created_placements(created: Any) -> list[AllplanEleAdapter.BaseElementAdapter]:
        """ placements among the created elements; definitions are never returned, because a
        copy can be merged into an existing definition that other placements still use """

        placements: dict[str, AllplanEleAdapter.BaseElementAdapter] = {}

        for ele in created:
            for item in [ele, *AllplanEleAdapter.BaseElementAdapterChildElementsService.GetChildModelElementsFromTree(ele)]:
                placement, _ = resolve(item)

                if placement is not None and _is_type(placement, PLACEMENT_TYPES):
                    placements.setdefault(str(placement.GetElementUUID()), placement)

        return list(placements.values())

    def _probe_all(self, plan: list[tuple[PlacementInfo, int]], result: RenumberResult) -> list[tuple[PlacementInfo, int, Any]]:
        """ find for every placement an object that recreates it with the new mark

        The candidates are tested in rounds: all candidates of one kind are created in one call,
        compared with their originals and deleted again in one call. The originals are not changed.

        Args:
            plan:   placements and their new marks
            result: receives the placements without a matching candidate

        Returns:
            approved (placement, new mark, placement object)
        """

        pending: dict[int, tuple[PlacementInfo, Any, list[tuple[str, Any]]]] = {}
        reasons: dict[int, list[str]]                                         = {}

        for info, new_mark in plan:
            try:
                original = AllplanBaseEle.GetElement(info.adapter)  # pyright: ignore[reportAttributeAccessIssue]

                if not isinstance(original, AllplanReinf.BarPlacement):
                    raise TypeError(f"{_type_name(info.adapter)} is not readable as bar placement ({type(original).__name__})")

                candidates = self._candidates(original, new_mark)

                if info.layer:
                    for _, candidate in candidates:
                        props       = candidate.GetCommonProperties()
                        props.Layer = info.layer
                        candidate.SetCommonProperties(props)

                pending[new_mark] = (info, original, candidates)
                reasons[new_mark] = []
            except Exception as ex:                     # pylint: disable=broad-except
                result.failed.append((info.mark, new_mark, f"original kept - {ex}"))

        approved: list[tuple[PlacementInfo, int, Any]] = []

        if not pending:
            return approved

        undo_service = AllplanIFW.UndoRedoService(self.document, True, True, True)
        known_uuids  = self.known_uuids

        if DEBUG:
            for new_mark, (info, original, _) in pending.items():
                self.log(f"Mark {info.mark} -> {new_mark}: {original.GetBarCount()} bar(s), {_location(info.adapter)}")

        round_index = -1

        while True:
            round_index += 1
            batch        = {new_mark: item for new_mark, item in pending.items() if round_index < len(item[2])}

            if not batch:
                break

            self.lap(f"probe round {round_index + 1}: start, {len(batch)} candidate(s)")

            existing = self._all_placement_uuids()
            created  = self._create_on_drawing_files([(item[0], new_mark, item[2][round_index][1]) for new_mark, item in batch.items()])

            undo_service.CollectElementsForMultipleTransactions()

            self.lap(f"probe round {round_index + 1}: test copies created")

            # Allplan can also return existing placements (e.g. when the target drawing file is
            # switched); only placements that did not exist before the creation are test copies
            test_placements = [placement for placement in self._created_placements(created)
                               if str(placement.GetElementUUID()) not in existing
                               and str(placement.GetElementUUID()) not in known_uuids]
            found           : dict[int, AllplanEleAdapter.BaseElementAdapter] = {}

            for placement in test_placements:
                mark, _ = read_mark(placement, resolve(placement)[1], placement)

                if mark in batch:
                    found.setdefault(mark, placement)

            if DEBUG and len(found) < len(batch):
                self.log(f"probe round {round_index + 1}: {len(created)} element(s) returned, "
                         f"{len(test_placements)} placement(s): " +
                         ", ".join(f"mark {read_mark(p, resolve(p)[1], p)[0]} ({_location(p)})" for p in test_placements))

            for new_mark, (info, original, candidates) in batch.items():
                name, candidate = candidates[round_index]

                if (placement := found.get(new_mark)) is None:
                    reasons[new_mark].append(f"{name}: not created with mark {new_mark}")
                    continue

                created_bar = AllplanBaseEle.GetElement(placement)  # pyright: ignore[reportAttributeAccessIssue]

                if difference := self._same_geometry(original, created_bar):
                    if original.IsPolygonalPlacement() and "location" in difference:
                        if DEBUG:
                            self.log(f"Mark {info.mark} -> {new_mark}, '{name}' {difference}:\n"
                                     f"    original: {self._describe(original, info.adapter)}\n"
                                     f"    copy    : {self._describe(created_bar, placement)}")

                        if original.GetBarCount() == created_bar.GetBarCount() and self._same_drawn_bars(info.adapter, placement):
                            difference = ""
                            name      += " (matched by the drawn bars)"

                if not difference and original.GetBarCount() == 0 and not self._same_drawn_bars(info.adapter, placement):
                    difference = "single bar is drawn differently"

                    if DEBUG:
                        self.log(f"Mark {info.mark} -> {new_mark}, '{name}': drawn original {self._drawn_boxes(info.adapter)}, "
                                 f"copy {self._drawn_boxes(placement)}")

                if difference:
                    reasons[new_mark].append(f"{name}: {difference}")

                    if name == "global polygonal" and "location" in difference and \
                            (compensated := self._compensated(candidate, created_bar)) is not None:
                        candidates.append(("global polygonal compensated", compensated))

                    continue

                if reasons[new_mark]:
                    self.log(f"Mark {info.mark} -> {new_mark}: using '{name}', rejected: {'; '.join(reasons[new_mark])}")

                approved.append((info, new_mark, candidate))
                del pending[new_mark]

            self.lap(f"probe round {round_index + 1}: test copies checked")

            self._delete(test_placements)

            undo_service.CollectElementsForMultipleTransactions()

            self.lap(f"probe round {round_index + 1}: test copies deleted")

        undo_service.CreateUndoStep()

        self.lap("probe: undo step created")

        for new_mark, (info, _, _) in pending.items():
            result.failed.append((info.mark, new_mark, f"original kept - {'; '.join(reasons[new_mark])}"))

        return approved

    def _delete(self, elements: Any):
        adapters = AllplanEleAdapter.BaseElementAdapterList()

        for ele in elements:
            adapters.append(ele)

        if len(adapters):
            AllplanBaseEle.DeleteElements(self.document, adapters)  # pyright: ignore[reportAttributeAccessIssue]

    def _apply(self, plan: list[tuple[PlacementInfo, int]]) -> RenumberResult:
        """ probe every placement, then delete the originals and create the copies in one transaction,
        like the PythonParts framework does when it replaces elements """

        result   = RenumberResult()
        approved = self._probe_all(plan, result)

        if not approved:
            return result

        #----------------- read the attributes of the originals before they are deleted

        attributes = {new_mark: self._read_attributes(info.adapter) for info, new_mark, _ in approved}

        for _, new_mark, bar in approved:
            if attributes[new_mark]:
                try:
                    attr_list = BuildingElementAttributeList()
                    attr_list.add_attributes(attributes[new_mark])
                    attr_list.set_attributes_to_element(bar)
                except Exception as ex:                 # pylint: disable=broad-except
                    self.log(f"Mark {new_mark}: attributes could not be attached before creation: {ex!r}")

        self.lap(f"attributes of {len(approved)} original(s) read and attached to the copies")

        #----------------- replace: delete the originals first, then create the copies, one undo step

        undo_service = AllplanIFW.UndoRedoService(self.document, True, True, True)

        self._delete([info.adapter for info, _, _ in approved])

        undo_service.CollectElementsForMultipleTransactions()

        self.lap("originals deleted")

        created = self._create_on_drawing_files(approved)

        undo_service.CollectElementsForMultipleTransactions()

        self.lap("copies created")

        new_by_mark: dict[int, AllplanEleAdapter.BaseElementAdapter] = {}

        for placement in self._created_placements(created):
            mark, _ = read_mark(placement, resolve(placement)[1], placement)
            new_by_mark.setdefault(mark, placement)

        self.lap("new placements identified")

        location_notes = self._restore_layers(approved, new_by_mark)

        notes = self._write_attributes(attributes, new_by_mark)

        undo_service.CollectElementsForMultipleTransactions()
        undo_service.CreateUndoStep()

        self.lap("undo step created")

        for info, new_mark, _ in approved:
            note = notes.get(new_mark, "")

            self.log(f"Mark {info.mark} -> {new_mark}: original {info.uuid} replaced, {note}")
            result.changed.append((info.mark, new_mark))

            if "NOT" in note or "not copied" in note:
                result.attribute_problems.append((info.mark, new_mark, note))

            if location_note := location_notes.get(new_mark):
                self.log(f"Mark {info.mark} -> {new_mark}: {location_note}")
                result.location_problems.append((info.mark, new_mark, location_note))

        return result

    def _create_on_drawing_files(self, approved: list[tuple[PlacementInfo, int, Any]]) -> list[Any]:
        """ create every new placement on the drawing file of its original

        The target drawing file is made the active one for the creation; the load states of all
        drawing files are restored afterwards.
        """

        file_service = AllplanBaseEle.DrawingFileService()
        active_file  = AllplanBaseEle.DrawingFileService.GetActiveFileNumber()

        try:
            states_before = dict(file_service.GetFileState())
        except Exception:                               # pylint: disable=broad-except
            states_before = {}

        by_file: dict[int, list[Any]] = {}

        for info, _, bar in approved:
            target = info.drawing_file if info.drawing_file in states_before else active_file
            by_file.setdefault(target, []).append(bar)

        created: list[Any] = []

        try:
            # the active file last, so it is the foreground file again at the end
            for drawing_file in sorted(by_file, key = lambda number: number == active_file):
                if drawing_file != AllplanBaseEle.DrawingFileService.GetActiveFileNumber():
                    file_service.LoadFile(self.document, drawing_file, AllplanBaseEle.DrawingFileLoadState.ActiveForeground)

                self.lap(f"drawing file {drawing_file} activated")

                created.extend(AllplanBaseEle.CreateElements(self.document, AllplanGeo.Matrix3D(), by_file[drawing_file],  # pyright: ignore[reportAttributeAccessIssue]
                                                             [], None, False, False))
        finally:
            self._restore_file_states(file_service, states_before, active_file)

        return created

    def _restore_file_states(self, file_service: Any, states_before: dict[int, Any], active_file: int):
        """ put the drawing files back into the load states they had before the run """

        try:
            if AllplanBaseEle.DrawingFileService.GetActiveFileNumber() != active_file:
                file_service.LoadFile(self.document, active_file, AllplanBaseEle.DrawingFileLoadState.ActiveForeground)

            for drawing_file, state in file_service.GetFileState():
                if drawing_file != active_file and drawing_file in states_before and state != states_before[drawing_file]:
                    file_service.LoadFile(self.document, drawing_file, states_before[drawing_file])
        except Exception as ex:                         # pylint: disable=broad-except
            self.log(f"Restoring the drawing file states failed: {ex!r}")

        self.lap("drawing file states restored")

    def _restore_layers(self, approved   : list[tuple[PlacementInfo, int, Any]],
                        new_by_mark: dict[int, AllplanEleAdapter.BaseElementAdapter]) -> dict[int, str]:
        """ put new placements whose layer differs from the original back onto the original layer,
        and check the drawing file

        Returns:
            new mark -> problem description
        """

        notes   : dict[int, str]                                     = {}
        by_layer: dict[int, AllplanEleAdapter.BaseElementAdapterList] = {}

        for info, new_mark, _ in approved:
            if (placement := new_by_mark.get(new_mark)) is None:
                continue

            drawing_file, layer = _file_and_layer(placement)

            if info.drawing_file and drawing_file != info.drawing_file:
                notes[new_mark] = f"created on drawing file {drawing_file} instead of {info.drawing_file}"

            if info.layer and layer != info.layer:
                by_layer.setdefault(info.layer, AllplanEleAdapter.BaseElementAdapterList()).append(placement)

        document_id = self.document.GetDocumentID()

        for layer, placements in by_layer.items():
            try:
                AllplanBaseEle.ElementsLayerService.ChangeLayer(placements, AllplanBaseEle.LayerService.GetShortNameByID(layer, document_id))  # pyright: ignore[reportAttributeAccessIssue]
            except Exception as ex:                     # pylint: disable=broad-except
                self.log(f"Changing the layer to {layer} failed: {ex!r}")

        for info, new_mark, _ in approved:
            if info.layer and (placement := new_by_mark.get(new_mark)) is not None and \
                    (layer := _file_and_layer(placement)[1]) != info.layer:
                notes[new_mark] = "; ".join(filter(None, [notes.get(new_mark), f"layer {layer} instead of {info.layer}"]))

        self.lap(f"layers checked, {sum(len(items) for items in by_layer.values())} placement(s) moved to their layer")

        return notes

    # ------------------------------------------------------------------ attributes

    def _read_attributes(self, adapter: AllplanEleAdapter.BaseElementAdapter) -> list[tuple[int, Any]]:
        try:
            attributes = AllplanBaseEle.ElementsAttributeService.GetAttributes(adapter)
        except Exception as ex:                         # pylint: disable=broad-except
            self.log(f"Reading attributes of {adapter.GetElementUUID()} failed: {ex!r}")
            return []

        return [(int(attr_id), value) for attr_id, value in attributes
                if value is not None and value != "<undefined>" and int(attr_id) not in ELEMENT_OWN_ATTRIBUTES]

    def _write_attributes(self,
                          attributes : dict[int, list[tuple[int, Any]]],
                          placements : dict[int, AllplanEleAdapter.BaseElementAdapter]) -> dict[int, str]:
        """ check the attributes the copies got at creation, write the missing ones

        The attributes are attached to the copies before they are created, so normally nothing has
        to be written. Every write call costs about 0.2 s, so missing attributes are written with as
        few calls as possible: one call per identical attribute list, one call per distinct
        attribute value, or a mix, whichever needs fewer calls. Attributes that still do not stick
        are reported, not retried (retrying one by one did not help).

        Args:
            attributes: new mark -> attributes of the original
            placements: new mark -> new placement

        Returns:
            new mark -> note for the log
        """

        notes  : dict[int, str]                             = {}
        lists  : dict[str, list[int]]                       = {}
        values : dict[tuple[int, str], tuple[Any, list[int]]] = {}
        todo   : dict[int, list[tuple[int, Any]]]           = {}
        check  : list[int]                                  = []

        for new_mark, attrs in attributes.items():
            if new_mark not in placements:
                notes[new_mark] = "attributes NOT copied: new placement not found"
            elif not attrs:
                notes[new_mark] = "no attributes to copy"
            else:
                check.append(new_mark)

                current = dict(self._read_attributes(placements[new_mark]))
                missing = [(attr_id, value) for attr_id, value in attrs if current.get(attr_id) != value]

                if missing:
                    todo[new_mark] = missing

        self.lap(f"attributes checked after creation: {len(check) - len(todo)} of {len(check)} placement(s) complete")

        if not todo:
            for new_mark in check:
                notes[new_mark] = f"{len(attributes[new_mark])} attributes copied"

            return notes

        for new_mark, attrs in todo.items():
            lists.setdefault(repr(attrs), []).append(new_mark)

            for attr_id, value in attrs:
                values.setdefault((attr_id, repr(value)), (value, []))[1].append(new_mark)

        def adapters(marks: list[int]) -> AllplanEleAdapter.BaseElementAdapterList:
            return AllplanEleAdapter.BaseElementAdapterList([placements[mark] for mark in marks])

        shared = {key: item for key, item in values.items() if len(item[1]) > 1}
        unique = {mark: [(attr_id, value) for attr_id, value in attrs if (attr_id, repr(value)) not in shared]
                  for mark, attrs in todo.items()}
        unique = {mark: attrs for mark, attrs in unique.items() if attrs}
        hybrid = len(shared) + len(unique)

        def change_attribute(attr_id: int, value: Any, marks: list[int]):
            try:
                AllplanBaseEle.ElementsAttributeService.ChangeAttribute(attr_id, value, adapters(marks))
            except Exception as ex:                     # pylint: disable=broad-except
                self.log(f"ChangeAttribute {attr_id} failed: {ex!r}")

        def change_attributes(attrs: list[tuple[int, Any]], marks: list[int]):
            try:
                AllplanBaseEle.ElementsAttributeService.ChangeAttributes(attrs, adapters(marks))
            except Exception as ex:                     # pylint: disable=broad-except
                self.log(f"ChangeAttributes failed: {ex!r}")

        if len(lists) <= min(len(values), hybrid):
            for marks in lists.values():
                change_attributes(todo[marks[0]], marks)

            self.lap(f"attributes written: {len(lists)} call(s), one per identical attribute list")
        elif len(values) <= hybrid:
            for (attr_id, _), (value, marks) in values.items():
                change_attribute(attr_id, value, marks)

            self.lap(f"attributes written: {len(values)} call(s), one per distinct attribute value")
        else:
            for (attr_id, _), (value, marks) in shared.items():
                change_attribute(attr_id, value, marks)

            for mark, attrs in unique.items():
                change_attributes(attrs, [mark])

            self.lap(f"attributes written: {hybrid} call(s), {len(shared)} for shared values "
                     f"+ {len(unique)} for values of single placements")

        for new_mark in check:
            attrs   = attributes[new_mark]
            current = dict(self._read_attributes(placements[new_mark])) if new_mark in todo else {}
            missing = sorted(attr_id for attr_id, value in attrs if new_mark in todo and current.get(attr_id) != value)

            if not missing:
                notes[new_mark] = f"{len(attrs)} attributes copied"
                continue

            wanted = dict(attrs)
            detail = ", ".join(f"{attr_id} {self._attribute_name(attr_id)}: "
                               f"{wanted[attr_id]!r} -> {current.get(attr_id)!r}" for attr_id in missing)

            notes[new_mark] = f"{len(attrs) - len(missing)} of {len(attrs)} attributes copied, not copied: {detail}"

        self.lap("attributes read back")

        return notes

    def _attribute_name(self, attr_id: int) -> str:
        try:
            return AllplanBaseEle.AttributeService.GetAttributeName(self.document, attr_id)
        except Exception:                               # pylint: disable=broad-except
            return "?"

    # ------------------------------------------------------------------ report

    @staticmethod
    def _compact(pairs: list[tuple[int, int]]) -> list[str]:
        """ "296 -> 324, 325, 326, 330" becomes "296 -> 324-326, 330" """

        by_old: dict[int, list[int]] = {}

        for old, new in pairs:
            by_old.setdefault(old, []).append(new)

        lines = []

        for old in sorted(by_old):
            numbers = sorted(by_old[old])
            parts   = []
            start   = prev = numbers[0]

            for number in [*numbers[1:], None]:
                if number is not None and number == prev + 1:
                    prev = number
                    continue

                parts.append(str(start) if start == prev else
                             f"{start}, {prev}" if prev == start + 1 else f"{start}-{prev}")

                if number is not None:
                    start = prev = number

            lines.append(f"{old} -> {', '.join(parts)}")

        return lines

    def _report(self, header: str, log_lines: list[str], box_lines: list[str] | None = None):
        """ write the details to the log and a short summary to the message box """

        self.log(header)

        for line in log_lines:
            self.log("  " + line)

        self.lap("finished (before the message box)")

        shown     = log_lines if box_lines is None else box_lines
        max_lines = 25

        if len(shown) > max_lines:
            shown = [*shown[:max_lines], f"... and {len(shown) - max_lines} more"]

        AllplanUtil.ShowMessageBox("\n".join([header, *shown, *self._log_hint()]), MB_OK)

    @staticmethod
    def _log_hint() -> list[str]:
        """ log file line for the message box, only when the log is written """

        return [f"Log: {LOG_PATH}"] if DEBUG else []
