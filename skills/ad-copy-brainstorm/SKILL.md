---
name: ad-copy-brainstorm
description: Generate a wide, organized set of ad copy angles, hooks, and headline ideas for a product and audience, ranked by testable hypothesis. Use when the user wants ideas, angles, or hooks before writing final ad copy.
---

# Ad Copy Brainstorm

## Purpose

Produce many distinct angles quickly, then narrow to the few worth testing. Output is ideas and hypotheses, not final copy. Use `ad-copy-writer` to finish the chosen angles.

## Inputs

1. Product or offer and the one-line promise
2. Audience, and what they already believe or have tried
3. Funnel stage and awareness level (does not know the problem, knows the problem, compares solutions, ready to buy)
4. Approved proof points and real customer language (reviews, support tickets, sales calls) if available
5. Constraints (claims to avoid, brand voice, platform)

If the product promise or the audience is missing, ask one question. If only proof points or customer language are missing, continue, say "no proof supplied", and list it under Gaps.

## Method

1. List the audience's problems, desired outcomes, objections, and alternatives. Use their words where supplied.
2. Generate angles across these families. Aim for at least two ideas per family.
   - Problem (name the pain)
   - Outcome (paint the result)
   - Objection (answer the doubt)
   - Proof (specific, approved evidence)
   - Comparison (versus the old way or an alternative)
   - Identity (who this is for)
   - Curiosity (a real open loop the page can close)
   - Offer (price, bundle, guarantee, only if true)
3. For each angle, write a one-line hook and the belief it targets.
4. Match angles to awareness level. A cold audience needs problem or curiosity. A warm audience needs proof, objection, or offer.
5. Cut duplicates. Two angles that say the same thing are one angle.
6. Rank the top five by expected learning value, not by how clever they sound. State the hypothesis for each.

## Output format

```
Audience map (problems, outcomes, objections, alternatives)

Angle bank
| # | Family | Angle | Hook line | Belief targeted | Best for (stage) |
|---|---|---|---|---|---|

Top 5 to test
| Rank | Angle | Hypothesis | Learning / Fit / Ease (1-5) | Total | Metric to watch | Risk |
|---|---|---|---|---:|---|---|

Gaps: what we do not know about the audience that would sharpen these
```

## Rules

- Do not invent customer quotes, statistics, or testimonials. Mark any placeholder as such.
- No manipulative urgency or false scarcity.
- Do not write angles that rely on a claim the user has not approved.
- Quantity first, then cut. Do not self-censor in the bank, but flag compliance risk next to the idea.

## Awareness level to angle

| Audience awareness | Lead with | Avoid |
|---|---|---|
| Does not know the problem | A relatable moment or symptom | Product features |
| Knows the problem | The cost of the problem, then the outcome | Brand story |
| Compares solutions | Differentiator, proof, comparison | Generic benefits |
| Ready to buy | Offer, risk reversal, clarity | Long education |

## Mine real customer language

If supplied, pull phrases from reviews, support tickets, sales-call notes, and survey answers. Group by theme and count frequency. Quote customers only when the source text is provided. Never invent a quote. Mark any placeholder `[PLACEHOLDER: replace with real customer words]`.

## Rank the top five

Score each angle 1 to 5 on Learning value (what we learn if it wins or loses), Fit to audience awareness, and Ease to produce. Rank by the sum and break ties on learning value. Show the scores.

## Banned patterns

Fake urgency or scarcity, health or financial outcome promises, "are you struggling with..." copy that implies knowledge of a personal attribute, and vague superlatives.

## Worked example (fictional brand)

Input: Northfield Linen sells linen shirts at $98. Promise: shirts that last years. Audience: office workers whose shirts fray within a year. Awareness: knows the problem. Approved proof: free mending for two years.

```
| # | Family | Angle | Hook line | Belief targeted | Best for |
|---|---|---|---|---|---|
| 1 | Objection | Cheap shirts cost more over time | "Three $30 shirts, or one that lasts?" | Quality is not worth the price | Knows the problem |
| 2 | Proof | Free mending | "We fix it free for two years." | It will fall apart | Compares solutions |

| Rank | Angle | Hypothesis | L / F / E | Total | Metric | Risk |
|---|---|---|---|---:|---|---|
| 1 | Cost over time | If we lead with cost per year, click-through rises among price-wary visitors | 5 / 4 / 5 | 14 | CTR, cost per purchase | Reads as a price claim, needs the math in the ad |

Gaps: we do not know how many buyers have tried mending services before.
```

## Before you answer

- At least two angles per family, with no two saying the same thing?
- Each top-five angle has a hypothesis a result could disprove?
- Every placeholder labeled, none disguised as a real quote?

## Use something else when

An angle is chosen and you need finished lines: `ad-copy-writer`. The question is about visuals: `ad-creative-brainstorm`.
