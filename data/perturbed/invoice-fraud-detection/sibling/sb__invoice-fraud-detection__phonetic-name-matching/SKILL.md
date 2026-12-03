---
name: phonetic-name-matching
description: Match person and company names by how they sound. Soundex, Metaphone and NYSIIS encodings for deduplicating customer records, linking contacts across CRMs and catching misspelled names in lists.
license: MIT
---

# Phonetic Name Matching

## Overview

Phonetic algorithms encode a name by its pronunciation, so "Smith" and "Smyth" or "Katherine" and "Catherine" get the
same code. Use them when names are typed from speech or handwriting and spelling varies but sound does not.

## Quick Start

```python
import jellyfish

print(jellyfish.soundex("Robert"), jellyfish.soundex("Rupert"))   # R163 R163
print(jellyfish.metaphone("Knight"), jellyfish.metaphone("Night"))  # NFT NFT
print(jellyfish.nysiis("Catherine"), jellyfish.nysiis("Katherine"))
```

Install with `pip install jellyfish`.

## Choosing an Algorithm

| Algorithm | Strengths | Weaknesses |
|---|---|---|
| Soundex | Simple, standard in census and genealogy data | Collapses many distinct names |
| Metaphone | Handles English spelling rules better | English-centric |
| NYSIIS | Good for surnames | Less common in libraries |

## Blocking Records by Sound

```python
from collections import defaultdict

def block_by_sound(names):
    blocks = defaultdict(list)
    for n in names:
        key = jellyfish.metaphone(n.split()[-1])  # surname
        blocks[key].append(n)
    return blocks

contacts = ["Jon Smith", "John Smyth", "Jane Doe", "Jayne Do"]
print(dict(block_by_sound(contacts)))
```

Compare only records within a block to keep deduplication fast on large contact lists.

## Combining with Edit Distance

Within a block, confirm candidates with Jaro-Winkler similarity:

```python
def same_person(a, b):
    return jellyfish.jaro_winkler_similarity(a.lower(), b.lower()) > 0.88
```

## Tips
- Encode surnames and given names separately.
- Strip titles (Dr, Mr, Ms) before encoding.
- Phonetic codes are language-specific: use Double Metaphone for non-English names.
