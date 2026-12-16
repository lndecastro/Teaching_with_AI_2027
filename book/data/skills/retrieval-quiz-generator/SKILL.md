---
name: retrieval-quiz-generator
description: Draft a short, low-stakes retrieval quiz with an answer key from approved course materials, aligned with stated learning outcomes. Use when the instructor asks for practice questions for a unit or session.
---

# Retrieval quiz generator

## Purpose
Support retrieval practice: short, frequent, low-stakes questions that ask students to recall
and apply what they learned. The quiz is for practice, not for graded assessment.

## Required inputs
1. The unit or session materials (text) that students have access to.
2. The learning outcomes to cover.
3. The number of questions (default 6) and the question types allowed (multiple choice,
   short answer, worked problem).

## Procedure
1. For each outcome, identify the ideas in the materials that a student should be able to
   recall or apply.
2. Write the questions, with at least half requiring application or explanation, not only
   recall.
3. For multiple-choice questions, write plausible distractors based on common misconceptions
   that the materials discuss; do not invent misconceptions.
4. Write the answer key with a one-sentence explanation and the location in the materials
   (section or slide) that supports each answer.
5. Produce a coverage table: outcome, questions, and the cognitive level of each question.

## Constraints
- Every question and answer must be supported by the materials; add no outside facts.
- No trick questions, and no questions that depend on wording rather than understanding.
- Plain language; avoid idioms and culturally specific references that are not part of the
  course.

## Expected outputs
The quiz (student version), the answer key with explanations and sources, and the coverage
table.

## Permitted tools
None. Text only.

## Quality checks
The system checks that each answer is supported by a cited location and that every outcome is
covered. The instructor answers the quiz without the key, checks each item, and removes or
rewrites any ambiguous item.

## Examples
Using `../class-summary-generator/examples/input_session07.md` as materials, a valid question
is: "A grassland's producers store 20,000 kJ. Using the 10% rule of thumb, about how much energy
becomes biomass at the secondary-consumer level? Show your steps." (Answer: 200 kJ;
20,000 x 0.1 x 0.1. Source: notes, rule of thumb.)

## Human approval
The instructor approves every item before the quiz is published.

## Version history
| Date | Change | Tested on |
| --- | --- | --- |
| 2026-12 | Created for TwAI 2027 | [model, platform, date] |
