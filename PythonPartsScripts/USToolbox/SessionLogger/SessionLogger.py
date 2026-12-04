"""SessionLogger - Allplan PythonPart that analyzes an event-hook journal.

Place this file in  ...\\etc\\PythonPartsScripts\\SessionLogger\\SessionLogger_v4.py
(or the etc\\SessionLogger folder your installation maps to) and SessionLogger.pyp
in a Library folder.  Pick the journal, choose the sessionization options and
press "Analyze journal". A report is written next to the first journal; opening
it is optional and off by default.
"""
from __future__ import annotations

import datetime as _dt
import os
from collections import Counter, defaultdict

try:  # Allplan-only imports; the analysis core also runs in plain Python
    import NemAll_Python_IFW_ElementAdapter as AllplanElementAdapter  # noqa: F401
    from CreateElementResult import CreateElementResult
    HAS_ALLPLAN = True
except ImportError:  # pragma: no cover
    HAS_ALLPLAN = False

CALCULATE_EVENT = 1001
MODES = ["Start/Close events", "Idle gap", "Start/Close + idle gap"]
DEFAULT_HEADER = ["time", "name", "drawing_file", "allplan_timestamp", "action", "user", "file_type"]


# ----------------------------------------------------------------- parsing
def parse_journal(path, remove_duplicates=True):
    header = DEFAULT_HEADER
    events, seen = [], set()
    with open(path, "r", encoding="utf-8", errors="replace") as fh:
        for raw in fh:
            line = raw.rstrip("\r\n")
            if line.startswith("# Columns:"):
                header = [c.strip() for c in line.split(":", 1)[1].split("|")]
                continue
            if not line.strip() or line.startswith("#") or line.startswith("---"):
                continue
            parts = [p.strip() for p in line.split(" | ")]
            if len(parts) != len(header):
                # tolerate '|' inside the name column: rebuild from both ends
                if len(parts) < len(header):
                    continue
                n_after = len(header) - header.index("name") - 1
                i = header.index("name")
                parts = parts[:i] + [" | ".join(parts[i:len(parts) - n_after])] + parts[len(parts) - n_after:]
            rec = dict(zip(header, parts))
            try:
                rec["dt"] = _dt.datetime.fromisoformat(rec["time"])
            except (KeyError, ValueError):
                continue
            rec.setdefault("user", "?")
            guid = rec.get("guid", "-")
            key = (rec["time"], rec.get("user"), rec.get("action"), rec.get("name"),
                   guid if guid not in ("", "-") else rec.get("allplan_timestamp"))
            if remove_duplicates:
                if key in seen:
                    continue
                seen.add(key)
            events.append(rec)
    events.sort(key=lambda r: r["dt"])
    return events


# ----------------------------------------------------------- sessionization
def sessionize(events, mode=MODES[2], idle_minutes=5, min_seconds=15, restart_merge_seconds=60):
    use_markers = mode in (MODES[0], MODES[2])
    use_idle = mode in (MODES[1], MODES[2])
    gap = _dt.timedelta(minutes=idle_minutes)
    by_user = defaultdict(list)
    for e in events:
        by_user[e["user"]].append(e)

    sessions = []
    for user, evs in by_user.items():
        cur = None

        def close(end_reason):
            if cur and (cur["end"] - cur["start"]).total_seconds() >= min_seconds:
                cur["end_reason"] = end_reason
                sessions.append(cur)

        for e in evs:
            act = e.get("action", "")
            start_new = cur is None
            reason = "first event"
            if cur is not None:
                if use_idle and e["dt"] - cur["end"] > gap:
                    close("idle gap")
                    start_new, reason = True, "after idle gap"
                elif use_markers and act == "AllplanStart" and \
                        (e["dt"] - cur["end"]).total_seconds() > restart_merge_seconds:
                    close("next AllplanStart")
                    start_new, reason = True, "AllplanStart"
            if start_new:
                cur = {"user": user, "start": e["dt"], "end": e["dt"], "events": 0,
                       "start_reason": reason if cur is not None or act != "AllplanStart" else "AllplanStart",
                       "actions": Counter()}
            cur["end"] = max(cur["end"], e["dt"])
            cur["events"] += 1
            cur["actions"][act] += 1
            if use_markers and act == "AllplanClose":
                close("AllplanClose")
                cur = None
        if cur is not None:
            close("end of journal")
    for s in sessions:
        s["seconds"] = (s["end"] - s["start"]).total_seconds()
    sessions.sort(key=lambda s: s["start"])
    return sessions


# ----------------------------------------------------------------- report
def fmt_dur(sec):
    sec = int(round(sec))
    h, rem = divmod(sec, 3600)
    m, s = divmod(rem, 60)
    return f"{h:d}:{m:02d}:{s:02d}"


def _row(s):
    return (f"  {s['start']:%Y-%m-%d %H:%M:%S} -> {s['end']:%H:%M:%S}  {fmt_dur(s['seconds']):>9}  "
            f"{s['user']:<12} {s['events']:>6} events  ({s['start_reason']} / {s['end_reason']})")


def analyze(events, sessions, options_text=""):
    out = []
    w = out.append
    w("SESSION LOGGER REPORT")
    w("=" * 78)
    if options_text:
        w(options_text)
    w(f"Events analyzed     : {len(events)}")
    w(f"Sessions found      : {len(sessions)}")
    if not sessions:
        w(f"Total session time  : {fmt_dur(0)}")
        w("No sessions found.")
        return "\n".join(out), {}
    total = sum(s["seconds"] for s in sessions)
    span = (max(s["end"] for s in sessions) - min(s["start"] for s in sessions)).total_seconds()
    first = min(sessions, key=lambda s: s["start"])
    last = max(sessions, key=lambda s: s["end"])
    w(f"Total session time  : {fmt_dur(total)}")
    w(f"First session start : {first['start']:%Y-%m-%d %H:%M:%S %z} ({first['user']})")
    w(f"Last session end    : {last['end']:%Y-%m-%d %H:%M:%S %z} ({last['user']})")
    w(f"Calendar span       : {fmt_dur(span)}   (active {100 * total / span if span else 100:.1f}%)")
    w(f"Average session     : {fmt_dur(total / len(sessions))}")
    med = sorted(s["seconds"] for s in sessions)[len(sessions) // 2]
    w(f"Median session      : {fmt_dur(med)}")

    w("\nTIME PER PERSON")
    w("-" * 78)
    per = defaultdict(lambda: [0, 0.0, 0])
    for s in sessions:
        p = per[s["user"]]
        p[0] += 1
        p[1] += s["seconds"]
        p[2] += s["events"]
    for user, (n, sec, ev) in sorted(per.items(), key=lambda kv: -kv[1][1]):
        w(f"  {user:<14} {fmt_dur(sec):>9}  {n:>4} sessions  {ev:>7} events  avg {fmt_dur(sec / n)}")

    w("\nTIME PER DAY")
    w("-" * 78)
    per_day = defaultdict(float)
    for s in sessions:
        per_day[s["start"].date()] += s["seconds"]
    for d, sec in sorted(per_day.items()):
        w(f"  {d}  {fmt_dur(sec):>9}")

    ordered = sorted(sessions, key=lambda s: -s["seconds"])
    w("\n10 LONGEST SESSIONS")
    w("-" * 78)
    for s in ordered[:10]:
        w(_row(s))
    w("\n10 SHORTEST SESSIONS")
    w("-" * 78)
    for s in sorted(sessions, key=lambda s: s["seconds"])[:10]:
        w(_row(s))

    w("\nALL SESSIONS")
    w("-" * 78)
    for s in sessions:
        w(_row(s))
    summary = {"total": total, "sessions": len(sessions), "first": first["start"], "last": last["end"],
               "people": len(per)}
    return "\n".join(out), summary


def run(paths, mode, idle_minutes, min_seconds, remove_duplicates):
    if isinstance(paths, str):
        paths = [paths]
    events = []
    for pth in paths:
        events.extend(parse_journal(pth, False))
    if remove_duplicates:  # also drops entries repeated across journals
        seen, uniq = set(), []
        for e in events:
            k = (e["time"], e.get("user"), e.get("action"), e.get("name"), e.get("allplan_timestamp"))
            if k not in seen:
                seen.add(k)
                uniq.append(e)
        events = uniq
    events.sort(key=lambda r: r["dt"])
    sessions = sessionize(events, mode, idle_minutes, min_seconds)
    path = "\n                      ".join(paths)
    opts = (f"Journals            : {path}\nMode                : {mode}\n"
            f"Idle gap            : {idle_minutes} min\nMin session length  : {min_seconds} s\n"
            f"Remove duplicates   : {remove_duplicates}")
    return analyze(events, sessions, opts)


# --------------------------------------------------------- Allplan hooks
def check_allplan_version(build_ele, version):
    return True


def create_element(build_ele, doc):
    return CreateElementResult() if HAS_ALLPLAN else ([], [])


def _p(build_ele, name, default):
    try:
        return getattr(build_ele, name).value
    except AttributeError:
        return default


def on_control_event(build_ele, event_id):
    if event_id != CALCULATE_EVENT:
        return False
    # Keep each palette result independent, including empty/error outcomes.
    build_ele.ResultTotalTime.value = fmt_dur(0)
    build_ele.ResultSessionCount.value = 0
    build_ele.ResultFirst.value = "-"
    build_ele.ResultLast.value = "-"
    build_ele.ReportFile.value = "-"
    paths = [str(_p(build_ele, n, "")).strip() for n in
             ("JournalFile", "JournalFile2", "JournalFile3", "JournalFile4", "JournalFile5")]
    paths = [p for p in dict.fromkeys(paths) if p]
    missing = [p for p in paths if not os.path.isfile(p)]
    if not paths or missing:
        build_ele.ReportFile.value = "Journal file not found: " + (", ".join(missing) or "none selected")
        return True
    path = paths[0]
    try:
        mode = MODES[int(_p(build_ele, "SessionMode", 2))] if str(_p(build_ele, "SessionMode", 2)).isdigit() \
            else _p(build_ele, "SessionMode", MODES[2])
        text, summ = run(paths, mode, int(_p(build_ele, "IdleGapMinutes", 5)),
                         int(_p(build_ele, "MinSessionSeconds", 15)),
                         bool(_p(build_ele, "RemoveDuplicates", True)))
        report = os.path.splitext(path)[0] + "_report.txt"
        with open(report, "w", encoding="utf-8") as fh:
            fh.write(text)
    except Exception as exc:  # show the problem in the palette
        build_ele.ReportFile.value = f"Error: {exc}"
        return True
    if summ:
        build_ele.ResultTotalTime.value = fmt_dur(summ["total"])
        build_ele.ResultSessionCount.value = summ["sessions"]
        build_ele.ResultFirst.value = f"{summ['first']:%Y-%m-%d %H:%M:%S}"
        build_ele.ResultLast.value = f"{summ['last']:%Y-%m-%d %H:%M:%S}"
    build_ele.ReportFile.value = report
    if bool(_p(build_ele, "OpenReport", False)):
        try:
            os.startfile(report)
        except (AttributeError, OSError):
            pass
    return True


if __name__ == "__main__":
    import sys
    print(run(sys.argv[1:], MODES[2], 5, 15, True)[0])
