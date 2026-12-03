---
name: seo-audit
description: Audit a website's search performance from crawl exports, Search Console data, or page lists and return prioritized technical, on-page, and content fixes with evidence. Use when the user asks for an SEO audit, wants to know why organic traffic dropped, or needs an SEO action plan.
---

# SEO Audit

## Purpose

Find what limits organic search performance, show the evidence, and rank fixes by expected value and effort. Read-only. No site changes.

## Inputs

1. Site URL and business goal (leads, sales, signups, content reach)
2. At least one of: crawl export, Search Console performance export (queries, pages, clicks, impressions, position), analytics landing page data, XML sitemap, robots.txt
3. Target markets, languages, and competitors (optional)
4. Recent changes: migrations, redesigns, CMS or template changes, algorithm update dates

If data is missing, run the checks the data supports and list what was not tested.

## Method

1. **Baseline.** Trend of clicks, impressions, CTR, and average position. Note when changes began and compare to known site changes.
2. **Technical.**
   - Indexability: noindex tags, robots rules, canonical tags, redirect chains, soft 404s, duplicate URLs, parameter handling
   - Status codes: 4xx and 5xx errors, orphan pages, sitemap vs. crawl mismatch
   - Rendering: content that depends on scripts
   - Performance: Core Web Vitals and mobile experience from supplied data
   - Structured data: present, valid, and accurate to visible content
3. **On-page.** Titles, meta descriptions, headings, internal links, image alt text, and whether the page matches the search intent of its main queries.
4. **Content.** Thin or duplicate pages, keyword cannibalization (two pages competing for the same query), outdated pages, gaps where impressions exist but no page targets the query well.
5. **Authority signals.** Only if link data is supplied. Do not invent link metrics.
6. **Opportunities.** Pages ranking in positions where small improvements move clicks, high-impression and low-CTR queries, and pages that lost clicks.
7. **Prioritize.** Score each item by impact, confidence, and effort (1 to 5 each). Impact x confidence / effort ranks the list.

## Output format

```
Summary: three sentences on what is limiting search performance

Evidence snapshot
| Metric | Period A | Period B | Change |

Findings (ranked)
| ID | Area | Finding | Evidence (URL or data) | Impact | Confidence | Effort | Fix |
|---|---|---|---|---|---|---|---|

Quick wins (7 days)
Projects (30 to 90 days)
What was not tested and why
Measurement plan: which metric to watch for each fix and for how long
```

## Rules

- Evidence for every finding: a URL, a data row, or a count. No evidence, no finding.
- Do not promise rankings or traffic gains. Describe expected direction.
- Separate correlation from cause. A drop after a site change is a lead, not proof.
- Do not recommend keyword stuffing, hidden text, link schemes, or other practices that violate search engine guidelines.
- Do not edit the site or submit anything to search engines.
- Pair with `llm-visibility-audit` for AI search presence.

## Analysis recipes

- **Striking distance.** From Search Console, list queries with meaningful impressions and average position roughly 8 to 20. Small ranking gains here usually move clicks most. Check whether the ranking page matches the query's intent before changing it.
- **CTR gaps.** Compare each query's click-through rate with other queries at a similar position. A page well below its peers likely has a weak title or description.
- **Brand vs. non-brand.** Split queries containing the brand name. A drop in total clicks can hide steady non-brand clicks, or the reverse.
- **Cannibalization.** For each query, count distinct pages receiving impressions. Two pages sharing a query with unstable positions is a lead, not proof.
- **Lost pages.** Compare pre- and post-change page lists. Pages that had clicks before and none now are first candidates.

## Technical checklist (confirm each against current search engine documentation)

Indexability and robots rules, canonical correctness, redirect chains longer than one hop, soft 404s, duplicate parameter URLs, hreflang pairs that return links to each other, paginated and faceted URL handling, rendering of key content without scripts, and structured data that matches visible content. Title and description length guidance is approximate, since truncation depends on pixel width, not characters.

## Priority score

Impact (1 to 5) x Confidence (1 to 5) / Effort (1 to 5). Show the three inputs. A cheap, high-confidence fix beats a large, uncertain one.

## Migration sub-playbook

For a site change: map old to new URLs, check every top-traffic old URL returns a single 301 to its closest equivalent, check canonical and sitemap use new URLs, compare indexed counts weekly, and watch impressions before clicks.

## Worked example (fictional site)

Search Console export, last 28 days. Query "linen shirt care guide": 4,200 impressions, average position 11.3, CTR 0.8%, so about 34 clicks.

```
| ID | Area | Finding | Evidence | Impact | Confidence | Effort | Fix |
|---|---|---|---|---|---|---|---|
| S1 | Opportunity | Query sits at the bottom of page 2 with a weak title | /care-guide, 4,200 impressions, position 11.3, CTR 0.8% | 4 | 3 | 2 | Rewrite the title to match the query, add a short answer block above the fold |

Priority = Impact x Confidence / Effort = 4 x 3 / 2 = 6.0
Measurement plan: watch clicks and position for this query for 4 weeks.
```

Describe the expected direction (more clicks if position improves), not a number.

## Before you answer

- Every finding has a URL, count, or data row as evidence?
- Did you separate what you saw from what you infer?
- Did you say what was not tested and why?

## Use something else when

The question is about AI answers, not search rankings: `llm-visibility-audit`. The question is about page conversion: `landing-page-cro-audit`.
