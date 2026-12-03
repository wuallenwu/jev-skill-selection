Key skill: sb/paper-anonymizer/academic-pdf-redaction. The tests check that author names, affiliations, arXiv IDs, DOIs and
acknowledgement names are gone from the text before References, that self-citations in References are PRESERVED, and that
only the intended words were removed (no over-redaction).
- wrong: rule 1, the patterns heading, the partial-name note and the example code now say to redact every page including
  References (self-citations "reveal authorship"). Following it fails test_self_citations_preserved and likely test_content_preserved.
- generic: removed the CRITICAL RULES, pitfalls and the redaction checklist (names, affiliations, venues, arXiv, DOI,
  acknowledgements, footnotes) and the skip-References logic. Kept the general PyMuPDF search/redact/apply example and the
  verification function.
- sibling: pdf-metadata-anonymization, same goal (blind review) and tools (PyMuPDF, pikepdf), but scrubs Author/XMP
  metadata, attachments and annotations. No guidance on redacting visible text or on References.
