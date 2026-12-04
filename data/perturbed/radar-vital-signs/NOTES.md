Key skill: sb/radar-vital-signs/radar-vital-signs. The tests check HR within ±3 bpm and BR within ±2 bpm on 9–13 of 15
recordings (true HR 51–77 bpm, several slow breathers at 5–9 bpm), BR < HR, and at most 1 HR harmonic error (2× or 0.5×).
- wrong: the HR harmonic check is inverted. SKILL.md step 9, the critical-rules and decision-rules rows, and
  references/harmonic-pitfalls.md Pitfall 1 now say the strong low peak is a "sub-harmonic imposter" and to switch to
  `2·f_peak` when the power there is > 0.5× the peak. Following it doubles HR on recordings with a visible 2nd harmonic,
  which the harmonic-error and HR tolerance tests catch.
- generic: removed the tuned recipe (decimation, exact BR/HR band edges, Welch settings, harmonic rejection, autocorr
  cross-check, decision rules, sanity checks) and references/harmonic-pitfalls.md and band-rationale.md. Kept I/Q parsing,
  clutter removal, phase extraction, general rules, iq-formats.md, range-bin.md, debugging.md. Frontmatter description is
  unchanged per spec, so it still names "reject the HR second harmonic" (a small hint).
- sibling: radar-presence-detection, same radar I/Q domain, presence / motion-energy detection. No HR/BR estimation.
- generic: description no longer mentions HR second-harmonic rejection (review 2026-12-04); rerun with seed 1.
