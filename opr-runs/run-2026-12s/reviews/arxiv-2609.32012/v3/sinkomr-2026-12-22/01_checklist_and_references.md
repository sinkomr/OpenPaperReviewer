# Checklist and reference triage

## Part A: Checklist
Techniques: low-temperature crystal structure; magnetotransport (anomalous Hall); thermodynamics (Cp, M); DFT/Wannier; Kondo-lattice model. Ad hoc items cover structure, Hall and calculations.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Data available? | C-AVAILABILITY | all |
| P-2 | Analysis reproducible from the description? | C-AVAILABILITY | Hall extraction, calculations |
| P-3 | Uncertainties stated? | C-UNCERTAINTY | sigma^A, gamma, TK |
| P-4 | Uncertainties and geometry propagated? | C-UNCERTAINTY | sigma_xy = rho_yx/rho_xx^2 |
| P-5 | Controls where the effect should be absent (LaGaGe Hall; achiral crystal)? | C-CONTROLS | Hall, chirality |
| P-6 | Ordinary alternatives tested by measurement? | C-CONTROLS | AHC crossover |
| P-7 | Processing steps described? | C-PROCESSING | symmetrisation, fits |
| P-8 | Results robust to fit window? | C-PROCESSING | sigma^A, gamma |
| P-9 | Evidence in proportion to tier-3 claims; independent probes? | C-EVIDENCE | cWKSM |
| P-10 | Conclusions no stronger than results? | C-EVIDENCE | abstract |
| P-11 | One value per quantity; figures consistent with text? | C-CONSISTENCY | TN, TK, legends |
| P-12 | Number of crystals and reproducibility stated? | C-STATISTICS | all |
| P-13 | Low-T diffraction on the measured crystals, enantiomer population given? | ad hoc (Scanlon, PRB 111, 184102) | A-01 |
| P-14 | AHE separated using M(H,T) (rho_yx = R0 H + Rs M), valid where M is unsaturated? | ad hoc (Nagaosa et al., RMP 82, 1539; Forslund et al., PRL 134, 126602) | Fig. 4a |
| P-15 | Scaling argument distinguishes side jump from intrinsic? | ad hoc (Nagaosa et al.) | C-07 |
| P-16 | Calculated AHC includes the time-reversal breaking that the observable requires? | ad hoc (Onsager symmetry; textbook, Nagaosa et al.) | Fig. S5 |
| P-17 | Is the itinerancy of 4f electrons checked independently of the model? | ad hoc (Li, DFT+DMFT, PRB 112, 115134) | D-02 |

Core items on blinding (C-CONTROLS 2) and calibration of randomised designs are dropped as not applicable.

## Part B: References

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [29] Scanlon PRB 111, 184102 | sole support for P43 transition (with thesis [36]) | p.1–2 | matches | none seen | high |
| [36] Scanlon thesis | structure, magnetic order | p.2, 4 | lookup failed (HTTP 429); not opened | — | high, not reached |
| [28] Iwasa PRM 7, 014201 | prior chiral Kondo report | p.1 | matches (text writes Ce3Ru4Sn13; record is Ce3Rh4Sn13) | none seen | high |
| [37] Xu CPL 43, 060705 | prior CeGaGe transport and calculation | p.2 | matches | none seen | high |
| [49] Li PRB 112, 115134 | Weyl crossings in I41md | p.4 | found under doi:10.1103/c4lz-k1vn | none seen | high |
| [63] Ram PRB 108, 024428 | listed; prior CeGaGe properties | reference list | matches | none seen | medium |
| [75] Forslund PRL 134, 126602 | basis of the extrapolation method | p.6 | found by OpenAlex | none seen | high |
| [73] Nagaosa RMP 82, 1539 | AHE regimes | p.6 | arXiv 0904.4154 read | none seen | high |
| [21] Lin arXiv:2602.22185 | cWKSM proposal | p.1–4 | matches | none | medium |
| [18] Cheng; [77] Cheng | background, AHA | p.1, 6 | match | none | low |

Other references: background, low priority, not checked.

Citation problems: [22] and [82] are "to appear"; ref. [3]/[5] and SM numbering are separate lists. [63] is in the list but its results (ferromagnetic order) are not discussed.

Uncited work: none beyond sources already in the reference list.
