# Example output: seo-audit

> **Illustrative.** "Alder & Thread" is a fictional apparel brand and the data is invented. This is a hand-written example of the intended output format, not a recorded model run. See `docs/status.md`.

**Summary:** Organic clicks fell after a site migration because roughly a third of old product URLs return 404 and two category pages compete for the same query. Fixing redirects is the largest, cheapest recovery.

## Evidence snapshot

| Metric | 8 weeks before migration | 8 weeks after | Change |
|---|---:|---:|---:|
| Clicks | 41,200 | 29,600 | -28% |
| Impressions | 910,000 | 842,000 | -7% |
| Average position | 11.4 | 12.1 | +0.7 (worse) |
| Indexed product URLs (sitemap) | 1,840 | 1,210 | -34% |

Impressions fell much less than clicks, which points at lost pages and lower click-through rather than a collapse in demand.

## Findings (ranked)

| ID | Area | Finding | Evidence | Impact | Confidence | Effort | Fix |
|---|---|---|---|---|---|---|---|
| S1 | Technical | Old product URLs return 404 after migration | 612 URLs in the pre-migration sitemap return 404 in the crawl | High | High | Medium | 301 redirect to the closest new URL |
| S2 | Content | Two category pages target "linen shirts" | /shirts/linen and /collections/linen-shirts both rank positions 9 to 18 for the query | Medium | Medium | Low | Consolidate and redirect |
| S3 | On-page | Titles truncated and duplicated | 140 titles over 60 characters, 38 exact duplicates | Medium | High | Low | Rewrite templates |
| S4 | Technical | Canonical points to the staging domain | 22 pages canonical to a non-production host | High | High | Low | Correct canonical template |

## Quick wins (7 days)

S4, then S1 for the top 100 URLs by prior clicks.

## What was not tested

Core Web Vitals (no field data supplied) and backlinks (no link export supplied).

## Measurement plan

Track clicks and indexed URL count weekly. Expect redirect fixes to show in Search Console over several weeks, not days.
