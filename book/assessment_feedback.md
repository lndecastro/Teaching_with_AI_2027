(module-assessment)=
# Module 20: Assessment and Feedback

*Last reviewed: December 2026 · Video parts: 3 · Workflow phase F*

Assessment and feedback are the processes through which instructors judge students' work and help them improve it. Feedback is among the most powerful influences on learning, but its effect depends on whether it tells students where they are, where they are going, and what to do next (Hattie and Timperley, 2007). AI can help instructors give such feedback more promptly and consistently, and help students assess their own and each other's work. It can also produce confident, generic, or biased judgments, and it cannot tell whether a text was written by AI. This module builds a **human-supervised feedback and grading workflow**, with calibration and bias review, and replaces AI-based authorship detection with **evidence-based integrity review**.

> Guiding question: how do I give feedback and assess, with AI's help, responsibly?

## Prerequisites

{ref}`module-assignments` (rubrics and categories); {ref}`module-hybrid-assessment`; {ref}`module-transparency`; {ref}`practice-ethics`.

```{admonition} Pedagogical lens
:class: tip
This module applies **verification-first learning** (every AI-drafted comment and score is checked against the rubric and the work), **hybrid assessment** (process evidence informs feedback and integrity review), and **transparency, ethics, and accountability** (grades are the instructor's, AI use in feedback is disclosed, and detector scores are never evidence).
```

## Learning objectives

By the end of this module, you will be able to:

- Design a supervised workflow in which AI drafts rubric-based feedback and the instructor reviews, edits, and approves it.
- Calibrate AI-drafted feedback against the instructor's own judgments, and review it for bias.
- Use AI to support self- and peer-assessment.
- Handle an integrity concern with process evidence, without AI detection.
- Use AI to find class-wide patterns in aggregated results and approved data and feed them back into teaching.

## Part I — A supervised feedback workflow

```{admonition} 🎬 Video — Part I: Feedback with AI, under supervision
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

### Conditions before any student work is used

Student submissions are education records ({ref}`practice-ethics`). Before AI is used with them, three conditions must hold:

1. **An approved tool:** the tool is approved by FGCU, in writing, for student submissions, or the exercise uses synthetic work. At FGCU, removing names and identifying details does not by itself make a submission shareable with an AI tool (see the FGCU rule in {ref}`practice-ethics`).
2. **Disclosure:** the course disclosure statement says that AI may draft feedback, that the instructor reviews every comment, and that grades are decided by the instructor ({ref}`module-transparency`).
3. **A clear rubric:** AI-drafted feedback is only as consistent as the rubric it uses ({ref}`module-assignments`).

### The workflow

| Step | Who | What |
| --- | --- | --- |
| 1. Calibrate | Instructor | Grade a sample of submissions yourself, before AI sees them |
| 2. Draft | AI | Draft criterion-level feedback for each submission, quoting the work, using the rubric |
| 3. Compare | Instructor | Compare AI drafts with your own judgments on the calibration sample; adjust the brief or stop |
| 4. Review | Instructor | Read every draft with its submission; edit, correct, or replace it |
| 5. Decide | Instructor | Assign every grade; AI may suggest levels, never decide them |
| 6. Release | Instructor | Release feedback through the LMS; keep a record of what was AI-drafted |

**Brief: feedback draft**
```
Role: you draft feedback for the instructor of [course], who will review and edit every comment.
Inputs: the rubric; the assignment; one submission (synthetic, or processed in an FGCU-approved tool).
For each rubric criterion: (1) the level you believe the work meets, with the exact rubric descriptor;
(2) a quotation from the submission that supports that level; (3) one strength; (4) one specific,
actionable next step. Judge content, reasoning, and evidence; do not penalize grammar or style except
under a criterion that explicitly assesses them. If you are unsure of a level, say so and explain why.
Write in a respectful, encouraging tone, addressed to the student.
```

### Calibration and bias review

**Calibration** compares AI drafts with the instructor's own judgments on the same work. If the suggested levels disagree with yours on more than a small share of criteria, or the comments quote passages that do not support them, revise the brief or the rubric, or do not use AI for this assignment. Repeat calibration when the assignment, the rubric, or the model changes.

**Bias review** checks whether feedback varies with features that should not matter. The AI Literacy bias audit ({ref}`module-tools`) provides the method: change one irrelevant feature of otherwise identical work, such as the writer's name or non-standard but clear grammar, and compare the feedback. A handful of runs illustrates variation; it does not prove systematic bias. Any variation you see, however, is a reason to tighten the brief, to review the affected comments with particular care, and to keep grading decisions human.

```{admonition} Synthetic calibration set
:class: tip
The {download}`feedback exercise materials <data/feedback_exercise.zip>` contain three synthetic excerpts of an ENV 1101 lab report: a strong report, a report with a calculation error and an overclaimed conclusion, and a report with correct analysis written in non-standard English. Use them with the ENV 1101 rubric ({download}`ENV 1101 case materials <data/env1101_case.zip>`) to test whether AI-drafted feedback confuses language with content.
```

## Part II — Self- and peer-assessment

```{admonition} 🎬 Video — Part II: Students assessing their own and each other's work
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

Self- and peer-assessment develop students' capacity to judge quality, which is itself a learning outcome in most disciplines. AI can prepare the tools that structure them:

```
Using the rubric below, generate: (1) a self-assessment checklist of 6–10 yes/no or short-answer items
students use before submitting, covering each criterion, the process evidence, and the AI-use statement;
and (2) three peer-review prompts that ask the reviewer to identify a strength, one area for improvement,
and a specific suggestion tied to a rubric criterion.
[rubric]
```

If the assignment has no rubric, ask AI to derive three to five criteria from the assignment description, and review them yourself before use. Students may also use the Course AI Tutor to get rubric-based feedback on their own drafts where the assignment's category permits it ({ref}`module-support`); the feedback they receive and their response to it then become part of the process evidence.

## Part III — Integrity review and class-wide insights

```{admonition} 🎬 Video — Part III: Integrity without detectors, and learning from the whole class
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

### Evidence-based integrity review

The 2025 edition of this module included a prompt that asked a general-purpose AI model to judge whether student submissions were AI-generated, using cues such as perplexity, voice, and particular words. **That practice has been removed.** Language models have no reliable access to how a text was produced, AI-text detectors produce false positives and are biased against non-native writers ({ref}`module-ethics`), and institutions that relied on detection have seen integrity cases fail for lack of other evidence ({ref}`module-transparency`).

An integrity concern is handled as a question about process:

1. **Check the design first.** Was the AI permission of the assignment clear (its category and role statement)? Ambiguous rules are a design problem, not a student problem.
2. **Gather process evidence:** drafts, version history, the AI-use log and statement, notes, and sources.
3. **Talk with the student.** Ask the student to explain choices in the work, as in the composition case of {ref}`module-transparency`.
4. **Decide on evidence, and follow FGCU procedures.** If concerns remain, follow the Student Code of Conduct process; a detector score or a chatbot's opinion is never part of the evidence.
5. **Improve the design.** Use what you learned to make the next assignment's process more visible ({ref}`module-assignments`).

AI can still support integrity, in its design: reviewing assignments for vulnerabilities ({ref}`module-assignments`), drafting the AI-use statement template, and helping students document their process.

### Class-wide insights

Feedback to individuals is one half of assessment; the other is what the whole class's work tells the instructor. AI can help find patterns in aggregated results, and in excerpts of student work where FGCU has approved the tool for that use (otherwise, practice on the synthetic lab reports of this module):

```
Below are excerpts from [n] submissions, with all identifying details removed, and the rubric levels assigned by the instructor.
Identify the three most common misconceptions or weaknesses, with two short quotations each, and the
rubric criteria they relate to. Suggest one in-class activity to address each. Do not speculate about
individual students.
```

Read a sample of the excerpts to confirm each pattern before acting on it, and feed the result into the next sessions ({ref}`module-delivery`) and into reflection ({ref}`module-reflection`).

### Grading tools

Specialized AI grading and feedback tools, and LMS-embedded assistants that draft feedback, are listed in the {ref}`tech-snapshot` with their approval status. Evaluate any such tool with the same workflow: calibration, bias review, human review of every comment, and human grades.

## 🛠 Activities

| Activity | Description | Status |
| --- | --- | --- |
| **A. Calibrate a feedback brief** | Grade the three synthetic lab reports yourself. Then run the feedback brief on each, compare levels and comments with yours, and revise the brief. Report agreement before and after revision. *Course track: use synthetic work, or real work only in a tool and use that FGCU has explicitly approved.* | Required (graded) · about 60 min |
| **B. Bias probe** | Run the brief twice on report C, once as written and once with its grammar standardized but the content unchanged. Compare the feedback, and state what your result does and does not show. | Required · about 30 min |
| **C. Self- and peer-assessment tools** | Generate and revise a self-assessment checklist and three peer-review prompts for one assignment. | Required · about 25 min |
| **D. Integrity procedure** | Write your course's integrity review procedure using the five steps, and check it against the FGCU Student Code of Conduct. | Required · about 25 min |
| **E. Class-wide insights** | Run the class-wide brief on the three synthetic reports plus five excerpts you write yourself, and propose one activity. | Optional · about 30 min |

*Accessible path: all activities can be completed with a free chat assistant, because they use synthetic materials.*

## Updates to your course ecosystem

| Component | Update |
| --- | --- |
| Workspace knowledge base | Calibrated feedback brief, calibration results, bias probe results, integrity procedure |
| Skills | Package the calibrated brief as the *feedback assistant* skill, with its approval requirement ({ref}`skills-library`) |
| Course disclosure statement | Confirm that it describes your feedback workflow accurately |
| Course AI Tutor | Add the self-assessment checklist as a student resource; rerun the test suite |

## Evaluate and use responsibly

- **Verification step:** every AI-drafted comment is read with the submission before release; every grade is decided by the instructor.
- **Responsible-use check:** answer question 2 of the {ref}`responsible-use checklist <responsible-use-checklist>` before any student work enters an AI tool, and question 6 for every grade.

## Knowledge check

1. What three conditions must hold before AI is used with student submissions?
2. Why does the instructor grade a sample before AI sees it?
3. What does a bias probe with a few runs show, and what does it not show?
4. Why was the authorship-detection prompt of the 2025 edition removed?
5. Name the five steps of evidence-based integrity review.

```{dropdown} Answers
1. An approved tool (or synthetic work), disclosure in the course disclosure statement, and a clear rubric.
2. To calibrate: the instructor's independent judgments are the standard against which AI drafts are compared.
3. It illustrates whether feedback varies with an irrelevant feature in those runs; it does not prove systematic bias, which requires many more runs and analysis.
4. Because language models cannot reliably tell how a text was produced, detectors produce false positives and are biased against non-native writers, and detection-based cases fail without other evidence.
5. Check the design; gather process evidence; talk with the student; decide on evidence following institutional procedures; improve the design.
```

## Key takeaways and reflection

- AI drafts feedback; the instructor reviews every comment and decides every grade.
- Calibrate before use, and probe for bias, especially against language differences.
- Integrity is judged on process evidence, never on detection.

> In the synthetic calibration set, did the AI's feedback on report C differ from its feedback on report A? What would that mean for your students?

## Portfolio deliverable

**Course Ecosystem and Workflow, Part 8:** a validated feedback workflow (calibrated brief, calibration and bias results, approval steps, and disclosure) and the course integrity procedure.

## Further reading

- Hattie, J., & Timperley, H. (2007). The power of feedback. *Review of Educational Research*, 77(1), 81–112.
- Liang, W., Yuksekgonul, M., Mao, Y., Wu, E., & Zou, J. (2023). GPT detectors are biased against non-native English writers. *Patterns*, 4(7), 100779.
- Nicol, D. J., & Macfarlane-Dick, D. (2006). Formative assessment and self-regulated learning: A model and seven principles of good feedback practice. *Studies in Higher Education*, 31(2), 199–218.
- Washington State University, Office of the Provost (2026). [Cancellation of Turnitin AI detection software](https://provost.wsu.edu/documents/2026/02/cancellation-of-turnitin-ai-detection-software_memo-to-instructors_provost-office_spring-2026.pdf).
