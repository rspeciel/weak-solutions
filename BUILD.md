# TeX checks

[Open Notebook](README.md)

This notebook distributes TeX sources. Compile from the directory containing the chosen source. The project guides describe any shared inputs, preambles or BibTeX databases.

## Build a self-contained note with pdfLaTeX

From the top of the notebook, these commands create a temporary output folder and run two passes on a [note about first variation](Spectral%20Control/research/01-variation-and-balance.tex).

```sh
tex_build_dir=$(mktemp -d "${TMPDIR:-/tmp}/research-tex.XXXXXX") &&
(
  cd "Spectral Control/research" || exit
  pdflatex -interaction=nonstopmode -halt-on-error \
    -file-line-error -output-directory="$tex_build_dir" 01-variation-and-balance.tex &&
  pdflatex -interaction=nonstopmode -halt-on-error \
    -file-line-error -output-directory="$tex_build_dir" 01-variation-and-balance.tex
) &&
printf '%s\n' "$tex_build_dir"
```

The last line prints the directory containing the PDF and log. Check the final log for unresolved references and citations. Save any output you need before removing the temporary directory.
