(practice-context)=
# TwAI Practice: A Course Knowledge Base

*Last reviewed: December 2026 · Applies {ref}`module-context`*

Every AI system that supports a course, from the instructor's workspace to the students' Course AI Tutor, answers from the documents it is given. The **course knowledge base** is that set of documents: the authoritative, dated sources from which AI systems in a course are allowed to answer. {ref}`module-context` showed that better context is not more context, and that irrelevant, conflicting, outdated, incomplete, oversized, or malicious context can make answers worse. This page applies those ideas to the most common knowledge base in teaching, the materials of a course.

## Learning objectives

By the end of this page, you will be able to:

- Select, date, and version the documents of a course knowledge base.
- Divide the knowledge base into an instructor-only set and a student-safe subset.
- Diagnose conflicts and outdated material in course documents before an AI system uses them.

## What a course knowledge base contains

| Layer | Examples | Who may see it |
| --- | --- | --- |
| **Course rules** | Syllabus, schedule, grading and late policies, AI-use policy | Instructor and students |
| **Learning materials** | Slides, notes, readings you may share, worked examples | Instructor and students |
| **Assignment materials** | Assignment prompts, student-facing rubrics | Instructor and students |
| **Instructor-only materials** | Grading keys, exam answers, rubric anchors, instructor notes, item banks | Instructor only |
| **Institutional sources** | FGCU policies, the student code of conduct, accessibility services information | Instructor and students, linked to the official page |

The **student-safe subset** is everything in the first three layers and the links in the last one. The instructor-only layer is excluded from any system that students can reach. Following {ref}`module-agents`, this exclusion must be enforced by keeping the files out of the student-facing system (a permission-level restriction), not by instructing the system not to reveal them.

## Four rules for a reliable knowledge base

1. **One current version of each document.** Remove superseded syllabi and policies. If two versions must coexist, label them and state which takes priority.
2. **Date every document.** Put the term and the date of the last revision in the file name or the first line, for example `syllabus_ENV1101_Spring2027_2027-01-05.pdf`.
3. **Link institutional policies; do not copy them.** A copied policy becomes outdated without warning. Link the official page and record when you last checked it.
4. **State source priorities.** For example: "If the syllabus and the FAQ disagree, follow the syllabus and tell the student to confirm with the instructor."

## 🛠 Activity: audit a course knowledge base

*Required · about 40 minutes*

1. Assemble the knowledge base for one course, sorted into the five layers above. Mark the student-safe subset.
2. Check each document against the four rules. List every conflict, outdated item, and missing document you find.
3. Write the source-priority statement you will use in your workspace and in your Course AI Tutor.
4. Ask an AI assistant three questions that the student-safe subset should answer and one that it should not, using only that subset as context. Record whether each answer was correct, correctly declined, or invented.

**Standardized track:** use the {download}`context exercise files <data/context_exercise.zip>` of {ref}`module-context` (a fictional student services office with a current policy, an outdated one, a conflicting FAQ, and an unrelated document), together with the {download}`ENV 1101 case materials <data/env1101_case.zip>`. **Course track:** use the public materials of your own course; do not include student work or records.

*Accessible path: paste the documents into any free chat assistant.*

## Portfolio deliverable

The audited knowledge base, its student-safe subset, and the source-priority statement are the foundation of the **AI Workspace** and the **Course AI Tutor** you build in {ref}`module-framework`.
