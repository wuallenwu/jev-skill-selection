# Poster guide (sources: Ernst/UW, MIT Comm Lab #evenbetterposter, UT Austin NN group, #betterposter; course page)

Course rule: pass/fail. Printed, in person, Dec 1 or 3, every member presents. It must make easy to understand (1) the problem and why it matters, (2) the approach and setup, (3) the results and lessons.

## Checklist
1. **Title = the finding, as a full sentence**, large across the top. Authors and affiliation below it.
   Draft: "Skill selectors recover most of the oracle's benefit, and all of it comes from retrieving the one right skill."
2. **One central takeaway in big type** in the middle (#betterposter). Readable from ~6 ft.
3. **Problem + why it matters** (top left): agents get skills from huge libraries (35K on SkillsMP). Does better selection mean more task success? One concrete example task.
4. **Setup as a diagram, not text:** task → selector (BM25 / Qwen3-Emb / SKILLRET / Jev) picks 3 skills from a 1K or 35K library → terminus-2 agent in a Modal sandbox → SkillsBench verifier. List the conditions: none, oracle, degraded 0/25/50/75%, near-miss, full list.
5. **Results are most of the poster** (each with a one-line claim as its header):
   - Fig 1: pass rate vs selection accuracy. Selectors close 64–86% of the gap.
   - Control: random 3 ≈ near-miss ≈ no skills; embedding − near-miss = +0.21 (p < 0.001).
   - Models: Gemma opens skills 38% of the time; GLM's selectors match the oracle; skill uptake and time limits are the bottlenecks.
   - Cost: full list is 5× the tokens and worse (Fig 2).
   - Uncertainty shown (95% CIs). Only claims the data supports.
6. **Takeaways / lessons**, 3 bullets max.
7. **Limitations, one line:** 84 tasks, 1 benchmark, 1 run on the GLM/Gemma subset.
8. **No paragraphs.** Bullets of a few words, lots of whitespace, color to group sections. Not a grid of slides, not the paper pasted up.
9. **QR code** to the repo or report. Small logos.
10. **Sketch on paper first**, try 2–3 layouts, then build. One sheet, printed early. Check the print shop's size and turnaround.

## Presenting
- 5-second hook question: "If you give an agent better skills, does it actually do better?"
- 1-minute pitch, plus a 5-minute tour. Both of you must be able to explain every number.
- Optional handout: the poster on one side, a one-page summary on the other.
