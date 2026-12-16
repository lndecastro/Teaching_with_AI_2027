(module-role-definition)=
# Module 6: Intentional Role Definition

*Last reviewed: December 2026 · Video parts: 2*

Intentional role definition is the explicit specification, for each learning activity, of the function AI performs, what it may access and do, and what students must do themselves. It is the first of the seven principles because every other design decision depends on it: one cannot decide where friction belongs, what must be verified, or what must be disclosed without first knowing what AI is supposed to do in the activity. This module presents the principle, extends it from the *role* of AI to its *permissions* and *autonomy*, and shows how to write a role statement that students can understand and instructors can check.

> Guiding question: what exactly is AI allowed to do in this activity, and what remains the student's work?

## Prerequisites

{ref}`part-pedagogical`; {ref}`module-agents` (the autonomy scale and the three levels of protection).

## Learning objectives

By the end of this module, you will be able to:

- Explain why an explicit AI role improves learning design, and what a role statement cannot achieve on its own.
- Distinguish common roles of AI in learning activities, such as tutor, coach, simulator, teammate, and tool.
- Write a three-part role statement that specifies the function, the permissions, and the autonomy of AI, together with the student's retained responsibilities.
- Recognize and correct the anti-pattern of unstated AI roles.

## Part I — Definition and rationale

```{admonition} 🎬 Video — Part I: Why AI needs a role
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

### Why a role matters

When an activity says nothing about AI, each student decides alone what AI should do, and students decide differently. One uses AI to check grammar; another uses it to write the whole analysis. Both may believe they followed the rules. The instructor, in turn, cannot tell from the submissions which learning took place. An explicit role resolves this ambiguity in three ways: (1) it tells students what help is legitimate; (2) it tells them what they must do themselves, which is the part that carries the learning; and (3) it gives the instructor a reference against which to design the task, the friction, and the evidence of learning.

### Common roles of AI in learning

Mollick and Mollick (2023) described seven approaches to assigning AI in a course, each with its own benefits and risks. The table adapts them, with the responsibility that stays with the student in each case.

| Role | What AI does | What the student must do | Main risk |
| --- | --- | --- | --- |
| **Tutor** | Explains, asks questions, gives hints | Do the reasoning; answer the questions | Giving answers instead of hints |
| **Coach** | Prompts reflection and planning | Reflect honestly; set and review goals | Generic, superficial prompts |
| **Mentor** | Gives feedback on a draft | Decide which feedback to accept, and why | Feedback that rewrites instead of advises |
| **Teammate** | Contributes ideas or a perspective in group work | Evaluate, integrate, and take responsibility for the result | Students deferring to AI as the expert |
| **Simulator** | Plays a scenario, a stakeholder, a patient, or a historical figure | Practice the skill in the scenario; judge the simulation's realism | Inaccurate or stereotyped simulations |
| **Student** | Explains a concept so the student can correct it | Find and correct the errors | Students missing errors they should catch |
| **Tool** | Performs a well-defined subtask (code, calculation, formatting, translation) | Specify the subtask; check the result | Using the tool for the part that carries the learning |

A role is chosen for its learning purpose, not for convenience. The same tool can be a tutor in one activity and a tool in another, and the rules of each activity follow from its role.

### What a role statement cannot do

A role statement communicates expectations. It does not enforce them. Corbin, Dawson, and Liu (2025) distinguish *discursive* changes to assessment, which rely on instructions students may or may not follow, from *structural* changes, which reshape the task itself. A role statement is discursive. It is necessary, because students deserve clear rules, but it is not sufficient, because a rule no one can verify does not secure learning. Role definition therefore works together with productive friction ({ref}`module-productive-friction`) and hybrid assessment ({ref}`module-hybrid-assessment`), which make the role structural.

## Part II — Role, permissions, and autonomy

```{admonition} 🎬 Video — Part II: Roles for agentic AI
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

### Extending the principle to agentic AI

When AI could only answer questions, its role described what kind of answers it should give. Agents can also search, open files, run code, and act in platforms, so a complete role must say what AI may **access** and **do**, and how much it may decide on its own. In 2027, a role statement therefore has three parts, plus the student's responsibilities:

1. **Function:** the role AI plays and its purpose in the activity.
2. **Permissions:** what AI may access (sources, files, tools) and what it may do (draft, search, run code, submit).
3. **Autonomy:** the level on the autonomy scale of {ref}`module-agents`, from conversational (level 1) to goal-directed (level 4), and where the student must approve.
4. **Student responsibilities:** what the student must do without AI, what must be verified, and what must be disclosed.

### A role-statement template

```
In this activity, AI acts as a [function] so that you can [learning purpose].
AI may [permitted access and actions]. AI may not [excluded actions].
Autonomy: [level]. You decide [the decisions that remain yours] and approve [the checkpoints].
You remain responsible for [the work that carries the learning], for checking [what must be verified],
and for disclosing [what must be disclosed] in your AI-use statement.
```

### Examples across disciplines

**STEM: a physics laboratory.** *AI acts as a coding tool so that you can spend lab time on experimental reasoning. AI may write and debug the code that fits your data to a model you have chosen. AI may not choose the model or interpret the fit. Autonomy: level 2 (tool-enabled). You decide the model and the uncertainty analysis, and you approve the code after running it on the test data provided. You remain responsible for the interpretation of the results and for checking the fitted parameters against a hand estimate.*

**Humanities: a history seminar.** *AI acts as a simulator of a historical interlocutor so that you can practice formulating questions to a source. AI may answer in character using the documents provided. AI may not be quoted as a historical source. Autonomy: level 1 (conversational). You decide which claims to test against the primary documents. You remain responsible for every historical claim in your paper, each supported by a primary or scholarly source.*

**Professional program: nursing communication.** *AI acts as a simulated patient so that you can practice therapeutic communication. AI may play the patient described in the scenario card. AI may not give clinical advice. Autonomy: level 1. You decide every clinical judgment, and you document it in the debrief. You remain responsible for the accuracy of the clinical content, which is checked against the course guidelines, not against the simulation.*

## Part III — Worked case: the architecture design studio

*This case is fictional. The course, people, and materials are synthetic and were created for teaching.*

**Situation.** Dr. L. Okafor teaches *ARC 3200 Design Studio II* at Mangrove University (fictional). Students design a small community library over six weeks. In the previous term, the syllabus said: "AI tools may be used as needed; disclose their use." Several final presentations included striking AI-generated renderings, but in the critiques students could not explain key decisions, such as why the reading room faced west or how the structure carried the cantilever. The instructor could not tell which design decisions students had made.

**Analysis.** The problem was not the use of AI but the absence of a role. "As needed" left each student to decide what AI should do, and for several students AI ended up making design decisions, the very work the studio exists to teach. The disclosure requirement did not help, because a disclosure such as "I used AI for renderings and ideas" does not show who decided what.

**Redesign.** The instructor defined two roles for AI, each with its own phase of the project:

| | Phase 1: Concept (weeks 1–2) | Phase 3: Presentation (week 6) |
| --- | --- | --- |
| **Function** | Brainstorming partner: generates alternative concepts and precedents to react to | Visualization engine: produces renderings of a design the student has fixed |
| **Permissions** | Text and image generation from the student's brief; no access to other students' work | Image generation from the student's own drawings and model |
| **Autonomy** | Level 1; the student directs each turn | Level 2; the student approves every image used |
| **Student responsibilities** | Select or reject each idea, and record why, in the design log | Ensure every rendering matches the drawings; label renderings as AI-generated |

Phase 2 (weeks 3–5: plan, section, structure, and materials) was declared **AI-restricted**: decisions are made by hand, in the studio, with desk critiques. Each student keeps a **design log** with one entry per decision (what was decided, the alternatives considered, the reason, and whether AI contributed an idea), and the final critique includes questions drawn from the log.

**Result.** In the redesigned studio, renderings are still used, but they illustrate decisions the student can defend. The design log turns the role statement from a rule into evidence: it shows which decisions were the student's. This case anticipates two later principles: the restricted Phase 2 is productive friction ({ref}`module-productive-friction`), and the log-based critique is hybrid assessment ({ref}`module-hybrid-assessment`).

## Part IV — Anti-pattern: "use AI as needed"

The most common violation of this principle is a course or assignment that allows AI without saying what it is for. Variants include "AI tools are permitted", "use AI responsibly", and "AI may be used with disclosure". Each of these statements tells students *whether* they may use AI, but not *for what*, so each student defines the role alone. The fix is not to forbid AI but to replace the general permission with role statements, activity by activity. A course-level AI policy still matters ({ref}`module-planning`), but it should point to the role statement of each activity rather than replace it.

## 🛠 Activity: three role statements

*Required · about 40 minutes*

1. Choose three activities from your course (course track) or three activities of ENV 1101: a lab report, a quiz, and the final water-quality brief (standardized track; {download}`ENV 1101 case materials <data/env1101_case.zip>`).
2. For each activity, choose a role for AI, or decide that the activity is AI-restricted, and justify the choice in terms of what students must learn.
3. Write a role statement for each, using the template: function, permissions, autonomy, and student responsibilities.
4. For one of the three, describe the evidence that will show whether students worked within the role (for example, a log, a draft, or a critique).

*Accessible path: no AI tool is needed. Optionally, ask an AI assistant to find ambiguities in your role statements, and decide which of its suggestions to accept.*

## Applied in Part 3

| Module | How this principle is applied |
| --- | --- |
| {ref}`module-framework` | The Course AI Tutor receives a role statement with function, permissions, autonomy, and boundaries |
| {ref}`module-planning` | The course AI policy and the AI integration map assign a role to AI in each activity |
| {ref}`module-delivery` | AI takes explicit roles in live teaching, such as debate partner or simulated stakeholder |

## Evaluate and use responsibly

- **Verification step:** read each role statement as a student would. Could two students interpret it differently? If so, revise it until they could not.
- **Responsible-use check:** for any role that gives AI access to student work or course platforms, answer question 2 of the {ref}`responsible-use checklist <responsible-use-checklist>`: *Am I allowed to share this information with this tool?*

## Knowledge check

1. Why does "AI may be used with disclosure" fail as a role definition?
2. Name the three parts of a 2027 role statement, besides the student's responsibilities.
3. In the simulator role, what is the main risk, and who must judge it?
4. Why is a role statement necessary but not sufficient?
5. In the design studio case, what turned the role statement into evidence?

```{dropdown} Answers
1. It says whether AI may be used but not for what, so each student defines the role, and the instructor cannot tell which learning took place.
2. Function, permissions, and autonomy.
3. Inaccurate or stereotyped simulations; the student judges the simulation's realism, and the instructor designs the scenario so that it can be checked.
4. It communicates expectations (a discursive change), but it does not enforce them; it must be combined with structural design, such as friction and process evidence.
5. The design log, with one entry per decision, used in the final critique.
```

## Key takeaways and reflection

- Every AI-supported activity needs an explicit role for AI and an explicit set of student responsibilities.
- For agentic AI, the role includes permissions and autonomy, not only function.
- A role statement communicates; structure and evidence enforce.

> Think of an assignment in which your students currently use AI in ways you did not intend. Which role would you assign to AI, and what would students have to show to prove they worked within it?

## Portfolio deliverable

**Entry 1 of the Pedagogical Integration Plan: AI role statements.** Role statements for at least three activities of your course, including one AI-restricted activity, each with the evidence that will show whether students worked within the role.

## Further reading

- Mollick, E., & Mollick, L. (2023). *Assigning AI: Seven Approaches for Students, with Prompts*. The Wharton School Research Paper. SSRN. https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4475995
- Corbin, T., Dawson, P., & Liu, D. (2025). Talk is cheap: why structural assessment changes are needed for a time of GenAI. *Assessment & Evaluation in Higher Education*, 50(7), 1087–1097.
- Holmes, W., Bialik, M., & Fadel, C. (2019). *Artificial Intelligence in Education: Promises and Implications for Teaching and Learning*. Center for Curriculum Redesign.
