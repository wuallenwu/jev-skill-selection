---
name: solder-paste-inspection-toolkit
description: Handbook-grounded analysis of solder paste inspection (SPI) data on SMT lines, covering paste volume, area, height and offset compliance, process capability (Cpk), and stencil and printer maintenance decisions.
---

# Solder Paste Inspection (SPI) Compliance

When to invoke:
1. The task involves SPI measurements from a stencil printer on an SMT line.
2. Limits for paste volume, area, height or offset must come from a process handbook or IPC guidance.
3. Printer or stencil maintenance decisions depend on SPI trends.

## SPI measurements

Each pad gets one record per board:

| field | meaning |
|---|---|
| `volume_pct` | deposited paste volume as % of the stencil aperture volume |
| `area_pct` | covered area as % of the aperture area |
| `height_um` | mean deposit height in micrometres |
| `offset_x_um`, `offset_y_um` | deposit offset from the pad centre |

Typical handbook windows: volume 70–130 %, area 70–130 %, height within ±25 % of stencil thickness, offset under
25 % of the pad width. Always take the actual limits from the handbook in the task.

## Pad and board verdicts

```python
def pad_ok(r, lim):
    return (lim["vol_min"] <= r.volume_pct <= lim["vol_max"]
            and lim["area_min"] <= r.area_pct <= lim["area_max"]
            and abs(r.offset_x_um) <= lim["offset_max"] and abs(r.offset_y_um) <= lim["offset_max"])

board_ok = spi.groupby("board_id").apply(lambda g: all(pad_ok(r, lim) for r in g.itertuples()))
```

## Process capability

```python
def cpk(x, lsl, usl):
    mu, sd = x.mean(), x.std(ddof=1)
    return min(usl - mu, mu - lsl) / (3 * sd)
```

Cpk below 1.33 on volume usually means the printer needs attention.

## Maintenance triggers

| Symptom | Likely cause | Action |
|---|---|---|
| Volume drifting down over a shift | aperture clogging | under-stencil wipe, check wipe frequency |
| Offset in one direction | board or stencil alignment | re-teach fiducials |
| Low height, normal area | squeegee pressure too high | reduce pressure |
| Bridging between fine-pitch pads | excess paste or smearing | clean stencil, check separation speed |

## Output guardrails
- Sort records by board or pad ID.
- Round floats as the task requires.
- Never invent limits: cite the handbook section for each one.
