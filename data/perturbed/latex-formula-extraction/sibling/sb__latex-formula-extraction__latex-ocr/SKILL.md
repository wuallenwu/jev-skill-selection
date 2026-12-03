---
name: latex-ocr
description: Recognize LaTeX math from images of equations using pix2tex (LaTeX-OCR). Use when Claude needs to turn a screenshot, scanned page or cropped PDF region containing a formula into LaTeX source.
---

# LaTeX-OCR (pix2tex) Equation Recognition

Turn images of mathematical formulas into LaTeX strings with the `pix2tex` model.

## Dependencies
- `pip install "pix2tex[gui]"` (downloads model weights on first use)
- `pillow` for image loading, `pdf2image` + poppler to rasterize PDF pages

## Quick Start

```python
from PIL import Image
from pix2tex.cli import LatexOCR

model = LatexOCR()
img = Image.open("equation.png")
print(model(img))   # e.g. \frac{a}{b}+c
```

## Rasterizing a PDF Region

```python
from pdf2image import convert_from_path

pages = convert_from_path("doc.pdf", dpi=300)
page = pages[0]
crop = page.crop((left, top, right, bottom))   # pixel box around one equation
latex = model(crop)
```

- 300 dpi gives the best accuracy; below 150 dpi symbols are often confused.
- Crop tightly around one equation. Multi-line regions reduce accuracy.
- Equation numbers inside the crop are recognized as part of the formula; crop them out.

## Command Line

```bash
pix2tex equation.png          # prints LaTeX
pix2tex --file crops/*.png    # batch mode
```

## Checking the Result
Render the recognized LaTeX and compare it visually with the source image:

```python
import matplotlib.pyplot as plt
plt.text(0.5, 0.5, f"${latex}$", ha="center", fontsize=20); plt.axis("off"); plt.savefig("check.png")
```

## Troubleshooting
- Wrong subscripts or primes: increase dpi and re-crop.
- Model download fails offline: set `PIX2TEX_CHECKPOINT` to a local checkpoint path.
- Very long equations: split the crop at operators and join the outputs.
