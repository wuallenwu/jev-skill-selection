Key skill: sb/crystallographic-wyckoff-position-analysis/pymatgen. The test compares Wyckoff letters (keys `a`, `c`, ...)
with per-atom multiplicities from `get_symmetry_dataset().wyckoffs`.
- wrong: SKILL.md pointer and references/wyckoff-positions-from-cif.md now recommend `get_symmetrized_structure().wyckoff_symbols`
  with keys like `4a` and per-orbit counts. Following it fails the key and multiplicity checks.
- generic: references/wyckoff-positions-from-cif.md removed and its pointer line deleted. General pymatgen docs and scripts kept.
- sibling: xrd-pattern-analysis, same domain (CIF, X-ray diffraction, pymatgen), simulates powder patterns. No Wyckoff content.
