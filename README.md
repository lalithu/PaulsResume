# Paul Boissinot Resume

LaTeX formatting of Paul's original resume using the typography, centered name, section rules, compact lists, and right-aligned dates from Lalith's resume as the design reference.

The body wording, punctuation, dates, and section order are preserved from the DOCX. Approved contact edits remove the repeated name, replace the separators with pipes, and link LinkedIn to the profile supplied by the user. Bosch appears once with two roles ordered newest first; each role has its location and dates on one right-aligned line separated by a pipe. Line wrapping, spacing, fonts, alignment, and bullet styles are formatting changes.

## Files

- `main.tex`: editable resume source.
- `Paul_Boissinot_Resume.pdf`: compiled one-page resume.
- `source/Paul Boissinot Resume (1).docx`: unchanged original.
- `source/content.json`: exact paragraph text extracted from the original, retaining tab positions.
- `verify_content.py`: compares the rendered PDF text against the original DOCX.

## Build

Run `./build.sh`. The script uses `pdflatex` (including the existing local TeX Live installation), or Tectonic. Set `PDFLATEX` to use another pdfLaTeX binary. Build artifacts stay in `build/`.

## Verify content

Run `python3 verify_content.py` with `pdfplumber` installed. This compares all source text, accounting for the approved contact edits and Charleston heading alignment, and ignoring whitespace and list markers. Letter case, punctuation, and the LinkedIn destination are checked. The original DOCX is also included for manual review.

Design reference: `/Users/deve/Desktop/Lalith_Uriti_Resume.pdf`; LaTeX formatting reference: `/Users/deve/Downloads/m2max-job-pipeline/LalithsResume2026/main.tex` (also available as `/Users/deve/Downloads/main.tex`).

## Editing in VS Code

Open `main.tex` beside the PDF. This workspace auto-saves after 800 ms; LaTeX Workshop builds on changes and refreshes its PDF viewer. Build errors appear in Problems and the LaTeX Workshop output panel. The last successful PDF stays visible until a build succeeds.

The workspace uses the existing local TeX Live installation. `build.sh` also produces SyncTeX data for jumping between source and PDF. Use LaTeX Workshop as the PDF viewer; the conflicting PDF-only extension was removed.

Current approved edits include phone-first contact order without the country prefix, the linked LinkedIn label, no repeated header name, no graduation label, and newest-first Bosch roles. Later user edits remove the colon in the GPA label and style the Warrior Racing heading as “Warrior Racing – Wayne State Formula SAE Team”. All remaining wording is preserved.
