# ensemble-reliability

Code and data for *The Cost of Certifying Ensemble Reliability under Dependent Failures*.

The paper asks what a report of low-order failure statistics can certify about the
probability that every member of an ensemble fails on the same case, and what the
certification costs. The sharp bounds are linear programs; the report gives closed
forms for marginal-only observations, a tail geometry under exchangeable latent
failures, the cost of selection over candidate sets, a two-delta rate for
distribution shift, and a finite-sample layer that turns the identification interval
into an interval that covers with probability at least 1 - alpha.

## Contents

| Path | What it is |
|---|---|
| paper/manuscript.pdf | the paper |
| paper/manuscript.docx | same, editable |
| paper/manuscript.src.md | source, formulas in LaTeX |
| erify/v75_finite_sample.py | finite-sample coverage study |
| erify/out/v75.json | its output |
| data/paperD_*.json | numerical illustrations from the research note |

## Reproducing

    python verify/v75_finite_sample.py

The script needs simplex.py from the observation-order-law repository; it is
copied into erify/ here for that reason.

## Scope

The results are statements about finite binary ensembles and an exactly reported
marginal table. They are not a claim about any particular deployed system.

## Citation

See CITATION.cff.

## License

Code: MIT. Text and figures: CC BY 4.0.
