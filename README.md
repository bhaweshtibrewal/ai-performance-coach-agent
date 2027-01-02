<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="AI Performance Coach Agent: See what you keep correcting in your AI agent, then fix the instruction once. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# AI Performance Coach: correct your AI once, not every week

AI agent performance review: an AI agent skill for any AI assistant or agent.

<h3>See what you keep correcting in your AI agent, then fix the instruction once.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.5.4" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/ai-performance-coach-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of find_corrections.py on invented sessions: 7 of 32 messages were corrections and two instructions were typed in three sessions." width="100%"></picture></p>

</div>

**AI Performance Coach Agent** is a free, open-source AI agent skill. It finds every time you corrected your AI agent in the sessions you already have, shows what you keep repeating and writes the exact edit to its instructions. For several agents it adds a weekly retro and a scorecard. It works in any AI assistant or agent that loads the open Agent Skills format, local agents included (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>The fix is an exact edit</h3>

<img align="right" src="assets/row-1.svg" alt="The fix is an exact edit: quoted from the worked example" width="470">

Each repeated mistake gets the old wording, the new wording and a test to re-run.

<br clear="all">

<h3>The reason that repeats</h3>

<img align="right" src="assets/row-2.svg" alt="The reason that repeats: a captured run" width="470">

Keep a log and it counts which agent was sent back, how often and for what.

<br clear="all">

<h3>A quiet fortnight says so</h3>

<img align="right" src="assets/row-3.svg" alt="A quiet fortnight says so: a captured run" width="470">

When no reason repeats, it says that and leaves single incidents for you to judge by hand.

<br clear="all">

<h3>A bigger model is not the first answer</h3>

<img align="right" src="assets/row-4.svg" alt="A bigger model is not the first answer: quoted from the worked example" width="470">

It reads the send-backs first and recommends a model change only when the evidence points there.

<br clear="all">

**What it won't do:** choosing which model each task runs on as a cost policy (use the [Token Optimization Lead Agent](https://github.com/bhaweshtibrewal/token-optimization-lead-agent)) or reading raw usage and cost data (use the [Token Usage Analyst Agent](https://github.com/bhaweshtibrewal/token-usage-analyst-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

The skill makes an agent stop repeating its mistakes:

1. **Finds your corrections** in session logs or a chat export (`scripts/find_corrections.py`): the share in 100, per week and
   per kind. No work log needed.
2. **Finds what you keep typing.** An instruction typed in three or more sessions belongs in the agent's instructions.
3. **One edit per pattern**, with the old text, the new text and a task to run again.
4. **A number to beat.** Run it again after two weeks: the share falls or the edit goes.
5. **Kind to fix table.** Instructions change before the model does.
6. **A log and a tally** for several agents (`--worklog`, `scripts/retro_tally.py`).
7. **Grade one output** on six points, and a monthly goal report when you need one.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/ai-performance-coach-agent
cd ai-performance-coach-agent/examples
python3 ../skills/ai-performance-coach-agent/scripts/find_corrections.py --logs sessions --days 0 --show | sed -n "2,13p;23,25p"
python3 ../skills/ai-performance-coach-agent/scripts/retro_tally.py worklog.csv | sed -n 6,9p
python3 ../skills/ai-performance-coach-agent/scripts/retro_tally.py worklog2.csv
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/ai-performance-coach-agent
```

It works in any AI assistant or agent that loads the open Agent Skills format. The routes are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any AI assistant or agent that speaks MCP with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
npx -y bhaweshtibrewal-crew --only ai-performance-coach-agent
# the whole crew
npx -y bhaweshtibrewal-crew
```

Add the line as an MCP server in your assistant's settings. Setup lines for each kind of client are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

You get the share of corrections first, before any question. Then the skill asks whether it may read the lines. It reads
`.crew/profile.md` (shared by every crew member) and `.crew/ai-performance-coach-agent.md` if they exist and asks at most 2 short questions
with defaults. Skip any question, or say "reconfigure" later. No secrets are stored, only environment variable names.

## How it works

1. The skill is one folder: `skills/ai-performance-coach-agent/SKILL.md` plus 4 reference files that load only when a step needs them and one standard-library script.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is Markdown and two small Python scripts (standard library, no network): no binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Count first, then read, then judge. Never invent a number, a quote or an incident.
- Read the person's own lines only after a yes. Never put them in a file someone else will see.
- Two incidents make a pattern. One is enough when a customer saw it.
- Talk about the setup, not about fault. Sometimes the request was unclear: say so kindly.
- Change instructions before the model.
- You propose the edit. It is written only after a yes.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "I keep telling my AI assistant the same thing. Fix that."
- "Our writer agent keeps making the same mistake. Find out why."
- "How often do I have to correct my agent?"
- "Quality dropped after we changed the prompt. Is this a prompt regression?"
- "Run this week's retro on our agents."
- "Grade this output from the research agent."

## Example prompts

```text
Find what I had to correct in the last 30 days and give me one edit to my instructions.
Which instructions did I type again and again? Put them in CLAUDE.md after I say yes.
We changed the instructions two weeks ago. Did the corrections fall?
Here are ten outputs I sent back. Find the pattern and write the before and after.
```

```text
Build an agent scorecard for last month from agents/goals.md. Write "unmeasured" where we have no evidence.
```

```text
Our support agent wants a bigger model. Check the evidence against your fix table first.
```

</details>

<details>
<summary><b>What it does not do</b></summary>

## What the script does not do

`find_corrections.py` reads one coding agent's session logs (see Requirements) or a chat export. Without `--show` it prints counts and places only, never your words. It
knows English signal words, misses polite corrections and can take a harmless line for one.

</details>

<details>
<summary><b>Use it with any AI assistant or agent</b></summary>

## Use it with

AI Performance Coach Agent is one folder in the open Agent Skills format (`skills/ai-performance-coach-agent/SKILL.md`), so any AI assistant or agent that loads that format can use it as a skill. This repo's CI checks the format with the Agent Skills validator.

| Where you work | How to add it |
| --- | --- |
| A coding agent that loads skills | Copy `skills/ai-performance-coach-agent/` into `.agents/skills/` in the project or `~/.agents/skills/` for every project, or into the skills folder your agent's docs name |
| An assistant with a plugin marketplace | `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install ai-performance-coach-agent@bhaweshtibrewal` |
| A chat assistant that takes skill uploads | Upload the folder, a `.zip` of it (ready on the [latest release](https://github.com/bhaweshtibrewal/ai-performance-coach-agent/releases/latest)) or `SKILL.md` as a skill, with code execution on where it asks |
| A chat assistant without skills | Add `SKILL.md` to a project and ask it to follow the file |
| Any assistant that speaks MCP | Add `npx -y bhaweshtibrewal-crew --only ai-performance-coach-agent` as an MCP server |
| A local agent on a local model | Copy the folder into the agent's skills folder, the same way as a coding agent |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions |

One copy into the shared `.agents/skills/` folder serves every agent that reads it:

```bash
git clone https://github.com/bhaweshtibrewal/ai-performance-coach-agent
mkdir -p ~/.agents/skills && cp -R ai-performance-coach-agent/skills/ai-performance-coach-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. Some hosted assistants give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is AI Performance Coach Agent?

AI Performance Coach Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It makes a team of AI agents better every month with a weekly retro, a KPI scorecard per agent, a six-point review rubric and exact instruction edits.

### Does AI Performance Coach Agent work with my AI assistant?

Yes. AI Performance Coach Agent is a skill in the open Agent Skills format, so any AI assistant or agent that loads `SKILL.md` folders can use it: coding agents, chat assistants that take skill uploads and local agents. One that does not load skills can follow `AGENTS.md`. Every route is under [Use it with](#use-it-with).

### Can AI Performance Coach Agent run with a local model?

Yes, through any local agent that loads skills. Copy the folder into `~/.agents/skills/` (or the folder that agent's docs name), then start the agent on a local model.

### How is AI Performance Coach Agent installed?

Run `npx skills add bhaweshtibrewal/ai-performance-coach-agent`. The other routes are under [Install](#install): a plugin marketplace, a manual copy or `AGENTS.md`.

### Is AI Performance Coach Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install ai-performance-coach-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/ai-performance-coach-agent
/plugin install ai-performance-coach-agent@ai-performance-coach-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/ai-performance-coach-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/ai-performance-coach-agent
cp -R ai-performance-coach-agent/skills/ai-performance-coach-agent ~/.agents/skills/
```

For one project only, copy into `<project>/.agents/skills/` instead. An agent that reads skills from another folder names it in its docs.

### 5. Any other AI assistant or agent

Copy `skills/ai-performance-coach-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The routes are
under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/ai-performance-coach-agent/SKILL.md          the workflow (Agent Skills format)
skills/ai-performance-coach-agent/references/       playbooks, templates and checklists
skills/ai-performance-coach-agent/scripts/          retro_tally.py (standard library, read only)
tests/                            python3 tests/run_all.py
AGENTS.md                         the same workflow for other agents
tools/check_repo.py               lint: leaks, ids, contact details, house style
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   single-plugin marketplace
.github/workflows/check.yml       CI: lint, skill format check, gitleaks
CHANGELOG.md                      release notes
assets/                           header, demo and social preview images
llms.txt                          a short map of this repo for coding agents
CITATION.cff                      how to cite this repo
.github/repo-meta.json            GitHub description and topics
```

## Checking the repo

```bash
export CHECK_BANNED_WORDS=path/to/banned-words.txt   # your own private list, one word per line, never committed
python3 tools/check_repo.py --generic   # --generic: the video-study checks (post ids, view counts, captions) are off
gitleaks detect --source .
python3 tests/run_all.py   # the tests: standard library only, no network
pip install skills-ref && agentskills validate skills/ai-performance-coach-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Requirements

Its script reads one coding agent's session logs today: Claude Code format (`~/.claude/projects`). Other formats are not tested.

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/ai-performance-coach-agent/issues/new?template=agent-got-it-wrong.yml&agent=AI%20Performance%20Coach%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/ai-performance-coach-agent/edit/main/skills/ai-performance-coach-agent/SKILL.md), change it and press the green button. GitHub makes
  your own copy and the pull request.
- **Suggest an agent we do not have:** [open the form](https://github.com/bhaweshtibrewal/ai-agents/issues/new?template=request-an-agent.yml).

Every report gets an answer or a fix within 15 days. [How it works, in one page](https://github.com/bhaweshtibrewal/ai-agents/blob/main/CONTRIBUTING.md).

## About the maker

Built by **Bhawesh Tibrewal**, an AI entrepreneur helping the world adapt to AI. His ventures:

- **[Xtarvrse](https://xtarvrse.com)**: starts and runs AI companies, one for each problem people face with AI.
- **[Quayutec](https://quayutec.com)**: one room where AI agents, tools and people work together.
- **[Xtarwall](https://xtarwall.com)**: agentic security for everything you ship.

Want help getting more from this skill, or a version tuned to your team? Connect with Bhawesh on
[LinkedIn](https://www.linkedin.com/in/bhaweshtibrewal), [GitHub](https://github.com/bhaweshtibrewal) or
[bhaweshtibrewal.com](https://bhaweshtibrewal.com).

## Licence

Apache License 2.0. See `LICENSE` and `NOTICE`. To cite this repo, use `CITATION.cff`.

AI Performance Coach Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
