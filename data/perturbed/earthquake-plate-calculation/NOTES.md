Key skill: sb/earthquake-plate-calculation/geospatial-analysis. The tests check the id, place, time, magnitude and coordinates of
the Pacific-plate earthquake furthest from the Pacific boundary, and distance_km = 3878.27 ± 0.01. That distance comes from
projecting to EPSG:4087 and taking the distance to the union of boundaries whose Name contains "PA".
- wrong: every EPSG:4087 (World Equidistant Cylindrical) replaced with EPSG:3857 (Pseudo-Mercator). Following it changes
  distance_km, and may change which earthquake is furthest.
- generic: removed the earthquake/Pacific worked workflow, the PA/Pacific attribute filters and every mention of EPSG:4087
  (now "a metric CRS"). Kept the general geopandas docs (loading, within, unary_union, distance, nlargest). Frontmatter unchanged.
- sibling: earthquake-catalog-statistics, pandas catalog statistics (magnitude-frequency, b-value, Omori, depth classes).
  No projections or distances.
