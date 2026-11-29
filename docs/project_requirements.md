# 11-768 project requirements

Source: https://www.cmu-agents.com/#/project. Extracted from the site's JS bundle on 2026-11-28; check the live page for changes.

## Components (share of final course grade)
| Component | Weight | Grading |
|---|---|---|
| Project Hours | 5% | Completion (done) |
| Poster Presentation | 15% | **Pass/fail**: complete a poster and attend your assigned session. Every member must attend and participate. No late days. |
| Report | 30% | Graded on: clarity and completeness of the sections below, motivation and scope of the research question, quality of implementation and experiments, depth of analysis. |

**Scope:** "at or close to the level of a workshop submission: a focused novel contribution, meaningful experiments, and thoughtful analysis". A few models, a limited set of tasks, and a few well-chosen experiments. They account for team size and the ~1-month timeline.

## Poster: Dec 1 & 3, 2026, in class (3:30–4:50 PM)
Make three things easy to understand:
1. The problem and why it matters.
2. Your approach and experimental setup.
3. Your results and the main lessons from them.

Readable layout, clear figures, concise text. A 3-column problem / method / results layout is one option; there is no required template.

Bring a **printed** poster, and arrange printing early. Understanding is tested at the poster; they may also interview you about the report.

## Report: due Fri Dec 4, 2026, 11:59 PM
- Up to 3 late days without penalty, through **Mon Dec 7, 11:59 PM**; nothing accepted after.
- PDF via Canvas, LaTeX, [ACL format](https://github.com/acl-org/acl-style-files).
- **6–9 pages of main text, max 9.** References and the appendix don't count. Don't pad.
- Repo links must be accessible to course staff.
- Describe each member's contributions.

**Required sections:**
- **Abstract:** question, why it matters, approach, main findings, contribution.
- **Introduction:** the problem in AI agents and the gap; your approach; a brief overview of results and insights.
- **Related Work:** the closest studies in enough detail to say how you build on them and which limitations or open questions you address.
- **Data:** tasks, environments, datasets (sources, sizes, domains, splits); why they suit the question; any collection, annotation, filtering or preprocessing.
- **Method:** approach and baselines with justified design choices; setup and metrics. Model, agent harness, tools, inference procedure, compute budget, hyperparameters (enough to reproduce). Extra detail goes in the appendix.
- **Results:** tables, plots, concrete examples; appropriate baselines; uncertainty or significance; failures as well as successes; qualitative findings.
- **Discussion:** interpret against the question; strengths and weaknesses, unexpected behavior, implications for building or studying agents.
- **Conclusion & Future Work:** main takeaway and its significance beyond this setup; follow-ups.
- **Limitations:** boundaries of the evidence (data, tasks, models, resources, evaluation, generalization).
- **Ethical Considerations:** risks from agent capabilities, tool access, data, deployment; privacy, bias, misuse, safeguards.
- **Team Member Contributions:** each member's implementation, experiments, analysis and writing.

## AI-tool policy (project)
AI tools are allowed. You are responsible for the accuracy of every claim, result, citation and piece of code, and you must be able to explain and defend all of it. Verify citations against the originals. They may quiz or interview you on the report.
