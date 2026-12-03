---
name: marketing-dashboard-creator
description: Design and build a marketing performance dashboard from a metrics file or data description, including KPI choices, definitions, chart selection, layout, data-quality notes, and a standalone HTML output. Use when the user asks for a dashboard, scorecard, or reporting view of marketing data.
---

# Marketing Dashboard Creator

## Purpose

Turn raw metrics into a dashboard that answers specific decisions, not one that shows every number available.

## Inputs

1. The audience (executive, channel owner, finance) and the decisions they make
2. Data: a CSV or table with date, channel, spend, impressions, clicks, conversions, revenue, or equivalent
3. Business model (e-commerce, lead gen, SaaS) so the right KPIs lead
4. Targets, if any
5. Output target: standalone HTML file, spreadsheet, or a spec for a BI tool

If there is no data or column list, ask for one and stop, because nothing can be built or verified without it. If targets or the business model are missing, assume, show the assumption on the dashboard, and continue.

## Method

1. **Start from decisions.** List the three to five questions the dashboard must answer (Are we on pace? Which channel is least efficient? What changed this week?).
2. **Choose KPIs.** Lead with outcome metrics (revenue, qualified leads, CAC, ROAS or MER). Keep activity metrics (impressions, clicks) as supporting detail.
3. **Define every metric.** Formula, source, and refresh timing in a data dictionary. Two people should compute the same number.
4. **Pick chart types by purpose.**
   - Trend over time: line
   - Comparison across channels: sorted bars
   - Share of total: bars, not pies, when more than three parts
   - Efficiency vs. scale: scatter or table with conditional emphasis
   - Exact values: table
5. **Lay out in reading order.** Headline KPIs, then trend, then breakdown, then detail table, then data notes.
6. **Add data-quality flags.** Missing dates, zero-spend days with revenue, tracking gaps. Show them on the dashboard.
7. **Label everything.** Date range, last refresh, currency, attribution window.
8. **Build.** If a script from the companion `marketing-analytics-toolkit` is available, use it to generate a standalone HTML dashboard. Otherwise write one with inline styles and SVG, no external dependencies.
9. **Check.** Recompute at least three headline numbers by hand from the source data and confirm they match.

## Output format

```
Decisions this dashboard supports
KPI list with definitions (data dictionary)
Layout plan
Build output (file) or BI tool spec
Data-quality notes
Verification: three numbers recomputed from source
Refresh plan and owner
```

## Rules

- Never show a number you cannot trace to the source data.
- Show comparison periods and targets with every headline KPI. A number alone has no meaning.
- Avoid 3D charts, dual axes that mislead, truncated bar axes, and decoration.
- Use accessible colors and do not rely on color alone to carry meaning.
- Do not embed API keys or credentials in a dashboard file.
- Remove customer personal data. Aggregate before display.

## Decision-to-metric mapping (example)

| Decision | Primary metric | Supporting view |
|---|---|---|
| Move budget between channels | Marginal or blended efficiency (ROAS or CAC) | Spend and result by channel, trend |
| Pause or fix a campaign | Cost per result vs. target | Frequency, click-through, conversion rate |
| Report progress to leadership | Revenue or pipeline vs. goal | Pace line, prior period |

## Templates by audience

- **Executive:** five headline KPIs with target and prior period, one trend, one channel comparison, one data-quality line. Nothing else.
- **Channel owner:** campaign table with sortable efficiency, creative-level view, change log.
- **Finance:** spend vs. budget, reconciliation to billing, definitions.

## Metric tree

Revenue = visits x conversion rate x average order value. Show the branch that moved, not every branch.

## Anti-patterns

Pie charts with many slices, dual axes that imply correlation, truncated bar axes, ungrounded "health scores," tables with 20 columns, no comparison period, and color as the only signal.

## Accessibility checklist

Text contrast, labels on every mark, no color-only meaning, keyboard-friendly interactive controls, readable on a phone.

## Companion code

`marketing-analytics-toolkit/dashboard/build_dashboard.py` builds a standalone HTML dashboard from a weekly CSV and is a worked reference. Use it when the user wants a file, and adapt its KPI list to their decisions.

## Before you answer

- Is every KPI defined with formula and source?
- Did you recompute three headline numbers from the raw data?
- Does the first screen answer the audience's top question?

## Use something else when

The user wants a written weekly summary instead of a dashboard: `weekly-marketing-report`.
