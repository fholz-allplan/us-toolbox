""" US Toolbox reactor settings

    Installs AllplanEventHooks.py / AllplanEventHooks.ini into Std\\PythonPartsScripts and edits
    the options in AllplanEventHooks.ini. The source files are taken from the folder of this script.
"""

from __future__ import annotations

import filecmp
import os
import re
import shutil

import NemAll_Python_AllplanSettings as AllplanSettings
import NemAll_Python_Utility as AllplanUtil

from BaseScriptObject import BaseScriptObject, BaseScriptObjectData
from BuildingElement import BuildingElement
from CreateElementResult import CreateElementResult
from ScriptObjectInteractors.OnCancelFunctionResult import OnCancelFunctionResult


HOOKS_PY      = "AllplanEventHooks.py"
HOOKS_INI     = "AllplanEventHooks.ini"
HOOKS_BACKUP  = "AllplanEventHooks-backup.py"
SAVE_EVENT_ID = 1001

BAR_MODES = {2: "2D", 3: "3D"}

# (palette parameter, ini section, ini key, kind)
OPTION_MAP = (
    ("LogEnabled",          "Logging",      "enabled",            "bool"),
    ("LogCreated",          "Logging",      "created",            "bool"),
    ("LogModified",         "Logging",      "modified",           "bool"),
    ("LogRestored",         "Logging",      "restored",           "bool"),
    ("LogDeleted",          "Logging",      "deleted",            "bool"),
    ("LogMoved",            "Logging",      "moved",              "bool"),
    ("LogSessionEvents",    "Logging",      "session_events",     "bool"),
    ("LogErrors",           "Logging",      "errors",             "bool"),
    ("LogErrorDetailsFile", "Logging",      "error_details_file", "bool"),
    ("LogDetectCreated",    "Logging",      "detect_created",     "bool"),
    ("ColTime",             "LogColumns",   "time",               "bool"),
    ("ColGuid",             "LogColumns",   "guid",               "bool"),
    ("ColName",             "LogColumns",   "name",               "bool"),
    ("ColDrawingFile",      "LogColumns",   "drawing_file",       "bool"),
    ("ColAllplanTimestamp", "LogColumns",   "allplan_timestamp",  "bool"),
    ("ColAction",           "LogColumns",   "action",             "bool"),
    ("ColUser",             "LogColumns",   "user",               "bool"),
    ("ColFileType",         "LogColumns",   "file_type",          "bool"),
    ("ColMachine",          "LogColumns",   "machine",            "bool"),
    ("BarEnabled",          "BarDirection", "enabled",            "bool"),
    ("BarMode",             "BarDirection", "mode",               "mode"),
    ("BarAttributeId",      "BarDirection", "attribute_id",       "int"),
    ("BarTolerance",        "BarDirection", "tolerance",          "float"),
)

_TRUE  = {"1", "yes", "true", "on"}
_FALSE = {"0", "no", "false", "off"}


def check_allplan_version(_build_ele: BuildingElement,
                          _version  : str) -> bool:
    """ Check the current Allplan version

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

    return ReactorSettings(build_ele, script_object_data)


# ------------------------------------------------------------------ ini helpers (no Allplan dependency)

_SECTION_RE = re.compile(r"^\s*\[([^\]]+)\]")
_KEY_RE     = re.compile(r"^(\s*)([^;#=\s][^=]*?)(\s*=\s*)([^;#\r\n]*?)(\s*(?:[;#].*)?)$")


def read_ini_values(lines: list[str]) -> dict[tuple[str, str], str]:
    """ Read the key values of an ini file, keyed by (section, key) in lower case

    Args:
        lines: lines of the ini file

    Returns:
        values
    """

    values  = {}
    section = ""
    for line in lines:
        if (match := _SECTION_RE.match(line)):
            section = match.group(1).strip().lower()
        elif (match := _KEY_RE.match(line.rstrip("\r\n"))):
            values[(section, match.group(2).strip().lower())] = match.group(4).strip()
    return values


def update_ini_lines(lines: list[str], new_values: dict[tuple[str, str], str]) -> list[str]:
    """ Set values in the ini lines, keeping comments, order and unknown keys.
        Missing keys are added at the end of their section, missing sections at the end of the file.

    Args:
        lines:      lines of the ini file (with line endings)
        new_values: values keyed by (section, key) with the original case

    Returns:
        updated lines
    """

    pending = {(sec.lower(), key.lower()): (sec, key, val) for (sec, key), val in new_values.items()}
    result  = list[str]()
    section = ""

    def flush_section(sec_lower: str):
        missing = [item for (sec, _), item in pending.items() if sec == sec_lower]
        if not missing:
            return
        insert_at = len(result)
        while insert_at > 0 and not result[insert_at - 1].strip():
            insert_at -= 1
        new_lines = [f"{key} = {val}\n" for _, key, val in missing]
        result[insert_at:insert_at] = new_lines
        for _, key, _ in missing:
            del pending[(sec_lower, key.lower())]

    for line in lines:
        if (match := _SECTION_RE.match(line)):
            flush_section(section)
            section = match.group(1).strip().lower()
            result.append(line)
            continue

        ending = line[len(line.rstrip("\r\n")):]
        if (match := _KEY_RE.match(line.rstrip("\r\n"))) and \
           (section, match.group(2).strip().lower()) in pending:
            _, _, val = pending.pop((section, match.group(2).strip().lower()))
            line = f"{match.group(1)}{match.group(2)}{match.group(3)}{val}{match.group(5)}{ending or chr(10)}"
        result.append(line)

    flush_section(section)

    if result and not result[-1].endswith("\n"):
        result[-1] += "\n"

    sections = dict.fromkeys(sec for sec, _, _ in pending.values())
    for sec in sections:
        result.append(f"\n[{sec}]\n")
        result.extend(f"{key} = {val}\n" for s, key, val in pending.values() if s == sec)

    return result


def parse_bool(raw: str) -> bool | None:
    """ Parse a configparser style boolean, None when invalid """

    raw = raw.strip().lower()
    return True if raw in _TRUE else False if raw in _FALSE else None


# ------------------------------------------------------------------ script object

class ReactorSettings(BaseScriptObject):
    """ Palette for enabling and configuring the US Toolbox reactors (Allplan event hooks)
    """

    def __init__(self,
                 build_ele         : BuildingElement,
                 script_object_data: BaseScriptObjectData):
        """ Initialization

        Args:
            build_ele:          building element with the parameter properties
            script_object_data: script object data
        """

        super().__init__(script_object_data)

        self.build_ele  = build_ele
        self.source_dir = os.path.dirname(os.path.abspath(__file__))
        self.target_dir = os.path.join(AllplanSettings.AllplanPaths.GetStdPath(), "PythonPartsScripts")
        self.target_ini = os.path.join(self.target_dir, HOOKS_INI)

        if not self._install_hooks():
            self.coord_input.CancelInput()
            return

        self._load_palette_from_ini()


    def _install_hooks(self) -> bool:
        """ Make sure the US Toolbox hooks are in Std\\PythonPartsScripts

        Returns:
            True when the hooks are installed, False when the PythonPart should be closed
        """

        source_py  = os.path.join(self.source_dir, HOOKS_PY)
        source_ini = os.path.join(self.source_dir, HOOKS_INI)
        target_py  = os.path.join(self.target_dir, HOOKS_PY)

        if os.path.normcase(os.path.abspath(self.source_dir)) == os.path.normcase(os.path.abspath(self.target_dir)):
            return True

        if not os.path.isfile(source_py) or not os.path.isfile(source_ini):
            AllplanUtil.ShowMessageBox(f"{HOOKS_PY} and {HOOKS_INI} were not found in\n{self.source_dir}",
                                       AllplanUtil.MB_OK)
            return False

        try:
            os.makedirs(self.target_dir, exist_ok = True)

            if not os.path.isfile(target_py):
                shutil.copy2(source_py, target_py)

            elif not filecmp.cmp(source_py, target_py, shallow = False):
                msg = (f"{target_py}\n\nis different from the US Toolbox version. This file must be overridden "
                       f"to use the US Toolbox reactors.\n\nA backup will be saved as {HOOKS_BACKUP}.\n\n"
                       "Overwrite the file?")

                if AllplanUtil.ShowMessageBox(msg, AllplanUtil.MB_YESNO) != AllplanUtil.IDYES:
                    return False

                shutil.copy2(target_py, os.path.join(self.target_dir, HOOKS_BACKUP))
                shutil.copy2(source_py, target_py)

                AllplanUtil.ShowMessageBox(f"{HOOKS_PY} was replaced. Restart Allplan to load the new reactors.",
                                           AllplanUtil.MB_OK)

            # an existing ini keeps its settings; missing options are added on save
            if not os.path.isfile(self.target_ini):
                shutil.copy2(source_ini, self.target_ini)

        except OSError as err:
            AllplanUtil.ShowMessageBox(f"The reactor files could not be installed in\n{self.target_dir}\n\n{err}",
                                       AllplanUtil.MB_OK)
            return False

        return True


    def _read_ini_lines(self) -> list[str]:
        with open(self.target_ini, encoding = "utf-8") as file:
            return file.readlines()


    def _load_palette_from_ini(self):
        """ Set the palette values from the ini file; invalid or missing values keep the palette defaults
        """

        try:
            values = read_ini_values(self._read_ini_lines())
        except (OSError, UnicodeDecodeError):
            return

        for param_name, section, key, kind in OPTION_MAP:
            if (raw := values.get((section.lower(), key))) is None:
                continue

            prop = getattr(self.build_ele, param_name)
            try:
                if kind == "bool":
                    if (flag := parse_bool(raw)) is not None:
                        prop.value = flag
                elif kind == "mode":
                    prop.value = 2 if raw.strip().upper() == "2D" else 3
                elif kind == "int":
                    prop.value = int(raw)
                else:
                    prop.value = float(raw)
            except ValueError:
                pass


    def _save_palette_to_ini(self):
        """ Write the palette values to the ini file
        """

        new_values = {}
        for param_name, section, key, kind in OPTION_MAP:
            value = getattr(self.build_ele, param_name).value
            if kind == "bool":
                text = "true" if value else "false"
            elif kind == "mode":
                text = BAR_MODES.get(int(value), "3D")
            elif kind == "int":
                text = str(int(value))
            else:
                text = str(round(float(value), 4))
            new_values[(section, key)] = text

        try:
            lines = self._read_ini_lines() if os.path.isfile(self.target_ini) else []
            lines = update_ini_lines(lines, new_values)

            temp_path = self.target_ini + ".tmp"
            with open(temp_path, "w", encoding = "utf-8", newline = "") as file:
                file.writelines(lines)
            os.replace(temp_path, self.target_ini)

        except (OSError, UnicodeDecodeError) as err:
            AllplanUtil.ShowMessageBox(f"The settings could not be saved to\n{self.target_ini}\n\n{err}",
                                       AllplanUtil.MB_OK)
            return

        AllplanUtil.ShowMessageBox(f"Settings saved to\n{self.target_ini}", AllplanUtil.MB_OK)


    def execute(self) -> CreateElementResult:
        """ Nothing is created, the palette only edits the reactor settings

        Returns:
            empty result
        """

        return CreateElementResult()


    def on_control_event(self, event_id: int) -> bool:
        """ Handle the save button

        Args:
            event_id: event id of the button

        Returns:
            True to update the palette
        """

        if event_id == SAVE_EVENT_ID:
            self._save_palette_to_ini()

        return True


    def on_cancel_function(self) -> OnCancelFunctionResult:
        """ Close the PythonPart on ESC

        Returns:
            cancel input
        """

        return OnCancelFunctionResult.CANCEL_INPUT
