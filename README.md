# Mathematics of Synaptic Channel Maintenance

[![Verification](https://github.com/demansou/mathematics-of-synaptic-channel-maintenance/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/demansou/mathematics-of-synaptic-channel-maintenance/actions/workflows/verify.yml) · [Workflow](.github/workflows/verify.yml) · [Research guide](#research-guide)

**Does a lower normalized channel signal establish a loss of local channels?**

I’m Daniel, a software engineer seeking independent validation of my analysis. I use AI assistance to turn published claims into explicit assumptions, executable tests and Lean proofs. I welcome checks of the assumptions and counterexamples from people familiar with the experiments.

## Reproduce the checks

Use Python 3.12, Git, Make and Elan with the [pinned Lean version](lean/lean-toolchain). Install dependencies in a virtual environment with `python -m pip install -r requirements-dev.txt`. Follow the [Lean cache instructions](lean/README.md) for setup. Set `SERT_XML` to the absolute path of the [pinned XML](docs/figures.md) to include the source comparison. Otherwise that test skips.

```sh
make verify
```

A zero exit code means the enabled tests and proof checks passed. A failure means a check needs investigation. Skipped checks and missing observations remain unverified. CI does not rerun NoFake or establish a biological mechanism.

## Acceptance criteria

| Stage | What to check | Evidence |
| --- | --- | --- |
| Specification | Preserve the sampling units in [Sert et al.](https://doi.org/10.1113/JP285894) for Figures 2 and 6. | [Caption regression](tests/test_audit_figures.py) · [Source digest](data/figure-caption-audit.json) |
| Formal verification | Check the assumptions for local loss and the normalization counterexample. | [Model](docs/math.md) · [Nine Lean results](lean/Audit.lean) |
| Validation | Check coordinate sensitivity and synthetic sampling behavior separately. | [Raster tests](tests/test_figure6_raster.py) · [Simulation tests](synthetic/test_sampling.py) |
| Unverified | Raw points and ANOVA inputs remain unknown. | [NoFake audit](docs/figures.md) could not recover individual markers. |

## Research guide

**Independent AI-assisted research · Lean 4 · NoFake-style figure review · exploratory biology**

Can a decline in junctional sodium-channel fluorescence be interpreted as a loss of the actual protein pool? Can preserved function exclude a decline in reserve? What can repeated NMJ measurements tell us about individual animals?

This repository investigates questions motivated by Özlem Sert et al., [Postsynaptic β1 spectrin maintains Na+ channels at the neuromuscular junction](https://doi.org/10.1113/JP285894) (2024), using the publicly available [author manuscript](https://pmc.ncbi.nlm.nih.gov/articles/PMC10942750/). It follows the approach of [Mathematics of Hearing Recovery](https://github.com/demansou/mathematics-of-hearing-recovery) and [Mathematics of Chromatin Maintenance](https://github.com/demansou/mathematics-of-chromatin-maintenance). It is not a new experimental study and does not imply participation or endorsement by the cited researchers.

## Verification status (first pass)

- **Lean 4:** all nine theorems built successfully and passed axiom audit (standard foundations only).
- **Source review:** official NIH XML version 319, SHA-256 pinned; all five caption-audit tests passed; four additional raster-calibration tests passed.
- **NoFake:** the same pinned revision used in hearing recovery passed its environment check and synthetic demo. The institutional PDF was obtained; NoFake found no eligible vector families or raster marker sequences in Fig. 6 C/F. Calibrated manual raster bar estimates are included. Individual raw-point extraction and ANOVA recomputation remain **unverified**.
- **Synthetic:** all six calibration tests passed; simulated data are not evidence about the paper.

## Investigate

- [Conditional mathematics and counterexamples](docs/math.md): separate ratios, actual calibrated abundance, total-pool balance, a falsifiable age-dependent retention model, and functional reserve.
- [Lean formalization](lean/Spectrin.lean) and [axiom audit](lean/Audit.lean): exact conditional statements, not experimental validation.
- [Published evidence](docs/evidence.md) and [hypotheses](docs/hypotheses.md): including the 2025 published disagreement over applying mouse results to human disease.
- [Source figure audit](docs/figures.md): inspect evidence availability, sampling units, methods, and NoFake verification status.
- [Synthetic sampling calibration](synthetic/README.md): five thousand independent generated experiments per correlation setting; no empirical data are fabricated or inferred.
- [Research charter](_bmad-output/charter.md): review gates and limitations.

### Key distinction

A ratio of 1 declining to 1/2 could reflect local loss at a fixed denominator or an unchanged local amount with a doubled denominator. Those alternatives yield identical ratio observations; the example is synthetic. A separate mathematical recurrence implies that the four-month decline divided by the preceding one-month decline must lie between 0 and 4 under constant positive monthly retention and strict initial decline.

A second synthetic exercise, with 3 animals per group and 20 measurements per animal, illustrates why the sampling unit matters: at an assumed within-animal correlation of 0.25, a naive junction-level Welch test rejected the true null in 43.42% of 5,000 simulations, versus 3.40% for a test using animal-level means. This is a property of the simulated setting, not the paper's error rate, and is not an allegation about the actual analysis.

## Reproduce

Python 3.12 is used for the synthetic experiment:

```sh
python -m pip install -r requirements-dev.txt
make synthetic
make check
```

The paired-caption regression in `make check` keeps Fig. 2 G/H (three mice per genotype at each time point, 15–20 junctions per mouse) separate from Fig. 6 C/F (2–4 mice per age). The latter caption supplies neither junction counts nor the actual ANOVA input.

The source-integration test is skipped by default unless SERT_XML points to the pinned XML; see the source-audit document to reproduce it. Lean setup and source-figure commands are documented in their respective directories. Source access and verification limitations are recorded in the audit documents; do not treat an incomplete extraction as a pass.

## Scope and rights

Conditional mathematical proofs establish consequences of explicit assumptions. They do not prove biological mechanisms, validate clinical predictions, or support claims of misconduct. Published points, extracted coordinates and synthetic fixtures are deliberately distinguished. Article PDFs, figure graphics and third-party code are not included. The original source/license for external tools remains separate. Repository license to be selected by its owner before publication.
