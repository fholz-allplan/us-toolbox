""" implementation of the hooks for the Allplan events to log elements modifications
    and to set the bar direction attribute on created / modified reinforcement bars

    The options are read from AllplanEventHooks.ini next to this script. The file is checked
    on every event, so changes take effect without restarting Allplan.
"""

from typing import Any, Sequence, Tuple

import configparser
import os
import sys
import types
import time
import getpass
import datetime
import platform
import traceback

import NemAll_Python_AllplanSettings as AllplanSettings
import NemAll_Python_BaseElements as AllplanBaseEle
import NemAll_Python_IFW_ElementAdapter as AllplanEleAdapter

""" Constants for logging
"""
USERNAME     = getpass.getuser()
MACHINE_NAME = platform.node()
LOG_DIR = os.path.join(AllplanSettings.AllplanPaths.GetCurPrjPath(), "ElementsModificationsJournal")
if not os.path.exists(LOG_DIR):
    os.makedirs(LOG_DIR)
TEMP_LOG_PATH  = os.path.join(LOG_DIR, f"{USERNAME}JournalTemp.txt")
FINAL_LOG_PATH = os.path.join(LOG_DIR, f"{USERNAME}Journal.txt")
ERROR_LOG_PATH = os.path.join(LOG_DIR, f"{USERNAME}JournalErrors.txt")

CREATED  = "Created"
MODIFIED = "Modified"
RESTORED = "Restored"
DELETED  = "Deleted"
MOVED    = "Moved"

# Kept in sys.modules so the state survives a reload of this script.
#   known_uuids  : UUIDs existing in the loaded drawing files (None = no snapshot yet)
#   deleted_uuids: UUIDs deleted in this session, to detect an undo of a deletion
_JOURNAL_STATE = sys.modules.setdefault("_journal_hook_state", types.ModuleType("_journal_hook_state"))
if not hasattr(_JOURNAL_STATE, "known_uuids"):
    _JOURNAL_STATE.known_uuids   = None
    _JOURNAL_STATE.deleted_uuids = set()
if not hasattr(_JOURNAL_STATE, "snapshot_failed"):
    _JOURNAL_STATE.snapshot_failed = False


""" Options
"""

OPTIONS_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "AllplanEventHooks.ini")

# Column order of the journal lines
LOG_COLUMNS = ("time", "guid", "name", "drawing_file", "allplan_timestamp", "action", "user", "file_type", "machine")

# Used for missing or invalid values in the options file
DEFAULT_OPTIONS = {
    "BarDirection": {"enabled": "true", "mode": "3D", "attribute_id": "501", "tolerance": "6.35"},
    "Logging"     : {"enabled": "true", "created": "true", "modified": "true", "restored": "true",
                     "deleted": "true", "moved": "true", "session_events": "true", "errors": "true",
                     "error_details_file": "true", "detect_created": "true"},
    "LogColumns"  : {column: ("false" if column == "machine" else "true") for column in LOG_COLUMNS},
}

# Kept in sys.modules so the parsed options survive a reload of this script.
#   options     : parsed options, mtime: modification time of the options file when parsed
#   header_key  : (journal path, columns) of the last written column header
_OPTIONS_STATE = sys.modules.setdefault("_event_hooks_options_state", types.ModuleType("_event_hooks_options_state"))
if not hasattr(_OPTIONS_STATE, "options"):
    _OPTIONS_STATE.options    = None
    _OPTIONS_STATE.mtime      = None
    _OPTIONS_STATE.header_key = None


def _parse_options(parser: configparser.ConfigParser, problems: list[str]) -> types.SimpleNamespace:
    def value(section: str, key: str, convert):
        raw = parser.get(section, key, fallback=DEFAULT_OPTIONS[section][key])
        try:
            return convert(raw)
        except ValueError:
            problems.append(f"[{section}] {key} = {raw}")
            return convert(DEFAULT_OPTIONS[section][key])

    def boolean(raw: str) -> bool:
        if raw.strip().lower() not in parser.BOOLEAN_STATES:
            raise ValueError(raw)
        return parser.BOOLEAN_STATES[raw.strip().lower()]

    def mode(raw: str) -> str:
        if raw.strip().upper() not in ("2D", "3D"):
            raise ValueError(raw)
        return raw.strip().upper()

    log = lambda key: value("Logging", key, boolean)     # pylint: disable=unnecessary-lambda-assignment
    return types.SimpleNamespace(
        bar_enabled        = value("BarDirection", "enabled", boolean),
        bar_mode_3d        = value("BarDirection", "mode", mode) == "3D",
        bar_attribute_id   = value("BarDirection", "attribute_id", int),
        bar_tolerance      = value("BarDirection", "tolerance", float),
        log_enabled        = log("enabled"),
        log_actions        = {CREATED: log("created"), MODIFIED: log("modified"), RESTORED: log("restored"),
                              DELETED: log("deleted"), MOVED: log("moved")},
        session_events     = log("session_events"),
        errors             = log("errors"),
        error_details_file = log("error_details_file"),
        detect_created     = log("detect_created"),
        columns            = tuple(column for column in LOG_COLUMNS if value("LogColumns", column, boolean)))


def get_options() -> types.SimpleNamespace:
    """Returns the options, re-read only when the options file has changed. A missing file or
       invalid values fall back to the defaults.
    """
    try:
        mtime = os.path.getmtime(OPTIONS_PATH)
    except OSError:
        mtime = None
    if _OPTIONS_STATE.options is not None and _OPTIONS_STATE.mtime == mtime:
        return _OPTIONS_STATE.options

    problems: list[str] = []
    parser = configparser.ConfigParser(inline_comment_prefixes=(";", "#"))
    parser.read_dict(DEFAULT_OPTIONS)
    if mtime is not None:
        try:
            parser.read(OPTIONS_PATH, encoding="utf-8")
        except configparser.Error as err:
            problems.append(str(err).replace("\n", " "))
            parser = configparser.ConfigParser()
            parser.read_dict(DEFAULT_OPTIONS)
    options = _parse_options(parser, problems)

    old_options = _OPTIONS_STATE.options
    if old_options is not None and old_options.columns != options.columns:
        # write the pending lines with the old columns before the new column header
        flush_temp_log_to_final(old_options)

    _OPTIONS_STATE.options = options
    _OPTIONS_STATE.mtime   = mtime
    if old_options is not None:
        log_session_event("OptionsReload", f"file={OPTIONS_PATH}")
    if problems:
        log_error("options file", ValueError("invalid values, defaults used: " + "; ".join(problems)))
    return options


""" Utility functions for file-based logging
"""


def update_path_constants():
    """Updates the path constants for logging based on the current project path.
    Args:
        None
    """
    global LOG_DIR, TEMP_LOG_PATH, FINAL_LOG_PATH, ERROR_LOG_PATH
    LOG_DIR = os.path.join(AllplanSettings.AllplanPaths.GetCurPrjPath(), "ElementsModificationsJournal")
    if not os.path.exists(LOG_DIR):
        os.makedirs(LOG_DIR)
    TEMP_LOG_PATH  = os.path.join(LOG_DIR, f"{USERNAME}JournalTemp.txt")
    FINAL_LOG_PATH = os.path.join(LOG_DIR, f"{USERNAME}Journal.txt")
    ERROR_LOG_PATH = os.path.join(LOG_DIR, f"{USERNAME}JournalErrors.txt")


def log_time() -> str:
    """Returns the current local time with UTC offset for the log entries."""
    return datetime.datetime.now().astimezone().isoformat(sep=" ", timespec="seconds")


def _uuid(elem) -> str:
    return str(elem.GetModelElementUUID())


def _format_line(options: types.SimpleNamespace, values: dict) -> str:
    return " | ".join(str(values[column]) for column in options.columns) + "\n"


def _element_line(options: types.SimpleNamespace, now: str, elem, action: str, timestamp: int | None = None) -> str:
    return _format_line(options, {
        "time"             : now,
        "guid"             : _uuid(elem),
        "name"             : elem.GetDisplayName(),
        "drawing_file"     : elem.GetDrawingfileNumber(),
        "allplan_timestamp": elem.GetTimeStamp() if timestamp is None else timestamp,
        "action"           : action,
        "user"             : USERNAME,
        "file_type"        : "Layout" if elem.IsLayout() else "Drawing",
        "machine"          : MACHINE_NAME})


def _ensure_column_header(options: types.SimpleNamespace, final_file):
    """Writes "# Columns: ..." to the journal when the columns differ from the last header."""
    header_key = (FINAL_LOG_PATH, options.columns)
    if _OPTIONS_STATE.header_key != header_key:
        final_file.write(f"# Columns: {' | '.join(options.columns)}\n")
        _OPTIONS_STATE.header_key = header_key


def log_elements(elements_with_action, timestamp: int | None = None):
    """Logs elements to the temporary file, depending on the options.
    Args:
        elements_with_action: List of (element, action) tuples.
        timestamp:            Timestamp for all entries, None = element time stamp.
    """
    options = get_options()
    if not options.log_enabled or not options.columns:
        return
    elements_with_action = [(elem, action) for elem, action in elements_with_action
                            if options.log_actions.get(action, True)]
    if not elements_with_action:
        return

    now = log_time()
    with open(TEMP_LOG_PATH, "a", encoding="utf-8") as f:
        for elem, action in elements_with_action:
            f.write(_element_line(options, now, elem, action, timestamp))


def log_deleted(elements, timestamp):
    """Logs a list of deleted elements to the temporary file.
    Args:
        elements: List of elements that were deleted.
        timestamp: The timestamp to use for all deletions.
    """
    log_elements([(elem, DELETED) for elem in elements], timestamp)


def log_moved(elements):
    """Logs a list of moved elements to the temporary file.
    Args:
        elements: List of elements that were moved.
    """
    log_elements([(elem, MOVED) for elem in elements])


def _write_session_line(options: types.SimpleNamespace, event: str, details: str):
    if not options.log_enabled or not options.columns:
        return
    line = _format_line(options, {
        "time"             : log_time(),
        "guid"             : "-",
        "name"             : details,
        "drawing_file"     : "-",
        "allplan_timestamp": create_allplan_timestamp(),
        "action"           : event,
        "user"             : USERNAME,
        "file_type"        : "Session",
        "machine"          : MACHINE_NAME})
    with open(FINAL_LOG_PATH, "a", encoding="utf-8") as f:
        _ensure_column_header(options, f)
        f.write(line)


def log_session_event(event: str, details: str = ""):
    """Writes a session event directly to the final log, so it is kept even if Allplan crashes.
       Same columns as the element entries: the UUID and file number columns are "-".
    Args:
        event:   Event name, e.g. "AllplanStart".
        details: Additional information.
    """
    options = get_options()
    if options.session_events:
        _write_session_line(options, event, details)


def log_error(context: str, err: BaseException):
    """Logs an exception: one line in the final log, the full traceback in the error log.
       Never raises, so a logging problem cannot break Allplan.
    Args:
        context: Where the error occurred.
        err:     The exception.
    """
    message = f"{context}: {type(err).__name__}: {err}".replace("\n", " ").replace("|", "/")
    print(f"AllplanEventHooks: {message}")
    try:
        options = _OPTIONS_STATE.options or get_options()
        if not options.log_enabled:
            return
        if options.errors:
            _write_session_line(options, "Error", message)
        if options.error_details_file:
            with open(ERROR_LOG_PATH, "a", encoding="utf-8") as f:
                f.write(f"--- {log_time()} | {USERNAME} | {MACHINE_NAME} | {context} ---\n")
                f.write("".join(traceback.format_exception(type(err), err, err.__traceback__)))
    except Exception:   # pylint: disable=broad-except
        pass


def clear_temp_log():
    """Clears the temporary log file.
    """
    if os.path.exists(TEMP_LOG_PATH):
        open(TEMP_LOG_PATH, "w", encoding="utf-8").close()


def flush_temp_log_to_final(options: types.SimpleNamespace | None = None):
    """Reads the temporary log and appends its contents to the final log, then clears the temp log.
    Args:
        options: Options the temporary lines were written with, None = current options.
    """
    if os.path.exists(TEMP_LOG_PATH):
        options = options or get_options()
        with open(TEMP_LOG_PATH, "r", encoding="utf-8") as temp_file:
            entries = temp_file.read()
        if entries:
            with open(FINAL_LOG_PATH, "a", encoding="utf-8") as final_file:
                _ensure_column_header(options, final_file)
                final_file.write(f"--- Event Log Flush {log_time()} ---\n")
                final_file.write(entries)
        # Clear temp log
        clear_temp_log()


def create_allplan_timestamp() -> int:
    """
    Creates an Allplan FILETIME-based timestamp (UINT64) from a Python datetime in UTC.
    If no datetime is provided, uses the current UTC time.
    """
    dt = datetime.datetime.utcnow().replace(tzinfo=datetime.timezone.utc)

    # FILETIME epoch: January 1, 1601 (UTC)
    FILETIME_EPOCH = datetime.datetime(1601, 1, 1, tzinfo=datetime.timezone.utc)
    delta = dt - FILETIME_EPOCH

    # FILETIME is in 100-nanosecond intervals
    filetime = int(delta.total_seconds() * 10_000_000)
    return filetime


""" Session information
"""


def project_info() -> str:
    """Returns project name, host and path of the current project."""
    try:
        name, host = AllplanBaseEle.ProjectService.GetCurrentProjectNameAndHost()
    except Exception:   # pylint: disable=broad-except
        name, host = "?", "?"
    return f"project={name}; host={host}; path={AllplanSettings.AllplanPaths.GetCurPrjPath()}"


def drawing_files_info() -> str:
    """Returns the active file and the loaded drawing files (F = foreground, A = active background,
       P = passive background).
    """
    state_codes = {AllplanBaseEle.DrawingFileLoadState.ActiveForeground : "F",
                   AllplanBaseEle.DrawingFileLoadState.ActiveBackground : "A",
                   AllplanBaseEle.DrawingFileLoadState.PassiveBackground: "P"}
    try:
        active = AllplanBaseEle.DrawingFileService.GetActiveFileNumber()
        files  = ",".join(f"{nr}{state_codes.get(state, '?')}"
                          for nr, state in sorted(AllplanBaseEle.DrawingFileService().GetFileState(),
                                                  key=lambda item: item[0]))
        return f"activeFile={active}; files={files}"
    except Exception as err:    # pylint: disable=broad-except
        return f"files=? ({err})"


def start_info() -> str:
    """Returns Allplan version, machine and process information."""
    try:
        version = AllplanSettings.AllplanVersion.Version()
    except Exception:   # pylint: disable=broad-except
        version = "?"
    return f"allplan={version}; machine={MACHINE_NAME}; pid={os.getpid()}; {project_info()}"


""" Created / modified classification
"""


def reset_element_snapshot():
    """Forgets the known element UUIDs, e.g. after a drawing file or project load."""
    _JOURNAL_STATE.known_uuids   = None
    _JOURNAL_STATE.deleted_uuids = set()


def snapshot_after_load(doc: AllplanEleAdapter.DocumentAdapter | None) -> str:
    """Resets the tracking after a load and takes the snapshot if the document is known.
    Args:
        doc: The document adapter object or None.
    Returns:
        Details for the session event
    """
    reset_element_snapshot()
    _JOURNAL_STATE.snapshot_failed = False
    options = get_options()
    if doc is None or not options.log_enabled or not options.detect_created:
        return ""
    try:
        return f"; uuids={take_element_snapshot(doc)}"
    except Exception as err:    # pylint: disable=broad-except
        _JOURNAL_STATE.snapshot_failed = True
        log_error("element snapshot, Created detection off until next load", err)
        return "; uuids=failed"


def take_element_snapshot(doc: AllplanEleAdapter.DocumentAdapter) -> int:
    """Stores the UUIDs of all elements (incl. child elements) of the loaded drawing files.
    Args:
        doc: The document adapter object.
    Returns:
        Number of UUIDs
    """
    known: set[str] = set()
    # The runtime signature is SelectAllElements(doc), the stub's second parameter doesn't exist
    stack = list(AllplanBaseEle.ElementsSelectService.SelectAllElements(doc))
    while stack:
        elem = stack.pop()
        uuid = _uuid(elem)
        if uuid in known:
            continue
        known.add(uuid)
        try:
            stack.extend(AllplanEleAdapter.BaseElementAdapterChildElementsService.GetChildElements(elem, True))
        except Exception:   # pylint: disable=broad-except
            pass
    _JOURNAL_STATE.known_uuids = known
    return len(known)


def classify_and_track(doc: AllplanEleAdapter.DocumentAdapter,
                       modified_elements: AllplanEleAdapter.BaseElementAdapterList,
                       deleted_elements: AllplanEleAdapter.BaseElementAdapterList) -> list:
    """Classifies the modified elements as created, modified or restored (undo of a deletion)
       and updates the known UUIDs.
       Without a snapshot (first update after a load) all elements are classified as modified
       and the snapshot is taken.
    Args:
        doc: The document adapter object.
        modified_elements: List of modified element adapters.
        deleted_elements: List of deleted element adapters.
    Returns:
        List of (element, action) tuples
    """
    deleted_now  = {_uuid(elem) for elem in deleted_elements}
    modified_now = {_uuid(elem) for elem in modified_elements}

    if _JOURNAL_STATE.known_uuids is None:
        start = time.perf_counter()
        count = take_element_snapshot(doc)
        log_session_event("ElementSnapshot",
                          f"uuids={count}; seconds={time.perf_counter() - start:.2f}; "
                          "first update after load is logged as Modified")
        _JOURNAL_STATE.known_uuids   -= deleted_now - modified_now
        _JOURNAL_STATE.deleted_uuids |= deleted_now - modified_now
        return [(elem, MODIFIED) for elem in modified_elements]

    known   = _JOURNAL_STATE.known_uuids
    deleted = _JOURNAL_STATE.deleted_uuids
    result  = []

    for elem in modified_elements:
        uuid = _uuid(elem)
        # Allplan reports a modification partly as deletion + modification with the same UUID
        if uuid in known or uuid in deleted_now:
            action = MODIFIED
        elif uuid in deleted:
            action = RESTORED
            deleted.discard(uuid)
        else:
            action = CREATED
        known.add(uuid)
        result.append((elem, action))

    for uuid in deleted_now - modified_now:
        known.discard(uuid)
        deleted.add(uuid)

    return result


""" Automatic bar direction attribute
    Same rules as US Toolbox > Marking > Bar direction labeling (3D and Flat mode)
"""

BAR_DIR_TYPES        = (AllplanEleAdapter.BarsLinearPlacement_TypeUUID,
                        AllplanEleAdapter.BarsAreaPlacement_TypeUUID,
                        AllplanEleAdapter.BarsRepresentationLine_TypeUUID)

HORIZONTAL = "Horizontal"
VERTICAL   = "Vertical"
DIAGONAL   = "Diagonal"

Point = Tuple[float, float, float]

# Kept in sys.modules so the state survives a reload of this script. It blocks re-entry while
# our own attribute change triggers another document update.
_BAR_DIR_STATE = sys.modules.setdefault("_bar_direction_hook_state",
                                        types.ModuleType("_bar_direction_hook_state"))


def _xy_collinear(points: Sequence[Point], tol: float) -> bool:
    base = points[0]
    far  = max(points, key=lambda q: (q[0] - base[0]) ** 2 + (q[1] - base[1]) ** 2)
    dx, dy = far[0] - base[0], far[1] - base[1]
    length = (dx * dx + dy * dy) ** 0.5
    if length <= tol:
        return True
    return all(abs((q[0] - base[0]) * dy - (q[1] - base[1]) * dx) / length <= tol for q in points)


def _collinear_3d(points: Sequence[Point], tol: float) -> bool:
    base = points[0]
    far  = max(points, key=lambda q: sum((q[i] - base[i]) ** 2 for i in range(3)))
    d = [far[i] - base[i] for i in range(3)]
    length = sum(c * c for c in d) ** 0.5
    if length <= tol:
        return True
    for q in points:
        v = [q[i] - base[i] for i in range(3)]
        cross = (v[1] * d[2] - v[2] * d[1], v[2] * d[0] - v[0] * d[2], v[0] * d[1] - v[1] * d[0])
        if sum(c * c for c in cross) ** 0.5 / length > tol:
            return False
    return True


def classify_bar_3d(points: Sequence[Point], tol: float) -> str:
    """Straight bars: level -> Horizontal, plumb -> Vertical, sloped -> Diagonal.
       Bent bars: all z equal -> Horizontal, in one vertical plane -> Vertical, else Diagonal.
    """
    zs = [p[2] for p in points]
    if max(zs) - min(zs) <= tol:
        return HORIZONTAL
    if _collinear_3d(points, tol):
        (x1, y1, _), (x2, y2, _) = points[0], points[-1]
        return VERTICAL if ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5 <= tol else DIAGONAL
    if _xy_collinear(points, tol):
        return VERTICAL
    return DIAGONAL


def classify_bar_2d(points: Sequence[Point], tol: float) -> str:
    """Start and end point only: same x -> Vertical, same y -> Horizontal, else Diagonal.
    """
    (x1, y1, _), (x2, y2, _) = points[0], points[-1]
    if abs(x1 - x2) <= tol:
        return VERTICAL
    if abs(y1 - y2) <= tol:
        return HORIZONTAL
    return DIAGONAL


def _polyline_points(geo) -> list[Point]:
    if geo is None:
        return []
    if isinstance(geo, (list, tuple)):
        return _polyline_points(geo[0]) if geo else []
    if hasattr(geo, "StartPoint") and hasattr(geo, "EndPoint"):
        s, e = geo.StartPoint, geo.EndPoint
        return [(s.X, s.Y, s.Z), (e.X, e.Y, e.Z)]
    return [(p.X, p.Y, getattr(p, "Z", 0.0)) for p in (getattr(geo, "Points", None) or [])]


def _bar_points(ele: AllplanEleAdapter.BaseElementAdapter) -> list[Point]:
    """3D points of the bar in model coordinates (bending shape * placement matrix,
       fallback: model geometry of the element or its children)
    """
    try:
        placement = AllplanBaseEle.GetElement(ele).GetBarPlacement()
        matrix    = placement.GetPlacementMatrix()
        points    = [p * matrix for p in placement.GetBendingShape().GetShapePolyline().Points]
        if len(points) >= 2:
            return [(p.X, p.Y, p.Z) for p in points]
    except Exception:   # pylint: disable=broad-except
        pass

    candidates = [ele]
    try:
        candidates += list(AllplanEleAdapter.BaseElementAdapterChildElementsService.GetChildElements(ele, False))
    except Exception:   # pylint: disable=broad-except
        pass

    flat_points: list[Point] = []
    for cand in candidates:
        try:
            points = _polyline_points(cand.GetModelGeometry())
        except Exception:   # pylint: disable=broad-except
            continue
        if len(points) < 2:
            continue
        zs = [p[2] for p in points]
        if max(zs) - min(zs) > 1.0:
            return points
        flat_points = flat_points or points
    return flat_points


def _bar_points_2d(ele: AllplanEleAdapter.BaseElementAdapter) -> list[Point]:
    """Points of the bar's drawing geometry (fallback: 3D points)
    """
    try:
        points = _polyline_points(ele.GetModelGeometry())
        if len(points) >= 2:
            return points
    except Exception:   # pylint: disable=broad-except
        pass
    return _bar_points(ele)


def _is_bar(ele: AllplanEleAdapter.BaseElementAdapter) -> bool:
    try:
        if ele.IsNull() or ele.IsDeleted():
            return False
        ele_type = ele.GetElementAdapterType()
        return any(ele_type == type_uuid for type_uuid in BAR_DIR_TYPES)
    except Exception:   # pylint: disable=broad-except
        return False


def apply_bar_direction(elements):
    """Sets the bar direction attribute on the bars in the element list. Only changed
       values are written, so the follow-up document update does nothing.
    Args:
        elements: List of created / modified elements.
    """
    if not elements or getattr(_BAR_DIR_STATE, "busy", False):
        return
    options = get_options()
    if not options.bar_enabled:
        return

    attribute_id = options.bar_attribute_id
    get_points   = _bar_points if options.bar_mode_3d else _bar_points_2d
    classify     = classify_bar_3d if options.bar_mode_3d else classify_bar_2d

    groups = {HORIZONTAL: AllplanEleAdapter.BaseElementAdapterList(),
              VERTICAL  : AllplanEleAdapter.BaseElementAdapterList(),
              DIAGONAL  : AllplanEleAdapter.BaseElementAdapterList()}

    for ele in elements:
        if not _is_bar(ele):
            continue
        points = get_points(ele)
        if len(points) < 2:
            continue
        value = classify(points, options.bar_tolerance)
        try:
            current = dict(AllplanBaseEle.ElementsAttributeService.GetAttributes(ele)).get(attribute_id)
        except Exception:   # pylint: disable=broad-except
            current = None
        if current != value:
            groups[value].append(ele)

    _BAR_DIR_STATE.busy = True
    try:
        for value, ele_list in groups.items():
            if len(ele_list):
                AllplanBaseEle.ElementsAttributeService.ChangeAttributes([(attribute_id, value)], ele_list)
    except Exception as err:    # pylint: disable=broad-except
        log_error("bar direction attribute", err)
    finally:
        _BAR_DIR_STATE.busy = False


""" implementation of the hooks for the Allplan events to log elements modifications
"""

def _document_from_args(args) -> AllplanEleAdapter.DocumentAdapter | None:
    return next((arg for arg in args if isinstance(arg, AllplanEleAdapter.DocumentAdapter)), None)


def execute_event(event_id: int,
                  *args   : Any):
    """Executes the event with the given ID and arguments. Exceptions are logged and not
       passed to Allplan.
    Args:
        event_id: Event ID of the clicked button control.
        *args: Arguments for the event.
    """
    try:
        _execute_event(event_id, *args)
    except Exception as err:    # pylint: disable=broad-except
        log_error(f"event {event_id}", err)


def _execute_event(event_id: int,
                   *args   : Any):
    match event_id:
        case AllplanSettings.PythonEventHooks.ePostAllplanStart:
            # Clear temp log on Allplan start and update path for logging
            clear_temp_log()
            execute_project_load_event()
            log_session_event("AllplanStart", start_info())
        case AllplanSettings.PythonEventHooks.ePreAllplanClose:
            # Flush temp log to final log before closing Allplan
            flush_temp_log_to_final()
            log_session_event("AllplanClose", project_info())
        case AllplanSettings.PythonEventHooks.ePostDrawingFilesLoad:
            # Flush temp log to final log after loading drawing files
            flush_temp_log_to_final()
            details = drawing_files_info() + snapshot_after_load(_document_from_args(args))
            log_session_event("DrawingFilesLoad", details)
        case AllplanSettings.PythonEventHooks.ePreDrawingFilesSave:
            # Flush temp log to final log before saving drawing files
            flush_temp_log_to_final()
            log_session_event("DrawingFilesSave", drawing_files_info())
        case AllplanSettings.PythonEventHooks.ePostProjectLoad:
            # Update path for logging
            execute_project_load_event()
            log_session_event("ProjectLoad", f"{project_info()}; {drawing_files_info()}")
        case AllplanSettings.PythonEventHooks.ePreProjectClose:
            # Flush temp log to final log before closing the project
            flush_temp_log_to_final()
            log_session_event("ProjectClose", project_info())
        case AllplanSettings.PythonEventHooks.ePostDocumentUpdate:
            # Write created, modified and deleted elements to temporary log
            execute_document_update_event(args[0], args[1], args[2])
        case AllplanSettings.PythonEventHooks.eMoveElementToDifferentDF:
            # Write moved elements to temporary log
            execute_move_to_different_df(args[0], args[1])
        case _:
            pass


def execute_document_update_event(doc: AllplanEleAdapter.DocumentAdapter,
                                  modified_elements: AllplanEleAdapter.BaseElementAdapterList,
                                  deleted_elements: AllplanEleAdapter.BaseElementAdapterList):
    """Handles the document update event, storing created, modified and deleted elements.
    Args:
        doc: The document adapter object.
        modified_elements: List of created / modified element adapters.
        deleted_elements: List of deleted element adapters.
    """
    timestamp = create_allplan_timestamp()
    options   = get_options()
    if options.log_enabled and options.detect_created and not _JOURNAL_STATE.snapshot_failed:
        try:
            classified = classify_and_track(doc, modified_elements, deleted_elements)
        except Exception as err:    # pylint: disable=broad-except
            _JOURNAL_STATE.snapshot_failed = True
            log_error("created/modified classification, Created detection off until next load", err)
            reset_element_snapshot()
            classified = [(elem, MODIFIED) for elem in modified_elements]
    else:
        # the tracking is interrupted, a later snapshot must start from scratch
        reset_element_snapshot()
        classified = [(elem, MODIFIED) for elem in modified_elements]
    log_elements(classified)
    log_deleted(deleted_elements, timestamp)
    apply_bar_direction(modified_elements)


def execute_move_to_different_df(_doc: AllplanEleAdapter.DocumentAdapter,
                                 moved_elements: AllplanEleAdapter.BaseElementAdapterList):
    """Handles the move elements to different drawing file event, storing moved elements and
       flushing the temporary log to the final log.
    Args:
        doc: The document adapter object.
        moved_elements: List of moved element adapters.
    """
    log_moved(moved_elements)
    flush_temp_log_to_final()


def execute_project_load_event():
    """Handle project load event and update path for logging.
    """
    update_path_constants()
    snapshot_after_load(None)
