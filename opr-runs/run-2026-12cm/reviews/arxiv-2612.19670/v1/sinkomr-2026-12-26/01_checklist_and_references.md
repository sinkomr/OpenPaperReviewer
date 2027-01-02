# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques with ad hoc items: TDTR, STEM-EELS (vibrational and low-loss fitting), HRTEM thickness metrology. SAB processing has no ad hoc item. Core items dropped: C-CONTROLS 2 (blinding) does not plainly apply to a two-state materials study; C-STATISTICS 2 (threshold tests) does not apply.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | p. 16 |
| P-2 | Do headline quantities carry uncertainties with components? | C-UNCERTAINTY | ITC, thickness, shifts |
| P-3 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY | resistance budget, ratios |
| P-4 | Are calibrations and fit inputs described? | C-UNCERTAINTY | TDTR, EELS |
| P-5 | Is there a control where the effect should be absent? | C-CONTROLS | annealing, single-sided activation |
| P-6 | Are ordinary alternatives tested by measurement? | C-CONTROLS | mechanism |
| P-7 | Is every processing step described and robust? | C-PROCESSING | EELS residuals, MLLS |
| P-8 | Are raw spectra shown beside processed ones? | C-PROCESSING | Fig. 4 |
| P-9 | Is evidence proportionate, with independent lines? | C-EVIDENCE | record, new modes |
| P-10 | Do conclusions match results in strength? | C-EVIDENCE | abstract, conclusions |
| P-11 | Are values and samples consistent everywhere and recomputable? | C-CONSISTENCY | whole paper |
| P-12 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1–4 |
| P-13 | Is the number of independent samples stated? | C-STATISTICS | TDTR, TEM |
| P-14 | Is G identifiable: does its sensitivity differ in shape from the other parameters', and are sensitivities to Si thickness, κ and Al/Si G shown? Benchmark: Jiang, Qian and Yang 2018 (arXiv:1807.01258). | ad hoc (TDTR) | Fig. 3a |
| P-15 | Is the uncertainty budget itemized by input parameter? Benchmark: same tutorial. | ad hoc (TDTR) | p. 16 |
| P-16 | Does a residual after reference subtraction vanish in bulk regions, and are its features distinguishable from peak-shift or scaling artefacts? Unverified judgement. | ad hoc (EELS) | Fig. 4e–h |
| P-17 | Is EELS energy resolution stated and effects of deconvolution/denoising shown? Unverified judgement. | ad hoc (EELS) | p. 15 |
| P-18 | Are thickness statistics (number of places, spread) given? Unverified judgement. | ad hoc (HRTEM) | p. 6 |

## Part B: Reference triage

Record checks by DOI through `verify_citations.py`: all references with a DOI found match (first author and year); refs 30 and 34 are the same paper; ref 37 carries a correction notice (doi:10.1063/1.1505652) [C-020] that bears on no claim (it is cited only as a description of the 3ω method). Ref 54 gives no venue or year and was not identified.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 27 Li 2026 | main benchmark (133; 16 nm) | pp. 4, 5, 11 | matches | high |
| 50 He 2025 | benchmark (158.7) | p. 9, Fig. 3b | matches | high |
| 52 Danner 2025 | benchmark | Fig. 3b | matches | medium |
| 31 Zink 2006 | source of κ = 1.7 | p. 10 | matches | high |
| 44 Woo 2023 | support for Si–C ELNES feature | p. 8 | matches | high |
| 33 Yin 2026 | SiC reference spectrum | p. 11 | matches | medium |
| 23, 41, 42, 43 Liang/Ohno | literature interlayer thicknesses | pp. 6, 11, 12 | match | medium |
| 28, 29, 34 | theory of ultrathin interlayers | p. 12 | match | medium |
| 49, 55, 56 | thickness after other routes | p. 12 | match | medium |
| 19, 36/46 | benchmark; TDTR method | Fig. 3b, p. 9 | match | medium |

Background, low priority: 1–12, 14–16, 20–22, 24–26, 32, 35, 37–40, 45, 51, 53, 57–60, and 13, 17, 18, 47, 48 (Fig. 3b metal-bonding values, not leaned on by a headline claim). Ref 54 not checked (no identifier).

Incomplete or odd citations: ref 54 (no venue); ref 51 (van der Waals perovskite oxides on 2D semiconductors) cited for transfer-printed Si/diamond; duplicates 13/48, 14/49, 30/34, 36/46.

Uncited relevant work: M. Malakoutian et al., "Lossless Phonon Transition Through GaN‐Diamond and Si‐Diamond Interfaces", Advanced Electronic Materials, doi:10.1002/aelm.202400146, reports diamond/Si thermal boundary resistance below 2 m2 K GW−1 with an a-SiC interlayer, which bears directly on the record claim.
