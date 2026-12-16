# Teaching with AI — 2027 Edition

FGCU AI Academy · Dendritic Institute for Human-Centered AI and Data Science · Florida Gulf Coast University

Author: Leandro de Castro, Ph.D.

A Jupyter Book that prepares faculty to design, deliver, and evaluate courses in which generative and agentic AI support learning instead of replacing it. It is organized by the Dual Pillar Framework: Pedagogical Integration (seven principles) and Instrumental Augmentation (the course ecosystem and the seven phases of the teaching workflow), on a common base of AI Foundations shared with AI Literacy 2027.

**Live book:** https://lndecastro.github.io/Teaching_with_AI_2027/ (after GitHub Pages is enabled)

## Structure

| Group | Pages |
| --- | --- |
| Start Here | `intro.md`, `start_here.md` |
| Part 1 — AI Foundations (Modules 1–5) | `ai_foundations.md`; shared AI Literacy modules `ail_responsible_ai.md`, `ail_prompt_engineering.md`, `ail_context_engineering.md`, `ail_agentic_ai.md`, `ail_foundation_models_tools.md`, each followed by a TwAI Practice page (`practice_*.md`) |
| Part 2 — Pedagogical Integration (Modules 6–12) | `pedagogical_integration.md`, `role_definition.md`, `progressive_integration.md`, `productive_friction.md`, `delegation_literacy.md`, `verification_first.md`, `hybrid_assessment.md`, `transparency_accountability.md` |
| Part 3 — Instrumental Augmentation (Modules 13–21) | `twai_framework.md`, `educational_agents.md`, `planning.md`, `class_design.md`, `assignments.md`, `class_delivery.md`, `student_support.md`, `assessment_feedback.md`, `reflection_improvement.md` |
| Capstone | `course_portfolio.md` |
| Resources | `tech_snapshot.md`, `skills_library.md` |

All pages are in `book/`. Module order is set in `book/_toc.yml`.

## Build locally

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter-book build book --all -W -n --keep-going   # same strict build as the GitHub Action
```

Open `book/_build/html/index.html` in a browser.

## Publish

Every push to `main` builds the book and publishes it to GitHub Pages through `.github/workflows/deploy.yml`. GitHub Pages must be enabled once, under **Settings > Pages > Source: GitHub Actions**. Pushes to other branches and pull requests build the book without publishing. See `CONTRIBUTING.md` for editing rules.

## Maintenance scripts

- `scripts/import_ail_modules.py` re-imports the five shared AI Literacy 2027 modules and their assets, rewrites their cross-references, and records the source in `scripts/ail_import_manifest.json`. Do not edit the `ail_*.md` pages by hand.
- `scripts/build_archives.py` regenerates the downloadable ZIP files in `book/data/`.
- `scripts/make_synthetic_data.py` regenerates the synthetic early-support cohort (fixed seed).
- `scripts/draw_figures.py` redraws the Dual Pillar Framework and teaching workflow figures.

## License and data

All cases, courses, students, and data in `book/data/` created for this book are fictional or synthetic. Files imported from AI Literacy 2027 keep that book's notes on third-party documents (GAO and WHO reports, the Microsoft financial sample), which remain the property of their publishers and are included for educational use.
