#!/bin/sh
set -eu
cd "$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)"
engine="${PDFLATEX:-}"
if [ -z "$engine" ]; then
  if command -v pdflatex >/dev/null 2>&1; then
    engine="$(command -v pdflatex)"
  elif [ -x /Users/deve/Documents/Codex/texlive/bin/universal-darwin/pdflatex ]; then
    engine=/Users/deve/Documents/Codex/texlive/bin/universal-darwin/pdflatex
  fi
fi
mkdir -p build
if [ -n "$engine" ]; then
  "$engine" -interaction=nonstopmode -halt-on-error -synctex=1 -recorder -jobname=Paul_Boissinot_Resume -output-directory=build main.tex
  "$engine" -interaction=nonstopmode -halt-on-error -synctex=1 -recorder -jobname=Paul_Boissinot_Resume -output-directory=build main.tex
  cp build/Paul_Boissinot_Resume.pdf Paul_Boissinot_Resume.pdf
  cp build/Paul_Boissinot_Resume.synctex.gz Paul_Boissinot_Resume.synctex.gz
elif command -v tectonic >/dev/null 2>&1; then
  tectonic --outdir build main.tex
  cp build/main.pdf Paul_Boissinot_Resume.pdf
else
  echo 'Install a LaTeX distribution providing pdflatex, or install Tectonic.' >&2
  exit 1
fi
