# Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply). Image-duplication item: applied to the data maps and traces. Blinding/randomization (C-CONTROLS 2): dropped, a single-group spectroscopy study.

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are data and analysis code available or described well enough to repeat? | C-AVAILABILITY | Secs. II, III.C |
| P-2 | Does each headline quantity carry an uncertainty, with model assumptions propagated? | C-UNCERTAINTY | Tables II, III, abstract |
| P-3 | Is there a comparison or null that separates each effect from alternatives? | C-CONTROLS | Secs. III, IV |
| P-4 | Are processing and fitting steps described, and do conclusions survive other choices? | C-PROCESSING | Figs. 5-8 |
| P-5 | Do conclusions match results, and is there more than one line of evidence? | C-EVIDENCE | abstract, Sec. V |
| P-6 | Do values agree between text, tables and figures, and do recomputed numbers follow? | C-CONSISTENCY | throughout |
| P-7 | Is the number of samples stated and the scatter consistent with the noise? | C-STATISTICS | Sec. II, Figs. 5, 7 |
| P-8 | Is a g-factor extracted from luminescence compared with the directly measured Zeeman splitting of the line? | ad hoc (magneto-PL); benchmark: Snelling et al. 1992 [C-011] | Figs. 2, 7, 8b |
| P-9 | Is diamagnetic-shift localization analysis referred to the free-exciton size, with Coulomb interaction considered? | ad hoc (magneto-PL); benchmark: Nash et al. 1989 [C-010] | Eq. 14, Table III |
| P-10 | Are lifetimes near the instrument response extracted by convolution with a measured response, and is its width stated? | ad hoc (TRPL); benchmark: Masson et al. 2026 [C-002] | Sec. III, Fig. 5 |

Techniques the paper uses: magneto-PL, time-resolved PL, rate-equation modelling. Ad hoc items written for the first two; the model is covered by the core cards.

## Part B: Reference triage

Record checks: Crossref search and `verify_citations.py` on DOIs found by title search (arXiv id for [13]). Refs. 19, 39, 52, 59 used DOIs supplied from recall, which the lookup then matched.

| Ref. | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [2] Michl 2023 | QD lifetime; slow QD rise and transfer | pp. 1, 2, 4 | matches | none found | high |
| [15] Masson 2026 | slow-transfer regime; secondary capture | pp. 2, 4 | matches | none found | high |
| [26] Oueslati 1988 | basis of the kinetic model | pp. 3, 6 | matches | none found | high |
| [31] Giugno 1995 | comparison for reduced mass | p. 9 | matches | none found | medium |
| [22] Ferrini 1999 | 8 meV linewidth comparison | pp. 3, 4 | matches | none found | medium |
| [55] Llorens 2019 | Fock-Darwin expression | p. 9 | matches | none found | medium |
| [3] Leguay 2024 | 5 meV barrier, tenfold QD PL rise | pp. 2, 4 | matches | none found | medium |
| [1] Chellu 2021 | growth, density, P3 assignment | pp. 2-4 | matches | none found | medium |
| [30] Nash 1989 | diamagnetism as a localization probe | pp. 3, 5 | matches | none found | medium |
| [43] Ubyivovk 2003 | 0.4 meV linewidth comparison | p. 4 | matches | none found | medium |
| [53] Jacobson 2005 | sigmoidal DOS | p. 6 | matches | none found | medium |

Background, low priority (records match unless noted): [4]-[12], [14], [16]-[21], [23]-[25], [28], [29], [32]-[42], [44]-[52], [54], [56]-[58], [60]-[62]. [13]: cited as an arXiv preprint; a journal version with a different title now exists (Mater. Quantum Technol. 6, 035001, 2026). [27]: record found by title search (Golub 1998); the automated DOI lookup could not parse its identifier. [59]: has a published erratum, Phys. Rev. Lett. 99, 179901 (2007); no claim rests on it alone.

Incomplete or placeholder citations: none found.

Relevant work not cited: none that the review can name and has checked.
