(practice-prompting)=
# TwAI Practice: An Educational Prompt Library

*Last reviewed: December 2026 · Applies {ref}`module-prompting`*

The 2025 edition of this program offered hundreds of prompt templates, one for nearly every teaching task. Experience showed two problems with that approach. First, templates age: a prompt tuned to one model's behavior may work poorly with the next. Second, a template copied without understanding produces generic material, because it carries none of the course's own goals, students, or constraints. This page therefore replaces the catalogue with a small **educational prompt library**: a set of briefs, written by you for your own course, that follow the brief structure of {ref}`module-prompting` and are tested before they are reused.

## Learning objectives

By the end of this page, you will be able to:

- Write teaching briefs that state goal, audience, context, constraints, format, examples, success criteria, and verification.
- Distinguish briefs that are safe to reuse from those that must be rewritten for each use.
- Organize, test, and version a small prompt library for a course.

## From template to brief

Compare a typical template with a brief for the same task.

**Template:**
```
Create 10 multiple-choice questions about [topic].
```

**Brief:**
```
Goal: a formative quiz that tells me which of last week's ideas students have not yet understood.
Audience: second-year nursing students who completed the reading on renal clearance.
Context: the attached reading (pages 12–18) and the three learning outcomes below.
Constraints: one question per learning outcome at the "apply" level, plus two on the misconceptions listed below; plausible distractors based on those misconceptions; no content beyond the reading.
Format: a table with question, options, correct answer, the outcome it measures, and the misconception each distractor targets.
Success criteria: every correct answer can be justified with a quotation from the reading.
Verification: for each question, quote the sentence of the reading that supports the correct answer.
```

The brief takes longer to write, but most of it is reusable. The goal, audience, constraints, format, and verification stay the same from week to week; only the reading and the outcomes change. A brief is thus a template that carries your pedagogy with it.

## What belongs in a course prompt library

A useful library is small. Five to ten briefs cover most of the recurring tasks of a course:

| Teaching task | Brief | Phase of the workflow |
| --- | --- | --- |
| Aligning outcomes, activities, and assessments | Alignment audit | {ref}`module-planning` |
| Turning a reading into a class plan | Lesson plan | {ref}`module-class-design` |
| Producing alternative explanations | Explanation at three levels | {ref}`module-delivery` |
| Writing formative questions | Formative quiz | {ref}`module-assignments` |
| Drafting rubric-based feedback | Feedback draft | {ref}`module-assessment` |
| Summarizing anonymous course feedback | Feedback synthesis | {ref}`module-reflection` |

Each entry in the library records the brief, the model and date of the last test, the result of that test, and any known failure. In {ref}`module-educational-agents`, the most stable of these briefs become **skills**: reusable procedures that an agent can load when the task comes up.

## Reuse rules

- **Reuse the structure, not the content.** Change the context, input, and success criteria for every use.
- **Test after every model change.** A brief that worked with one model or version may not work with the next. Run the test cases again.
- **Never put instructor-only material in a brief you share with students.** A student-facing brief (for example, a study prompt for the Course AI Tutor) is a separate entry.
- **Record what you checked.** The verification element of the brief tells you what to check, but only your log shows that you did.

## 🛠 Activity: three briefs for your library

*Required · about 45 minutes*

1. Choose three recurring tasks from the table above.
2. Write a full brief for each, following the structure of {ref}`module-prompting`.
3. Run each brief twice, in new conversations, with the same input. Score both outputs against your success criteria and check at least one fact in each.
4. Revise each brief once, based on what failed, and record the result in a library entry (brief, model, date, result, known failure).

**Standardized track:** use the syllabus and rubric of the fictional course ENV 1101 from [AI Literacy 2027, Case 1](https://lndecastro.github.io/AI_Literacy_2027/case_studies.html) as input. **Course track:** use public materials from your own course.

*Accessible path: any free chat assistant is sufficient.*

## Portfolio deliverable

The three tested briefs are the first entries of your **course prompt library**, which grows in Part 3 and is submitted with the {ref}`capstone portfolio <course-portfolio>`.
