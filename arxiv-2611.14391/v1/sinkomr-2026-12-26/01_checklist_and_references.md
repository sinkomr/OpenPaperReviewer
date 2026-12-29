# Phase 1: Checklist and reference triage

## Part A: Checklist
Core cards used: all seven. Techniques: (i) swap-spectroscopy lifetime fits; (ii) single-shot readout with threshold/GMM classification; (iii) thermal-population thermometry; (iv) lumped-element and EM circuit modelling. Ad hoc items are written for (i)-(iv).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available, or the analysis repeatable? | C-AVAILABILITY | whole paper |
| P-2 | Do reported quantities carry uncertainties, carried through? | C-UNCERTAINTY | Figs. 2-4 |
| P-3 | Is there a comparison where the effect of the dissipator should be absent (no dissipator, detuned)? | C-CONTROLS | abstract, Fig. 2 |
| P-4 | Are fits, offsets, selection and normalisation described and robust? | C-PROCESSING | Sec. VI |
| P-5 | Do conclusions match results in scope? | C-EVIDENCE | abstract, conclusion |
| P-6 | Do values agree across sections, and recompute? | C-CONSISTENCY | whole paper |
| P-7 | Sample size, unit, selection rule, exclusions | C-STATISTICS | p. 2, p. 11 |
| P-8 | Is the fit function adequate for the trace shape (coherent exchange vs exponential)? | ad hoc (benchmark: Eq. 2 origin, Heinsoo et al. 2018; Kim et al. 2025 define reset time by a residual-error threshold) | Fig. S7 |
| P-9 | Are assigned fractions corrected for readout error / confusion matrix, and is initial state heralded? | ad hoc (benchmark: Kim et al. 2025) | Figs. 3, 4 |
| P-10 | Is thermometry supported by a consistency test of equilibration? | ad hoc (unverified judgement) | p. 4 |
| P-11 | Is the circuit model checked against simulation and, where possible, measurement? | ad hoc (benchmark: Neeley et al. 2008) | p. 2, SM I-III |

Dropped: none. The protection-against-expectation part of C-CONTROLS (blinding) does not bear on this kind of measurement.

## Part B: Reference triage
| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [26] Neeley 2008 | basis of kappa = Re Y/C | p. 2, SM II | matches | none found | high |
| [28] Chen 2025 | device design | p. 2 | matches | none found | high |
| [29] Heinsoo 2018 | basis of Eq. (2); second-resonator suggestion | p. 3, 4 | matches | none found | high |
| [32] Kim 2025 | spurious-mode explanation | p. 4 | matches | none found | high |
| [30] Gao 2026 | dephasing effect | p. 4, SM IV | matches (year not in the lookup text) | none found | medium |
| [17] Ding 2025 | external-dissipator prior art | p. 1 | matches | none found | medium |
| [23] Partanen 2018 | on-chip resistive loads | p. 1 | matches | none found | medium |
| [24], [25] | PdAu thin-film resistors | p. 1 | matches | none found | medium |
| [27] | the Supplemental Material | - | part of this PDF | - | read |

Background, low priority (records looked up by DOI/arXiv id): [1]-[16], [18]-[22], [31], [33]-[37] match, except: [1] the lookup found no record for the DOI as extracted (angle brackets in the DOI truncated it; not checked); [8] carries a correction notice on the publisher's record (not used by this review); [8] and [18] mismatches reported by the script are a collaboration author name and the absence of a year in the lookup text.

Incomplete citations: none found. Uncited related work: Tian et al., arXiv:2611.06216 (4 Nov 2026, resistive on-chip dissipator for transmon reset), posted six days earlier; concurrent work, noted only for context.
