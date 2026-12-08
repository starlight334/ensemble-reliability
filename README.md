# ensemble-reliability

Code and data for *The Cost of Certifying Ensemble Reliability under Dependent Failures*.

Archived version: **10.5281/zenodo.24979474** — https://zenodo.org/records/24979474 (concept DOI 10.5281/zenodo.24979473, always resolves to the latest version).

The paper asks what a report of low-order failure statistics can certify about the
probability that every member of an ensemble fails on the same case, and what the
certification costs. The sharp bounds are linear programs over the joint error atoms;
the paper gives closed forms for marginal-only observations and for three models with
pairwise statistics, proves that observing every proper marginal still leaves a
non-trivial interval, gives a sharp two-moment interval under an exchangeable latent
failure model, proves that exact model selection needs every candidate marginal even
for adaptive policies, and adds a total-variation shift layer plus a finite-sample
layer that turns the identification interval into one that covers with probability at
least 1 - alpha.

## Contents

| Path | What it is |
|---|---|
| `paper/manuscript.pdf` | the paper (25 pages) |
| `paper/manuscript.docx` | same, editable |
| `paper/manuscript.md` | source, formulas in LaTeX |
| `paper/manuscript.src.md` | earlier source, kept for diffing |
| `code/v75_finite_sample.py` | finite-sample coverage study |
| `code/simplex.py` | small dense LP solver used by the study |
| `data/v75.json` | output of the coverage study |
| `data/paperD_*.json` | numerical illustrations quoted in Appendix B |

## Reproducing

```
python code/v75_finite_sample.py
```

The study needs only NumPy and SciPy and reports its own checks; it writes
`data/v75.json`. The twelve numbers quoted in Appendix B carry claim identifiers
from the research ledger; the derived JSON files in `data/` are the archived copies.

## Scope

The results are statements about finite binary ensembles and an exactly reported
marginal table. They are not a claim about any particular deployed system.

## Citation

See `CITATION.cff`. Archived version: https://doi.org/10.5281/zenodo.24979474 

## License

Code: MIT. Text and figures: CC BY 4.0.
