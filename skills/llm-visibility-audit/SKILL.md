---
name: llm-visibility-audit
description: Assess how a brand appears in AI search and chat answers (such as ChatGPT, Claude, Perplexity, Gemini, and Google AI Overviews) by testing a set of buyer questions, recording mentions, citations, accuracy, and competitor presence, then recommending content and technical fixes. Use when the user asks about AI search visibility, generative engine optimization, or whether AI tools recommend their brand.
---

# LLM Visibility Audit

## Purpose

Create a baseline of how AI answer engines describe and cite a brand, find gaps, and recommend fixes. The field has no settled methodology. Treat results as samples, not rankings.

## Inputs

1. Brand name, domain, products, and the entity facts that should be true (what it is, who it serves, pricing model, key claims)
2. Main competitors
3. The buyer questions that matter (or enough audience detail to write them)
4. AI answers the user has already collected, or permission to describe how to collect them. This skill does not access the engines itself unless tools for that are available in the session.
5. Site access or a page list for the readiness review

## Method

1. **Build the query set.** Write 20 to 50 questions across intent types: category discovery ("best X for Y"), comparison ("X vs Z"), problem-led ("how do I solve..."), brand-specific ("is [brand] good for..."), and pricing or alternative queries.
2. **Collect answers.** For each query and each engine, record the answer text and cited sources. Repeat each query several times and in a fresh session, because answers vary between runs.
3. **Score each answer.** Fields: brand mentioned (yes or no), position in the answer, cited with a link (yes or no), sentiment, factual accuracy against the entity facts, and which competitors appear.
4. **Summarize.** Mention rate and citation rate by query type and engine, with the run count shown. Report ranges, not single numbers.
5. **Find causes.** For queries where the brand is absent, look at what the engine cited instead. Note content types, structure, and sources that win.
6. **Review readiness.**
   - Crawl access: robots.txt and any bot controls, applied as a business decision, not a default
   - Clear entity information: what the company is, who it serves, consistent naming
   - Pages that answer buyer questions directly, with specific facts, dates, and sources
   - Structured data that matches visible content
   - Third-party presence: reviews, directories, and credible mentions
   - Freshness of key pages
7. **Recommend.** Rank fixes by expected effect and effort. Include a retest schedule.

## Output format

```
Baseline summary (with number of runs and date)

Results table
| Query | Type | Engine | Runs | Mentioned | Cited | Accurate | Competitors shown |
|---|---|---|---:|---|---|---|---|

Gap analysis (where absent and why)
Inaccuracies found (claim, what the engine said, correct fact, source to fix)
Readiness review
Action plan (ranked): content, technical, third-party
Retest plan: queries, cadence, and what change would count as real
```

## Rules

- Report uncertainty. Answers change between runs and between days. Say how many runs each number is based on.
- Do not promise placement or citations, and do not claim any tactic is proven. Evidence for what drives citation is still developing and often comes from vendors.
- Verify every URL an engine cites. Engines can produce wrong or invented links.
- Do not recommend manipulation: hidden text aimed at models, fake reviews, or prompt injection in pages.
- Treat AI referral traffic as one signal, not the full picture. Many answers satisfy users without a click.
- Do not log in to accounts or run bulk automated queries that violate a service's terms.

## Sampling design

- Write 20 to 50 queries across intent types. Run each at least 3 times per engine, in fresh sessions, because answers vary.
- Record the date, engine, model name or version if shown, logged-in or logged-out state, and location settings.
- Store the full answer text and every cited URL.
- Report results as counts out of runs ("mentioned in 4 of 6 runs"), not as one percentage from one run.

## Scoring

| Field | Scale |
|---|---|
| Mentioned | 0 or 1 |
| Cited with a working link | 0 or 1 |
| Accuracy vs. entity fact sheet | 0 wrong, 1 partly right, 2 right |
| Sentiment | negative, neutral, positive |
| Position | first named, middle, last, not named |

Mention rate = mentioned runs / total runs, per engine and query type. Citation share = answers citing the brand's domain / answers citing any source, for the same query set.

## Entity fact sheet (create first)

```
Legal or trading name:
What it is, in one sentence:
Who it serves:
Pricing model:
Three claims that must appear correctly:
Common wrong facts to watch for:
Competitors to track:
```

## Worked example (fictional brand)

Brand: Tallybox, project software for small agencies. Entity fact: "no free plan, 14-day trial". Query: "best project tool for small agencies". 6 runs on one engine, fresh sessions, logged out, 2026-12-03.

```
| Query | Type | Engine | Runs | Mentioned | Cited | Accurate | Competitors shown |
|---|---|---|---:|---|---|---|---|
| best project tool for small agencies | Category | Engine A | 6 | 2 of 6 | 0 of 6 | 1 partly right | Rivetly (5 of 6) |

Inaccuracy: in one run the engine said Tallybox has a free plan. Correct fact: 14-day trial, no free plan. Fix: state the pricing model in one sentence at the top of the pricing page.
```

Report "mentioned in 2 of 6 runs", not "33%", and note that one engine and one query are a sample, not a ranking.

## Before you answer

- Did you state how many runs each number rests on?
- Did you check each cited URL actually exists and says what the engine claims?
- Did you avoid promising placement or citing a tactic as proven?

## Use something else when

The question is traditional search rankings: `seo-audit`. The question is competitor movements: `competitor-watch`.
