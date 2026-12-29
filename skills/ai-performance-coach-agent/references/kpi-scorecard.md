# Monthly goal report

## Steps
1. List each agent with its goals. Two to four goals per agent keeps the report readable.
2. Find evidence for each goal in logs, trackers, reviewer comments or timestamps.
3. Grade each goal: **hit**, **close**, **missed** or **unmeasured**. Do not guess.
4. Count runs, rejections and human hand-offs per agent.
5. End each row with one suggestion: keep as is, fix (link the pattern) or change model (link the evidence).

## Row format

```text
| Agent | Goal | Grade | Evidence |
|---|---|---|---|
| <agent> | <goal 1> | hit | <link> |
| <agent> | <goal 2> | unmeasured | none yet |
| <agent> | volume | runs <n> / rejected <n> / handed to human <n> | <link> |
| <agent> | suggestion | <keep / fix / change model> | <link> |
```

## Goals that work for AI agents
- Share of work accepted on first review.
- Share of claims that link to a source.
- Time from request to delivery.
- Share of deliveries with a complete hand-back note.
- Mistakes that return after a fix (target zero).

## Unmeasured goals
A goal still unmeasured after two months needs a measure. Suggest a logging habit, a new tracker field or an automatic
count.

## Filled example (invented)

A small team runs three agents. This is the March report.

| Agent | Goal | Grade | Evidence |
|---|---|---|---|
| research agent | 90% accepted on first review | hit (46 of 50, 92%) | review log rows 1-50 |
| research agent | every claim links a source | hit (0 unlinked in a 10-output sample) | sample sheet |
| research agent | volume | runs 50 / rejected 4 / handed to human 1 | work log |
| research agent | suggestion | keep | none needed |
| writer agent | 85% accepted on first review | close (33 of 40, 82%) | review log |
| writer agent | delivery note on every hand-back | missed (31 of 40) | hand-back folder count |
| writer agent | volume | runs 40 / rejected 7 / handed to human 2 | work log |
| writer agent | suggestion | fix: pattern "missing delivery note" | retro week 11 |
| support agent | reply within 2 hours | unmeasured (second month) | none yet |
| support agent | volume | runs 120 / rejected 6 / handed to human 9 | work log |
| support agent | suggestion | measure: log request and reply times in two new tracker fields | proposal below |

Proposed measure for the support agent: add `received_at` and `replied_at` to each tracker row. The goal is graded
next month from the median of the difference.

The report is complete when every goal of every agent has a grade and either evidence or "unmeasured".
