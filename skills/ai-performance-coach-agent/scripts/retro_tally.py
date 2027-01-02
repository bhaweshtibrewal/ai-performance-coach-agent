#!/usr/bin/env python3
"""Count a work log of AI agent runs and flag reasons that repeat.

Reads CSV or JSONL with the columns agent, task, verdict and reason. A verdict of accepted, pass, ok, done, approve, approved,
approve with fixes, ship, shipped or merged counts as accepted, in any case and with or without a full stop. Anything else counts
as sent back, and a word it does not know is named so you can check it. Prints runs and send-backs per agent, counts per agent and reason, flags
any reason seen --min times or more for one agent and prints a blank pattern entry for each flag.
It counts the words you wrote down: two spellings of one reason are two reasons, and it cannot tell whether a verdict was fair.
Exit codes: 0 printed, 2 the log could not be read or has no rows. Standard library only. Reads files, writes nothing.
"""
import argparse
import csv
import io
import json
import sys
from collections import Counter

ACCEPTED = {"accepted", "accept", "pass", "passed", "ok", "done", "approve", "approved", "approve with fixes",
            "ship", "shipped", "merged"}
SENT_BACK = {"sent back", "send back", "returned", "rejected", "reject", "no", "fail", "failed", "redo", "rework", "changes requested",
             "needs work", "needs changes", "must fix", "not accepted", "wrong"}
COLUMNS = ("agent", "task", "verdict", "reason")


def norm(value):
    return " ".join(str(value or "").strip().lower().split())


def verdict(value):
    return norm(value).strip(" .!*")


def odd_verdicts(rows):
    """Verdicts that are neither a known yes nor a known no, with their count."""
    return Counter(r["verdict"] or "(empty)" for r in rows if r["verdict"] not in ACCEPTED and r["verdict"] not in SENT_BACK)


def parse(text):
    """Return a list of row dicts from CSV or JSONL text. Raises ValueError on a missing column."""
    text = text.lstrip("\ufeff")
    if text.lstrip().startswith("{"):
        numbered = [(n, json.loads(line)) for n, line in enumerate(text.splitlines(), 1) if line.strip()]
        for n, r in numbered:
            if not isinstance(r, dict):
                raise ValueError(f"line {n} is not an object with agent, task, verdict and reason")
    else:
        first = text.lstrip().splitlines()[0] if text.strip() else ""
        cut = ";" if first.count(";") > first.count(",") else "\t" if "\t" in first else ","
        reader = csv.DictReader(io.StringIO(text), delimiter=cut)
        numbered = [(reader.line_num, r) for r in reader]
    if not numbered:
        return []
    keys = {str(k).strip().lower() for k in numbered[0][1] if k is not None}
    missing = [c for c in COLUMNS if c not in keys]
    if missing:
        raise ValueError("missing column(s): " + ", ".join(missing))
    out = []
    for n, r in numbered:
        if None in r:
            raise ValueError(f"line {n} has more cells than the heading. Put quotes around a text with a comma in it: \"too long, wrong tone\"")
        r = {k.strip().lower(): v for k, v in r.items()}
        if not any(norm(v) for v in r.values()):
            continue
        row = {c: norm(r.get(c)) for c in COLUMNS}
        row["verdict"] = verdict(r.get("verdict"))
        out.append(row)
    return out


def tally(rows, minimum=2):
    runs, back, reasons = Counter(), Counter(), Counter()
    for r in rows:
        runs[r["agent"]] += 1
        if r["verdict"] not in ACCEPTED:
            back[r["agent"]] += 1
            reasons[(r["agent"], r["reason"] or "no reason given")] += 1
    flags = sorted([(k, n) for k, n in reasons.items() if n >= minimum], key=lambda x: (-x[1], x[0]))
    return runs, back, reasons, flags


def render(runs, back, reasons, flags):
    lines = ["| Agent | Runs | Sent back |", "|---|---|---|"]
    for agent in sorted(runs, key=lambda a: (-back[a], a)):
        lines.append(f"| {agent} | {runs[agent]} | {back[agent]} |")
    lines += ["", "| Agent | Reason | Count |", "|---|---|---|"]
    for (agent, reason), n in sorted(reasons.items(), key=lambda x: (-x[1], x[0])):
        lines.append(f"| {agent} | {reason} | {n} |")
    lines.append("")
    if not flags:
        lines.append("No reason repeats. Check single incidents with serious impact by hand.")
    for (agent, reason), n in flags:
        lines += ["```text", f"Pattern: {agent} / {reason}", "Incidents: <links>", f"Count: {n}",
                  "Cause: <which gap in the setup>", "Change: in <file and section>",
                  '  Before: "<current wording>"', '  After:  "<new wording>"',
                  "Test: <task to re-run and what success looks like>", "```", ""]
    return "\n".join(lines).rstrip() + "\n"


# Self-setup: project facts from .crew/ (a flag you type wins, then the saved key, then the built-in default).
CREW_SLUG = "ai-performance-coach-agent"
CREW_KEYS = {'repeat_threshold': ('--min', None)}


def _read_crew_keys(path):
    """Read `key: value` lines above the first `## ` heading of a .crew/ file. Missing file: no keys."""
    import re as _re
    keys = {}
    try:
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
    except OSError:
        return keys
    for line in text.splitlines():
        if line.startswith("## "):
            break
        m = _re.match(r"^\s*(?:[-*]\s+)?([A-Za-z0-9_]+):\s*(.+?)\s*$", line)
        if m:
            keys[m.group(1).lower()] = m.group(2)
    return keys


def _with_crew_profile(argv):
    """Take out --profile PATH (default .crew/profile.md) and fill flags the user did not type from the saved keys."""
    import os as _os
    path, rest, i = _os.path.join(".crew", "profile.md"), [], 0
    while i < len(argv):
        a = argv[i]
        if a == "--profile" and i + 1 < len(argv):
            path, i = argv[i + 1], i + 2
            continue
        if a.startswith("--profile="):
            path, i = a.split("=", 1)[1], i + 1
            continue
        rest.append(a)
        i += 1
    keys = _read_crew_keys(path)
    keys.update(_read_crew_keys(_os.path.join(_os.path.dirname(path) or ".", CREW_SLUG + ".md")))
    for key, (flag, sub) in CREW_KEYS.items():
        if key not in keys or (sub and sub not in rest) or "-h" in rest or "--help" in rest:
            continue
        if any(len(x) > 2 and flag.startswith(x.split("=")[0]) for x in rest):
            continue
        rest += [flag, keys[key]]
    return rest


def main(argv=None):
    argv = _with_crew_profile(sys.argv[1:] if argv is None else list(argv))
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("log", help="CSV or JSONL work log")
    ap.add_argument("--min", type=int, default=2, help="flag a reason seen this many times (default 2)")
    a = ap.parse_args(argv)
    try:
        with open(a.log, "rb") as fh:
            raw = fh.read()
        rows = parse(raw.decode("utf-16" if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else "utf-8-sig"))
    except (OSError, ValueError, json.JSONDecodeError) as e:
        print(f"retro_tally: {e}", file=sys.stderr)
        return 2
    if not rows:
        print(f"retro_tally: {a.log} has no rows, so nothing was counted", file=sys.stderr)
        return 2
    sys.stdout.write(render(*tally(rows, a.min)))
    odd = odd_verdicts(rows)
    if odd:
        print("\nCheck these verdicts, they were counted as sent back: " + ", ".join(f"{v} ({n})" for v, n in odd.items()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
