# Weekly pattern review

## Gather
- The work log for the week.
- Rejected work and what the reviewer said.
- Times an agent handed work to a human.
- Actions blocked by a permission or safety check.
- Claims that turned out to be false.

No log yet? `scripts/find_corrections.py --worklog worklog.csv` writes one from the sessions.

## When it is a pattern
- A mistake type appears two or more times in the week.
- Or it appears once with serious impact, such as a false claim that reached a customer.

## Common causes in the setup
- A step the instructions never mention.
- A finish line that is vague or missing.
- No reference file for something the agent needs.
- A tool that is missing or lacks permission.
- A model that is too weak for the judgement asked of it.
- A gap between agents or people (unclear hand-off, missing approval, bad timing).

## Pattern entry

```text
Pattern: <agent> / <week>
Incidents: <short description with links>
Count: <n>
Cause: <which gap in the setup>
Change: in <file and section>
  Before: "<current wording>"
  After:  "<new wording>"
Test: <task to re-run and what success looks like>
```

## Example (made up)
Incidents: the research agent twice quoted a web page it had not opened. The quotes were wrong.
Cause: its instructions said "cite sources" but never said to open a source before quoting it.
Change: add "Open each source and copy the quote from the page. If you cannot open it, mark the claim unverified."
Test: re-run last week's research request. Success means every quote matches its page.

The review is complete when each pattern has incidents, a cause and a before and after change.

## Correction classes from transcripts

`scripts/find_corrections.py` sorts what it finds into seven kinds plus "stopped by hand". For a review by hand, read the
human's pushback in the period (read-only, in-scope projects only) and sort it:

| Class | Example signal |
|---|---|
| Re-ask | "again", the same question asked twice |
| Explanation not followed | the human repeats an instruction already given |
| Chore pushed to the human | a step a tool or the browser could have done |
| Wrong account or window | an action taken in the wrong place |
| Data or claim error | a wrong number, date or fact |
| Positioning drift | copy that left the agreed message |
| Built before the reference | work started before the given reference was read |

- Count each class per review cycle (default two weeks), with the days it repeated.
- Give each class a mechanism owner: a hook, a script, a template or a named role.
- A coaching rule whose class count does not move over two cycles is archived or turned into an automatic check.
