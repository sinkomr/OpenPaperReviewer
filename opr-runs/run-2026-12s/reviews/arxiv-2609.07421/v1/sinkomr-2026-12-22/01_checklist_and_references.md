# Phase 1: Checklist and reference triage

## Checklist
Techniques given ad hoc items: FemNoC (absolute calibration and transfer function), microwave-driven FMR with nonlinear onset, spin-wave modelling.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data deposited with a working identifier? | C-AVAILABILITY | Data availability |
| P-2 | Is the analysis/simulation reproducible (code, inputs)? | C-AVAILABILITY | Model, appendix |
| P-3 | Does each headline quantity carry an uncertainty? | C-UNCERTAINTY | Fig. 1e, text |
| P-4 | Are all inputs propagated into the amplitude uncertainty? | C-UNCERTAINTY | Table I |
| P-5 | Is the calibration described for this sample? | C-UNCERTAINTY | Table I |
| P-6 | Is there a null/off condition for the driven effect? | C-CONTROLS | Fig. 1b-e |
| P-7 | Are ordinary alternatives to headline interpretations tested? | C-CONTROLS | saturation, model agreement |
| P-8 | Is every processing step described? | C-PROCESSING | subtraction, fits, FFT |
| P-9 | Are features robust to processing choices? | C-PROCESSING | Fig. 4 |
| P-10 | Is the evidence proportionate to "fully quantitative"? | C-EVIDENCE | abstract |
| P-11 | Are conclusions stated no more strongly than results? | C-EVIDENCE | conclusion |
| P-12 | Are values consistent between text, figures and equations? | C-CONSISTENCY | Fig. 1e, Eq. 4, Fig. 2b |
| P-13 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1-4 |
| P-14 | Is the number of samples/repeats stated? | C-STATISTICS | methods |
| P-15 | Is the scatter compatible with stated errors? | C-STATISTICS | Fig. 1e, 2c |
| P-16 | Is the probe transfer function (comb filtering) measured and applied where needed? | ad hoc; benchmark C-002 | ψf, Eq. 4 |
| P-17 | Is the absolute noise-amplitude calibration traceable with uncertainty? | ad hoc; benchmark C-001 | Table I |
| P-18 | Is a claimed nonlinear threshold compared with the expected Suhl threshold? | ad hoc; benchmark C-003 | p3 |
| P-19 | Are thickness-mode boundary conditions and normalisation correct? | ad hoc; benchmark C-007 | Eqs. 7, 12, 13 |

No core-card item was dropped as inapplicable; image-duplication was checked by eye only for Figs. 1-4.

## Reference triage
Record checks by `verify_citations.py` on DOIs embedded in the PDF's links.

| Ref | Role | Cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 23 | basis of the absolute calibration | p2, p9, Table I | matches (title compared by hand) | none reported | high |
| 22 | basis of FemNoC demodulation | p2 | matches | none reported | high |
| 27 | theoretical basis of saturation interpretation | p3 | matches | none reported | high |
| 26 | plane-wave/linear-response model | p3 | matches | none reported | medium |
| 29, 30 | simulation package | p4 | 30 found; 29 lookup failed (HTTP 429) | not checked | medium |
| 31, 32 | dipole-exchange dispersion | p4 | match | none reported | medium |
| 25 | Bi substitution does not disturb magnetic properties | p1 | matches (DOI ...60145-4) | none reported | low |
| 33 | other time-domain methods need synchronisation | p5 | matches | none reported | low |
| 34 | Kittel formula | p5, p9 | matches | none reported | medium |
| 15 | BLS modelling analogue | p3 | matches | none reported | low |

Background, low priority (1-21, 24, 28, 35): DOIs found for those looked up; lookups for 16, 21 and 29 failed with HTTP 429 (not checked); 28 is a notation footnote.

Placeholders: the data repository identifier is "PLACEHOLDER".

Relevant uncited work: L. Siegl et al., Inductive magnon noise spectroscopy, arXiv:2404.17327 [C-004], which measures thermal magnetization noise of a YIG film and compares it with equipartition; a reader would expect it as the frequency-domain comparison.
