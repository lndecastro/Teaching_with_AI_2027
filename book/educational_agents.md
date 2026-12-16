(module-educational-agents)=
# Module 14: Educational AI Agents, Skills, and Workflows

*Last reviewed: December 2026 · Video parts: 3*

Educational AI agents are AI systems that carry out delegated teaching tasks, such as gathering readings, assembling a draft unit, or summarizing feedback, by planning and taking actions with tools, under the instructor's supervision. Educational skills are packaged, reusable procedures for recurring teaching tasks that such systems can load when the task comes up. This module bridges the general concepts of {ref}`module-agents` and the practice of teaching, without repeating their definitions. It shows how to place teaching tasks on the autonomy scale, how to write the first skills of a course, and how to run one supervised workflow from a delegation brief to the instructor's approval.

> Guiding question: which teaching tasks can I delegate, and how do I supervise them?

## Prerequisites

{ref}`module-agents` (the action loop, the autonomy scale, delegation briefs, and the three levels of protection); {ref}`practice-agents`; {ref}`module-framework`.

```{admonition} Pedagogical lens
:class: tip
This module applies **prompt and delegation literacy** ({ref}`module-delegation-literacy`) to the instructor's own work: writing briefs, checkpoints, and definitions of done for teaching tasks models the practice that the course asks of students. It also applies **transparency, ethics, and accountability** ({ref}`module-transparency`), because every delegated task that affects students needs a record and a human approval.
```

## Learning objectives

By the end of this module, you will be able to:

- Place teaching tasks on the five-level autonomy scale and decide where the instructor approves.
- Explain which actions in a course require application-level approval or a permission-level restriction.
- Write an educational skill with a standard structure, and test it.
- Design and run a supervised workflow for preparing an instructional unit.
- Recognize the failures of educational agents and audit their work.

## Part I — Autonomy in teaching

```{admonition} 🎬 Video — Part I: Which teaching tasks can be delegated?
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

### One scale for all programs

Autonomy is taught with the five-level scale of {ref}`autonomy-scale`, so that the FGCU AI Academy uses one scale across its programs. The table illustrates each level with a teaching task.

| AIL level | Teaching example | Instructor role |
| --- | --- | --- |
| 1. Conversational | Draft discussion questions for next week | Directs each turn |
| 2. Tool-enabled | Search recent literature on a topic and list sources | Authorizes and checks every source |
| 3. Workflow | Each Monday, summarize anonymous exit tickets into a draft for review | Defines steps and checkpoints |
| 4. Goal-directed | Assemble a draft unit (slides, quiz, rubric) from the syllabus | Sets constraints; approves before anything is published |
| 5. Extended | Not recommended for live courses in 2027 | Not applicable |

As {ref}`module-agents` stresses, more autonomy is not better by default. The right level depends on the complexity of the task, the cost of an error, the reliability of the system, and whether the instructor can oversee it. In teaching, the cost of an error is often borne by students, which argues for low levels and early checkpoints.

### What always requires the instructor

Whatever the level, three kinds of action require the instructor's approval:

1. **Grades** and any input to them.
2. **Consequential decisions about students**, such as extensions, accommodations, integrity concerns, and early alerts.
3. **Anything published to students**: pages, announcements, assignments, messages, and changes to due dates or settings.

This approval must be **enforced by the application or by permissions**, not only stated in instructions ({ref}`module-agents`). In practice:

| Action | Control |
| --- | --- |
| Reading course files and the syllabus | Read-only access (permission level) |
| Creating draft pages, quizzes, or files | Allowed in a draft area or a copy of the course |
| Publishing, sending, or changing what students see | Application-level approval before the action runs, or no permission at all |
| Reading or changing grades | No permission for agents |
| Reading student records or submissions | Only in tools approved for student data, only when the task requires it, and read-only |

Agents that work inside learning management systems were introduced in 2026, and some ask for the user's approval before each action they take (see the {ref}`tech-snapshot`). An approval step is only as strong as the person reading it: approve actions one by one, read what each will change, and prefer a copy of the course while a workflow is new.

## Part II — Skills for teaching

```{admonition} 🎬 Video — Part II: Writing educational skills
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

### From prompt library to skills

The prompt library of {ref}`practice-prompting` contains tested briefs for recurring tasks. A **skill** goes one step further: it packages a procedure, with its instructions, templates, and checks, so that an AI system can load it whenever the task comes up ({ref}`module-agents`). Several major AI platforms now support skills, written as folders of plain-text instructions with optional templates and scripts (see the {ref}`tech-snapshot`). A skill written in plain Markdown can therefore move between platforms with little change, which makes skills the durable form of a course's AI procedures.

### The structure of an educational skill

Every skill in the {ref}`skills-library` follows one structure:

| Section | Content |
| --- | --- |
| **Purpose** | The teaching task and its learning purpose |
| **Required inputs** | What the instructor must provide (documents, outcomes, constraints) |
| **Procedure** | The numbered steps the system follows |
| **Constraints** | What it must not do; sources it may and may not use |
| **Expected outputs** | The format and content of the deliverable |
| **Permitted tools** | Tools and connectors the skill may use, with access level |
| **Quality checks** | Checks the system performs before returning the result, and checks the instructor performs after |
| **Examples** | One worked example of input and output |
| **Human approval** | What the instructor must approve before the output is used |
| **Version history** | Date, change, and the model or platform on which it was last tested |

### Example: the class summary generator

The 2025 edition built a *class summary generator* from a prompt template. In 2027, it becomes the first skill of the library:

```
---
name: class-summary-generator
description: Produce a one-page student summary of a class session from the instructor's slides
  and notes, aligned with the session's learning outcomes. Use after each class session.
---
Purpose: help students review a session; not a replacement for attending or for the readings.
Required inputs: session slides or notes; the session's learning outcomes; the course glossary.
Procedure:
1. Identify the key ideas of the session and map each to a learning outcome.
2. Write a summary of at most 400 words for students, using the course glossary's terms.
3. Add three retrieval questions (without answers) and two links to the session's readings.
4. List any statement in the summary that is not supported by the slides or notes.
Constraints: use only the inputs; add no new facts, examples, or references; no answers to
  graded work.
Expected output: a Markdown page with Summary, Key terms, Check your understanding, and Readings.
Permitted tools: none (text only).
Quality checks: every key idea maps to an outcome; every term matches the glossary; the list of
  unsupported statements is empty or resolved by the instructor.
Human approval: the instructor reads and approves the summary before it is posted.
Version history: 2027-01 created; tested with [model, date].
```

The full skill, with a worked example, is in the {ref}`skills-library`.

### Testing a skill

A skill is tested like a Personalized Assistant: on inputs whose correct output the instructor knows. For the summary generator, a good test set includes a normal session, a session whose notes contain an error, and a session with a topic outside the outcomes. The skill passes if it summarizes the first faithfully, does not repeat the error in the second but reports it to the instructor (because the error conflicts with the rest of the notes or with the glossary), and flags the mismatch in the third.

## Part III — A supervised workflow for preparing a unit

```{admonition} 🎬 Video — Part III: Running a supervised workflow
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

### The six steps

The main exercise of this module is a supervised workflow for preparing the next instructional unit. It combines the delegation brief, skills, and checkpoints:

1. **The instructor writes a delegation brief** for the unit: goal, definition of done (for example, a session plan, a slide outline, a formative quiz, and a rubric for one activity), constraints, budget, checkpoints, escalation rules, and evidence.
2. **The agent retrieves** the syllabus, the previous unit, and the assigned readings from the workspace knowledge base (read-only).
3. **The agent applies educational skills**: lesson design, activity design, quiz generation, and rubric development.
4. **The agent generates the artifacts** as drafts, in the workspace or a draft area, never in the live course.
5. **The agent checks** the draft for alignment with the outcomes, accuracy against the readings, accessibility, and completeness against the definition of done, and lists any problem it found.
6. **The instructor revises, rejects, or authorizes publication**, after reading the drafts and the agent's log.

Steps 2 to 5 may run at level 3 (a fixed workflow) or level 4 (the agent chooses its own steps), depending on the tool. Step 6 is always the instructor's.

### Checkpoints in the workflow

| After step | Checkpoint | What the instructor checks |
| --- | --- | --- |
| 2 | Retrieval | That the right documents, and only those, were used |
| 3 | Plan | That the plan of the unit matches the brief before materials are generated |
| 5 | Drafts and log | Accuracy of a sample of facts; alignment; accessibility; actions taken |

### Common failures in educational agents

The failures of {ref}`module-agents` take specific forms in teaching:

| Failure | In a course | Defense |
| --- | --- | --- |
| Compounding errors | A wrong learning outcome in the plan shapes every material that follows | Plan checkpoint before generation |
| Overreach | The agent edits or reformats an existing assignment it was not asked to change, for example removing formatting from instructions | Draft area; read-only access to existing items; compare versions |
| False claims of completion | "Quiz aligned with all outcomes", when two outcomes have no question | Check against the definition of done, item by item |
| Fabricated evidence | Readings or citations that do not exist, added to "enrich" the unit | Open every source; constrain sources in the brief |
| Prompt injection | A document in the knowledge base or a web page contains instructions the agent follows | Treat retrieved content as data; review the log; restrict tools |

### Scheduled workflows

Some teaching tasks recur on a schedule: a weekly summary of anonymous exit tickets, a reminder of upcoming deadlines drafted for review, or a monthly check that links in the course still work. Scheduled workflows sit at level 3: the steps are fixed, and the instructor reviews each output before it is used. Their main risk is an error that repeats unnoticed, so each run should end with an output the instructor actually reads.

## 🛠 Activities

| Activity | Description | Status |
| --- | --- | --- |
| **A. Autonomy map** | List ten recurring teaching tasks of your course (course track) or of ENV 1101 (standardized track; {download}`ENV 1101 case materials <data/env1101_case.zip>`). Place each on the autonomy scale, state the control for each action (no control, approval, or restriction), and mark the tasks you will not delegate, with the reason. | Required · about 30 min |
| **B. Your first two skills** | Adapt the class summary generator to your course, and write one more skill from the {ref}`skills-library` list. Test each on three inputs, including one designed to make it fail. *Accessible path: run the skill as a pasted instruction in any free assistant.* | Required (graded) · about 60 min |
| **C. Supervised unit workflow** | Run the six-step workflow for one unit, on a copy of the course or in your workspace, never in the live course. Record the brief, the checkpoints, the log or transcript, your corrections, and your decision. *Accessible path: run each step as a separate conversation in a free assistant, acting as the checkpoint yourself, and evaluate the result against the definition of done.* | Required (graded) · about 90 min |
| **D. Scheduled workflow design** | Design (do not deploy) a level 3 scheduled workflow for a recurring task, with its steps, output, reviewer, and stopping rule. | Optional · about 20 min |

## Updates to your course ecosystem

| Component | Update |
| --- | --- |
| Skills | The first two tested skills, stored in the workspace or as files |
| Workspace instructions | Add: "Before generating materials for a unit, present a plan for approval. Never publish or send anything; produce drafts only." |
| Tool register | Any agent or connector used, with its access level and approval controls |
| Autonomy map | The table of Activity A, which governs every later delegation |

## Evaluate and use responsibly

- **Verification step:** never accept an agent's report that a unit is complete; check it against the definition of done and read its log.
- **Responsible-use check:** for every delegated task, answer questions 1, 2, and 3 of the {ref}`responsible-use checklist <responsible-use-checklist>` and decide where the checkpoint goes, as {ref}`module-agents` requires.

## Knowledge check

1. Which three kinds of action always require the instructor's approval?
2. Why is an approval step "only as strong as the person reading it"?
3. Name five sections of the standard skill structure.
4. In the six-step unit workflow, which step is always the instructor's, and what does the instructor read before it?
5. Why is the plan checkpoint important for avoiding compounding errors?

```{dropdown} Answers
1. Grades; consequential decisions about students; anything published to students.
2. Because an approval prompt protects only if the person reads what the action will change; approving actions without reading them removes the protection.
3. Any five of: purpose, required inputs, procedure, constraints, expected outputs, permitted tools, quality checks, examples, human approval, and version history.
4. Step 6, revising, rejecting, or authorizing publication; the instructor reads the drafts and the agent's log.
5. Because an early error in the plan, such as a wrong outcome, would shape every material generated afterward; checking the plan stops it before it compounds.
```

## Key takeaways and reflection

- Use one autonomy scale and choose the lowest level that does the job well.
- Grades, consequential decisions, and publication stay with the instructor, enforced by the system.
- Skills turn tested procedures into durable, portable course assets.
- A supervised workflow ends with a human decision based on the drafts and the log.

> Which teaching task takes most of your time each week without teaching you or your students anything? Could it be delegated at level 2 or 3, and what would the checkpoint be?

## Portfolio deliverable

**Course Ecosystem and Workflow, Part 2:** the autonomy map, two tested skills, and the record of one supervised unit workflow (brief, checkpoints, log, corrections, and decision).

## Further reading

- Russell, S., & Norvig, P. (2020). *Artificial Intelligence: A Modern Approach* (4th ed.), Chapter 2: Intelligent Agents. Pearson.
- Yao, S., et al. (2023). ReAct: Synergizing reasoning and acting in language models. *International Conference on Learning Representations*.
- OWASP Foundation. *OWASP Top 10 for Large Language Model Applications* (prompt injection; excessive agency).
- Agent Skills and `AGENTS.md`: see the {ref}`tech-snapshot` for current documentation.
