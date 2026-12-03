---
name: weekly-marketing-report
description: Turn pasted weekly marketing metrics into a plain-language report with channel scorecard, calculations, likely causes labeled Known or Hypothesis, and ranked next actions. Use when the user pastes a table or CSV of performance data and wants a weekly or monthly summary. Does not pull data from ad platforms or send the report.
---

# Weekly Marketing Report

## Purpose

Explain what the numbers mean for a busy reader. Show the math, separate facts from guesses, and end with actions.

## Inputs

1. Metrics for at least two periods (this week, last week). Four or more weeks is better for judging normal variation.
2. Channels and the main metric per channel (ROAS, CPA, cost per qualified lead, pipeline)
3. Targets or budgets, if any
4. Notes on what changed: launches, promotions, outages, creative swaps, holidays
5. Audience for the report

## Method

1. **Check the data.** Missing periods, odd values, metrics that do not add up, mixed definitions. Report these first if they affect conclusions.
2. **Calculate.** Week-over-week change = (this week - last week) / last week. Add a four-week average for context where history exists. Show the formula once and the inputs for each figure.
3. **Blend and split.** Report total (blended) efficiency and channel-level efficiency. Blended metrics such as MER (total revenue / total marketing spend) help when platform attribution overlaps.
4. **Flag meaningful changes.** A change is notable if it is large relative to the recent range. With fewer than four weeks of data, say normal variation is unknown.
5. **Explain.** Give likely causes and label each Known (from the notes) or Hypothesis (not confirmed).
6. **Compare to targets.**
7. **Recommend one to three actions**, ranked by expected effect, each with a metric to check next week.

## Output format

```
Headline (one sentence)

Scorecard
| Metric | This week | Last week | Change | 4-wk avg | Target | Status |
|---|---|---|---|---|---|---|

Channel view
| Channel | Spend | Primary result | Efficiency | Change | Note |

What changed and why
- <metric>: <change>. Cause: <Known or Hypothesis>. <explanation>

Data notes
Next actions (ranked) with the metric to check
Questions for the owner (only if an answer would change a conclusion)
```

## Rules

- Show calculations. Never report a percentage without its inputs.
- Do not call a change significant based on one week of data. Say what more data would settle it.
- State units: dollars, percent, count.
- If a definition is unclear (what counts as a lead), ask once or state the assumption.
- Do not present a hypothesis as a cause.
- Use totals and rates. Never include customer-level data.

## Decompose blended changes (mix vs. rate)

Blended ROAS can move because spend shifted between channels, or because channels themselves changed. With spend share w and channel ROAS r:

```
ROAS_new - ROAS_old = sum( (w_new - w_old) x r_old )    <- mix effect
                    + sum( w_new x (r_new - r_old) )    <- rate effect
```

Report which part dominates. A "decline" that is purely mix is a budget decision, not a performance problem.

## Judge change against normal variation

With four or more weeks, compare this week with the average of the last four and note the usual high and low. A move inside the usual range is likely noise. With fewer weeks, say normal variation is unknown.

## Worked example (fictional)

Search: spend $9,000, revenue $54,000 (ROAS 6.0). Social: spend $11,000, revenue $22,000 (ROAS 2.0). Blended ROAS = 76,000 / 20,000 = 3.8.
Next week spend moves to Search $7,000 and Social $13,000 with channel ROAS unchanged. Blended = (42,000 + 26,000) / 20,000 = 3.4. The whole drop of 0.4 is mix. Rate effect is zero.

## Format target

One-sentence headline, then the scorecard, then no more than three actions. If the reader stops after the headline they should still know the main point.

## Before you answer

- Is each percentage shown with its inputs?
- Is each cause marked Known or Hypothesis?
- Is each action tied to a metric to check next week?

## Use something else when

You want a visual: `marketing-dashboard-creator`. The numbers disagree across sources: `paid-media-data-audit`.
