---
name: object-counter
description: Count occurrences of an object in the image using computer vision algorithm.
---

## Count number of objects in image

Template matching finds copies of a small example image (the template) inside a larger image.

1. Load both images in the same color mode (for example both grayscale).
2. Slide the template over the image and compute a similarity score at each position, for example with OpenCV's
   `cv.matchTemplate` and a normalized correlation method.
3. Keep positions whose score passes a threshold. A higher threshold gives fewer false matches but can miss objects.
4. Neighbouring positions around one object all score high, so merge detections that are close together
   (non-maximum suppression) before counting.

The right threshold and merge distance depend on the images. Check a few frames by hand.
