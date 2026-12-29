# Worked example: Company A's weekly pipeline review

Invented company, invented numbers. Company A sells a reporting tool to mid-size firms. One SDR, one account
executive and one sales engineer.

## Inputs

A CRM export with 14 open rows. The owner set no prices, so the forecast is in deal counts.

```
python3 scripts/pipeline_check.py pipeline.csv --today 2026-03-12 --stage-days "Proposal=10"
P-04: Approved: stuck 9 days (limit 7)
P-07: Engaged: no meeting booked 3 business days after reply (limit 2)
P-11: Meeting: no dated next action
14 rows, 3 problems
```

## Qualification change

Two new sign-ups scored. Row P-15 scored 9 of 12 with S1 = 2 (their job post describes the manual report). Row P-16
scored 7 with S1 = 0. P-16 closes as "not a fit now".

## Outreach batch

A batch of five (the safe default; the owner later moved to eight). Four drafts pass review. One fails "reads the same
sent elsewhere" and goes back once with the line and the reason. Every draft carries an opt-out line.

## Forecast

| Stage | Default chance | Deals | Weighted deals |
|---|---|---|---|
| Engaged | 5% | 4 | 0.2 |
| Meeting | 15% | 3 | 0.45 |
| Proposal | 35% | 2 | 0.7 |
| Trial | 60% | 1 | 0.6 |

Commit: 1 (the trial, with a written decision date). Best case: 2 (plus P-09 if its security review passes).
Weighted: 1.95.

## Win/loss

P-02 lost. Buyer's words: "we would have to change how finance closes the month first." What changes: S2 now asks who
owns the workflow end to end.

## Hand-back

- To `account-executive-agent`: book P-07's call and set P-11's next action.
- To `sales-development-representative-agent`: the approved batch of four.
- To `chief-revenue-officer-agent`: the review, the forecast lines and the P-09 risk.
