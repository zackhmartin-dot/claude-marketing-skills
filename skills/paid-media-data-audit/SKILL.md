---
name: paid-media-data-audit
description: Check whether paid media numbers can be trusted by reconciling ad platform data against analytics and backend revenue, then checking tracking, deduplication, attribution windows, and naming. Use when platform ROAS and backend revenue disagree, before budget decisions, or when the user asks for a data audit or tracking audit.
---

# Paid Media Data Audit

## Purpose

Decide how much to trust the numbers before anyone optimizes against them. Output is a reconciliation table, a list of data issues ranked by impact, and fixes.

## Inputs

1. Platform exports (spend, clicks, conversions, conversion value) for the same date range
2. Analytics export (sessions, conversions, revenue by source or campaign)
3. Backend or CRM data (orders, revenue, refunds, leads by date and, if possible, by source)
4. Tracking setup notes: tags, server-side events, consent settings, attribution windows
5. Naming and UTM conventions in use

If one source is missing, run the checks you can and list what was not tested.

## Method

1. **Align the basics.** Same date range, time zone, currency, and revenue definition (gross, net of refunds, tax, shipping). Mismatches here explain many gaps.
2. **Reconcile spend.** Platform spend vs. billing or finance. Spend should match closely. Large gaps point to missing accounts, credits, or currency issues.
3. **Reconcile conversions and revenue.** Build the table below. Expect platforms to report more than backend because of overlapping attribution and view-through credit.
4. **Check tracking health.** Pixel or tag coverage, server-side events, deduplication, event firing on key pages, consent-related loss.
5. **Check attribution settings.** Windows, view-through inclusion, and whether each platform uses a different default. Normalize before comparing.
6. **Check naming and tagging.** UTM coverage, consistent campaign names, orphan traffic labelled direct or unassigned.
7. **Check anomalies.** Zero-spend days with conversions, spikes, duplicate transaction IDs, bot or internal traffic.
8. **Rank issues** by how much they could distort decisions.

## Reconciliation table

| Source | Spend | Conversions | Revenue | ROAS | CPA |
|---|---:|---:|---:|---:|---:|
| Platform A | | | | | |
| Platform B | | | | | |
| Analytics (by source) | | | | | |
| Backend (total) | | | | | |
| Sum of platform claims vs. backend | | | | | |

Formulas: ROAS = revenue / spend. CPA = spend / conversions. Platform overlap = (sum of platform conversions - backend conversions) / backend conversions.

## Output format

```
Trust rating: High / Medium / Low, with the reason and the tolerance used

Reconciliation table
Findings (ranked): ID, issue, evidence, impact on decisions, fix, effort
What can be decided now with this data
What should not be decided yet
Tests not run (missing data)
```

## Rules

- A gap is not an error until you know the cause. List likely causes and the check that would confirm each.
- Do not set a universal acceptable discrepancy. Ask the user what tolerance they accept, or state your assumption and label it.
- Never adjust or "correct" numbers silently. Show original and adjusted values side by side.
- Do not use platform-reported revenue as proof of incrementality.
- Do not touch tags, accounts, or data sources. Recommend only.

## Likely causes of common gaps

Use this to turn a gap into a checklist. Directions are typical, not guaranteed.

| Symptom | Likely causes | Check |
|---|---|---|
| Platform conversions exceed backend orders | Overlapping attribution across platforms, view-through credit, duplicate events (pixel plus server without deduplication), test or cancelled orders counted | Sum platform claims vs. backend. Check dedup event IDs. Compare click-only windows |
| Platform conversions far below backend | Tracking gaps (consent, ad blockers, missing server events), cross-device journeys, offline or phone orders, mis-tagged traffic | Check consent-mode loss, server events, direct vs. unassigned share |
| Analytics revenue below backend | Tag not on confirmation page, refunds or tax definitions differ, sessions lost at payment redirect | Match one day of order IDs line by line |
| Spend differs from billing | Missing account, credits, currency conversion, taxes | Reconcile to invoices, not dashboards |
| Large "direct" or "unassigned" traffic | Missing or broken UTMs, redirects stripping parameters | Run `utm-naming-governor` on live URLs |
| Gap changed suddenly on one date | Tag or template release, consent banner change, platform setting change | Look for deployments and setting edits on that date |

## Worked example (fictional numbers)

Backend: 400 orders, $30,000 revenue. Meta claims 260 conversions, Google claims 240, email platform claims 90.
Sum of claims = 590. Overlap = (590 - 400) / 400 = 47.5%. Meta-reported ROAS cannot be summed with Google's. Rate trust **Medium-Low** for platform ROAS, **High** for backend totals. Use blended MER (backend revenue / total spend) for budget-level decisions and use platform numbers only to compare ads within a platform.

## Trust rating

- **High:** spend matches billing within the tolerance, platform conversions are at or below backend once overlap is explained, and the tracking checks pass.
- **Medium:** one of those three fails, with a known cause that does not change the decision at hand.
- **Low:** spend or conversions cannot be reconciled, or a core tracking check fails.

State the tolerance used and whether the user set it or you assumed it.

## Before you answer

- Did you align date range, time zone, currency, and revenue definition before comparing anything?
- Is every gap paired with at least two candidate causes and a check?
- Does the output say which decisions are safe now and which are not?

## Use something else when

Naming and tagging is the main problem: `utm-naming-governor`. The account itself needs a performance review: `paid-media-audit`. Channel contribution questions: `mmm-analyst`.
