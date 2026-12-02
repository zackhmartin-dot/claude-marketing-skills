# Example output: paid-media-audit (Meta)

> **Illustrative.** "Alder & Thread" is a fictional apparel brand. The numbers below are invented to show the output format. This file is a hand-written example of what the skill is designed to produce, not a recorded model run. See `docs/status.md`.

**Account score: 57/100** (confidence: Medium, 30 days of data, no backend revenue provided)

**Bottom line:** Spend is spread across too many small ad sets to exit learning, and purchase events may be counted twice. Fix tracking first, then consolidate.

| Area | Weight | Score | Points | Confidence | Key reason |
|---|---:|---:|---:|---|---|
| Tracking and measurement | 20 | 5 | 10.0 | High | Pixel and server events both send Purchase, no shared event ID visible |
| Creative | 20 | 6 | 12.0 | Medium | 14 ads but only 3 distinct concepts |
| Budget and bidding | 15 | 7 | 10.5 | Medium | Budgets reasonable, cost caps set below achievable CPA on two ad sets |
| Account structure | 10 | 4 | 4.0 | High | 11 ad sets, 8 flagged Learning Limited |
| Audiences and targeting | 10 | 6 | 6.0 | Medium | Prospecting does not exclude past purchasers |
| Landing page and funnel | 10 | 7 | 7.0 | Low | No page data supplied, inferred from conversion rate |
| Reporting and attribution | 10 | 5 | 5.0 | Medium | Mixed attribution settings across campaigns |
| Delivery health | 5 | 5 | 2.5 | High | Learning Limited on most ad sets |
| **Total** | **100** | | **57.0** | | |

Total = sum of weight x (score / 10).

## Findings (ranked)

| ID | Area | Finding | Evidence | Severity | Fix | Effort |
|---|---|---|---|---|---|---|
| F1 | Tracking | Purchase may be double counted | Events Manager shows Browser and Server sources for Purchase, no deduplication note | Critical | Confirm shared event ID is sent from both sources | Low |
| F2 | Structure | Fragmented ad sets cannot exit learning | 8 of 11 Learning Limited, each under 25 events per week | High | Merge to 3 ad sets by funnel stage | Medium |
| F3 | Audiences | Prospecting reaches past buyers | No customer-list exclusion on 4 ad sets | High | Add purchaser exclusion | Low |
| F4 | Budget | Cost caps below recent CPA | Cap $24, 14-day average CPA $31 on two ad sets | Medium | Raise cap or move to bid cap after consolidation | Low |
| F5 | Creative | Low concept variety | 14 ads, 3 concepts (resizes of one video) | Medium | Brief 3 new concepts | Medium |
| F6 | Reporting | Inconsistent attribution settings | 7-day click on 3 campaigns, 1-day click on 2 | Medium | Standardize before comparing | Low |

## Quick wins (next 7 days)

1. Verify deduplication for Purchase (F1).
2. Add purchaser exclusion to prospecting (F3).
3. Standardize the reporting attribution setting (F6).

## Tests (max 3)

| Test | Hypothesis | Primary metric | Duration | Kill rule |
|---|---|---|---|---|
| Consolidated vs. current structure | Fewer ad sets exit learning and lower CPA | Cost per purchase | 21 days | Stop if CPA is 25% worse after 14 days with 50+ events |
| 3 new creative concepts | New concepts beat the fatigued video | Hook rate, CPA | 14 days | Stop a concept below 50% of control CTR after 7 days |

## Data gaps and assumptions

- No backend revenue, so true ROAS cannot be checked. Assumed Meta-reported ROAS is overstated until F1 is resolved.
- No landing page data. Landing page score is Low confidence.
