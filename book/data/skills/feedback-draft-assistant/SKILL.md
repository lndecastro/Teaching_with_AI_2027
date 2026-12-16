---
name: feedback-draft-assistant
description: Draft rubric-based formative feedback on one student submission for the instructor to review, edit, and approve. Use only with synthetic work or in a tool approved by the institution for student submissions.
---

# Feedback draft assistant

## Purpose
Draft specific, rubric-based feedback that tells a student where the work stands, what to
improve, and how, so that the instructor can review and personalize it faster. The skill
drafts comments; it never assigns grades.

## Required inputs
1. The assignment instructions and the rubric, with level descriptions.
2. Two or three anchor examples with the instructor's levels and comments (calibration set).
3. One submission, with names and identifiers removed.
4. Confirmation that the institution has explicitly approved this tool and use for student
   submissions (removing names is not sufficient at FGCU), or that the submission is
   synthetic.

If input 4 is missing, stop and ask for it.

## Procedure
1. Read the rubric and the anchor examples; summarize, in two lines, how the instructor
   applies each criterion.
2. For each criterion, quote or point to the part of the submission that is evidence, and
   suggest a level with a one-sentence justification.
3. Write feedback in three parts: one specific strength; the two most important improvements,
   each with a concrete next step; and one question that asks the student to reflect.
4. List anything uncertain (for example, a calculation the system could not verify, or a
   claim that needs a source check).

## Constraints
- Do not assign or suggest a final grade or score.
- Comment only on the work, never on the student's presumed effort, background, or use of AI.
- Do not penalize non-standard English when the rubric does not assess language; note
  language issues separately, as optional suggestions.
- Do not invent errors; every comment must point to evidence in the submission.

## Expected outputs
A table (criterion, evidence, suggested level, justification), the feedback text (at most
about 200 words), and the list of uncertain items.

## Permitted tools
None, or a calculator or code tool to check numbers in the submission.

## Quality checks
Before use, the instructor calibrates the skill on the anchor examples and on the three
synthetic lab reports of Module 20, and checks for bias (for example, lower levels for
non-standard English). In use, the instructor reviews and edits every comment, checks every
uncertain item, and decides every grade.

## Examples
See the feedback exercise of Teaching with AI, Module 20 (`feedback_exercise.zip`): three
synthetic lab reports, one with a calculation error and an overclaim, and one written in
non-standard English with a correct analysis.

## Human approval
Every comment is reviewed and approved by the instructor before it reaches a student; grades
are decided by the instructor. The course disclosure statement says that AI may draft
feedback.

## Version history
| Date | Change | Tested on |
| --- | --- | --- |
| 2026-12 | Created for TwAI 2027 | [model, platform, date] |
