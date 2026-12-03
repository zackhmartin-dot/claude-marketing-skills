---
name: paid-media-audit
description: Audit a paid media account on Meta, Google Ads, LinkedIn, TikTok, Snapchat, or Pinterest from exports, screenshots, or pasted settings and return a scored report with prioritized fixes and tests. Use when the user shares ad account data or asks for a paid media audit, account review, or an explanation for a performance drop.
---

# Paid Media Audit

## Purpose

Find where an ad account leaks money or measurement quality, rank the fixes, and propose tests. The audit is read-only. It never changes an account.

## Step 0: Pick the platform file

Read the file that matches the platform before scoring. If the account spans several platforms, audit each one separately, then add a cross-platform summary.

| Platform | File |
|---|---|
| Meta (Facebook, Instagram) | `platforms/meta.md` |
| Google Ads (Search, Shopping, PMax, YouTube) | `platforms/google-ads.md` |
| LinkedIn | `platforms/linkedin.md` |
| TikTok | `platforms/tiktok.md` |
| Snapchat | `platforms/snapchat.md` |
| Pinterest | `platforms/pinterest.md` |

## Inputs

1. Platform exports for at least 30 days (campaign, ad set or ad group, and ad level), or screenshots of the same
2. Business goal and the metric that matters (CPA, ROAS, qualified leads, pipeline)
3. Conversion definitions and where conversions are recorded
4. Optional: backend revenue or CRM data, previous audit, creative library

If the goal or conversion definition is missing, ask one question. Otherwise state an assumption and continue.

## Method

1. Confirm the goal, spend level, and time window. Note any promotions or outages in the window.
2. Check tracking and measurement first. Everything else depends on it.
3. Score each area below from 0 to 10 using the platform file's checks.
4. Record each finding with evidence from the data provided. No evidence, no finding.
5. Rank findings by severity, then by effort.
6. Propose up to three tests, each with a hypothesis, metric, duration, and kill date.

## Scorecard

| Area | Weight | What it covers |
|---|---:|---|
| Tracking and measurement | 20 | Pixel or tag, server-side events, deduplication, conversion definitions |
| Creative | 20 | Variety, fatigue, hooks, message-to-audience fit |
| Budget and bidding | 15 | Budget fit to conversion volume, bid strategy, pacing |
| Account structure | 10 | Fragmentation, overlap, naming, campaign purpose |
| Audiences and targeting | 10 | Size, exclusions, overlap, signals |
| Landing page and funnel | 10 | Message match, speed, friction, post-click tracking |
| Reporting and attribution | 10 | Windows, cross-checks against backend, incrementality |
| Delivery health | 5 | Learning status, limited-by-budget flags, disapprovals |

Total = sum of weight x (area score / 10). Mark each area score High confidence (seen in data) or Low confidence (inferred).

### Scoring anchors

| Area | 3 (broken) | 6 (works, leaks) | 9 (strong) |
|---|---|---|---|
| Tracking and measurement | Key conversion not recorded, or counted twice | Events fire but no server-side events or dedup unclear | Browser and server events deduplicated, conversions match backend within the owner's tolerance |
| Creative | One concept, fatigued | A few concepts, little variety by funnel stage | Several distinct concepts per stage with a refresh plan |
| Budget and bidding | Budget far below what the goal needs, or bids cap delivery | Reasonable, some mismatch with conversion volume | Budget and bids fit volume and margin, reviewed against results |
| Account structure | Fragmented, overlapping, no learning exits | Some consolidation needed | Few campaigns with clear purpose and enough volume each |
| Audiences and targeting | Overlap, no exclusions | Some exclusions, weak signals | Clean exclusions, fresh first-party signals |
| Landing page and funnel | Message mismatch or broken tracking | Works with friction | Message match, fast, tracked end to end |
| Reporting and attribution | Platform numbers taken at face value | Windows consistent, no backend check | Backend cross-check and an incrementality plan |
| Delivery health | Disapprovals, no delivery | Learning limited on some | Healthy, stable delivery |

If an area has no usable data, mark it **Not scored**, drop it from the total, rescale the remaining weights to 100, and show which areas were skipped. Do not guess a score for missing data.

### Adjust by account type

- **E-commerce:** weight creative, feed quality, and backend revenue reconciliation.
- **Lead generation:** check lead quality in the CRM before judging cost per lead.
- **B2B with long cycles:** judge on pipeline, not on cost per lead alone.

## Output format

```
Account score: X/100 (confidence: High / Medium / Low)

Bottom line: <two sentences, what matters most>

| Area | Score | Confidence | Key reason |
|---|---:|---|---|

Findings (ranked)
| ID | Area | Finding | Evidence | Severity | Fix | Effort | Expected effect |
|---|---|---|---|---|---|---|---|

Quick wins (next 7 days)
1. ...

Tests (max 3)
| Test | Hypothesis | Primary metric | Duration | Kill rule |
|---|---|---|---|---|

Data gaps and assumptions
- ...
```

Severity: Critical (stops measurement or wastes spend now), High, Medium, Low.
Expected effect is directional (reduces waste, improves signal). Do not promise a percentage lift.

## Rules

- Never invent numbers, benchmarks, or account settings. If a value is missing, say so.
- Thresholds in the platform files are starting heuristics with a verification date. Re-check platform documentation before presenting one as a hard rule.
- Do not recommend edits that would restart learning without saying so and giving a reason.
- Judge efficiency against the user's goal and margins, not generic industry averages.
- Separate what the data shows from what you infer. Label each.
- Do not log into accounts, change settings, or launch anything.

## Cross-platform summary (when several platforms are audited)

```
| Platform | Spend share | Score | Biggest issue | Biggest opportunity |
```

Then state the one cross-platform finding that matters most: overlapping audiences, double-counted conversions, or budget sitting in the weakest platform.

## Worked example (fictional Meta account)

Scores with weights: Tracking 4 (20), Creative 5 (20), Budget and bidding 7 (15), Structure 6 (10), Audiences 6 (10), Landing page 5 (10), Reporting 4 (10). Delivery health: Not scored, no delivery data supplied.

Weighted sum = 8.0 + 10.0 + 10.5 + 6.0 + 6.0 + 5.0 + 4.0 = 49.5 out of 95. Rescaled to 100: 49.5 / 95 = 52.

```
Account score: 52/100 (confidence: Medium), Delivery health not scored

| ID | Area | Finding | Evidence | Severity | Fix | Effort |
|---|---|---|---|---|---|---|
| F1 | Tracking | Purchase counted by pixel and server events without deduplication | Platform 312 purchases vs. 241 backend orders, 29% over | Critical | Send a shared event ID with both events | Medium |
```

## Before you answer

- Does the total equal the weighted sum shown in the table?
- Does every finding cite a data row, screenshot detail, or setting?
- Are Low-confidence scores marked, and areas without data marked Not scored?
- Are the quick wins doable in a week and the tests capped at three?

## Use something else when

The numbers disagree across sources: `paid-media-data-audit`. You need new ad lines: `ad-copy-writer`. You need to plan a test: `experiment-brief`.

