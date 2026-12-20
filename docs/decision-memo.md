# Decision memo: how to budget electricity for 2027

**To:** CFO and FP&A lead, multi-site operator (illustrative audience)
**From:** Srikaran Anand, Business Analyst
**Decision needed:** which rule to use for site electricity budgets, and how much contingency to hold

## Recommendation

1. **Stop carrying last year's rate forward.** Use EIA's regional outlook as the 2027 base case for each site.
2. **Hold at least 6.9% contingency on every site's electricity line.** Hold 14% to 30% in the five highest-risk states: Hawaii, Rhode Island, Washington DC, Nevada and California.
3. **Review sites in those five states first,** using known tariffs where we have them.

## Why

I tested four budgeting rules on 16 years of EIA commercial electricity prices for all 50 states and DC. Each rule set a budget two years ahead using only data available at the time, giving 816 cases per rule.

| Budgeting rule | Average miss | Average bias | Missed by more than 5% | 90th-percentile overrun |
|---|---|---|---|---|
| Hold last year's rate | 6.7% | 4.1% under | **42% of cases** | 13.4% |
| National 3-year trend | 6.6% | 0.8% under | 26% | 10.3% |
| State 3-year trend | 7.4% | 0.1% under | 22% | 12.1% |
| **Flat +3% a year** | **6.1%** | 1.9% over | **13% of cases** | **6.9%** |

- Holding last year's rate is the most common shortcut and the worst performer. It under-budgets in most years and misses by more than 5% four times in ten.
- A flat 3% is the best of the four, but every rule fails in shock years. In 2022 and 2023, single-state misses reached 44%. Contingency should be sized for those years, not for an average year.
- EIA's regional outlook disagrees with a flat 3% in some regions. It is higher in the East North Central, Mid-Atlantic and South Atlantic divisions and lower in the Mountain division. That is why the outlook, not a flat rate, should set the base case.

## What it means in dollars (illustrative)

On a $10M annual electricity budget:

- Holding last year's rate under-budgets by about **$410K a year** on average (4.1% bias).
- A 6.9% contingency floor is about **$690K** held in reserve.

Actual impact depends on each site's tariff and consumption.

## Risks and limits

- The study uses commercial-sector average prices. It does not model demand charges, taxes, contracts or hedges.
- Consumption is held constant, so weather and occupancy changes are not included.
- The EIA outlook could not be backtested, because only its latest version is available. The contingency comes from the flat-rule backtest.
- There are only 16 budget years per state, so the 6.9% pooled floor guards against false precision.

## Next steps

| Step | Owner | When |
|---|---|---|
| Load the site list into the portfolio calculator in the [report](index.html) | FP&A analyst | Budget kickoff |
| Replace state averages with known site tariffs for the five high-risk states | Energy procurement | Before first budget draft |
| Agree the contingency policy and where the reserve sits | CFO | Budget sign-off |
| Track actual vs budget quarterly and resize contingency next cycle | FP&A | Each quarter |

Full method, KPI definitions and data dictionary: [METHODOLOGY.md](METHODOLOGY.md). Source data: U.S. Energy Information Administration.
