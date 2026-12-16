# Launch checklist — Teaching with AI 2027

Items from the December 2026 review that cannot be completed inside the book. Keep this file
updated; record the date and the person for each completed item. Approval records themselves
stay out of this public repository.

## Before launch

| Priority | Item | Owner | Status |
| --- | --- | --- | --- |
| Critical | FERPA language and the responsible-use gate harmonized across the book (done in the book, December 16, 2026); confirm the wording with FGCU's Office of the General Counsel | Program team | Book done; confirmation pending |
| High | Portfolio submission template with minimum acceptable evidence (in the book: `book/data/portfolio_template/`); post it in Canvas in week 1 | Program team | Book done; Canvas pending |
| High | Performance-level descriptors in the capstone rubric (in the book); calibrate facilitators on two sample portfolios before the first grading cycle | Facilitators | Book done; calibration pending |
| High | Run every Required activity on its accessible path, with free tools only, and record whether it produces the evidence the template asks for (see audit notes below) | Program team | Pending |
| High | Confirm Canvas content: module pages, graded quizzes (different questions from the book's knowledge checks), video links, capstone submission page | Program team | Pending |
| High | Obtain written confirmation from ITS of which tools are approved, and for which data, and update the table in `tech_snapshot.md` | Program team with ITS | Pending |
| High | Recheck every row of the Educational Technology Snapshot and FGCU's AI Guidance page; update the review log | Program team | Pending (last checked December 16, 2026) |

## During the pilot

| Priority | Item | Measure |
| --- | --- | --- |
| Medium | Participant workload | Time logs per module and for the capstone; compare with the activity estimates (Required activities in the TwAI pages currently add up to about 33 hours, excluding the shared AIL modules, reading, and videos) |
| Medium | Facilitator grading workload | Time per portfolio and per resubmission; agreement between two facilitators on a sample |
| Medium | Equivalence of accessible paths | Compare rubric scores of operated and simulated evidence on criterion 3 |

## After the pilot and ongoing

| Priority | Item |
| --- | --- |
| Medium | Formalize Academy-wide credit and test-out rules for the shared AIL modules |
| Strategic | Version control for shared modules and skills: tag AIL releases, record the imported version in `scripts/ail_import_manifest.json`, and version each skill |
| Strategic | Scholarly publications and empirical studies from the pilot (with IRB approval where required) |

## Accessible-path audit notes (December 16, 2026)

Every Required activity in the book has an accessible path. Most can be completed with a free
chat assistant without loss of evidence. In five components, the accessible path produces
simulated evidence instead of operated evidence, and the rubric now distinguishes the two
(criterion 3):

| Activity | Accessible path | What it does not demonstrate |
| --- | --- | --- |
| Module 13, A: AI Workspace | Instructions and documents pasted at the start of each chat | A persistent, configured workspace |
| Module 13, B and Module 19, A and B: Course AI Tutor | No-subscription route (students paste instructions and materials) | A deployed tutor that students can use directly |
| Module 14, B: Two skills | Skill pasted as an instruction | Installing and invoking a skill in a platform |
| Module 14, C: Supervised unit workflow | Separate conversations, participant as checkpoint | Operating an agent that takes actions with tools |
| Module 16, C: Interactive artifact | Single-page HTML file written by a free assistant | Nothing essential; considered equivalent |

The pilot should check whether free tiers available at launch allow operated evidence for
these components, and record the result in the Educational Technology Snapshot.
