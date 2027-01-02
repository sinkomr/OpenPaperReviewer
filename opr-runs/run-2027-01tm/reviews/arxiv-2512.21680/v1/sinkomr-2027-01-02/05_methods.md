# Phase 5: Methods deep-dive

## Topic 1: DFT of defective cells
**What the paper does.** 2×2×1 two-layer cells, PBE+U (3 eV), one ordering per density, bands on a path.
**What standard practice requires.** A topological invariant or node search and more than one configuration (unverified judgement); lattice sensitivity is known [C-008].
**Assessment.** Gap. Sound parts: SOC included, unfolded pristine cell compared with supercell, energetics tabulated.
**Claims affected.** A-01, F-01, F-02.
**What would close it.** Chern number or AHC for several configurations at measured densities.

## Topic 2: Defect quantification
**What the paper does.** Eqs. 1-2 from 9 T magnetization and EDX, M0 = 4.6 μB; STM at x = 0.20.
**What standard practice requires.** Saturated moment measured on the crystals, as ref. 26 did on its own [C-007] (ref. 39 borrows that value [C-002]); uncertainties.
**Assessment.** Uncertainties missing and absolute values rest on an assumed moment; the STM cross-check at x = 0.20 is a strength and agrees.
**Claims affected.** B-01, C-04, C-05, D-04.
**What would close it.** 50-60 T magnetization and EDX uncertainties.

## Topic 3: Magnetometry and TN
**What the paper does.** M(H) to 9 T, χ(T), TN from d²ρ/dT² or M(T).
**What standard practice requires.** One TN criterion for comparisons.
**Assessment.** Sound measurements over nine compositions; comparison with literature mixes criteria.
**Claims affected.** C-03, C-06.
**What would close it.** Common criterion and error bars.

## Topic 4: Hall analysis and mobility
**What the paper does.** R_H from FM slope or two-band fits at 20-50 K; μ = R_H/ρxx(0).
**What standard practice requires.** R_H and ρ from the same state; conductivity-tensor or two-band analysis near compensation; ref. 8 uses the same formula, so comparisons across papers share it [C-006].
**Assessment.** Gap: with MR from about −50 to +150 % the choice of ρ changes μ substantially (D-07); Fig. 6d mixes temperatures. The two-band fits in one state (up to 1833 cm²/Vs) are a partial check.
**Claims affected.** D-05, D-06, D-07, D-08.
**What would close it.** Per-sample table with temperature, method, ρxx(B).

## Topic 5: Quantum oscillations
**What the paper does.** Polynomial background, FFT of 2-3 periods, ellipsoid fit with ka = kb, spin degeneracy 2.
**What standard practice requires.** Padding or LK fitting with uncertainties; fitted pockets checked against the zone (unverified judgement).
**Assessment.** Gap on the hole side.
**Claims affected.** E-02, E-03.
**What would close it.** Higher fields, angle dependence.

## Topic 6: Anomalous Hall analysis
**What the paper does.** ρAHE = ρyx − R_H μ0H; σAHE; Θ at 2 K, 10 T; eight samples shown.
**What standard practice requires.** All samples or exclusion rules; intrinsic/extrinsic separation [C-004].
**Assessment.** Gap: a ninth sample is in the published source data but not plotted [C-001]; sign convention of Fig. 7f differs from its definition.
**Claims affected.** E-05, E-06, E-07, E-08.
**What would close it.** Complete Fig. 7g and σAHE-σxx scaling.

## Topic 7: Data and code availability
**What the paper does.** Source data with the published article; other data on request; no code.
**Assessment.** Mostly sound: the source data allowed most checks here. ARPES spectra are not in them.
**Claims affected.** none.
**What would close it.** Deposit ARPES and raw transport data and analysis scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | complies | Topic 7 |
| P-2 | Analysis repeatable | not enough detail to tell | Topics 5, 6 |
| P-3 | Uncertainties | departs | C-04, E-04 |
| P-4 | Calibration | not enough detail to tell | B-02 |
| P-5 | Reference comparison | departs | B-01, C-03 |
| P-6 | Alternatives measured | departs | D-04, E-08 |
| P-7 | Robust to processing | not enough detail to tell | Topics 5, 6 |
| P-8 | Strong claims, strong evidence | departs | D-07, E-08 |
| P-9 | Independent methods | complies | D-03; departs for F-01 |
| P-10 | Conclusions match results | departs | F-01, F-02 |
| P-11 | Beyond physical limits | departs | E-03 |
| P-12 | Same values everywhere | departs | D-06 |
| P-13 | Numbers recompute | complies | C-04 |
| P-14 | Figures match text | departs | Fig. 7f |
| P-15 | Panels distinct | complies | no repeated traces seen |
| P-16 | All data shown | departs | E-06, D-08 |
| P-17 | Scatter fits trend | departs | E-02 |
| P-18 | Topology by invariant | departs | A-01 |
| P-19 | Configurations sampled | departs | A-01 |
| P-20 | Measured saturated moment | departs | C-04 |
| P-21 | Mobility from one state | departs | D-07 |
| P-22 | SdH window adequate | departs | E-02 |
| P-23 | AHE terms separated | departs | E-07 |

## Effect on verdicts

No verdict changed in this phase. Phase 7 later changed some; see 07_verification.md.
