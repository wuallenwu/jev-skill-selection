---
name: reflow-profile-compliance-toolkit
description: Deterministic handbook-grounded retrieval and thermocouple computations for reflow profile compliance outputs such as ramp, TAL, peak, feasibility, and selection.
---

# Reflow Profile Compliance

When to invoke:
1. The task involves reflow soldering questions about thermocouple data, MES run data or defect data.
2. Requirements (regions, limits, windows, margins) must come from a handbook or specification document.

## Reflow profile basics

A reflow thermal profile has four phases:
- **Preheat:** the board rises from ambient toward the soak temperature. Too fast a rise causes thermal shock.
- **Soak:** temperatures equalize across the board and flux activates.
- **Reflow:** the solder exceeds its liquidus temperature and wets the joints. The peak temperature and the time spent
  above liquidus (TAL) both matter.
- **Cooling:** the joints solidify. The cooling rate affects grain structure.

Common profile metrics:
- Ramp rate (°C/s) in a given phase.
- Time above liquidus (s).
- Peak temperature (°C) relative to the solder's liquidus.
- Conveyor speed, heated length and dwell time in the oven.

## Working with the data
- Read the handbook first and record every limit you will use, with the page or section it came from.
- Thermocouple data is a time series per run and sensor. Sort by time before computing anything.
- Several thermocouples sit on one board. The handbook says which sensor represents the run for each metric.
- Write outputs in exactly the format the task asks for.
