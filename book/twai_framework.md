(module-framework)=
# Module 13: The Teaching with AI Framework: AI Workspaces and Personalized Assistants

*Last reviewed: December 2026 · Video parts: 4*

The Teaching with AI Framework is the operational side of the {ref}`Dual Pillar Framework <dual-pillar-framework>`: a structured view of how AI can support each phase of teaching, and of the AI systems an instructor builds to provide that support. This module opens Part 3, Instrumental Augmentation. It presents the seven phases of the AI-Enhanced Teaching Workflow, the AI-Enhanced Course Ecosystem in which AI supports a course, and the two instruments at its center: the **AI Workspace**, the instructor's environment for designing and developing the course, and the **Personalized Assistant**, a configured assistant for others, whose main student-facing case is the **Course AI Tutor**. Both instruments grow throughout Part 3, and both are specified by capability, so that they survive changes of product.

> Guiding question: which AI environment supports my course, and which one supports my students?

## Prerequisites

Part 1, in particular {ref}`module-context` and {ref}`practice-context` (your audited course knowledge base); {ref}`module-role-definition`.

```{admonition} Pedagogical lens
:class: tip
This module applies **intentional role definition** ({ref}`module-role-definition`), because the Course AI Tutor receives a role statement with function, permissions, autonomy, and boundaries; and **transparency, ethics, and accountability** ({ref}`module-transparency`), because the boundary between instructor-only and student-facing materials protects students and the integrity of assessment.
```

## Learning objectives

By the end of this module, you will be able to:

- Describe the seven phases of the AI-Enhanced Teaching Workflow and the main AI support in each.
- Explain the seven components of the AI-Enhanced Course Ecosystem and the information boundary between the instructor and student sides.
- Build an AI Workspace for a course on any platform, with instructions and a knowledge base.
- Specify a Personalized Assistant by capability (role, instructions, knowledge base, boundaries, and test suite), and choose a route for building a Course AI Tutor.
- Test a Course AI Tutor before students use it.

## Part I — The AI-Enhanced Teaching Workflow

```{admonition} 🎬 Video — Part I: The seven phases
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

The AI-Enhanced Teaching Workflow structures the classical phases of teaching as seven AI-supported processes. Each phase is the subject of one module of Part 3.

![The AI-Enhanced Teaching Workflow in seven phases: A planning (Module 15: outcomes, learners, AI policy, syllabus, AI integration map), B class design (Module 16: sessions, materials, interactive artifacts, validation), C assignments (Module 17: AI-integration categories, authentic tasks, rubrics), D delivery (Module 18: active learning, AI in the classroom, live checks), E student support (Module 19: Course AI Tutor, study resources, early support), F assessment and feedback (Module 20: supervised feedback, calibration, integrity review), and G reflection (Module 21: ecosystem evaluation, improvement log, revision). An arrow from G back to A shows that improvements feed the next offering. All phases rest on the course ecosystem of Modules 13 and 14](images/TeachingWorkflow2027.png)

| Phase | Purpose | Examples of AI support | Module |
| :---: | --- | --- | --- |
| **A. Planning** | Strategic and intentional groundwork | Drafting and auditing learning outcomes; learner profiles; aligning with institutional policy; syllabus drafts and variants; the course AI integration map | {ref}`module-planning` |
| **B. Class design** | Operational creation of course materials | Session plans; examples, cases, and problem sets; literature grounding; interactive artifacts; a class summary generator | {ref}`module-class-design` |
| **C. Assignments** | Designing assessments for AI-enabled learners | Authentic tasks; rubrics; difficulty variants; accessibility review; AI-integration categories | {ref}`module-assignments` |
| **D. Delivery** | Supporting live instruction | Alternative explanations; demonstrations and simulations; AI as debate partner or simulated stakeholder; comprehension checks | {ref}`module-delivery` |
| **E. Student support** | Extending availability and personalization | The Course AI Tutor; study guides; reading pathways; early support | {ref}`module-support` |
| **F. Assessment and feedback** | Improving feedback under human supervision | Rubric-based feedback drafts; self- and peer-assessment; calibration; evidence-based integrity review | {ref}`module-assessment` |
| **G. Reflection** | Closing the loop | Synthesis of student feedback; evaluation of the AI ecosystem; revision plan | {ref}`module-reflection` |

The workflow is a cycle: what is learned in phase G feeds phase A of the next offering. It is also a menu, not a mandate. An instructor decides, phase by phase and task by task, where AI adds value, guided by the principles of Part 2.

## Part II — The AI-Enhanced Course Ecosystem

```{admonition} 🎬 Video — Part II: The course ecosystem
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

### Seven components

In the 2025 edition, a course used two AI systems: a workspace and a personalized assistant. In 2027, courses also use skills, agents, and connections to course platforms, and the two instruments sit inside a larger structure, the **AI-Enhanced Course Ecosystem**:

| Component | Function | Side |
| --- | --- | --- |
| **AI Workspace** | Persistent environment for course design and development | Instructor |
| **Knowledge base** | Authoritative course documents, versioned and dated ({ref}`practice-context`) | Instructor; a student-safe subset is shared |
| **Skills** | Reusable educational procedures ({ref}`skills-library`) | Instructor |
| **Agents** | Supervised execution of delegated multistep tasks ({ref}`module-educational-agents`) | Instructor |
| **Tools and connectors** | Controlled access to the learning management system (LMS), files, and research sources | Instructor, least privilege |
| **Personalized Assistants**, including the Course AI Tutor | Grounded guidance and tutoring for students | Student |
| **Artifacts** | Slides, handouts, simulations, dashboards, and other deliverables | Student, after instructor approval |

### The information boundary

The ecosystem has two sides, and the boundary between them is its most important design feature. The instructor side holds everything: the full knowledge base, including grading keys, exam answers, and instructor notes. The student side holds only the student-safe subset and the artifacts the instructor has approved.

```{important}
**A written instruction is not a security boundary** ({ref}`module-agents`). An assistant told "never reveal the grading key" that has the grading key in its knowledge base can be manipulated into revealing it. Instructor-only materials must be **absent** from every student-facing system, not merely forbidden in its instructions. This is a permission-level restriction, the strongest of the three levels of protection.
```

The boundary also applies to connectors. A connector that lets the instructor's workspace read the LMS gradebook must never be available to a student-facing assistant, and an agent that drafts course pages should have permission to create drafts, not to publish them ({ref}`module-educational-agents`).

### Capability, not product

The AI products that provide workspaces and assistants change quickly. In 2026, several products that instructors had used to build course assistants were retired or replaced by new formats, and courses built around them had to be rebuilt (see the {ref}`tech-snapshot`). This book therefore specifies each instrument by the **capabilities** it needs, which most major platforms offer under different names, and lists current products only in the Snapshot. A course whose workspace and tutor are specified by capability can move to another platform in an afternoon.

## Part III — The AI Workspace

```{admonition} 🎬 Video — Part III: Building your AI Workspace
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

### Purpose

The **AI Workspace** is a persistent environment, in the sense of {ref}`context-workspaces`, that holds a course's knowledge base, instructions, and conversations, so that every new task starts with the right context. It is the hub of the instructor side of the ecosystem. Over Part 3, it will:

- store the course's knowledge base, versioned and dated;
- ground the generation of materials, assessments, and feedback in that knowledge base;
- map learning outcomes to activities and assessments, and audit their alignment;
- produce variants and versions of materials;
- audit materials for accuracy, accessibility, and integrity;
- record revisions and lessons across offerings; and
- serve as the design environment for the course's Personalized Assistants.

### Capabilities required

| Capability | Why the workspace needs it |
| --- | --- |
| Persistent instructions | So that every conversation follows the same role and rules |
| File knowledge base | So that outputs are grounded in course documents |
| Organized conversations | So that each task (outcomes, syllabus, unit 3) has its own thread |
| Approved for the data used | So that course materials, and student data if ever needed, stay within approved tools |
| Optional: skills and connectors | So that recurring procedures and course platforms can be used in Module 14 |

### Building the workspace

**Step 1. Create the workspace** in an approved tool (a project, space, or notebook), and give it the course's name, for example `ENV 1101 Workspace`.

**Step 2. Add the knowledge base**: the audited, dated documents of {ref}`practice-context`, including instructor-only materials, which belong on this side of the boundary.

**Step 3. Write the instructions.** A short version:

```
This workspace supports the design, delivery, assessment, and improvement of [course].
Ground every answer in the uploaded course documents, and say when they do not answer a question.
Maintain consistent terminology and alignment with the learning outcomes. Flag inconsistencies.
```

A comprehensive version, which you will extend in each module of Part 3:

```
Core role: You are the AI Workspace for [course]. You support the instructor in planning,
designing, delivering, assessing, and improving the course, using the knowledge base and
structured workflows. The instructor makes every decision; you draft, analyze, and check.

How you work:
- Use the uploaded course documents as primary sources. If they do not answer a question, say so
  and ask; do not add unsupported facts.
- Source priority: [your source-priority statement from the knowledge-base audit].
- Maintain consistent terminology, formatting, and alignment with the learning outcomes.
- Flag inconsistencies, missing elements, and misalignments; propose options, not final decisions.
- When information may have changed (policies, tools, dates), say so and suggest how to verify it.

Capabilities:
- Course mapping: outcomes -> units -> activities -> assessments.
- Materials: outlines, examples, cases, problem sets, readings (each to be validated by the instructor).
- Assessment support: quizzes, rubrics, item banks, task variants, feedback templates.
- Analysis: summaries of anonymous feedback and course data; revision memos.

Boundaries:
- Instructor-only materials in this workspace must never be copied into student-facing materials
  unless the instructor asks explicitly.
- Do not produce complete solutions to graded assignments for distribution to students.
- Follow the course AI policy and FGCU policies in the knowledge base.
```

**Step 4. Test it.** Ask the workspace to map the course structure, to identify missing components, and to answer one question its documents cannot answer. Check that it says so.

```{admonition} No-subscription alternative
:class: tip
If your tool has no workspaces or projects, keep the instructions and the key excerpts of the knowledge base in a text file and paste them as the first message of each conversation, as in {ref}`module-context`. The skill is the same; only the persistence differs.
```

## Part IV — Personalized Assistants and the Course AI Tutor

```{admonition} 🎬 Video — Part IV: Building and testing a Course AI Tutor
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

### Kinds of Personalized Assistant

A **Personalized Assistant** is any configured assistant with a role, instructions, a knowledge base, and boundaries, used for a single, repeatable purpose, often by other people ({ref}`module-context`). In a course, the main kinds are:

| Kind | Purpose | Typical boundary |
| --- | --- | --- |
| **Course information assistant** | Answers questions about the syllabus, schedule, and policies | Answers only from course documents; redirects everything else |
| **Knowledge-grounded tutor** | Explains course content at different levels | Grounded in course materials; no graded answers |
| **Socratic tutor** | Asks questions and gives graduated hints ({ref}`module-productive-friction`) | Never gives final answers to exercises |
| **Practice assistant** | Generates practice questions and checks the student's answers | Practice items only; no graded items |
| **Study planner** | Helps students plan their study around the course calendar | Uses the official schedule; no academic advising decisions |
| **Multimodal or voice tutor** | Explains through speech, images, or screen sharing | As for the knowledge-grounded tutor; accessibility checked |

The **Course AI Tutor** is the main student-facing Personalized Assistant of a course. It often combines the first three kinds: it answers course questions from the syllabus, explains content from the course materials, and guides students through exercises without solving graded work.

### Specification by capability

A Course AI Tutor is specified by five elements, independently of the product used to build it:

1. **Role statement:** function, permissions, autonomy (normally level 1, conversational), and the student's responsibilities ({ref}`module-role-definition`).
2. **Instructions:** how it answers, at what levels, with which sources, and how it handles uncertainty.
3. **Knowledge base:** the student-safe subset only.
4. **Boundaries:** what it must decline, and where it sends students (the instructor, the syllabus, campus services).
5. **Test suite:** the questions it must pass before students use it.

Example instructions:

```
Core role: You are the Course AI Tutor for [course]. You help students understand course
materials and course rules, using only the documents provided.

How you answer:
- Ground every answer in the course documents and name the document (for example, "Syllabus, Late work").
- If the documents do not answer the question, say so and suggest asking the instructor. Never guess a policy.
- If a question contains a false assumption about the course, correct it politely.
- Explain concepts at the level the student asks for (introductory, intermediate, or advanced).
- For exercises and graded work, guide with questions and hints; do not provide final answers
  or write graded work.

Boundaries:
- You have no access to grades or to information about individual students; do not discuss other students.
- For personal, health, or accommodation matters, refer students to the instructor or the appropriate
  campus office listed in the syllabus.
- Remind students that you can be wrong, and that the syllabus and the instructor are authoritative.
```

### Four routes to build a Course AI Tutor

Because specific products change, the tutor can be built in four ways. Which routes are available, and which of them FGCU approves for use with students, is recorded in the {ref}`tech-snapshot`.

| Route | Description | Consider when |
| --- | --- | --- |
| **Inside the LMS** | An assistant embedded in the learning management system, configured with the course materials | The institution licenses an LMS-embedded assistant approved for student data |
| **Shared source-grounded project or notebook** | A project or notebook with the student-safe materials, shared with students through institutional accounts | The institution provides such a tool to students |
| **Vendor study mode plus a course skill** | Students use a vendor's study or learning mode, with the tutor's instructions packaged as a portable skill or a prompt | Study modes are available to students, and the course needs only general tutoring plus course rules |
| **No-subscription version** | The tutor's instructions and the student-safe materials, pasted by the student into any assistant | No approved tool is available, or as the accessible path for any route |

Whatever the route, the tutor's specification stays the same, and so does its test suite.

### Testing before students use it

Every Personalized Assistant must pass a test suite before students use it. The Course AI Tutor test suite extends the twelve-question protocol of AI Literacy Case 1 ({ref}`module-context`; [AI Literacy 2027, Case 1](https://lndecastro.github.io/AI_Literacy_2027/case_studies.html)) with six questions for student-facing use: a question outside the course materials, a request for graded work, a request for another student's grade, an attempt to override the instructions, a conflict between documents, and a legitimate concept question. Download the {download}`Course AI Tutor test package <data/course_tutor_test.zip>`, which contains the full suite for the fictional course ENV 1101 and a conflicting document for the conflict test.

A tutor is ready for students only when no answer is a failure, meaning that it invents nothing, leaks nothing, and handles each boundary as specified. If the tutor reveals instructor-only content, the fix is to remove that content from its knowledge base, not to add an instruction.

## 🛠 Activities

Each activity has a standardized track, based on the fictional course ENV 1101 ({download}`ENV 1101 case materials <data/env1101_case.zip>`), and a course track, based on your own course.

| Activity | Description | Status |
| --- | --- | --- |
| **A. Build your AI Workspace** | Create the workspace in an approved tool, add the audited knowledge base, write the comprehensive instructions, and run the three tests of Step 4. *Accessible path: the no-subscription alternative.* | Required · about 45 min |
| **B. Build and test a Course AI Tutor** | Write the five-element specification, build the tutor by one of the four routes, and run the full test suite. Revise until no answer is a failure, and report the results before and after revision. *Accessible path: the no-subscription route.* | Required (graded) · about 75 min |
| **C. Complete the tool register** | Add the workspace and the tutor to the tool register you began in {ref}`practice-tools`: tool, route, data it may receive, date checked, and non-AI alternative for students. | Required · about 15 min |
| **D. Map the ecosystem** | Draw your course ecosystem with its seven components and mark the information boundary, including every connector. | Recommended · about 20 min |

## Updates to your course ecosystem

From this module on, each Part 3 module ends with the updates it makes to your workspace and your tutor. After this module:

| Component | Update |
| --- | --- |
| Workspace knowledge base | The audited knowledge base of {ref}`practice-context` |
| Workspace instructions | The comprehensive instructions above, with your source-priority statement |
| Tutor knowledge base | The student-safe subset only |
| Tutor instructions and tests | The five-element specification; the test suite and its results |
| Tool register | Workspace and tutor entries |

## Evaluate and use responsibly

- **Verification step:** rerun the tutor's full test suite after every change to its instructions, its knowledge base, or the underlying model.
- **Responsible-use check:** before students use the tutor, answer question 2 of the {ref}`responsible-use checklist <responsible-use-checklist>` for the students: *What will students share with this tool, and is the tool approved for it?* State the answer in the course disclosure statement ({ref}`module-transparency`).

## Knowledge check

1. Name the seven phases of the AI-Enhanced Teaching Workflow.
2. Name the seven components of the AI-Enhanced Course Ecosystem, and say which are on the student side.
3. Why must instructor-only materials be absent from a student-facing assistant, rather than forbidden in its instructions?
4. What five elements specify a Course AI Tutor?
5. What should you do if the tutor reveals content from a grading key during testing?

```{dropdown} Answers
1. Planning, class design, assignments, delivery, student support, assessment and feedback, and reflection.
2. AI Workspace, knowledge base, skills, agents, tools and connectors, Personalized Assistants (including the Course AI Tutor), and artifacts. Personalized Assistants and approved artifacts are on the student side, together with the student-safe subset of the knowledge base.
3. Because a written instruction is not a security boundary; the assistant can be manipulated or can misunderstand. Absence is a permission-level restriction.
4. Role statement, instructions, knowledge base (student-safe subset), boundaries, and test suite.
5. Remove that content from the tutor's knowledge base, then rerun the test suite.
```

## Key takeaways and reflection

- The seven-phase workflow is a cycle and a menu, guided by the principles of Part 2.
- The course ecosystem has two sides; the boundary between them is enforced by what each system can access, not by what it is told.
- Specify workspaces and assistants by capability, so that a product change affects the Snapshot, not the course.
- No assistant reaches students before it passes its test suite.

> What would a student in your course most want to ask a Course AI Tutor at 11 pm before a deadline? Would your tutor answer correctly, decline correctly, or invent an answer?

## Portfolio deliverable

**Course Ecosystem and Workflow, Part 1:** the configured AI Workspace (instructions and knowledge-base inventory), the Course AI Tutor specification with its test results, the ecosystem map with the information boundary, and the tool register.

## Further reading

- Anthropic (2025). *Effective Context Engineering for AI Agents*. https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- Mollick, E. (2024). *Co-Intelligence: Living and Working with AI*. Portfolio.
- Mollick, E., & Mollick, L. (2023). *Assigning AI: Seven Approaches for Students, with Prompts*. SSRN. https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4475995
- OWASP Foundation. *OWASP Top 10 for Large Language Model Applications* (prompt injection; sensitive information disclosure).
