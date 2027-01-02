<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Head of Sales Agent: Will you make the target? An answer from your own closed deals. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Head of Sales: find out if your deals can reach your sales target

AI sales manager agent: an AI agent skill for any AI assistant or agent.

<h3>Will you make the target? An answer from your own closed deals.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.5.2" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/head-of-sales-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of will_i_make_it.py on 33 invented deals: the open ones count for about 3,129 of the 8,000 target, so 13 new talks are needed." width="100%"></picture></p>

</div>

**Head of Sales Agent** is a free, open-source AI agent skill. It says if your deals will reach the target, judged by your own won and lost deals, which ones to work on first and which to let go. It also checks the pipeline for missing next steps, qualifies sign-ups and reviews cold email drafts. It works in any AI assistant or agent that loads the open Agent Skills format, local agents included (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>A deal with no next step is named</h3>

<img align="right" src="assets/row-1.svg" alt="A deal with no next step is named: a captured run" width="470">

Any open row without a dated next action is listed with the stage it is stuck in.

<br clear="all">

<h3>Where your won deals came from</h3>

<img align="right" src="assets/row-2.svg" alt="Where your won deals came from: a captured run" width="470">

It counts wins by source, so you stop where nothing has come back.

<br clear="all">

<h3>A way to let a deal go</h3>

<img align="right" src="assets/row-3.svg" alt="A way to let a deal go: quoted from the worked example" width="470">

The message for a deal older than any you ever won.

<br clear="all">

**What it won't do:** one deal's call brief or price talk (use the [Account Executive Agent](https://github.com/bhaweshtibrewal/account-executive-agent)) or which new accounts to write to (use the [Chief Revenue Officer Agent](https://github.com/bhaweshtibrewal/chief-revenue-officer-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

### Will you make the target? From your own deals

Part of a captured run of `will_i_make_it.py` on 33 invented deals. The founder had 14,700 in the pipeline and needed 8,000:

```text
$ python3 will_i_make_it.py deals.csv --target 8000 --by 2027-03-31 --today 2026-12-31
YOUR OWN HISTORY: deals you won took 18 to 61 days, half of them 33 or less, 9 in 10 within 61.

  LET GO or ask for a clear yes or no: Company I (183 days), Company Q (138 days), Company U (108 days).
  No deal this old was ever won: 6,700 counts as 0.

BY 2027-03-31 WITH ONLY THESE DEALS: about 3,129.
  Chance to reach 8,000: under 1 in 100.

  You need about 13 new conversations before 2027-02-26: 1.6 a week. Until now you started 1.1 a week.
```

No stage percentages from a book. With fewer than 10 closed deals it says that it cannot tell.

The Head of Sales agent plans and reviews the sales work. It never contacts a buyer itself.

0. **Will you make it.** Chance, bad case, deals to let go and the pace you need, from your own won and lost deals (`scripts/will_i_make_it.py`).
1. **Pipeline stages and hygiene.** Entry rules per stage and weekly rules.
2. **Hygiene script.** `pipeline_check.py` reads a CRM CSV export and lists rows with no dated next action, rows
   stuck too long and engaged rows with no meeting.
3. **Qualification scorecard.** Six questions, each score backed by evidence.
4. **Outreach batches and draft review.** Small batches, one company detail per draft, an opt-out in every message.
5. **Discovery call prep and clean trial starts.**
6. **Forecast.** Weighted pipeline plus commit and best-case lines.
7. **Win/loss review.** Why deals were won or lost (in the buyer's words) and what changes.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/head-of-sales-agent
cd head-of-sales-agent/examples
python3 ../skills/head-of-sales-agent/scripts/will_i_make_it.py deals.csv --target 8000 --by 2027-03-31 --today 2026-12-31 | grep -E "HISTORY|LET GO|BY 20|Chance|THE GAP|You need"
python3 ../skills/head-of-sales-agent/scripts/pipeline_check.py pipeline.csv --today 2026-12-30 --stage-days "Draft written=7,Approved=7"
python3 ../skills/head-of-sales-agent/scripts/will_i_make_it.py deals.csv --target 8000 --by 2027-03-31 --today 2026-12-31 | grep -A 1 "CAME FROM"
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/head-of-sales-agent
```

It works in any AI assistant or agent that loads the open Agent Skills format. The routes are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any AI assistant or agent that speaks MCP with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
npx -y bhaweshtibrewal-crew --only head-of-sales-agent
# the whole crew
npx -y bhaweshtibrewal-crew
```

Add the line as an MCP server in your assistant's settings. Setup lines for each kind of client are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

The skill works first and sets up later. It asks for the deal list, a target and a date. After the first result it can save your answers
in `.crew/head-of-sales-agent.md`, next to `.crew/profile.md` (shared by every crew member), when you agree. Say "reconfigure" later to
change them. No secrets are stored, only environment variable names.

## How it works

1. The skill is one folder: `skills/head-of-sales-agent/SKILL.md` plus 5 reference files and 1 standard-library script that load only when a step needs them.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is plain Markdown: no binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Never invent a number, a customer or a reply. A stage percentage from a book is not a forecast.
- The user sends all messages and runs all calls.
- Never promise a feature, a date, a price or a certificate that the user has not confirmed.
- Buyers appear by company or id. No personal data in notes.
- Every cold message has a way to opt out and a no is final. Local rules for cold outreach apply: a professional checks them.
- Bad news first. Short, plain sentences.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "Set up our sales pipeline stages and rules."
- "Qualify these thirty sign-ups. Which ones are worth a call?"
- "Plan this week's outreach batch for the SDR."
- "Review these five cold emails."
- "Prepare tomorrow's discovery call."
- "A prospect wants a two-week trial. What must happen before it starts?"
- "Run the weekly pipeline review."

## Example prompts

```text
Set up our pipeline stages and weekly hygiene rules. We have one SDR and one account executive.

Run scripts/pipeline_check.py on crm-export.csv and give me the weekly pipeline review with owners for every problem row.

Forecast this quarter from our open deals. We have no prices yet, so use deal counts. Then run a win/loss review on the three deals we lost.
```

</details>

<details>
<summary><b>Use it with any AI assistant or agent</b></summary>

## Use it with

Head of Sales Agent is one folder in the open Agent Skills format (`skills/head-of-sales-agent/SKILL.md`), so any AI assistant or agent that loads that format can use it as a skill. This repo's CI checks the format with the Agent Skills validator.

| Where you work | How to add it |
| --- | --- |
| A coding agent that loads skills | Copy `skills/head-of-sales-agent/` into `.agents/skills/` in the project or `~/.agents/skills/` for every project, or into the skills folder your agent's docs name |
| An assistant with a plugin marketplace | `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install head-of-sales-agent@bhaweshtibrewal` |
| A chat assistant that takes skill uploads | Upload the folder, a `.zip` of it (ready on the [latest release](https://github.com/bhaweshtibrewal/head-of-sales-agent/releases/latest)) or `SKILL.md` as a skill, with code execution on where it asks |
| A chat assistant without skills | Add `SKILL.md` to a project and ask it to follow the file |
| Any assistant that speaks MCP | Add `npx -y bhaweshtibrewal-crew --only head-of-sales-agent` as an MCP server |
| A local agent on a local model | Copy the folder into the agent's skills folder, the same way as a coding agent |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions |

One copy into the shared `.agents/skills/` folder serves every agent that reads it:

```bash
git clone https://github.com/bhaweshtibrewal/head-of-sales-agent
mkdir -p ~/.agents/skills && cp -R head-of-sales-agent/skills/head-of-sales-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. Some hosted assistants give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Head of Sales Agent?

Head of Sales Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It says if your deals will reach the target, judged by your own won and lost deals, which ones to work on first and which to let go. It also checks the pipeline for missing next steps, qualifies sign-ups and reviews cold email drafts.

### Does Head of Sales Agent work with my AI assistant?

Yes. Head of Sales Agent is a skill in the open Agent Skills format, so any AI assistant or agent that loads `SKILL.md` folders can use it: coding agents, chat assistants that take skill uploads and local agents. One that does not load skills can follow `AGENTS.md`. Every route is under [Use it with](#use-it-with).

### Can Head of Sales Agent run with a local model?

Yes, through any local agent that loads skills. Copy the folder into `~/.agents/skills/` (or the folder that agent's docs name), then start the agent on a local model.

### How is Head of Sales Agent installed?

Run `npx skills add bhaweshtibrewal/head-of-sales-agent`. The other routes are under [Install](#install): a plugin marketplace, a manual copy or `AGENTS.md`.

### Is Head of Sales Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install head-of-sales-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/head-of-sales-agent
/plugin install head-of-sales-agent@head-of-sales-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/head-of-sales-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/head-of-sales-agent
cp -R head-of-sales-agent/skills/head-of-sales-agent ~/.agents/skills/
```

For one project only, copy into `<project>/.agents/skills/` instead. An agent that reads skills from another folder names it in its docs.

### 5. Any other AI assistant or agent

Copy `skills/head-of-sales-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The routes are
under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/head-of-sales-agent/SKILL.md          the workflow (Agent Skills format)
skills/head-of-sales-agent/references/       playbooks, templates and checklists
skills/head-of-sales-agent/scripts/          standard-library helper scripts
tests/                            tests for the scripts (python3 -I tests/run_all.py)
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
python3 tools/check_repo.py --generic   # --generic turns off checks that only apply to video-study repos
gitleaks detect --source .
pip install skills-ref && agentskills validate skills/head-of-sales-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

<details>
<summary><b>More</b></summary>

## What the scripts do not see

`will_i_make_it.py`: It does not see what a buyer said yesterday, a discount, a new competitor or a season.
It needs 10 closed deals with 3 won before it gives a chance.

`pipeline_check.py`: It does not see whether the next action happened, or a deal that is not in the export.
It reads dates as YYYY-MM-DD only. Any other form is reported as missing.

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/head-of-sales-agent/issues/new?template=agent-got-it-wrong.yml&agent=Head%20of%20Sales%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/head-of-sales-agent/edit/main/skills/head-of-sales-agent/SKILL.md), change it and press the green button. GitHub makes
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

Head of Sales Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
