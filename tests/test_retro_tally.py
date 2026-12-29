"""Tests for retro_tally.py. No network, no files outside a temp folder."""
import importlib.util
import pathlib
import tempfile

P = pathlib.Path(__file__).resolve().parents[1] / "skills/ai-performance-coach-agent/scripts/retro_tally.py"
spec = importlib.util.spec_from_file_location("retro_tally", P)
rt = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rt)

CSV = """agent,task,verdict,reason
Writer,t1,sent back,No delivery note
writer,t2,rejected, no delivery  note
writer,t3,accepted,
research,t4,rejected,unopened source
research,t5,pass,
"""


def test_csv_counts_and_normalises():
    runs, back, reasons, flags = rt.tally(rt.parse(CSV))
    assert runs["writer"] == 3 and back["writer"] == 2
    assert reasons[("writer", "no delivery note")] == 2


def test_flag_threshold():
    _, _, _, flags = rt.tally(rt.parse(CSV), minimum=2)
    assert flags == [(("writer", "no delivery note"), 2)]
    _, _, _, flags1 = rt.tally(rt.parse(CSV), minimum=1)
    assert len(flags1) == 2


def test_jsonl_input():
    text = '{"agent":"a","task":"x","verdict":"ok","reason":""}\n{"agent":"a","task":"y","verdict":"no","reason":"late"}\n'
    runs, back, _, _ = rt.tally(rt.parse(text))
    assert runs["a"] == 2 and back["a"] == 1


def test_missing_column_raises():
    try:
        rt.parse("agent,task,verdict\na,b,c\n")
    except ValueError as e:
        assert "reason" in str(e)
    else:
        raise AssertionError("expected ValueError")


def test_render_has_pattern_entry_per_flag():
    out = rt.render(*rt.tally(rt.parse(CSV)))
    assert out.count("Pattern: ") == 1 and "Pattern: writer / no delivery note" in out


def test_main_exit_codes():
    with tempfile.TemporaryDirectory() as d:
        good = pathlib.Path(d, "log.csv"); good.write_text(CSV)
        bad = pathlib.Path(d, "bad.csv"); bad.write_text("agent\nx\n")
        assert rt.main([str(good)]) == 0
        assert rt.main([str(bad)]) == 2

def test_review_verdict_words_count_as_accepted():
    text = "agent,task,verdict,reason\na,1,SHIP,\na,2,approve with fixes,\na,3,merged,\na,4,send back,late\n"
    runs, back, _, _ = rt.tally(rt.parse(text))
    assert runs["a"] == 4 and back["a"] == 1
