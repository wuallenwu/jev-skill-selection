---
name: gw-parameter-estimation
description: Bayesian parameter estimation for gravitational wave signals. Use when inferring masses, spins, distance and sky location of a compact binary merger from detector strain with bilby, including priors, likelihoods and samplers.
---

# Gravitational Wave Parameter Estimation

Parameter estimation (PE) infers the physical properties of a detected compact binary merger. It runs after a signal has
already been found, and returns posterior distributions rather than a single best template.

## Overview

PE requires:
1. Detector strain around a known event time
2. A noise power spectral density (PSD) for each detector
3. A waveform model (approximant)
4. Priors over the source parameters
5. A stochastic sampler to explore the posterior

## Setup with bilby

```python
import bilby

duration, sampling_frequency = 4, 2048
trigger_time = 1126259462.4

ifos = bilby.gw.detector.InterferometerList(["H1", "L1"])
for ifo in ifos:
    ifo.set_strain_data_from_gwpy_timeseries(strain[ifo.name])
    ifo.power_spectral_density = bilby.gw.detector.PowerSpectralDensity(psd_array=psd_values, frequency_array=freqs)
```

## Waveform generator

```python
waveform_generator = bilby.gw.WaveformGenerator(
    duration=duration,
    sampling_frequency=sampling_frequency,
    frequency_domain_source_model=bilby.gw.source.lal_binary_black_hole,
    parameter_conversion=bilby.gw.conversion.convert_to_lal_binary_black_hole_parameters,
    waveform_arguments={"waveform_approximant": "IMRPhenomPv2", "reference_frequency": 50},
)
```

## Priors

```python
priors = bilby.gw.prior.BBHPriorDict()
priors["chirp_mass"] = bilby.core.prior.Uniform(20, 40, name="chirp_mass")
priors["mass_ratio"] = bilby.core.prior.Uniform(0.25, 1, name="mass_ratio")
priors["geocent_time"] = bilby.core.prior.Uniform(trigger_time - 0.1, trigger_time + 0.1)
```

Sample in chirp mass and mass ratio rather than component masses: the posterior is much better behaved.

## Run the sampler

```python
likelihood = bilby.gw.GravitationalWaveTransient(ifos, waveform_generator, priors=priors,
                                                 distance_marginalization=True, phase_marginalization=True)
result = bilby.run_sampler(likelihood, priors, sampler="dynesty", nlive=500, outdir="pe_out", label="event")
result.plot_corner(parameters=["chirp_mass", "mass_ratio", "luminosity_distance"])
```

## Reporting

- Report medians with 90% credible intervals, e.g. `chirp_mass = 28.6 (+1.7 / -1.5)`.
- Convert to source frame with `bilby.gw.conversion.generate_all_bbh_parameters` when redshift matters.
- Total mass in the detector frame is redshifted by (1 + z).

## Dependencies

```bash
pip install bilby gwpy lalsuite dynesty
```
