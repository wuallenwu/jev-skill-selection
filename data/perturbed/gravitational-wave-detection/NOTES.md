Key skill: sb/gravitational-wave-detection/matched-filtering. The tests compare the output CSV with expected_results.csv:
one row per approximant (SEOBNRv4_opt, IMRPhenomD, TaylorT4), peak SNR within 0.25 and total mass within 0.1
(expected SNR 17.91 / 18.07 / 17.27, total mass 44). The reference uses f_lower=20 and low_frequency_cutoff=20,
cyclic_time_shift, crop(8, 4) and abs() peak.
- wrong: every f_lower and low_frequency_cutoff is now 35 Hz, with the parameter notes and troubleshooting text changed to
  justify it. Following it lowers the peak SNR. UNVERIFIED: I did not compute whether the drop exceeds the 0.25 tolerance
  (likely, since 20-35 Hz carries a real share of a 44 Msun BBH's SNR, but not certain).
- generic: replaced the two full code recipes (TD with cyclic shift and crop(8, 4), FD) with a plain PyCBC API list
  without parameter values, and removed the "Crop Amounts" subsection. Kept the overview, TD vs FD comparison,
  approximant list, parameter notes, best practices and common issues.
- sibling: gw-parameter-estimation, same domain (compact binary GW signals), Bayesian PE with bilby (priors, samplers,
  posteriors). No matched-filter grid search, SNR peak finding or cropping.
- generic: also removed "(typically 15-20 Hz)" after review (2026-12-04); rerun with seed 1.
