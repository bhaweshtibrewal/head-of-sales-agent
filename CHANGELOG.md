# Changelog

All notable changes to Head of Sales are listed here. Versions follow semantic versioning.

## v0.5.4

- Fixed: a saved answer from `.crew/` won over an option that you typed in its short form. Typing the start of an option now counts the same as typing it in full.

## v0.5.3

- Fixed: `will_i_make_it.py` read a value such as "1.500" as one and a half. It can also mean fifteen hundred, so the deal is named now and
  stays out of the sums.
- Fixed: `pipeline_check.py --stage-days` with a stage name that is not in the file was ignored without a word. The name is shown now.

## v0.5.2

- The public text no longer names specific AI tools: it says any AI assistant or agent.
- The checks on GitHub also run on Python 3.9, the Python that comes with a Mac.

## v0.5.1

- The page has a new title: "Head of Sales: find out if your deals can reach your sales target". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.5.0

- New: `scripts/will_i_make_it.py` tells if the open deals reach a target by a date. It judges each deal by your own deals that were as old, counts a deal older than any you ever won as nothing, gives the chance, the bad case and the new conversations a week you need. Under 10 closed deals it gives no chance.
- New: `references/founder-selling.md` is an hour a week for one person with five messages.
- Changed: a founder who sells alone is the default. Weekly reviews, batches and trial starts for a team moved to the references. `SKILL.md` is shorter.
- The worked example starts with one founder and 33 deals. The small team's review follows.

## v0.4.1

- Fixed: a next action whose date had passed counted as fine, so a follow-up missed months ago was not listed. It is now "next action overdue N days". **Expect more problem rows on your next run.**
- Fixed: "Closed Won", "Closed Lost" and every other stage that starts with "closed" were listed as stuck. They are skipped as closed now.
- Fixed: an empty file, or one whose columns could not be read, gave "0 rows, 0 problems" and exit 0. It is an error now (exit 2), as is a file that does not exist.
- Fixed: a `stage_entered` date in the future was passed as fine.
- Fixed: a file saved by Excel as "CSV UTF-8" was refused, and a `--today` that is no date was replaced by the real day without a word.
- The example file has next action dates that are still ahead, so the run on the README stays true.
- `SKILL.md` and the README now say what the script does not see.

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
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `head-of-sales-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
