# Checklist and reference triage

## Part A: Checklist

Techniques behind the headline claims: dc magnetization, ac susceptibility, magnetotransport with Hall decomposition, anomalous Hall scaling, DFT Berry-curvature calculation. Ad hoc items are written for the last four.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data and any code available? | C-AVAILABILITY | whole paper |
| P-2 | Is code for the analysis and DFT described or available? | C-AVAILABILITY | SI |
| P-3 | Do samples and values agree between sections? | C-CONSISTENCY | text, SI |
| P-4 | Can quoted numbers be recomputed from the paper? | C-CONSISTENCY | pp. 7-9 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2-4 |
| P-6 | Are measurements presented as separate really separate? | C-CONSISTENCY | Figs. 1-3 |
| P-7 | Are there control comparisons for each effect? | C-CONTROLS | S10, U scan |
| P-8 | Was the analysis protected against expectation? | C-CONTROLS | Hall decomposition |
| P-9 | Were alternative explanations tested? | C-CONTROLS | glass, rho^T |
| P-10 | Does evidence strength match claim strength? | C-EVIDENCE | abstract, conclusions |
| P-11 | Are there independent lines of evidence? | C-EVIDENCE | spin texture |
| P-12 | Are conclusions matched to results? | C-EVIDENCE | p. 11 |
| P-13 | Are values checked against known limits? | C-EVIDENCE | densities, AHC |
| P-14 | Are processing steps described? | C-PROCESSING | S12 |
| P-15 | Is unprocessed data shown? | C-PROCESSING | Figs. 3b, S12 |
| P-16 | Is the result robust to processing choices? | C-PROCESSING | Hall decomposition, fits |
| P-17 | Is the number of samples and unit stated? | C-STATISTICS | methods |
| P-18 | Are effect sizes given? | C-STATISTICS | MR, Hall |
| P-19 | Are analysis and fit choices justified? | C-STATISTICS | ac, TYJ fits |
| P-20 | Is scatter shown or quantified? | C-STATISTICS | Fig. 3g-i |
| P-21 | Are uncertainties stated? | C-UNCERTAINTY | headline values |
| P-22 | Are uncertainties propagated? | C-UNCERTAINTY | AHC decomposition |
| P-23 | Is calibration or geometry uncertainty addressed? | C-UNCERTAINTY | resistivity |
| P-24 | Is the conductivity tensor inverted with both in-plane resistivities for an orthorhombic crystal? | ad hoc (matrix inversion; derivation in claim E-01) | p. 7 |
| P-25 | Is a glass transition shown by more than one dynamic measure (chi'', frequency span, relaxation or memory)? | ad hoc: Topping and Blundell, doi:10.1088/1361-648X/aaed96 | pp. 5-6 |
| P-26 | Is a topological or spin-texture Hall signal separated from inhomogeneous or multi-channel anomalous Hall effect? | ad hoc: Kimbell et al., doi:10.1038/s43246-022-00238-2 | pp. 8-9 |
| P-27 | Is anomalous Hall scaling applied within its assumptions (disorder and phonon scattering in a fixed magnetic state)? | ad hoc: Hou et al., doi:10.1103/PhysRevLett.114.217203 | p. 9 |
| P-28 | Are DFT results compared with experiment in sign, size and magnetic state? | ad hoc (unverified judgement) | p. 10 |

No core card was dropped.

## Part B: Reference triage

The paper gives no DOIs, so records were looked up by title and identifier.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [80] Sharma et al. 2026 | comparison for calculated AHC; same compound | p. 9-10 | matches (doi:10.1103/bnvq-rbdc) | none found | high |
| [13] Cheng et al. | support for spin textures, small electron pocket | pp. 2, 4, 8 | matches (arXiv:2409.01365) | none found | high |
| [16] Guo et al. 2025 | support for bubble domains and spin texture | pp. 2, 8 | matches (doi:10.1103/mryp-krmp) | none found | high |
| [51] Vistoli et al. 2019 | source of comparison values for rho^T, and 4 pi R_s method | pp. 8-9 | matches (doi:10.1038/s41567-018-0307-5) | correction (doi:10.1038/s41567-018-0357-8) | high |
| [28] Hou et al. 2015 | basis of scaling analysis | p. 9 | matches (doi:10.1103/PhysRevLett.114.217203) | none found | high |
| [57] Onoda et al. 2006 | side-jump estimate | p. 9 | matches (doi:10.1103/PhysRevLett.97.126602) | none found | medium |
| [44] Anand et al. 2012 | critical slowing-down method | p. 5 | matches (doi:10.1103/PhysRevB.85.014418) | none found | medium |
| [14] Ortiz et al. 2023 | earlier characterization, Ti states | pp. 2-4 | matches (doi:10.1021/acs.chemmater.3c02289) | none found | medium |
| [18] Han et al. 2025 | earlier study of the compound | p. 2 | matches (arXiv:2503.05545) | none found | medium |
| [24] Nagaosa et al. 2010 | AHE background and scaling regimes | SI, p. 9 | matches (doi:10.1103/RevModPhys.82.1539) | none found | medium |

Background references (low priority): the others. Looked up and matching: [2], [3], [29], [63]. The rest were not checked (no DOI or arXiv identifier in the list).

Incomplete or placeholder citations: [19] gives "[URL]" for the Supplementary Information. [61] and [64] appear to be the same work, as do [29] and [52].

Uncited work: none named. The experimental AHC of [80] is cited work that the paper does not report (see the registry, claims E-01 and F-03).
