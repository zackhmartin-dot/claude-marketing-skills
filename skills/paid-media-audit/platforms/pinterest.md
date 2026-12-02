# Pinterest audit checks

Last verified against public sources: 2026-12-02. See `docs/references.md`. Pinterest updates its ad products often, so confirm in Ads Manager.

## Data to request

- Campaign, ad group, and ad level export with spend, impressions, clicks, saves, conversions, cost per conversion
- Attribution windows used in reporting
- Event Quality Score and conversion diagnostics screenshots
- Catalog and feed status for shopping campaigns
- Backend orders or leads for the same dates

## Tracking and measurement

- Pinterest recommends using the Conversions API alongside the Pinterest Tag. Check whether both are active.
- When both send the same event, the events need to be deduplicated. Pinterest's help documentation covers this, and counting twice inflates results.
- Event Quality Score in Ads Manager gives a quick read on signal quality. Check what is flagged.
- Do Pinterest conversions reconcile with backend within an accepted tolerance?

## Shopping and catalog

- Feed health: titles, images, availability, price accuracy, disapprovals
- Product grouping by margin or performance
- Whether shopping campaigns are separate from prospecting campaigns so results are readable

## Targeting

- Keyword and interest targeting: relevance and overlap between ad groups
- Customer list and lookalike-style audiences: source quality and freshness
- Exclusions for existing customers in prospecting

## Creative

- Vertical, clean, high-quality imagery that works as a standalone pin
- Text overlay legible on mobile
- Variety of concepts and formats (standard, video, collection, carousel)
- Evergreen vs. seasonal content: Pinterest planning often starts earlier than the event, so check timing
- Fatigue: falling CTR or save rate for the same pin over time

## Measurement and attribution

- Pinterest user behavior includes saving and returning later, so shorter windows can understate impact. Compare windows consistently and cross-check against backend and any incrementality data.
- Do not compare Pinterest results under a different window against other platforms without noting it.

## Budget and bidding

- Optimization goal matches the real objective
- Budget vs. conversion volume per ad group
- Bid or cap settings vs. actual delivery

## Common traps

- Tag only, no server-side events
- Judging a channel built for planning on last-click alone
- Poor feed quality blamed on the platform
- Ignoring seasonality in the planning cycle
