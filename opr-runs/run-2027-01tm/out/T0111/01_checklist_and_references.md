# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: ultrafast pump-probe coherent-phonon reflectivity; phonon anharmonicity fitting (Klemens, Balkanski); electron-phonon self-energy fitting. Ad hoc items were written for all three.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data or code available? | C-AVAILABILITY | whole paper |
| P-2 | Do reported quantities carry uncertainties, carried into fit parameters and derived fractions? | C-UNCERTAINTY | Figs. 3, 5; p. 4 |
| P-3 | Is heating and instrument calibration quantified well enough for the temperature axis? | C-UNCERTAINTY | Appendix A |
| P-4 | Is there a control in which the anomaly should be absent? | C-CONTROLS | Figs. 3, 5 |
| P-5 | Are ordinary alternatives to phonon-electron scattering tested? | C-CONTROLS | p. 4-5 |
| P-6 | Is every processing and fitting step described (background, window, fixed parameters)? | C-PROCESSING | Eq. (1)-(9) |
| P-7 | Do conclusions survive other reasonable fit choices? | C-PROCESSING | Figs. 3, 5 |
| P-8 | Does each conclusion match a result, no more strongly? | C-EVIDENCE | abstract, conclusion |
| P-9 | Do values agree between text, figures and captions, and can derived numbers be recomputed? | C-CONSISTENCY | p. 2-6 |
| P-10 | Number of samples and repeat runs; is run-to-run spread smaller than the effects? | C-STATISTICS | p. 1, p. 5 |
| P-11 | Do the Bose and Fermi factors use the phonon energy hν consistent with the frequency used in the time-domain fit? | ad hoc (unverified judgement: definition E = hν) | Eqs. (1)-(9) |
| P-12 | Are kinematically allowed anharmonic channels checked against the phonon dispersion? | ad hoc (Jiang et al. dispersion, C-006) | p. 4 |
| P-13 | Is the electron-phonon frequency shift the Kramers-Kronig partner of the linewidth? | ad hoc (Lazzeri and Mauri, C-011) | Eqs. (8), (9) |
| P-14 | Are the free parameters of the phonon-electron term (ħω_a) reported and constrained by the data? | ad hoc (Osterhoudt et al. report ω_a, C-004) | Eqs. (8), (9) |
| P-15 | Are pump-induced carrier density and cumulative heating estimated for the fluence series? | ad hoc (He et al. discuss heating and fluence softening in WTe2, C-005) | Fig. 5 |

No core card was dropped. The blinding and randomization items of C-CONTROLS do not apply.

## Part B: Reference triage

The record lookup (`verify_citations.py`) was run on 42 identifiers; 39 match. The three "not found" (refs. 9, 23, 43) were identifiers guessed by this review, because the paper prints none. Refs. 9 and 43 were located by search (DOI 10.1103/pg5k-2jmr; DOI 10.1021/acsnano.5c00744); ref. 23 was not checked. No notices were reported by the lookup.

| Ref | Role | Where | Priority |
|---|---|---|---|
| 5 | Lifshitz temperature 160 K; bulk comparison | p. 1, 5 | high |
| 14 | support for three-phonon being kinematically difficult | p. 4 | medium |
| 17 | sole support for strong ω2 coupling | p. 4 | high |
| 19 | ω1 anharmonic decay | p. 2, 4 | medium |
| 24 | phase transition at 565 K | p. 4 | medium |
| 26 | Fermi-factor form of phonon-electron linewidth | p. 4 | high |
| 32 | source of Eqs. (8), (9) | p. 4 | high |
| 40 | sole support for ~100 K Lifshitz transition in thick samples | p. 5 | high |
| 42 | screening of electron-phonon coupling | p. 5-6 | high |
| 43 | screening in bulk TMDs | p. 6 | medium |
| 9 | fluence is below transition and damage | p. 1, 2 | medium |
| 6 | two-stage Lifshitz | p. 1 | low |
| 33 | Debye temperature 133 K | p. 5 | low |
| 36 | Lifshitz effect on phonons in NiTe2 | p. 5 | low |

Background, low priority (record matches unless noted): 1, 2, 3, 4, 7, 8, 10, 11 (no identifier, not checked), 12, 13, 15, 16, 18, 20, 21, 22, 23 (not checked), 25, 27, 28, 29, 30, 31, 34, 35, 37, 38 (not checked), 39, 41, 44.

Incomplete citations: none in the text.

Relevant work not cited: Lazzeri and Mauri, Phys. Rev. Lett. 97, 266407 (2006) (C-011), for the full complex phonon self-energy from electron-hole excitation, which is what a frequency-shift formula for this mechanism has to follow (the paper's parallel-band form is consistent with it).
