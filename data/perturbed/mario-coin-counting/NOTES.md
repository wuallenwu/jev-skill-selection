Key skill: sb/mario-coin-counting/object-counter. The tests check that keyframes exist, are grayscale, and that the
coins/enemies/turtles counts per keyframe exactly equal expected_output.csv (template matching, TM_CCOEFF_NORMED,
threshold 0.9, dedup distance 3, I-frame keyframes).
- wrong: the recommended threshold is now 0.75 ("0.9 misses real objects after grayscale and compression"), in SKILL.md
  text, the example command and the script's usage docstring. Checked locally on the task video: 14 of 24 per-frame
  counts change, so the exact-match test fails.
- generic: removed scripts/count_objects.py and the specific values (0.9, 3). SKILL.md now explains template matching,
  thresholding and non-maximum suppression in general, with no values.
- sibling: object-tracker, OpenCV tracking of moving objects across video frames. Same CV/video domain, no template-
  matching counts.
