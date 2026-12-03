---
name: pdf-metadata-anonymization
description: Anonymize PDF files for blind review by scrubbing document metadata (Author, Creator, Producer, XMP, timestamps) and embedded attachments with PyMuPDF and pikepdf
---

# PDF Metadata Anonymization for Blind Review

PDF files carry hidden fields that can reveal who wrote them, even when the visible text looks anonymous.
This skill removes those fields without touching the page content.

## What to Scrub

1. **Document info dictionary** - `/Author`, `/Creator`, `/Producer`, `/Title`, `/Subject`, `/Keywords`
2. **XMP metadata stream** - often duplicates the author list and the LaTeX toolchain
3. **Timestamps** - `/CreationDate` and `/ModDate` can be matched against public preprints
4. **Embedded files and attachments** - supplementary files may contain names
5. **Annotations and comments** - reviewer-visible notes with usernames

## PyMuPDF (fitz)

```python
import fitz

def scrub_metadata(input_path: str, output_path: str):
    doc = fitz.open(input_path)
    doc.set_metadata({})          # clears the info dictionary
    doc.del_xml_metadata()        # removes the XMP stream
    for i in reversed(range(doc.embfile_count())):
        doc.embfile_del(i)        # drop attachments
    for page in doc:
        for annot in list(page.annots() or []):
            page.delete_annot(annot)
    doc.save(output_path, garbage=4, deflate=True)
    doc.close()
```

`garbage=4` removes unreferenced objects so old metadata does not survive in the file.

## pikepdf alternative

```python
import pikepdf

with pikepdf.open(input_path) as pdf:
    with pdf.open_metadata() as meta:
        for key in list(meta.keys()):
            del meta[key]
    if "/Info" in pdf.trailer:
        del pdf.trailer["/Info"]
    pdf.save(output_path)
```

## Verify

```python
doc = fitz.open(output_path)
print(doc.metadata)               # every field should be empty
print(doc.get_xml_metadata())     # should be ''
print(doc.embfile_count())        # should be 0
```

## Tips

- Run metadata scrubbing as the last step, after any other edits, since saving can re-add a `/Producer` field.
- LaTeX users can also prevent metadata at the source with `\hypersetup{pdfauthor={}, pdfcreator={}}`.
- Check page count and file opens cleanly in a viewer after saving.
