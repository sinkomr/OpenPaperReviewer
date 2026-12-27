# Phase 1: Checklist and reference triage

## Part A: Checklist

### Techniques the headline depends on

1. Variational quantum circuits run on NISQ hardware as feature extractors (hybrid QNN): ad hoc items written (P-24 to P-26).
2. Quantitative phase analysis by the Rietveld method, as label definition (Eq. 2) and as reference for the experimental maps: ad hoc items written (P-27, P-28).
3. Supervised regression trained on simulated patterns and applied to experimental ones (simulation-to-experiment transfer): ad hoc item written (P-29).
4. XRD-CT acquisition and reconstruction: no ad hoc items. It produces the input data and the reference maps, but no headline claim is about its performance; the core processing card covers it.

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the SOFC and battery XRD-CT data and the simulated training/calibration sets available with identifiers? | C-AVAILABILITY 1 | Data Availability, p. 12 |
| P-2 | Is the code available, or the analysis described in enough detail to reimplement it (circuit, encoding, training, head fitting)? | C-AVAILABILITY 2 | Code Availability, p. 12; Secs 2.1–2.7 |
| P-3 | Do the reported R², RMSE, relative errors and timings carry uncertainties, and is it said how they were obtained? | C-UNCERTAINTY 1 | Figs 5–9, Table 2 |
| P-4 | Is shot noise and hardware noise propagated into the predicted weight fractions and scale factors? | C-UNCERTAINTY 2 | Secs 2.3–2.5 |
| P-5 | Is calibration described: detector calibration, and the hardware calibration (backend, date, error rates) under which features were acquired? | C-UNCERTAINTY 3 | Secs 2.4, 2.6, 2.7 |
| P-6 | Is there a control comparison in which the quantum contribution is absent (classical model of equal size, noiseless simulated features, raw-input baseline)? | C-CONTROLS 1 | Secs 3.1–3.3 |
| P-7 | Were steps taken against expectation: held-out test data, experimental data excluded from fitting, a stated rule for choosing the insets shown? | C-CONTROLS 2 | Secs 2.5, 3.1; Figs 7–9 |
| P-8 | Are the ordinary alternatives to "the quantum features carry the information" tested: the classical heads and the pattern maximum doing the work, or near-equivalence to a fixed classical transform? | C-CONTROLS 3 | Secs 3.1–3.3, 4 |
| P-9 | Is every processing step described well enough to repeat: binning, normalisation, encoding, PMN, background treatment, masking, per-pixel Rietveld protocol? | C-PROCESSING 1 | Secs 2.2, 2.5–2.7 |
| P-10 | Are unprocessed data available alongside processed for the headline maps? | C-PROCESSING 2 | Data Availability |
| P-11 | Do the results survive reasonable changes in processing (2θ window, 64-bin pooling vs interpolation, normalisation)? | C-PROCESSING 3 | Sec. 2.7 |
| P-12 | For tier-3 claims, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | None: no claim is tier 3 (item kept for the record, answered not applicable) |
| P-13 | Does more than one independent line of evidence support the agreement claims (beyond comparison with one Rietveld analysis)? | C-EVIDENCE 2 | Secs 3.2–3.3 |
| P-14 | Does each conclusion in the abstract and Sec. 4 match a specific result, no more strongly stated? | C-EVIDENCE 3 | Abstract; Sec. 4 |
| P-15 | Does any quoted value lie beyond an established limit (e.g. R² and RMSE inconsistent with a bounded target)? | C-EVIDENCE 4 | Figs 5, 6 |
| P-16 | Are pattern counts, shot counts, times and intervals the same everywhere? | C-CONSISTENCY 1 | Abstract; Secs 2.3–2.7, 3; Fig. 2; Table 2 |
| P-17 | Can derived numbers be recomputed (36 parameters, 18 features, 2016 shots, 38,343 patterns, R²/RMSE pairs)? | C-CONSISTENCY 2 | Secs 2.1, 2.4; Figs 5, 6 |
| P-18 | Does each figure show what the text says (labels, values, error-map descriptions)? | C-CONSISTENCY 3 | Figs 5–9 |
| P-19 | Where panels are presented as separate results, do they carry separate values and data? | C-CONSISTENCY 4 | Fig. 6 |
| P-20 | Is the number of independent units stated (test patterns, devices, slices, hardware runs)? | C-STATISTICS 1 | Secs 2.5, 2.6, 3 |
| P-21 | Are agreement claims based on effect sizes with uncertainties (aggregate error against the reference)? | C-STATISTICS 2 | Secs 3.2–3.3 |
| P-22 | Are analysis choices disclosed: mask rule, choice of insets, which test metrics are shown (only SOFC WT and battery SF)? | C-STATISTICS 3 | Figs 5–9 |
| P-23 | Is the scatter in Figs 5–6 consistent with the stated metrics? | C-STATISTICS 4 | Figs 5, 6 |
| P-24 | Is the hybrid model compared against classical models of comparable size, with an ablation of the quantum component? Benchmark: Bowles, Ahmed and Schuld [C-001] | ad hoc | Secs 3.1–3.3 |
| P-25 | Are the encoding circuit, transpiled depth and two-qubit gate count, measurement-basis scheme and error mitigation reported? Benchmark: state-preparation cost [C-008]; circuit-size dependence of hardware errors [C-007] | ad hoc | Secs 2.1, 2.4, 2.7 |
| P-26 | Does the noise model used in pre-training match the hardware, shown by comparing simulated and hardware features or test performance with and without head retraining? Benchmark: unverified judgement (no source opened states this as practice) | ad hoc | Secs 2.3, 2.5 |
| P-27 | Are weight fractions computed from scale factors by the standard S·ZMV relation? Benchmark: Hill and Howard [C-003] | ad hoc | Eq. 2 |
| P-28 | Is the quality of the reference refinements reported (R values, difference curves, refined parameters), so that the reference can bear the comparison? Benchmark: IUCr Rietveld refinement guidelines [C-002] | ad hoc | Fig. 4; Secs 3.2–3.3 |
| P-29 | Is the simulation-to-experiment gap quantified on experimental data with an aggregate metric against an independent reference? Benchmark: unverified judgement | ad hoc | Secs 3.2–3.3 |

Core-card items dropped: none. P-12 is kept but answered "not applicable" in Phase 5, since the registry has no tier-3 claim.

## Part B: Reference triage

The record lookup (`verify_citations.py`, Crossref and the arXiv API) was run on the 30 references that carry an identifier. 29 resolved; for [9] the printed DOI is not found and the work was located under another DOI; see below.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [10] Gentile et al., Nat. Phys. 17, 837 (2021) | One of two supports, with [11], for the premise of the training scheme: "classical pre-training with simulated noise models combined with fast downstream fine-tuning on QPU-derived observables can stabilize QNN inference" | p. 2 | matches | none found | high (basis of the method behind headline H2) |
| [11] Maciejewski et al., Quantum 4, 257 (2020) | Second support for the same premise | p. 2 | mismatch: title printed "…by classical knowledge-compilation techniques"; record title "…by classical post-processing based on detector tomography"; authors, venue, year, DOI agree | none found | high (as [10]) |
| [15] Dong et al., npj Comput. Mater. 7, 74 (2021) (PQ-Net) | Basis of the parameter-extraction paradigm; named classical comparator | pp. 2, 2.1 | matches | none found | medium (method basis; no numerical comparison drawn from it) |
| [16] Dinnebier and Billinge (eds), Powder Diffraction: Theory and Practice (2008) | Source of Eq. 1–2 | p. 4–5 | matches (book record, no authors listed in registry) | none found | medium (label definition); checked against the original source of the relation, Hill and Howard [C-003] |
| [14] Cross et al., PRA 100, 032328 (2019) | Attached to "first proof-of-concept demonstration utilising an IBM quantum computer to analyse experimental powder X-ray diffraction data [14]" | p. 2 | matches | none found | medium (attached to the novelty claim) |
| [9] Abbas et al., "The power of quantum neural networks" | Support for "parametrised quantum circuits can serve as effective feature extractors when coupled with classical multi-layer perceptrons" and for the hybrid decomposition | pp. 2, 2.1 | mismatch: printed "Nature Machine Intelligence 3.9 (2021), pp. 786–792, doi:10.1038/s42256-021-00367-x"; that DOI is not found. The work exists as Nature Computational Science 1, 403–409 (2021), doi:10.1038/s43588-021-00084-1 (title, first author and year agree) | none found | medium |
| [17] Li et al., Nat. Commun. 10, 1497 (2019) | Source of the SOFC sample | p. 6 | matches | none found | low |
| [23] Docherty et al., ChemRxiv (2026) | Source of the battery data | p. 6 | matches | none found | low |
| [24] Coelho, J. Appl. Cryst. 51, 210 (2018) | TOPAS software | p. 7 | matches | none found | low |
| [5], [6], [7] | Support for the hybrid quantum-classical decomposition and "within reasonable operational timeframes [7, 6]" | pp. 2, 2.1 | match | none found | low (background; the timeframe statement is the paper's own result) |
| [25]–[31] | Discussion of limits of variational QML | p. 12 | match. [25]: volume and pages missing in the paper (record: Nat. Rev. Phys. 7, 174–189 (2025)). [27]: printed "npj Quantum Information 11 (2025), p. 11542"; record volume 12, article number 12. [26]: printed article number "49287" not checked (lookup rate-limited; the number duplicates the DOI suffix) | none found | low |

Background, low priority, record matches and no notice: [1], [2], [4], [8], [12], [13], [18], [19], [20], [21], [22], [28]. [3] (Nielsen and Chuang textbook) has no identifier: not checked.

### Incomplete or placeholder citations

None of the "[ref]" kind. Bibliographic errors in [9], [11], [25], [26], [27] as listed above.

### Relevant work not cited

- Bowles, Ahmed and Schuld, "Better than classical? The subtle art of benchmarking quantum machine learning models", arXiv:2403.07059 [C-001]: a large benchmark in which classical models of comparable size outperform common QML models and removing entanglement often does not hurt. A reader would expect a paper that attributes the extraction of diffraction information to a quantum circuit to compare against such baselines.
- Hill and Howard, J. Appl. Cryst. 20, 467 (1987) [C-003]: the original source of the weight-fraction relation used as Eq. 2 (the paper cites a textbook, which is acceptable).
- A state-preparation cost reference such as Plesch and Brukner, PRA 83, 032302 (2011) [C-008], since amplitude encoding of a 64-dimensional vector dominates the circuit's two-qubit gate count.
