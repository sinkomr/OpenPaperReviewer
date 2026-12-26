# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: s-NIXS orbital imaging (ad hoc items written), single-crystal XRD (none needed beyond core items).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis code available? | C-AVAILABILITY | p. 5 |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | SM 1–4 |
| P-3 | Are uncertainties stated, with their origin? | C-UNCERTAINTY | Eq. (2), Table S2 |
| P-4 | Are they carried into derived quantities, including model assumptions? | C-UNCERTAINTY | Eq. (2) |
| P-5 | Is energy, angle and resolution calibration described? | C-UNCERTAINTY | SM 1–2 |
| P-6 | Is there a control where the effect should be absent? | C-CONTROLS | Fig. S1 |
| P-7 | Were analysis choices protected against expectation? | C-CONTROLS | SM 4 |
| P-8 | Are ordinary alternatives tested by measurement or analysis? | C-CONTROLS | pp. 2–5 |
| P-9 | Is every processing step described? | C-PROCESSING | SM 1–3 |
| P-10 | Are unprocessed data shown? | C-PROCESSING | Fig. 2a, S2 |
| P-11 | Does the result survive processing changes? | C-PROCESSING | Table S2 |
| P-12 | Is the evidence proportionate to the claim? | C-EVIDENCE | abstract |
| P-13 | Is there a second independent line of evidence? | C-EVIDENCE | whole |
| P-14 | Do conclusions match results? | C-EVIDENCE | abstract, summary |
| P-15 | Are values within established limits? | C-EVIDENCE | whole |
| P-16 | Same sample and values everywhere? | C-CONSISTENCY | whole |
| P-17 | Can derived numbers be recomputed? | C-CONSISTENCY | pp. 2–5 |
| P-18 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1–3, S1–S4 |
| P-19 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 2, S2 |
| P-20 | Is the number of independent units stated? | C-STATISTICS | SM 1 |
| P-21 | Are effect sizes given with uncertainties? | C-STATISTICS | p. 3 |
| P-22 | Are exclusions and analysis choices disclosed? | C-STATISTICS | SM 4 |
| P-23 | Does the scatter fit the stated noise? | C-STATISTICS | Fig. 3 |
| P-24 | Is the integrated M1 intensity extracted without assuming the same line shape for every q direction? (benchmark: Abarca Morales et al., arXiv:2606.06144, which reports orbital-dependent M1 energies; Yavaş et al. 2019, which uses integrated intensities) | ad hoc | SM 3 |
| P-25 | Is the La (or other) reference shown to be isotropic and free of Ni-region leakage? (same benchmarks) | ad hoc | SM 2 |
| P-26 | Are twin domains and off-diagonal orbital terms controlled? (benchmark: Yavaş et al. 2019 for the single-orbital-axis imaging principle; unverified judgement for the twin part) | ad hoc | p. 2 |
| P-27 | Is a ratio of orbital holes kept distinct from absolute hole number and valence? (unverified judgement; follows from normalisation) | ad hoc | pp. 3–5 |

No core-card item was dropped.

## Part B: Reference triage

Record check: all references with a DOI or arXiv id (1–24, 26–29, 31–34) were looked up with verify_citations.py and match. Notices: correction on [8] (doi:10.1038/s41586-026-10335-8) and on [23] (doi:10.1038/s41467-024-54993-6); neither carries a claim examined here as sole support. [25] has no identifier in the paper; found as arXiv:2609.04532 by title. [30] is the paper's own supplement (placeholder URL). [35] not checked (no DOI in the list; background).

| Ref | Role | Where cited | Priority |
|---|---|---|---|
| 11 | sole support for "equal-occupation model" | pp. 1, 5 | high |
| 14, 15 | sole support for the pairing conclusion | pp. 1, 5 | high |
| 17 | DMFT ratio 0.87 and d count | pp. 1, 3 | high |
| 27 | basis of the method | pp. 1–2 | high |
| 28 | method applied to nickelates | p. 1 | high |
| 16 | theoretical support for d8 | p. 3 | medium |
| 18 | d8 dominance | p. 1 | medium |
| 22 | EELS ligand holes, vacancy argument | pp. 1, 4 | medium |
| 25 | weak orbital polarization | pp. 1, 3 | medium |
| 7 | sample and Tc | pp. 1–2 | medium |
| 13 | pairing class | p. 1 | medium |
| 24 | holes in both eg | pp. 1, 3 | medium |
| 19–21, 29 | context | pp. 1–2 | medium |

Background, low priority (records match): 1–6, 8–10, 12, 23, 26, 31–34.

No placeholder citation in the main list other than the URL in [30]. No uncited work is proposed.
