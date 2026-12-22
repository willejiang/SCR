# SCR stage report, v75–v80b

[Read the English preprint](../../output/pdf/scr-v75-v80.pdf) · [LaTeX source](report.tex) · [Bob score decomposition](trace.txt)

This report uses the repository's NeurIPS 2026 preprint style. It is a project update, with no claim of conference submission or acceptance. To build from the repository root with TeX Live, run

```sh
mkdir -p tmp/pdfs
pdflatex -halt-on-error -output-directory=tmp/pdfs reports/v75-v80/report.tex
pdflatex -halt-on-error -output-directory=tmp/pdfs reports/v75-v80/report.tex
```

The [intervention ledger](../../tensor_scr/concept_v75_80/repair/EDITS.md) records both seeds. The [history diagnostic](../../tensor_scr/concept_v75_80/repair/dilution.json) stores pairs of exact counts and mean initial-position attention for each seed and read condition. The [stage tables](../../tensor_scr/concept_v75_80/TABLES.md) include the failed integration and repaired evaluation. The [reader](../../tensor_scr/concept_v75_80/repair/go.py) implements the three equations in the paper.

The trace script is an inference-only supplement. It requires the original local checkpoint at `tensor_scr/concept_v75_80/repair/scr8003/artifacts/full7701.pt`, Python with NumPy and PyTorch, and the repository root as its working directory. Run `python reports/v75-v80/trace.py`. The checkpoint stays in the local experiment archive. No checkpoint is needed to build the paper.
