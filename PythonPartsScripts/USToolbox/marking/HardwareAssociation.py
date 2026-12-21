""" Hardware association

PythonPart port of the visual script "Hardware association 12.avsprj".

Workflow:
    1. Select objects and reinforcement (area or single selection).
    2. Check attributes, options and the object filter in the palette, then click "Run".
    3. Every fixture (smart symbol, symbol fixture, PythonPart) colliding with a host object
       gets the host name (read attribute) in the write attribute and the wall thickness in
       attribute 505. Every bar placement gets the name of the host object that encases the
       largest bar length.

The PythonPart creates no elements; it only changes attributes of the selected elements.
"""

from __future__ import annotations

import os
import time
import traceback

from collections import Counter

from dataclasses import dataclass, field
from typing import TYPE_CHECKING

import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_IFW_ElementAdapter as AllplanEleAdapter

from BaseScriptObject import BaseScriptObject, BaseScriptObjectData
from CreateElementResult import CreateElementResult
from ScriptObjectInteractors.MultiElementSelectInteractor import MultiElementSelectInteractor, \
                                                                 MultiElementSelectInteractorResult
from ScriptObjectInteractors.OnCancelFunctionResult import OnCancelFunctionResult
from ScriptObjectInteractors.StartFunctionResult import StartFunctionResult

if TYPE_CHECKING:
    from __BuildingElementStubFiles.HardwareAssociationBuildingElement \
        import HardwareAssociationBuildingElement as BuildingElement  # type: ignore
else:
    from BuildingElement import BuildingElement

print('Load HardwareAssociation.py')


RUN_EVENT           = 1001
NEW_SELECTION_EVENT = 1002

THICKNESS_ATTRIBUTE = 505

FIXTURE_NAMES       = {"Instance of smart symbol", "Symbol fixture", "PythonPart"}
BAR_DISPLAY_NAME    = "Bar display"
BAR_PLACEMENT_NAMES = {"Place Bar Shape", "Area reinforcement, multiple placements",
                       "Place in line", "Place in polygon", "Bar placement, linear"}

# bar placement types recognized independent of the (language and version dependent) display name
BAR_PLACEMENT_TYPE_UUIDS = {str(getattr(AllplanEleAdapter, name)) for name in (
    "BarsLinearPlacement_TypeUUID", "BarPlacementSingle_TypeUUID", "BarsLinearMultiPlacement_TypeUUID",
    "BarsAreaPlacement_TypeUUID", "BarsCircularPlacement_TypeUUID", "BarsEndBendingPlacement_TypeUUID",
    "BarsRotationalPlacement_TypeUUID", "BarsRotationalSolidPlacement_TypeUUID",
    "BarsSpiralPlacement_TypeUUID", "BarsTangentionalPlacement_TypeUUID",
    "ReinforcementPlaceBarsAlongSurface_TypeUUID") if hasattr(AllplanEleAdapter, name)}


def is_bar_placement(element: AllplanEleAdapter.BaseElementAdapter) -> bool:
    """ Check whether the element is a bar placement (by type UUID or English display name) """

    return str(element.GetElementAdapterType().GetGuid()) in BAR_PLACEMENT_TYPE_UUIDS or \
           str(element) in BAR_PLACEMENT_NAMES
STRAIGHT_WALL_LAYER = "Wall layer, straight"

# (palette parameter, element type name as returned by str(element) in English Allplan)
ARCH_FILTER = [
    ("ArchChimney",             "Chimney"),
    ("ArchColumn",              "Column"),
    ("ArchBeam",                "Downstand Beam, Upstand Beam"),
    ("ArchFlushPier",           "Flush pier"),
    ("ArchPlumbing",            "Plumbing Component"),
    ("ArchPolyPlumbing",        "Polygonal plumbing component"),
    ("ArchSlab",                "Slab layer"),
    ("ArchUpstandCircular",     "Upstand, circular"),
    ("ArchUpstandEntity",       "Upstand, entity-based"),
    ("ArchUpstandPolygonal",    "Upstand, polygonal"),
    ("ArchUpstandStraight",     "Upstand, straight"),
    ("ArchWallCircular",        "Wall, circular"),
    ("ArchWallEntity",          "Wall, entity-based"),
    ("ArchWallPolygonal",       "Wall, polygonal"),
    ("ArchWallProfiled",        "Wall, profiled"),
    ("ArchWallStraight",        "Wall, straight"),
]

OBJ3D_FILTER = [
    ("Obj3DCircle",             "3D Circle"),
    ("Obj3DLine",               "3D Line"),
    ("Obj3DPolyline",           "3D Polyline"),
    ("Obj3DSpline",             "3D Spline"),
    ("Obj3DSurface",            "3D Surface"),
    ("Obj3DObject",             "3D object"),
    ("Obj3DCustomComponent",    "Custom Component"),
    ("Obj3DCylinder",           "Cylinder"),
    ("Obj3DGeneralCurve",       "General 3D Curve"),
    ("Obj3DGeneralObject",      "General 3D Object"),
    ("Obj3DGeneralSurface",     "General 3D Surface"),
    ("Obj3DOffsetPolyline",     "Offset 3D Polyline - Line"),
    ("Obj3DSphere",             "Sphere"),
]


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
    """ Create the script object

    Args:
        build_ele:          building element with the parameter properties
        script_object_data: script object data

    Returns:
        script object
    """

    return HardwareAssociation(build_ele, script_object_data)


@dataclass
class AssociationResult:
    """ Results of the association run """

    objects_found            : int = 0
    bars_found               : int = 0
    fixtures_found           : int = 0
    collisions_found_bars    : int = 0
    collisions_found_fixtures: int = 0
    bad_objects              : list[str] = field(default_factory=list)


def get_checked_object_names(build_ele: BuildingElement) -> set[str]:
    """ Get the names of the host object types checked in the object filter

    Args:
        build_ele: building element with the parameter properties

    Returns:
        names of the host object types
    """

    names = set[str]()

    # The selection returns wall layers, not walls, so "Wall..." is mapped to "Wall layer...".
    for param, name in ARCH_FILTER:
        if getattr(build_ele, param).value:
            names.add(name.replace("Wall", "Wall layer"))

    for param, name in OBJ3D_FILTER:
        if getattr(build_ele, param).value:
            names.add(name)

    for name in build_ele.AdditionalObjects.value.replace(",", ";").split(";"):
        if name.strip():
            names.add(name.strip())

    return names


def get_wall_thickness_inch(element: AllplanEleAdapter.BaseElementAdapter) -> str:
    """ Get the total thickness of a straight wall in inches

    Args:
        element: wall layer

    Returns:
        rounded thickness in inches as string
    """

    wall_ele  = AllplanBaseElements.GetElements(AllplanEleAdapter.BaseElementAdapterList([element]))
    wall_prop = wall_ele[0].GetProperties()

    thickness = 0.0

    for tier_index in range(wall_prop.GetTierCount()):
        thickness += wall_prop.GetWallTierProperties(tier_index + 1).GetThickness()

    return str(round(thickness / 25.4))


def get_attribute_value(element     : AllplanEleAdapter.BaseElementAdapter,
                        attribute_id: int,
                        computable  : bool = True):
    """ Get an attribute value

    Args:
        element:      element
        attribute_id: attribute ID
        computable:   include the computable attributes (slow), otherwise only the stored ones

    Returns:
        attribute value or None
    """

    read_state = AllplanBaseElements.eAttibuteReadState.ReadAllAndComputable if computable else \
                 AllplanBaseElements.eAttibuteReadState.ReadAll

    for attr_id, value in AllplanBaseElements.ElementsAttributeService.GetAttributes(element, read_state):
        if attr_id == attribute_id:
            return value

    return None


def same_value(existing, value) -> bool:
    """ Check whether an existing attribute value equals the value to write

    Args:
        existing: existing value or None
        value:    value to write

    Returns:
        same value: True/False
    """

    if existing is None:
        return False

    try:
        return abs(float(existing) - float(value)) < 1e-9
    except (TypeError, ValueError):
        return str(existing) == str(value)


LOG_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "HardwareAssociation.log")

NEAR_TOLERANCE = 100.0
BOX_TOLERANCE  = 1.0


class RunLog:
    """ Collects the diagnostic lines of one run and writes them to LOG_FILE """

    def __init__(self):
        """ Initialize """

        self.lines = list[str]()

    def __call__(self,
                 text: str = ""):
        """ Add a line

        Args:
            text: line text
        """

        self.lines.append(text)

    def write(self):
        """ Write the log file """

        try:
            with open(LOG_FILE, "w", encoding = "utf-8") as file:
                file.write("\n".join(self.lines) + "\n")

            print("Hardware association: log written to " + LOG_FILE)

        except OSError as err:
            print("Hardware association: failed to write the log: " + str(err))


def fmt_pnt(pnt: AllplanGeo.Point3D) -> str:
    """ Format a point

    Args:
        pnt: point

    Returns:
        formatted point
    """

    return f"({pnt.X:.0f}, {pnt.Y:.0f}, {pnt.Z:.0f})"


def points_box(points) -> (tuple[tuple[float, float, float], tuple[float, float, float]] | None):
    """ Get the axis aligned box of points

    Args:
        points: points

    Returns:
        (min, max) or None for no points
    """

    pnts = [(p.X, p.Y, p.Z) for p in points]

    if not pnts:
        return None

    return tuple(min(c) for c in zip(*pnts)), tuple(max(c) for c in zip(*pnts))


def fmt_box(box) -> str:
    """ Format a box

    Args:
        box: (min, max) or None

    Returns:
        formatted box
    """

    if box is None:
        return "none"

    return "({:.0f}, {:.0f}, {:.0f}) - ({:.0f}, {:.0f}, {:.0f})".format(*box[0], *box[1])


def boxes_overlap(box1, box2, tolerance: float) -> bool:
    """ Check the overlap of two boxes

    Args:
        box1:      (min, max)
        box2:      (min, max)
        tolerance: tolerance

    Returns:
        boxes overlap: True/False
    """

    if box1 is None or box2 is None:
        return False

    return all(box1[0][i] <= box2[1][i] + tolerance and box2[0][i] <= box1[1][i] + tolerance for i in range(3))


def brep_box(body):
    """ Get the bounding box of a BRep

    Args:
        body: BRep3D

    Returns:
        (min, max) or None
    """

    try:
        min_max, _res = AllplanGeo.CalcMinMax(body)
        return (min_max.Min.X, min_max.Min.Y, min_max.Min.Z), (min_max.Max.X, min_max.Max.Y, min_max.Max.Z)

    except Exception:                                               # pylint: disable=broad-except
        return None


class Timings:
    """ Accumulated run time per phase """

    def __init__(self):
        """ Initialize """

        self.times = dict[str, float]()
        self.calls = Counter[str]()

    def __call__(self,
                 phase: str):
        """ Time a phase: with timings("phase"): ...

        Args:
            phase: phase name

        Returns:
            context manager
        """

        timings = self

        class _Timer:
            def __enter__(self):
                self.start = time.perf_counter()

            def __exit__(self, *_args):
                timings.times[phase] = timings.times.get(phase, 0.0) + time.perf_counter() - self.start
                timings.calls[phase] += 1

        return _Timer()

    def report(self) -> list[str]:
        """ Get the report lines

        Returns:
            report lines, slowest phase first
        """

        return [f"  {phase:28s} {total:8.2f} s  {self.calls[phase]:6d} calls"
                for phase, total in sorted(self.times.items(), key = lambda item: -item[1])]


def element_id(element: AllplanEleAdapter.BaseElementAdapter) -> str:
    """ Get the element UUID as text

    Args:
        element: element

    Returns:
        UUID text
    """

    try:
        return str(element.GetModelElementUUID())

    except Exception:                                               # pylint: disable=broad-except
        return "?"


def box_gap(box1, box2) -> str:
    """ Get the gap between two boxes per axis (0 where they overlap)

    Args:
        box1: (min, max)
        box2: (min, max)

    Returns:
        formatted gaps
    """

    gaps = [max(box1[0][i] - box2[1][i], box2[0][i] - box1[1][i], 0.) for i in range(3)]

    return "gap X {:.0f}, Y {:.0f}, Z {:.0f} mm".format(*gaps)


def get_bar_geometry(element: AllplanEleAdapter.BaseElementAdapter,
                     log    : RunLog) -> list[AllplanGeo.Polyline3D]:
    """ Get the polylines of all bars of a bar display

    Args:
        element: bar display
        log:     run log

    Returns:
        bar polylines
    """

    bar_placement = AllplanBaseElements.GetElement(element).GetBarPlacement()

    placement_matrix = bar_placement.GetPlacementMatrix()

    bending_shape = bar_placement.GetBendingShape()
    shape_polyline = bending_shape.GetShapePolyline()

    first_bar = AllplanGeo.Polyline3D()

    for point in shape_polyline.Points:
        first_bar += point * placement_matrix

    distance_vector = bar_placement.GetDistanceVector()

    transformation_matrix = AllplanGeo.Matrix3D()
    transformation_matrix.SetTranslation(distance_vector)

    polylines = [first_bar]

    for _ in range(bar_placement.GetBarCount() - 1):
        polylines.append(polylines[-1] * transformation_matrix)

    log(f"    mark {bar_placement.GetPositionNumber()}, bar count {bar_placement.GetBarCount()}, "
        f"diameter {bending_shape.GetDiameter():.1f}, shape points {shape_polyline.Count()}, "
        f"distance vector ({distance_vector.X:.0f}, {distance_vector.Y:.0f}, {distance_vector.Z:.0f})")

    if first_bar.Count():
        log(f"    placement start point {fmt_pnt(bar_placement.GetStartPoint())}, "
            f"matrix translation {fmt_pnt(AllplanGeo.Point3D() * placement_matrix)}")
        log(f"    first bar {fmt_pnt(first_bar.GetStartPoint())} -> {fmt_pnt(first_bar.GetEndPoint())}, "
            f"length {AllplanGeo.CalcLength(first_bar):.0f}")

    end_shape = bar_placement.GetEndBendingShape()

    if end_shape is not None and end_shape.GetShapePolyline().Count() and \
       abs(AllplanGeo.CalcLength(end_shape.GetShapePolyline()) - AllplanGeo.CalcLength(shape_polyline)) > 1.:
        log(f"    NOTE: variable bar length (start shape {AllplanGeo.CalcLength(shape_polyline):.0f}, "
            f"end shape {AllplanGeo.CalcLength(end_shape.GetShapePolyline()):.0f}); only the start shape is checked")

    return polylines


def create_host_body(element         : AllplanEleAdapter.BaseElementAdapter,
                     object_name     : str,
                     shell_thickness : float,
                     double_sided    : bool,
                     result          : AssociationResult,
                     log             : RunLog) -> (AllplanGeo.BRep3D | None):
    """ Create the host body, optionally grown by a shell around each face

    Args:
        element:         host element
        object_name:     host name (for messages)
        shell_thickness: shell thickness, no shell for values <= 1 mm
        double_sided:    add a both-side shell in addition to the normal-direction shell
        result:          result, for the bad objects
        log:             run log

    Returns:
        host body or None
    """

    geometry = element.GetModelGeometry()

    log(f"    model geometry: {type(geometry).__name__}")

    if isinstance(geometry, AllplanGeo.Polyhedron3D):
        err, geometry = AllplanGeo.CreateBRep3D(geometry)

        if str(err) == "eError":
            log("    BAD: failed to create a BRep from the polyhedron")
            result.bad_objects.append(object_name)
            return None

    if not isinstance(geometry, AllplanGeo.BRep3D):
        log("    BAD: model geometry is not a BRep3D/Polyhedron3D")
        result.bad_objects.append(object_name + "(geo)")
        return None

    log(f"    body valid {geometry.IsValid()}, faces {geometry.GetFaceCount()}, box {fmt_box(brep_box(geometry))}")

    if shell_thickness <= 1.:
        return geometry

    shells = []
    shell_errors = []

    directions = [AllplanGeo.FaceOffset.eFaceOffsetDirection.eNormalDirection]

    if double_sided:
        directions.append(AllplanGeo.FaceOffset.eFaceOffsetDirection.eBothSide)

    for i in range(geometry.GetFaceCount()):
        _err, face  = AllplanGeo.CreateBRep3D(geometry, i)
        face_offset = AllplanGeo.FaceOffset(face)

        for direction in directions:
            err, shell = face_offset.Shell(shell_thickness, direction, False, False, None)

            if err == AllplanGeo.eGeometryErrorCode.eOK:
                shells.append(shell)
            else:
                shell_errors.append(f"face {i} {direction.name}: {err}")

    union_errors = []

    for index, shell in enumerate(shells):
        err, geometry = AllplanGeo.MakeUnion(geometry, shell)

        if err != AllplanGeo.eGeometryErrorCode.eOK or not geometry.IsValid():
            union_errors.append(f"shell {index}: {err}, valid {geometry.IsValid()}")

    log(f"    shells {len(shells)} ok, {len(shell_errors)} failed; unions failed {len(union_errors)}")

    for text in shell_errors + union_errors:
        log("      " + text)

    log(f"    final body valid {geometry.IsValid()}, faces {geometry.GetFaceCount()}, box {fmt_box(brep_box(geometry))}")

    if not geometry.IsValid():
        log("    WARNING: the final host body is invalid, nothing can collide with it")

    return geometry


def associate(objects                 : list[AllplanEleAdapter.BaseElementAdapter],
              checked_objects         : set[str],
              read_attribute          : int,
              write_attribute         : int,
              avoid_recheck           : bool,
              shell_thickness         : float,
              extra_intersection_check: bool,
              double_sided_shell      : bool,
              preferred_name_prefix   : str,
              log                     : RunLog) -> AssociationResult:
    """ Associate fixtures and bars with their host objects

    Args:
        objects:                  selected elements
        checked_objects:          names of the host object types
        read_attribute:           attribute with the host name
        write_attribute:          attribute receiving the host name
        avoid_recheck:            skip bar placements that already have the write attribute
        shell_thickness:          shell thickness added around the host faces
        extra_intersection_check: check a boolean intersection, when the collision test fails
        double_sided_shell:       add a both-side shell
        preferred_name_prefix:    prefer hosts with this name prefix for bars
        log:                      run log

    Returns:
        association result
    """

    start_time = time.perf_counter()

    result = AssociationResult()

    timings = Timings()

    log(f"read attribute {read_attribute}, write attribute {write_attribute}, avoid recheck {avoid_recheck}, "
        f"shell thickness {shell_thickness}, extra intersection check {extra_intersection_check}, "
        f"double sided shell {double_sided_shell}, preferred prefix '{preferred_name_prefix}'")
    log("host types: " + ", ".join(sorted(checked_objects)))
    log()

    type_counts = Counter(str(element) for element in objects)

    log(f"SELECTION: {len(objects)} elements")

    for type_name, count in sorted(type_counts.items()):
        role = "host" if type_name in checked_objects else \
               "fixture" if type_name in FIXTURE_NAMES else \
               "bar" if type_name == BAR_DISPLAY_NAME else "ignored"
        log(f"  {count:6d}  {type_name}  [{role}]")

    log()


    #----------------- collect the host objects

    log("HOSTS")

    host_list = []

    for element in objects:
        type_name = str(element)

        if type_name not in checked_objects:
            continue

        try:
            thickness = "0"

            if type_name == STRAIGHT_WALL_LAYER:
                with timings("host wall thickness"):
                    thickness = get_wall_thickness_inch(element)

            with timings("host attribute read"):
                name = get_attribute_value(element, read_attribute)

            object_name = "Unamed" if name is None else str(name)

            log(f"  {object_name}  [{type_name}]  id {element_id(element)}  thickness {thickness}")

            with timings("host body"):
                body = create_host_body(element, object_name, shell_thickness, double_sided_shell, result, log)

            if body is None:
                continue

            host_list.append((object_name, body, thickness, brep_box(body)))

        except Exception:                                           # pylint: disable=broad-except
            log(f"  ERROR for host {type_name} id {element_id(element)}:\n" + traceback.format_exc())
            result.bad_objects.append(type_name + "(error)")

    result.objects_found = len(host_list)

    name_counts = Counter(host[0] for host in host_list)

    if duplicates := [name for name, count in name_counts.items() if count > 1]:
        log("  NOTE: several hosts share a name (their bar lengths are added up): " + ", ".join(duplicates))

    log()


    #----------------- associate fixtures and bars

    log("FIXTURES AND BARS")

    bar_index = 0

    fixture_writes = dict[tuple[str, str], list]()      # (host name, thickness) -> fixtures
    bar_writes     = dict[str, dict[str, AllplanEleAdapter.BaseElementAdapter]]()  # host name -> {key: placement}

    placement_results = dict[tuple[str, ...], tuple[int, str | None]]()    # placement UUIDs -> (bar #, host)

    for element in objects:
        type_name = str(element)

        try:
            if type_name in FIXTURE_NAMES:
                result.fixtures_found += 1

                with timings("fixture geometry"):
                    geo = element.GetModelGeometry()

                if not geo:
                    log(f"  FIXTURE {type_name} id {element_id(element)}: BAD no geometry")
                    result.bad_objects.append(type_name + "(geo)")
                    continue

                geo = geo[0]

                if isinstance(geo, AllplanGeo.Polyhedron3D):
                    _err, geo = AllplanGeo.CreateBRep3D(geo)

                fixture_box = brep_box(geo)

                associated = None

                for object_name, object_body, object_thickness, object_box in host_list:
                    if fixture_box is not None and object_box is not None and \
                       not boxes_overlap(fixture_box, object_box, BOX_TOLERANCE):
                        continue

                    with timings("fixture collision"):
                        is_colliding = AllplanGeo.Colliding(geo, object_body)

                    if extra_intersection_check and not is_colliding:
                        with timings("fixture intersection"):
                            _err, intersection = AllplanGeo.MakeIntersection(geo, object_body)
                            is_colliding = intersection.IsValid()

                    if is_colliding:
                        result.collisions_found_fixtures += 1

                        fixture_writes.setdefault((object_name, object_thickness), []).append(element)
                        associated = object_name
                        break

                log(f"  FIXTURE {type_name} id {element_id(element)}: " +
                    (f"-> {associated}" if associated else f"NOT ASSOCIATED, box {fmt_box(fixture_box)}"))

            elif type_name == BAR_DISPLAY_NAME:
                result.bars_found += 1
                bar_index += 1

                log(f"  BAR #{bar_index} id {element_id(element)}")

                bar_reinforcement = []

                parent_chain = []

                with timings("bar parents"):
                    parent = AllplanEleAdapter.BaseElementAdapterParentElementService.GetParentElement(element)

                    while not parent.IsNull():
                        if is_bar_placement(parent):
                            bar_reinforcement.append(parent)
                            parent_chain.append(f"[{parent}]")
                        else:
                            parent_chain.append(f"{parent} ({parent.GetElementAdapterType().GetGuid()})")

                        parent = AllplanEleAdapter.BaseElementAdapterParentElementService.GetParentElement(parent)

                log("    parents: " + " > ".join(parent_chain))

                if len(bar_reinforcement) == 0:
                    log("    NOT ASSOCIATED: no parent of a known bar placement type")
                    result.bad_objects.append(type_name + "(placement)")
                    continue

                placement_ids = tuple(element_id(placement) for placement in bar_reinforcement)

                if any(pid in ("?", "00000000-0000-0000-0000-000000000000") for pid in placement_ids):
                    placement_ids = (f"bar display {bar_index}",)       # no usable UUID: don't share the cache

                # another bar display of the same placement (e.g. in a section view) was already checked

                if (cached := placement_results.get(placement_ids)) is not None:
                    first_index, main_collider = cached

                    log(f"    same placement as BAR #{first_index}: " + (f"-> {main_collider}" if main_collider else "not associated"))

                    if main_collider:
                        result.collisions_found_bars += 1
                    continue

                placement_results[placement_ids] = (bar_index, None)

                if avoid_recheck:
                    with timings("bar attribute read"):
                        existing = get_attribute_value(bar_reinforcement[0], write_attribute, computable = False)

                    if existing is not None:
                        log(f"    SKIPPED: avoid re-check and attribute {write_attribute} = {existing!r} exists")
                        continue

                with timings("bar geometry"):
                    bar_lines = get_bar_geometry(element, log)

                bar_box = points_box([pnt for line in bar_lines for pnt in line.Points])

                log(f"    placements to write: {len(bar_reinforcement)}, bars box {fmt_box(bar_box)}")

                # pass 1: which bar lines collide with which hosts (box pre-filter first)

                line_hits = list[tuple[AllplanGeo.BRep3D, list]]()
                candidate_hosts = [host for host in host_list if boxes_overlap(bar_box, host[3], BOX_TOLERANCE)]

                for bar_line in bar_lines:
                    line_box = points_box(bar_line.Points)
                    hosts    = [host for host in candidate_hosts if boxes_overlap(line_box, host[3], BOX_TOLERANCE)]

                    if not hosts:
                        continue

                    with timings("bar wire body"):
                        bar_body = AllplanGeo.BRep3D.CreateWireBody(bar_line)

                    with timings("bar collision"):
                        hit_hosts = [host for host in hosts if AllplanGeo.Colliding(bar_body, host[1])]

                    if hit_hosts:
                        line_hits.append((bar_body, hit_hosts))

                hit_names = {host[0] for _body, hit_hosts in line_hits for host in hit_hosts}

                # pass 2: the encased length is only needed to decide between several hosts

                collision_weight = dict[str, float]()
                stats = dict[str, list]()                       # lines, failed intersections, zero lengths

                for bar_body, hit_hosts in line_hits:
                    for object_name, object_body, _thickness, _box in hit_hosts:
                        stat = stats.setdefault(object_name, [0, 0, 0])
                        stat[0] += 1

                        if len(hit_names) == 1:
                            collision_weight[object_name] = collision_weight.get(object_name, 0.0) + 1.
                            continue

                        with timings("bar intersection"):
                            err, intersection = AllplanGeo.MakeIntersection(bar_body, object_body)

                            encased_bar_line = AllplanGeo.Polyline3D()

                            _err, vertices = intersection.GetVertices()

                            for vertex in vertices:
                                encased_bar_line += vertex

                            length = AllplanGeo.CalcLength(encased_bar_line)

                        collision_weight[object_name] = collision_weight.get(object_name, 0.0) + length

                        stat[1] += err != AllplanGeo.eGeometryErrorCode.eOK
                        stat[2] += length < 1.

                for object_name, (lines, failed, zero) in stats.items():
                    if len(hit_names) == 1:
                        log(f"    collides with {object_name}: {lines}/{len(bar_lines)} bars (single host, no length needed)")
                    else:
                        log(f"    collides with {object_name}: {lines}/{len(bar_lines)} bars, encased length "
                            f"{collision_weight[object_name]:.0f}, failed intersections {failed}, zero lengths {zero}")

                if not collision_weight:
                    log("    NOT ASSOCIATED: no collision with any host")

                    for name, _body, _thickness, box in host_list:
                        if boxes_overlap(bar_box, box, NEAR_TOLERANCE):
                            log(f"    computed bars vs {name} box {fmt_box(box)}: {box_gap(bar_box, box)}")

                    continue

                candidates = collision_weight

                if len(collision_weight) > 1 and preferred_name_prefix:
                    preferred = {name: weight for name, weight in collision_weight.items()
                                 if name.startswith(preferred_name_prefix)}
                    if preferred:
                        candidates = preferred

                main_collider = max(candidates, key = candidates.__getitem__)

                result.collisions_found_bars += 1

                placement_results[placement_ids] = (bar_index, main_collider)

                writes = bar_writes.setdefault(main_collider, {})

                for index, placement in enumerate(bar_reinforcement):
                    writes[f"{placement_ids[0]}:{index}" if len(placement_ids) == 1 else placement_ids[index]] = placement

                log(f"    -> {main_collider}")

        except Exception:                                           # pylint: disable=broad-except
            log(f"  ERROR for {type_name} id {element_id(element)}:\n" + traceback.format_exc())
            result.bad_objects.append(type_name + "(error)")


    #----------------- write the attributes
    #
    # Each ChangeAttributes call has a large fixed cost (about 1 s in a big model), so: one call per
    # host name for fixtures and bars together, one call per thickness for the fixtures, and
    # elements that already have the value are left out.

    log()
    log("WRITE")

    name_writes      = dict[str, list[AllplanEleAdapter.BaseElementAdapter]]()
    thickness_writes = dict[str, list[AllplanEleAdapter.BaseElementAdapter]]()

    for (object_name, object_thickness), fixtures in fixture_writes.items():
        name_writes.setdefault(object_name, []).extend(fixtures)
        thickness_writes.setdefault(object_thickness, []).extend(fixtures)

    for object_name, placements in bar_writes.items():
        name_writes.setdefault(object_name, []).extend(placements.values())

    def write(attribute_id: int, value: str, elements: list, label: str):
        with timings("attribute read (unchanged check)"):
            changed = [element for element in elements
                       if not same_value(get_attribute_value(element, attribute_id, computable = False), value)]

        if not changed:
            log(f"  {label}: {len(elements)} elements, all unchanged")
            return

        try:
            write_start = time.perf_counter()

            with timings("attribute write"):
                AllplanBaseElements.ElementsAttributeService.ChangeAttributes(
                    [(attribute_id, value)], AllplanEleAdapter.BaseElementAdapterList(changed))

            log(f"  {label}: {len(changed)} written, {len(elements) - len(changed)} unchanged, "
                f"{time.perf_counter() - write_start:.2f} s")

        except Exception:                                           # pylint: disable=broad-except
            log(f"  ERROR writing {label}:\n" + traceback.format_exc())
            result.bad_objects.append(f"{label}(write)")

    for object_name, elements in name_writes.items():
        write(write_attribute, object_name, elements, f"attribute {write_attribute} = '{object_name}'")

    for object_thickness, elements in thickness_writes.items():
        write(THICKNESS_ATTRIBUTE, object_thickness, elements, f"attribute {THICKNESS_ATTRIBUTE} = '{object_thickness}'")

    elapsed = time.perf_counter() - start_time

    log()
    log(f"SUMMARY: hosts {result.objects_found}, bars {result.bars_found}, bar collisions {result.collisions_found_bars}, "
        f"fixtures {result.fixtures_found}, fixture collisions {result.collisions_found_fixtures}, "
        f"elapsed {elapsed:.2f} s")
    log("bad objects: " + ", ".join(result.bad_objects))
    log()
    log("TIMINGS")

    for line in timings.report():
        log(line)

    print(f"Hardware association: elapsed time {elapsed:.2f} s")

    return result


class HardwareAssociation(BaseScriptObject):
    """ Script object for the hardware association """

    def __init__(self,
                 build_ele         : BuildingElement,
                 script_object_data: BaseScriptObjectData):
        """ Initialize

        Args:
            build_ele:          building element with the parameter properties
            script_object_data: script object data
        """

        super().__init__(script_object_data)

        self.build_ele        = build_ele
        self.selection_result = MultiElementSelectInteractorResult()
        self.selected         = list[AllplanEleAdapter.BaseElementAdapter]()

        self.set_selection_count()
        self.set_results(None)


    def set_selection_count(self):
        """ Show the number of selected elements """

        self.build_ele.SelectedCount.value = len(self.selected)


    def set_results(self,
                    result: (AssociationResult | None)):
        """ Show the results in the palette

        Args:
            result: association result, None to clear
        """

        result = result or AssociationResult()

        build_ele = self.build_ele

        build_ele.ObjectsFound.value            = result.objects_found
        build_ele.BarsFound.value               = result.bars_found
        build_ele.FixturesFound.value           = result.fixtures_found
        build_ele.BarCollisionsFound.value      = result.collisions_found_bars
        build_ele.FixtureCollisionsFound.value  = result.collisions_found_fixtures
        build_ele.BadObjectsFound.value         = ", ".join(result.bad_objects)


    def start_input(self):
        """ Start the element selection """

        self.script_object_interactor = MultiElementSelectInteractor(self.selection_result,
                                                                     None,
                                                                     "Select objects and reinforcement",
                                                                     active_elements = False)


    def start_next_input(self):
        """ Store the selection and continue in the palette """

        self.selected = list(self.selection_result.sel_elements)

        self.script_object_interactor = None

        self.set_selection_count()
        self.set_results(None)

        if self.exec_palette_update:
            self.exec_palette_update()


    def execute(self) -> CreateElementResult:
        """ Execute the script; no elements are created

        Returns:
            empty create element result
        """

        return CreateElementResult()


    def on_control_event(self,
                         event_id: int) -> bool:
        """ Handle the palette buttons

        Args:
            event_id: event id of the clicked button

        Returns:
            True to update the palette
        """

        if event_id == RUN_EVENT:
            if not self.selected:
                print("Hardware association: no elements selected")
                return True

            build_ele = self.build_ele

            log = RunLog()
            log(f"Hardware association run {time.strftime('%Y-%m-%d %H:%M:%S')}")

            try:
                self.set_results(associate(self.selected,
                                           get_checked_object_names(build_ele),
                                           build_ele.ReadAttribute.value,
                                           build_ele.WriteAttribute.value,
                                           build_ele.AvoidRecheck.value,
                                           build_ele.ShellThickness.value,
                                           build_ele.ExtraIntersectionCheck.value,
                                           build_ele.DoubleSidedShell.value,
                                           build_ele.PreferredNamePrefix.value,
                                           log))
            except Exception:                                       # pylint: disable=broad-except
                log("RUN ABORTED:\n" + traceback.format_exc())
                raise
            finally:
                log.write()

        elif event_id == NEW_SELECTION_EVENT:
            interactor = MultiElementSelectInteractor(self.selection_result,
                                                      None,
                                                      "Select objects and reinforcement",
                                                      active_elements = False)

            self.script_object_interactor = interactor

            if interactor.start_input(self.coord_input) == StartFunctionResult.PRE_SELECTED_ELEMENTS:
                self.start_next_input()

        return True


    def on_cancel_function(self) -> OnCancelFunctionResult:
        """ Close the tool on Esc

        Returns:
            cancel input
        """

        if isinstance(self.script_object_interactor, MultiElementSelectInteractor):
            self.script_object_interactor.close_selection()

        return OnCancelFunctionResult.CANCEL_INPUT
