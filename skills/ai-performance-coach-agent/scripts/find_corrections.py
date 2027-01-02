#!/usr/bin/env python3
"""Find every time you had to correct your AI agent, from the logs you already have. Reads only, unless you ask for a log file.

  python3 find_corrections.py                              your Claude Code sessions, last 30 days
  python3 find_corrections.py --logs DIR --days 90         another folder or period (0 = everything)
  python3 find_corrections.py --chat export.txt            a chat with lines that start with You: or User:, or conversations.json
  python3 find_corrections.py --worklog worklog.csv        also write the log that retro_tally.py counts
  python3 find_corrections.py --show                       print your own lines too, with addresses and keys masked

It gives the share of your requests that were corrections per week and per kind. It also lists what you typed in three or
more sessions. Those belong in the agent's instructions. Run it again after an edit: the share should fall.
Without --show it prints counts and places only, never a word you wrote.
Limits: it knows English signal words. It misses polite or indirect corrections and takes some harmless lines for one, so look
at the lines before you change anything. The share is a lower bound: compare it with itself over time, not with somebody else's. It cannot tell whether you or the agent was right.
Exit codes: 0 printed, 2 nothing could be read. Python 3.9 or newer, standard library only.
"""
import argparse
import csv
import json
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path

# The first kind that matches wins, so the more telling kinds stand first.
KINDS = [
    ("instruction repeated", r"\b(i|we) (already |just )?(said|told you|asked you|asked for)\b|\bas i said\b|\bhow many times\b|\bonce again\b|^again\b|\bi keep (telling|saying|asking)\b|\bstop (doing|adding|using|asking|writing)\b|\bwhy .{0,40}\b(again|every ?(day|time)|repeatedly|always|keep)\b"),
    ("went beyond the request", r"\b(i|we) (did ?n.?t|did not|never) ask(ed)?\b|\bwhy did you (change|delete|remove|add|touch|rename|create)|\b(do ?n.?t|do not) touch\b|\bleave .{1,40} alone\b|\bonly (change|touch|edit) "),
    ("said done, was not", r"\bstill (broken|failing|fails|does ?n.?t|does not|not|the same|missing|wrong)\b|\b(does ?n.?t|does not|did ?n.?t|did not) work\b|\bnot working\b|\bsame (error|problem|issue|bug)\b|\byou said (it|that|this|you)\b"),
    ("step left out", r"\byou (forgot|missed|skipped|left out|did ?n.?t (finish|do|run|add|update|include))\b|\bnot (done|finished|complete)\b|\bincomplete\b"),
    ("undo", r"\b(undo|revert|roll (it |that |this )?back|put (it|that|this) back|restore)\b"),
    ("wrong result", r"\b(that|this|it)( is|.?s) (wrong|incorrect|not right|not correct|not what)\b|\bnot what i\b|\bwrong (file|number|date|name|folder|account|page|version|answer|one)\b|^(no|nope|wrong)\b[ ,.!:]|\bi (do ?n.?t|do not) (like|want|appreciate)\b|\b(looks?|feels?) (bad|wrong|off|cheap|ugly|broken)\b|\bnot (good|clear) (enough|at all)\b"),
    ("too long or wrong form", r"\b(too long|too short|make it shorter|too complicated|wrong format|wrong language|simpler please|plain english)\b"),
]
KINDS = [(n, re.compile(p, re.I | re.M)) for n, p in KINDS]
STOPPED = "stopped by hand"
SMALL = set("a an the this that these those it its is are be to of in on at for and or but with from as by i me my we our you your please can could would should do does not no so just now then if".split())


def own_words(text):
    """What the person typed, without code, quotes, pasted tags and links."""
    text = re.sub(r"(```|~~~).*?(\1|\Z)", " ", text, flags=re.S)
    text = re.sub(r"<([a-z][\w-]*)>.*?</\1>", " ", text, flags=re.S)
    text = re.sub(r"^\s*>.*$|https?://\S+|`[^`\n]*`", " ", text, flags=re.M)
    return text.strip()


def kind_of(text):
    if text.startswith("[Request interrupted"):
        return STOPPED
    words = own_words(text)
    if not words or len(words) > 1500:  # a pasted document is not a correction
        return None
    return next((name for name, rx in KINDS if rx.search(words)), None)


def mask(text):
    text = re.sub(r"[\w.+-]+@[\w-]+\.[\w.-]+", "<mail>", " ".join(own_words(text).split()))
    text = re.sub(r"(?=[\w/+=-]*\d)[\w/+=-]{20,}", "<key>", text)
    return re.sub(r"\+?\d[\d ()-]{7,}\d", "<number>", text)[:160]


def parse_ts(v):
    try:
        t = datetime.fromisoformat(str(v).replace("Z", "+00:00"))
    except ValueError:
        return None
    return t if t.tzinfo else t.replace(tzinfo=timezone.utc)


def text_of(content):
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        if any(isinstance(b, dict) and b.get("type") == "tool_result" for b in content):
            return ""
        return "\n".join(b["text"] for b in content if isinstance(b, dict) and isinstance(b.get("text"), str))
    return ""


def folder(path):
    """The short, safe folder name a session is filed under (also applied to --project, so both sides match)."""
    return re.sub(r"[^\w .-]", "?", re.split(r"[\\/]", str(path))[-1])[:40]


def from_logs(root, stats, since=None):
    """(session, place, time, project, text) for each message a person typed in a main session."""
    seen = set()
    for path in sorted(root.rglob("*.jsonl")):
        if "subagents" in path.parts:
            continue  # there the "user" is another agent
        try:
            if since and path.stat().st_mtime < since.timestamp():  # a file last written before the period cannot hold a call from it
                stats["older files not opened"] += 1
                continue
            lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
        except OSError:
            stats["files not readable"] += 1
            continue
        stats["files"] += 1
        for no, raw in enumerate(lines, 1):
            try:
                ev = json.loads(raw) if raw.strip() else None
            except ValueError:
                stats["lines that are not JSON"] += 1
                continue
            if not isinstance(ev, dict) or ev.get("type") != "user" or ev.get("isSidechain") or ev.get("isMeta") or ev.get("isCompactSummary"):
                continue
            origin = ev.get("origin").get("kind") if isinstance(ev.get("origin"), dict) else ev.get("origin")
            if (origin or "human") != "human" or ev.get("promptSource") in ("sdk", "system") or str(ev.get("entrypoint", "")).startswith("sdk") and not origin:
                stats["messages not typed by a person"] += 1  # a script, a schedule or a notice from the tool
                continue
            msg = ev.get("message") if isinstance(ev.get("message"), dict) else {}
            text = text_of(msg.get("content")).strip()
            if not text or text.startswith(("<", "Caveat:", "/")) and not own_words(text):
                continue
            if ev.get("uuid"):
                if ev["uuid"] in seen:  # a resumed session copies earlier lines
                    continue
                seen.add(ev["uuid"])
            yield path.stem, f"{path.stem[:8]}:{no}", parse_ts(ev.get("timestamp")), folder(ev.get("cwd") or "agent") or "agent", text


def from_chat(path, stats):
    raw = path.read_bytes()
    text = raw.decode("utf-16" if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else "utf-8-sig", errors="replace")
    stats["files"] += 1
    if text.lstrip()[:1] in "[{":
        data = json.loads(text)
        for n, chat in enumerate(data if isinstance(data, list) else [data], 1):
            nodes = chat.get("mapping") if isinstance(chat, dict) and isinstance(chat.get("mapping"), dict) else {}
            msgs = [x["message"] for x in nodes.values() if isinstance(x, dict) and isinstance(x.get("message"), dict)]
            for k, m in enumerate(sorted(msgs, key=lambda m: m.get("create_time") or 0), 1):
                if (m.get("author") or {}).get("role") == "user":
                    parts = (m.get("content") or {}).get("parts") or []
                    when = datetime.fromtimestamp(m["create_time"], timezone.utc) if m.get("create_time") else None
                    said = "\n".join(p for p in parts if isinstance(p, str)).strip()
                    if said:
                        yield f"chat {n}", f"chat {n}:{k}", when, "chat", said
        return
    who, buf, start = None, [], 0
    for no, line in enumerate(text.splitlines() + ["End:"], 1):
        m = re.match(r"\s*\**(you|user|me|human|assistant|ai|chatgpt|claude|gemini|copilot|end)( said)?\**\s*:\**\s*(.*)", line, re.I)
        if m:
            if who in ("you", "user", "me", "human") and "\n".join(buf).strip():
                yield "chat", f"line {start}", None, "chat", "\n".join(buf).strip()
            who, buf, start = m[1].lower(), [m[3]], no
        elif who:
            buf.append(line)


def standing_orders(turns, least=3):
    """Sentences typed in several sessions, also with small changes in wording."""
    groups, index = [], defaultdict(set)
    for session, place, _, _, text in turns:
        if len(text) > 1500 or text.startswith("[Request interrupted"):  # a pasted brief is not an instruction typed again
            continue
        for s in re.split(r"(?<=[.!?])\s+|\n+", own_words(text)):
            words = frozenset(w for w in re.findall(r"[a-z0-9']+", s.lower()) if w not in SMALL)
            if not 3 <= len(words) <= 25:
                continue
            near = Counter(g for w in words for g in index[w])
            best = max(near, key=lambda g: near[g] / len(words | groups[g][0]), default=None)
            if best is None or near[best] / len(words | groups[best][0]) < 0.7:
                best = len(groups)
                groups.append((words, set(), [], s))
                for w in words:
                    index[w].add(best)
            groups[best][1].add(session)
            groups[best][2].append(place)
    return sorted((g for g in groups if len(g[1]) >= least), key=lambda g: -len(g[1]))


def main(argv=None):
    for s in (sys.stdout, sys.stderr):
        if hasattr(s, "reconfigure"):
            s.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--logs", default="~/.claude/projects")
    ap.add_argument("--chat", help="a chat as text or the conversations.json of a data export")
    ap.add_argument("--days", type=int, default=30)
    ap.add_argument("--today", help="YYYY-MM-DD, for a repeatable run")
    ap.add_argument("--project", help="only sessions in a folder with this name")
    ap.add_argument("--worklog", help="write agent, task, verdict, reason for retro_tally.py; the file must not exist yet")
    ap.add_argument("--show", action="store_true", help="print the lines themselves, masked")
    a = ap.parse_args(argv)
    stats, now = Counter(), parse_ts(a.today + "T23:59:59") if a.today else datetime.now(timezone.utc)
    if now is None:
        print("find_corrections: --today must look like 2026-12-31", file=sys.stderr)
        return 2
    if a.worklog and Path(a.worklog).exists():
        print(f"find_corrections: {a.worklog} exists already. Give a new name, nothing is overwritten", file=sys.stderr)
        return 2
    src = Path(a.chat or a.logs).expanduser()
    if not (src.is_file() if a.chat else src.is_dir()):
        print(f"find_corrections: {'no file' if a.chat else 'no folder'} {src}", file=sys.stderr)
        return 2
    since = now - timedelta(days=a.days) if a.days else None
    try:
        turns = list(from_chat(src, stats) if a.chat else from_logs(src, stats, since))
    except (ValueError, OSError) as e:
        print(f"find_corrections: cannot read {src.name}: {type(e).__name__}", file=sys.stderr)
        return 2
    turns = [t for t in turns if (not since or not t[2] or since <= t[2] <= now) and (not a.project or t[3] == folder(a.project))]
    if not turns:
        print(f"find_corrections: nothing to count. {stats['files']} files read, no message typed by a person" + (f" in the last {a.days} days" if a.days else "")
              + (". A chat text needs lines that start with You: or User:" if a.chat else ""), file=sys.stderr)
        return 2
    asked, first = [], set()
    for t in turns:
        kind = kind_of(t[4]) if t[0] in first else None  # the first message of a session cannot correct anything
        first.add(t[0])
        asked.append((*t, kind))
    wrong = [t for t in asked if t[5]]
    kinds = Counter(t[5] for t in wrong)
    skipped = ", ".join(f"{v} {k}" for k, v in stats.items() if k != "files" and v)
    print(f"READ {stats['files']} files, {len(first)} sessions, {len(asked)} messages you typed" + (f". Skipped: {skipped}" if skipped else ""))
    print(f"CORRECTIONS: {len(wrong)} of {len(asked)}, {100 * len(wrong) / len(asked):.0f} in 100")
    weeks = defaultdict(lambda: [0, 0])
    for t in asked:
        if t[2]:
            y, w, _ = t[2].isocalendar()
            weeks[f"{y}-W{w:02d}"][0] += 1
            weeks[f"{y}-W{w:02d}"][1] += bool(t[5])
    for w in sorted(weeks)[-8:]:
        n, bad = weeks[w]
        print(f"  {w}  {bad:>3} of {n:<4} {100 * bad / n:>3.0f} in 100")
    for kind, n in kinds.most_common():
        rows = [t for t in wrong if t[5] == kind]
        print(f"\n{kind}: {n} in {len({t[0] for t in rows})} sessions")
        for t in rows[-3:]:
            print(f"  {t[1]}" + (f"  \"{mask(t[4])}\"" if a.show and kind != STOPPED else ""))
    orders = standing_orders(turns)
    print(f"\nTYPED IN 3 OR MORE SESSIONS: {len(orders)}" + (". A rule among them belongs in the agent's instructions" if orders else ""))
    for words, sessions, places, sample in orders[:10]:
        print(f"  {len(sessions)} sessions: " + (f"\"{mask(sample)}\"" if a.show else f"{len(words)} key words, last at {places[-1]}"))
    if a.worklog:
        with open(a.worklog, "x", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh)
            w.writerow(["agent", "task", "verdict", "reason"])
            for t in asked:
                w.writerow([t[3], t[1], "sent back" if t[5] else "accepted", t[5] or ""])
        print(f"\nWROTE {a.worklog}: {len(asked)} rows. \"accepted\" only means that no correction was found. Check the reasons, then run retro_tally.py on it")
    if not a.show and wrong:
        print("\nLook before you judge: --show prints the lines, with addresses and keys masked.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
