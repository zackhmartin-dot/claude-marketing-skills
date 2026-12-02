---
name: landing-page-cro-audit
description: Audit a landing page or short funnel for conversion barriers using the page, screenshots, and analytics data, then propose prioritized test ideas with hypotheses. Use when the user asks why a page is not converting or wants conversion rate optimization ideas.
---

# Landing Page CRO Audit

## Purpose

Find the highest-value reasons visitors do not convert and turn them into testable hypotheses. It does not promise lift.

## Inputs

1. Page URL or screenshots (desktop and mobile)
2. Traffic source and the ad or message that sends visitors
3. Analytics: visits, conversion rate, bounce or engagement, device split, scroll or click data if available
4. The offer, price, and what the visitor must do
5. Form fields or checkout steps

## Method

1. **Message match.** Does the page continue the promise of the ad or link that brought the visitor? Compare headline, offer, and imagery.
2. **First screen.** Within a few seconds on mobile, can a stranger tell what this is, who it is for, and what to do next?
3. **Value and proof.** Specific benefits, relevant evidence, and trust signals that are real and verifiable.
4. **Friction.** Form length, unclear next steps, hidden costs, slow load, intrusive popups, confusing navigation, and competing calls to action.
5. **Objections.** Price, risk, time, fit. Is each answered where it arises?
6. **Mobile and speed.** Layout, tap targets, and load experience from supplied data.
7. **Tracking.** Do events fire correctly so results can be trusted?
8. **Segment the data.** Compare device, source, and new vs. returning visitors. Averages hide problems.
9. **Generate hypotheses.** For each barrier, write a testable change and rank by expected impact, confidence, and effort.

## Output format

```
Summary: the main barrier in two sentences

Findings
| ID | Area | Observation | Evidence | Why it matters | Severity |

Test backlog (ranked)
| Rank | Hypothesis | Change | Primary metric | Effort | Impact | Confidence |

Quick fixes that need no test (broken links, typos, tracking bugs)
Data needed to be more certain
```

## Rules

- Tie every finding to something observed on the page or in the data.
- Do not recommend invented urgency, fake scarcity, fake reviews, or misleading claims.
- Do not copy another site's page. Describe patterns.
- Treat best-practice lists as hypotheses, not facts. Many "rules" fail on specific audiences.
- Use `experiment-brief` before launching any test.
- Recommend only. Do not edit the live page.

## Five lenses

| Lens | Question | Typical evidence |
|---|---|---|
| Relevance | Does the page continue the promise of the ad or link? | Ad text vs. headline and image |
| Clarity | Can a stranger say what it is, who it is for, and what to do in a few seconds? | First screen on mobile |
| Trust | Is there real, checkable evidence and a clear business identity? | Reviews with sources, policies, contact details |
| Friction | What slows or blocks the action? | Form fields, load time, steps, errors |
| Honesty | Is any urgency, scarcity, or claim real? | Timers, stock claims, savings claims |

## Segment before concluding

Compare conversion by device, traffic source, new vs. returning, and landing page version. A blended rate often hides a mobile or one-source problem.

## Instrumentation checklist

Key events fire once per action, form errors are tracked, field-level drop-off is visible, and consent banners do not block the conversion tag.

## Prioritize the test backlog

Score each hypothesis 1 to 10 on Impact, Confidence, and Ease. Average. Show the scores. Launch the highest, one at a time, using `experiment-brief`.

## Mobile checks

Tap targets large enough to hit, text readable without zoom, sticky elements not covering content, form uses the right input types, and the first screen contains the offer and action.

## Before you answer

- Is every finding tied to something observed on the page or in the data?
- Did you separate quick fixes (bugs, broken links) from tests?
- Did you avoid recommending fake urgency or invented proof?

## Use something else when

The problem is traffic quality, not the page: `paid-media-audit`. The problem is search visibility: `seo-audit`.
