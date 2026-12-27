# Phase 5: Methods deep-dive

## Topic 1: Symmetry analysis

**What the paper does.** Rank-two tensor Q relating S^ANE to M; Neumann's principle (End Matter); antisymmetric and octupole terms (p. 5).

**What standard practice requires.** The same, with the point group of the measured specimen [C-005].

**Assessment.** Sound. Gap only in application: the LCMO film's point group is not given.

**Claims affected.** A-01, A-02, B-01, B-11.

**What would close it.** State the film's point group and list its allowed tensor elements.

## Topic 2: Transverse thermopower measurement

**What the paper does.** Suspended sample, chip heater, two T-type thermocouples, gold wires; S_xy = −V_y/ΔT_x (p. 2).

**What standard practice requires.** Geometry factors, sample dimensions, thermometry calibration and uncertainty.

**Assessment.** Gap. Dimensions and uncertainty are absent and the printed formula has no width/length factor. The suspended geometry and the S_xx and flip checks against ∇T_z are sound.

**Claims affected.** B-03, C-06.

**What would close it.** Dimensions, formula used, uncertainty budget.

## Topic 3: Separating M-odd in-plane signal from backgrounds (LCMO)

**What the paper does.** Remanent-state difference; rotating field with two harmonics; out-of-plane M(H); S_xx(H).

**What standard practice requires.** Parity separation plus a quantitative bound on canting.

**Assessment.** Sound for parity: planar Nernst and magneto-Seebeck pickup are removed. Gap: no bound on canted M_z; a third harmonic in Fig. 2d is not discussed.

**Claims affected.** B-04, B-08, B-09, B-11.

**What would close it.** Out-of-plane ANE coefficient, M_z resolution, harmonic analysis with residuals.

## Topic 4: High-field extraction in cobalt

**What the paper does.** Odd-part fit S = aH + bM(H) above 3 T, M taken as saturated in-plane (SI II).

**What standard practice requires.** Verification that M lies along H in the fitted range, or a correction for the out-of-plane component.

**Assessment.** Gap, decisive. The c axis of S2 is neither in nor normal to the plane, so M is canted for H ∥ x at finite field; the model has no term for it. The calculation in claim C-05 shows the term is comparable to the reported intercept. A tilted uniaxial crystal can also develop ∇T_z under heat flow along x, which the model and the flip control do not cover. The null sample S1 and the direction H ∥ y are both insensitive to this term by symmetry, so they cannot test it.

**Claims affected.** C-04, C-05, C-06, C-09, C-10, C-11, C-12, D-01.

**What would close it.** M_z(H) and ∇T_z for S2 with H ∥ x and subtraction of their ordinary ANE; or data at fields high enough that the canting term is negligible, fitted with an explicit 1/H term.

## Topic 5: Consistency of processing between signal and null

**What the paper does.** Fig. 4f H ∥ x is antisymmetrized; Fig. 4c traces are raw.

**Assessment.** Gap: unequal processing and an expanded scale missing for S1, whose antisymmetrized intercepts (−0.017, −0.010 µV/K) match the claimed signal in size.

**Claims affected.** C-04.

**What would close it.** Same processing and axis scale for S1 and S2.

## Topic 6: Statistics, data and code

**What the paper does.** One LCMO trilayer and two Co crystals; error bars in Figs. 2 and S5 without stated origin; no data or code statement.

**Assessment.** Gap: headline numbers have no uncertainty, repeats differ by more than the bars (0° and 360° in Fig. S5c). Raw data are not deposited.

**Claims affected.** B-03, B-08, C-06, C-10.

**What would close it.** Stated error-bar origin, repeat measurements, data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data available | departs | Topic 6 |
| P-2 | analysis reproducible | not enough detail to tell | Topic 6 |
| P-3 | uncertainties stated | departs | B-03, C-06 |
| P-4 | uncertainties propagated | departs | Topic 2 |
| P-5 | calibration described | departs | Topic 2 |
| P-6 | null comparison shown | departs | C-04; C-07 complies |
| P-7 | pre-set analysis | not enough detail to tell | Topic 6 |
| P-8 | alternatives excluded by measurement | departs | C-05, C-11, B-04 |
| P-9 | processing described | complies | SI II |
| P-10 | unprocessed data shown | departs | Topic 5 |
| P-11 | robust to processing | departs | B-08, C-05 |
| P-12 | evidence proportionate | departs | D-01, C-05 |
| P-13 | independent lines | complies for LCMO, departs for Co | B-09, C-05 |
| P-14 | conclusions match results | departs | D-01, D-04 |
| P-15 | values beyond limits | complies | magnitudes are small |
| P-16 | same samples everywhere | departs | B-01 (trilayer called films) |
| P-17 | numbers recomputable | complies | B-03, B-12, C-09 |
| P-18 | figures show what text says | departs | C-01, C-04 |
| P-19 | separate panels, separate data | complies | Figs. S4-S6 show distinct traces |
| P-20 | sample numbers stated | complies | Topic 6 |
| P-21 | effect sizes with uncertainty | departs | B-03, C-06 |
| P-22 | fit choices disclosed | complies | window above 3 T stated |
| P-23 | scatter matches errors | departs | B-08, C-10 |
| P-24 | same processing for signal and null | departs | Topic 5 |
| P-25 | out-of-plane gradient ruled out | complies | B-05, C-12 |
| P-26 | background separated by test | departs | Topic 4 |
| P-27 | film symmetry established | departs | B-01, B-11 |
| P-28 | symmetry conditions complete | complies | A-01, A-02 |

## Effect on verdicts

No verdict changed.
