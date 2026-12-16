(module-delegation-literacy)=
# Module 9: Prompt and Delegation Literacy

*Last reviewed: December 2026 · Video parts: 2*

Prompt and delegation literacy is the ability to direct AI systems well: to state what is needed, to give the system the information it requires, to hand over a bounded piece of work with a clear definition of done, and to judge whether the result meets it. The 2025 edition called this principle *prompt literacy*. The 2027 edition widens it, because students now direct systems that gather their own information and act over many steps. This module explains what the literacy consists of, why it must be taught within each discipline, and how to make it visible and assessable.

> Guiding question: how do students learn to direct AI well, in my discipline?

## Prerequisites

{ref}`module-prompting`, {ref}`module-context`, and {ref}`task-brief`; {ref}`module-progressive-integration`.

## Learning objectives

By the end of this module, you will be able to:

- Describe the components of prompt and delegation literacy, from formulating a request to evaluating delegated work.
- Explain why this literacy depends on disciplinary knowledge.
- Design activities in which students write, compare, and revise prompts and delegation briefs.
- Assess a brief, and not only the output it produced.

## Part I — Definition and rationale

```{admonition} 🎬 Video — Part I: Directing AI is a disciplinary skill
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

### Components of the literacy

Long and Magerko (2020) defined AI literacy as a set of competencies that let people evaluate AI critically, communicate and collaborate with it effectively, and use it as a tool. Directing AI is one of those competencies. In 2027, it has five components, each taught in full in Part 1:

| Component | What the student can do | Taught in |
| --- | --- | --- |
| **Formulate** | Write a brief with goal, audience, context, constraints, format, examples, success criteria, and verification | {ref}`module-prompting` |
| **Contextualize** | Choose the documents and sources the system should use, and exclude the rest | {ref}`module-context` |
| **Delegate** | Hand over a bounded task with a definition of done, constraints, checkpoints, and escalation rules | {ref}`module-agents` |
| **Iterate** | Diagnose a weak output and revise the brief, rather than accept it or start over | {ref}`module-prompting` |
| **Evaluate** | Judge the result against the success criteria and the definition of done | {ref}`module-agents` and {ref}`module-verification-first` |

### Why it must be taught in the discipline

A good brief is mostly disciplinary knowledge written down. To state a definition of done for a literature review, a student must know what counts as a relevant, credible study in the field. To exclude weak sources, the student must know which sources are weak. To notice that an agent's analysis answered the wrong question, the student must understand the question. Generic prompt tips ("be specific", "assign a role") help only at the margin. The quality of a brief rises with the student's knowledge of the domain, which is why this literacy belongs in disciplinary courses and not only in general AI training.

The converse also holds: writing a brief is a way to learn the discipline. Stating success criteria for a lab report forces a student to articulate what a good lab report is. Prompt and delegation literacy, taught well, is a form of metacognition.

## Part II — From prompts to delegation briefs

```{admonition} 🎬 Video — Part II: Teaching students to delegate
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

### Extending the principle to agentic AI

A prompt asks for an answer; a delegation brief hands over a piece of work ({ref}`task-brief`). When students use agents, a vague brief does more damage than a vague prompt, because the agent makes many decisions on its own, and each one can go wrong without the student noticing. Students therefore need to learn three additional habits: stating a **definition of done** that can be checked, placing **checkpoints** where they review the agent's plan or intermediate results, and asking for **evidence** (sources visited, steps taken, files changed) along with the deliverable.

### Making the brief assessable

If only the final product is graded, the brief is invisible, and students have no reason to improve it. A short rubric makes the brief a graded artifact:

| Criterion | Weak | Strong |
| --- | --- | --- |
| **Goal and audience** | Missing or generic | Specific, and tied to the assignment's purpose |
| **Context** | No sources, or "use the internet" | Named, appropriate sources, and stated exclusions |
| **Definition of done** | "A good report" | Checkable criteria: content, length, sources, format |
| **Constraints and checkpoints** | None | Limits on sources, actions, and time; at least one checkpoint |
| **Verification plan** | None | What the student will check, and how |
| **Revision** | The first brief is submitted | The brief is revised after a test, and the change is explained |

### Examples across disciplines

**STEM: biology.** Students delegate a literature scan to a research agent. The definition of done requires five peer-reviewed studies published since 2020 on a named question, each with its DOI and a one-sentence finding. Students then open every study and report which entries met the definition of done.

**Humanities: academic writing.** Students build a short context package for an AI writing coach: the assignment, the rubric, two annotated model paragraphs, and the instruction to give feedback without rewriting. They compare the feedback they receive with and without the context package.

**Professional program: teacher education.** Pre-service teachers write a brief for a lesson plan for a specific class (grade, prior knowledge, two students with individualized plans, 45 minutes, one standard). They evaluate the AI's plan against the brief and explain which parts they would teach and which they would change.

## Part III — Worked case: a market memo in business communication

*This case is fictional. The course, people, and materials are synthetic and were created for teaching. It builds on [Case 6 of AI Literacy 2027](https://lndecastro.github.io/AI_Literacy_2027/case_studies.html#case-agentic), in which a staff member audits a research agent's work.*

**Situation.** Dr. R. Alves teaches *BUS 3300 Business Communication* at Mangrove University (fictional). A major assignment asks students to write a two-page memo recommending whether a fictional regional coffee chain should launch a subscription service. In the previous term, many memos were polished but generic, cited sources that did not support their claims, and in two cases cited reports that could not be found.

**Redesign.** The assignment now has three parts, and the brief is graded:

1. **Two briefs.** Each student writes a vague brief ("Research whether a coffee subscription is a good idea and write a memo") and a specific one, following the delegation-brief structure: goal, definition of done (a two-page memo with a recommendation, three options compared, and at least four sources, each a named organization's published data or a peer-reviewed study), constraints (sources no older than three years; no invented figures; mark every estimate as an estimate), checkpoints (show the source list before drafting), and deliverable and evidence (the memo plus the list of pages visited).
2. **Run and compare.** Students run both briefs with a research agent or, on the accessible path, with a free chat assistant, and compare the outputs against the specific brief's definition of done. Following AI Literacy Case 6, they do not score the vague brief's output against criteria it was never given; they compare the briefs, and identify which elements of the specific brief made the output auditable.
3. **Audit and write.** Students check every source and claim in the better output, classify each as confirmed, inaccurate, not found, or unsupported, and write the final memo themselves, using only confirmed material.

**Grading.** The brief and the audit together carry 40% of the assignment grade, using the rubric in Part II; the memo carries 60%.

**Result.** The memos improve, but the larger change is in what students learn: they experience how much of the output's quality is determined by the brief, and they learn to read an agent's claims as claims. Several students report that writing the definition of done was the hardest part, because it required them to decide what a good recommendation memo contains, which is the communication skill the course teaches.

## Part IV — Anti-pattern: grading only the final output

When only the product is graded, the brief, the context, and the verification are invisible, and students who direct AI poorly but polish its output well receive the same grade as those who direct it well. Worse, the students who most need to learn this literacy receive no feedback on it. The fix is to make the brief, the revision, and the audit part of the submission and part of the rubric, as in the case above.

## 🛠 Activity: a brief students will write

*Required · about 45 minutes*

1. Choose an assignment in your course in which students may use AI (course track), or the ENV 1101 final water-quality brief (standardized track; {download}`ENV 1101 case materials <data/env1101_case.zip>`).
2. Write the specific delegation brief you would expect a strong student to write for it.
3. Adapt the rubric of Part II to your discipline, and state what weight the brief will carry.
4. Test your brief and a vague version of it with an AI assistant. Record one difference in the outputs that the brief explains.

*Accessible path: any free chat assistant is sufficient.*

## Applied in Part 3

| Module | How this principle is applied |
| --- | --- |
| {ref}`module-educational-agents` | Instructors write delegation briefs for their own teaching tasks, modeling the practice for students |
| {ref}`module-class-design` | Class materials include model briefs for the discipline |
| {ref}`module-delivery` | Live activities in which students write, run, and compare briefs |

## Evaluate and use responsibly

- **Verification step:** test the model brief you give students yourself, and check that its definition of done can actually be verified.
- **Responsible-use check:** if students delegate to agents that browse or act, answer question 2 of the {ref}`responsible-use checklist <responsible-use-checklist>` for what students may share, and restrict the task to actions that cannot affect anyone outside the course.

## Knowledge check

1. Name the five components of prompt and delegation literacy.
2. Why does the quality of a brief depend on disciplinary knowledge?
3. What three habits does delegation add to prompting?
4. Why should the vague brief's output not be scored against the specific brief's definition of done?
5. What is the anti-pattern of this principle, and how is it fixed?

```{dropdown} Answers
1. Formulate, contextualize, delegate, iterate, and evaluate.
2. Because stating goals, sources, exclusions, and a definition of done requires knowing what good work, credible sources, and the right question are in the field.
3. A checkable definition of done, checkpoints, and a request for evidence of the steps taken.
4. Because it was never given those requirements; the comparison is between briefs, to see which elements made the output auditable.
5. Grading only the final output; it is fixed by making the brief, its revision, and the audit part of the submission and the rubric.
```

## Key takeaways and reflection

- Directing AI is a literacy with five components, taught in Part 1 and practiced in each discipline.
- A good brief is disciplinary knowledge written down, and writing one is a way to learn the discipline.
- What is not assessed is not learned: grade the brief, not only the output.

> What would a definition of done look like for the most important assignment in your course? Could your students write it?

## Portfolio deliverable

**Entry 4 of the Pedagogical Integration Plan: a literacy activity**, with the model brief, the rubric for briefs, and its weight in the assignment.

## Further reading

- Long, D., & Magerko, B. (2020). What is AI literacy? Competencies and design considerations. *Proceedings of the 2020 CHI Conference on Human Factors in Computing Systems*, 1–16. https://doi.org/10.1145/3313831.3376727
- Mollick, E. (2024). *Co-Intelligence: Living and Working with AI*. Portfolio.
- U.S. Department of Labor (2026). *Training and Employment Notice 07-25: Artificial Intelligence Literacy Framework*. https://www.dol.gov/agencies/eta/advisories/ten-07-25
