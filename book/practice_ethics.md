(practice-ethics)=
# TwAI Practice: FERPA, Consent, and Integrity

*Last reviewed: December 2026 · Applies {ref}`module-ethics`*

The responsible-use checklist of {ref}`module-ethics` applies to everyone who uses AI. Instructors face three additional obligations, because they act on behalf of students: they hold student records, they set the rules students must follow, and they judge whether those rules were followed. This page applies the checklist to these three obligations: privacy of student records, consent and alternatives, and academic integrity.

## Learning objectives

By the end of this page, you will be able to:

- Explain when a teaching use of AI involves education records protected by FERPA, and which conditions allow an outside AI service to receive them.
- Decide, for a given teaching task, whether to use an approved tool, synthetic material, or no AI at all, within FGCU's rules.
- Offer students a non-AI alternative and obtain consent where a course activity requires sharing their work with an AI tool.
- Explain why an AI-writing detector score cannot serve as evidence in an integrity case, and name the evidence that can.

## Student records and FERPA

The **Family Educational Rights and Privacy Act (FERPA)** protects the privacy of students' **education records**, that is, records directly related to a student and maintained by the institution or by a party acting for it. Graded submissions, grades, feedback on a student's work, and messages in the course platform are typical examples. The law is in 20 U.S.C. § 1232g, and its regulations are in 34 CFR Part 99.

As a general rule, an institution may not disclose personally identifiable information from education records without the student's written consent. One exception matters most for AI tools. An outside party, such as a software vendor, may be treated as a **school official** if it (1) performs an institutional service the institution would otherwise use employees for, (2) is under the direct control of the institution with respect to the use and maintenance of the records, (3) uses the information only for the purposes of the disclosure and does not redisclose it, and (4) meets the criteria in the institution's annual FERPA notification (34 CFR § 99.31(a)(1)(i)(B); see the U.S. Department of Education's [explanation of the school official exception](https://studentprivacy.ed.gov/faq/who-school-official-under-ferpa)).

In practice, these conditions are met through an institutional contract, not by an individual instructor accepting a consumer tool's terms of service. This leads to the rule used throughout this book:

```{important}
No FERPA-protected education records, including records with identifying or sensitive information removed, are submitted to an AI system unless FGCU has explicitly approved the specific tool and use. Even then, use only the data the task requires. A consumer account, even with training turned off, is not an approved tool. When no approved tool and use exist, use synthetic material.
```

## Three ways to handle student material

| Option | When to use it | What to watch |
| --- | --- | --- |
| **Approved tool** | The task requires identifiable data (for example, feedback returned to a named student through the LMS) and FGCU has approved the tool for that data | Use only the data the task needs; follow the tool's approved scope |
| **De-identified material, only with FGCU approval** | The task needs real student work but not identities (for example, finding common misconceptions in last term's answers), **and** FGCU has explicitly approved this tool and use. Removing identifiers does not, by itself, permit sharing at FGCU (see the warning below) | Remove names, IDs, and metadata, but also details that identify a student indirectly, such as a rare personal story in a small class |
| **Synthetic material** | Practice, design, testing a tutor or a rubric, or any task that only needs realistic examples | Label it as synthetic; check that it reflects the variety of real students' work |

Even where de-identified material is permitted, anonymization is harder than it appears. In a class of 15, a reflection that mentions a student's home country, job, or illness may identify that student even without a name. When in doubt, prefer synthetic material.

```{admonition} FGCU rule: anonymizing a record does not make it shareable
:class: warning
FGCU's [AI Guidance](https://www.fgcu.edu/generalcounsel/ai-guidance), published by the Office of the General Counsel, lists FERPA-protected records, such as student grades, among the information that must not be entered into AI tools, and it states that this applies even if sensitive parts are hidden or removed, or if the tool claims to be "safe" or a "closed system." The same page explains that AI tools used for work must be approved through Information Technology Services (ITS). At FGCU, therefore, the *de-identified material* option applies only where FGCU has explicitly approved the specific tool and use. Material that is no longer a student record, such as a misconception you describe in your own words or class-level results with no individual data, is not covered by this restriction. For everything else, use synthetic material. The page carries no date: check it before each offering, and record the date you checked it.
```

## Consent and alternatives

When a course activity asks students to use an AI tool, or to have their own work processed by one, two practices protect students' choices:

1. **Approved tools first.** Prefer tools available to students through FGCU accounts, so that students do not have to create external accounts or accept consumer terms.
2. **A non-AI alternative.** Offer an equivalent path for students who cannot or prefer not to use the tool, and make clear that choosing it carries no penalty.

If you plan to process students' work with an AI tool yourself, for example to draft feedback, say so in the syllabus and explain what is shared, with which tool, and for what purpose. {ref}`module-transparency` develops this into a course disclosure statement.

## Integrity without detectors

{ref}`module-ethics` explains that AI-text detectors are unreliable as evidence of misconduct: they produce false positives, and studies have found them more likely to flag writing by non-native English speakers. Asking a general-purpose chatbot whether a text "sounds AI-generated" is no better, because the model has no reliable access to how a text was produced. An integrity concern is therefore addressed with **evidence of process**:

- drafts and version history;
- notes, sources, and an AI-use log kept by the student;
- a short conversation or oral check in which the student explains choices in the work;
- assessment designs that make the process visible, as developed in {ref}`module-hybrid-assessment` and {ref}`module-assessment`.

## 🛠 Activity: classify five teaching tasks

*Required · about 30 minutes*

For each task, apply the six-question checklist and decide which option (approved tool, de-identified material with FGCU approval, or synthetic material) fits, or whether AI should not be used at all. Justify each decision in two or three sentences.

1. Drafting individual feedback on 40 lab reports, which will be returned to students in Canvas.
2. Identifying the three most common misconceptions in last term's final exam answers.
3. Testing a new rubric before using it with students.
4. Asking an AI tool whether a student's essay was written by AI.
5. Building a summary of a student's accommodation letter so that you remember it during exams.

**Standardized track:** use the five tasks above. **Course track:** replace two of them with tasks from your own course.

*Accessible path: no AI tool is needed.*

## Portfolio deliverable

Your classification table and its justifications become the first draft of the **data-handling section** of your course AI plan ({ref}`course-portfolio`).

## Further reading

- U.S. Department of Education, Student Privacy Policy Office. [Who is a "school official" under FERPA?](https://studentprivacy.ed.gov/faq/who-school-official-under-ferpa)
- Electronic Code of Federal Regulations. *34 CFR Part 99: Family Educational Rights and Privacy*.
- Liang, W., et al. (2023). GPT detectors are biased against non-native English writers. *Patterns*, 4(7).
