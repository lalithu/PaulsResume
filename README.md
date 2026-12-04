# Paul Boissinot Resume

LaTeX formatting of Paul's original resume using the typography, centered name, section rules, compact lists, and right-aligned dates from Lalith's resume as the design reference.

The wording, punctuation, dates, section order, and contact text are preserved from the DOCX. Line wrapping, spacing, fonts, alignment, and bullet styles are formatting changes. No LinkedIn URL was supplied in the original, so none was invented.

## Files

- `main.tex`: editable resume source.
- `Paul_Boissinot_Resume.pdf`: compiled one-page resume.
- `source/Paul Boissinot Resume (1).docx`: unchanged original.
- `source/content.json`: exact paragraph text extracted from the original, retaining tab positions.
- `verify_content.py`: compares the rendered PDF text against the original DOCX.

## Build

Run `./build.sh`. The script uses `pdflatex` (including the existing local TeX Live installation), or Tectonic. Set `PDFLATEX` to use another pdfLaTeX binary. Build artifacts stay in `build/`.

## Verify content

Run `python3 verify_content.py` with `pdfplumber` installed. This compares all source text in order, ignoring whitespace and list markers only. Letter case and punctuation are checked. The original DOCX is also included for manual review.

Design reference: `/Users/deve/Desktop/Lalith_Uriti_Resume.pdf`; LaTeX formatting reference: `/Users/deve/Downloads/m2max-job-pipeline/LalithsResume2026/main.tex` (also available as `/Users/deve/Downloads/main.tex`).
