"""Studded Rail PythonPart.

The user draws a polyline. The script places an existing line fixture (.lfx, the rail) along it
and existing point fixtures (.pfx, the studs) along each leg (corner distance A, max spacing B)
plus one stud on the 45° bisector of every corner. Studs project perpendicular to the rail at
angle α with their bottom against the rail surface (contact distance h, probed from the .lfx).

Layout:
    (1) Parameters
    (2) Stud layout (pure math, no Allplan calls)
    (3) Rail contact probe (.lfx cross-section)
    (4) Element creation
    (5) Script object and entry points

See SPEC-StuddedRail.md.
"""

from __future__ import annotations

import math
import os
from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Any

import NemAll_Python_AllplanSettings as AllplanSettings
import NemAll_Python_BaseElements as AllplanBaseEle
import NemAll_Python_BasisElements as AllplanBasisEle
import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_IFW_ElementAdapter as AllplanEleAdapter
import NemAll_Python_Utility as AllplanUtil

from BaseScriptObject import BaseScriptObject, BaseScriptObjectData
from BuildingElement import BuildingElement
from CreateElementResult import CreateElementResult
from FileNameService import FileNameService
from PythonPartUtil import PythonPartUtil
from ScriptObjectInteractors.OnCancelFunctionResult import OnCancelFunctionResult
from ScriptObjectInteractors.PolylineInteractor import PolylineInteractor, PolylineInteractorResult
from TypeCollections.ModelEleList import ModelEleList


STUDDED_RAIL_UUID = "6f3c2a71-9d84-4b2e-a6c1-5e0b7d93f4a8"

INPUT_POLYLINE = 0
INPUT_DONE     = 1

CONTACT_AUTO   = 0
CONTACT_MANUAL = 1

MIN_TURN_DEG     = 15.0     # corners flatter than this get no corner stud
MERGE_DIST       = 25.4     # studs closer than this are merged (corner stud wins)
DUPLICATE_TOL    = 0.1      # coincident consecutive vertices
CLOSED_TOL       = 1.0      # first/last vertex distance for a closed polyline
PROBE_LENGTH     = 1000.0
PROBE_RAY_START  = 10000.0
AXIS_PREVIEW_LEN = 50.8


# ═══════════════════════════════════════════════════════════════════ (1) Parameters ══

@dataclass
class Parameters:
    """Palette values, all lengths in mm, angle in degrees."""

    rail_fixture_path  : str
    stud_fixture_path  : str
    corner_distance    : float
    max_spacing        : float
    corner_studs       : bool
    stud_angle         : float
    contact_mode       : int
    rail_contact_offset: float
    create_as_pp       : bool

    @classmethod
    def from_build_ele(cls, build_ele: BuildingElement) -> Parameters:
        return cls(rail_fixture_path   = str(build_ele.rail_fixture_path.value or "").strip(),
                   stud_fixture_path   = str(build_ele.stud_fixture_path.value or "").strip(),
                   corner_distance     = float(build_ele.corner_distance.value),
                   max_spacing         = float(build_ele.max_spacing.value),
                   corner_studs        = bool(build_ele.corner_studs.value),
                   stud_angle          = float(build_ele.stud_angle.value),
                   contact_mode        = int(build_ele.contact_mode.value),
                   rail_contact_offset = float(build_ele.rail_contact_offset.value),
                   create_as_pp        = bool(build_ele.create_as_pp.value))

    def validate(self) -> list[str]:
        """Numeric checks only; fixture files are checked by _resolve_fixture (file I/O)."""

        errors = []
        if self.corner_distance < 0:
            errors.append("Corner distance (A) must be >= 0.")
        if self.max_spacing <= 0:
            errors.append("Max spacing (B) must be > 0.")
        if not -180.0 <= self.stud_angle <= 180.0:
            errors.append("Projection angle (α) must be between -180° and 180°.")
        if self.contact_mode == CONTACT_MANUAL and self.rail_contact_offset < 0:
            errors.append("Contact offset (h) must be >= 0.")
        return errors


def _resolve_fixture(path: str, extension: str, label: str) -> tuple[str, str]:
    """Resolve an ETC/STD/USR/PRJ library path. Returns (absolute path, error)."""

    if not path:
        return "", f"Select a {label} ({extension})."
    if not path.lower().endswith(extension):
        return "", f"The {label} must be a {extension} file."

    abs_path = FileNameService.get_global_standard_path(path)
    if not os.path.isfile(abs_path):
        return "", f"{label.capitalize()} not found: {abs_path}"
    return abs_path, ""


# ═══════════════════════════════════════════════════════ (2) Stud layout (pure math) ══

Vec = tuple[float, float, float]

_Z: Vec = (0.0, 0.0, 1.0)


def _sub(a: Vec, b: Vec) -> Vec:
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def _add(a: Vec, b: Vec) -> Vec:
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def _mul(a: Vec, s: float) -> Vec:
    return (a[0] * s, a[1] * s, a[2] * s)


def _dot(a: Vec, b: Vec) -> float:
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def _cross(a: Vec, b: Vec) -> Vec:
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def _length(a: Vec) -> float:
    return math.sqrt(_dot(a, a))


def _unit(a: Vec) -> Vec:
    length = _length(a)
    return _mul(a, 1.0 / length) if length > 1e-12 else (0.0, 0.0, 0.0)


@dataclass
class StudPlacement:
    """One stud: base point, local X (rail tangent) and local Z (projection direction)."""

    origin   : Vec
    x_axis   : Vec
    z_axis   : Vec
    station  : Vec
    is_corner: bool = False


@dataclass
class StudLayout:
    studs   : list[StudPlacement] = field(default_factory=list)
    warnings: list[str]           = field(default_factory=list)


def _section_frame(tangent: Vec) -> tuple[Vec, Vec]:
    """(up, left) unit vectors perpendicular to the tangent; up = +Z for horizontal rails."""

    left = _unit(_cross(_Z, tangent))
    if _length(left) < 1e-9:                    # vertical leg: pick a fixed left direction
        left = (0.0, 1.0, 0.0)
    up = _unit(_cross(tangent, left))
    return up, left


def projection_direction(tangent: Vec, alpha_deg: float) -> Vec:
    """d = cos α·up + sin α·left (0° = up, 90° = left of the path direction)."""

    up, left = _section_frame(tangent)
    a = math.radians(alpha_deg)
    return _unit(_add(_mul(up, math.cos(a)), _mul(left, math.sin(a))))


def clean_points(points: list[Vec]) -> tuple[list[Vec], bool]:
    """Remove coincident consecutive vertices. Returns (points, is_closed)."""

    cleaned: list[Vec] = []
    for pnt in points:
        if not cleaned or _length(_sub(pnt, cleaned[-1])) > DUPLICATE_TOL:
            cleaned.append(pnt)

    closed = len(cleaned) >= 4 and _length(_sub(cleaned[0], cleaned[-1])) <= CLOSED_TOL
    if closed:
        cleaned.pop()
    return cleaned, closed


def compute_stud_layout(points      : list[Vec],
                        A           : float,
                        B           : float,
                        corner_studs: bool,
                        alpha_deg   : float,
                        h_of        : Callable[[float], float]) -> StudLayout:
    """Compute all stud placements.

    Args:
        points:       polyline vertices (mm)
        A:            corner/end distance along each leg
        B:            max centre-to-centre spacing along a leg
        corner_studs: add a stud on the bisector of every corner
        alpha_deg:    projection angle in the plane perpendicular to the rail
        h_of:         contact distance of the straight rail section for a given angle (degrees)
    """

    layout = StudLayout()
    pts, closed = clean_points(points)
    if len(pts) < 2:
        layout.warnings.append("The polyline needs at least 2 distinct points.")
        return layout

    seg_count = len(pts) if closed else len(pts) - 1
    tangents  = [_unit(_sub(pts[(i + 1) % len(pts)], pts[i])) for i in range(seg_count)]

    # leg studs
    for i in range(seg_count):
        start   = pts[i]
        t       = tangents[i]
        seg_len = _length(_sub(pts[(i + 1) % len(pts)], start))
        usable  = seg_len - 2.0 * A

        if usable <= 1e-6:
            if usable < -1e-6:
                layout.warnings.append(f"Leg {i + 1} is shorter than 2·A; one stud placed at mid-leg.")
            stations = [seg_len / 2.0]
        else:
            gaps     = max(1, math.ceil(usable / B - 1e-9))
            spacing  = usable / gaps
            stations = [A + k * spacing for k in range(gaps + 1)]

        d = projection_direction(t, alpha_deg)
        h = h_of(alpha_deg)
        for s in stations:
            station = _add(start, _mul(t, s))
            layout.studs.append(StudPlacement(_add(station, _mul(d, h)), t, d, station))

    # corner studs on the mitre plane
    if corner_studs:
        corner_indices = range(len(pts)) if closed else range(1, len(pts) - 1)
        for i in corner_indices:
            t_prev = tangents[(i - 1) % seg_count]
            t_next = tangents[i % seg_count]
            turn   = math.degrees(math.acos(max(-1.0, min(1.0, _dot(t_prev, t_next)))))
            if turn < MIN_TURN_DEG:
                continue
            tc = _unit(_add(t_prev, t_next))
            if _length(tc) < 1e-9:
                layout.warnings.append(f"Vertex {i + 1} reverses direction; no corner stud.")
                continue

            d = projection_direction(tc, alpha_deg)

            # The mitre stretches the section's horizontal axis by 1/c. A ray at α in the mitre
            # plane corresponds to α' in the straight section, at distance h(α') / k.
            c       = math.cos(math.radians(turn) / 2.0)
            a       = math.radians(alpha_deg)
            alpha_s = math.degrees(math.atan2(math.sin(a) * c, math.cos(a)))
            k       = math.sqrt(math.cos(a) ** 2 + (math.sin(a) * c) ** 2)
            h_c     = h_of(alpha_s) / k

            station = pts[i]
            layout.studs.append(StudPlacement(_add(station, _mul(d, h_c)), tc, d, station, True))

    layout.studs = _merge_close_studs(layout.studs)
    return layout


def _merge_close_studs(studs: list[StudPlacement]) -> list[StudPlacement]:
    """Drop studs closer than MERGE_DIST to an already kept stud; corner studs are kept first."""

    kept: list[StudPlacement] = []
    for stud in sorted(studs, key=lambda s: not s.is_corner):
        if all(_length(_sub(stud.station, other.station)) >= MERGE_DIST for other in kept):
            kept.append(stud)
    return kept


# ════════════════════════════════════════════════════ (3) Rail contact probe (.lfx) ══

@dataclass
class ProbeResult:
    geometries: list[Any]
    error     : str = ""


_probe_cache: dict[tuple[str, float], ProbeResult] = {}


def _collect_geometry(geo: Any, out: list[Any]):
    if isinstance(geo, (AllplanGeo.Polyhedron3D, AllplanGeo.BRep3D)):
        out.append(geo)
    elif isinstance(geo, (list, tuple)):
        for item in geo:
            _collect_geometry(item, out)


def _collect_adapter_geometry(adapter: AllplanEleAdapter.BaseElementAdapter, out: list[Any], depth: int = 0):
    try:
        _collect_geometry(adapter.GetModelGeometry(), out)
    except Exception:                                       # pylint: disable=broad-except
        pass

    if depth >= 4:
        return
    try:
        children = AllplanEleAdapter.BaseElementAdapterChildElementsService.GetChildElements(adapter, True)
    except Exception:                                       # pylint: disable=broad-except
        return
    for child in children:
        _collect_adapter_geometry(child, out, depth + 1)


def probe_rail_section(doc: AllplanEleAdapter.DocumentAdapter, rail_abs_path: str) -> ProbeResult:
    """Place a temporary straight rail along +X, read its solid geometry, delete it.

    Must never be called from execute() or a preview function (DB operations).
    """

    try:
        key = (rail_abs_path, os.path.getmtime(rail_abs_path))
    except OSError as ex:
        return ProbeResult([], f"Cannot read rail fixture: {ex}")

    if key in _probe_cache:
        return _probe_cache[key]

    prop = AllplanBasisEle.LibraryElementProperties("", "", "", rail_abs_path,
                                                    AllplanBasisEle.LibraryElementType.eFixtureSingleFile,
                                                    AllplanGeo.Matrix3D())
    prop.SetPolyline(AllplanGeo.Polyline3D([AllplanGeo.Point3D(0, 0, 0), AllplanGeo.Point3D(PROBE_LENGTH, 0, 0)]))

    geometries: list[Any] = []
    adapters = None
    try:
        adapters = AllplanBaseEle.CreateElements(doc, AllplanGeo.Matrix3D(),
                                                 [AllplanBasisEle.LibraryElement(prop)], [], None,
                                                 True, False)
        for adapter in adapters:
            _collect_adapter_geometry(adapter, geometries)
    except Exception as ex:                                 # pylint: disable=broad-except
        result = ProbeResult([], f"Probe failed: {ex}")
    else:
        result = ProbeResult(geometries, "" if geometries else "Rail fixture has no readable 3D geometry.")
    finally:
        if adapters:
            try:
                AllplanBaseEle.DeleteElements(doc, adapters)
            except Exception as ex:                         # pylint: disable=broad-except
                print(f"StuddedRail: could not delete probe elements: {ex}")

    if not result.error:
        _probe_cache[key] = result
    return result


def section_contact_distance(geometries: list[Any], alpha_deg: float) -> float | None:
    """Distance from the rail reference line to the outer rail surface in direction α.

    Casts a ray inward from far outside; the nearest hit is the outer face.
    """

    a      = math.radians(alpha_deg)
    d      = (0.0, math.sin(a), math.cos(a))
    centre = (PROBE_LENGTH / 2.0, 0.0, 0.0)
    start  = _add(centre, _mul(d, PROBE_RAY_START))
    ray_pt = AllplanGeo.Point3D(*start)
    ray_v  = AllplanGeo.Vector3D(-d[0], -d[1], -d[2])

    best: float | None = None
    for geo in geometries:
        if isinstance(geo, AllplanGeo.Polyhedron3D):
            err, res = AllplanGeo.IntersectRayPolyhedron(ray_pt, ray_v, geo,
                                                         AllplanGeo.IntersectRayPolyhedronFlag.ePositiveOnly)
        else:
            err, res = AllplanGeo.IntersectRayBRep(ray_pt, ray_v, geo, False)
        if err != 0 or res.FaceIdx < 0:
            continue

        hit = res.IntersectionPoint
        rel = (hit.X - centre[0], hit.Y - centre[1], hit.Z - centre[2])
        h   = _dot(rel, d)
        off = _length(_sub(rel, _mul(d, h)))                # hit must lie on the ray
        if off > 1e-3 or h > PROBE_RAY_START:
            continue
        best = h if best is None else max(best, h)
    return best


# ══════════════════════════════════════════════════════════════ (4) Element creation ══

def _pnt(v: Vec) -> AllplanGeo.Point3D:
    return AllplanGeo.Point3D(v[0], v[1], v[2])


def _vec(v: Vec) -> AllplanGeo.Vector3D:
    return AllplanGeo.Vector3D(v[0], v[1], v[2])


def polyline_to_points(polyline: AllplanGeo.Polyline3D) -> list[Vec]:
    return [(p.X, p.Y, p.Z) for p in polyline.Points]


def build_preview_elements(common_prop: AllplanBaseEle.CommonProperties,
                           points     : list[Vec],
                           layout     : StudLayout) -> ModelEleList:
    """Polyline plus one short axis line per stud (no library elements)."""

    elements = ModelEleList()
    if len(points) >= 2:
        elements.append(AllplanBasisEle.ModelElement3D(common_prop, AllplanGeo.Polyline3D([_pnt(p) for p in points])))

    for stud in layout.studs:
        tip = _add(stud.origin, _mul(stud.z_axis, AXIS_PREVIEW_LEN))
        elements.append(AllplanBasisEle.ModelElement3D(common_prop, AllplanGeo.Line3D(_pnt(stud.station), _pnt(tip))))
    return elements


def build_library_elements(rail_abs_path: str,
                           stud_abs_path: str,
                           points       : list[Vec],
                           layout       : StudLayout) -> list[AllplanBasisEle.AllplanElement]:
    rail_prop = AllplanBasisEle.LibraryElementProperties("", "", "", rail_abs_path,
                                                         AllplanBasisEle.LibraryElementType.eFixtureSingleFile,
                                                         AllplanGeo.Matrix3D())
    rail_prop.SetPolyline(AllplanGeo.Polyline3D([_pnt(p) for p in points]))
    elements: list[AllplanBasisEle.AllplanElement] = [AllplanBasisEle.LibraryElement(rail_prop)]

    for stud in layout.studs:
        matrix = AllplanGeo.AxisPlacement3D(_pnt(stud.origin), _vec(stud.x_axis), _vec(stud.z_axis)).GetTransformationMatrix()
        elements.append(AllplanBasisEle.LibraryElement(AllplanBasisEle.LibraryElementProperties(
            "", "", "", stud_abs_path, AllplanBasisEle.LibraryElementType.eFixtureSingleFile, matrix)))
    return elements


# ═══════════════════════════════════════════════ (5) Script object and entry points ══

def check_allplan_version(_build_ele: BuildingElement, version: float) -> bool:
    return float(version) >= 2026.0


def create_script_object(build_ele: BuildingElement, script_object_data: BaseScriptObjectData) -> BaseScriptObject:
    return StuddedRailScript(build_ele, script_object_data)


class StuddedRailScript(BaseScriptObject):
    """Draw polyline → probe rail section → preview/create rail and studs."""

    def __init__(self, build_ele: BuildingElement, script_object_data: BaseScriptObjectData):
        super().__init__(script_object_data)

        self.build_ele       = build_ele
        self.polyline_result = PolylineInteractorResult(AllplanGeo.Polyline3D())
        self.common_prop     = AllplanSettings.AllplanGlobalSettings.GetCurrentCommonProperties()

        self.rail_abs_path = ""
        self.stud_abs_path = ""
        self.path_errors   : list[str] = []
        self.probe         : ProbeResult | None = None
        self.h_cache       : dict[float, float] = {}
        self.error_shown   = False

    # ── input steps ─────────────────────────────────────────────────────────────────

    def start_input(self):
        rail_path: AllplanGeo.Polyline3D = self.build_ele.rail_path.value

        if self.modification_ele_list.is_modification_element() and rail_path.Count() >= 2:
            self.build_ele.input_mode.value = INPUT_DONE
            self.script_object_interactor   = None
        else:
            self.build_ele.input_mode.value     = INPUT_POLYLINE
            self.polyline_result.input_polyline = AllplanGeo.Polyline3D()
            self.script_object_interactor = PolylineInteractor(self.polyline_result,
                                                               common_prop      = self.common_prop,
                                                               z_coord_input    = True,
                                                               preview_function = self._polyline_preview)
        self._refresh_inputs(run_probe=True, update_palette=True)

    def start_next_input(self):
        if self.build_ele.input_mode.value == INPUT_POLYLINE:
            self.build_ele.rail_path.value  = AllplanGeo.Polyline3D(self.polyline_result.input_polyline)
            self.build_ele.input_mode.value = INPUT_DONE

        self.script_object_interactor = None
        self._refresh_inputs(run_probe=True, update_palette=True)

    def modify_element_property(self, name: str, value: Any) -> bool:
        self.error_shown = False
        if name in ("rail_fixture_path", "stud_fixture_path", "contact_mode", "stud_angle",
                    "rail_contact_offset"):
            self._refresh_inputs(run_probe=name in ("rail_fixture_path", "contact_mode"),
                                 update_palette=False)
        return True

    def on_cancel_function(self) -> OnCancelFunctionResult:
        if self.script_object_interactor:
            return self.script_object_interactor.on_cancel_function()

        errors = self._blocking_errors()
        if errors and not self.error_shown:
            self.error_shown = True
            AllplanUtil.ShowMessageBox("Studded rail cannot be created:\n\n" + "\n".join(errors) +
                                       "\n\nFix the palette values, or press Esc again to quit.",
                                       AllplanUtil.MB_OK)
            return OnCancelFunctionResult.CONTINUE_INPUT

        return OnCancelFunctionResult.CANCEL_INPUT if errors else OnCancelFunctionResult.CREATE_ELEMENTS

    # ── state refresh (outside execute; may do file I/O and the DB probe) ───────────

    def _refresh_inputs(self, run_probe: bool, update_palette: bool):
        params = Parameters.from_build_ele(self.build_ele)

        self.rail_abs_path, rail_err = _resolve_fixture(params.rail_fixture_path, ".lfx", "rail line fixture")
        self.stud_abs_path, stud_err = _resolve_fixture(params.stud_fixture_path, ".pfx", "stud point fixture")
        self.path_errors = [e for e in (rail_err, stud_err) if e]

        if params.contact_mode == CONTACT_AUTO and self.rail_abs_path and run_probe:
            self.probe   = probe_rail_section(self.document, self.rail_abs_path)
            self.h_cache = {}
            if self.probe.error:
                self.build_ele.contact_mode.value = CONTACT_MANUAL
                params.contact_mode = CONTACT_MANUAL

        if params.contact_mode == CONTACT_MANUAL:
            reason = self.probe.error if self.probe and self.probe.error else ""
            text   = f"Manual h = {params.rail_contact_offset:.1f} mm"
            self.build_ele.contact_info.value = f"{text} ({reason})" if reason else text
        elif not self.rail_abs_path:
            self.build_ele.contact_info.value = "Select a rail fixture"
        else:
            h = self._h_of(params.stud_angle)
            self.build_ele.contact_info.value = f"Auto h = {h:.1f} mm at {params.stud_angle:.0f}°"

        if update_palette and self.exec_palette_update:
            self.exec_palette_update()

    def _h_of(self, alpha_deg: float) -> float:
        """Contact distance for an angle; ray-casts the cached probe geometry (no DB access)."""

        params = Parameters.from_build_ele(self.build_ele)
        if params.contact_mode == CONTACT_MANUAL or not self.probe or self.probe.error:
            return params.rail_contact_offset

        key = round(alpha_deg, 6)
        if key not in self.h_cache:
            h = section_contact_distance(self.probe.geometries, alpha_deg)
            self.h_cache[key] = params.rail_contact_offset if h is None else h
        return self.h_cache[key]

    def _layout(self, points: list[Vec]) -> StudLayout:
        params = Parameters.from_build_ele(self.build_ele)
        return compute_stud_layout(points, params.corner_distance, params.max_spacing,
                                   params.corner_studs, params.stud_angle, self._h_of)

    def _blocking_errors(self) -> list[str]:
        errors = Parameters.from_build_ele(self.build_ele).validate() + self.path_errors
        pts, _ = clean_points(polyline_to_points(self.build_ele.rail_path.value))
        if len(pts) < 2:
            errors.append("The polyline needs at least 2 distinct points.")
        return errors

    # ── preview and creation ─────────────────────────────────────────────────────────

    def _polyline_preview(self, polyline: AllplanGeo.Polyline3D) -> ModelEleList:
        points = polyline_to_points(polyline)
        if Parameters.from_build_ele(self.build_ele).validate():
            return build_preview_elements(self.common_prop, points, StudLayout())
        return build_preview_elements(self.common_prop, points, self._layout(points))

    def execute(self) -> CreateElementResult:
        if self.build_ele.input_mode.value != INPUT_DONE:
            return CreateElementResult()

        points = polyline_to_points(self.build_ele.rail_path.value)
        errors = self._blocking_errors()
        layout = StudLayout() if errors else self._layout(points)

        self.build_ele.layout_info.value = "; ".join(errors + layout.warnings) or f"{len(layout.studs)} studs"

        preview = build_preview_elements(self.common_prop, points, layout)
        if errors:
            return CreateElementResult(preview_elements=preview, placement_point=AllplanGeo.Point3D())

        library_elements = build_library_elements(self.rail_abs_path, self.stud_abs_path, points, layout)

        if Parameters.from_build_ele(self.build_ele).create_as_pp:
            pyp_util = PythonPartUtil(self.common_prop)
            pyp_util.add_pythonpart_view_2d3d(build_preview_elements(self.common_prop, points, StudLayout()))
            pyp_util.add_library_elements(library_elements)
            model_eles = pyp_util.create_pythonpart(self.build_ele,
                                                    type_uuid         = STUDDED_RAIL_UUID,
                                                    type_display_name = "Studded rail")
        else:
            model_eles = ModelEleList()
            model_eles.extend(library_elements)

        return CreateElementResult(model_eles, placement_point=AllplanGeo.Point3D())

    def create_library_preview(self) -> CreateElementResult:
        """Library thumbnail: a sample U-shaped rail with stud axes, no fixtures and no probe."""

        points = [(0.0, 0.0, 0.0), (1219.2, 0.0, 0.0), (1219.2, 914.4, 0.0), (0.0, 914.4, 0.0)]
        layout = compute_stud_layout(points, 152.4, 609.6, True, 0.0, lambda _a: 25.4)
        return CreateElementResult(build_preview_elements(self.common_prop, points, layout))
