# Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: temperature-dependent EXAFS, high-pressure EXAFS in a DAC, ratio (cumulant) analysis, atomistic simulation (EAM Monte Carlo, ML-potential MD). Ad hoc items were written for EXAFS disorder analysis and for the simulations. No core card was dropped; the expectation-protection item of C-CONTROLS and the image-duplication question of C-CONSISTENCY have little bearing on a spectroscopy study and are folded into P-3 and P-5.

| Id | Question | Source | Applies at |
|---|---|---|---|
| P-1 | Are data, code, fitted parameters and supplement available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline numbers carry uncertainties, with their origin and systematics stated? | C-UNCERTAINTY | Sec. III |
| P-3 | Is there a control or reference in which each anomaly should be absent, and are alternatives tested by measurement? | C-CONTROLS | Sec. III-IV |
| P-4 | Are processing steps (background, fit ranges, fixed parameters, linear combination) described and robust? | C-PROCESSING | Sec. II-III |
| P-5 | Do text, abstract, conclusions and figures agree, and can derived numbers be recomputed? | C-CONSISTENCY | whole paper |
| P-6 | Are conclusions matched to results, with independent lines of evidence? | C-EVIDENCE | abstract, Sec. V |
| P-7 | Are sample number and replication stated, and does scatter fit the error bars? | C-STATISTICS | Sec. II-III |
| P-8 | Is static disorder separated from thermal disorder before σ² is read as bond stiffness? Benchmark: Fornasini and Grisenti 2015 (doi:10.1107/S1600577515010759), who single out the vibrational part by temperature dependence. | ad hoc (EXAFS) | Sec. III D |
| P-9 | Where the pair distribution is non-Gaussian, is the fitted mean distance and σ² model justified (higher cumulants)? Benchmark: Dalba and Fornasini 1997 (doi:10.1107/S0909049597006900), cumulant approach. | ad hoc (EXAFS) | Sec. III C |
| P-10 | Is the EXAFS-crystallographic distance difference accounted for by perpendicular MSRD and skewness? Benchmark: Fornasini and Grisenti 2015. | ad hoc (EXAFS) | Sec. III C |
| P-11 | Is each simulation validated against known phase boundaries and phonons, with statistical uncertainty and transferable corrections? Benchmark: Deng et al. 2025 (doi:10.1038/s41524-024-01500-6) on systematic softening. | ad hoc (simulation) | Sec. III E |
| P-12 | Is prior vibrational work on Zr under pressure acknowledged? Benchmark: Olijnyk and Jephcoat 1997 (doi:10.1103/PhysRevB.56.10751). | ad hoc (high pressure) | Sec. I, IV |

## Part B: Reference triage

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [4] Anzellini 2020 | EOS anchoring every fit; transition pressures; TDEP statement | I-IV, Figs. 1, 4 | matches | published erratum, Phys. Rev. B 113, 179901 (2026), doi:10.1103/gwcx-xwhs (content not accessed) | high |
| [6] Dewaele 2016 | earlier XAS on α→ω; onset pressure; ms kinetics | I, IV | matches | none found | high |
| [5] Zhang 2005 | equilibrium boundary 2-3 GPa | I, IV | matches (doi:10.1016/j.jpcs.2005.03.004, found by title) | none found | medium |
| [7] Hellman 2011 | anharmonic stabilization of bcc | I, III C | matches | none found | medium |
| [8] Dalba 1997, [9] Fornasini 2015 | basis of MSRD analysis; offsets | I, II, III C | matches | none found | medium |
| [1] Sikka 1982 | ω-β mechanism | I, IV | matches | none found | medium |
| [23] Batatia 2023, [25] Deng 2025 | potential and its softening | II, III B | matches | none found | medium |

Background, low priority: [2], [3], [10], [11] (record found by title at doi:10.1080/08957959.2024.2364281), [12], [13] (Nature record carries a correction notice, doi:10.1038/421806b), [14], [15], [17], [18], [19], [20], [21], [22], [24]. [16] is the Supplemental Material placeholder.

Incomplete citations: [16] has "[URL will be inserted by publisher]".

Relevant work not cited: Olijnyk and Jephcoat, Phys. Rev. B 56, 10751 (1997), Raman phonons of Zr under pressure; a reader expects it because the paper reports α-phase bond softening and says the high-pressure data are almost entirely structural.
