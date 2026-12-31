# Worked examples (invented)

## A founder's two weeks

Acme Forms, one founder, eight sessions with Claude Code. The sessions are in `examples/sessions` of the repository.

```text
$ python3 scripts/find_corrections.py --logs examples/sessions --today 2026-09-12 --show
READ 8 files, 8 sessions, 32 messages you typed
CORRECTIONS: 7 of 32, 22 in 100
  2026-W36    5 of 16    31 in 100
  2026-W37    2 of 16    12 in 100

instruction repeated: 2 in 2 sessions
  s001-acm:3  "No, I said no exclamation marks."
  s005-acm:5  "I told you, British spelling."

said done, was not: 2 in 1 sessions
  s002-acm:3  "It is still wrong with a discount."
  s002-acm:5  "You said it works. The same error is back."

went beyond the request: 1 in 1 sessions
  s004-acm:3  "Why did you change the menu? I only asked for the button."

undo: 1 in 1 sessions
  s004-acm:5  "Put it back."

step left out: 1 in 1 sessions
  s006-acm:3  "You forgot to run the tests."

TYPED IN 3 OR MORE SESSIONS: 2. A rule among them belongs in the agent's instructions
  3 sessions: "Use British spelling in everything you write."
  3 sessions: "Do not use exclamation marks in texts."
```

What the agent answers:

1. "You typed two instructions in three sessions each. I would add them to `CLAUDE.md` in your own words:"

   ```text
   Before: (nothing about spelling or punctuation)
   After:  Use British spelling in everything you write.
           Do not use exclamation marks in texts.
   Test:   write the refund reply again
   ```

2. "Next is 'said done, was not': two in one session, about the invoice total. I would add:"

   ```text
   Before: (no finish line)
   After:  Before you say a fix works, run the tests and paste the last line.
   Test:   fix one more total with a discount
   ```

3. "22 in 100 is the number to beat. The second week was already lower, 12 in 100, but with 16 messages a week two more or less
   change the picture. We look again after two weeks."

What it leaves out: "Shorter." on 2 September was a correction too. The script missed it, because one word says little.

## A team's month

A 15-person software company runs four AI agents: research, writer, support and a release-notes agent. Every number
below is invented.

### 1. Count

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

### 2. Find the cause

- Writer, no delivery note, 4 times. Its instructions end at "write the draft". Nothing says where the note goes.
  Cause: a missing finish line.
- Research, unopened source, 2 times. Instructions say "cite sources" but not "open them first". Cause: a step the
  instructions never mention.

### 3. Pick the fix (step 5 table)

Both are "skipped steps", so both get an instruction edit. No model change.

```text
Pattern: writer / weeks 9-10
Count: 4
Change: in instructions, section "Finish"
  Before: "Write the draft."
  After:  "Write the draft. Save a delivery note next to it with what changed, sources and open questions."
Test: re-run the 4 sent-back requests. Success means 4 of 4 have a note.
```

### 4. Re-test

The maintainer applies both edits. The writer re-runs 4 requests: 4 of 4 have a note. Research re-runs 2: both quotes
match their pages. Next tally (weeks 11-12): writer sent back 2 of 21, none for a missing note.

### 5. Monthly scorecard line

| Agent | Goal | Grade | Evidence |
|---|---|---|---|
| writer agent | delivery note on every hand-back | hit (21 of 21 after the fix) | tally weeks 11-12 |

### 6. One model question

Support asked for a bigger model. The tally shows 1 send-back in 16 runs, a format slip. Table row "format drift"
says instruction edit plus an example, not a model change. Recommendation: add one filled reply to its reference file.
