""" Mark elements one by one.

Click architectural elements or 3D objects in the model one after another. Each clicked element
gets   <prefix><mark><suffix>   written to the attribute chosen in the palette, then the mark
counts up (1, 2, 3 ... / A, B, C ... / 01, 02 ... / A9, A10 ...). ESC ends the tool.
The number part of the mark is padded with zeros to the "minimum digits" (3 -> 001).

Prefix and suffix lists, the chosen attribute and the last used prefix / suffix are stored in
MarkElements.csv next to this file. The file is created with the defaults when it does not exist.
Edit the lists on the "Settings" page.
"""

from __future__ import annotations

import csv
import re

from pathlib import Path
from typing import TYPE_CHECKING, Any

import NemAll_Python_BaseElements as AllplanBaseEle
import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_IFW_ElementAdapter as AllplanEleAdapter
import NemAll_Python_IFW_Input as AllplanIFW
import NemAll_Python_Utility as AllplanUtil

from BaseScriptObject import BaseScriptObject, BaseScriptObjectData, ExecPaletteUpdateState
from CreateElementResult import CreateElementResult
from PreviewSymbols import PreviewSymbols
from Utils.TextReferencePointPosition import TextReferencePointPosition
from ScriptObjectInteractors.BaseScriptObjectInteractor import BaseScriptObjectInteractor
from ScriptObjectInteractors.OnCancelFunctionResult import OnCancelFunctionResult
from ScriptObjectInteractors.StartFunctionResult import StartFunctionResult

if TYPE_CHECKING:
    from __BuildingElementStubFiles.MarkElementsBuildingElement import \
        MarkElementsBuildingElement as BuildingElement  # type: ignore
else:
    from BuildingElement import BuildingElement

print('Load MarkElements.py')

CSV_FILE          = Path(__file__).with_name("MarkElements.csv")
NONE_ENTRY        = "(none)"
DEFAULT_PREFIXES  = ["W-", "FT-", "C-", "BT-", "AS", "LOC"]
DEFAULT_SUFFIXES  = ["A", "B", "C"]
DEFAULT_ATTRIBUTE = 507                                  # Name
SETTING_KEYS      = ("attribute", "prefix", "suffix")
LABEL_HEIGHT      = 50                                   # fixed on-screen size of the preview text
LABEL_COLOR       = 6
LABEL_REF_POS     = next((member for member in TextReferencePointPosition
                          if all(part in member.name.upper() for part in ("CENTER", "MIDDLE"))
                          or member.name.upper() in ("CENTER", "MIDDLE", "MID_CENTER", "CENTER_CENTER")),
                         list(TextReferencePointPosition)[0])

ADD_PREFIX_EVENT    = 1001
REMOVE_PREFIX_EVENT = 1002
ADD_SUFFIX_EVENT    = 1003
REMOVE_SUFFIX_EVENT = 1004

MODEL_GEO_TYPES = tuple(getattr(AllplanGeo, name) for name in
                        ("Polyhedron3D", "BRep3D", "Cylinder3D", "Cuboid3D", "Sphere3D", "Cone3D", "Ellipsoid3D")
                        if hasattr(AllplanGeo, name))


# ------------------------------------------------------------------ CSV lists and settings

def load_csv() -> tuple[list[str], list[str], dict[str, str]]:
    """ read prefixes, suffixes and last settings; create the file with the defaults when it is missing """

    defaults = {"attribute": str(DEFAULT_ATTRIBUTE)}

    if not CSV_FILE.exists():
        save_csv(DEFAULT_PREFIXES, DEFAULT_SUFFIXES, defaults)
        return list(DEFAULT_PREFIXES), list(DEFAULT_SUFFIXES), dict(defaults)

    prefixes: list[str] = []
    suffixes: list[str] = []
    settings: dict[str, str] = dict(defaults)

    try:
        with CSV_FILE.open("r", encoding="utf-8-sig", newline="") as file:
            for row in csv.reader(file):
                if len(row) < 2:
                    continue
                kind, value = row[0].strip().lower(), row[1].strip()
                if kind == "setting":
                    if len(row) >= 3 and value.lower() in SETTING_KEYS:
                        settings[value.lower()] = row[2].strip()
                    continue
                if not value:
                    continue
                if kind == "prefix" and value not in prefixes:
                    prefixes.append(value)
                elif kind == "suffix" and value not in suffixes:
                    suffixes.append(value)
    except OSError as ex:
        print(f"MarkElements: cannot read {CSV_FILE}: {ex}")
        return list(DEFAULT_PREFIXES), list(DEFAULT_SUFFIXES), dict(defaults)

    return prefixes, suffixes, settings


def save_csv(prefixes: list[str], suffixes: list[str], settings: dict[str, str]) -> bool:
    """ write lists (type,value) and settings (setting,key,value) """

    try:
        with CSV_FILE.open("w", encoding="utf-8", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["type", "value", "setting value"])
            writer.writerows(("prefix", value) for value in prefixes)
            writer.writerows(("suffix", value) for value in suffixes)
            writer.writerows(("setting", key, settings[key]) for key in SETTING_KEYS if key in settings)
        return True
    except OSError as ex:
        AllplanUtil.ShowMessageBox(f"Cannot save {CSV_FILE}:\n{ex}", AllplanUtil.MB_OK)
        return False


def combo_list(values: list[str]) -> str:
    return "|".join([NONE_ENTRY] + values)


# ------------------------------------------------------------------ mark counting

def _next_letters(text: str) -> str:
    """ A -> B, Z -> AA, AZ -> BA (keeps lower case) """

    base  = "a" if text.islower() else "A"
    chars = list(text.upper())
    index = len(chars) - 1

    while index >= 0:
        if chars[index] != "Z":
            chars[index] = chr(ord(chars[index]) + 1)
            break
        chars[index] = "A"
        index -= 1
    else:
        chars.insert(0, "A")

    result = "".join(chars)
    return result.lower() if base == "a" else result


def next_mark(mark: str) -> str:
    """ next value of the running mark: 1 -> 2, 09 -> 10, A -> B, Z -> AA, A9 -> A10, 1A -> 1B """

    mark = mark.strip()

    if not mark:
        return "1"

    if (match := re.search(r"(\d+)$", mark)) is not None:
        digits = match.group(1)
        return mark[:match.start()] + str(int(digits) + 1).zfill(len(digits))

    if (match := re.search(r"([A-Za-z]+)$", mark)) is not None:
        return mark[:match.start()] + _next_letters(match.group(1))

    return mark + "1"


def pad_mark(mark: str, min_digits: int) -> str:
    """ pad the trailing number with zeros to at least min_digits: 7 -> 007, A7 -> A007 """

    mark = mark.strip()
    if min_digits > 1 and (match := re.search(r"(\d+)$", mark)) is not None:
        return mark[:match.start()] + match.group(1).zfill(min_digits)
    return mark


def compose_mark(prefix: str, mark: str, suffix: str, min_digits: int = 1) -> str:
    prefix = "" if prefix == NONE_ENTRY else prefix
    suffix = "" if suffix == NONE_ENTRY else suffix
    return f"{prefix}{pad_mark(mark, min_digits)}{suffix}"


# ------------------------------------------------------------------ selection

def is_markable(ele: AllplanEleAdapter.BaseElementAdapter) -> bool:
    """ architectural elements and 3D objects; no labels, texts, 2D lines, ... """

    try:
        if ele.IsNull() or ele.IsLabelElement():
            return False
        if ele.Is3DElement():
            return True
        geo = ele.GetModelGeometry()
        return isinstance(geo, MODEL_GEO_TYPES)
    except Exception:                                   # pylint: disable=broad-except
        return False


def element_center(ele: AllplanEleAdapter.BaseElementAdapter) -> AllplanGeo.Point3D | None:
    """ center of the element bounding box, None when it cannot be determined """

    try:
        geo = ele.GetModelGeometry()
        for name in ("GetBoundingBox", "GetBoundingBox3D"):
            if hasattr(geo, name):
                box = getattr(geo, name)()
                low, high = box.GetMin(), box.GetMax()
                return AllplanGeo.Point3D((low.X + high.X) / 2, (low.Y + high.Y) / 2, (low.Z + high.Z) / 2)
    except Exception:                                   # pylint: disable=broad-except
        pass
    return None


class ClickSelectInteractor(BaseScriptObjectInteractor):
    """ one element per click, without taking over a pre-selection (that would repeat forever) """

    def __init__(self, prompt_msg: str, labels: list[tuple[str, AllplanGeo.Point3D]]):
        self.prompt_msg  = prompt_msg
        self.labels      = labels
        self.selected    = AllplanEleAdapter.BaseElementAdapter()
        self.click_pnt   = AllplanGeo.Point3D()
        self.coord_input : AllplanIFW.CoordinateInput | None = None
        self.sel_filter  = AllplanIFW.ElementSelectFilterSetting(AllplanIFW.SelectionQuery(is_markable))

    def start_input(self, coord_input: AllplanIFW.CoordinateInput) -> StartFunctionResult:
        self.coord_input = coord_input
        coord_input.InitFirstElementInput(AllplanIFW.InputStringConvert(self.prompt_msg))
        return StartFunctionResult.CONTINUE_INPUT

    def _draw_labels(self):
        """ temporary text symbols, only visible while the tool is active """

        if not self.labels or self.coord_input is None:
            return

        symbols = PreviewSymbols()
        for text, pnt in self.labels:
            symbols.add_text(text, pnt, LABEL_REF_POS, LABEL_HEIGHT, LABEL_COLOR, AllplanGeo.Angle())

        try:
            symbols.draw(AllplanGeo.Matrix3D(), self.coord_input.GetViewWorldProjection())
        except Exception as ex:                         # pylint: disable=broad-except
            print(f"MarkElements: label preview failed: {ex!r}")

    def on_preview_draw(self):
        self._draw_labels()

    def process_mouse_msg(self, mouse_msg: int, pnt: AllplanGeo.Point2D, msg_info: AllplanIFW.AddMsgInfo) -> bool:
        if self.coord_input is None:
            return True

        self.coord_input.SelectElement(mouse_msg, pnt, msg_info, True, False, False, self.sel_filter)

        sel_ele = self.coord_input.GetSelectedElement()

        if self.coord_input.IsMouseMove(mouse_msg):
            self._draw_labels()
            return True

        if sel_ele.IsNull():
            return True

        try:
            self.click_pnt = self.coord_input.GetInputPoint(mouse_msg, pnt, msg_info).GetPoint()
        except Exception:                               # pylint: disable=broad-except
            pass

        self.selected = sel_ele
        return False

    def on_cancel_function(self) -> OnCancelFunctionResult:
        return OnCancelFunctionResult.CANCEL_INPUT


# ------------------------------------------------------------------ framework entry points

def check_allplan_version(_build_ele: BuildingElement, _version: str) -> bool:
    return True


def create_script_object(build_ele: BuildingElement, script_object_data: BaseScriptObjectData) -> BaseScriptObject:
    return MarkElements(build_ele, script_object_data)


class MarkElements(BaseScriptObject):
    """ click elements one by one and write the running mark to an attribute """

    def __init__(self, build_ele: BuildingElement, script_object_data: BaseScriptObjectData):
        super().__init__(script_object_data)

        self.build_ele = build_ele
        self.labels: list[tuple[str, AllplanGeo.Point3D]] = []
        self.prefixes, self.suffixes, self.settings = load_csv()
        self._apply_settings()
        self._refresh_lists()

    # -------------------------------------------------------------- palette helpers

    def _value(self, name: str, default: Any) -> Any:
        prop = getattr(self.build_ele, name, None)
        return default if prop is None or prop.value is None else prop.value

    def _apply_settings(self):
        """ put the stored attribute and last prefix / suffix into the palette """

        try:
            attr_id = int(self.settings.get("attribute", DEFAULT_ATTRIBUTE))
        except ValueError:
            attr_id = DEFAULT_ATTRIBUTE
        self.build_ele.MarkAttribute.value = attr_id if attr_id > 0 else DEFAULT_ATTRIBUTE

        for name, key, values in (("Prefix", "prefix", self.prefixes), ("Suffix", "suffix", self.suffixes)):
            stored = self.settings.get(key, "")
            getattr(self.build_ele, name).value = stored if stored in values else NONE_ENTRY

    def _save(self) -> bool:
        prefix = str(self._value("Prefix", NONE_ENTRY))
        suffix = str(self._value("Suffix", NONE_ENTRY))
        self.settings["attribute"] = str(self._attribute_id())
        self.settings["prefix"]    = "" if prefix == NONE_ENTRY else prefix
        self.settings["suffix"]    = "" if suffix == NONE_ENTRY else suffix
        return save_csv(self.prefixes, self.suffixes, self.settings)

    def _refresh_lists(self):
        self.control_props_util.set_value_list("Prefix", combo_list(self.prefixes))
        self.control_props_util.set_value_list("Suffix", combo_list(self.suffixes))

        for name, values in (("Prefix", self.prefixes), ("Suffix", self.suffixes)):
            if str(self._value(name, NONE_ENTRY)) not in [NONE_ENTRY] + values:
                getattr(self.build_ele, name).value = NONE_ENTRY

        self.build_ele.PrefixListText.value = ",  ".join(self.prefixes) or NONE_ENTRY
        self.build_ele.SuffixListText.value = ",  ".join(self.suffixes) or NONE_ENTRY

    def _update_palette(self):
        if self.exec_palette_update is not None:
            self.exec_palette_update(ExecPaletteUpdateState.UPDATE)

    def _min_digits(self) -> int:
        try:
            return max(1, int(self._value("MinDigits", 1)))
        except (TypeError, ValueError):
            return 1

    def _current_mark(self) -> str:
        return compose_mark(str(self._value("Prefix", NONE_ENTRY)),
                            str(self._value("FirstMark", "1")),
                            str(self._value("Suffix", NONE_ENTRY)),
                            self._min_digits())

    def _attribute_id(self) -> int:
        value = self._value("MarkAttribute", 0)
        try:
            return int(getattr(value, "attribute_id", value) or 0)
        except (TypeError, ValueError):
            return 0

    # -------------------------------------------------------------- framework

    def execute(self) -> CreateElementResult:
        """ nothing is created, only attributes are changed """

        return CreateElementResult()

    def _show_labels(self) -> bool:
        try:
            return int(self._value("ShowLabels", 1)) != 0
        except (TypeError, ValueError):
            return True

    def start_input(self):
        self.script_object_interactor = ClickSelectInteractor(
            f"Click element to mark as {self._current_mark()}  (ESC ends)", self.labels)

    def _restart_input(self):
        self.start_input()
        if self.script_object_interactor is not None:
            self.script_object_interactor.start_input(self.coord_input)

    def start_next_input(self):
        interactor = self.script_object_interactor
        selected   = interactor.selected if isinstance(interactor, ClickSelectInteractor) else None

        if selected is not None and not selected.IsNull():
            mark = self._current_mark()
            if self._mark(selected):
                if self._show_labels():
                    self.labels.append((mark, element_center(selected) or interactor.click_pnt))
                self.build_ele.FirstMark.value = next_mark(str(self._value("FirstMark", "1")))
                self._update_palette()

        self.start_input()

    def modify_element_property(self, name: str, value: Any) -> bool:
        if name == "ShowLabels":
            if not self._show_labels():
                self.labels.clear()
            return False
        if name in ("Prefix", "Suffix", "MarkAttribute"):
            self._save()
        if name in ("Prefix", "Suffix", "FirstMark", "MinDigits"):
            self._restart_input()
        return False

    def on_control_event(self, event_id: int) -> bool:
        if event_id in (ADD_PREFIX_EVENT, REMOVE_PREFIX_EVENT):
            changed = self._edit_list(self.prefixes, "NewPrefix", event_id == ADD_PREFIX_EVENT)
        elif event_id in (ADD_SUFFIX_EVENT, REMOVE_SUFFIX_EVENT):
            changed = self._edit_list(self.suffixes, "NewSuffix", event_id == ADD_SUFFIX_EVENT)
        else:
            return False

        if changed:
            self._refresh_lists()
            self._save()
            self._restart_input()

        return True

    def on_cancel_function(self) -> OnCancelFunctionResult:
        self._save()
        self.labels.clear()
        self.script_object_interactor = None
        return OnCancelFunctionResult.CANCEL_INPUT

    # -------------------------------------------------------------- work

    def _edit_list(self, values: list[str], entry_name: str, add: bool) -> bool:
        entry = str(self._value(entry_name, "")).strip()

        if not entry or entry == NONE_ENTRY or "|" in entry:
            AllplanUtil.ShowMessageBox("Enter a value first (the | character is not allowed).", AllplanUtil.MB_OK)
            return False

        if add:
            if entry in values:
                return False
            values.append(entry)
        else:
            if entry not in values:
                AllplanUtil.ShowMessageBox(f"'{entry}' is not in the list.", AllplanUtil.MB_OK)
                return False
            values.remove(entry)

        getattr(self.build_ele, entry_name).value = ""
        return True

    def _mark(self, ele: AllplanEleAdapter.BaseElementAdapter) -> bool:
        attr_id = self._attribute_id()

        if attr_id <= 0:
            AllplanUtil.ShowMessageBox("Choose the attribute for the mark in the palette first.", AllplanUtil.MB_OK)
            return False

        mark      = self._current_mark()
        ele_list  = AllplanEleAdapter.BaseElementAdapterList([ele])
        undo      = AllplanIFW.UndoRedoService(self.document, True, True, True)
        candidates: list[Any] = [mark]

        for convert in (int, float):                    # numeric attributes need a number
            try:
                candidates.append(convert(mark))
                break
            except ValueError:
                pass

        written = False

        for value in candidates:
            try:
                AllplanBaseEle.ElementsAttributeService.ChangeAttributes([(attr_id, value)], ele_list)
                written = True
                break
            except Exception as ex:                     # pylint: disable=broad-except
                print(f"MarkElements: writing {value!r} to attribute {attr_id} failed: {ex!r}")

        try:
            undo.CollectElementsForMultipleTransactions()
            undo.CreateUndoStep()
        except Exception as ex:                         # pylint: disable=broad-except
            print(f"MarkElements: undo step failed: {ex!r}")

        if not written:
            AllplanUtil.ShowMessageBox(f"'{mark}' could not be written to attribute {attr_id}.\n"
                                       "Check that the attribute is a text attribute.", AllplanUtil.MB_OK)

        return written
