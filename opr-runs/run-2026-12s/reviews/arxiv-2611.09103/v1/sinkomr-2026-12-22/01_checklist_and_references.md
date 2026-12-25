# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: OM, SEM, AFM, PL mapping with peak deconvolution, Raman mapping, excitation-power dependence. Ad hoc items were written for PL, Raman and power dependence.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data for the main results available and reachable? | C-AVAILABILITY 1 | p. 11 |
| P-2 | Is the analysis (fits, maps) reproducible from the description or code? | C-AVAILABILITY 2 | pp. 10–11 |
| P-3 | Do reported quantities carry uncertainties with a stated origin? | C-UNCERTAINTY 1 | Raman slopes, Δn, energies |
| P-4 | Are uncertainties and model assumptions carried into Δn? | C-UNCERTAINTY 2 | p. 7 |
| P-5 | Is the spectrometer calibration described? | C-UNCERTAINTY 3 | Figs. 3, 4 |
| P-6 | Is there a comparison where the effect should be absent (other flakes, other scan direction)? | C-CONTROLS 1 | Figs. 2–4 |
| P-7 | Is every alternative to the headline interpretation tested by a measurement? | C-CONTROLS 3 | pp. 5, 9–10 |
| P-8 | Are processing steps (fitting, background, masking) described? | C-PROCESSING 1 | Figs. 2–4 |
| P-9 | Do the features survive other fit choices; is raw data shown? | C-PROCESSING 2, 3 | Fig. 2 |
| P-10 | Do headline claims have more than one independent line of evidence? | C-EVIDENCE 2 | defects, origin |
| P-11 | Do abstract and conclusions stay within the results? | C-EVIDENCE 3 | abstract, conclusion |
| P-12 | Are any values beyond established limits? | C-EVIDENCE 4 | exciton binding energy |
| P-13 | Same samples and values in text, figures and captions? | C-CONSISTENCY 1 | all |
| P-14 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | slopes, Δn |
| P-15 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 2–4 |
| P-16 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Figs. 2–4 |
| P-17 | How many independent flakes and growths? | C-STATISTICS 1 | all |
| P-18 | Were representative spectra chosen by a stated rule; does scatter fit the noise? | C-STATISTICS 3, 4 | Figs. 2d,e, 3d–f |
| P-19 | Raman: are strain and doping separated using both E'2g and A1g positions? | ad hoc; Michail et al. [C-002] | Fig. 3 |
| P-20 | Raman: is the doping coefficient applied to A1g, with E'2g checked for consistency? | ad hoc; Chakraborty et al. [C-001] | p. 7 |
| P-21 | PL: is the trion/exciton splitting consistent with the claimed carrier-density change? | ad hoc; Mak et al. [C-003] | Fig. 2d,e |
| P-22 | Power series: is laser heating quantified and separated from photodoping, using both modes' temperature coefficients? | ad hoc; Lanzillo et al. [C-007] | Fig. 4 |
| P-23 | Is the defect density measured by a defect-specific probe? | ad hoc; Kim et al. used XPS [C-005] | F-01, F-03 |

Dropped: C-CONTROLS 2 (blinding and randomisation do not apply to mapping one flake; the choice of example spectra is covered by P-18). C-STATISTICS 2 (no significance tests are used).

## Part B: Reference triage

Records of refs. 5, 8, 10, 11, 32, 33 and 35 were checked with `verify_citations.py` against DOIs supplied by the reviewer: all match; no notice reported.

| Ref. | Role | Cited at | Record check | Priority |
|---|---|---|---|---|
| 33 (Chakraborty 2012) | theoretical basis and number (α) | p. 7 | matches | high |
| 34 (Kukucska 2017) | second source for α | p. 7 | not checked | medium |
| 5 (Michail 2016) | A1g doping and strain sensitivity | p. 7 | matches | high |
| 32 (Liu 2014) | strain geometry, used to set strain aside | p. 5 | matches | high |
| 11 (Hong 2015) | defect types; "range of values" for Δn | pp. 2, 7 | matches | medium |
| 10 (Mak 2013) | trions | p. 1–2 (background) | matches | medium |
| 8 (Mouri 2013) | doping changes PL | p. 1 | matches | low |
| 35 (Schmidt 1992) | power-law exponent | p. 8 | matches | medium |
| 36, 37 | power-induced red shift | p. 8 | not checked | medium |

Background, low priority, records not checked (no DOI or arXiv identifier given in the list): refs. 1–4, 6, 7, 9, 12–31.

Incomplete or placeholder citations: none. Several claims that lean on outside knowledge carry no citation (sulfur vacancies as donors, p. 7; exciton binding energy, p. 4; the three red-shift mechanisms, p. 7).

Relevant work not cited:
- Khalid et al. (arXiv:2309.14544): hybrid-functional calculations find chalcogen vacancies to be deep acceptors; bears on the donor premise.
- Kim et al. (arXiv:1409.5167): XPS-quantified sulfur deficiency in CVD MoS2 with non-uniform intra-flake PL; bears on novelty and on how sulfur deficiency is normally shown.
