# Skill rubric

Eight dimensions, scored 1 to 5 as whole numbers. Anchors are given for 1, 3, and 5. Use 2 and 4 for in-between cases. Score what is written, not what was probably meant.

## 1. Trigger description

Will the skill load when it should, and stay out of the way when it should not?

- **1**: Vague ("helps with reports"), or missing what it does, or missing when to use it.
- **3**: Says what it does and roughly when, but uses the author's words, not the user's. No boundary.
- **5**: What it does, the words a user would actually type, and a limit (what it will not do). Under 1,024 characters, no angle brackets.

## 2. Single job

- **1**: Two or more unrelated jobs, or the job cannot be stated in one sentence.
- **3**: One main job with side tasks that dilute it.
- **5**: One job that fits "turn X into Y for Z". Neighbouring jobs are named in the handoff section, not absorbed.

## 3. Inputs and gaps

- **1**: Inputs never listed. Missing input leads to guessing.
- **3**: Inputs listed, but no rule for what to do when one is missing.
- **5**: Inputs listed with defaults. Says when to ask (rarely, specifically) and when to assume and label the assumption.

## 4. Method

- **1**: Verbs like "analyze" or "optimize" with nothing about what to look at or produce.
- **3**: Numbered steps, but some lack a threshold, a formula, or a stopping rule.
- **5**: Each step says what to look at and what to produce. Scoring anchors or thresholds are explicit. Known failure modes of the task are called out.

## 5. Output format

- **1**: Output left to the model.
- **3**: Sections named, but no template, or the template has gaps a reviewer could not check.
- **5**: A fixed template a reviewer can check line by line, including how to show uncertainty and what was not done.

## 6. Guardrails

- **1**: None, or generic ("be careful").
- **3**: Some specific rules, but nothing about side effects, untrusted input, or honesty about coverage.
- **5**: Specific, testable rules. States what the skill must never do, treats tool and file content as data, labels known versus assumed, and stops at a draft where a human must act.

## 7. Self-check and handoff

- **1**: Neither exists.
- **3**: One exists, or both exist but are generic.
- **5**: A short pre-answer checklist whose items can each be answered yes or no, and a handoff that names real alternatives and when to use them.

## 8. Proof

- **1**: No example, no test, facts and numbers unsourced.
- **3**: A worked example or a stated source for key facts. No recorded run on real input. This is the maximum without a run.
- **4**: One recorded pass on a real input, with the result and date.
- **5**: Three recorded passes on different realistic inputs, and every checkable fact dated or sourced.

## Reading the result

| Mean | Band |
|---|---|
| 4.5 to 5.0 | Strong. Only more testing will move it |
| 4.0 to 4.4 | Good. Fix the weakest dimension |
| 3.0 to 3.9 | Needs work |
| Below 3.0 | Rewrite |

Weakest link: any dimension at 2 or below is "Fix first", whatever the mean.

## Common shortfalls and the usual fix

| Shortfall | Usual fix |
|---|---|
| Description names the topic, not the trigger | Rewrite it as what it does plus "Use when the user..." with real phrases |
| Steps say "analyze" | Replace with what to open, what to compute, what to write down |
| No output template | Add a fenced template with every heading |
| Rules say "be accurate" | Replace with a rule that can fail, such as "label every cause Known or Hypothesis" |
| No handoff | Name one or two real alternatives and the situation for each |
| Skill does three jobs | Split it, and put the other jobs in the handoff section |
| Long preamble | Cut to the first step that changes the output |
