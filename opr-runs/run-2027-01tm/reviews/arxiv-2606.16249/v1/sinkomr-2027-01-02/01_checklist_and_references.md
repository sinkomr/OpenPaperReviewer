# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: multicarrier Hall analysis, Seebeck and Nernst thermoelectric measurement, magnetization and resistivity, EDS, DFT. Ad hoc items are written for the Hall analysis, the thermoelectric measurements and the Nernst scaling. No user concerns.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data and analysis available? | C-AVAILABILITY | whole paper |
| P-2 | Does each derived quantity carry an uncertainty, propagated from its inputs? | C-UNCERTAINTY | n, μ, Se, ν, EF |
| P-3 | Is calibration of thermometry and geometry described? | C-UNCERTAINTY | Sxx, Sxy, ρ |
| P-4 | Are alternatives to each headline interpretation tested by a measurement? | C-CONTROLS | carriers, Nernst |
| P-5 | Are the processing steps (antisymmetrization, conversion to σxy, fit ranges) described? | C-PROCESSING | Figs. 2, 3 |
| P-6 | Do the conclusions survive other reasonable choices (fit range, all temperatures)? | C-PROCESSING | Figs. 3d, 3e |
| P-7 | Does each conclusion match a result, no more strongly? | C-EVIDENCE | abstract, summary |
| P-8 | Does more than one independent measurement support each headline claim? | C-EVIDENCE | carrier densities, EF |
| P-9 | Do values agree everywhere they appear and recompute from their inputs? | C-CONSISTENCY | all |
| P-10 | Do the figures show what the text says? | C-CONSISTENCY | Figs. 2-3, S2, S3 |
| P-11 | Is the number of samples stated? | C-STATISTICS | all |
| P-12 | Do the fitted two-carrier parameters reproduce σxx(B) and σxy(B) together? | ad hoc (Hall), unverified judgement | Figs. 1c, 2 |
| P-13 | Is the thermoelectric setup described, with field odd/even separation? | ad hoc (thermoelectric), unverified judgement | Sxx, Sxy |
| P-14 | Is ν/T ∝ μ/EF applied where it holds (low temperature, degenerate carriers)? | ad hoc (Nernst), Behnia and Aubin, arXiv:1601.06647 | Fig. 3e |
| P-15 | Are low-carrier pockets confirmed independently (quantum oscillations, ARPES, DFT density)? | ad hoc (Hall), unverified judgement | electron pocket |

The core card on protection against expectation (randomization, blinding) is dropped as not applicable to a transport study of this kind.

## Part B: Reference triage

Record checks by scripts/verify_citations.py (DOI lookup). "Not checked" means no identifier was looked up.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [16] Takahashi 2023 | source of γ (EF,tot); superconductivity | pp. 2, 5, 7, 10 | matches | none found | high |
| [14] Behnia, Aubin 2016 | theoretical basis and benchmark line and points of Fig. 3e | pp. 1, 4 | matches | none found | high |
| [13] Behnia 2009 | basis of single-band scaling | pp. 1, 5 | matches | none found | medium |
| [17] Lipika et al. 2026 | phase diagram | p. 1 | DOI as built from volume/article number not registered (the journal's DOI is 10.1103/dt26-56xc); preprint arXiv:2601.17475 found | none found | high (same compound, carrier data) |
| [18] Chi, Xu 2024 | band structure: small electron pocket | pp. 1-2 | matches | none found | high |
| [22] Ding 2019 | comparison: Co3Sn2S2 3 µV/K | p. 4 | matches | none found | medium |
| [23] Sakai 2018 | comparison: Co2MnGa 6 µV/K | p. 4 | matches (author names are garbled in the printed list) | none found | medium |
| [19], [20] | band structure and topology | pp. 1-2 | matches | none found | low |

Other references, background or low priority: [1]-[3], [5], [6], [8], [10]-[12], [21], [24]-[27], [29], [31]-[33] match; [34] matches and its record carries a published correction (doi:10.1063/1.2204597), which no claim leans on; [4], [7], [9], [28], [30] not checked; [15] is the supplement.

Incomplete or placeholder citations: none. "Tab. S2" (p. 7) does not exist.

Relevant work not cited: Lipika, Sneh, Singh et al., arXiv:2604.25365 (April 2026), on EuAuBi: reports that the superconductivity of Bi-flux crystals is extrinsic (Au2Bi) and gives γ = 0.1 mJ mol^-1 K^-2 for Pb-flux crystals. A reader would expect it because it bears on the sample and on γ. It is a preprint.
