# Checklist and reference triage

## Part A: Checklist

Techniques: angle-resolved second-harmonic transport (ad hoc items written), resistivity scaling analysis (ad hoc), STEM handedness determination (ad hoc), DFT/Wannier BCD calculation (ad hoc).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data or code available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to recompute χ and D? | C-AVAILABILITY | pp. 7–10 |
| P-3 | Does each quantity carry an uncertainty, propagated to derived values? | C-UNCERTAINTY | Tables 1, 2, S1, S2 |
| P-4 | Is instrument and geometry calibration described? | C-UNCERTAINTY | Eq. (3), Methods |
| P-5 | Is there a control where the effect should vanish? | C-CONTROLS | Fig. 2 |
| P-6 | Are ordinary alternatives (contact rectification, thermal, extrinsic scattering, leakage of V_in) tested? | C-CONTROLS | Figs. 2, 4 |
| P-7 | Are fits and fit ranges stated and robust? | C-PROCESSING | Figs. 2e, 4, S1, S3 |
| P-8 | Do tier-3 claims have evidence in proportion, from independent lines? | C-EVIDENCE | BCD claims |
| P-9 | Are conclusions no stronger than results? | C-EVIDENCE | abstract, conclusion |
| P-10 | Are values consistent across text, figures, tables, SI? | C-CONSISTENCY | all |
| P-11 | Can derived numbers be recomputed? | C-CONSISTENCY | D, τ, β, γ, δ |
| P-12 | Do separate panels show different data? | C-CONSISTENCY | Figs. 4 and S3 |
| P-13 | Is the number of independent devices stated? | C-STATISTICS | all transport |
| P-14 | Is scatter consistent with measurement noise? | C-STATISTICS | Figs. 2, S1 |
| P-15 | Are frequency independence, lock-in phase and lead-reversal behaviour of V2ω shown? | ad hoc; benchmark Ma et al. 2019 (C-009) | Fig. 2 |
| P-16 | Does the scaling analysis separate intrinsic from extrinsic terms with uncertainties? | ad hoc; benchmark Du et al. 2019 (C-008) | Fig. 4, Table 2 |
| P-17 | Is handedness determined with a stated tilt direction, compared with models, on the measured devices? | ad hoc; benchmark Dong and Ma 2020 (C-007) | Fig. 2a |
| P-18 | Is the computed BCD compared with experiment at the sample's Fermi level and with earlier calculations? | ad hoc; benchmark Tsirkin et al. 2018 (C-002) | Fig. 3d, Table 1 |

No core card dropped. There were no user concerns.

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 17 Sodemann and Fu 2015 | theoretical basis, Eq. (1) | p. 5 | matches | none seen | high |
| 41 Suárez-Rodríguez et al. 2024 | tensor, scaling form, in-plane mechanism, prior work | pp. 4, 6, 11, SI | matches | none seen | high |
| 42 Cheng et al. 2024 | prior work; comparison of in-plane size | pp. 4, 8 | the paper prints no identifier; DOI 10.1038/s41467-024-49706-y found by title | none seen | medium |
| 30 Niu et al. 2023 | prior work | p. 4 | matches | none seen | medium |
| 43 Nomoto et al. 2025 | prior work | p. 4 | matches (title search) | none seen | medium |
| 45 Dong and Ma 2020 | basis of handedness method | p. 5 | matches | none seen | high |
| 46 Du et al. 2019 | basis of scaling law | p. 10, SI | matches | none seen | high |
| 22 Okyay et al. 2022 | support for a statement about BCD | p. 3 | matches | none seen | low |
| 10 Kim et al. 2025 | background: quantum metric by ARPES | p. 3 | matches | none seen | low |

Records checked by script and matching: 9, 18, 19, 44, 47, 34, 36 (background, low). Other background references carry no identifier and were not checked.

Incomplete citations in the text: none found. Supplementary reference list is numbered separately (1–3).

Relevant work not cited: Tsirkin, Aguado Puente and Souza, "Gyrotropic effects in trigonal tellurium studied from first principles" (C-002), which computes the Te BCD for p-doped samples; a reader would expect it next to Fig. 3d.
