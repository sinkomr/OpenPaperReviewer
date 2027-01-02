# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: spectroscopic ellipsometry with Drude-Lorentz modelling (ad hoc items), reflectance (FTIR, 635 nm; ad hoc), DFT optics (ad hoc). AFM: core cards only.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are raw data and fit inputs available in reusable form? | C-AVAILABILITY | Data statement |
| P-2 | Can the analysis be repeated from the description? | C-AVAILABILITY | Methods, SI S6, S7 |
| P-3 | Does each headline quantity carry an uncertainty? | C-UNCERTAINTY | Abstract, Table 1 |
| P-4 | Are uncertainties carried into derived quantities and window edges? | C-UNCERTAINTY | Q, R, windows |
| P-5 | Is instrument calibration described? | C-UNCERTAINTY | Methods |
| P-6 | Is there a control where the effect should be absent (isotropic or non-hyperbolic model)? | C-CONTROLS | SI S4 |
| P-7 | Were choices protected against expectation? | C-CONTROLS | Fit |
| P-8 | Are ordinary alternatives tested by measurement? | C-CONTROLS | Fit degeneracy |
| P-9 | Is every processing step described (bounds, starts, extrapolation)? | C-PROCESSING | Fit, Fig. 2F |
| P-10 | Are features robust to processing choices (oscillator number, starts)? | C-PROCESSING | Fit |
| P-11 | Is there more than one independent line of evidence per headline? | C-EVIDENCE | Abstract |
| P-12 | Do conclusions match results? | C-EVIDENCE | Abstract, conclusion |
| P-13 | Do values exceed established limits or benchmarks? | C-EVIDENCE | \|R\| |
| P-14 | Are samples and values the same everywhere? | C-CONSISTENCY | SiO2, flakes |
| P-15 | Can derived numbers be recomputed? | C-CONSISTENCY | Table 1, Qmax, R |
| P-16 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2, S5, S7 |
| P-17 | Is the number of independent samples stated? | C-STATISTICS | Flake |
| P-18 | Are fit quality and parameter correlations reported? | C-STATISTICS | Fit |
| P-19 | Is the sensitivity of Ψ, Δ to εc shown for this film and stack? | ad hoc; benchmark Ermolaev et al., doi:10.1038/s41467-021-21139-x (C-001) | Ellipsometry |
| P-20 | Is the optic axis and stack model justified (tilt, thickness)? | ad hoc; unverified judgement | SI S2–S3 |
| P-21 | Does an independent reflectance agree within its uncertainty, on the same sample? | ad hoc; unverified judgement | Figs. S5C, S7 |
| P-22 | Are DFT optics' broadening and intraband treatment stated? | ad hoc; unverified judgement | Methods |

The separate-data item of C-CONSISTENCY (repeated panels) is covered by P-16; no duplicated panels were seen. No core item dropped.

## Part B: Reference triage

Record check: `verify_citations.py` run on 43 references with identifiers (identifiers found by Crossref search where the list gives none). Title is not given in most entries, so matches are on authors and year.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [20] Ermolaev 2021 | support for the anisotropic extraction | p. 4 | matches | none | high |
| [19] Choi 2026 | support for the anisotropic extraction | p. 4 | matches | none | medium |
| [23] Bian 2016 | support for spectral-weight behaviour | p. 4 | matches | none | high |
| [15] Bian 2015 (arXiv form of [23]) | nodal line protection | pp. 2, 3 | matches | none | medium |
| [17] Kumar 2025 | lattice parameters | p. 2 | matches (online 2024) | none | medium |
| [18] Zhang 2019 | SOC gap trend | p. 3 | matches | none | medium |
| [31] Gjerding 2017 | DFT benchmark data in Fig. 4 | pp. 5–6 | matches | none | high |
| [10] Shao 2022 | nodal-metal comparison | pp. 2, 6 | matches | none | medium |
| [35] Munkhbat 2022 | Fig. 4 data | p. 5 | matches | none | medium |
| [24] Esslinger 2014 | Fig. 4 data; Bi2Se3 sensitivity | p. 5 | matches | none | medium |
| [39] Korzeb 2015 | Q framework | p. 6 | matches | none | medium |
| [25] Maurya 2021, [26] Lingstädt 2021, [27] Koc 2014 | Bi2Se3 sensitivity | p. 5 | matches | none | medium |

Other references, background, low priority: [1]–[9], [11]–[14], [16], [21], [22], [28], [32]–[34], [36]–[38], [40]–[43]. [13] carries an erratum (doi:10.1038/nphoton.2013.347), background use only. [29]: the identifier tried returned another work; record not checked. [30]: year differs by online/issue date (2014/2015).

Incomplete citations: [15] "arXiv: Mesoscale and Nanoscale Physics 2015" has no identifier and duplicates [23]; [10], [15], [20], [23] abbreviated to "et al."; [17] and [30] lack article numbers or year.

Relevant uncited work: none that can be named with confidence. A web search found no prior experimental optical study of PbTaSe2.
