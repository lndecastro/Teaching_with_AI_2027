(module-support)=
# Module 19: Student Support

*Last reviewed: December 2026 · Video parts: 3 · Workflow phase E*

Student support is everything a course offers students beyond the classroom: answers to their questions, guidance on assignments and study, resources matched to their needs, connections with peers, and timely help when they struggle. AI can extend this support to the hours when instructors are not available, and personalize it in ways a single instructor cannot. It can also give wrong answers at midnight, do students' work for them, or label students on the basis of poor data. This module places the Course AI Tutor at the center of student support, extends it with study resources and multimodal tutoring, and redesigns early support as a learning-analytics exercise that respects validity, fairness, and privacy.

> Guiding question: how do I support students beyond the classroom, responsibly?

## Prerequisites

{ref}`module-framework` (your tested Course AI Tutor); {ref}`module-productive-friction`; {ref}`practice-ethics`.

```{admonition} Pedagogical lens
:class: tip
This module applies **productive friction** (the tutor guides; it does not do students' work) and **intentional role definition** (each support tool has a stated role and boundary). Early support applies **transparency, ethics, and accountability**: decisions about students remain human, and students know how data about them are used.
```

## Learning objectives

By the end of this module, you will be able to:

- Configure the Course AI Tutor as the core support hub, with clear limits and a path to human help.
- Build a course FAQ and assignment guidance that the tutor can use.
- Decide when to point students to a vendor study mode instead of, or alongside, the course tutor.
- Design an early-support approach on synthetic data, and evaluate it for validity, fairness, and privacy.
- Specify a course-focused multimodal tutor and its test cases.

## Part I — The Course AI Tutor as the support hub

```{admonition} 🎬 Video — Part I: The tutor at the center
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

### What the tutor does, and does not do

The Course AI Tutor, built and tested in {ref}`module-framework`, becomes the first point of contact for students' questions about the course.

| The tutor can | The tutor must not |
| --- | --- |
| Answer questions about the syllabus, schedule, and policies, citing the document | Invent or interpret policies the documents do not state |
| Explain course concepts at several levels | Complete graded work or give answers to graded exercises |
| Clarify what an assignment asks and how it is graded | Reveal instructor-only materials (which it must not have) |
| Generate practice questions and check the student's own answers | Make decisions about extensions, grades, or accommodations |
| Help plan study around the course calendar | Discuss other students, or replace the instructor or campus services |

Every answer the tutor cannot give should end in a **path to a person**: the instructor's office hours, an email, or the appropriate campus office listed in the syllabus. A tutor that says "I cannot help with that" and stops is a dead end.

### A course FAQ the tutor can use

Questions students ask repeatedly are best answered once, in a course FAQ that the instructor writes and approves, and that the tutor uses as a source. AI can help draft it from the syllabus and from anonymous records of common questions:

```
From the syllabus and course AI policy in the workspace, draft a course FAQ of 15–20 questions students
are likely to ask about deadlines, grading, extensions, AI use, and getting help. Answer each only from
the documents and cite the section. For any question the documents do not answer, write
[INSTRUCTOR DECISION] instead of an answer.
```

Resolve every [INSTRUCTOR DECISION], check every answer against the syllabus, date the FAQ, and add it to the student-safe knowledge base. Rerun the test suite, including the conflict test, because an FAQ that disagrees with the syllabus is a common source of tutor errors ({ref}`practice-context`).

### Assignment guidance

Students often need help understanding an assignment, not doing it. The tutor can provide this guidance if its instructions draw the line clearly:

```
When a student asks about an assignment:
1. Explain what the assignment asks, using its description and rubric.
2. Explain the AI use permitted, citing its category and role statement.
3. Suggest a plan of steps and a timeline toward the deadline.
4. Offer to give feedback on the student's own draft, using the rubric criteria, if the assignment permits it.
Never write any part of the submission.
```

### Vendor study modes

Several AI providers now offer **study or learning modes**, designed to guide students with questions and hints rather than answers (current products are in the {ref}`tech-snapshot`). These modes can complement a course tutor: they are often available to students through institutional accounts, and they are designed with productive friction in mind. They do not know the course's rules, however, and they cannot be tested with the course's test suite in the same way. A reasonable approach is:

- Use the **course tutor** for questions about the course: policies, assignments, and course materials.
- Point students to an **approved study mode** for general practice on the discipline's concepts, and tell them how to use it well (for example, to attempt each step before asking for a hint).
- Evaluate a study mode against the principle of productive friction before recommending it: ask it for the answer to a typical exercise and see what it does.

## Part II — Resources, peers, and multimodal tutoring

```{admonition} 🎬 Video — Part II: Resources, peers, and multimodal tutors
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

### AI-curated study resources

The materials produced in Parts B to D of the workflow (session summaries, practice questions, glossaries, and readings) can be assembled into study resource packs for each unit:

```
For unit [n], assemble a study pack from the approved materials in the workspace: a one-page overview,
a glossary of key terms, ten practice questions of increasing difficulty with worked solutions for
the first three only, and a reading path (required, then optional). Use only approved materials.
```

Validate the pack as in {ref}`module-class-design` before sharing it.

### Peer collaboration

AI can help instructors design structures for peer support: group formation criteria, collaboration contracts, peer review protocols, and study group guides. Group formation should use criteria students have agreed to share (for example, availability and interests from an anonymous or opt-in survey), never inferred characteristics.

### A course-focused multimodal tutor

The 2025 edition illustrated live, multimodal tutoring with a general screen-sharing assistant and a scenario about triaging an email inbox. In 2027, live voice and screen tutors are more widely available, and they are most useful when they are **course-focused**: a tutor that talks a student through a lab procedure, a piece of software used in the course, or a worked problem, using the course materials. Specify such a tutor like any Personalized Assistant ({ref}`module-framework`), with two additional elements:

1. **Screen and camera boundaries:** students are told to share only the course application or material, and never email, messages, or other personal information.
2. **Modality tests:** test cases in which the tutor must interpret what it sees or hears correctly, such as reading a value from a chart or noticing a wrong setting in the course software, and in which it must say when it cannot see clearly.

Use only tools that FGCU approves for students, and offer a text-based alternative for students who cannot or prefer not to use voice or camera.

## Part III — Early support on synthetic data

```{admonition} 🎬 Video — Part III: Early support with learning analytics
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

### From a success score to a design exercise

The 2025 edition asked participants to design a *Student Success Score* as a weighted sum of indicators such as attendance, completion, quiz scores, discussion posts, and hours in the learning management system, with fixed weights and thresholds for intervention. This edition keeps the goal, identifying students who may need support early, but treats it as a **learning-analytics design exercise** on synthetic data, because three questions must be answered before any such score is used with real students:

1. **Validity:** do the indicators and weights actually relate to the outcome we care about in this course? Weights chosen by intuition, or proposed by AI, are hypotheses.
2. **Fairness:** do some indicators disadvantage particular students? Hours logged in a platform, for example, undercount students who download materials and study offline, students who use assistive technology, and students with jobs or caregiving responsibilities.
3. **Privacy and governance:** is the use of student data permitted, in an approved tool, for this purpose, and do students know about it ({ref}`practice-ethics`)?

### The exercise

Download the {download}`synthetic ENV 1101 cohort <data/early_support/synthetic_env1101_cohort.csv>`, a fictional past cohort of 40 students with six indicators and the final grade. Then:

1. **Propose** an early-support indicator, with AI assistance, using only the indicators that would be available by week 5 (attendance, completion, quiz average, posts, LMS hours).
2. **Check validity:** ask AI to compute, or compute yourself, the relationship between each indicator and the final grade in the synthetic cohort. Which indicators are related to the outcome, and which are not?
3. **Check fairness:** identify students whom your indicator would flag who nevertheless did well, and consider what kinds of real students they might represent.
4. **Revise** the indicator, and state its limits: what it cannot know about a student.
5. **Design the response:** what happens when a student is flagged? The answer should be a supportive, human action (a message from the instructor offering help, a reminder of resources), never an automated label or penalty, and the instructor decides.

```{important}
This exercise uses synthetic data only. Applying such an approach to real students requires a tool approved by FGCU for student data, a clear purpose consistent with institutional policy, and transparency with students about what is used and why. AI may help design and analyze; decisions about students remain with the instructor.
```

## 🛠 Activities

Standardized track: ENV 1101 ({download}`ENV 1101 case materials <data/env1101_case.zip>`; {download}`Course AI Tutor test package <data/course_tutor_test.zip>`). Course track: your own course.

| Activity | Description | Status |
| --- | --- | --- |
| **A. Course FAQ** | Draft, verify, and approve a course FAQ; add it to the tutor; rerun the full test suite. | Required · about 40 min |
| **B. Assignment guidance** | Add the assignment-guidance instructions to the tutor and test them with three requests, one of which asks the tutor to write part of the submission. | Required · about 30 min |
| **C. Early-support design** | Complete the five steps of the exercise on the synthetic cohort, and write a one-page design note with the indicator, its validity and fairness checks, its limits, and the human response. | Required (graded) · about 60 min |
| **D. Study mode evaluation** | Test an available study mode on two exercises from your course and decide whether to recommend it, and how. | Recommended · about 25 min |
| **E. Multimodal tutor specification** | Specify a course-focused multimodal tutor with boundaries and five modality tests. | Optional · about 30 min |

*Accessible path: A, B, and D can be completed with a free assistant; C can be completed with a spreadsheet and no AI.*

## Updates to your course ecosystem

| Component | Update |
| --- | --- |
| Course AI Tutor knowledge base | The approved course FAQ (dated); study packs as they are validated |
| Course AI Tutor instructions | Assignment-guidance instructions; a path to a person for every question it cannot answer |
| Course AI Tutor tests | Rerun the full suite; add one test for an assignment-writing request |
| Workspace | Early-support design note; study-mode recommendation |

## Evaluate and use responsibly

- **Verification step:** after every change to the tutor, rerun the full test suite; once the course is running, review a sample of anonymous tutor conversations, if the tool and policy permit, to find new failure types.
- **Responsible-use check:** for early support, answer questions 2 and 6 of the {ref}`responsible-use checklist <responsible-use-checklist>`: *Am I allowed to share this information with this tool?* and *Who is accountable for the final outcome?*

## Knowledge check

1. What should the tutor do when it cannot answer a question?
2. How should a course tutor and a vendor study mode be combined?
3. Name the three questions that must be answered before an early-support score is used with real students.
4. Why can hours logged in a learning platform be an unfair indicator?
5. What should happen when an early-support indicator flags a student?

```{dropdown} Answers
1. Say so, and give a path to a person: office hours, an email, or the appropriate campus office.
2. The course tutor answers questions about the course; an approved study mode supports general practice on the discipline, used in a way that preserves productive friction.
3. Validity (do the indicators relate to the outcome?), fairness (do they disadvantage some students?), and privacy and governance (is the use permitted, in an approved tool, and transparent to students?).
4. It undercounts students who study offline, use assistive technology, or have jobs or caregiving responsibilities, although they may be doing well.
5. A supportive, human action decided by the instructor, such as an offer of help; never an automated label or penalty.
```

## Key takeaways and reflection

- The Course AI Tutor is the hub of support, and every dead end leads to a person.
- Study modes complement the course tutor; neither replaces the instructor.
- Early support is a design problem of validity, fairness, and privacy before it is a formula.

> If your course had an early-support indicator last term, which students would it have flagged wrongly, and what would they have needed instead?

## Portfolio deliverable

**Course Ecosystem and Workflow, Part 7:** the updated, tested Course AI Tutor (with FAQ and assignment guidance), and the early-support design note.

## Further reading

- Siemens, G. (2013). Learning analytics: The emergence of a discipline. *American Behavioral Scientist*, 57(10), 1380–1400.
- Slade, S., & Prinsloo, P. (2013). Learning analytics: Ethical issues and dilemmas. *American Behavioral Scientist*, 57(10), 1510–1529.
- U.S. Department of Education, Student Privacy Policy Office. [Student Privacy at the U.S. Department of Education](https://studentprivacy.ed.gov/).
