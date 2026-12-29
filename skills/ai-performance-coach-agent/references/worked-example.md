# Worked example (invented)

A 15-person software company runs four AI agents: research, writer, support and a release-notes agent. Every number
below is invented.

## 1. Count

The team exports two weeks of the work log to `worklog.csv` (64 rows) and runs `python3 S/retro_tally.py worklog.csv`.

```text
agent            runs  sent back
writer             22          6
research           18          2
support            16          1
release-notes       8          0

Flags (reason seen 2+ times for one agent):
writer / no delivery note     4
research / unopened source    2
```

## 2. Find the cause

- Writer, no delivery note, 4 times. Its instructions end at "write the draft". Nothing says where the note goes.
  Cause: a missing finish line.
- Research, unopened source, 2 times. Instructions say "cite sources" but not "open them first". Cause: a step the
  instructions never mention.

## 3. Pick the fix (step 5 table)

Both are "skipped steps", so both get an instruction edit. No model change.

```text
Pattern: writer / weeks 9-10
Count: 4
Change: in instructions, section "Finish"
  Before: "Write the draft."
  After:  "Write the draft. Save a delivery note next to it with what changed, sources and open questions."
Test: re-run the 4 sent-back requests. Success means 4 of 4 have a note.
```

## 4. Re-test

The maintainer applies both edits. The writer re-runs 4 requests: 4 of 4 have a note. Research re-runs 2: both quotes
match their pages. Next tally (weeks 11-12): writer sent back 2 of 21, none for a missing note.

## 5. Monthly scorecard line

| Agent | Goal | Grade | Evidence |
|---|---|---|---|
| writer agent | delivery note on every hand-back | hit (21 of 21 after the fix) | tally weeks 11-12 |

## 6. One model question

Support asked for a bigger model. The tally shows 1 send-back in 16 runs, a format slip. Table row "format drift"
says instruction edit plus an example, not a model change. Recommendation: add one filled reply to its reference file.
