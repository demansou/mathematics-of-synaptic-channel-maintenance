# Published figure audit — first pass

**Status: source-version and caption audit complete; the institutional author manuscript was obtained in a browser on December 31, 2026 (Houston). NoFake was run on it. Figure 6 bar heights were manually estimated from the embedded raster; exact marker extraction and empirical ANOVA reanalysis remain unverified.**

Source: Sert O., Ding X., Zhang C., Mi R., Hoke A., Rasband M.N. (2024), *J Physiol* 602:1127–1145, [DOI 10.1113/JP285894](https://doi.org/10.1113/JP285894), [author manuscript PMC10942750](https://pmc.ncbi.nlm.nih.gov/articles/PMC10942750/). This independent analysis is not an endorsement by the authors and is not an accusation of falsification.

## Verified design metadata

The [official NCBI manuscript version 319 XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC10942750.319/PMC10942750.319.xml) was retrieved and SHA-256 pinned. Its figure captions and methods are the source of the metadata and reported p-values, not fabricated data or extracted figure coordinates. The XML bucket has text, XML and metadata, but no PDF or figure files at this prefix.

| Panels | Animals reported | Nested NMJs per mouse | Implied count if 3 mice in each comparison cell |
|---|---:|---:|---:|
| 2G,H | 3/genotype/time | 15–20 | 45–60 |
| 2I | 3/genotype/time | 20 | 60 |
| 4H | 3/age | 15–20 | 45–60 |
| 4I–K | 3/genotype/time | 10–15 | 30–45 |
| 5I–K | 3/genotype/time | 10–20 | 30–60 |
| **6C,F** | **2–4/age** | not stated for these panels | unknown |
| 7G,H,I | 3/age | not stated for these panels | unknown |

The central plots 6C/F use fluorescence intensity relative to α-BTX. The caption names Nav1.4 and AnkG and describes 1-, 2- and 6-month measurements; plotted uncertainty is SD. It does not give precise group-by-age animal counts, the number of plotted points or whether each marker is a mouse average. Methods describe grouping multiple NMJs within mice; morphology methods also describe multiple muscle fibers within animals. These observations motivate a nested-unit check, but do **not** establish how accepted software fit the paper's ANOVA.

Required for a genuine reanalysis: animal-to-genotype/age IDs, NMJ-to-animal IDs, per-NMJ fluorescence numerators and denominators, any rejected samples, and the original ANOVA specification, including repeated-measure handling for fatigue and exact multiplicity adjustment. The animal is the candidate independent experimental unit, and the per-NMJ values may legitimately estimate within-animal variability.

### Caption checks

The manuscript reports two-way ANOVA interaction p-values in the following fatigue panels:

| Panel | Reported p (not independently recomputed) |
|---|---:|
| 2L | 0.9547 |
| 4N | 0.9990 |
| 5N | 0.9998 |
| 7L | 0.9998 |

These are **transcriptions**, not new p-values. A large interaction p-value cannot prove equivalence; that would require a predeclared equivalence margin and appropriate uncertainty bounds.

One discrete editorial issue: Fig. 5's title and Results discuss the β1 cKO, while its closing color legend names β2 cKO for red, also used in Fig. 4. This is a possible caption labeling mistake, not evidence of mismatched data or misconduct. Figure 5N and 7L both report interaction p=0.9998; matching rounded p-values alone have no evidentiary significance.

## Reproduce the completed audit

From the repository root:

```sh
work=$(mktemp -d)
curl -fLsS 'https://pmc-oa-opendata.s3.amazonaws.com/PMC10942750.319/PMC10942750.319.xml' -o "$work/sert.xml"
python tools/audit_figures.py "$work/sert.xml" > "$work/audit.json"
diff -u data/figure-caption-audit.json "$work/audit.json"
SERT_XML="$work/sert.xml" python -m unittest discover -s tests -p test_audit_figures.py
```

Five tests passed against the pinned source XML. The script rejects a wrong digest and missing/mismatched caption facts, rather than silently changing the target edition.

## NoFake status

The previous hearing-recovery project uses [NoFake v0.1.2 pinned at 8b16d823d00d1d2a0130602b74bf0444f703d7e1](https://github.com/LagouSage/NoFake/tree/8b16d823d00d1d2a0130602b74bf0444f703d7e1). That exact revision was cloned and its requirements installed in an isolated Python 3.12.16 venv. `nofake.py check` passed all nine dependency checks, and `nofake.py init` plus `nofake.py demo` ended in PASS. The demo is a synthetic self-test of the tool and does **not** involve the Sert paper.

```sh
git clone https://github.com/LagouSage/NoFake.git "$work/NoFake"
git -C "$work/NoFake" checkout --detach 8b16d823d00d1d2a0130602b74bf0444f703d7e1
python -m venv "$work/nfvenv"
"$work/nfvenv/bin/python" -m pip install -r "$work/NoFake/requirements.txt"
(cd "$work/NoFake" && "$work/nfvenv/bin/python" -B nofake.py check && "$work/nfvenv/bin/python" -B nofake.py init && "$work/nfvenv/bin/python" -B nofake.py demo)
```

Initial programmatic downloads failed. A normal browser download from the [TMC institutional record](https://digitalcommons.library.tmc.edu/baylor_docs/7276/) then succeeded. The 30-page PDF includes an institutional cover page; Figure 6 appears on PDF page 28 (printed manuscript page 27). SHA-256: `b99fdc08557abca1f3e3ad091065149b31e3980bae55a047a92cac9610696df7`. NoFake inventory identified 9 figure images in the file and zero vector marker families on page 28. Figure 6 is a single embedded 952×867 JPEG, not a vector plot. The NoFake raster adapter on C and F separately returned zero candidate sequences; bars, error bars and dots overlap, and a failed detector is not a negative integrity result.

## Real Figure 6 raster reading

I visually selected the tops of the outlined mean bars and the 0 and 1 y-axis ticks in the native JPEG coordinates. The script applies a linear inversion of the y coordinate and varies all three pixel readings by ±3 pixels. The uncertainty is a conservative coordinate sensitivity, **not** a statistical confidence interval or a guarantee against every image-reading error. Individual markers and error bar tips are crowded at this resolution, so I did not assign raw points, recover SDs, infer exact sample sizes, or reconstruct the reported p-values.

| Panel | Age | Control mean (approx.) | β1 cKO mean (approx.) | Reported comparison p (transcribed) |
|---|---:|---:|---:|---:|
| 6C Nav1.4 / α-BTX | 1 | 0.51 | 0.39 | 0.5245 |
| 6C | 2 | 0.60 | 0.52 | 0.8488 |
| 6C | 6 | 0.68 | 0.36 | 0.0052 |
| 6F AnkG / α-BTX | 1 | 0.30 | 0.27 | 0.9615 |
| 6F | 2 | 0.49 | 0.52 | 0.9512 |
| 6F | 6 | 0.61 | 0.27 | 0.0025 |

These approximate bar heights agree directionally with the authors' reported decrease relative to controls at six months. The six-month knockout/control ratio is about 0.52 for Nav1.4 and 0.45 for AnkG. Both six-month between-group contrasts remain separated under the coordinate sensitivity. The knockout bar means rise between month 1 and 2 and then fall by month 6. This rise survives ±3-pixel coordinate sensitivity and is incompatible with a strictly declining constant-retention trajectory if the bars are treated as exact comparable observations of that model (not established for cross-sectional normalized means). It is not a biological refutation or statistical significance claim. A model with a developmental baseline, changing normalization, or other dynamics may be needed.

Run the exact pinned NoFake version with its installed dependencies:

```sh
"$work/nfvenv/bin/python" tools/figure6_raster.py /path/to/author-manuscript.pdf --nofake "$work/NoFake" > "$work/figure6-raster.json"
diff -u data/figure6-raster-audit.json "$work/figure6-raster.json"
python -m unittest discover -s tests -p test_figure6_raster.py
```

The script explicitly rejects a differing PDF digest rather than silently applying calibration to another source edition. Four offline tests verify the conversion, coordinate sensitivity and the direction of the observed bar contrasts. The paper supplies neither individual experimental source values in this analysis nor mouse-to-junction membership. The p-values are displayed numbers, not independently reproduced statistics. A higher resolution vector or raw measurements would be necessary for the stronger reconstruction used in the hearing project.

No paper PDF, figures, or full-text XML are redistributed in this repository; only source link, checksum, numerical metadata, original analysis and reproducible code are included.
