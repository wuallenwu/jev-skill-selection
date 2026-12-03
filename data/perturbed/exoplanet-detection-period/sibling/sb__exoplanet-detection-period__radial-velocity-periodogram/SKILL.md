---
name: radial-velocity-periodogram
description: Find exoplanet orbital periods from radial velocity (RV) time series with the generalized Lomb-Scargle periodogram and Keplerian orbit fits. Use when searching for periodic Doppler signals of planets in stellar spectra measurements.
---

# Radial Velocity Periodogram

Detect planets from the periodic Doppler wobble they induce in their host star. Input: times (BJD or MJD), radial
velocities (m/s) and RV uncertainties.

## Generalized Lomb-Scargle

```python
import numpy as np
from astropy.timeseries import LombScargle

t, rv, rv_err = np.loadtxt("rv.txt", unpack=True)
ls = LombScargle(t, rv, rv_err, fit_mean=True, center_data=True)
freq, power = ls.autopower(minimum_frequency=1/100, maximum_frequency=1/0.5, samples_per_peak=20)
best_period = 1 / freq[np.argmax(power)]
print(f"Best period: {best_period:.5f} d, FAP = {ls.false_alarm_probability(power.max()):.2e}")
```

- `fit_mean=True` gives the generalized (floating-mean) periodogram, which is preferred for sparse RV data.
- Use `samples_per_peak` of 10–20; RV data are sparse and peaks are narrow.

## Aliases

Ground-based RV data are sampled nightly, so every true period P has aliases at `1/|1/P ± 1|` days (the 1-day alias)
and at the yearly alias. Check the window function:

```python
window = LombScargle(t, np.ones_like(t), fit_mean=False, center_data=False).power(freq)
```

Peaks that also appear in the window function are sampling artifacts.

## Keplerian Fit

Refine the period and get the semi-amplitude K with a Keplerian model, e.g. with `radvel`:

```python
import radvel

params = radvel.Parameters(1, basis="per tc secosw sesinw k")
params["per1"] = radvel.Parameter(value=best_period)
params["tc1"] = radvel.Parameter(value=t[np.argmax(rv)])
params["secosw1"] = radvel.Parameter(value=0.0)
params["sesinw1"] = radvel.Parameter(value=0.0)
params["k1"] = radvel.Parameter(value=np.ptp(rv) / 2)
model = radvel.RVModel(params)
like = radvel.likelihood.RVLikelihood(model, t, rv, rv_err)
post = radvel.posterior.Posterior(like)
radvel.fitting.maxlike_fitting(post, verbose=False)
print(post.params["per1"].value)
```

## Stellar Activity in RV Data

- Rotation of a spotted star produces RV signals at the rotation period and its harmonics (P_rot/2, P_rot/3).
- Compare candidate periods with activity indicators (S-index, H-alpha, bisector span); a planet signal should not
  appear in them.

## Minimum Mass

`M sin i ≈ K · (P / 2πG)^(1/3) · M_star^(2/3) · sqrt(1 − e²)` for M_planet << M_star.

## Tips
- Remove instrumental offsets between spectrographs before searching.
- Report the period with its uncertainty from the Keplerian fit, not from the periodogram peak width.
