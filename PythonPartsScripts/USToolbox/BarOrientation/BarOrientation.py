"""BarOrientation - tag selected reinforcement bars as Vertical / Horizontal / Diagonal.

Allplan 2027 Script Object. Single self-contained file.
Classification math is pure Python (classify_flat / classify_3d) and has no Allplan imports,
so it can be tested outside Allplan.
"""
from __future__ import annotations

from typing import Iterable, Sequence, Tuple

Point = Tuple[float, float, float]

HORIZONTAL = "Horizontal"
VERTICAL = "Vertical"
DIAGONAL = "Diagonal"
DEFAULT_TOL = 6.35  # mm (1/4")


# --------------------------------------------------------------------------- pure math
def classify_flat(points: Sequence[Point], tol: float = DEFAULT_TOL) -> str:
    """Flat mode: start/end only. Same x -> Vertical, same y -> Horizontal (confirmed in Allplan)."""
    if len(points) < 2:
        raise ValueError("bar needs at least two points")
    (x1, y1, _), (x2, y2, _) = points[0], points[-1]
    if abs(x1 - x2) <= tol:
        return VERTICAL
    if abs(y1 - y2) <= tol:
        return HORIZONTAL
    return DIAGONAL


def _xy_collinear(points: Sequence[Point], tol: float) -> bool:
    xy = [(p[0], p[1]) for p in points]
    base = xy[0]
    far = max(xy, key=lambda q: (q[0] - base[0]) ** 2 + (q[1] - base[1]) ** 2)
    dx, dy = far[0] - base[0], far[1] - base[1]
    length = (dx * dx + dy * dy) ** 0.5
    if length <= tol:
        return True  # all points stacked in plan -> straight vertical bar
    for qx, qy in xy:
        dist = abs((qx - base[0]) * dy - (qy - base[1]) * dx) / length
        if dist > tol:
            return False
    return True


def _collinear_3d(points: Sequence[Point], tol: float) -> bool:
    base = points[0]
    far = max(points, key=lambda q: sum((q[i] - base[i]) ** 2 for i in range(3)))
    d = [far[i] - base[i] for i in range(3)]
    length = sum(c * c for c in d) ** 0.5
    if length <= tol:
        return True
    for q in points:
        v = [q[i] - base[i] for i in range(3)]
        cx = v[1] * d[2] - v[2] * d[1]
        cy = v[2] * d[0] - v[0] * d[2]
        cz = v[0] * d[1] - v[1] * d[0]
        if (cx * cx + cy * cy + cz * cz) ** 0.5 / length > tol:
            return False
    return True


def classify_3d(points: Sequence[Point], tol: float = DEFAULT_TOL) -> str:
    """3D mode.

    Straight bars: level -> Horizontal; plumb (same x and y at both ends) -> Vertical; sloped -> Diagonal.
    Bent bars: all z equal -> Horizontal; all points on one vertical plane -> Vertical; else Diagonal.
    """
    if len(points) < 2:
        raise ValueError("bar needs at least two points")
    zs = [p[2] for p in points]
    if max(zs) - min(zs) <= tol:
        return HORIZONTAL
    if _collinear_3d(points, tol):
        (x1, y1, _), (x2, y2, _) = points[0], points[-1]
        plan = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
        return VERTICAL if plan <= tol else DIAGONAL
    if _xy_collinear(points, tol):
        return VERTICAL
    return DIAGONAL


def classify(points: Sequence[Point], mode_3d: bool, tol: float = DEFAULT_TOL) -> str:
    return classify_3d(points, tol) if mode_3d else classify_flat(points, tol)


# --------------------------------------------------------------------------- Allplan part
print("BarOrientation: script loaded")

try:
    import NemAll_Python_BaseElements as AllplanBaseEle
    import NemAll_Python_Geometry as AllplanGeo
    import NemAll_Python_IFW_ElementAdapter as AllplanEleAdapter
    import NemAll_Python_IFW_Input as AllplanIFW
    import NemAll_Python_Utility as AllplanUtil

    from BuildingElement import BuildingElement
    from CreateElementResult import CreateElementResult
    # Module locations differ between framework versions; try the known ones.
    try:
        from BaseScriptObject import BaseScriptObject, BaseScriptObjectData
    except ImportError:
        from ScriptObjects.BaseScriptObject import BaseScriptObject, BaseScriptObjectData
    try:
        from ScriptObjectInteractors.MultiElementSelectInteractor import (
            MultiElementSelectInteractor, MultiElementSelectInteractorResult)
    except ImportError:
        from MultiElementSelectInteractor import (
            MultiElementSelectInteractor, MultiElementSelectInteractorResult)
    try:
        from ScriptObjectInteractors.OnCancelFunctionResult import OnCancelFunctionResult
    except ImportError:
        from OnCancelFunctionResult import OnCancelFunctionResult
    _IN_ALLPLAN = True
    _IMPORT_ERROR = None
except ImportError as err:  # running tests outside Allplan, or a missing module in Allplan
    _IN_ALLPLAN = False
    _IMPORT_ERROR = err


def check_allplan_version(_build_ele, _version) -> bool:
    """Always defined at module level so Allplan can find it."""
    if _IMPORT_ERROR is not None:
        print(f"BarOrientation: Allplan import failed: {_IMPORT_ERROR}")
        return False
    return True


def create_script_object(build_ele, script_object_data):
    if _IMPORT_ERROR is not None:
        raise RuntimeError(f"BarOrientation: Allplan import failed: {_IMPORT_ERROR}")
    return BarOrientation(build_ele, script_object_data)


if _IN_ALLPLAN:

    def _polyline_points(pl) -> list[Point]:
        if pl is None:
            return []
        if isinstance(pl, AllplanGeo.Line3D):
            s, e = pl.StartPoint, pl.EndPoint
            return [(s.X, s.Y, s.Z), (e.X, e.Y, e.Z)]
        pts = getattr(pl, "Points", None)
        if pts is None:
            return []
        return [(p.X, p.Y, getattr(p, "Z", 0.0)) for p in pts]

    def _shape_points(shape) -> list[Point]:
        if shape is None:
            return []
        getter = getattr(shape, "GetShapePolyline", None)
        if getter is None:
            return []
        return _polyline_points(getter())

    def _call_or_attr(obj, name):
        val = getattr(obj, name, None)
        if callable(val):
            try:
                return val()
            except Exception:  # noqa: BLE001
                return None
        return val

    def _frank_bar_points(adapter) -> list[Point]:
        """Frank's proven route: first bar = shape polyline * GetPlacementMatrix()."""
        try:
            bar_placement = AllplanBaseEle.GetElement(adapter).GetBarPlacement()
            shape_polyline = bar_placement.GetBendingShape().GetShapePolyline()
            matrix = bar_placement.GetPlacementMatrix()
            out = []
            for p in shape_polyline.Points:
                q = p * matrix
                out.append((q.X, q.Y, q.Z))
            print(f"BarOrientation: placed points {out}")
            return out
        except Exception as err:  # noqa: BLE001
            print(f"BarOrientation: placement-matrix route failed: {err}")
            return []

    def _geo_lines(geo) -> list:
        if geo is None:
            return []
        if isinstance(geo, (list, tuple)):
            out = []
            for g in geo:
                out += _geo_lines(g)
            return out
        if hasattr(geo, "Points") or isinstance(geo, AllplanGeo.Line3D):
            return [geo]
        return []

    def _related_adapters(adapter) -> list:
        """The selected element plus its children and parents
        (3D bar geometry can sit on a different level than the selection)."""
        found = [adapter]
        svc = getattr(AllplanEleAdapter, "BaseElementAdapterChildElementsService", None)
        if svc is not None:
            for args in ((adapter, False), (adapter,)):
                try:
                    kids = svc.GetChildElements(*args)
                    found += list(kids)
                    break
                except Exception:  # noqa: BLE001
                    continue
        psvc = getattr(AllplanEleAdapter, "BaseElementAdapterParentElementService", None)
        if psvc is not None:
            parent = adapter
            for _ in range(6):
                try:
                    parent = psvc.GetParentElement(parent)
                except Exception:  # noqa: BLE001
                    break
                if parent is None or "null" in str(parent).lower():
                    break
                found.append(parent)
        return found

    def _model_3d_points(adapter) -> list[Point]:
        """Pick the 3D polyline of the bar from the element family.
        Prefers a line that actually has height differences."""
        flat_candidate: list[Point] = []
        for a in _related_adapters(adapter):
            try:
                lines = _geo_lines(a.GetModelGeometry())
            except Exception:  # noqa: BLE001
                continue
            for ln in lines:
                pts = _polyline_points(ln)
                if len(pts) < 2:
                    continue
                zs = [p[2] for p in pts]
                print(f"BarOrientation: candidate '{a}' {type(ln).__name__} z {min(zs):.1f}..{max(zs):.1f}")
                if max(zs) - min(zs) > 1.0:
                    return pts
                if not flat_candidate:
                    flat_candidate = pts
        return flat_candidate

    def _placed_shape_points(adapter) -> list[Point]:
        """3D points of the bar: bending shape moved into the model with
        the placement's BendingShapeMatrix (plan geometry has no height)."""
        try:
            obj = AllplanBaseEle.GetElement(adapter)
        except Exception as err:  # noqa: BLE001
            print(f"BarOrientation: GetElement failed: {err}")
            return []
        if obj is None:
            return []
        placement = obj
        if not hasattr(obj, "BendingShapeMatrix") and not hasattr(obj, "GetBendingShapeMatrix"):
            sub = _call_or_attr(obj, "GetBarPlacement") or _call_or_attr(obj, "BarPlacement")
            if sub is not None:
                placement = sub
        shape = _call_or_attr(placement, "GetBendingShape") or _call_or_attr(placement, "BendingShape")
        if shape is None:
            print(f"BarOrientation: no bending shape on {type(obj).__name__}")
            return []
        pl = _call_or_attr(shape, "GetShapePolyline") or _call_or_attr(shape, "ShapePolyline")
        raw = list(getattr(pl, "Points", []) or [])
        if len(raw) < 2:
            return []
        matrix = _call_or_attr(placement, "GetBendingShapeMatrix") or _call_or_attr(placement, "BendingShapeMatrix")
        out = []
        for p in raw:
            q = p
            if matrix is not None:
                try:
                    q = p * matrix
                except Exception:  # noqa: BLE001
                    try:
                        q = matrix.Transform(p)
                    except Exception:  # noqa: BLE001
                        q = p
            out.append((q.X, q.Y, getattr(q, "Z", 0.0)))
        print(f"BarOrientation: 3D points (matrix={'yes' if matrix is not None else 'no'}) {out}")
        return out

    def _bar_points(adapter) -> list[Point]:
        """Bar shape points in model coordinates.

        Same route as Allplan's own examples: adapter -> python element
        (BarPlacement or BarsRepresentation) -> bending shape -> polyline.
        """
        # 1) Model geometry first: real model coordinates (the bending shape
        #    is stored in the bar's local system, which made every bar look alike).
        try:
            geo = adapter.GetModelGeometry()
            print(f"BarOrientation: model geometry is {type(geo).__name__}")
            pts = _polyline_points(geo)
            if len(pts) < 2 and isinstance(geo, (list, tuple)) and geo:
                pts = _polyline_points(geo[0])
            if len(pts) >= 2:
                print(f"BarOrientation: model points {pts}")
                return pts
        except Exception as err:  # noqa: BLE001
            print(f"BarOrientation: GetModelGeometry failed: {err}")

        # 2) Fallback: bending shape (may be local coordinates).
        try:
            obj = AllplanBaseEle.GetElement(adapter)
        except Exception as err:  # noqa: BLE001
            print(f"BarOrientation: GetElement failed: {err}")
            obj = None
        if obj is not None:
            shape = None
            if hasattr(obj, "GetBendingShape"):
                shape = obj.GetBendingShape()
            elif hasattr(obj, "GetBarPlacement"):
                shape = getattr(obj.GetBarPlacement(), "GetBendingShape", lambda: None)()
            pts = _shape_points(shape)
            if len(pts) >= 2:
                print(f"BarOrientation: shape points (local?) {pts}")
                return pts
        return []

    def _write_attribute(attr_id: int, value: str, ele_list) -> None:
        try:
            AllplanBaseEle.ElementsAttributeService.ChangeAttributes(
                [(attr_id, value)], ele_list, False, False)
        except Exception as err:  # noqa: BLE001
            print(f"BarOrientation: ChangeAttributes (4 args) failed ({err}), retrying")
            AllplanBaseEle.ElementsAttributeService.ChangeAttributes(
                [(attr_id, value)], ele_list)

    def _bar_filter():
        try:
            return AllplanIFW.SelectionQuery([
                AllplanIFW.QueryTypeID(AllplanEleAdapter.BarsLinearPlacement_TypeUUID),
                AllplanIFW.QueryTypeID(AllplanEleAdapter.BarsAreaPlacement_TypeUUID),
                AllplanIFW.QueryTypeID(AllplanEleAdapter.BarsRepresentationLine_TypeUUID),
            ])
        except Exception as err:  # noqa: BLE001
            print(f"BarOrientation: bar filter not available ({err}); selecting without filter")
            return None

    class BarOrientation(BaseScriptObject):
        def __init__(self, build_ele, script_object_data):
            super().__init__(script_object_data)
            self.build_ele = build_ele
            self.selection = MultiElementSelectInteractorResult()
            self.counts = {HORIZONTAL: 0, VERTICAL: 0, DIAGONAL: 0}
            print("BarOrientation: tool started")

        def execute(self) -> CreateElementResult:
            return CreateElementResult()  # this tool only changes attributes

        def start_input(self):
            self.selection = MultiElementSelectInteractorResult()
            prompt = "Select bars to classify (Esc to finish)"
            flt = _bar_filter()
            if flt is None:
                self.script_object_interactor = MultiElementSelectInteractor(
                    self.selection, prompt_msg=prompt)
            else:
                self.script_object_interactor = MultiElementSelectInteractor(
                    self.selection, flt, prompt_msg=prompt)
            print("BarOrientation: waiting for selection")

        def start_next_input(self):
            """Called by Allplan once the selection is finished: tag, then select again."""
            try:
                self.tag_bars(self.selection.sel_elements)
            except Exception as err:  # noqa: BLE001
                print(f"BarOrientation: tagging failed: {err}")
                AllplanUtil.ShowMessageBox(f"Bar orientation failed:\n{err}", AllplanUtil.MB_OK)
            self.start_input()

        def on_cancel_function(self):
            self.script_object_interactor = None
            return OnCancelFunctionResult.CANCEL_INPUT

        def tag_bars(self, sel_elements) -> None:
            elements = list(sel_elements or [])
            print(f"BarOrientation: {len(elements)} element(s) selected")
            if not elements:
                return

            mode_3d = int(self.build_ele.Mode3D.value) != 0
            attr_id = int(self.build_ele.AttributeID.value)
            tol = float(self.build_ele.Tolerance.value)

            groups = {HORIZONTAL: AllplanEleAdapter.BaseElementAdapterList(),
                      VERTICAL: AllplanEleAdapter.BaseElementAdapterList(),
                      DIAGONAL: AllplanEleAdapter.BaseElementAdapterList()}
            skipped = 0
            for ele in elements:
                pts = (_frank_bar_points(ele) or _model_3d_points(ele) or _placed_shape_points(ele)) if mode_3d else []
                if len(pts) < 2:
                    pts = _bar_points(ele)
                if len(pts) < 2:
                    print("BarOrientation: no usable points, skipped")
                    skipped += 1
                    continue
                value = classify(pts, mode_3d, tol)
                print(f"BarOrientation: {len(pts)} points -> {value}")
                groups[value].append(ele)

            done = {}
            for value, ele_list in groups.items():
                done[value] = len(ele_list)
                if len(ele_list):
                    _write_attribute(attr_id, value, ele_list)
                    self.counts[value] += len(ele_list)
                    print(f"BarOrientation: set {attr_id}={value} on {len(ele_list)} element(s)")

            self.build_ele.Summary.value = (
                f"H {self.counts[HORIZONTAL]}  V {self.counts[VERTICAL]}  "
                f"D {self.counts[DIAGONAL]}")

            if bool(self.build_ele.ShowSummary.value):
                msg = (f"Attribute {attr_id} set ({'3D' if mode_3d else 'Flat'} mode):\n"
                       f"Horizontal: {done[HORIZONTAL]}\nVertical: {done[VERTICAL]}\n"
                       f"Diagonal: {done[DIAGONAL]}")
                if skipped:
                    msg += f"\nSkipped (shape not readable): {skipped}"
                AllplanUtil.ShowMessageBox(msg, AllplanUtil.MB_OK)
