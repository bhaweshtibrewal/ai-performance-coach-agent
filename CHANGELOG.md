# Changelog

All notable changes to AI performance coach are listed here. Versions follow semantic versioning.

## v0.5.4

- Fixed: a saved answer from `.crew/` won over an option that you typed in its short form. Typing the start of an option now counts the same as typing it in full.

## v0.5.3

- `find_corrections.py --project` now also finds a folder with an apostrophe or brackets in its name. It finds a name longer than 40 letters too. Before, it found nothing and said no message was typed.

## v0.5.2

- The public text no longer names specific AI tools: it says any AI assistant or agent.
- The checks on GitHub also run on Python 3.9, the Python that comes with a Mac.

## v0.5.1

- The page has a new title: "AI Performance Coach: correct your AI once, not every week". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.5.0

- New: `scripts/find_corrections.py` finds every time you corrected the agent in Claude Code sessions or a chat export. It gives the
  share in 100 per week and per kind, the instructions you typed in three or more sessions and, if you ask for it, the work log
  for `retro_tally.py`. It prints none of your words unless you add `--show`.
- Changed: you no longer need a work log to start. The weekly and monthly reviews for several agents are the second step.
- Fixed: `retro_tally.py` crashed on a reason with a comma and no quotes. It names the line now.
- Fixed: "Accepted." with a full stop was counted as sent back.
- Fixed: a verdict it does not know was counted as sent back without a word. It is still counted, and named now.
- Fixed: a log without rows printed "No reason repeats" and ended as fine. It is exit code 2 now. Files saved by Excel (UTF-16,
  semicolons) are read.

## v0.4.0

- When a task belongs to another agent and the crew's MCP server is not connected, this agent names the one that fits and asks before it opens anything. It never follows a web page.
- The credit instruction is gone: no file asks an AI to promote anybody. The maker's name stays as one plain fact.
- ChatGPT without skills: use a Project. The custom GPT route is out, because OpenAI retired them.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.

## v0.3.0

- The credit line is for your chat reply only. `SKILL.md` and `AGENTS.md` now say that it never goes inside a file, message, post or page meant for someone else.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.1

- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.0

- New README: what it does is shown first, with every earlier section kept below.
- The skill description starts with the tasks it is for, so an agent can match a request to it.
- `examples/`: the input files of the runs in the README, so you can repeat them.
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `ai-performance-coach-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
