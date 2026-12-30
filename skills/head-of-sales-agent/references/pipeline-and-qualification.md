# Pipeline and qualification

## Stages

| Stage | Enters when | Usual owner |
|---|---|---|
| Prospect | Row has a linked reason the company fits | SDR |
| Draft written | First message passed the sales review | SDR, checked by head of sales |
| Approved | A person cleared the exact words | Head of sales |
| Sent | A person sent it (date logged) | Head of sales |
| Engaged | They answered; one-line summary logged | Account executive |
| Meeting | Discovery call scheduled or done, with notes | Account executive |
| Proposal | They have the one-page trial proposal | Account executive |
| Trial | Setup checklist complete; handed to customer success | Customer success |
| Decision | Trial reviewed; buyer chose continue, expand or stop | Account executive with customer success |

Exits: **Disqualified** (with the reason) and **Opted out** (permanent).

## Weekly hygiene

- Each open row carries a next action dated today or later, or it is closed.
- Rows stuck in Draft written or Approved for seven days need a reason.
- Engaged rows need a booked meeting within two business days. If not, note why.

Run `python3 scripts/pipeline_check.py export.csv` on a CRM export to list every row that breaks these rules. Tune
the limits with `--stuck-days`, `--stage-days` and `--meeting-days`.

## Qualification scorecard

Give each line 0 for no, 1 for partial, 2 for yes. Write the evidence next to the score: a link, a quote from them or a
sign-up form answer.

| # | Question | Typical evidence |
|---|---|---|
| S1 | Do they have the problem the product solves, today? | their site, job posts, engineering blog, their words |
| S2 | Is there one concrete workflow where it hurts often? | a process they describe, a role that does it by hand |
| S3 | Do they already use tools we work with? | integrations page, tech stack signals, sign-up answers |
| S4 | Can a trial show a result in two weeks? | the size of the workflow, their timeline |
| S5 | Is there a person who can say yes? | their words, the org chart they share |
| S6 | Is there a reason to act now? | a launch, a hire, a public statement, a deadline |

- **Qualified:** decide a threshold with the owner, for example 8 of 12, with S1 at least 1.
- **S1 = 0 means not a fit now.** Without the problem there is nothing to solve.
- **Not a fit whatever the score:** they want something the product will never do. Say so kindly and close.
- **Raise to the owner, not a no:** a required certification you lack, strict data residency or a price commitment
  before a trial.
