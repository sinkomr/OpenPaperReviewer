# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: time-resolved ARPES with coherent-oscillation Fourier analysis (ad hoc items P-12 to P-16) and frozen-phonon DFT (P-17 to P-19). Static ARPES linear dichroism is used only for band selection and gets no ad hoc items. All core cards apply; no core item is dropped.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis code available? | C-AVAILABILITY | whole paper |
| P-2 | Is supplementary material that carries claims available? | C-AVAILABILITY | DFT, K compound, fits |
| P-3 | Do quoted ratios carry uncertainties with a stated origin, propagated? | C-UNCERTAINTY | p. 3 |
| P-4 | Is there a comparison where the effect should be absent? | C-CONTROLS | Figs. 2–4 |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | mode assignment |
| P-6 | Is every processing step described and robust to its parameters? | C-PROCESSING | Figs. 2–4 |
| P-7 | Is each concluding statement matched to a result? | C-EVIDENCE | abstract, p. 5 |
| P-8 | Do numbers, samples and figures agree with each other? | C-CONSISTENCY | whole paper |
| P-9 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 2e, 3b |
| P-10 | Is the number of independent runs or samples stated? | C-STATISTICS | Figs. 2–4 |
| P-11 | Were windows and comparisons fixed or all disclosed? | C-STATISTICS | p. 3 |
| P-12 | Is each spectral peak compared with the noise floor of the same spectrum? | ad hoc; unverified judgement | Figs. 2e, 3b,c, 4 |
| P-13 | Is the time resolution adequate for the periods discussed, and its attenuation considered? | ad hoc; benchmark C-006 (instrument paper) | p. 2 |
| P-14 | Are frequency bins and delay windows equal for spectra that are compared? | ad hoc; unverified judgement | Figs. 3, 4 |
| P-15 | Are oscillation amplitudes compared between bands measured under matched excitation and analysis? | ad hoc; benchmark C-011 | pp. 3–4 |
| P-16 | Is the temperature dependence sampled finely enough to identify the mode? | ad hoc; benchmark C-004 | p. 3 |
| P-17 | Are DFT shifts evaluated at the momentum and energy where the bands were measured? | ad hoc; unverified judgement | Fig. 3d |
| P-18 | Are the frozen displacement, CDW structure and computational settings stated? | ad hoc; benchmark C-005 (CDW stacking changes calculated modes) | p. 3 |
| P-19 | Do the plotted DFT shifts reproduce the quoted ratios? | ad hoc; arithmetic | Fig. 3d |

## Part B: Reference triage

Records were looked up with `verify_citations.py` for references with a DOI or arXiv identifier.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [23] Zhong 2023 | source of 13 meV Eliashberg mode and Nb result | pp. 1, 5 | matches | none found | high |
| [30] Liu 2022 | Raman amplitude mode; displacement pattern for DFT mode | pp. 1, 3, 4 | matches | none found | high |
| [31] He 2024 | Raman softening, damping, Fano | pp. 1, 3 | matches | none found | high |
| [33] Ratcliff 2021 | 1.3 THz folded phonon; coherent 3.1 THz | pp. 1, 3 | matches | none found | high |
| [34] Deng 2025 (PRB 112) | 103 cm⁻¹ mode; coherent modes | pp. 1, 3 | not checked (no DOI in the list; no title to search) | — | medium |
| [35] Deng 2025 (PRB 111) | KV3Sb5 folded phonon, 3.1 THz, 3.5 THz | pp. 4–5 | matches | none found | high |
| [36] Azoury 2023 | earlier tr-ARPES amplitude modes | p. 1 | matches | none found | medium |
| [40] Gerber 2017 | basis of deformation-potential method | pp. 2, 4 | matches | none found | medium |
| [43] Dufresne 2024 | instrument | p. 2 | matches | none found | medium |
| [46] Wu 2021 | theory of nesting | p. 4 | matches | none found | medium |
| [47] Fu 2025 | theory: sublattice and bond order | p. 4 | matches | none found | high |
| [48] Zhan 2026 | theory: sublattice and bond order | p. 4 | not found by DOI built from volume and page | — | medium |
| [49] Oh 2026 | KV3Sb5 amplitude mode | p. 4 | matches | none found | medium |

Background, low priority: [1] matches; [5], [9], [22] match (arXiv records); [2]–[4], [6]–[8], [10]–[21], [24]–[29], [32], [37]–[39], [41], [42], [44], [45], [50]–[52] not checked.

Incomplete or placeholder citations: none found.

Relevant work not cited: none identified.
