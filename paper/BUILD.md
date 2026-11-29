# Typeset the paper

Run `latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex` in this directory with an AMS-LaTeX installation. The bibliography uses `references.bib` and the AMS plain style. A local build also succeeded with Tectonic and a cached TeX bundle using `tectonic -X compile --only-cached --bundle "$TEX_BUNDLE" main.tex`.
