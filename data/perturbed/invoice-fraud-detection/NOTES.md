Key skill: sb/invoice-fraud-detection/fuzzy-match. Replaces travel-planning (its key skill search-flights is noise:
the task forbids flights). The test compares the fraud report to ground_truth.json. Vendor names have minor variations
("Ltd" vs "Limited"); the reference solution uses rapidfuzz fuzz.ratio > 80.
- wrong: cutoffs raised to 0.95, new section says use >= 0.95 and treat lower scores as different entities, and the
  Ltd/Limited normalization is removed and discouraged. Following it flags legitimate vendors as "Unknown Vendor".
- generic: unchanged copy. The skill is already general fuzzy-matching documentation with no task recipe, so this
  condition duplicates key-only for this task.
- sibling: phonetic-name-matching (Soundex/Metaphone/NYSIIS for person and company names). Not wrong for the
  task but gives no threshold or legal-suffix guidance.
