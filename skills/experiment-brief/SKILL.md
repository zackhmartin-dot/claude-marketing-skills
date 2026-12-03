---
name: experiment-brief
description: Write a one-page marketing experiment brief with hypothesis, primary metric, sample and duration check, decision rule, and kill date before launch. Use when the user wants to test an ad, page, offer, audience, or channel and needs a plan that can prove or disprove it.
---

# Experiment Brief

## Purpose

Make every test answer a question. Write down the decision rule before launching so results cannot be argued after the fact.

## Inputs

1. The idea and why it might work
2. The decision it informs (scale, stop, or change)
3. The metric that matters and its current baseline
4. Traffic or spend available and the time window
5. Constraints (budget cap, seasonality, other changes in flight)

If the baseline is missing, ask for it. If traffic or the time window is unknown, run the size check at three assumed traffic levels and label each as an assumption.

## Method

1. **Hypothesis.** "If we change X for audience Y, then metric Z will move in direction D, because R."
2. **One change.** Test one variable. If several change, say what cannot be separated.
3. **Primary metric and guardrails.** One primary metric. Guardrail metrics that must not get worse (for example refund rate, lead quality).
4. **Size check.** Estimate whether the available traffic can detect the effect you care about. For conversion rates, use a two-proportion sample size calculation or an online calculator. If the test cannot reach a useful sample in the time available, say so and propose a bolder change, a longer run, or a different metric.
5. **Design.** Control and variant, split method, randomization, start date, end date, and what stays fixed. For ad platform tests, note whether the platform's own split-test tool is used.
6. **Decision rule.** Written in advance. Example: "Ship if the variant beats control on the primary metric with the pre-set confidence, and guardrails hold. Stop at the kill date either way."
7. **Kill date and interim rule.** When the test ends, and what would stop it early (for example harmful guardrail result).
8. **Log.** Where results will be recorded and who decides.

## Output format

```
Test name and owner
Hypothesis
Decision this informs
Control vs. variant
Primary metric (baseline, minimum effect worth detecting)
Guardrail metrics
Size check (inputs, result, verdict: feasible or not)
Schedule (start, end, kill date)
Decision rule
Risks and confounds
Result log (blank, to fill after)
```

## Rules

- No test without a kill date and a decision rule.
- Do not stop a test early because it looks good. Peeking inflates false positives. Follow the pre-set rule.
- Do not claim significance without data. Do not invent baselines. Ask for them.
- Say plainly when a result is inconclusive. Inconclusive is a valid outcome.
- Avoid running overlapping tests on the same audience unless the design handles it.

## Sample size rule of thumb

For comparing two conversion rates at roughly 80% power and 5% two-sided significance, the visitors needed per group is approximately:

```
n per group = 16 x p x (1 - p) / d^2
p = baseline conversion rate, d = absolute difference you want to detect
```

Worked example (fictional): baseline 3%, detect a 20% relative lift, so d = 0.006. n = 16 x 0.03 x 0.97 / 0.000036 = about 12,900 per group. If traffic gives 1,500 visitors a week per group, the test needs about 9 weeks, so choose a bolder change, a higher-traffic page, or a more frequent metric.
This is a planning estimate. Use a proper calculator for the final design.

## Design traps

- **Sample ratio mismatch.** If the split is meant to be 50/50 and the counts are visibly off, the assignment is broken. Fix it before reading results.
- **Peeking.** Looking daily and stopping on a good day inflates false wins. Fix duration in advance.
- **Many comparisons.** Testing five variants or ten metrics will produce a "winner" by chance. Name one primary metric.
- **Novelty effect.** Early lifts from something new often fade. Run through at least one full business cycle (usually one or two weeks).
- **Overlapping tests.** Do not run tests that touch the same users and metric unless the design handles it.

## Ad platform tests

Use the platform's own split-testing or lift tools where available, so audiences do not overlap. Confirm the current tool names and requirements in the platform's help center. Hold budget and schedule equal between arms.

## Result record

```
Result: win / loss / inconclusive
Observed difference and range:
Guardrails held? yes / no
Decision taken:
What we learned:
Next test:
```

## Before you answer

- Is there exactly one primary metric and one change?
- Did the size check say the test is feasible in the time available?
- Are the decision rule and kill date written before launch?

## Use something else when

The question is why a page underperforms before choosing a test: `landing-page-cro-audit`. The question is about channel-level contribution without an experiment: `mmm-analyst`.
