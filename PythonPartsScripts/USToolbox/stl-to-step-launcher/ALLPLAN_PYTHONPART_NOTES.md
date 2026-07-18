# Allplan PythonPart — Session Knowledge Handoff

Context: Building an Allplan 2026 PythonPart in
`USR\PythonPartsScripts\USToolbox\stl-to-step-launcher\` that launches
`STl-to-STEP-convertor.exe` (downloading it if missing).

Everything below was learned by direct trial-and-error in this session.
Take it as *empirically observed*, not as official Allplan documentation.

---

## 1. File layout

A PythonPart consists of at least two files, side-by-side in the folder:

| File | Purpose |
| ---- | ------- |
| `<Name>N.pyp` | XML descriptor. Defines palette parameters, pages, script path. `N` is a version suffix (see §5). |
| `<Name>.py`   | Python script with entry-point functions. |
| `<Name>N.png` | 128×128 PNG icon shown in Allplan Library thumbnail. Must share the base name of the `.pyp` (including the version suffix). |

Allplan auto-generates two extra files in the folder:

| Artifact | Meaning |
| -------- | ------- |
| `___pyp__` | Compiled/cached copy of the `.pyp`. |
| `__pycache__/` | Standard CPython bytecode cache. |
| `version.txt` | Small file (~4 bytes) Allplan writes; harmless. |

---

## 2. The critical caching gotcha

**Allplan aggressively caches `.pyp` and `.py`.** Editing the files in place
often leaves Allplan running stale code (behaviour that "worked yesterday"
persists even after saving).

**Workflow that reliably busts the cache (verified in this session):**

1. Rename the `.pyp` (and matching `.png`) with an incremented numeric suffix,
   e.g. `StlToStepLauncher14.pyp` → `StlToStepLauncher15.pyp`.
   *The `<Name>` element inside the `.pyp` still points to `StlToStepLauncher.py`
   — do not rename the Python file.*
2. Delete `___pyp__` in the folder.
3. Delete the `__pycache__` folder.

Do this on **every** change. The user was explicit:
> "each time you make a change, increment this number so allplan knows to
> execute the current code and not a cached version. also delete the pycache
> folder each time and the __pyp__ file each time"

---

## 3. `.pyp` XML — what actually works

Skeleton that displayed correctly in Allplan 2026:

```xml
<?xml version="1.0" encoding="utf-8"?>
<Element>
    <Script>
        <Name>USToolbox\stl-to-step-launcher\StlToStepLauncher.py</Name>
        <Title>STL to STEP Converter</Title>
        <Version>1.0</Version>
    </Script>
    <Page>
        <Name>Page1</Name>
        <Text>STL to STEP Converter</Text>

        <Parameter>
            <Name>Status</Name>
            <Text>Status</Text>
            <Value>Ready</Value>
            <ValueType>Text</ValueType>
        </Parameter>
    </Page>
</Element>
```

### ValueTypes observed

| ValueType | Behaviour |
| --------- | --------- |
| `Row`     | A full-width text row that displays whatever is in `<Text>`. Static. Great for one-off labels. |
| `Text`    | Two-column display: `<Text>` on the left as label, `<Value>` on the right. Read-only-ish. Value is displayed **as-is** — do **not** put quotes around string literals. |
| `String`  | Editable string field. `<Value>"..."</Value>` is evaluated as a Python expression, so strings need quotes. Editing not needed here. |
| `Button`  | Requires `<EventId>NNNN</EventId>`. Fires `on_control_event(build_ele, event_id)` in Python. |

### Value quoting rules (empirically verified)

- `ValueType>Text` — bare content, no quotes: `<Value>Ready</Value>` shows `Ready`. Adding quotes shows literal `"Ready"`.
- `ValueType>String` — the `<Value>` is evaluated as a Python expression, so string defaults need double quotes: `<Value>"Ready"</Value>`.

### Attribute tags that caused visible failures

- `<Enable>False</Enable>` on a `Parameter` prevented the palette from rendering at all in Allplan 2026. Remove it if the palette fails to appear silently.

---

## 4. Python entry points

The following functions are **called by Allplan** on the module. Not all are
required, but each has a specific role. Their absence changes behaviour.

```python
def check_allplan_version(build_ele, version) -> bool:
    """Called first. Return True to allow the script to run.
    ALSO CALLED WHEN THE LIBRARY GENERATES A THUMBNAIL if create_preview is
    not defined — so if you put side effects here, they fire on hover.
    """

def create_preview(build_ele, doc) -> CreateElementResult:
    """If defined, Allplan uses this INSTEAD OF executing the full script
    when it needs a preview/thumbnail. Return CreateElementResult with
    lightweight geometry (e.g., a TextElement) that visually represents
    the PythonPart. This is the correct place to keep previews cheap and
    side-effect-free."""

def create_script_object(build_ele, script_object_data):
    """Modern (Allplan 2024+) way to keep a palette alive. Must return a
    BaseScriptObject subclass. Without this, Allplan runs the script once
    and dismisses; the palette will *not* stay open."""

def modify_element_property(build_ele, name, value) -> bool:
    """Called on every parameter change. Return True to accept and trigger
    a palette refresh."""

def on_control_event(build_ele, event_id) -> bool:
    """Called when the user clicks a Button parameter. event_id matches
    <EventId> in the .pyp."""
```

### BaseScriptObject skeleton (Allplan 2024+)

```python
from BaseScriptObject import BaseScriptObject, BaseScriptObjectData
from CreateElementResult import CreateElementResult

class _MyScript(BaseScriptObject):
    def __init__(self, build_ele, script_object_data):
        super().__init__(script_object_data)
        self.build_ele = build_ele

    def execute(self) -> CreateElementResult:
        return CreateElementResult(elements=[])
```

### How the PythonPart terminates naturally

The user's explicit correction:
> "you shouldn't need to do the escape key approach, you should just call
> return to end the pythonpart"

- If **no** `create_script_object` and **no** `create_element` is defined,
  the PythonPart ends as soon as `check_allplan_version` returns. No ESC
  hack, no `keybd_event`, no window messaging required.
- If you *do* define `create_script_object`, the palette stays open until
  the user presses ESC or closes it. Design intentionally.

---

## 5. Preview vs execution — the single most important gotcha

Allplan runs the script during **library thumbnail generation** (hover on
the `.pyp` in the Library). This means any side effects in
`check_allplan_version` (or `create_element`) fire *just from hovering*.

Solution: **define `create_preview(build_ele, doc)`** returning a lightweight
`CreateElementResult`. Allplan will call it instead of running the launch
logic. In this project we returned a single `TextElement` showing the words
"STL to STEP converter".

Preview geometry constructor that we used (Allplan 2026):

```python
import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_BaseElements as AllplanBaseElements

com_prop = AllplanBaseElements.CommonProperties()
com_prop.GetGlobalProperties()

text_props = AllplanBasisElements.TextProperties()
text_props.Height = 100.0
text_props.Width  = 100.0

text_el = AllplanBasisElements.TextElement(
    com_prop, text_props, "STL to STEP converter",
    AllplanGeo.Point3D(0, 0, 0)
)
```

Wrap the imports in `try/except` — some modules may not be present in every
Allplan build and you want the launch logic to keep working if the preview
geometry can't be built.

---

## 6. UI patterns that work reliably

### Prompts and info messages — use Win32 MessageBox via ctypes

Because Allplan's Python bundles are inconsistent (tkinter DLLs may be
missing; Qt is used by Allplan itself and hard to piggy-back), the most
reliable dialog is `user32.MessageBoxW`:

```python
import ctypes
MB_YESNO = 0x0004; MB_ICONQUESTION = 0x0020; IDYES = 6
res = ctypes.windll.user32.MessageBoxW(0, "message", "title",
                                       MB_YESNO | MB_ICONQUESTION)
if res == IDYES: ...
```

No extra deps, always available on Windows.

### Do NOT use Tkinter for progress dialogs inside the main thread

`tk.mainloop()` on Allplan's main thread blocks Allplan itself. It may also
fail to paint because tcl/tk isn't guaranteed to ship with Allplan's
bundled CPython.

### Do NOT launch a detached PowerShell helper unless truly necessary

Tried this to get a WinForms progress bar. It worked but reintroduced
complexity (PS script file, arg quoting, detach flags) and the user
preferred a simpler in-palette status text instead.

### For long-running work, use a `threading.Thread(..., daemon=True)`

Runs alongside Allplan without blocking the UI. Works fine in Allplan's
Python — Allplan does not kill the thread when the PythonPart finishes.

**But:** module-level state (like the `Thread` handle) does not survive
across PythonPart invocations because Allplan re-imports the module. Any
"is a download in progress?" check must inspect **disk state** (e.g.
existence of a `.part` file with a recent mtime), not module state.

### Detaching a launched exe

```python
DETACHED_PROCESS         = 0x00000008
CREATE_NEW_PROCESS_GROUP = 0x00000200
subprocess.Popen([str(exe)],
                 cwd=str(exe.parent),
                 creationflags=DETACHED_PROCESS | CREATE_NEW_PROCESS_GROUP,
                 close_fds=True,
                 stdin=subprocess.DEVNULL,
                 stdout=subprocess.DEVNULL,
                 stderr=subprocess.DEVNULL)
```

Survives Allplan closing.

---

## 7. Useful Allplan modules seen this session

| Module | Notes |
| ------ | ----- |
| `NemAll_Python_AllplanSettings` | `AllplanPaths.GetUsrPath()` gives the USR root — build absolute paths from it, don't hardcode. |
| `NemAll_Python_Geometry` (`AllplanGeo`) | `Point3D`, `Point2D`, transformation math. |
| `NemAll_Python_BasisElements` (`AllplanBasisElements`) | `TextElement`, `TextProperties`. |
| `NemAll_Python_BaseElements` (`AllplanBaseElements`) | `CommonProperties` — call `GetGlobalProperties()` to fill defaults. |
| `BaseScriptObject` | Contains `BaseScriptObject`, `BaseScriptObjectData`. Base class for palette-alive PythonParts. |
| `CreateElementResult` | Return type from `execute` / `create_preview`. `CreateElementResult(elements=[...])`. |
| `ScriptObjectInteractors.OnCancelFunctionResult` | Enum (`CANCEL_INPUT`, ...) for `on_cancel_function`. |

---

## 8. Mistakes made this session — and how to avoid them

1. **Put launch logic in `check_allplan_version`.**
   → Library thumbnail hover triggered the exe launch. Fix: use
     `create_preview` (see §5).

2. **Assumed Allplan's palette self-refreshes on a timer.**
   → It doesn't. There is no built-in polling. Either wait for a user
     interaction (button, param change) or accept a Refresh button.
     Do **not** try to force redraw from a background thread.

3. **Ran a Tk `mainloop()` on Allplan's main thread for a progress bar.**
   → Blocked Allplan; sometimes didn't paint at all. Delegate long work
     to `threading.Thread` and communicate through shared state.

4. **Delegated download to detached PowerShell + WinForms.**
   → Worked but over-engineered. In-process `threading.Thread` +
     palette status text is simpler and preferred.

5. **Sent VK_ESCAPE via `user32.keybd_event` to close the PythonPart.**
   → Hacky and unnecessary. Simply not defining `create_script_object`
     lets the script end on `return` from `check_allplan_version`
     (see §4).

6. **Set `<Enable>False</Enable>` on a Parameter.**
   → Palette silently failed to render. Remove the tag; status
     parameters can remain visually "read-only" simply by not being
     edited.

7. **Wrote `<Value>"Ready"</Value>` inside a `ValueType>Text` parameter.**
   → Palette displayed the literal quotes. Text values are shown as-is;
     omit quotes. Only `String` (Python-expression) values need them.

8. **Relied on module-level Python state to know if a download was already
   running.** → Allplan re-imports the script between invocations, so the
   thread handle vanishes. Persist state via disk artifacts (a `.part`
   file, an mtime check for staleness).

9. **Edited `.pyp`/`.py` in place without cache-busting.**
   → Allplan ran stale code. Always bump the `.pyp` version suffix and
     wipe `___pyp__` + `__pycache__` (see §2).

---

## 9. Sources — useful vs unreliable

### Useful

- **The user's own trial-and-error feedback.** By far the most reliable
  signal in this session — every misstep was corrected empirically.
- **Direct inspection of a working sibling `.pyp` in the same folder**
  (when available). Copying the format verbatim is safer than
  reconstructing it.
- Allplan **API docs** (Nemetschek): the correct place to look up
  module names like `NemAll_Python_BasisElements.TextElement`
  constructor signatures. Not consulted directly in this session, but
  recommended for the next agent when adding real geometry.

### Unreliable / avoid

- **Language-model memory of Allplan APIs.** Signatures for
  `TextElement`, `CommonProperties`, `BaseScriptObject` were guessed
  and required user-side verification. Do not commit to complex API
  usage without either testing in Allplan or checking Nemetschek docs.
- **Web forum snippets for older Allplan versions.** The PythonPart API
  changed noticeably between ~2021 (old `create_element` style) and
  2024+ (`create_script_object` + `BaseScriptObject`). Snippets from
  older tutorials may still compile but no longer produce a palette.

---

## 10. Recommended workflow for the next agent

1. **Always bump the `.pyp` suffix, rename the `.png` to match, and wipe
   the caches (`___pyp__` + `__pycache__`) after every change.**
2. **Never put side effects in `check_allplan_version` unless
   `create_preview` is also defined.**
3. **Prefer `ctypes.user32.MessageBoxW` for prompts.** No extra deps.
4. **Prefer in-process `threading.Thread(daemon=True)` for background
   work.** Communicate through disk artifacts, not module state.
5. **When in doubt about palette behaviour, minimise the `.pyp` to a
   single Row/Text parameter and add complexity back one field at a
   time.** The Allplan palette fails silently on many small XML
   mistakes.
6. **Test the "hover in the Library" flow specifically** — that path
   exercises `create_preview` / `check_allplan_version` and is where
   most surprises appeared.
7. **Ask the user to paste the exact error from Allplan's Trace /
   Message window** if imports or classes fail; guessing API
   signatures wastes iterations.
