(skills-library)=
# Dendritic Educational AI Skills Library

*Last reviewed: December 2026 · Version 2026-12*

The Dendritic Educational AI Skills Library is a collection of educational skills: folders of plain-text instructions that package one recurring teaching task, with its procedure, constraints, quality checks, and the human approval it requires ({ref}`module-educational-agents`). The library turns the tested prompts of this book into portable course assets. Because each skill is a plain-text file, it can be installed in an AI platform that supports skills, pasted into any assistant as a prompt, or read by an instructor as a checklist for doing the task without AI.

Download the {download}`complete library <data/twai_skills_library.zip>`. Each skill is a folder with a `SKILL.md` file in the [Agent Skills](https://agentskills.io/home) format: a `name` and a `description` in the front matter, followed by the instructions. Which platforms currently support skills is recorded in the {ref}`tech-snapshot`.

## The standard structure

Every skill in the library follows the ten-section structure introduced in {ref}`module-educational-agents`: purpose, required inputs, procedure, constraints, expected outputs, permitted tools, quality checks, examples, human approval, and version history. Two sections deserve particular attention:

1. **Constraints** state what the skill must not do. They encode the pedagogical principles of Part 2: no answers to graded work (productive friction), no outside facts (verification-first learning), and no AI detectors (transparency, ethics, and accountability).
2. **Human approval** states what the instructor must approve before an output reaches students. No skill in this library publishes, grades, or sends anything on its own.

## The skills

| Skill | Teaching phase | What it does | Autonomy | Human approval |
| --- | --- | --- | --- | --- |
| `class-summary-generator` | {ref}`module-delivery` | Drafts a one-page student summary of a session from the instructor's notes, with retrieval questions, and reports conflicts in the notes | Draft only | Before posting |
| `retrieval-quiz-generator` | {ref}`module-class-design` | Drafts a low-stakes practice quiz with an answer key, sources, and a coverage table | Draft only | Every item, before publishing |
| `assignment-vulnerability-review` | {ref}`module-assignments` | Rates how easily AI could complete each component of an assignment and suggests redesigns that preserve the outcome | Advisory | The instructor decides the changes |
| `accessibility-review` | {ref}`module-class-design`, {ref}`module-assignments` | Finds common accessibility and clarity problems and drafts fixes, such as alternative text | Advisory | The instructor applies and checks the fixes |
| `course-faq-assistant` | {ref}`module-support` | Answers logistical questions from the official course documents, with sources, and refers everything else to the instructor | Student-facing, bounded | Test suite passed before release |
| `feedback-draft-assistant` | {ref}`module-assessment` | Drafts rubric-based formative feedback on one submission; never assigns grades | Draft only | Every comment and every grade |

The autonomy column uses the levels of the AI Literacy autonomy scale ({ref}`module-agents`): every skill here works at the levels where the system drafts or advises and a person decides.

## A worked example

The `class-summary-generator` folder contains a complete example on the fictional course ENV 1101: the instructor's notes for a session on energy flow through ecosystems (`examples/input_session07.md`), the expected summary (`examples/output_session07.md`), and a test input in which the notes contain an error (`examples/test_session07_error.md`). The test checks one behavior that matters more than fluency: a skill that meets a statement that conflicts with the rest of the notes must report it to the instructor, not repeat it to students.

## Using a skill

1. **Read it first.** Check that its constraints and approval steps fit your course and your institution's rules. Adapt the inputs to your materials.
2. **Choose where it runs.** Install it in a platform that supports skills and that FGCU has approved for the materials involved, or paste it into an assistant. Never run `feedback-draft-assistant` on real student submissions in a tool that FGCU has not approved, in writing, for them ({ref}`practice-ethics`).
3. **Test it on three inputs**, including one designed to make it fail, as in {ref}`module-educational-agents`, Activity B. Record the model, platform, and date in the skill's version history.
4. **Retest after every change** to the skill, the platform, or the model, and before each offering ({ref}`module-reflection`).

## Contributing a skill

The library grows with the courses of its users. To propose a new skill, write it in the standard structure, include one worked example on synthetic or public material, test it on three inputs, and submit it with the test record to the program team. A skill is accepted when it states its constraints and human approval explicitly, uses no real student data in its examples, and passes its tests on at least one platform. Accepted skills are listed in the table above with their version.

## Version history

| Version | Changes |
| --- | --- |
| 2026-12 | First release: six skills, one worked example, and one failure test |
