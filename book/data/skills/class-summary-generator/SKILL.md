---
name: class-summary-generator
description: Produce a one-page student summary of a class session from the instructor's slides and notes, aligned with the session's learning outcomes. Use after each class session, when the instructor provides the session materials and outcomes.
---

# Class summary generator

## Purpose
Help students review a class session. The summary supports retrieval practice and points back
to the readings; it does not replace attending class or doing the readings.

## Required inputs
1. The session slides or notes (text).
2. The session's learning outcomes.
3. The course glossary (terms and definitions).
4. The list of readings for the session.

If any input is missing, ask for it before writing.

## Procedure
1. Identify the key ideas of the session (at most five) and map each one to a learning outcome.
2. Write a summary of at most 400 words for students, in plain language, using the glossary's
   terms exactly as defined.
3. Add three retrieval questions, without answers, that require recalling or applying the key
   ideas.
4. List the session's readings, as given in the inputs.
5. Compare every factual statement in the notes and the summary with the glossary and the
   readings list. Under "For the instructor", list (a) any statement in the summary that is not
   supported by the inputs, (b) any statement in the notes that conflicts with the glossary
   or with another statement in the notes,
   and (c) any key idea that maps to no outcome.

## Constraints
- Use only the inputs. Add no new facts, examples, numbers, or references.
- Do not correct a conflicting statement silently: report it under "For the instructor" and
  leave it out of the student summary.
- Do not answer or hint at graded work.

## Expected outputs
A Markdown page with five headings: Summary; Key terms; Check your understanding; Readings;
For the instructor (removed before posting).

## Permitted tools
None. Text only.

## Quality checks
Before returning the result, the system checks that every key idea maps to an outcome, every
term matches the glossary, and the summary is at most 400 words.
After receiving it, the instructor checks the "For the instructor" list, resolves each item,
and reads the summary as a student would.

## Examples
See `examples/input_session07.md` and `examples/output_session07.md` (fictional ENV 1101).
Test inputs: `examples/test_session07_error.md` (the notes contain an error that conflicts
with the rest of the notes) and a session with a topic outside the outcomes (write your own).

## Human approval
The instructor approves the summary before it is posted. The "For the instructor" section is
removed before posting.

## Version history
| Date | Change | Tested on |
| --- | --- | --- |
| 2026-12 | Created for TwAI 2027 from the 2025 class summary prompt | [model, platform, date] |
