(part-pedagogical)=
# Part 2 Overview: Foundations of AI-Augmented Learning

*Last reviewed: December 2026*

Pedagogical integration is the first pillar of the {ref}`Dual Pillar Framework <dual-pillar-framework>`. It can be defined as the alignment of AI use with learning outcomes, instructional design, and assessment, so that AI strengthens the learning a course is meant to produce instead of replacing it. This overview explains why AI changes learning, introduces the concept of AI-augmented learning, and presents the seven pedagogical principles that the seven modules of Part 2 develop one by one. It ends with the pattern every Part 2 module follows.

## Why AI changes learning

Generative AI systems can now perform many tasks that used to require sustained cognitive effort from students: summarizing complex material, generating explanations, writing code, drafting essays, and analyzing data. Agentic systems go further, because they can also act: search, open documents, run analyses, fill in forms, and complete multistep tasks in a course platform or a browser ({ref}`module-agents`).

This capability changes a basic assumption of teaching. Instructors could once assume that most of the intellectual work visible in a submission reflected the student's own reasoning. When an AI system can produce the submission, that assumption no longer holds, and two consequences follow. First, many traditional tasks no longer guarantee that the learning they were designed to produce takes place. Second, the evidence instructors use to judge learning, the product, no longer shows on its own how it was produced.

Banning AI does not resolve either consequence, because the tools are available to students outside the classroom and because working with AI is now part of professional practice in most disciplines. Ignoring AI does not resolve them either. What is required is **intentional pedagogical design**: deciding, activity by activity, what students must learn to do themselves, what they may do with AI, and how both will be made visible.

### Example: a literature course

Students in a literature course have traditionally written essays that analyze a theme. With AI available, a student could generate a passable draft in seconds. Instead of banning AI, the instructor redesigns the activity:

1. Students analyze a passage and write an initial interpretation **without AI**, in class.
2. Students ask an AI system for an alternative interpretation of the same passage.
3. Students compare the two interpretations, using evidence from the text.
4. Students write a short reflection explaining which interpretation is better supported, and how the two could be combined into a stronger essay.

The learning now centers on **critical reasoning about interpretations**, which AI cannot do for the student without the student noticing, rather than on the production of text, which AI does easily.

## AI-augmented learning

**AI-augmented learning** refers to educational experiences in which students interact with AI systems in activities that instructors have designed for that purpose, while learning remains centered on human reasoning and understanding. In such environments, AI can support exploration and explanation, accelerate routine steps, and help students test ideas. Students, however, remain responsible for understanding, evaluating, and refining what AI produces, and for what they submit.

The goal is not to replace thinking with AI, but to help students learn to think, and to work, in an environment where AI is present.

### Example: a data analysis course

Students are asked to analyze a dataset. They may ask AI to write the initial code, or even to perform the whole analysis. The assignment, however, requires them to:

1. explain and justify the analysis method;
2. validate the results with an independent check;
3. interpret the findings in the context of the question; and
4. critique the AI-generated code, including one weakness they found and corrected.

The focus shifts from code generation, which AI performs, to analytical reasoning, which the assignment assesses.

### Teaching when AI can perform the task

A useful way to approach any activity is to ask four questions in order:

1. **What should students be able to do at the end, without AI?** This is the competence the course must protect.
2. **What should students be able to do with AI?** In many disciplines, this is now a learning outcome in its own right.
3. **Which parts of the task carry the learning?** These are the parts AI must not remove ({ref}`module-productive-friction`).
4. **What evidence will show that learning took place?** If the product alone cannot show it, the evidence must include the process ({ref}`module-hybrid-assessment`).

### Students' AI literacy

Instructors cannot assume that students arrive able to write a good brief, check an AI answer, or decide when disclosure is required. These are skills, and they are taught. The [AI Literacy 2027 Edition](https://lndecastro.github.io/AI_Literacy_2027/) is available to students, and a course AI policy can require or recommend specific AI Literacy modules, for example {ref}`module-ethics` before any AI use is allowed, or {ref}`module-prompting` before an AI-integrated assignment. {ref}`module-delegation-literacy` and {ref}`module-verification-first` show how to build these skills within a discipline.

## The seven pedagogical principles

Teaching with AI is guided by seven pedagogical principles. They are design guidelines, not rigid rules: each one names a decision that every AI-supported activity must make, and each one can be applied with any tool. The principles were introduced in the 2025 edition; the 2027 edition extends each of them to agentic AI.

| Module | Principle | The decision it governs | 2027 extension |
| :---: | --- | --- | --- |
| {ref}`6 <module-role-definition>` | Intentional Role Definition | What AI does in the activity, and what students do | Define the role, the permissions, and the autonomy of AI |
| {ref}`7 <module-progressive-integration>` | Progressive Integration | When, and in what order, AI is introduced | Progress from prompting to supervised delegation across a course |
| {ref}`8 <module-productive-friction>` | Productive Friction | Which effort AI must never remove | Prevent AI, including agents, from bypassing essential cognitive effort |
| {ref}`9 <module-delegation-literacy>` | Prompt and Delegation Literacy | How students learn to direct AI | Extend from prompts to context and delegation briefs |
| {ref}`10 <module-verification-first>` | Verification-First Learning | How students learn to check AI | Verify outputs, sources, actions, and processes |
| {ref}`11 <module-hybrid-assessment>` | Hybrid Assessment | How learning is assessed | Combine AI-supported work with independently demonstrated competence |
| {ref}`12 <module-transparency>` | Transparency, Ethics, and Accountability | How AI use is made visible and governed | Include disclosure, auditability, and human approval |

![The seven pedagogical principles shown as a cycle: define roles, integrate gradually, foster productive friction, develop literacy, verify results, adapt assessment, and ensure transparency, which leads back to defining roles. The principles are applied together, and each design decision can revisit earlier ones](images/AI_Integration_Pillars.png)

## How each Part 2 module is organized

Every Part 2 module is short and follows the same seven-step pattern:

1. **Definition and rationale**, with the research behind the principle.
2. **The principle extended to agentic AI.**
3. **Examples** from a STEM course, a humanities course, and a professional program.
4. **A worked case**, fully developed. All cases are fictional and use synthetic materials.
5. **An anti-pattern**: a common design that violates the principle.
6. **A design activity** on your own course (course track) or on the case (standardized track).
7. **Applied in Part 3**: where the principle is put into practice in the teaching workflow.

Each module also contributes one entry to the **Pedagogical Integration Plan**, the first half of the {ref}`capstone portfolio <course-portfolio>`.

## 🛠 Activity: rethink one learning activity

*Required · about 30 minutes*

1. Choose a learning activity you currently use in your course (course track), or the lab report of the fictional course ENV 1101 (standardized track; see `book/data/cases/1_education/` in the book's repository, or the [AI Literacy 2027 case materials](https://lndecastro.github.io/AI_Literacy_2027/case_studies.html)).
2. Describe how students could use AI, or an AI agent, to complete it.
3. Answer the four questions of *Teaching when AI can perform the task* for this activity.
4. Write a paragraph describing a redesigned activity in which AI supports thinking rather than replacing it.

*Accessible path: no AI tool is needed.*

Keep this paragraph. You will revise it as you work through the seven principles.

## Further reading

- Ambrose, S. A., Bridges, M. W., DiPietro, M., Lovett, M. C., & Norman, M. K. (2010). *How Learning Works: Seven Research-Based Principles for Smart Teaching*. Jossey-Bass.
- Biggs, J., & Tang, C. (2011). *Teaching for Quality Learning at University* (4th ed.). Open University Press.
- Holmes, W., Bialik, M., & Fadel, C. (2019). *Artificial Intelligence in Education: Promises and Implications for Teaching and Learning*. Center for Curriculum Redesign.
- Kasneci, E., et al. (2023). ChatGPT for good? On opportunities and challenges of large language models for education. *Learning and Individual Differences*, 103, 102274. https://doi.org/10.1016/j.lindif.2023.102274
- UNESCO (2023). *Guidance for Generative AI in Education and Research*. UNESCO.
