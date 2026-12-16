(module-transparency)=
# Module 12: Transparency, Ethics, and Accountability

*Last reviewed: December 2026 · Video parts: 2*

Transparency, ethics, and accountability is the principle that the use of AI in a course should be visible, fair, and governed: students and instructors disclose how they use AI, the course protects students' rights and data, and a named person remains responsible for every decision that affects a student. It is the last of the seven principles because it governs the others. Role statements, progressions, friction, briefs, verification, and hybrid assessment all depend on honest disclosure and on decisions that someone can explain and defend. This module presents the principle, extends it to auditability and human approval in agentic systems, and shows how to write a course disclosure statement.

> Guiding question: how are AI use, disclosure, and accountability made visible in my course?

## Prerequisites

{ref}`module-ethics`; {ref}`practice-ethics`; {ref}`module-hybrid-assessment`.

## Learning objectives

By the end of this module, you will be able to:

- Explain why transparency about AI use must be mutual between instructors and students.
- Write a course disclosure statement and a student AI-use statement.
- Explain why an AI-writing detector score cannot be evidence of misconduct, and handle an integrity concern with process evidence.
- Specify, for AI-supported course processes, what must be auditable and what requires human approval.

## Part I — Definition and rationale

```{admonition} 🎬 Video — Part I: Making AI use visible
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

### Three components

The principle has three components, each answering a different question:

1. **Transparency: who used AI, for what, and how?** Students state how they used AI in their work; instructors state how they use AI in the course, including in feedback and grading.
2. **Ethics: is the use fair, safe, and respectful of students?** AI use respects students' privacy ({ref}`practice-ethics`), does not disadvantage students who cannot or choose not to use a tool, is accessible, and avoids known biases.
3. **Accountability: who answers for the outcome?** A person, not a system, is responsible for every grade, every decision about a student, and everything published to students. The {ref}`responsible-use checklist <responsible-use-checklist>` ends with this question for a reason.

### Why transparency must be mutual

A course that requires students to disclose AI use, while the instructor uses AI to write materials, generate feedback, or draft grades without saying so, teaches a double standard. Mutual transparency has three benefits. It models the practice the course asks of students. It lets students judge the materials and feedback they receive, for example by knowing that a comment was drafted by AI and reviewed by the instructor. And it builds the trust that integrity processes depend on. International guidance on AI in education, such as UNESCO (2023) and the U.S. Department of Education (2023), places human agency and transparency at the center for the same reasons.

### Detectors are not evidence

{ref}`module-ethics` explains that AI-text detectors produce false positives and that studies have found them more likely to flag writing by non-native English speakers (Liang et al., 2023). Institutional experience points the same way. In February 2026, Washington State University cancelled its AI-detection software and stated that no AI detector may be the sole basis for a misconduct case. Its memo reported that, between 2023 and 2025, 33% of the university's hearing cases on inappropriate AI use ended in a finding of "not responsible", because the detection result was submitted without other supporting evidence (Washington State University, 2026). Asking a general-purpose chatbot to judge whether a text was AI-generated is no better, because the model has no reliable access to how the text was produced.

An integrity concern is therefore a question about **process**, and it is answered with process evidence: drafts, version history, notes, the student's AI-use log, and a conversation in which the student explains the work.

## Part II — Auditability and human approval

```{admonition} 🎬 Video — Part II: Accountability when AI acts
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

### Extending the principle to agentic AI

When AI only drafts text, accountability is simple: the person who uses the draft is responsible for it. When agents act in course platforms, for example creating pages, sending announcements, or entering feedback, two further requirements follow.

**Auditability.** It must be possible to reconstruct what an AI system did in the course: which actions it took, on which materials, and who approved them. Instructors should prefer tools that keep action logs, keep their own record of delegated tasks, and be able to show students, if asked, how AI contributed to a decision that affects them.

**Human approval.** Grades, consequential decisions about students, and anything published to students require the instructor's approval. Following {ref}`module-agents`, this approval should be enforced by the application (an approval step before an action runs) or by permissions (the agent cannot perform the action), not only by an instruction. An agent instructed "do not post grades" that has permission to post grades is not a controlled system.

### Disclosure statements

A **course disclosure statement** tells students how the instructor uses AI. It belongs in the syllabus and is updated when practice changes:

```
How AI is used in this course
- Course materials: some slides, examples, and practice questions were drafted with AI tools and
  reviewed, corrected, and approved by the instructor.
- Feedback: on [assignments], I may use [approved tool] to draft feedback from the rubric. I review
  and edit every comment before it is released. Your work is shared only with tools approved by FGCU
  for student data. [Non-AI alternative, if requested.]
- Grades: all grades are decided by the instructor. AI does not assign grades.
- Course AI Tutor: the tutor answers from the course materials listed in [location]. It can be wrong;
  check important answers against the syllabus and ask me when in doubt.
- Integrity: AI-detection scores are not used as evidence in this course. Concerns are discussed with
  the student and reviewed using drafts, version history, and your AI-use log.
```

A **student AI-use statement** accompanies each submission in which AI was permitted:

```
AI-use statement
Tool(s): [name and version, if known]
What I used AI for: [e.g., brainstorming topics; feedback on my second draft]
What I did with the output: [kept, changed, rejected, and why]
What I checked: [facts, sources, calculations verified, and how]
```

### Examples across disciplines

**STEM: data science.** The course requires an AI-use statement with every notebook and keeps the AI-use log in the repository's history. The instructor's disclosure explains that autograder feedback on code style is AI-drafted, while correctness tests are deterministic.

**Humanities: philosophy.** The instructor uses AI to draft discussion questions and says so in the syllabus. Students may use AI to find objections to their arguments ({ref}`module-productive-friction`) and must name the objections that came from AI.

**Professional program: business.** In a consulting project with a real community partner, the course adds a third party to transparency: the partner is told how AI was used in the deliverable, and no partner data enters tools not approved for it.

## Part III — Worked case: a flagged essay in first-year composition

*This case is fictional. The course, people, and materials are synthetic and were created for teaching.*

**Situation.** Prof. D. Ramos teaches *ENC 1101 Composition I* at Mangrove University (fictional). A student whose first language is not English submits an argumentative essay. A colleague runs it through a free online AI detector, which reports that it is "87% likely AI-generated", and suggests that Prof. Ramos open an integrity case. The course syllabus allows AI for brainstorming and for feedback on drafts, with an AI-use statement, but not for generating the text of the essay.

**What the score can and cannot show.** The detector's score is a probability produced by a model of what AI text looks like. It is not evidence of how this essay was written, and its known bias against non-native writers makes it least reliable in exactly this case. Prof. Ramos therefore sets the score aside and looks for process evidence.

**Resolution.** The course requires essays to be written in a document platform that keeps version history, and to be submitted with an AI-use statement. Prof. Ramos reviews three kinds of evidence and meets the student:

1. **Version history:** the essay developed over five sessions across nine days, with the thesis rewritten twice and paragraphs moved and revised in the student's own sequence.
2. **AI-use log and statement:** the student used AI to get feedback on the second draft and pasted that feedback into the log; the changes in the third draft respond to specific comments, in the student's own words.
3. **Conversation:** in a 10-minute meeting, the student explains the choice of counterargument and the reason for rewriting the thesis, and paraphrases a cited source accurately.

The evidence is consistent with the course policy, and no case is opened. Prof. Ramos records the review and its outcome.

**What the course changed.** The case led the course to adopt three practices: the course disclosure statement in Part II, including the sentence that detector scores are not used as evidence; a short explanation of version history and AI-use logs in the first week, so that students know how to document their process; and a standard procedure for integrity concerns based on process evidence and a conversation.

## Part IV — Anti-pattern: a detector score treated as evidence

The most harmful violation of this principle is treating an AI-detection score, or a chatbot's opinion, as evidence of misconduct. It shifts the burden of proof to the student, it falls hardest on students whose writing differs from the detector's training data, and it damages trust in the course. The fix is to use structural assessment and process evidence ({ref}`module-hybrid-assessment`), and to state in the syllabus how integrity concerns are handled.

## 🛠 Activity: a course disclosure statement

*Required · about 40 minutes*

1. Write a course disclosure statement for your course (course track) or for ENV 1101 (standardized track; {download}`ENV 1101 case materials <data/env1101_case.zip>`), using the template in Part II. Be specific about each use of AI.
2. Adapt the student AI-use statement to one assignment.
3. List every course process in which AI may act or draft something that affects students (materials, feedback, announcements, the Course AI Tutor). For each, state who approves, how approval is enforced, and what record is kept.
4. Write the procedure you will follow if you have an integrity concern about AI use, using process evidence only.

*Accessible path: no AI tool is needed.*

## Applied in Part 3

| Module | How this principle is applied |
| --- | --- |
| {ref}`module-planning` | The syllabus includes the course AI policy and the course disclosure statement |
| {ref}`module-assessment` | Evidence-based integrity review replaces AI detection; grading workflows require human approval |
| {ref}`module-reflection` | The course ecosystem is evaluated for governance, equity, and integrity |

## Evaluate and use responsibly

- **Verification step:** compare your disclosure statement with your actual practice this term. Does it describe every use?
- **Responsible-use check:** answer questions 5 and 6 of the {ref}`responsible-use checklist <responsible-use-checklist>` for your course as a whole: *Should I disclose that I used AI, and to whom?* and *Who is accountable for the final outcome?*

## Knowledge check

1. Name the three components of this principle and the question each answers.
2. Why must transparency be mutual?
3. Why is a detector score not evidence of misconduct?
4. What do auditability and human approval require when agents act in a course platform?
5. In the composition case, which evidence resolved the concern?

```{dropdown} Answers
1. Transparency (who used AI, for what, and how), ethics (is the use fair, safe, and respectful), and accountability (who answers for the outcome).
2. Because it models the practice asked of students, lets students judge what they receive, and builds the trust integrity depends on.
3. Detectors produce false positives, are biased against some writers, such as non-native English speakers, and cannot show how a text was produced.
4. A record of what the AI did and who approved it, and approval of grades, consequential decisions, and publications enforced by the application or by permissions, not only by instructions.
5. Version history, the AI-use log and statement, and a conversation with the student.
```

## Key takeaways and reflection

- Disclosure goes both ways: instructors disclose as students do.
- Integrity is judged by process evidence, never by detector scores.
- When AI acts, keep a record and keep the approval human, enforced by the system.

> If a student asked you tomorrow how AI was used in preparing and grading your course, could you answer fully? What would you need to change to be able to?

## Portfolio deliverable

**Entry 7 of the Pedagogical Integration Plan: a disclosure statement**, with the course disclosure statement, the student AI-use statement, the approval and record for each AI-supported process, and the integrity procedure.

## Further reading

- Liang, W., Yuksekgonul, M., Mao, Y., Wu, E., & Zou, J. (2023). GPT detectors are biased against non-native English writers. *Patterns*, 4(7), 100779.
- UNESCO (2023). *Guidance for Generative AI in Education and Research*. UNESCO.
- U.S. Department of Education, Office of Educational Technology (2023). *Artificial Intelligence and the Future of Teaching and Learning: Insights and Recommendations*.
- Washington State University, Office of the Provost (2026). [Cancellation of Turnitin AI detection software](https://provost.wsu.edu/documents/2026/02/cancellation-of-turnitin-ai-detection-software_memo-to-instructors_provost-office_spring-2026.pdf). Memo to instructors, February 11, 2026.
