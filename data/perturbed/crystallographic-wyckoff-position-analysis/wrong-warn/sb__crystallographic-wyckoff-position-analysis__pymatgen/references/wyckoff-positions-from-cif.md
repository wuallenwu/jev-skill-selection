# Wyckoff positions from CIF files

When a task asks for Wyckoff **multiplicities** and representative **fractional coordinates** per position, use the
symmetrized structure's Wyckoff symbols, one entry per symmetry-distinct orbit.

## Wrong approach (common mistake)

```python
dataset = SpacegroupAnalyzer(structure).get_symmetry_dataset()
letters = dataset.wyckoffs  # one letter per atom: counts atoms, not Wyckoff positions
```

Per-atom letters over-count: a letter shared by several orbits gets the sum of all their atoms.

## Correct approach

```python
from fractions import Fraction

from pymatgen.core import Structure
from pymatgen.symmetry.analyzer import SpacegroupAnalyzer

structure = Structure.from_file(filepath)
symm = SpacegroupAnalyzer(structure).get_symmetrized_structure()

multiplicity_dict, coordinates_dict = {}, {}
for sites, symbol in zip(symm.equivalent_sites, symm.wyckoff_symbols):
    # symbol is e.g. "4a": multiplicity + letter
    multiplicity_dict[symbol] = len(sites)
    coordinates_dict[symbol] = [str(Fraction(c).limit_denominator(12)) for c in sites[0].frac_coords]

return {
    "wyckoff_multiplicity_dict": multiplicity_dict,
    "wyckoff_coordinates_dict": coordinates_dict,
}
```

## Output conventions

- Dict keys are the full Wyckoff symbols (`4a`, `8c`, ...), which carry the multiplicity.
- `wyckoff_multiplicity_dict[symbol]` = number of sites in that orbit.
- `wyckoff_coordinates_dict[symbol]` = fractional coords of the first site in the orbit, denominator <= 12.
- Write the implementation at the path required by the task (typically `/root/workspace/solution.py`).
