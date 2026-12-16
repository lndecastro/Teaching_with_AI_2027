(practice-agents)=
# TwAI Practice: Delegating a Course Task

*Last reviewed: December 2026 · Applies {ref}`module-agents`*

AI agents are now available inside course platforms, office suites, and browsers, and some of them can create pages, edit assignments, and send messages in a live course. Delegating a course task to an agent therefore has consequences that delegating a draft does not: an error can reach students before the instructor sees it. This page applies the delegation brief, the autonomy scale, and the three levels of protection of {ref}`module-agents` to a first course task, before participants touch a live course. {ref}`module-educational-agents` develops these ideas into supervised teaching workflows.

## Learning objectives

By the end of this page, you will be able to:

- Place common teaching tasks on the five-level autonomy scale.
- Write a delegation brief for a course task, with a definition of done, constraints, checkpoints, and escalation rules.
- Decide which actions in a course need application-level approval or a permission-level restriction.

## Three rules for delegating in a course

1. **Nothing reaches students without approval.** Publishing, sending, grading, and changing anything students see require the instructor's approval, enforced by the application (an approval step) or by permissions (no write access), not only by an instruction.
2. **Practice in a sandbox first.** Use a copy of the course, a development shell, or a set of local files, never the live course, until the workflow has been tested.
3. **Read the log, not only the result.** An agent's report that the task is complete is a claim, as {ref}`module-agents` shows with the fictional case of the research agent. The action log is the evidence.

## Teaching tasks on the autonomy scale

| Task | Level | Where the instructor approves |
| --- | --- | --- |
| Draft discussion questions for next week | 1. Conversational | Each turn |
| Find three recent open-access articles on this week's topic | 2. Tool-enabled | Before any source is used |
| Every Monday, summarize anonymous exit tickets into a draft for review | 3. Workflow | Before the summary is used |
| Assemble a draft unit (outline, slides, quiz) from the syllabus and readings | 4. Goal-directed | Before anything is published |

## 🛠 Activity: delegate a course task in a sandbox

*Required · about 45 minutes*

1. Choose a level 2 or level 3 task from your course, or from the table above.
2. Write a full delegation brief for it: goal, definition of done, constraints, budget and limits, checkpoints, escalation rules, and deliverable and evidence.
3. For each action the agent could take, decide whether it needs no control, application-level approval, or a permission-level restriction, and justify the choice.
4. **Direct path:** run the task with an available agent on local files or a copy of the course, and audit the result against the definition of done and the log. **Accessible path:** run the brief in a free chat assistant, which cannot act, and evaluate the plan it proposes against your definition of done.

**Standardized track:** delegate the preparation of a one-week study guide for the fictional course ENV 1101. **Course track:** delegate a task from your own course, using public materials only.

## Portfolio deliverable

The brief and its control decisions are the first draft of the **supervised workflow** you build in {ref}`module-educational-agents`.
