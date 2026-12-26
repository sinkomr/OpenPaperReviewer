# Phase 5: Methods

## Topic 1: Nano-ARPES with in situ dosing

**What the paper does.** 75 eV, linear horizontal polarization, 16.7 K, ~2 µm spot, 40 meV (Figs. 1, 3) or 15 meV (Fig. 2) resolution.
**What standard practice requires.** Checking that intensity patterns are not matrix-element effects, by photon energy or polarization (unverified judgement, P-14).
**Assessment.** Sound: open-surface devices, same-device Bernal region, spatial mapping (ED Fig. 6), and both dosing and gating. Gap: one photon energy and polarization; no beam-damage or coverage-stability check; alkali species per device not stated.
**Claims affected.** B-01, D-01.
**What would close it.** Photon-energy or polarization dependence; repeat spectra over time.

## Topic 2: Band-position extraction and uncertainty

**What the paper does.** Points and widths in Figs. 2 and 3 and ED Fig. 2.
**What standard practice requires.** Stated fitting method and uncertainty [C-010 for the symmetrized analysis].
**Assessment.** Gap: no peak-finding method and no error bars in Figs. 2 and 3 (the bandwidth window and definition are given in the ED Fig. 7 caption); ED Fig. 2c and 2d positions disagree.
**Claims affected.** A-03, B-01, B-04, D-02.
**What would close it.** EDC/MDC fits with errors and the raw curves.

## Topic 3: Near-E_F processing

**What the paper does.** Symmetrization (Eq. 21) and division by a resolution-convolved Fermi function (p.9).
**What standard practice requires.** Correct k_F and chemical potential before symmetrizing [C-010].
**Assessment.** Gap: k_F selection, Fermi reference and raw EDCs absent. Sound: the Methods state the limits of the analysis and use two treatments; the two share the same k and E_F, so they are not independent.
**Claims affected.** C-01, C-02, C-03, C-04.
**What would close it.** MDC k_F, per-dose Fermi edge, raw EDCs.

## Topic 4: Displacement-field calibration

**What the paper does.** ED Fig. 5, Methods p.7.
**What standard practice requires.** Screening treated self-consistently [C-004].
**Assessment.** Gap: linear eightfold extrapolation (stated as such in ED Fig. 5; affects the V/nm labels, not the ordering of regimes); D assigned by matching to the model that is later compared with data.
**Claims affected.** A-05, D-06, D-07.
**What would close it.** Self-consistent U(D) and Luttinger density per dose.

## Topic 5: Tight-binding model

**What the paper does.** PBE fit with γ0 = 2.705, γ1 = 0.389, γ2 = −0.007, γ3,4 = 0.161 eV; linear layer potential.
**What standard practice requires.** Hoppings consistent with established values, where γ3 ≈ −0.29 and γ4 ≈ −0.14 eV [C-006] (signs depend on convention).
**Assessment.** Gap: a single neighbour-shell parameter forces γ3 = γ4, which affects trigonal warping and electron–hole asymmetry. A prior ARPES study finds band curvature sensitive to γ4 [C-001]. Sound: parameters are fully listed and the minimal seven-layer model is analytic and checks out at the quoted characteristic values (x = 1/√30, 1/√6, 2/√15, 1/√2, 2/√3).
**Claims affected.** B-04, D-03, E-01.
**What would close it.** Independent γ3 and γ4, with sensitivity shown.

## Topic 6: Replication and availability

**What the paper does.** Four devices, mostly one per result; data and code on request.
**What standard practice requires.** Stated replication; deposited data (core cards).
**Assessment.** Gap.
**Claims affected.** B-01, C-01, D-01.
**What would close it.** Repeats and a public deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data deposited | departs | Topic 6 |
| P-2 | Analysis reproducible | not enough detail to tell | Topic 2 |
| P-3 | Uncertainties on values | departs | Topic 2 |
| P-4 | Field calibration uncertainty | departs | Topic 4; A-05 |
| P-5 | Control without effect | departs | C-02, C-03 |
| P-6 | Alternatives measured | departs | B-01, C-04 |
| P-7 | Processing described, raw shown | departs | Topic 3 |
| P-8 | Evidence proportionate | departs | C-04 |
| P-9 | Conclusions match results | departs | E-03, E-04 |
| P-10 | Consistent samples and values | departs | A-03, C-02 |
| P-11 | Replication | departs | Topic 6 |
| P-12 | Selection of spectra stated | not enough detail to tell | C-01 |
| P-13 | Gap test at k_F | departs | C-01 |
| P-14 | Matrix-element effects excluded | departs | B-01 |
| P-15 | Screening in field model | departs | Topic 4 |
| P-16 | Hopping values established | departs | Topic 5 |
| P-17 | Comparison independent of fit | departs | D-07 |

## Effect on verdicts

No verdict changed.
