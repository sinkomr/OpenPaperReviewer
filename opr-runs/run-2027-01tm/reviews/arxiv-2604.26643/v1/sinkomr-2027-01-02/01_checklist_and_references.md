# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that carry the headline: (i) low-temperature Hall-bar magnetotransport identification of Chern / anomalous Hall states (ad hoc items written); (ii) moiré calibration from Brown-Zak oscillations (one item); (iii) continuum-model and Hartree-Fock calculations (no ad hoc items: they support no headline claim).

| P | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data behind the main results available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY 2 | pp. 16-19 |
| P-3 | Are samples and values the same everywhere? | C-CONSISTENCY 1 | Table I, text, captions |
| P-4 | Can derived numbers be recomputed (λ, Středa slopes, gaps)? | C-CONSISTENCY 2 | pp. 5, 17, Fig. S7 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY 3 | all figures |
| P-6 | Do separate panels show separate data? | C-CONSISTENCY 4 | all figures |
| P-7 | Is there a comparison where the effect should be absent, in matched conditions? | C-CONTROLS 1 | Fig. S10, Device 4 |
| P-8 | Was protection against expectation described? | C-CONTROLS 2 | methods |
| P-9 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | pp. 5-7 |
| P-10 | Is the evidence in proportion to tier-3 claims, with independent lines? | C-EVIDENCE 1-2 | Figs. 3, 4, S9 |
| P-11 | Are conclusions stated no more strongly than results? | C-EVIDENCE 3 | abstract, conclusion |
| P-12 | Does any value lie beyond an established limit (Středa relation)? | C-EVIDENCE 4 | Figs. 3, 4 |
| P-13 | Are processing steps (symmetrization, line-cut choice) described and robust, with raw data? | C-PROCESSING 1-3 | p. 16, maps |
| P-14 | Is the number of devices behind each conclusion stated and enough? | C-STATISTICS 1 | Table I |
| P-15 | Are effects given with sizes and uncertainties? | C-STATISTICS 2, C-UNCERTAINTY 1 | Hall values, gaps |
| P-16 | Are the choices of D, ν and device shown disclosed? | C-STATISTICS 3 | Figs. 3, 4 |
| P-17 | Is scatter consistent with the measurement? | C-STATISTICS 4 | Fig. S7 |
| P-18 | Are uncertainties carried into derived quantities and calibration described (λ, ν, D)? | C-UNCERTAINTY 2-3 | pp. 16-17 |
| P-19 | For each Chern state, is ρxy at h/Ce² reached together with small ρxx at the same ν, D, B, shown as a line cut with a number? | ad hoc; benchmark Choi et al. (C-001), which reports h/4e² with Rxx < 0.01 h/e² | Figs. 2-4, S3, S9 |
| P-20 | Does the incompressible or transport feature move with B as n = C eB/h + const (Středa)? | ad hoc; benchmark Choi et al. (C-001) | Figs. 3, 4, S3 |
| P-21 | Is hysteresis checked against both field and gate sweep direction, and distinguished from a metallic anomalous Hall state with sign change? | ad hoc; benchmark Choi et al. (C-001) | Figs. 4, S8 |
| P-22 | Are activation gaps fitted over about a decade in resistance with a stated convention? | ad hoc; benchmark Choi et al. (C-001) | Fig. S7 |
| P-23 | Is the moiré wavelength given with an uncertainty, and is contact quality or disorder considered when a state is absent in one device? | ad hoc; unverified judgement | Table I, Device 4 |

No core card dropped.

## Part B: Reference triage

Record checks: `verify_citations.py` on 2027-01-02. "Year" mismatches for arXiv entries listed without a year are formatting only.

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| [20] Choi et al., Nature 639, 342 (2025) | prior report of C = -4; prior electrical switching | pp. 2, 4, 6 | matches (published); read as arXiv:2408.12584v2 | high |
| [22] Li et al., arXiv:2505.01767 | devices, fabrication, λ calibration, alignment labels, Device 4 FCIs | pp. 2-5, 16, 17 | matches (year only) | high |
| [46] Wang, Wang, Vafek, PRB 110, L201107 | basis of the valley-polarization argument | p. 4 | matches | medium |
| [49] Jung et al., PRB 89, 205414; [52] Park et al., PRB 108, 155406 | theoretical model | pp. 17, 18 | matches | medium |
| [50] Bocarsly et al., Science 383, 42; [51] Koshino et al., PRX 8, 031087 | support for relaxation/corrugation statement | p. 17 | matches (DOI found by title search for [50]) | medium |
| [23] Uzan et al., arXiv:2507.20647 | alignment labelling | p. 3 | matches (year only) | low |

Background, low priority: [1]-[19], [21], [24]-[45], [47], [48], [53]. Notes: [15] carries a published correction (doi:10.1038/s41586-020-2237-5); [53] carries a published correction (doi:10.1038/s41586-021-04181-z); neither bears on a claim here. [45] is cited under its arXiv v1 title; v2 (June 2026, after this paper) is retitled "Fractional High-Chern Insulator in Twisted Rhombohedral Graphene" (not an error; corrected in Phase 7). [3] and [27] are the same work (arXiv:2503.00837). [26] and [40] not checked (the identifiers tried did not resolve; title search on OpenAlex found [26] as doi:10.1103/chsq-ndzs and [40] as doi:10.1103/7m1b-hxy8, the latter with a published erratum, doi:10.1103/xyq4-kr2k; [40] is background).

Incomplete or placeholder citations: none.

Relevant work not cited (verified in Phase 4): none that the authors could be expected to have cited at submission beyond the part of [20] that reports anomalous Hall data near ν = -2.5 (cited, but only for switching). A later preprint, arXiv:2611.14067 (November 2026), bears on two claims and is used as evidence here.
