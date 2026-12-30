<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="AI Performance Coach Agent: Weekly retros and monthly scorecards that make AI agents better. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# AI Performance Coach Agent: AI agent performance review

<h3>Find the missing line in an agent's instructions that keeps getting its work sent back.</h3>

Works in Claude Code, ChatGPT, Gemini, Codex, Cursor and GitHub Copilot.

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.3.0" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/ai-performance-coach-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of retro_tally.py: the writer agent was sent back 4 times for the same reason and gets a ready pattern entry." width="100%"></picture></p>

</div>

**AI Performance Coach Agent** is a free, open-source AI agent skill. It makes a team of AI agents better every month with a weekly retro, a KPI scorecard per agent, a six-point review rubric and exact instruction edits. It works in any agent that loads the open Agent Skills format: Claude Code and the Claude apps, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>A quiet fortnight says so</h3>

<img align="right" src="assets/row-1.svg" alt="A quiet fortnight says so: a captured run" width="470">

When no reason repeats, it says that and leaves single incidents for you to judge by hand.

<br clear="all">

<h3>The fix is an exact edit</h3>

<img align="right" src="assets/row-2.svg" alt="The fix is an exact edit: quoted from the worked example" width="470">

Each repeated mistake gets the old wording, the new wording and a test to re-run.

<br clear="all">

<h3>A bigger model is not the first answer</h3>

<img align="right" src="assets/row-3.svg" alt="A bigger model is not the first answer: quoted from the worked example" width="470">

It reads the send-backs first and recommends a model change only when the evidence points there.

<br clear="all">

**What it won't do:** choosing which model each task runs on as a cost policy (use the [Token Optimization Lead Agent](https://github.com/bhaweshtibrewal/token-optimization-lead-agent)) or reading raw usage and cost data (use the [Token Usage Analyst Agent](https://github.com/bhaweshtibrewal/token-usage-analyst-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

The skill gives the agent a coach's loop for a team of AI agents:

1. **Counted weekly retro.** `retro_tally.py` counts a CSV or JSONL work log, flags reasons that repeat and prints a blank pattern entry for each. The agent finds the cause in the setup and writes a before and after change.
2. **Monthly goal report.** Grade each goal hit, close, missed or unmeasured, with evidence. A filled example shows the format.
3. **Grade one output.** Six criteria scored 0 to 2, three of which can fail it alone.
4. **Close the loop.** Pass the change to the maintainer, re-run the task and grade it again.
5. **Signal to fix table.** Skipped steps, format drift, missing facts, tool misuse and reasoning errors each map to a fix and the evidence it needs. Instructions change before the model does.
6. **Clear hand-offs.** Model routing, usage data and long instruction files go to the crew members who own them.

The `references/` folder holds the pattern review template, the goal report with a filled example, the grading sheet and a worked example of one full month.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/ai-performance-coach-agent
cd ai-performance-coach-agent/examples
python3 ../skills/ai-performance-coach-agent/scripts/retro_tally.py worklog.csv
python3 ../skills/ai-performance-coach-agent/scripts/retro_tally.py worklog2.csv
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/ai-performance-coach-agent
```

It works as a Claude skill and a Claude Code plugin. The routes for ChatGPT, Gemini, Codex, Cursor, GitHub Copilot
and local agents are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any MCP client (Claude Code, Claude Desktop, Cursor, Codex,
Gemini CLI and more) with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
claude mcp add ai-performance-coach -- npx -y bhaweshtibrewal-crew --only ai-performance-coach-agent
# the whole crew
claude mcp add crew -- npx -y bhaweshtibrewal-crew
```

Setup lines for other clients are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

On first use in a project the skill sets itself up. It reads `.crew/profile.md` (shared by every crew member) and
`.crew/ai-performance-coach-agent.md`, or detects what it can from your project and asks at most 5 short questions with suggested
defaults. It finds your work log and transcripts folder, then asks the review cycle and who owns each kind of fix. Skip any question, or say "reconfigure" later. No secrets are stored, only environment
variable names.

## How it works

1. The skill is one folder: `skills/ai-performance-coach-agent/SKILL.md` plus 4 reference files that load only when a step needs them and one standard-library script.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is plain Markdown and one read-only Python script: no binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Work in short, plain sentences.
- Ask only what you need. If the user gave enough, go ahead and say what you assumed.
- Never invent facts, numbers or quotes.
- Back every grade with a link or a quote. If there is nothing to point to, write "unmeasured".
- Talk about the setup (instructions, tools, hand-offs). Do not assign fault.
- Write each suggested change as a before and after: the current wording and the new wording.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "Run this week's retro on our agents."
- "Our writer agent keeps making the same mistake. Find out why."
- "Build an agent scorecard for last month."
- "Grade this output from the research agent."
- "Quality dropped after we changed the prompt. Is this a prompt regression?"

## Example prompts

```text
Here is worklog.csv for the last two weeks. Count it, run the retro and propose exact instruction edits.
```

```text
Build an agent scorecard for last month from agents/goals.md. Write "unmeasured" where we have no evidence.
```

```text
Our support agent wants a bigger model. Check the evidence against your fix table first.
```

</details>

<details>
<summary><b>Use it with Claude, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents</b></summary>

## Use it with

AI Performance Coach Agent is one folder in the open Agent Skills format (`skills/ai-performance-coach-agent/SKILL.md`), so any agent that loads that format can use it as a skill. The routes below follow each tool's own docs. This repo's CI checks the format with the Agent Skills validator.

| Where | How to add it | Docs |
|---|---|---|
| Claude Code | Run `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install ai-performance-coach-agent@bhaweshtibrewal` or copy `skills/ai-performance-coach-agent/` into `~/.claude/skills/` | [Skills](https://code.claude.com/docs/en/skills) |
| Claude apps (web, desktop, mobile) | Zip `skills/ai-performance-coach-agent/` and upload it as a skill, with code execution on | [Using skills](https://support.claude.com/en/articles/12512180-using-skills-in-claude) |
| Claude API | Upload the folder with the Skills API (`/v1/skills`) | [Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) |
| ChatGPT (Business, Enterprise, Healthcare and Edu) | Skills, then Add, then Upload from your computer | [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) |
| ChatGPT (other plans) | Add `SKILL.md` to a Project (or as a skill where your plan has them) and ask it to follow the file | n/a |
| Gemini app (web, Mac, mobile; 18 or over) | Upload `SKILL.md`, the folder or a `.zip` of it on the Skills page | [Skills for Gemini Apps](https://support.google.com/gemini/answer/17094296) |
| Codex (CLI, IDE extension, app) | Copy the folder into `.agents/skills/` in the repo or `~/.agents/skills/` | [Codex skills](https://learn.chatgpt.com/docs/build-skills) |
| Antigravity and Gemini CLI | Copy the folder into `.agents/skills/` in the workspace or `~/.agents/skills/` | [Antigravity skills](https://antigravity.google/docs/skills), [Gemini CLI skills](https://geminicli.com/docs/cli/skills/) |
| Cursor (now Grok Build) | Copy the folder into `.agents/skills/` or `~/.cursor/skills/` | [Skills](https://docs.grok.com/build/agents-window/skills) |
| GitHub Copilot (VS Code, CLI, cloud agent, JetBrains) | Copy the folder into `.github/skills/`, `.agents/skills/` or `~/.copilot/skills/` | [About agent skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) |
| Windsurf (now Devin Desktop) | Copy the folder into `.agents/skills/` or `~/.agents/skills/` | [Skills](https://docs.devin.ai/desktop/cascade/skills) |
| OpenCode, goose and other local agents | Copy the folder into `.agents/skills/` or `~/.agents/skills/`; on a local model run `ollama launch opencode` | [OpenCode skills](https://opencode.ai/docs/skills/), [goose skills](https://goose-docs.ai/docs/guides/context-engineering/using-skills), [Ollama](https://docs.ollama.com/integrations) |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions | [AGENTS.md](https://agents.md) |

One copy into the shared `.agents/skills/` folder serves Codex, Antigravity, Gemini CLI, GitHub Copilot, Devin Desktop, OpenCode and goose:

```bash
git clone https://github.com/bhaweshtibrewal/ai-performance-coach-agent
mkdir -p ~/.agents/skills && cp -R ai-performance-coach-agent/skills/ai-performance-coach-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. The Gemini app and the Claude API give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is AI Performance Coach Agent?

AI Performance Coach Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It makes a team of AI agents better every month with a weekly retro, a KPI scorecard per agent, a six-point review rubric and exact instruction edits.

### Is AI Performance Coach Agent a Claude skill?

Yes. AI Performance Coach Agent is a Claude skill in the open Agent Skills format: Claude Code, the Claude apps and the Claude API all load `SKILL.md` folders. It also installs as a Claude Code plugin from the crew marketplace.

### Does AI Performance Coach Agent work with ChatGPT and Gemini?

Yes. ChatGPT Business, Enterprise, Healthcare and Edu workspaces can upload it as a skill. The Gemini app (web, Mac and mobile, signed in, 18 or over) takes a `SKILL.md`, folder or `.zip` upload. On other ChatGPT plans, add `SKILL.md` to a Project (or as a skill where your plan has them) and ask it to follow the file. Every route is under [Use it with](#use-it-with).

### Does AI Performance Coach Agent work with Codex, Cursor, GitHub Copilot or Gemini CLI?

Yes. Each of them loads Agent Skills folders, per its own docs. Copy `skills/ai-performance-coach-agent/` into `.agents/skills/` in your project, or into `~/.agents/skills/` for every project. Cursor is now called Grok Build, and Gemini CLI is being replaced by Antigravity, which reads the same folder. Any other coding agent can follow `AGENTS.md`.

### Can AI Performance Coach Agent run with a local model?

Yes, through a local agent that loads skills, such as OpenCode or goose. Copy the folder into `~/.agents/skills/`, then start the agent on a local model, for example with `ollama launch opencode`.

### How is AI Performance Coach Agent installed?

Run `npx skills add bhaweshtibrewal/ai-performance-coach-agent`. The other routes are under [Install](#install): the Claude Code plugin marketplace, a manual copy or `AGENTS.md`.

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
cp -R ai-performance-coach-agent/skills/ai-performance-coach-agent ~/.claude/skills/
```

For one project only, copy into `<project>/.claude/skills/` instead.

### 5. Codex, Gemini CLI, Cursor, Copilot and other agents

Copy `skills/ai-performance-coach-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The route for each
tool is under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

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
pip install skills-ref && agentskills validate skills/ai-performance-coach-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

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
