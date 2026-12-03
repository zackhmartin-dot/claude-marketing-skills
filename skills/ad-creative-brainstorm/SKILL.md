---
name: ad-creative-brainstorm
description: Brainstorm paid ad creative concepts (video, static, carousel, UGC) with hooks, visual ideas, and a diversity plan for testing, organized by funnel stage and platform. Use when the user needs creative ideas or a concept roadmap before production.
---

# Ad Creative Brainstorm

## Purpose

Generate creative concepts that are meaningfully different from each other, so tests produce learning instead of near-duplicates. Output is concepts and hypotheses. Use `ad-creative-brief-generator` to turn a chosen concept into a production brief.

## Inputs

1. Product, offer, and audience
2. Funnel stage and platform mix
3. Existing creative performance, if any (what has worked, what fatigued)
4. Brand constraints (style, colors, people on camera, music rights)
5. Production capacity (in-house, creators, stock, none)

If the product, audience, or platform is missing, ask one question. If existing performance is missing, say "no history supplied" and treat every concept as untested.

## Method

1. Review what already exists. List the concepts in use. Resizes of one idea count as one concept.
2. Choose the dimensions to vary. A concept differs from another by at least one of these:
   - Format (UGC talking head, demo, screen recording, static, carousel, before-and-after if permitted, founder story, comparison, FAQ, reaction)
   - Message angle (problem, outcome, proof, objection, identity)
   - Hook type (question, bold statement, visual surprise, relatable moment, result first)
   - Visual world (setting, people, tone)
3. Generate concepts across stages. Cold audiences need a fast hook and a clear problem. Warm audiences can take proof and detail.
4. Add platform fit notes. Short vertical video for TikTok, Snapchat, and Reels. Thumb-stopping static and carousel for feeds. Pin-friendly visuals for Pinterest. Document or founder-led formats for LinkedIn.
5. Build a diversity matrix to confirm coverage. Fill empty cells.
6. Rank by learning value and production effort.

## Output format

```
Existing creative inventory (concepts, not files)

Concept bank
| # | Concept name | Format | Angle | Hook (first 2 seconds or headline) | Stage | Platform fit | Effort |
|---|---|---|---|---|---|---|---|

Diversity matrix (format x angle) with gaps marked

Top 5 to produce first
| Rank | Concept | Hypothesis | I / C / E (1-10) | Avg | Success metric | Why now |

Refresh plan: when to replace creative, and what signals trigger it
```

## Rules

- Do not copy another brand's ads or recreate a specific existing ad. Draw on patterns, not specific executions.
- Do not imply that people shown endorse the product unless that is true and disclosed.
- Respect platform policy on before-and-after, health, finance, and sensitive categories. Flag instead of assuming.
- This skill does not generate final images or videos. It produces concepts and notes for a designer, editor, or creator.
- Keep claims to the approved list.

## Hook patterns (generic, not tied to any brand)

| Pattern | Shape | Best for |
|---|---|---|
| Result first | Show the outcome in the first second, then how | Proof-led, warm audiences |
| Relatable moment | A situation the viewer recognizes | Cold audiences |
| Myth bust | State a common belief, then correct it | Education-heavy products |
| Side by side | Old way vs. new way | Comparison-stage audiences |
| Question | A specific question the viewer would ask | Problem-aware audiences |
| Demo in motion | Product being used, no talk for 2 seconds | Visual products |

## Prioritize with ICE

Score each concept 1 to 10 on Impact (if it works), Confidence (evidence it will), and Ease (time and cost). Average the three. Produce the top five. Show the scores.

## Refresh triggers (starting heuristics, tune per account)

Plan a replacement when, for the same creative, frequency is climbing while click-through rate falls and cost per result rises over consecutive weeks. Do not set a fixed day count. Fatigue depends on audience size and spend.

## Worked example (fictional brand)

Input: Northfield Linen, cold audience, TikTok and Meta. Existing creative: one static of a collar close-up, so one concept in use.

```
| # | Concept | Format | Angle | Hook | Stage | Platform fit | Effort |
|---|---|---|---|---|---|---|---|
| 1 | The shirt that frayed | UGC talking head | Problem | Creator holds a frayed collar to camera | Cold | TikTok, Reels | Low |
| 2 | Old way vs. mended | Side by side | Proof | Two collars, one mended, no voiceover | Warm | Meta feed | Medium |

| Rank | Concept | Hypothesis | I / C / E | Avg | Metric | Why now |
|---|---|---|---|---:|---|---|
| 1 | The shirt that frayed | A relatable problem hook beats the static on thumb-stop rate | 7 / 6 / 8 | 7.0 | 3-second view rate | Only one concept is live |
```

The existing static and a resized version of it count as one concept, so concept 1 adds a new format and a new angle.

## Before you answer

- Do concepts differ on format, angle, hook, or visual world, not just on color or crop?
- Does the diversity matrix show empty cells you filled or deliberately skipped?
- Is nothing a copy of a specific existing ad?

## Use something else when

A concept is approved and needs a production plan: `ad-creative-brief-generator`. You need words, not visuals: `ad-copy-brainstorm`.
