# Writing a Good Skill

The checklist used to build the skills in this pack.

## 1. Start with one job

Write the job as a sentence: "Turn X into Y for Z." If you need "and" twice, split it.

## 2. Write the description for the trigger

The description is what decides whether the skill loads. Say what it does and when to use it, using the words a user would actually type.

- Weak: "Helps with reports."
- Better: "Turn pasted weekly metrics into a plain-language report. Use when the user pastes a table of performance numbers and wants a weekly summary."

## 3. Define inputs and what to do when they're missing

List what the skill needs. Say whether to ask or assume when something is absent. Asking should be rare and specific.

## 4. Number the steps

Steps should be something you could hand to a new teammate. If a step says "analyze," replace it with what to look at and what to produce.

## 5. Fix the output format

A template with headings and a table gets the same shape every time, and makes review fast.

## 6. Put guardrails in a Rules section

Write what the skill must never do. The best rules are specific:

- "Never assign an owner who isn't named in the notes."
- "Label every cause Known or Hypothesis."

## 7. Keep a human at the end

Skills that draft should stop at draft. Anything that sends, posts, purchases, or commits money needs a person.

## 8. Keep it short

If a skill is over about 120 lines, check whether it is two skills, or whether some content belongs in a knowledge file.

## 9. Test it, then revise the file that failed

See `testing-skills.md`.

## Pre-publish checklist

- [ ] Description says what it does and when to use it
- [ ] Inputs and missing-input behavior are stated
- [ ] Steps are numbered and concrete
- [ ] Output format is fixed
- [ ] Rules prevent invention of facts
- [ ] No real names, clients, or private data anywhere in the file
- [ ] Tested with at least three prompts, including one tricky one
