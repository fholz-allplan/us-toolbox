"""Allplan PythonPart launcher for the STL-to-STEP converter.

* ``create_preview`` returns a TextElement reading "STL to STEP converter" so
  Allplan uses it for the library thumbnail / preview instead of executing
  the full script.
* On real invocation, ``check_allplan_version`` runs the launch logic once:
  launches the exe if present, or prompts to download it.
"""

from __future__ import annotations

import ctypes
import subprocess
import threading
import time
import urllib.request
from pathlib import Path

import NemAll_Python_AllplanSettings as AllplanSettings

from BaseScriptObject import BaseScriptObject, BaseScriptObjectData
from CreateElementResult import CreateElementResult

try:
    import NemAll_Python_Geometry as AllplanGeo
    import NemAll_Python_BasisElements as AllplanBasisElements
    import NemAll_Python_BaseElements as AllplanBaseElements
    _GEOMETRY_AVAILABLE = True
except Exception:  # noqa: BLE001
    _GEOMETRY_AVAILABLE = False


DOWNLOAD_URL = (
    "https://media.githubusercontent.com/media/"
    "fholz-allplan/stl-to-step-converter/refs/heads/main/"
    "STL-to-STEP-convertor.exe?download=true"
)
EXE_NAME = "STl-to-STEP-convertor.exe"
DIALOG_TITLE = "STL to STEP Converter"
PREVIEW_TEXT = "STL to STEP"

# Win32 MessageBox constants (only used for the Yes/No download prompt).
_MB_YESNO = 0x00000004
_MB_ICONQUESTION = 0x00000020
_IDYES = 6

# Detach flags so the launched exe survives after Allplan closes.
_DETACHED_PROCESS = 0x00000008
_CREATE_NEW_PROCESS_GROUP = 0x00000200

_ran = False
_status_message = "Ready"
_download_lock = threading.Lock()
_download_thread: threading.Thread | None = None
_STALE_PART_SECONDS = 120


# ---------------------------------------------------------------------------
# Allplan entry points
# ---------------------------------------------------------------------------

def check_allplan_version(_build_ele, _version) -> bool:
    return True


def create_script_object(build_ele, script_object_data: BaseScriptObjectData):
    """Called by Allplan when the PythonPart is actually invoked (not during
    library preview — that path uses ``create_preview``). Runs the launch
    logic exactly once, then returns a script object to keep the palette
    alive for status display."""
    global _ran, _status_message
    if not _ran:
        _ran = True
        try:
            _status_message = _perform_launch()
        except Exception as exc:  # noqa: BLE001
            _status_message = f"Error: {exc}"
    _apply_status(build_ele)
    return _LauncherScriptObject(build_ele, script_object_data)


def create_preview(_build_ele, _doc) -> CreateElementResult:
    """Called by Allplan to generate the library preview. Returns only the
    'STL to STEP converter' text — no launch happens here."""
    com_prop = AllplanBaseElements.CommonProperties()
    com_prop.GetGlobalProperties()
    text_prop = AllplanBasisElements.TextProperties()
    model_ele_list = [AllplanBasisElements.TextElement(com_prop, text_prop, "STL to STEP", AllplanGeo.Point2D(0, 20))]

    return (model_ele_list, None, None)


def modify_element_property(build_ele, _name, _value) -> bool:
    _apply_status(build_ele)
    return True


class _LauncherScriptObject(BaseScriptObject):
    def __init__(self, build_ele, script_object_data: BaseScriptObjectData):
        super().__init__(script_object_data)
        self.build_ele = build_ele
        _apply_status(build_ele)

    def execute(self) -> CreateElementResult:
        _apply_status(self.build_ele)
        return CreateElementResult(elements=[])


# ---------------------------------------------------------------------------
# Preview geometry
# ---------------------------------------------------------------------------

def _preview_elements():
    if not _GEOMETRY_AVAILABLE:
        return []
    try:
        com_prop = AllplanBaseElements.CommonProperties()
        com_prop.GetGlobalProperties()

        text_props = AllplanBasisElements.TextProperties()
        text_props.Height = 100.0
        text_props.Width = 100.0

        origin = AllplanGeo.Point3D(0, 0, 0)
        return [
            AllplanBasisElements.TextElement(
                com_prop, text_props, PREVIEW_TEXT, origin
            )
        ]
    except Exception:  # noqa: BLE001
        return []


# ---------------------------------------------------------------------------
# Launch action
# ---------------------------------------------------------------------------

def _exe_path() -> Path:
    usr_root = Path(AllplanSettings.AllplanPaths.GetUsrPath())
    return usr_root / "PythonPartsScripts" / "USToolbox" / EXE_NAME


def _part_path() -> Path:
    target = _exe_path()
    return target.with_suffix(target.suffix + ".part")


def _perform_launch() -> str:
    exe = _exe_path()

    if exe.is_file():
        err = _launch_exe(exe)
        return err or "Launched"

    if _is_downloading():
        return "Downloading"

    prompt = (
        f"{EXE_NAME} was not found at:\n\n{exe}\n\n"
        "The download will start in the background. This can take a few "
        "minutes depending on your connection.\n\n"
        "Allplan will remain responsive during the download. Please run this "
        "command again in a few minutes to launch the converter.\n\n"
        "Start the download now?"
    )
    if not _confirm(prompt):
        return "Cancelled"

    _start_download(exe)
    return "Download started"


def _launch_exe(exe: Path) -> str:
    try:
        subprocess.Popen(
            [str(exe)],
            cwd=str(exe.parent),
            creationflags=_DETACHED_PROCESS | _CREATE_NEW_PROCESS_GROUP,
            close_fds=True,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        return ""
    except Exception as exc:  # noqa: BLE001
        return f"Launch failed: {exc}"


def _is_downloading() -> bool:
    part = _part_path()
    if not part.is_file():
        return False
    with _download_lock:
        if _download_thread is not None and _download_thread.is_alive():
            return True
    try:
        age = time.time() - part.stat().st_mtime
    except OSError:
        return False
    return age < _STALE_PART_SECONDS


def _start_download(target: Path) -> None:
    global _download_thread
    with _download_lock:
        if _download_thread is not None and _download_thread.is_alive():
            return
        thread = threading.Thread(
            target=_download_worker, args=(target,), daemon=True
        )
        _download_thread = thread
        thread.start()


def _download_worker(target: Path) -> None:
    tmp = target.with_suffix(target.suffix + ".part")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        req = urllib.request.Request(
            DOWNLOAD_URL, headers={"User-Agent": "Allplan-PythonPart"}
        )
        with urllib.request.urlopen(req) as response, tmp.open("wb") as out:
            while True:
                chunk = response.read(1 << 16)
                if not chunk:
                    break
                out.write(chunk)
        if target.exists():
            target.unlink()
        tmp.replace(target)
    except Exception:  # noqa: BLE001
        try:
            if tmp.exists():
                tmp.unlink()
        except Exception:
            pass


# ---------------------------------------------------------------------------
# UI helpers
# ---------------------------------------------------------------------------

def _confirm(message: str) -> bool:
    result = ctypes.windll.user32.MessageBoxW(
        0, message, DIALOG_TITLE, _MB_YESNO | _MB_ICONQUESTION
    )
    return result == _IDYES


def _apply_status(build_ele) -> None:
    try:
        build_ele.Status.value = _status_message
    except Exception:
        try:
            setattr(build_ele, "Status", _status_message)
        except Exception:
            pass
