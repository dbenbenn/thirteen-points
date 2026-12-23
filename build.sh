#!/usr/bin/env bash
# build.sh: typeset, and make arxiv.tar.gz (source + figures), tested in a clean directory
cd "$(dirname "$0")"; set -e
nix-shell -p 'texlive.combine { inherit (texlive) scheme-small booktabs microtype lm; }' poppler-utils --run '
 rm -rf .t; mkdir -p .t/fig; cp thirteen.tex .t/; cp fig/fig0.pdf fig/fig1.pdf fig/fig2.pdf fig/fig3.pdf fig/fig4.pdf .t/fig/; tar czf arxiv.tar.gz -C .t thirteen.tex fig
 cd .t; for i in 1 2 3; do pdflatex -interaction=nonstopmode -halt-on-error thirteen.tex > o.txt; done; grep -iE "undefined|overfull|warning|Output written" o.txt || true; cp thirteen.pdf ..; pdftotext -layout thirteen.pdf ../thirteen.txt; cd ..; rm -rf .t'
