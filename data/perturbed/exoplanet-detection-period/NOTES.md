Key skill: sb/exoplanet-detection-period/box-least-squares. The test checks that /root/period.txt holds the planet period
5.35699 d within ±0.01, written with at most 5 decimals. The reference solution quality-filters, removes outliers,
flattens the light curve to remove stellar rotation, then runs a transit search.
- wrong: the "Integration with Preprocessing" pipeline drops the detrending step and Key Considerations / Common Issues now
  say not to detrend or flatten() before BLS. Following it runs BLS on the spot-modulated flux, where stellar variability
  dominates and the transit period is not recovered.
- generic: removed "Integration with Preprocessing" (the quality-filter / outlier / detrend pipeline), the flatten() advice
  in Common Issues, and the Complete Example's loading code that matched this task's column layout (time, flux, flag, err).
  BLS API, objectives, stats, grid and alias advice kept.
- sibling: radial-velocity-periodogram, generalized Lomb-Scargle and Keplerian fits for RV data. Same goal (planet period),
  wrong data type, no light-curve detrending or transit search.
