(module-productive-friction)=
# Module 8: Productive Friction

*Last reviewed: December 2026 · Video parts: 2*

Productive friction is the deliberate preservation, in AI-supported activities, of the cognitive effort that learning requires. Much of what students learn, they learn by struggling: retrieving an idea from memory, generating an answer before seeing one, finding an error, or explaining a choice. AI can remove this struggle in seconds, and with it the learning. This module explains why some difficulty is desirable, extends the principle to agents that can complete whole tasks, and shows how to design activities in which AI becomes a thinking partner rather than an answer generator.

> Guiding question: which effort in this activity must AI never remove?

## Prerequisites

{ref}`module-role-definition`; {ref}`module-progressive-integration`.

## Learning objectives

By the end of this module, you will be able to:

- Explain, with reference to research on desirable difficulties, why removing effort can reduce learning.
- Identify the effort that carries the learning in an activity.
- Design friction activities in which students analyze, correct, or justify AI's work.
- Configure an AI tutor that gives hints and asks questions instead of giving final answers, and explain the limits of that configuration.

## Part I — Definition and rationale

```{admonition} 🎬 Video — Part I: Why some difficulty is desirable
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

### Desirable difficulties

Bjork (1994) introduced the term *desirable difficulties* for conditions that make learning slower or harder in the short term but improve long-term retention and transfer. Several such conditions are well established. Retrieving information from memory strengthens it more than restudying it (Roediger and Karpicke, 2006). Generating an answer leads to better memory than reading the same answer (Slamecka and Graf, 1978). Struggling with a problem before receiving instruction can improve conceptual understanding, a phenomenon Kapur (2008) called *productive failure*. What these findings share is that the effort is not an obstacle to learning: it is part of how learning happens.

AI threatens exactly this effort. Asked for an answer, it answers; asked for an essay, it writes; asked for a solution, it solves. A student who uses AI this way experiences none of the difficulty and, often, a strong feeling of understanding. The field experiment of Bastani et al. (2025), discussed in {ref}`module-progressive-integration`, shows the consequence: practice performance improved, but learning, measured without AI, did not. The version of the tool that gave hints instead of answers largely avoided the harm. Friction, designed into the tool and the task, made the difference.

### What productive friction is, and is not

Productive friction is effort that carries learning. It is not difficulty for its own sake, and it does not mean banning AI. Friction is *unproductive* when it carries no learning, for example retyping data, struggling with an inaccessible interface, or searching for a document that should have been linked. AI can and should remove unproductive friction. The design question is to tell the two apart.

Productive friction usually takes one of five forms:

1. **Generate first:** students produce their own answer, plan, or interpretation before seeing AI's.
2. **Find the flaw:** students analyze an AI output that contains an error, a weak argument, or a missing step.
3. **Justify:** students explain why they accepted, changed, or rejected each part of AI's contribution.
4. **Hints, not answers:** AI asks questions and gives graduated hints, and the student does the reasoning.
5. **Transfer without AI:** students apply what they practiced with AI to a new problem, without AI.

## Part II — Friction when AI can act

```{admonition} 🎬 Video — Part II: Friction for agentic AI
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

### Extending the principle to agentic AI

A chatbot removes effort one answer at a time. An agent can remove a whole task: it can research a topic, draft and format a report, run an analysis, or complete an online activity with little or no student involvement. Friction must therefore be designed at the level of the **task**, not only of the answer. Three design consequences follow:

- **Put the essential effort where an agent cannot do it for the student:** in class, in conversation, in a decision the student must explain, or in a step that depends on the student's own data or experience.
- **Make the student the supervisor, not the spectator.** When an agent does part of a task, the student's work becomes writing the brief, checking the result, and deciding what to accept. That supervision is itself productive friction ({ref}`module-delegation-literacy`).
- **Do not rely on instructions alone.** Telling students "do not let an agent complete this" is a discursive rule. Friction that matters must be built into the structure of the task ({ref}`module-hybrid-assessment`).

### Examples across disciplines

**STEM: calculus.** Students receive an AI-generated solution to an optimization problem that contains one wrong step (a derivative sign error). They must find the step, correct it, and explain why the original answer looked plausible. Then they solve a similar problem in class without AI.

**Humanities: philosophy.** Students write a one-page argument for a position *before* using AI. They then ask AI for the strongest objection to their argument and write a reply. They are assessed on the quality of the reply, which requires them to engage with the objection rather than adopt it.

**Professional program: business finance.** Students build a simple valuation model by hand for a synthetic company. AI then reviews the model and suggests changes. Students accept or reject each suggestion in a change log, with a reason, and present the final model in a short oral briefing.

## Part III — Worked case: pharmacology dosage calculations

*This case is fictional. The course, people, and materials are synthetic and were created for teaching. The numbers are illustrative calculation practice, not clinical guidance.*

**Situation.** Dr. S. Patel teaches *NUR 3145 Pharmacology for Nursing* at Mangrove University (fictional). Dosage calculation is a safety-critical skill: an error can harm a patient. Students had started to check homework answers with AI chat tools. Homework accuracy was high, but in the proctored calculation test several students could not set up weight-based calculations, and some reported that they had "checked" their homework by asking AI to solve it.

**Redesign.** Dr. Patel kept AI in the course but moved the effort back to the students in two ways.

*1. Find the flaw.* Each week, students receive a worked AI solution with one planted error. For example:

> *Order:* 25 mg/kg/day of an oral suspension, divided every 8 hours, for a 20 kg child. *Available:* 250 mg per 5 mL.
> *AI solution:* daily dose = 25 × 20 = 500 mg; dose per administration = 500 ÷ 2 = 250 mg; volume = 250 mg ÷ (250 mg/5 mL) = 5 mL.

Students must find the error (an every-8-hours schedule means three doses a day, so each dose is 500 ÷ 3 ≈ 166.7 mg, or about 3.3 mL), correct it, and write one sentence on how they would have caught it at the bedside, for example by checking the number of doses against the schedule. The planted errors vary from week to week: units, conversions, schedules, and concentrations.

*2. A tutor that gives hints.* The course's AI tutor ({ref}`module-support`) is configured to guide rather than solve:

```
You are a dosage-calculation tutor for nursing students.
Never give the final answer to a calculation. Instead:
1. Ask the student to state what is ordered, what is available, and what is asked.
2. If the student is stuck, give one hint at a time, starting with the general method.
3. When the student proposes an answer, ask them to check units and the number of doses per day.
4. If the student asks for the answer directly, explain that working it out is how this skill is learned,
   and offer the next hint.
```

**Limits.** The tutor's instructions make answer-giving less likely, but they are not a security boundary ({ref}`module-agents`): a determined student can find a general-purpose tool that will give the answer. The proctored test, without AI, is therefore what secures the competence. The friction activities prepare students for it; the test confirms it.

**Result.** Students now spend their homework time on the reasoning the test requires: setting up the calculation, checking units, and spotting implausible results. Finding planted errors also trains a professional habit, the independent double check, that nurses apply to every medication calculation.

## Part IV — Anti-pattern: a tutor that hands out final answers

The most common violation of this principle is a course assistant configured, or left by default, to answer every question fully: it solves homework problems, writes the paragraph, and fixes the code. Students experience it as helpful, and it is, in the short term. In the long term it is the "crutch" effect that Bastani et al. (2025) observed. The fix has two parts: configure the assistant to ask, hint, and check rather than solve, and place the essential effort in tasks where the assistant cannot substitute for the student.

## 🛠 Activity: design two friction activities

*Required · about 45 minutes*

1. Choose one activity in your course (course track) or the ENV 1101 lab report (standardized track; {download}`ENV 1101 case materials <data/env1101_case.zip>`).
2. Identify the effort that carries the learning, and the effort that is unproductive and could be removed by AI.
3. Design two friction activities using two different forms from Part I (for example, *find the flaw* and *hints, not answers*).
4. For the *find the flaw* activity, prepare the AI output with a planted error, and check that the error is subtle enough to require the target skill but clear enough to be found.
5. **Direct path:** write the instructions for a hint-giving tutor and test them with three requests for the final answer. Record what the tutor did. **Accessible path:** paste the instructions into any free chat assistant and run the same test.

## Applied in Part 3

| Module | How this principle is applied |
| --- | --- |
| {ref}`module-delivery` | Live activities in which AI is a Socratic questioner or a source of flawed solutions to critique |
| {ref}`module-support` | The Course AI Tutor gives hints and explanations, not answers to graded work |

## Evaluate and use responsibly

- **Verification step:** before using a planted-error activity, solve it yourself without AI and confirm that exactly one error is present and that the correct answer is right.
- **Responsible-use check:** a tutor that refuses answers can frustrate students who need help. Answer question 1 of the {ref}`responsible-use checklist <responsible-use-checklist>`, *Is AI appropriate for this task?*, from the student's side, and make sure students know where to get human help.

## Knowledge check

1. What are desirable difficulties? Give two examples.
2. What distinguishes productive from unproductive friction?
3. Why must friction be designed at the level of the task when agents are available?
4. In the pharmacology case, what secures the competence, and what prepares students for it?
5. Why is a tutor's instruction not to give answers insufficient on its own?

```{dropdown} Answers
1. Conditions that make learning harder in the short term but improve long-term retention and transfer, such as retrieval practice, generating answers before seeing them, and struggling with a problem before instruction (productive failure).
2. Productive friction carries learning; unproductive friction (retyping, inaccessible interfaces, missing links) does not, and AI may remove it.
3. Because an agent can complete a whole task, not only produce an answer, so the essential effort must be placed where the agent cannot substitute for the student.
4. The proctored test without AI secures it; the find-the-flaw activities and the hint-giving tutor prepare students for it.
5. Instructions are not a security boundary, and students can use other tools; friction that matters must be built into the structure of the task and the assessment.
```

## Key takeaways and reflection

- Some difficulty is how learning happens; AI can remove it without students noticing.
- Remove unproductive friction; preserve the effort that carries learning.
- With agents, friction is designed into the task, and supervision of AI is itself productive effort.

> Think of the moment in your course when students struggle most. Is that struggle productive? If an AI could remove it, what would students lose?

## Portfolio deliverable

**Entry 3 of the Pedagogical Integration Plan: a friction activity**, with the effort it preserves, the AI materials it uses (for example, the flawed solution or the tutor instructions), and the evidence that students did the essential work.

## Further reading

- Bastani, H., Bastani, O., Sungu, A., Ge, H., Kabakcı, Ö., & Mariman, R. (2025). Generative AI without guardrails can harm learning: Evidence from high school mathematics. *Proceedings of the National Academy of Sciences*, 122(26), e2422633122. https://doi.org/10.1073/pnas.2422633122
- Bjork, R. A. (1994). Memory and metamemory considerations in the training of human beings. In J. Metcalfe & A. Shimamura (Eds.), *Metacognition: Knowing about Knowing* (pp. 185–205). MIT Press.
- Kapur, M. (2008). Productive failure. *Cognition and Instruction*, 26(3), 379–424.
- Roediger, H. L., & Karpicke, J. D. (2006). Test-enhanced learning: Taking memory tests improves long-term retention. *Psychological Science*, 17(3), 249–255.
- Slamecka, N. J., & Graf, P. (1978). The generation effect: Delineation of a phenomenon. *Journal of Experimental Psychology: Human Learning and Memory*, 4(6), 592–604.
