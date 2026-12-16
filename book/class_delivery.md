(module-delivery)=
# Module 18: Class Delivery

*Last reviewed: December 2026 · Video parts: 3 · Workflow phase D*

Class delivery is the live part of teaching: the sessions in which instructor and students work together, in person or online. AI can support delivery in two ways. Behind the scenes, it helps instructors prepare stories, examples, demonstrations, and checks for understanding, and adapt them as a session unfolds. In front of the class, it can become an **active participant** with an explicit role: a debate partner, a simulated stakeholder, a Socratic questioner, or a source of flawed answers for students to critique. This module covers both, organized by capability rather than by product, and keeps the instructor in charge of the room.

> Guiding question: how can AI support live teaching without taking over the learning?

## Prerequisites

{ref}`module-class-design`; {ref}`module-role-definition`; {ref}`module-productive-friction`.

```{admonition} Pedagogical lens
:class: tip
This module applies **intentional role definition** (every in-class use of AI has a stated role), **productive friction** (live activities in which students analyze and challenge AI), and **prompt and delegation literacy** (students write, run, and compare prompts and briefs in class).
```

## Learning objectives

By the end of this module, you will be able to:

- Design active-learning activities in which students use and critique AI.
- Use AI to prepare stories, examples, demonstrations, and Socratic sequences.
- Choose AI capabilities for delivering content in several modalities, and validate the results.
- Assign AI an explicit role as a classroom participant.
- Monitor comprehension in real time and adapt pacing, with AI support and without collecting student data inappropriately.

## Part I — Active learning with AI

```{admonition} 🎬 Video — Part I: Active learning with AI
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

Active learning engages students in doing and thinking about what they are doing, and a large body of research associates it with better learning than lecture alone (Freeman et al., 2014). AI can make active learning easier to run, provided each activity preserves the effort that carries the learning. Four activities, from the 2025 edition, illustrate the range.

### AI-augmented think–pair–share

1. **Think (5 minutes).** Each student asks an AI assistant to explain a concept in simple terms, with a real-world example and a common misconception. The student annotates the answer: what is clear, what needs correction, what is missing.
2. **Pair (5 minutes).** Pairs compare their annotated answers and agree on one difference, one misconception, and one improvement.
3. **Share (5–10 minutes).** Pairs report how AI helped, where it struggled, and what they learned by comparing.

### AI error analysis

Students receive an AI-generated explanation or solution that contains errors (prepared and checked by the instructor; see {ref}`module-productive-friction`). In small groups, they find, classify, and correct the errors, and explain how they would have detected them without being told there were errors.

### Multi-tool comparison

Small groups put the same question to two or three AI assistants and complete a comparison table: accuracy (checked against the course materials), completeness, use of sources, and clarity. Each group presents which answer it would trust and why. The activity practices the controlled comparison of {ref}`module-tools`.

### Brief challenge

Groups receive the same task and write delegation briefs for it in 10 minutes. Two or three briefs are run live, and the class compares the outputs against each brief's definition of done ({ref}`module-delegation-literacy`).

## Part II — Preparing explanations and choosing modalities

```{admonition} 🎬 Video — Part II: Stories, examples, demonstrations, and modalities
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

### Stories, examples, demonstrations, and Socratic sequences

AI is a fast generator of alternatives, which is useful when preparing explanations. Ask for several, choose the one that fits your students, and check it:

```
For the concept [concept] in [course], propose: (1) a short story or scenario from [students'
context] that motivates it; (2) three examples of increasing difficulty, one with a common mistake;
(3) a live demonstration I can run in 5 minutes with [available tools]; and (4) a Socratic sequence
of 6 questions that leads students from what they know to the concept, with likely wrong answers
and a follow-up question for each.
```

Check every example for accuracy and for stereotypes, and run every demonstration before class.

### Delivering content in several modalities

The 2025 edition described eleven products for content delivery. In 2027, many of them have changed, and some have been replaced, so this edition organizes delivery by **capability**. Current products for each capability are in the {ref}`tech-snapshot`.

| Capability | Classroom use | Validate for |
| --- | --- | --- |
| Slide and document generation | Drafting presentation decks and handouts from a session plan | Accuracy; accessibility (reading order, alt text, contrast) |
| Diagram and visual generation | Concept maps, process diagrams, illustrations | Accuracy of relationships; alt text |
| Source-grounded overviews | Audio or video overviews and study guides generated from selected readings | Fidelity to the sources; captions and transcripts |
| Interactive artifacts | Simulations and practice tools run in class ({ref}`module-class-design`) | Correct behavior on known inputs; accessibility |
| Synthetic video and voice | Narrated explanations, multilingual versions | Accuracy; disclosure of synthetic media; consent for any voice or likeness used |
| Live voice and screen assistants | Real-time explanation during a demonstration | Accuracy in the moment; a plan for errors |

```{admonition} Using AI live in front of a class
:class: warning
Live AI can be wrong in front of students. Treat this as a teaching opportunity, not a failure: say that the answer needs checking, check it with the class, and show how you know. Never project an AI tool that has access to student data or to your instructor-only materials.
```

## Part III — AI as a classroom participant, and live checks

```{admonition} 🎬 Video — Part III: AI in the room
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

### Roles for AI in the classroom

When AI takes part in a class activity, it receives a role statement like any other use ({ref}`module-role-definition`):

| Role | Activity | Student work | Watch for |
| --- | --- | --- | --- |
| **Debate partner** | AI argues one side; students argue the other, then AI switches sides | Build and rebut arguments with evidence | Invented evidence; false balance on settled questions |
| **Simulated stakeholder** | AI plays a client, patient, community member, or official in a scenario | Interview, negotiate, or consult; judge the simulation's realism | Stereotyped or inaccurate simulations |
| **Socratic questioner** | AI asks questions and never gives the answer | Reason toward the concept | Questions that drift or give the answer away |
| **Flawed expert** | AI gives a confident answer with errors | Find and correct the errors | Errors that are too subtle or too obvious (prepare them) |
| **Panel of perspectives** | AI presents how different schools of thought would approach a problem | Compare, evaluate, and position themselves | Caricatures of the perspectives |

A debate-partner prompt for students:

```
You are a debate partner arguing IN FAVOR of: [statement].
Give a clear argument, two pieces of evidence with sources, and the strongest counterargument you expect.
When I reply, respond to my argument directly. If I ask you to switch sides, argue AGAINST it.
Do not invent sources; if you are not sure a source exists, say so.
```

Debrief questions: which side was argued more convincingly, did AI invent evidence, and how would you strengthen or refute its claims?

### Monitoring comprehension in real time

AI can help instructors prepare and process live checks for understanding:

- **Micro-polls and misconception probes:** AI drafts short questions whose wrong options correspond to known misconceptions; the instructor checks them before class and uses the results to decide what to revisit.
- **Minute papers:** students write, anonymously, the most important idea of the session and the muddiest point; AI groups the anonymous responses into themes after class, and the instructor reads a sample to confirm the themes.
- **Adaptive questioning:** the instructor prepares a branching sequence of questions with AI in advance, with a next question for each likely answer.

```{important}
Live checks should be anonymous or run in tools that FGCU has approved for that use. Do not submit student responses to an AI system, even with names removed, unless FGCU has explicitly approved the tool and use ({ref}`practice-ethics`).
```

### Adapting pacing and methods

The results of live checks inform decisions during and after a session. AI can help prepare alternatives in advance (an extra example, a shorter path, an extension task), so that the instructor can switch without improvising. The decision to switch remains the instructor's, based on what the students show.

```
For the session plan below, prepare: (1) a 5-minute alternative explanation for the concept most likely
to cause difficulty; (2) a shortened path if the session runs 15 minutes behind; and (3) an extension
task for students who finish early. Keep each aligned with the session's objectives.
```

## 🛠 Activities

Standardized track: ENV 1101 ({download}`ENV 1101 case materials <data/env1101_case.zip>`). Course track: your own course.

| Activity | Description | Status |
| --- | --- | --- |
| **A. An AI-augmented active-learning activity** | Design one activity from Part I for a session of your course, with timing, instructions, the role statement for AI, and the friction it preserves. | Required (graded) · about 40 min |
| **B. AI as a classroom participant** | Choose one role from Part III, write the role statement and the prompt, test it three times, and record its failures. | Required · about 40 min |
| **C. A live check and a pacing plan** | Prepare a misconception probe and the three alternatives of the pacing brief for one session. | Required · about 30 min |
| **D. A multimodal delivery asset** | Produce one asset in a new modality (for example, an audio overview from a reading) and validate it, including captions or transcript. | Optional · about 40 min |

*Accessible path: every activity can be prepared and tested with a free chat assistant.*

## Updates to your course ecosystem

| Component | Update |
| --- | --- |
| Workspace knowledge base | Activity plans, role statements, prompts for classroom roles, live checks, pacing alternatives |
| Skills | Consider packaging the Socratic sequence generator or the misconception probe as a skill ({ref}`skills-library`) |
| Course AI Tutor | Add the approved student prompts for in-class roles (for example, the debate partner) as resources, not as tutor behavior; rerun the test suite |

## Evaluate and use responsibly

- **Verification step:** test every in-class AI role at least three times before class, and prepare what you will say when it fails.
- **Responsible-use check:** for simulated stakeholders and synthetic voices, ask question 1 of the {ref}`responsible-use checklist <responsible-use-checklist>` (*Is AI appropriate for this task?*), especially for scenarios that involve real communities, real people, or sensitive experiences.

## Knowledge check

1. Why is this edition's section on content delivery organized by capability rather than by product?
2. Name three roles AI can play as a classroom participant, and the main risk of each.
3. What should an instructor do when a live AI answer is wrong in front of the class?
4. How should minute papers be processed with AI to respect privacy?
5. Who decides to change pacing during a session, and on what basis?

```{dropdown} Answers
1. Because products change and are retired quickly; capabilities are durable, and current products are listed in the Technology Snapshot.
2. Any three of: debate partner (invented evidence, false balance), simulated stakeholder (stereotyped or inaccurate simulation), Socratic questioner (drifting or giving away the answer), flawed expert (errors too subtle or too obvious), panel of perspectives (caricatures).
3. Say that the answer needs checking, check it with the class, and show how the error was found; use it as a teaching moment.
4. Collect them anonymously, or in an approved tool, and have AI group the anonymous responses; the instructor reads a sample to confirm the themes.
5. The instructor, based on the evidence of what students show in live checks; AI prepares alternatives in advance.
```

## Key takeaways and reflection

- Live AI activities work when students analyze, challenge, or direct AI, rather than watch it.
- Choose delivery capabilities by learning purpose, and validate every asset.
- AI in the room needs a role statement, a test, and a plan for its errors.

> Which moment in your course would most benefit from a simulated stakeholder or a debate partner, and what would students have to do that AI could not do for them?

## Portfolio deliverable

**Course Ecosystem and Workflow, Part 6:** a delivery activity with its role statement, tests, and pacing plan.

## Further reading

- Freeman, S., Eddy, S. L., McDonough, M., Smith, M. K., Okoroafor, N., Jordt, H., & Wenderoth, M. P. (2014). Active learning increases student performance in science, engineering, and mathematics. *Proceedings of the National Academy of Sciences*, 111(23), 8410–8415. https://doi.org/10.1073/pnas.1319030111
- Mazur, E. (1997). *Peer Instruction: A User's Manual*. Prentice Hall.
- Mollick, E., & Mollick, L. (2023). *Assigning AI: Seven Approaches for Students, with Prompts*. SSRN. https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4475995
