Key skill: sb/latex-formula-extraction/marker. The test runs `marker_single --output_format markdown` on the PDF and
compares the agent's `$$...$$` lines with the expected formulas by MathJax pixel rendering (exact display matters,
including `\left`/`\right` sizing and `\text{sgn}`).
- wrong: added a "Cleaning Formulas for Display" section telling the agent to strip `\left`/`\right` and turn `\text{}`
  into `\mathrm{}` on every formula. Following it changes the rendered output, so the pixel comparison fails.
- generic: the skill is already general tool documentation for marker (no task recipe, no scripts dir). Only the phrase
  "preserving LaTeX formulas" was removed from the body; frontmatter unchanged. This variant is nearly identical to the original.
- sibling: latex-ocr, pix2tex image-to-LaTeX OCR on cropped PDF regions. Same goal (LaTeX from PDFs), different tool, no marker.
