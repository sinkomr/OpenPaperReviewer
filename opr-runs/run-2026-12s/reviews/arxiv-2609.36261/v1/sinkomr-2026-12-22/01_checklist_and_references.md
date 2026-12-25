# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: unpolarized SANS; SANS-based vector-field tomography with free-energy regularization; topological analysis of the reconstructed field (Q, emergent magnetic charge); Monte Carlo simulation. Ad hoc items are written for the last three.

No user concerns (standard review).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data, reconstructed volumes and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do quantities (Q, sizes, energies) carry uncertainties, and are they propagated? | C-UNCERTAINTY | Figs 2, 5; Table I; Supp. Table I |
| P-3 | Are the instrument settings and magnetization inputs described and calibrated? | C-UNCERTAINTY | pp.11-13 |
| P-4 | Is there a control in which the claimed structures should be absent (synthetic data with no skyrmionium or no monopole, repeated reconstructions)? | C-CONTROLS | Figs 2, 3 |
| P-5 | Are ordinary alternatives (non-uniqueness, noise, regularizer, seed) tested for each headline interpretation? | C-CONTROLS | Figs 2-5 |
| P-6 | Is every step from SANS image to magnetization described, including parameters? | C-PROCESSING | pp.11-13 |
| P-7 | Are the measured intensities and the reconstruction's fit to them shown? | C-PROCESSING | pp.11-13 |
| P-8 | Do features survive changes of seed, regularization weight and h? | C-PROCESSING | Figs 2-5 |
| P-9 | Is the evidence for tier-3 claims strong enough to exclude ordinary explanations? | C-EVIDENCE | abstract, p.5 |
| P-10 | Is more than one independent measurement behind each headline claim? | C-EVIDENCE | abstract |
| P-11 | Do the conclusions correspond to specific results, no more strongly stated? | C-EVIDENCE | pp.6-9 |
| P-12 | Are samples, settings and numbers the same everywhere? | C-CONSISTENCY | pp.3, 11 |
| P-13 | Can quoted derived numbers be recomputed? | C-CONSISTENCY | p.13 |
| P-14 | Do figures show what the text says, with units and scale bars? | C-CONSISTENCY | Figs 2-5 |
| P-15 | How many examples of each structure exist, and how were the shown ones chosen? | C-STATISTICS | Figs 2, 3, 5; Table I |
| P-16 | Is the spatial resolution along each axis stated, and is it finer than the features interpreted, given the angular range? | ad hoc; benchmark: Heacock et al. 2020 (resolution set by the momentum-transfer range probed), Wolf et al. 2019 (limited tilt range degrades resolution direction-dependently) | p.11; Figs 2, 3 |
| P-17 | Do the data determine a three-component field (number of unknowns vs data, phase loss, incoherent average over the illuminated volume)? | ad hoc; benchmark: Henderson et al., arXiv:2208.00023 | Figs 2-5 |
| P-18 | Has the method been shown on digital phantoms to recover the specific features claimed, here at this angular range? | ad hoc; benchmark: Henderson et al., arXiv:2208.00023 | p.11 |
| P-19 | Is a topological charge quoted only over regions where it is an invariant, and are point defects resolved over more than the voxel scale? | ad hoc; unverified judgement (standard topology) | Table I; Fig 3 |
| P-20 | Are features required by topology or imposed by the regularizer/seed distinguished from findings? | ad hoc; benchmark: Henderson et al., arXiv:2208.00023 (free-energy regularizer and DM-curl seed) | Figs 2c, 3, 5 |
| P-21 | Do the simulation parameters represent the sample, and is the comparison quantitative? | ad hoc; benchmark: Karube et al. 2020 (D, periodicity of Co8Zn8Mn4) | Fig 4; Supp. Fig 1 |

## Part B: Reference triage

Record checks by scripts/verify_citations.py on 2026-12-22 (DOI/arXiv records).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 21 | basis of the reconstruction method; sole support for "true 3D access" | pp.2, 11 | matches | none | high |
| 51 | basis of the reconstruction method | pp.2, 11 | matches | none | high |
| 55 | source of average magnetization and ordering history | pp.3, 13 | lookup failed (HTTP 429); arXiv:2010.11174 opened | none seen | medium |
| 56 | ordering procedure, disorder | pp.3, 7 | matches (title to compare by hand; arXiv:2112.08669 agrees) | none | medium |
| 57 | definition of bimerons; meron transitions | pp.4, 6 | matches | none | medium |
| 58 | "first proposed" meron-monopole coupling | p.6 | matches | none | medium |
| 65, 66 | bulk DMI supports skyrmioniums; destruction in tilted field | pp.6-7 | matches | none | medium |
| 67 | disorder mechanism for skyrmioniums | p.6 | matches | none | medium |
| 68 | site disorder in Co8Zn8Mn4 | p.7 | lookup failed (HTTP 429); arXiv:2008.05075 opened | none seen | medium |
| 30, 43, 69, 70 | horizontal-tube nucleation interpretation | p.7 | 30, 43 match; 69, 70 not checked | none found | medium |
| 36, 39, 5, 45 | background structures and applications | pp.2, 6-7 | match | 39 carries a publisher correction (doi:10.1038/s41565-021-00985-2); no claim leans on it | low |

Background, low priority, not checked unless listed above: 1-4, 6-20, 22-29, 31-35, 37, 38, 40-42, 44, 46-50, 52-54, 59-64, 69, 70 (10 and 25 were checked and match).

Incomplete or placeholder citations: none found in the text. Fig. 4 caption refers to panels "b-g" where the figure has b-e.

Uncited work a reader would expect: none named.
