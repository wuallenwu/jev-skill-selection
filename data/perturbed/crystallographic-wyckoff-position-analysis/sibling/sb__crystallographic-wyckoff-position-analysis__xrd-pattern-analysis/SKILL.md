---
name: xrd-pattern-analysis
description: X-ray diffraction toolkit for crystal structures from CIF files. Simulate powder XRD patterns, index peaks, compute d-spacings and lattice parameters, and compare measured and simulated diffractograms with pymatgen.
---

# XRD Pattern Analysis

## When to Use This Skill
- Simulating a powder X-ray diffraction (XRD) pattern from a CIF file
- Listing peak positions (2θ), relative intensities and Miller indices (hkl)
- Converting between 2θ and d-spacing with Bragg's law
- Comparing a measured diffractogram with a simulated one to identify a phase

## Load a structure from CIF

```python
from pymatgen.core import Structure
structure = Structure.from_file("sample.cif")
print(structure.lattice.abc, structure.lattice.angles)
```

For CIFs written by SHELX, pymatgen may warn about occupancies or missing hydrogen positions. The warnings are
safe to ignore for pattern simulation.

## Simulate a powder pattern

```python
from pymatgen.analysis.diffraction.xrd import XRDCalculator

calc = XRDCalculator(wavelength="CuKa")          # 1.54184 Å
pattern = calc.get_pattern(structure, two_theta_range=(10, 90))
for two_theta, intensity, hkls, d in zip(pattern.x, pattern.y, pattern.hkls, pattern.d_hkls):
    print(f"{two_theta:7.3f}  {intensity:6.1f}  {hkls[0]['hkl']}  d={d:.4f} Å")
```

- Intensities are scaled so the strongest peak is 100.
- `hkls` lists every family contributing to a peak, with its multiplicity.
- Use `wavelength="MoKa"` for molybdenum sources.

## Bragg's law

```python
import numpy as np
def d_spacing(two_theta_deg, wavelength=1.54184):
    return wavelength / (2 * np.sin(np.radians(two_theta_deg) / 2))
```

## Compare measured and simulated patterns

1. Normalize both patterns to a maximum of 100.
2. Match peaks within a tolerance (typically 0.1–0.2° 2θ).
3. Report the fraction of measured peaks explained by the simulated phase.

```python
def match_peaks(measured, simulated, tol=0.15):
    hits = [m for m in measured if any(abs(m - s) <= tol for s in simulated)]
    return len(hits) / len(measured)
```

## Tips
- Preferred orientation changes relative intensities but not peak positions.
- Peak broadening relates to crystallite size through the Scherrer equation.
- Always report the wavelength used.
