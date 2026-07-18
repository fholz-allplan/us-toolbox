# STL to STEP Launcher (Allplan PythonPart)

An Allplan PythonPart that launches `STl-to-STEP-convertor.exe`.

## Behavior

1. Resolves the executable at:
   `USR\PythonPartsScripts\USToolbox\STl-to-STEP-convertor.exe`
2. If missing, shows a Yes/No dialog offering to download it from:
   <https://media.githubusercontent.com/media/fholz-allplan/stl-to-step-converter/refs/heads/main/STl-to-STEP-convertor.exe>
3. Launches the executable via `subprocess.Popen`.

## Files

- `StlToStepLauncher.pyp` — PythonPart descriptor (shown in the Allplan library).
- `StlToStepLauncher.py`  — launcher script.

## Install

Place the folder at:
`USR\PythonPartsScripts\USToolbox\stl-to-step-launcher\`

The `.pyp` will appear in the Allplan library under **USToolbox → stl-to-step-launcher**.
