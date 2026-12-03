---
name: ad-creative-brief-generator
description: Turn a chosen ad concept into a production-ready creative brief with script or shot list, on-screen text, format specs to verify, variant plan, compliance notes, and naming. Use when a concept is approved and a designer, editor, or creator needs a brief.
---

# Ad Creative Brief Generator

## Purpose

Give a designer, editor, or creator everything needed to produce a concept without guessing. Output is a brief and, where useful, prompts for generation tools. It does not render final creative.

## Inputs

1. The approved concept and the angle it tests
2. Audience, funnel stage, offer, and call to action
3. Platform and placements
4. Approved claims and mandatory disclosures
5. Brand assets, tone, and restrictions
6. Deadline and who produces it

If the concept, platform, or approved claims are missing, ask one question. If brand assets or the deadline are missing, continue and list them as open items in the asset checklist.

## Method

1. State the single goal of the ad and the one thing the viewer should remember.
2. Write the hook. For video, specify the first two seconds frame by frame.
3. Write the structure. Video: timestamped script with visuals, voiceover, and on-screen text. Static: layout, hierarchy, and copy. Carousel: card-by-card.
4. List format specs for each placement. Verify current specs in the platform before production. Do not guess dimensions or durations.
5. Plan variants. Change one thing at a time: hook, first frame, proof, offer, or call to action.
6. Add safe zones and legibility notes (text over interface elements, sound off, captions).
7. Add compliance notes and required disclosures.
8. Set the naming convention so results trace back to the creative.
9. Add an asset checklist and approval steps.

## Output format

```
Brief summary: goal, audience, single message, call to action

Concept and hook

Structure
| Time or card | Visual | Voiceover or text | On-screen text |
|---|---|---|---|

Variants plan (what changes in each)
Specs to verify per placement
Safe zones and legibility notes
Compliance and disclosures
Naming convention: <channel>_<concept>_<variant>_<yyyymm>
Asset checklist
Success metric and how the result will be read
```

## Rules

- Use only approved claims, prices, and proof. Never invent a testimonial or statistic.
- For creator or UGC content, include disclosure requirements and usage rights.
- Music, fonts, and footage must be licensed. Flag any asset whose rights are unknown.
- If generation prompts are requested, include the instruction not to add logos, trademarks, or real identifiable people, and review all outputs before use.
- Do not state platform dimensions or durations as facts. Mark them as "verify."

## Worked mini example: 20-second UGC video (fictional brand)

```
Goal: first linen shirt purchase. One thing to remember: "free mending for two years."
Hook (0:00-0:02): Creator holds a frayed collar to camera. On-screen: "Your shirt shouldn't die in a year."
0:02-0:08: Voiceover names the problem, quick cuts of wear and tear.
0:08-0:15: Reveal of the shirt, fabric close-up, mending offer on screen.
0:15-0:20: Call to action: "See the collection." Logo last.
Variants: A = frayed collar hook, B = result-first hook. Change only the first two seconds.
Captions on, sound-off legible. Disclosure: required if the creator is paid or gifted.
```

## Generation-tool prompt template (if requested)

```
Create a [format] of [subject] in [setting], [lighting], [style]. Vertical 9:16 framing, subject centered, space at top and bottom for platform UI.
Do not include logos, brand names, text, or real identifiable people. Do not copy any existing ad.
```

Review every generated output by eye for artifacts, wrong product details, and rights issues before use.

## Accessibility and compliance checklist

- Captions for all speech, text over a plain area with enough contrast
- Required disclosures present and visible (paid partnership, sponsored)
- Music, fonts, footage, and creator usage rights confirmed in writing
- No claim outside the approved list

## Before you answer

- Can a creator shoot this without asking you a question?
- Are specs marked "verify" and not stated as fact?
- Does each variant change exactly one thing?

## Use something else when

No concept is chosen yet: `ad-creative-brainstorm`. You need caption or headline text only: `ad-copy-writer`.
