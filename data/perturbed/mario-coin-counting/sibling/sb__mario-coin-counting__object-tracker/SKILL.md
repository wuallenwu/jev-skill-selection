---
name: object-tracker
description: Track moving objects across video frames using computer vision. Follow a selected object through a clip, estimate its trajectory and speed, and detect when it enters or leaves the frame.
---

## Track an object through a video

Use OpenCV's built-in trackers to follow one object after you mark it in the first frame.

```python
import cv2 as cv

cap = cv.VideoCapture("clip.mp4")
ok, frame = cap.read()
bbox = (x, y, w, h)                      # initial box around the object
tracker = cv.TrackerCSRT_create()
tracker.init(frame, bbox)

trajectory = []
while True:
    ok, frame = cap.read()
    if not ok:
        break
    found, bbox = tracker.update(frame)
    trajectory.append(bbox if found else None)
```

## Choosing a tracker

| Tracker | Speed | Robustness |
|---|---|---|
| CSRT | slow | best for small, deforming objects |
| KCF | fast | loses objects under occlusion |
| MOSSE | fastest | lowest accuracy |

## Speed and direction

```python
import numpy as np
centers = [(x + w / 2, y + h / 2) for (x, y, w, h) in filter(None, trajectory)]
v = np.diff(np.array(centers), axis=0) * fps   # pixels per second
```

## Enter and exit events
- The object has left the frame when `found` is False for several frames in a row.
- To pick up new objects, re-detect every N frames (for example with background subtraction,
  `cv.createBackgroundSubtractorMOG2()`) and start a new tracker for each new box.

## Tips
- Side-scrolling games move the background, so track relative to the camera or subtract the scroll offset.
- Re-initialize a tracker when its box drifts onto the background.
