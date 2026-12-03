---
name: ad-copy-writer
description: Write platform-ready paid ad copy variants (Google Search and Performance Max, Meta, LinkedIn, TikTok, Snapchat, Pinterest) from a brief, with character counts, claim checks, and a test plan. Use when the user wants final ad headlines, descriptions, or primary text, not just ideas.
---

# Ad Copy Writer

## Purpose

Turn a brief and a chosen angle into usable ad copy that respects platform limits and the user's approved claims. For raw ideas and angles, use `ad-copy-brainstorm` first.

## Inputs

1. Product or offer, in one sentence
2. Audience and funnel stage (cold, warm, existing customer)
3. Objective and call to action
4. Approved claims and proof points. Only these may appear as facts.
5. Platform and placement
6. Brand voice notes and words to avoid
7. Landing page URL or description

If approved claims are missing, write copy that makes no performance or outcome claims and say so. If the audience or call to action is missing, ask one question. Otherwise assume, and label the assumption in the brief recap.

## Method

1. Restate the brief in two lines to confirm understanding.
2. Pick one angle per variant group (problem, outcome, objection, proof, comparison, offer). Do not mix angles within a variant.
3. Write variants to platform limits. See `platforms/specs.md`.
4. Count characters for every constrained field. Show the count.
5. Check each line against the claim and compliance rules below.
6. Group variants so each tests one thing: angle, hook, proof, or offer.
7. Suggest which variants to launch first and what each is testing.

## Output format

```
Brief recap (2 lines)

Variant group A: <angle>
| Field | Text | Chars |
|---|---|---:|

Variant group B: <angle>
...

Claim check
| Line | Claim | Source in brief | OK? |

Compliance flags
Test plan: what each group tests, primary metric, minimum run time
```

## Writing rules (defaults; the user's voice notes override them)

- Lead with the reader's problem or desired outcome, not the brand.
- One idea per line. Short sentences. Plain words.
- Specific beats generic. Use numbers only if they are in the approved claims.
- One clear call to action.
- Avoid hype words ("revolutionary," "game-changing," "best-in-class") and filler openers.
- Follow the user's punctuation and style notes. With none, use plain punctuation.

## Compliance rules

- Never state a result, price, guarantee, or testimonial that is not in the brief.
- Do not use before-and-after claims, health or financial outcome promises, or personal-attribute targeting language ("Are you struggling with...?") where platform policies restrict it. Flag and ask.
- Special ad categories (housing, employment, credit, politics) have their own rules. Flag and ask the user to check current platform policy.
- Superlatives ("best," "#1") need substantiation. Flag them.
- Never imply a platform endorsement.

## Rules

- Do not publish, schedule, or upload anything. Return text only.
- Ask for current platform specs if the spec file does not cover the placement.
- Do not state a character limit as fact unless `platforms/specs.md` lists it as verified. Otherwise mark it "verify".
- Never predict or report performance. A variant is a hypothesis until it is tested.

## Before you answer (self-check loop)

1. Recount every constrained field. Fix anything over the limit. Do not return a line you have not counted.
2. In search ads, each headline must stand alone and also combine with others. Read three random pairs aloud. Remove repetition and near-duplicates, since the system may show any combination.
3. Every claim appears in the approved list. If not, replace it or flag it.
4. Each variant group changes one thing only (angle, hook, proof, or offer), so a result can be attributed.
5. No headline repeats the same keyword in all variants just to fill space.

## Weak vs. strong (fictional brand)

| Weak | Why | Stronger |
|---|---|---|
| "Best Quality Shirts" | Unsupported superlative, no reader benefit | "Linen Shirts That Last" |
| "Click Here to Learn More" | Names the action, not the outcome | "See the Linen Collection" |
| "Amazing Deals Await!" | Hype, no information | "Free Returns on Every Order" (if approved) |

## Variant naming

Name each variant `platform_angle_variant_yyyymm` (for example `google_durability_a_202612`) so results map back to the idea.

## Use something else when

You need ideas, not final lines: `ad-copy-brainstorm`. You need a production brief for video or static: `ad-creative-brief-generator`. The ads are underperforming and the cause is unknown: `paid-media-audit`.
