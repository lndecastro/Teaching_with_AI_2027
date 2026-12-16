# Editing guide — Teaching with AI 2027 Edition

Rules that keep the book consistent with AI Literacy 2027 (AIL) and cheap to maintain. Read before editing. Where this guide is silent, follow the AIL editing guide.

## Files and order

- Pages live in `book/`. Filenames are descriptive and carry **no module numbers** (`productive_friction.md`, not `Module_8_...md`).
- Module order is set in `book/_toc.yml`. To renumber, change `_toc.yml` and the `# Module N:` title lines. Links written as `` {ref}`module-planning` `` (with no link text) update automatically. Explicit numbers elsewhere do **not** update and must be changed by hand: the module tables in `intro.md`, the concept ownership table below, the Dual Pillar Framework and workflow figures (`scripts/draw_figures.py`), the skill files in `book/data/skills/` (which name Modules 13, 17, and 20), link texts that contain a number, and any video script that names a module number.
- Images go in `book/images/`; downloadable files in `book/data/`.
- New TwAI modules start from `templates/module_template.md`.

## Shared AI Literacy modules (Part 1)

- `book/ail_*.md` and the AIL assets are **generated** by `scripts/import_ail_modules.py` from an AIL release. Do not edit them by hand: fix the source in AIL, then re-import.
- To re-import: `python3 -I scripts/import_ail_modules.py <path to AI_Literacy_2027 checkout> --source-label "<branch or commit, date>"`. The script renumbers the titles, adds the shared-module banner, rewrites links to AIL pages that are not part of this book, copies assets, and updates `scripts/ail_import_manifest.json`. It stops on any unknown label; add new labels to its tables.
- Teacher-specific material belongs in the TwAI Practice pages (`practice_*.md`), never in the shared modules.

## Cross-references

- Every module starts with a label. Refer to other pages with `{ref}` links, never with typed numbers.
- Current TwAI labels: `intro`, `dual-pillar-framework`, `start-here`, `data-classification`, `part-foundations`, `practice-ethics`, `practice-prompting`, `practice-context`, `practice-agents`, `practice-tools`, `part-pedagogical`, `module-role-definition`, `module-progressive-integration`, `module-productive-friction`, `module-delegation-literacy`, `module-verification-first`, `module-hybrid-assessment`, `module-transparency`, `module-framework`, `module-educational-agents`, `module-planning`, `ai-integration-map`, `module-class-design`, `module-assignments`, `ai-integration-categories`, `module-delivery`, `module-support`, `module-assessment`, `module-reflection`, `course-portfolio`, `tech-snapshot`, `skills-library`.
- Shared AIL labels available in this book: `module-ethics`, `module-prompting`, `module-context`, `module-agents`, `module-tools`, `responsible-use-checklist`, and the section labels of those modules. AIL pages that are not part of this book are linked by URL.

## Content rules

- **Durable content in modules; volatile content in the Educational Technology Snapshot.** Product names, plans, dates, and approval status go in `tech_snapshot.md`. General platforms are described in the AIL Landscape Snapshot and linked, not repeated.
- **Validated content only.** Every factual claim about research cites a verifiable source; every product fact links to the provider's own page. Do not add a citation that you have not checked. Cases, courses, students, and data are fictional or synthetic and labeled as such.
- **FGCU rules first.** Data-handling guidance follows FGCU's AI Guidance (Office of the General Counsel): FERPA-protected records are not entered into AI tools, even with sensitive parts removed, unless FGCU has approved the tool and use in writing.
- **No AI detectors.** No page recommends AI-text detectors or a general-purpose assistant as evidence of misconduct.
- **Concept ownership.** Each concept is taught in full in one module and referenced elsewhere:

| Concept | Primary module |
| --- | --- |
| Ethics, privacy, accountability (general) | 1 (AIL 5) Responsible AI |
| FERPA, consent, and integrity for instructors | 1 Practice: Ethics for Instructors |
| Prompts and briefs | 2 (AIL 6) Prompt Engineering |
| Context, knowledge bases, workspaces (general) | 3 (AIL 8) Context Engineering |
| Agents, autonomy scale, delegation brief | 4 (AIL 7) Agentic AI |
| Model and platform selection | 5 (AIL 9) Foundation Models and Tools |
| The seven pedagogical principles | 6–12, one module each |
| AI Workspace, Personalized Assistant, Course AI Tutor, test suite, course ecosystem | 13 Framework |
| Educational skills, autonomy map, supervised workflows | 14 Educational Agents |
| Course AI policy, AI integration map | 15 Planning |
| Five AI integration categories, four constructs | 17 Assignments |
| Feedback calibration, bias review, integrity procedure | 20 Assessment and Feedback |
| Nine-dimension evaluation, improvement log | 21 Reflection |

- **Depth layers.** Main text = Core. 🛠 activities = Applied. `Going deeper` dropdowns = optional.
- **Responsible-use checklist.** The six questions appear only in the shared Responsible AI module. Other pages link to them.
- **Two tracks.** Every activity can be done on the standardized track (ENV 1101, synthetic materials) or the course track (the participant's own course), and every activity has an accessible path without a paid subscription.
- **Every activity is labeled** with its status and estimated time, for example `Required · about 40 min`. Graded activities are marked `Required (graded)`. In December 2026, the Required activities of the TwAI pages (excluding the shared AIL modules, reading, and videos) add up to about 33 hours; recompute after any change and validate in the pilot.
- **Part 3 modules** open with a *Pedagogical lens* note naming the principles they apply; every module ends with a *Portfolio deliverable*.
- **Writing style.** US English, serial comma, no contractions, definitional openings. Avoid generic AI phrasing (for example, *leverage*, *foster*, *seamless*, *robust* as filler, *notably*, *importantly*).
- Update the `*Last reviewed:*` line whenever a page is reviewed.
- Author name: **Leandro de Castro**; in author fields, **Leandro de Castro, Ph.D.**

## Before merging to `main`

1. The GitHub Action build must pass (it treats warnings as errors).
2. Check that new external links open.
3. Add a line to the change log in `intro.md`, and to the review log of the Snapshot if it changed.

## Downloadable archives, data, and figures

- The ZIP files in `book/data/` are generated from their folders. After changing any file in `book/data/cases/`, `book/data/course_tutor_test/`, `book/data/feedback_exercise/`, or `book/data/skills/`, run `python scripts/build_archives.py` and commit the regenerated ZIPs with the source changes. `book/data/cases/1_education/` is a copy of AIL Case 1; update it from AIL.
- `book/data/portfolio_template/portfolio_template.docx` is generated from `portfolio_template.md`: `pandoc book/data/portfolio_template/portfolio_template.md -o book/data/portfolio_template/portfolio_template.docx`. Edit the Markdown file and regenerate.
- `book/data/early_support/synthetic_env1101_cohort.csv` is generated by `scripts/make_synthetic_data.py` with a fixed seed. If you change the generator, update the README in that folder and any number quoted in `student_support.md`.
- The figures are drawn by `scripts/draw_figures.py` (requires `cairocffi` and the Inter font). Edit the text there and re-run it, rather than editing the PNGs. Give informative figures descriptive alternative text.

## Facilitator materials

Answer keys for graded quizzes, facilitator notes, and FGCU approval records are **not** stored in this public repository. Keep them in Canvas or a private repository.
