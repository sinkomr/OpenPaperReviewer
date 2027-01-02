# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: multislice electron ptychography (MEP); multislice image simulation; atom-position strain mapping; geometric-phase dislocation mapping. Ad hoc items are written for MEP point-defect detection and for chain-cuprate film structure.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described or coded well enough to repeat? | C-AVAILABILITY | p.3–4 |
| P-3 | Do counts, spacings and δ carry uncertainties? | C-UNCERTAINTY | Fig. 3b, p.5 |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY | Oi count, δ |
| P-5 | Is the calibration (intensity to count; length scale) described? | C-UNCERTAINTY | Fig. 2d, Fig. 3 |
| P-6 | Is there a control region where Oi should be absent (noise, false positives)? | C-CONTROLS | Fig. 3 |
| P-7 | Was the identification protected against expectation (fixed thresholds, blinding)? | C-CONTROLS | p.3 |
| P-8 | Is each ordinary alternative tested (twins, beam/FIB damage, noise)? | C-CONTROLS | p.5 |
| P-9 | Is every processing step described? | C-PROCESSING | MEP, background, thresholds |
| P-10 | Are unprocessed data shown for the headline results? | C-PROCESSING | Figs. 1, 3 |
| P-11 | Do features survive reasonable processing changes? | C-PROCESSING | dz |
| P-12 | Does evidence match the size of tier-3 claims? | C-EVIDENCE | abstract |
| P-13 | Is there a second independent line of evidence? | C-EVIDENCE | headline claims |
| P-14 | Do conclusions match specific results? | C-EVIDENCE | abstract, summary |
| P-15 | Are values beyond established limits (e.g. strain of order 10%)? | C-EVIDENCE | Fig. 3a |
| P-16 | Same samples and values everywhere? | C-CONSISTENCY | text vs figures |
| P-17 | Can quoted numbers be recomputed? | C-CONSISTENCY | δ, ratios |
| P-18 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1–4 |
| P-19 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 1, 3, 4 |
| P-20 | Is the unit of replication stated? | C-STATISTICS | one dataset |
| P-21 | Are effect sizes given with uncertainty? | C-STATISTICS | correlation |
| P-22 | Are exclusions and selection rules disclosed? | C-STATISTICS | Oi criteria, zero sites |
| P-23 | Does the scatter fit the measurement? | C-STATISTICS | Fig. 3b |
| P-24 | Is the detection sensitivity (false positive and negative rates) established at the experimental dose and thickness? Benchmark: Bhat et al., ref. [36] (arXiv:2409.07663) | ad hoc | p.5 |
| P-25 | Are slice-dependent phase offsets and scaling normalized, and surface slices handled? Benchmark: ref. [36] | ad hoc | p.3 |
| P-26 | Does simulation used for calibration match experimental thickness, dose and slice thickness? Benchmark: ref. [36] | ad hoc | Fig. 2 |
| P-27 | Are 90° twin domains (chains in the image plane) excluded for an orthorhombic chain film on cubic SrTiO3? Benchmark: Chen et al., ref. [7] (arXiv:2106.14272) | ad hoc | p.4–5 |

No core-card item was dropped.

## Part B: Reference triage

All records with a DOI or arXiv id were checked with verify_citations.py: 36 match. [38] is reported as a first-author mismatch, which is the script's reading of the initials "S.-I."; the record's first author is Shin-ichi Karimoto. The paper prints its page as 127; the record DOI carries L127. No notices were reported by the script.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [7] Chen et al. 2021 | exotic excitations; comparison for δ | p.1, p.5 | matches | high |
| [36] Bhat et al. 2026 | basis of background subtraction | p.3 | matches | high |
| [26] Chen et al. 2024 | MEP interstitial imaging | p.1 | matches | medium |
| [38] Karimoto et al. 2001 | comparison for δ | p.5 | matches (see above) | high |
| [35] Voyles et al. 2003 | basis of the three criteria | p.3 | matches | high |
| [8] Hiroi et al. 1993 | Srn+1CunO2n+1+δ series | p.5 | matches | medium |
| [37] Kim et al. 2021 | similar intergrowth effect | p.5 | matches | medium |
| [4], [5] | structure of Sr2CuO3 | p.1 | matches | medium |
| [24], [25] | MEP method; fold_slice | p.1 | matches | medium |

Background, low priority, records match: [1–3, 6, 9–23, 27–32, 34]. [33] is the Supplemental Material placeholder.

**Incomplete citations.** [33] "URL will be inserted by publisher".

**Relevant work not cited.** None named beyond sources already in the list; ref. [7] itself reports twin domains in this structure family and is not discussed for that point.
