# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply; dropped items: statistics 2 as a significance-test item, since no thresholds are used; controls 2 on blinding, not applicable to spectroscopy).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the same samples and values used everywhere? | C-CONSISTENCY | all |
| P-2 | Can derived numbers be recomputed? | C-CONSISTENCY | p. 5, Fig. 3, Methods |
| P-3 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1–4 |
| P-4 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 1, 2, ED 1, ED 2 |
| P-5 | Are there controls where the effect should be absent? | C-CONTROLS | Fig. 1d,e; B2g |
| P-6 | Are ordinary alternatives tested by measurement? | C-CONTROLS | headline interpretations |
| P-7 | Is evidence in proportion to each claim? | C-EVIDENCE | tier-3 claim |
| P-8 | Are there independent lines of evidence? | C-EVIDENCE | headline claims |
| P-9 | Are conclusions no stronger than results? | C-EVIDENCE | abstract, summary |
| P-10 | Are values within established limits? | C-EVIDENCE | gap ratios |
| P-11 | Are processing steps described? | C-PROCESSING | subtraction, shift, fits |
| P-12 | Are unprocessed data shown? | C-PROCESSING | ED Figs. 1, 2 |
| P-13 | Do features survive other processing choices? | C-PROCESSING | decompositions |
| P-14 | Is the number of crystals and spots per result stated? | C-STATISTICS | all |
| P-15 | Are analysis choices disclosed? | C-STATISTICS | fit models |
| P-16 | Does scatter fit the measurement? | C-STATISTICS | spectra |
| P-17 | Do reported quantities carry uncertainties? | C-UNCERTAINTY | energies, ratios |
| P-18 | Are uncertainties carried into derived values? | C-UNCERTAINTY | 2Δ/kBTc |
| P-19 | Is calibration described (pressure, temperature, energy)? | C-UNCERTAINTY | Methods |
| P-20 | Are data available? | C-AVAILABILITY | p. 17 |
| P-21 | Are code and analysis detail available? | C-AVAILABILITY | p. 17 |
| P-22 | Is the local sample temperature under laser illumination measured or bounded (Stokes/anti-Stokes or power series)? | ad hoc (Raman); benchmark C-011 | Fig. 1f, 4a |
| P-23 | Are polarization selection rules verified for the pressure-cell loading? | ad hoc (Raman in DAC); unverified judgement | ED Fig. 2 |
| P-24 | Is absence of a pair-breaking peak distinguished from absence of pairing (coherence, intensity, sensitivity)? | ad hoc (electronic Raman); benchmarks C-006, C-007 | p. 2, 5 |
| P-25 | Is heterogeneity sampled on its own length scale (spot statistics)? | ad hoc (high-pressure nickelates); benchmark C-002 | p. 5 |

Techniques with ad hoc items: electronic Raman scattering, high-pressure DAC measurement. The multiorbital calculation is checked through P-6, P-11 and P-15.

## Part B: Reference triage

Record checks by scripts/verify_citations.py for the references listed with a check of "matches"; all others are marked "not checked".

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 4 | source of the three Tc values and of the samples' method | p. 1, 2, 5, 8 | matches | none | high |
| 27 | theoretical basis of electronic Raman | p. 2, 3, 15 | matches | none | high |
| 28 | basis of the calculation and screening argument | p. 3, 15 | matches | none | high |
| 31 | source of tight-binding parameters | p. 3, 9 | matches | none | high |
| 50 | parallel Raman study | p. 7 (note added) | matches | none | high |
| 5 | heterogeneity argument | p. 1, 5 | matches | none | medium |
| 12 | PCAS gap, comparison | p. 2, 5 | matches | none | medium |
| 13 | PCAS gap, comparison | p. 2, 5 | matches | none | medium |
| 25 | benchmark ratios | p. 2, 5 | matches | none | medium |
| 14 | film gap, anisotropy comparison | p. 2, 3, 16 | matches | none | medium |
| 29 | basis of calculation | p. 3 | not checked | | low |

Other references, background, low priority. Matching records: 1, 2, 7, 17, 20, 26, 30, 42, 49, 59, 66, 67, 68, 70, 73. Ref 2 carries a publisher correction (doi:10.1038/s41586-026-10335-8); it is cited as background for film superconductivity. Not checked: 3, 6, 8–11, 15, 16, 18, 19, 21–24, 29, 32–41, 43–48, 51–58, 60–65, 69, 71, 72, 74–89.

Incomplete citations: Ref. 51 (supplementary information) has "URL to be inserted by the publisher".

Relevant uncited work: C-007 (Sacuto et al., arXiv:1103.5675), which discusses the loss of the Raman pair-breaking peak with loss of quasiparticle coherence in underdoped cuprates and bears on the reading of an absent peak.
