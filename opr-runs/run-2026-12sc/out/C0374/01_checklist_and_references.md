# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all apply; image-duplication item kept, blinding item kept as a note):

- P-1 (C-AVAILABILITY 1): Are the Hth and image data available? Data statement.
- P-2 (C-AVAILABILITY 2): Are analysis steps and code reproducible? Width analysis, Appendix A.
- P-3 (C-UNCERTAINTY 1): Does each quantity carry an uncertainty? Slopes, T*, widths, hc, h.
- P-4 (C-UNCERTAINTY 2): Are model assumptions propagated? h/hc, τ estimates.
- P-5 (C-UNCERTAINTY 3): Are field and temperature calibrations described? Setup.
- P-6 (C-CONTROLS 1): Is there a control where the effect should be absent? 0% series.
- P-7 (C-CONTROLS 2): Protection against expectation in choosing windows and extrema? Sec. III.
- P-8 (C-CONTROLS 3): Are alternatives to "higher h" tested by measurement? Sec. IV.
- P-9 (C-PROCESSING 1): Smoothing, binarization, fits described? Sec. III.
- P-10 (C-PROCESSING 2): Raw data available for key results? Fig. 1, 2.
- P-11 (C-PROCESSING 3): Do features survive processing choices? Extrema, widths.
- P-12 (C-EVIDENCE 1): Is the tier-3 regime claim excluded from ordinary explanations?
- P-13 (C-EVIDENCE 2): More than one independent kind of measurement? Hth, morphology.
- P-14 (C-EVIDENCE 3): Do abstract and conclusion match results?
- P-15 (C-EVIDENCE 4): Are quoted values within established limits? C, time scales.
- P-16 (C-CONSISTENCY 1): Same samples and values everywhere?
- P-17 (C-CONSISTENCY 2): Do derived numbers recompute?
- P-18 (C-CONSISTENCY 3): Do figures show what the text says?
- P-19 (C-CONSISTENCY 4): Do separate measurements show separate data?
- P-20 (C-STATISTICS 1): Number of independent units (mountings)?
- P-21 (C-STATISTICS 2): Are effect sizes given with uncertainties?
- P-22 (C-STATISTICS 3): Are exclusions and windows disclosed?
- P-23 (C-STATISTICS 4): Does scatter fit the measurement?

Techniques with ad hoc items: avalanche threshold-field measurement by MOI; thermal-interface engineering; thermomagnetic stability modelling.

- P-24 (ad hoc, threshold): Is the threshold repeatability at fixed T and fixed mounting established against the claimed change? Benchmark: the earlier series on the same disk, arXiv:2511.22397 Fig. 8.
- P-25 (ad hoc, interface): Is h measured or independently characterised? Benchmark: the role of h0 in the stability criteria, arXiv:cond-mat/0508679.
- P-26 (ad hoc, modelling): Are the temperature dependences of C, κ, jc in the adiabatic and dynamic criteria included? Benchmark: arXiv:cond-mat/0508679 Eqs. (25), (31).
- P-27 (ad hoc, modelling): Are the material parameters consistent with published values? Benchmark: NbTi γ and β as tabulated in arXiv:2508.19584.

## Part B: Reference triage

Record check: the 45 references with DOIs were looked up with `verify_citations.py`; 44 match. The one "not found" ([26]) is a line-break artefact of this review's text extraction (the printed DOI is 10.1038/s41598-019-39337-5), not an error of the paper. [31] has no DOI (not checked). Phase 7 re-run with the DOI repaired: 45 of 45 match, and [26] carries a published correction (doi:10.1038/s41598-020-60498-1), not opened. No retraction was reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [15] | theory basis, sample, hc parameters, control properties, timescales | I, II, IV, V, C | matches | high |
| [7] | uniform branch (B1), width prediction, h as control parameter | I, III, B | matches | high |
| [37] | fingering branch, Ec criterion | IV, B, C | matches | high |
| [33] | value of nonadecane conductivity | IV.A | matches | high |
| [28] | T dependence of dendrite size | III | matches | medium |
| [3] | MR framework | I, IV.B | matches | medium (no open copy found) |
| [30] | percolation threshold | IV.A | matches | medium (open copy blocked) |

Background, records match, low priority: [1], [2], [4]–[6], [8]–[14], [16]–[27], [29], [31], [32], [34]–[36], [38]–[46] ([31] not checked).

Incomplete citations: none found.

Relevant work not cited: none that is named with certainty as required. A bulk single-crystal example of a first-jump field rising with temperature (Nabialek et al., arXiv:1112.2111) bears on the novelty framing.
