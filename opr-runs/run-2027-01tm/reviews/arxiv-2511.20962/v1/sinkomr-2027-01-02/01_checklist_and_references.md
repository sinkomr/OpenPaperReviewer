# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards: all seven apply. Dropped as not applicable: C-CONTROLS 2 (randomization and blinding) and C-STATISTICS 2 (significance thresholds).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY 2 | Figs. 2–4 |
| P-3 | Does each reported value carry an uncertainty? | C-UNCERTAINTY 1 | Tc, V_ANE |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY 2 | normalized loops, Tc |
| P-5 | Is calibration (thermometry, magnetometer) described? | C-UNCERTAINTY 3 | Figs. 1–4 |
| P-6 | Is there a control where the effect should be absent? | C-CONTROLS 1 | ANE setup |
| P-7 | Is each ordinary alternative tested by measurement? | C-CONTROLS 3 | interpretation |
| P-8 | Is every processing step described? | C-PROCESSING 1 | M, V_ANE |
| P-9 | Are unprocessed data shown? | C-PROCESSING 2 | Fig. 4 |
| P-10 | Do features survive processing choices? | C-PROCESSING 3 | Fig. 4 |
| P-11 | Is evidence strong enough for tier-3 claims? | C-EVIDENCE 1 | topology |
| P-12 | Does more than one kind of measurement support each headline claim? | C-EVIDENCE 2 | headline |
| P-13 | Do conclusions match results? | C-EVIDENCE 3 | abstract, conclusion |
| P-14 | Any value beyond established limits? | C-EVIDENCE 4 | strain, Tc |
| P-15 | Same samples and values everywhere? | C-CONSISTENCY 1 | whole paper |
| P-16 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | mismatch 4.91%, M units |
| P-17 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 1–4 |
| P-18 | Do separate panels show separate data? | C-CONSISTENCY 4 | Figs. 3, 4 |
| P-19 | Is the number of samples stated? | C-STATISTICS 1 | all |
| P-20 | Are analysis and display choices disclosed? | C-STATISTICS 3 | temperatures shown |
| P-21 | Does scatter fit the measurement? | C-STATISTICS 4 | Figs. 1–4 |
| P-22 | Is the Nernst coefficient obtained from the ∇T across the ferromagnet itself, with film/substrate geometry accounted for? | ad hoc (ANE); benchmark: Miyasato et al., PRL 99, 086602 (2007), which defines Qxy = −Ey/∂xT | Figs. 2–4 |
| P-23 | Is the anomalous part isolated at saturation (odd in H, ordinary part removed, extrapolated to H = 0)? | ad hoc (ANE); benchmark: same | Figs. 2–4 |
| P-24 | Is a mechanism decomposition made from αxy or σxy against σxx or ρxx, not from loop shape? | ad hoc (ANE/AHE); benchmarks: same; Haham et al., PRB 84, 174439 (2011) | skew/intrinsic claims |
| P-25 | Are epitaxy and strain state shown by XRD and reciprocal-space mapping on the measured films? | ad hoc (epitaxial films); benchmark: Ziese et al., PRB 81, 184418 (2010) (structural and anisotropy determination) | film claims |
| P-26 | Is anisotropy measured along at least two field directions? | ad hoc (magnetometry); benchmark: Kanbayasi, JPSJ 41, 1879 (1976) | anisotropy claims |

Techniques with ad hoc items: anomalous Nernst measurement (P-22 to P-24), epitaxial-film structure (P-25), magnetometry (P-26).

## Part B: Reference triage

All 66 references have DOIs (taken from the PDF's links). They were checked in one run of `verify_citations.py`: all 66 records match (first author, year). The reference list prints no titles, so titles could not be compared. One notice: [5] carries a correction (doi:10.1038/s41524-023-01132-2); it is background. No retractions found.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 57 Miyasato 2007 | comparison benchmark; theory (Mott) | p. 3 | matches | none | high |
| 37 Biswas 2020 | sole support for (111) XRD | p. 1 | matches | none | high |
| 53 Worledge 2000 | support for negative ZFC M | p. 3 | matches | none | high |
| 52 Sarkar 2013 | support for negative ZFC M | p. 3 | matches | none | high |
| 28 Ding 2023 | planar anisotropy; Weyl | pp. 2, 3, 4 | matches | none | high |
| 50 Ziese 2010 | planar anisotropy; MCA | p. 2 | matches | none | medium |
| 12 Kanbayasi 1976 | bulk uniaxial anisotropy | pp. 1, 2 | matches | none | medium |
| 63 Haham 2011 | loop area vs Berry curvature; skew form | p. 4 | matches | none | high |
| 64 Guin 2019 | nonlinear M dependence | p. 4 | matches | none | high |
| 13 Tian 2021 | anisotropy tunes Berry curvature | pp. 1, 3, 5 | matches | none | medium |
| 55 Ghosh 2018, 56 De 2021 | measurement method | p. 3 | matches | none | medium |
| 58 Guo 2023 | Onsager statement | p. 3 | matches | none | medium |
| 48 Kumar 1999, 49 Joy 1998 | ZFC–FC and anisotropy | p. 2 | matches | none | medium |
| 46 Fisher 1972 | finite-size Tc | p. 2 | matches | none | medium |
| 60 Chuang 2017 | ANE weighting | p. 3 | matches | none | medium |
| 26 Lin 2021 | Weyl nodes in (111) SRO | pp. 1, 4 | matches | none | medium |
| 45 Rastogi 2019 | (111) ferromagnetic metal; coherence | p. 2 | matches | none | medium |
| 22 Zhang 2020 | skyrmion and field | p. 5 | matches | none | low |

Background, low priority (records match): 1–11, 14–21, 23–25, 27, 29–36, 38–44, 47, 51, 54, 59, 61, 62, 65, 66.

Incomplete or placeholder citations: none. References 14 and 39 are the same work (Koster et al., RMP 84, 253).

Relevant work not cited: D. Kan and Y. Shimakawa, "Strain effect on thermoelectric properties of SrRuO3 epitaxial thin films", Appl. Phys. Lett. 115, 022403 (2019), doi:10.1063/1.5097927, which reports the anomalous Nernst effect of strained SrRuO3 films (the paper says the ANE "has remained largely unexplored"). J. Xia et al., Phys. Rev. B 79, 140407 (2009), arXiv:0811.0384, on the thickness dependence of Tc in SrRuO3 films.
