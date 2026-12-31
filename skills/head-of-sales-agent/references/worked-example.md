# Worked example: "I have 14,700 in the pipeline, I need 8,000"

Invented founder who sells alone, invented deals. The file is `examples/deals.csv` in the repo.

```text
$ python3 scripts/will_i_make_it.py deals.csv --target 8000 --by 2027-03-31 --today 2026-12-31
9 won, 14 lost, 10 open, worth 14,700. Target 8,000 by 2027-03-31: 90 days.

YOUR OWN HISTORY: deals you won took 18 to 61 days, half of them 33 or less, 9 in 10 within 61.
  You win 9 of 23 closed deals. With the 3 open ones older than any deal you ever won: 9 of 26, 35%.

OPEN DEALS, most worth your hour first:
  deal                    value  days old  won like it  counts for
  Company AF              2,000        17      9 of 22         826
  Company AC              1,500        41       3 of 8         583
  Company AE              1,200        25      7 of 16         529
  Company AD                900        33      4 of 11         338
  Company AH                900         6      9 of 26         317
  Company AI                900         3      9 of 26         317
  Company AG                600        10      9 of 25         219
  LET GO or ask for a clear yes or no: Company I (183 days), Company Q (138 days), Company U (108 days). No deal this
  old was ever won: 6,700 counts as 0.

BY 2027-03-31 WITH ONLY THESE DEALS: about 3,129. In a bad case (1 in 10) 900 or less, in a good one (1 in 10) 5,300
  or more.
  Chance to reach 8,000: under 1 in 100.

THE GAP is about 4,871. A deal you win brings 1,122 and takes 33 days.
  You need about 13 new conversations before 2027-02-26: 1.6 a week. Until now you started 1.1 a week.
  THAT IS MORE THAN YOU DO TODAY, but it can be done. Take the hours from something else now.

WHERE THE WON DEALS CAME FROM: friend 5 of 6, talk 2 of 4, search 2 of 7, cold 0 of 9.
  Nothing from cold yet. Stop there and ask the people who bought for one name each.
```

## What the founder heard

- 14,700 felt like almost twice the target. 6,700 of it is three deals older than any deal ever won. The rest is worth about
  3,100 by the end of March. The chance to reach 8,000 with these deals is under 1 in 100.
- The largest open deal, 3,000 from Company I, is 183 days old. The slowest win took 61. It gets the closing message, not
  another call.
- Cold messages brought 0 of 9. Friends of buyers brought 5 of 6. The next 13 conversations start with the nine people who
  bought.

## Check one line by hand

Company AC is 41 days old with 90 days left. Eight deals like it: they were still open after 41 days and are decided, or are
open for longer than 131 days. Three of them were won. (3 + 0.5) / (8 + 1) = 0.39 and 0.39 x 1,500 = 583.

## What happened that Friday

Three messages: Company AF, AC and AE. Three deals closed or asked for a yes or a no. Two buyers asked for a name. The target
stayed, the date moved to the end of April, because 1.6 new conversations a week is more than the 1.1 of the last months.

## A second example: the weekly review of a small sales team

Invented company, invented numbers. Company A sells a reporting tool to mid-size firms. One SDR, one account
executive and one sales engineer.

### Inputs

A CRM export with 14 open rows. The owner set no prices, so the forecast is in deal counts.

```
python3 scripts/pipeline_check.py pipeline.csv --today 2026-03-12 --stage-days "Proposal=10"
P-04: Approved: stuck 9 days (limit 7)
P-07: Engaged: no meeting booked 3 business days after reply (limit 2)
P-11: Meeting: no dated next action
14 rows, 3 problems
```

### Qualification change

Two new sign-ups scored. Row P-15 scored 9 of 12 with S1 = 2 (their job post describes the manual report). Row P-16
scored 7 with S1 = 0. P-16 closes as "not a fit now".

### Outreach batch

A batch of five (the safe default; the owner later moved to eight). Four drafts pass review. One fails "reads the same
sent elsewhere" and goes back once with the line and the reason. Every draft carries an opt-out line.

### Forecast

| Stage | Default chance | Deals | Weighted deals |
|---|---|---|---|
| Engaged | 5% | 4 | 0.2 |
| Meeting | 15% | 3 | 0.45 |
| Proposal | 35% | 2 | 0.7 |
| Trial | 60% | 1 | 0.6 |

Commit: 1 (the trial, with a written decision date). Best case: 2 (plus P-09 if its security review passes).
Weighted: 1.95.

### Win/loss

P-02 lost. Buyer's words: "we would have to change how finance closes the month first." What changes: S2 now asks who
owns the workflow end to end.

### Hand-back

- To `account-executive-agent`: book P-07's call and set P-11's next action.
- To `sales-development-representative-agent`: the approved batch of four.
- To `chief-revenue-officer-agent`: the review, the forecast lines and the P-09 risk.
