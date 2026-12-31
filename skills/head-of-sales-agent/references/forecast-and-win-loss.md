# Forecast and win/loss review

The forecast from your own deals is `scripts/will_i_make_it.py`. This page is for a team whose manager wants stage lines.

## Weighted pipeline

The chances below are our starting guesses, not measured. Your own deals beat them.

Give each open stage a chance of closing. Start with the defaults below, then replace them with your own close rates
once you have about 20 closed deals per stage. Label which numbers are defaults.

| Stage | Default chance | Deals | Value each | Weighted |
|---|---|---|---|---|
| Engaged | 5% | `<n>` | `<value>` | `<n x value x 0.05>` |
| Meeting | 15% | | | |
| Proposal | 35% | | | |
| Trial | 60% | | | |

Value is whatever the owner set as the deal value. Never a price the owner has not approved. With no prices yet,
forecast in deal counts.

## Three lines

- **Commit:** deals the account executive would bet on this period. Each needs a buyer who said yes in writing to the
  next step and a dated decision.
- **Best case:** commit plus deals that could close if one named thing happens. Name it.
- **Weighted:** the table total. A check on the other two, not a promise.

Say how last period's commit compared with what closed. Two periods off by more than a third means the stage
definitions or the chances need a fix.

## Win/loss review

Run it for every closed deal, won or lost, within two weeks. Use the buyer's own words where you have them.

```
Deal: <id> · result: won / lost / no decision · stage reached: <stage> · cycle: <days>
Why they chose (buyer's words): "<quote>" (source: call notes <date>)
Why not (buyer's words): "<quote>"
What we believed that was wrong: <line>
Competing option or status quo: <what they did instead>
What changes: <one change to qualification, the pitch or the product request, with an owner>
```

Every quarter, group the reviews: the top three reasons for wins and losses, by segment. Hand them to
`go-to-market-strategist-agent` and objections to `product-marketing-manager-agent`.
