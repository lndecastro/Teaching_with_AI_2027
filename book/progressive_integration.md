(module-progressive-integration)=
# Module 7: Progressive Integration

*Last reviewed: December 2026 · Video parts: 2*

Progressive integration is the planned introduction of AI across a course, so that students first build the knowledge and skills they need to judge AI's work and only then use AI to extend that work. Where intentional role definition ({ref}`module-role-definition`) decides what AI does in one activity, progressive integration decides how those roles change from the first week to the last. This module presents the research that supports a gradual progression, extends the principle from the use of AI to the supervision of AI agents, and shows how to plan a semester in three stages.

> Guiding question: when, and in what order, should students use AI in this course?

## Prerequisites

{ref}`module-role-definition`; {ref}`autonomy-scale`.

## Learning objectives

By the end of this module, you will be able to:

- Explain, with reference to research on scaffolding and on AI use in practice, why AI should be introduced gradually.
- Describe the three stages of progressive integration (foundation, applied, and extended) and the autonomy level of AI appropriate to each.
- Plan the progression of AI use across a course, aligned with its learning outcomes.
- Recognize and correct two anti-patterns: full access from the first week, and no access until the last.

## Part I — Definition and rationale

```{admonition} 🎬 Video — Part I: Why AI should be introduced gradually
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

### Scaffolding and its removal

The idea that support should be adjusted to the learner and withdrawn as competence grows is older than AI. Wood, Bruner, and Ross (1976) used the term *scaffolding* for the help a tutor gives so that a learner can complete a task they could not complete alone, help that is gradually reduced. Pearson and Gallagher (1983) described the *gradual release of responsibility*, in which responsibility for a task moves from teacher to student through modeling, guided practice, and independent practice. Research on the *expertise reversal effect* adds that instructional support that helps novices can become redundant, or even harmful, for more advanced learners (Kalyuga et al., 2003). Support, in short, should change as the learner changes.

AI reverses the usual direction of this problem. Instead of support that is withdrawn too slowly, students now have support that is available from the first day, at full strength, for nearly every task. If AI performs the work before students have learned to do it, they may lose the practice the course was designed to provide, and they lack the knowledge they need to judge whether AI's work is right.

### Evidence from AI in practice

A field experiment with nearly a thousand high school students in mathematics illustrates the risk (Bastani et al., 2025). Students who practiced with a standard chat interface to GPT-4 performed much better during practice, but when access was removed they performed worse on the exam than students who had never had access. A second version of the tool, designed with safeguards that gave hints instead of answers, largely avoided this harm. The study does not show that AI harms learning in general. It shows that **when** and **how** AI is introduced matters, which is precisely what progressive integration plans.

### The three stages

| Stage | Purpose | Student's use of AI | Autonomy of AI |
| --- | --- | --- | --- |
| **Foundation** | Build the core concepts and skills that later judgment depends on | Limited or none for the core skill; AI may explain or quiz | AI-restricted, or level 1 (conversational) as a tutor |
| **Applied** | Use AI to support problem solving and exploration on tasks students can already do | AI performs defined subtasks that students specify and check | Levels 1–2 (conversational and tool-enabled) |
| **Extended** | Critically evaluate, refine, and supervise AI's work | Students direct AI through multistep work and audit the result | Up to level 3 (workflow), under student supervision |

The stages describe the progression of a *skill*, not of the calendar. A course may have several skills, each at a different stage in the same week.

## Part II — From prompting to supervised delegation

```{admonition} 🎬 Video — Part II: Progression for agentic AI
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

### Extending the principle to agentic AI

In the 2025 edition, progression meant moving from no AI, to AI assistance, to the critique of AI outputs. Agentic AI adds a further step: students learn to **delegate** a bounded piece of work to an agent and to **supervise** it, which requires a delegation brief, checkpoints, and an audit of the agent's log ({ref}`module-agents`). These are advanced skills. They presuppose that students know the domain well enough to write a definition of done and to spot an error in the result. Supervised delegation therefore belongs in the extended stage, never in the foundation stage.

The progression of a course in 2027 can thus be read on the autonomy scale: from tasks in which AI does nothing, or answers questions (level 1), to tasks in which it uses tools under the student's direction (level 2), to tasks in which it runs a bounded workflow that the student designs and audits (level 3). Goal-directed and extended autonomy (levels 4 and 5) are rarely appropriate for student coursework in 2027.

### Examples across disciplines

**STEM: introductory programming.** *Foundation (weeks 1–5):* students write loops, functions, and tests by hand; AI may explain error messages but not write code. *Applied (weeks 6–10):* students use an AI coding assistant for well-specified functions and must write the tests themselves. *Extended (weeks 11–15):* students delegate the refactoring of a small program to a coding agent with a brief, then review its changes line by line and report what they accepted and rejected.

**Humanities: intermediate Spanish.** *Foundation:* grammar and vocabulary are practiced without translation tools. *Applied:* students hold short practice conversations with an AI partner, then correct the transcript with the textbook. *Extended:* students compare a machine translation of a literary passage with their own and explain each difference in terms of register and meaning.

**Professional program: accounting.** *Foundation:* students prepare journal entries and a bank reconciliation by hand. *Applied:* AI drafts reconciliations for synthetic accounts, and students verify every matched item. *Extended:* students supervise an agent that reviews a synthetic ledger for anomalies, check a sample of its findings, and write the audit memo.

## Part III — Worked case: an introductory statistics semester

*This case is fictional. The course, people, and materials are synthetic and were created for teaching.*

**Situation.** Dr. M. Chen teaches *STA 2100 Introductory Statistics* at Mangrove University (fictional), a course for first-year students from many majors. Last term, AI use was unrestricted. Homework scores rose, but on the in-class midterm many students could not interpret a regression slope or explain why a correlation does not imply causation. Several submitted analyses with code that ran correctly but answered a different question from the one asked.

**Redesign.** Dr. Chen mapped the course's main skill, *fitting and interpreting a linear regression*, onto the three stages:

| Weeks | Stage | Activity | AI role and autonomy | Evidence of learning |
| --- | --- | --- | --- | --- |
| 1–5 | Foundation | Compute a regression line by hand for a 10-point synthetic dataset; interpret slope and intercept in words | AI-restricted for computation; AI may quiz students on concepts (level 1) | In-class worksheet; short oral explanation |
| 6–10 | Applied | Ask AI to write code that fits a regression to a larger synthetic dataset; reproduce one coefficient by hand | Tool (level 2): AI writes code from the student's specification | The specification, the code, and the hand check |
| 11–15 | Extended | Critique an AI-produced analysis of a dataset with an outlier and a confounder; then delegate a full analysis to an agent with a brief, and audit it | Supervised workflow (level 3): the agent runs the analysis; the student designs the brief and audits the log | The brief, the audit, and a memo on what the agent got wrong |

The skills of *choosing* a method and *interpreting* its results remain AI-restricted in assessment at every stage: the midterm and the final are in class, and the final includes a short oral defense of the student's own project ({ref}`module-hybrid-assessment`).

**Result.** The design does not reduce students' access to AI; by the end of the course they use it more ambitiously than before. What changes is the order. Students reach the extended stage able to recognize an inappropriate method, which is exactly what the critique and the audit require.

## Part IV — Anti-patterns

**Full AI access from week 1 in a foundation course.** When AI is unrestricted before students have the knowledge to judge it, AI's work replaces the practice the course was designed to provide, and students cannot tell when AI is wrong. The fix is a foundation stage for each core skill, with AI limited to explaining and quizzing.

**No access until the last week.** The opposite error, forbidding AI for most of a course and allowing it only at the end, leaves students without guided practice in the skills of the extended stage. Students then learn to delegate and verify on their own, outside the course, where no one teaches them.

## 🛠 Activity: a progression table for your course

*Required · about 45 minutes*

1. Choose one core skill of your course (course track), or the skill *interpreting environmental data* from ENV 1101 (standardized track; {download}`ENV 1101 case materials <data/env1101_case.zip>`).
2. Fill in a progression table with the three stages: weeks, activity, AI role and autonomy, and evidence of learning.
3. Mark the assessments in which the skill is AI-restricted, and explain why.
4. Check the table against your role statements from {ref}`module-role-definition`, and revise either one where they disagree.

*Accessible path: no AI tool is needed.*

## Applied in Part 3

| Module | How this principle is applied |
| --- | --- |
| {ref}`module-planning` | The course AI integration map assigns a stage to each skill and week |
| {ref}`module-class-design` | Class materials are designed for the stage of each skill: worked examples in the foundation stage, critique tasks in the extended stage |

## Evaluate and use responsibly

- **Verification step:** for each stage, check that the evidence of learning would detect a student who let AI do the work of that stage.
- **Responsible-use check:** the extended stage may involve agents with access to files or platforms; answer question 3 of the {ref}`responsible-use checklist <responsible-use-checklist>`, *What happens if the AI is wrong?*, for each delegated task.

## Knowledge check

1. What does the expertise reversal effect suggest about AI support?
2. What did Bastani et al. (2025) find, and what did they *not* show?
3. Why does supervised delegation belong in the extended stage?
4. Name the two anti-patterns of progressive integration.
5. Do the three stages describe the calendar or the skill?

```{dropdown} Answers
1. That support which helps novices can become redundant or harmful for advanced learners, so support should change as learners progress.
2. Students with unrestricted access to a standard chat interface performed better during practice but worse once access was removed; a version with safeguards largely avoided this. The study did not show that AI harms learning in general.
3. Because writing a definition of done and auditing an agent's work require enough domain knowledge to recognize errors.
4. Full AI access from week 1 in a foundation course; no access until the end.
5. The skill. Different skills can be at different stages in the same week.
```

## Key takeaways and reflection

- AI is support that arrives at full strength on the first day; progressive integration decides when to release it.
- The three stages run from foundation, through applied use, to critique and supervised delegation.
- The order of AI use matters more than its amount.

> Which skill in your course would students lose first if AI were unrestricted from week 1, and how would you know?

## Portfolio deliverable

**Entry 2 of the Pedagogical Integration Plan: a progression table** for at least one core skill of your course, with the three stages, the role and autonomy of AI in each, and the evidence of learning.

## Further reading

- Bastani, H., Bastani, O., Sungu, A., Ge, H., Kabakcı, Ö., & Mariman, R. (2025). Generative AI without guardrails can harm learning: Evidence from high school mathematics. *Proceedings of the National Academy of Sciences*, 122(26), e2422633122. https://doi.org/10.1073/pnas.2422633122
- Kalyuga, S., Ayres, P., Chandler, P., & Sweller, J. (2003). The expertise reversal effect. *Educational Psychologist*, 38(1), 23–31.
- Pearson, P. D., & Gallagher, M. C. (1983). The instruction of reading comprehension. *Contemporary Educational Psychology*, 8(3), 317–344.
- Wood, D., Bruner, J. S., & Ross, G. (1976). The role of tutoring in problem solving. *Journal of Child Psychology and Psychiatry*, 17(2), 89–100.
