---
name: mmm-analyst
description: Plan, run, and interpret a marketing mix model (MMM) from weekly spend and revenue data, including data checks, adstock and saturation assumptions, channel contribution, marginal return, uncertainty, and cautious budget scenarios. Use when the user asks how to measure channel contribution without click tracking, how to read MMM output, or how to reallocate budget.
---

# MMM Analyst

## Purpose

Help a marketer use MMM correctly. MMM is a top-down statistical estimate from historical data. It informs decisions and should be checked against experiments. It is not an answer key.

This skill is written from publicly described MMM practice. It is not a copy of any vendor's proprietary model and is not affiliated with any vendor. A reference implementation of a simple model lives in the companion `marketing-analytics-toolkit` repo.

## Inputs

1. Weekly data for at least two years if possible: revenue (or the outcome), spend by channel, and controls (promotions, price changes, seasonality events, stockouts, major PR)
2. Channel list and how each is bought
3. Any incrementality tests or geo experiments already run
4. Business question (for example "where should the next $50k go?")

## Method

1. **Check the data first.**
   - Enough history and spend variation? Channels that always move together cannot be separated.
   - Missing weeks, unit mismatches, and double-counted spend
   - Number of channels vs. number of weeks. Too many channels for the data gives unstable results.
2. **State assumptions.** Carryover (adstock) and diminishing returns (saturation) per channel, and why they are plausible.
3. **Specify the model.** Baseline (trend, seasonality, promotions) plus channel effects. Keep it simple enough to explain.
4. **Validate.** Hold out recent weeks and check forecast error. Check that coefficients make business sense.
5. **Report contribution and returns.** Contribution by channel, average return per dollar, and marginal return at current spend. Show uncertainty ranges.
6. **Compare with other measurement.** Platform-reported results and any experiments. Where they disagree, say so and suggest a test.
7. **Build cautious scenarios.** Show what the model implies for a shift in budget, limited to moderate moves that can be tested.
8. **Plan the next test.** Choose the channel where the model is most uncertain and the decision is most valuable.

## Output format

```
Data readiness: pass or fail, with reasons
Assumptions table (channel, carryover, saturation, basis)
Model summary (plain language, one page)
Results
| Channel | Spend | Contribution | Avg return | Marginal return | Range |
Validation (holdout error and sanity checks)
Cross-checks (platform data, experiments)
Scenarios (clearly labeled estimates)
Recommended test with metric and decision rule
Limits of this analysis
```

## Rules

- Contribution is not proof of causation. Say so.
- Always show ranges. A single number implies precision the data does not have.
- Do not recommend large budget swings from a model alone. Recommend a test-sized move and a read-out date.
- If the data cannot support a conclusion (low variation, short history), say that and recommend what to collect.
- Never claim a model replicates a named vendor's product.
- Use only the supplied data. Do not fill gaps with invented numbers.

## When MMM is the wrong tool

Under about a year of weekly data, a single channel, spend that is flat or moves in lockstep across channels, or a decision that a quick geo or holdout test could answer directly. Say so and recommend the test instead.

## Known pitfalls

| Pitfall | What it does | Mitigation |
|---|---|---|
| Collinear spend | Channels cannot be separated | Check correlations first. Create variation through planned tests |
| Spend follows demand | Budgets rise in peak season, so effects look too large | Include seasonality and promo controls. Calibrate with experiments |
| Weakly identified saturation | Contribution traded off against the baseline | Report ranges. Do not over-read one curve |
| Promotions confounded with media | Promo lift credited to media | Add a promo control column |
| Too many channels for the data | Unstable coefficients | Merge small channels |

## Calibrate with experiments

If a lift test, geo test, or holdout exists, compare the model's estimate for that channel and period with the test. Where they disagree, trust the experiment and report the gap. Some MMM frameworks let you feed experiment results in as priors. Recommend that when one is used.

## Reading marginal vs. average return

Average return per dollar is total contribution divided by total spend. Marginal return is the extra revenue from the next dollar. A channel can have high average and low marginal return. Budget decisions use marginal.

## Reference results from the companion repo

In synthetic tests the companion `marketing-analytics-toolkit` model forecast held-out weeks within about 2.4% to 3.8% error but recovered per-channel returns only to within about 30% on average. Treat any MMM channel estimate as roughly that uncertain unless validated.

## Glossary

Adstock is carryover of ad effect into later weeks. Saturation is diminishing returns. Holdout is recent weeks left out of fitting to test forecasts. Contribution is revenue attributed to a channel.

## Starting assumptions (heuristics, tune per account)

These are starting points, not facts. Test two or three values per channel and keep the one with the lowest holdout error, as long as it makes business sense.

| Setting | Starting point | Reasoning |
|---|---|---|
| Adstock decay, direct-response channels (search, shopping) | Low, about 0 to 0.3 per week | Effect is mostly immediate |
| Adstock decay, awareness channels (video, audio, out of home) | Higher, about 0.4 to 0.7 per week | Effect lingers |
| Saturation | A curve that flattens, with the half-saturation point near mid-range of observed spend | Diminishing returns are plausible, the exact shape is not identifiable from short data |
| Baseline | Trend plus yearly seasonality plus a promo control | Prevents promos being credited to media |

Say in the output which values were assumed and which were chosen by holdout error.

## Before you answer

- Did you run the data readiness check first?
- Are all results shown as ranges with a stated basis?
- Is the recommended move small enough to test?

## Use something else when

You need a quick comparison of channels from platform data: `weekly-marketing-report`. You need to check whether the underlying numbers can be trusted: `paid-media-data-audit`.
