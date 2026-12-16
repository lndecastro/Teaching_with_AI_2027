(tech-snapshot)=
# Educational Technology Snapshot

*Last reviewed: December 16, 2026 · Reviewed every term*

The Educational Technology Snapshot is the part of this book that names products. The modules teach capabilities, such as a source-grounded assistant, a study mode, or an agent that acts in the learning management system (LMS), because capabilities last longer than the products that provide them. This page records which products provide each capability at the time of review, what changed recently, and what is known about their approval for use at FGCU. General-purpose AI platforms (ChatGPT, Claude, Gemini, Copilot, and others) are described in the AI Literacy [Landscape Snapshot](https://lndecastro.github.io/AI_Literacy_2027/landscape_snapshot.html); this page covers only their features that matter for teaching.

```{admonition} How to read this page
:class: important
Every row was checked against the provider's own documentation or announcement on the date shown at the top of the page, and each fact links to its source. Products, plans, and dates change often, sometimes within weeks; when a row and the provider's current page disagree, the provider's page is right. **Availability is not approval.** A product that exists, or that your personal account can use, is not thereby approved by FGCU for course materials or student data.
```

## 1. Approval status at FGCU

FGCU's [AI Guidance](https://www.fgcu.edu/generalcounsel/ai-guidance), published by the Office of the General Counsel, sets three rules that apply to every tool on this page:

1. **Prohibited information.** FERPA-protected records, such as student grades, are among the kinds of information that must not be entered into AI tools, together with identification numbers, medical, financial, and financial aid information, passwords, and employee records. The guidance states that this applies even if sensitive parts are hidden or removed, or if the tool claims to be "safe" or a "closed system."
2. **Permitted information.** Routine content without sensitive information, public FGCU web content, news releases, handbooks, and course catalogs may be entered.
3. **Approval of tools.** AI tools for work are requested through the proper channels, and purchases are reviewed by Information Technology Services (ITS).

The guidance does not list approved tools, and it carries no date. The status of each tool for course use is therefore recorded below as **to be confirmed** until ITS or the Provost's office confirms it in writing. Facilitators update this table, and the matching Canvas page, before each offering.

| Tool or capability | Course materials you own | Student-facing use | Student records | Source of status |
| --- | --- | --- | --- | --- |
| Canvas (FGCU's LMS), including its AI features | To be confirmed | To be confirmed | To be confirmed | ITS, before each offering |
| Institutional AI assistant accounts (if licensed) | To be confirmed | To be confirmed | To be confirmed | ITS, before each offering |
| Consumer AI accounts (personal Free or paid plans) | Public and own materials only | Not required of students; offer an alternative | **Not allowed** | FGCU AI Guidance |

```{note}
Program facilitators: replace "to be confirmed" with the written status and the date it was confirmed. Do not infer approval from the fact that a tool is available through an FGCU sign-in.
```

## 2. What changed in 2026

Three changes in 2026 affect the instruments of this book ({ref}`module-framework`, {ref}`module-educational-agents`):

| Change | What happened | Consequence for courses | Source |
| --- | --- | --- | --- |
| **Custom GPTs retired** | OpenAI scheduled custom GPTs to stop running on **December 11, 2026**, and recommends *plugins*, which combine reusable instructions (as a skill) with connected apps. New custom GPT creation ended on September 25, 2026, in the planned Enterprise timeline. Custom actions, conversation starters, and the selected model do not transfer. | A Course Personalized Assistant built as a custom GPT must be rebuilt, retested with the full test suite, and its sharing settings reviewed | [OpenAI Help Center: Custom GPT retirement and migration FAQ](https://help.openai.com/en/articles/20001519-custom-gpt-retirement-and-migration-faq) |
| **Gems replaced by skills in Gemini** | Google announced on September 30, 2026 that skills replace Gems. For personal accounts aged 18 or older, Gems became read-only on November 17, 2026 and are removed on December 17, 2026. Workspace business, enterprise, and nonprofit accounts follow in March 2027, and **Workspace for Education accounts in June 2027**. Gems migrate to skills automatically; some file types (for example, archives, audio, video, and legacy Office formats) do not carry over, and some tools, such as Guided Learning, do not yet work with skills. | Download Gem knowledge files before the transition, then retest the migrated skill | [Google blog, September 30, 2026](https://blog.google/products-and-platforms/products/gemini/automate-tasks-with-skills/); [Gemini Apps Help: transition from Gems to skills](https://support.google.com/gemini/answer/18560919?hl=en) |
| **Agents in the LMS** | Instructure introduced the IgniteAI Agent for Canvas in 2026, which performs multi-step Canvas tasks from a natural-language request. It is turned on by administrators as a feature option and was first available in the United States and to Latin American customers hosted in the United States; free use was announced through June 30, 2026 in the United States, with pricing to follow. An Instructure staff member stated that the agent asks before completing each action, and a user reported that it removed HTML content from assignments. | Use it only if FGCU enables and approves it; approve actions one by one, and test new workflows on a copy of the course | [Instructure Community: Feature overview, IgniteAI Agent for Canvas](https://community.instructure.com/en/discussion/664514/feature-overview-igniteai-agent-for-canvas) |

## 3. Study and learning modes

A study or learning mode is a setting of a general-purpose assistant that guides a learner with questions, hints, and checks for understanding instead of complete answers ({ref}`module-support`, {ref}`module-productive-friction`). These modes are general: they do not know your course unless the student provides its materials, and they do not enforce your course's rules.

| Mode | Provider | What it does | Notes | Source |
| --- | --- | --- | --- | --- |
| Study mode | OpenAI (ChatGPT) | Step-by-step guidance with guiding questions, hints, knowledge checks, and feedback, adjusted to the learner's level | Launched July 29, 2025 for logged-in Free, Plus, Pro, and Team users, with ChatGPT Edu announced to follow | [OpenAI, July 29, 2025](https://openai.com/index/chatgpt-study-mode/) |
| Learning style | Anthropic (Claude) | A Socratic style that asks questions and gives step-by-step guidance instead of direct answers | Introduced with Claude for Education in April 2025 and extended to Claude.ai users in August 2025, selected from the style menu | [Anthropic, Claude for Education](https://www.anthropic.com/news/introducing-claude-for-education); [Tom's Guide, August 14, 2025](https://www.tomsguide.com/ai/claudes-new-learning-modes-take-on-chatgpts-study-mode-heres-what-they-do) |
| Guided Learning | Google (Gemini) | Probing questions, problems broken into steps, and images, diagrams, videos, and quizzes | Launched August 6, 2025; educators can share Guided Learning links in Google Classroom; not yet available inside Gemini skills (see Section 2) | [Google blog, August 6, 2025](https://blog.google/outreach-initiatives/education/guided-learning/) |

Before recommending a mode to students, confirm that it is available on the accounts they actually have, try it on two questions from your course, and tell students what it can and cannot do.

## 4. Skills and instruction files

A **skill** is a folder that packages the instructions, templates, and resources for one task, so that an AI system can load it when the task comes up ({ref}`module-educational-agents`, {ref}`skills-library`).

- **Agent Skills open format.** In the [Agent Skills](https://agentskills.io/home) format, a skill is a folder with a `SKILL.md` file that contains, at minimum, a `name` and a `description`, followed by instructions; it may also contain scripts, references, and templates. Agents read only the name and description until a task matches, and then load the full instructions. The format was developed by Anthropic and, on October 22, 2026, donated to the Agentic AI Foundation under the Linux Foundation; Anthropic's announcement states that more than 70 agent platforms have integrated it, naming ChatGPT, Cursor, GitHub Copilot, and VS Code ([Anthropic, October 22, 2026](https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation)).
- **Gemini skills.** Skills in the Gemini app are saved, reusable instructions that can include reference files and are invoked with "/" and the skill's name. Google's announcement does not say whether they follow the Agent Skills format; treat a skill written for one platform as needing a test on the other ([Google blog, September 30, 2026](https://blog.google/products-and-platforms/products/gemini/automate-tasks-with-skills/)).
- **ChatGPT plugins.** In OpenAI's migration, the instructions of a custom GPT become a skill inside a plugin ([OpenAI Help Center](https://help.openai.com/en/articles/20001519-custom-gpt-retirement-and-migration-faq)).
- **Project instruction files.** Files such as [`AGENTS.md`](https://agents.md/) give coding and document agents standing instructions for a project; see the AI Literacy Landscape Snapshot.

Because the skills of the {ref}`skills-library` are plain-text folders, they can be read by a person, pasted into any assistant as a prompt, or installed in a platform that supports skills. That portability is the reason this book uses them.

## 5. Source-grounded notebooks and projects

Source-grounded tools answer from a set of documents that the user provides, and cite them. They are one of the four routes to a Course AI Tutor ({ref}`module-framework`).

| Tool | Provider | Relevance for teaching | Source |
| --- | --- | --- | --- |
| NotebookLM | Google | Notebooks grounded in uploaded sources; Google reported in 2026 expanded capabilities for Education Plus and the Teaching and Learning add-on, and personal class notebooks for students in Google Classroom | [Workspace Updates, April 2026](https://workspaceupdates.googleblog.com/2026/04/expanded-notebooklm-capabilities-for-Education-Plus-and-Teaching-and-Learning-add-on-customers.html); [Workspace Updates, April 27, 2026](https://workspaceupdates.googleblog.com/2026/04/students-can-now-create-personal-class-notebooks-with-NotebookLM-in-Google-Classroom.html) |
| Projects | OpenAI, Anthropic, and others | Workspaces with instructions and files; the basis of the instructor's AI Workspace | AI Literacy [Landscape Snapshot](https://lndecastro.github.io/AI_Literacy_2027/landscape_snapshot.html) |

## 6. Research, feedback, and grading tools

AI research assistants (which search and summarize scholarly literature) and AI-assisted grading and feedback tools change faster than any other category, and their claims are the hardest to verify. This snapshot therefore does not list them. Evaluate any such tool with the procedures of this book before using it in a course:

- **Research tools:** check every citation against the original source and compare coverage with a library database ({ref}`module-class-design`).
- **Feedback and grading tools:** calibrate against your own grading, review for bias, keep the human review of every comment and the human grade, and disclose the use ({ref}`module-assessment`).
- **AI detectors:** not used as evidence of misconduct in this program ({ref}`module-transparency`, {ref}`module-assessment`).

## Review log

| Date | Reviewer | Changes |
| --- | --- | --- |
| December 16, 2026 | Program team | First edition. Rows checked against the sources linked in each table; FGCU approval status pending written confirmation |
