"""Corrections found in invented sessions, and the tally mistakes that must not come back."""
import contextlib
import io
import json
import os
import pathlib
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "skills" / "ai-performance-coach-agent" / "scripts"
sys.path.insert(0, str(SCRIPTS))
import find_corrections as F  # noqa: E402
import retro_tally as T  # noqa: E402


def call(mod, *args):
    o, e = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(o), contextlib.redirect_stderr(e):
        code = mod.main([str(x) for x in args])
    return code, o.getvalue(), e.getvalue()


def said(text, day=1, **more):
    return {"type": "user", "cwd": "/w/app", "timestamp": f"2026-09-{day:02d}T10:00:00Z", "message": {"content": text}, **more}


def logs(**files):
    d = pathlib.Path(tempfile.mkdtemp())
    for name, rows in files.items():
        (d / (name + ".jsonl")).write_text("".join((r if isinstance(r, str) else json.dumps(r)) + "\n" for r in rows))
    return d


def csvfile(text, enc="utf-8"):
    p = pathlib.Path(tempfile.mkdtemp()) / "log.csv"
    p.write_bytes(text.encode(enc))
    return p


def test_example_matches_the_worked_example():
    code, out, _ = call(F, "--logs", ROOT / "examples" / "sessions", "--today", "2026-09-12", "--show")
    assert code == 0 and out.strip() in (SCRIPTS.parent / "references" / "worked-example.md").read_text()


def test_no_word_is_printed_without_show():
    d = logs(a=[said("hello"), said("I told you to call Ms Example")])
    code, out, _ = call(F, "--logs", d, "--days", 0)
    assert code == 0 and "1 of 2" in out and "Example" not in out


def test_show_masks_addresses_keys_and_numbers():
    line = "I told you: write to jane@" + "example.com with abcd1234" + "efgh5678ijkl9012 or +31 20 123" + " 4567"
    _, out, _ = call(F, "--logs", logs(a=[said("x"), said(line)]), "--days", 0, "--show")
    assert "<mail>" in out and "<key>" in out and "<number>" in out and "jane" not in out


def test_what_is_not_a_correction():
    rows = [said("undo this feature"),                                                  # the first message of a session
            said([{"type": "tool_result", "tool_use_id": "t", "content": "not working"}]),   # a tool result
            said("```\nI told you\n```\nplease run this"), said("that is wrong " * 200),     # code, a pasted text
            said("I told you", isMeta=True), said("I told you", isSidechain=True), said("there is no rush")]
    code, out, _ = call(F, "--logs", logs(a=rows), "--days", 0)
    assert code == 0 and "CORRECTIONS: 0 of 4" in out


def test_a_copied_session_counts_once():
    rows = [said("x", uuid="1"), said("I told you", uuid="2")]
    assert "1 of 2" in call(F, "--logs", logs(a=rows, b=rows), "--days", 0)[1]


def test_nothing_read_is_never_ok():
    assert call(F, "--logs", "/no/such")[0] == 2
    code, out, err = call(F, "--logs", logs(a=["not json"]))
    assert code == 2 and not out and "1 files read, no message typed" in err
    assert call(F, "--chat", csvfile("just some text\n"))[0] == 2


def test_chat_text_and_export():
    p = csvfile("You: write a mail\nAI: done\nYou said: that is wrong,\nthe date is old\n**User:** ok\n")
    assert "CORRECTIONS: 1 of 3" in call(F, "--chat", p)[1]
    node = lambda i, who, text: {"message": {"author": {"role": who}, "create_time": 1.7e9 + i, "content": {"parts": [text]}}}  # noqa: E731
    p = csvfile(json.dumps([{"mapping": {"b": node(3, "user", "it does not work"), "a": node(1, "user", "make a sheet"), "c": node(2, "assistant", "ok")}}]))
    assert "CORRECTIONS: 1 of 2" in call(F, "--chat", p, "--days", 0)[1]


def test_worklog_feeds_the_tally_and_is_never_overwritten():
    d = logs(a=[said("x"), said("I told you, again"), said("I said so")])
    out = pathlib.Path(tempfile.mkdtemp()) / "w.csv"
    assert call(F, "--logs", d, "--days", 0, "--worklog", out)[0] == 0
    code, text, _ = call(T, out)
    assert code == 0 and "| app | 3 | 2 |" in text and "Pattern: app / instruction repeated" in text
    assert call(F, "--logs", d, "--days", 0, "--worklog", out)[0] == 2


def test_tally_names_the_line_with_a_loose_comma():
    code, _, err = call(T, csvfile("agent,task,verdict,reason\na,1,no,late\na,2,no,too long, wrong tone\n"))
    assert code == 2 and "line 3" in err and "quotes" in err


def test_tally_full_stop_case_and_unknown_words():
    code, out, _ = call(T, csvfile("agent,task,verdict,reason\na,1,Accepted.,\na,2,SENT BACK,late\na,3,meh,late\n"))
    assert code == 0 and "| a | 3 | 2 |" in out and "counted as sent back: meh (1)" in out


def test_tally_hard_files():
    assert call(T, csvfile(""))[0] == 2 and call(T, csvfile("agent,task,verdict,reason\n"))[0] == 2
    assert "| a | 1 | 1 |" in call(T, csvfile("agent;task;verdict;reason\na;1;no;1,234.50 on 2026-09-01\n", "utf-16"))[1]
    assert "| a | 1 | 1 |" in call(T, csvfile('﻿Agent,Task,Verdict,Reason\na,1,no,"too long, ""salesy"""\n'))[1]


def test_files_older_than_the_period_are_skipped_and_said():
    d = logs(old=[said("x")], new=[said("y")])
    os.utime(d / "old.jsonl", (1e9, 1e9))
    _, out, _ = call(F, "--logs", d, "--today", "2026-09-12")
    assert "1 messages you typed" in out and "1 older files not opened" in out


def test_scripts_and_notices_are_not_a_person():
    line = "always write the report in plain english"
    rows = [said(line, promptSource="sdk", entrypoint="sdk-cli"), said("it does not work", origin={"kind": "task-notification"})]
    d = logs(a=rows, b=rows, c=rows + [said("hello", origin={"kind": "human"}), said("why do i need to say this again")])
    _, out, _ = call(F, "--logs", d, "--days", 0)
    assert "2 messages you typed" in out and "6 messages not typed by a person" in out
    assert "CORRECTIONS: 1 of 2" in out and "SESSIONS: 0" in out


def test_project_flag_finds_folders_with_marks_or_long_names():
    for name in ("Tom's app (v2)", "customer-portal-redesign-workspace-2026-q4-final"):
        d = logs(a=[said("hi", cwd="/w/" + name), said("that is wrong", cwd="/w/" + name)])
        code, out, _ = call(F, "--logs", d, "--days", 0, "--project", name)
        assert code == 0 and "1 of 2" in out, name
