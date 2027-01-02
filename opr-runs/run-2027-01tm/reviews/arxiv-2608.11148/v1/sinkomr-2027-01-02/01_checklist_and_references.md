# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply). Dropped from them: C-CONTROLS protection against expectation (no allocation or scoring step in this kind of experiment) is folded into P-11.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Is the scatter, noise and sample count enough for each feature claimed? | C-STATISTICS | Figs. 3-10 |
| P-2 | Are samples, compositions, values and units the same everywhere? | C-CONSISTENCY | whole paper |
| P-3 | Is there a control where the effect should be absent, measured the same way? | C-CONTROLS | x<0.25, x>0.45 |
| P-4 | Do derived quantities carry uncertainties? | C-UNCERTAINTY | F_z, MR depth, m*, δ |
| P-5 | Does more than one independent line support each headline claim, in proportion to its size? | C-EVIDENCE | headline claims |
| P-6 | Is the model/calculation sampling described and representative? | C-PROCESSING, C-EVIDENCE | DFT |
| P-7 | Can quoted numbers be recomputed from the paper's inputs? | C-CONSISTENCY | Fz, ΔE, μq, area |
| P-8 | Is each processing step described and the feature robust to it (background, derivative, indexing)? | C-PROCESSING | Figs. 7-9, S7 |
| P-9 | Is current jetting excluded on each sample carrying the claim, by potential probes at several positions? | ad hoc; benchmark dos Reis et al. (C-006), Liang et al. 2018 (C-008) | Figs. 3, 4, 6, S5 |
| P-10 | Are data and analysis available, with fit parameters and ranges? | C-AVAILABILITY | whole paper |
| P-11 | Do the Fermi surfaces separate Weyl nodes of opposite chirality (net Berry flux), as anomaly transport requires? | ad hoc; benchmark Son and Spivak (C-005) | Fig. 10, 11, SdH |

Techniques with ad hoc items: longitudinal magnetotransport (P-9, P-11); quantum-oscillation phase analysis (index convention, sign of the phase; benchmark Wang, Lu and Shen, C-004, under P-8); anomalous Hall extraction (benchmark Liang et al. 2017, C-001, under P-7 and P-8).

## Part B: Reference triage

The paper's list gives no DOIs. Identifiers below were supplied by the review and checked with `verify_citations.py`. The list repeats the numbers 3, 4, 5, 6 and 8 (main-text and supplement bibliography items merged): the second "3" is Liang et al. 2017, the second "4" Son and Spivak, the second "5" Lu and Shen.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [3] Liang et al., Sci. Adv. 3, e1602510 (2017) | basis of AHE method; distortion | p9, p22 | matches | none reported | high |
| [12] Lusakowski et al., PRB 98, 125203 (2018) | theoretical basis of window | p4, p7-8 | matches | none reported | high |
| [47] Lusakowski et al., PRB 103, 045202 (2021) | DFT method | p6, p30 | matches | none reported | high |
| [42] Królicka et al., PRB 112, 235207 (2025) | Fig. 1C data, pinning | p6-8, p28 | not checked (no record under the DOI tried; preprint arXiv:2508.07911 found by title) | not checked | high |
| [4] Son and Spivak, PRB 88, 104412 (2013) | theory of the anomaly | p5, S7 | matches | none reported | high |
| [5] Lu and Shen, PRB 92, 035203 (2015) | WAL form | p11, S7 | matches | none reported | medium |
| [24] Xiong et al., Science 350, 413 (2015) | misalignment sensitivity | p13 | matches | none reported | medium |
| [59] Liang et al., PRX 8, 031002 (2018) | current jetting | p18 | matches | none reported | medium |
| [65] dos Reis et al., NJP 18, 085006 (2016) | current jetting | p18 | matches | none reported | medium |
| [28] Hu et al., Sci. Rep. 6, 18674 (2016) | Maslov phase | p13, p21 | matches | none reported | medium |
| [13] Wang et al., Mater. Horiz. 6, 2124 (2019) | disorder-induced WSM | p3 | matches | none reported | low |

Also checked and matching (background, low): [19] Kim 2013, [31] Abrikosov 1998, [33] Sodemann and Fu 2015, [71] Haldane 2014, [75] Burke 1970. The remaining references carry no DOI or arXiv identifier in the paper and were not checked.

Incomplete citations in the text: the Y2Ir2O7 prediction and TaAs ARPES sentences (p5) have no citation; the parent-compound anisotropy "2.4-3.2" (p27) has none.

Relevant work not cited that a reader would expect: Wang, Lu and Shen, PRL 117, 077201 (2016), on oscillation phase shifts in 3D topological semimetals (C-004).
