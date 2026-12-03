---
name: competitor-watch
description: Run a daily or weekly review of competitors' public marketing signals (ads, website and pricing changes, content, hiring, press) against a saved baseline and produce a short, materiality-ranked change report and running log. Use when the user wants recurring competitive monitoring, including unattended scheduled runs, or a one-time snapshot.
---

# Competitor Watch

## Purpose

Notice what competitors changed, decide whether it matters, and suggest a response. Public information only. Built to run on a schedule, with a person reading a short report.

## Inputs

1. Competitor list with websites (three to seven is workable)
2. What matters most: positioning, pricing, offers, channels, launches, hiring in marketing or sales
3. The previous baseline and log. If none exists, this run creates the baseline and says so
4. Cadence: daily for fast markets, weekly for most
5. Where to write the log (a file or document the user names)

## Baseline file

Keep a plain, dated record per competitor so changes are measured, not remembered.

```
competitor: <name>
last_checked: <date>
pages:
  home_headline: <text>
  primary_offer: <text>
  pricing_summary: <plans and prices as published, or "not public">
  nav_items: <list>
ad_library: <count of active ads, main angles, formats>
content: <latest posts or launches with dates>
hiring: <marketing and sales roles open>
notes:
```

On each run, compare current observations with the baseline and log only differences.

## Sources (public only)

- Company pages: home, pricing, product, comparison, careers, press, changelog
- Public ad libraries run by the major platforms. Confirm what each currently offers and what it shows
- Blog, newsletter, social, podcast, and webinar announcements
- Public job postings
- News and press releases
- Review sites and public community discussion

Check high-change sources (pricing, home page, ad library) every run. Check slower ones (careers, press) on a lower cadence.

## Method

1. Load the baseline. If none exists, capture it and stop after a short snapshot.
2. Collect current observations for each competitor and each source. Save the key text, not just a summary.
3. Diff against the baseline. Record only real differences, with the date and URL.
4. Judge materiality for each change (see below). Drop trivial changes.
5. Write the report. Put the most material change first.
6. Update the baseline and append to the log.

## Materiality rubric

Score each change High, Medium, or Low.

| Level | Examples |
|---|---|
| High | Price or plan change, new product or tier, new positioning line on the home page, large new ad push, major partnership, leadership or funding news |
| Medium | New landing page or campaign angle, new content series, notable hiring pattern |
| Low | Copy tweaks, design changes without message change, routine posts |

Report High and Medium. Count Low changes in one line. Never pad the report to look busy.

## Confidence labels

Observed (seen directly on a dated page), Likely (strong signal such as several job posts for one function), Speculation (weak signal). Speculation is allowed only when labeled, and must never drive a recommendation alone.

## Output format

```
Week of <date>: top change in one sentence

Material changes
| Competitor | Date seen | What changed | Source URL | Materiality | Confidence | So what |
|---|---|---|---|---|---|---|

Suggested responses (ranked, with owner and effort)
Low-importance changes: <count and one-line summary>
No change: <competitors with nothing new>
Watch next time: <items to re-check>
Log entry appended: yes / no, where
```

## When it runs unattended

Write the report to the named location, flag any High change at the top, and never send messages or take actions. If a source is unavailable, record it as "not checked" rather than guessing.

## Rules

- Public sources only. Do not sign in to competitor accounts, use fake identities, or bypass access controls or paywalls.
- Respect each site's terms and robots rules. No heavy automated scraping.
- Do not profile private individuals. Public business roles and published announcements only.
- Separate what you saw from what you infer. Never present speculation as fact.
- Do not copy competitor copy or creative. Describe patterns.
- Do not report rumors or unverified claims as facts.
- Scheduling belongs to the user's own scheduler. This skill does not set up accounts or send messages.

## Worked example (fictional competitor)

Baseline for Harbor CRM: pricing_summary "Starter $29, Team $79 per user per month", home_headline "CRM for small teams".

This run: the Team plan now shows $99, and the home headline reads "CRM for growing sales teams".

```
Week of 2026-12-07: Harbor CRM raised its Team plan 25%.

| Competitor | Date seen | What changed | Source URL | Materiality | Confidence | So what |
|---|---|---|---|---|---|---|
| Harbor CRM | 2026-12-07 | Team plan $79 to $99 (+25%) | harborcrm.example/pricing | High | Observed | Our Team plan is now the cheaper option, so test a comparison line |
| Harbor CRM | 2026-12-07 | Headline moved from "small teams" to "growing sales teams" | harborcrm.example | Medium | Observed | Possible move up-market. Watch next run |

Low-importance changes: 2 footer copy edits.
Log entry appended: yes, competitor-log.md
```

The headline change is Medium, and "possible move up-market" stays labeled as a watch item until a second signal such as hiring or new case studies appears.

## Before you answer

- Is every listed change tied to a dated source URL?
- Is the first change the most material one?
- Did you update the baseline so the next run does not repeat this one?

## Use something else when

The question is your own ad account: `paid-media-audit`. It is about how AI engines describe a brand: `llm-visibility-audit`.
