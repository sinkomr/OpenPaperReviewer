# Phase 5: Methods deep-dive

## Topic 1: Magnetotransport identification of the ν = 2 state

**What the paper does.** Lock-in four-terminal Rxx and Rxy, 0.1–10 nA, 10 mK (Methods 2); loops (Fig. 2(f)), fans (Figs. 2(d), (e)) and B–D maps (Fig. 3).

**What standard practice requires.** Zero-field Rxy near h/e² with small Rxx, or a scaling analysis toward it [C-001]; Středa slope; reproducibility.

**Assessment.** Sound: loops in Rxy, both field signs, fans at several D, and a slope check for C = +1. Gap: at B = 0 the state is not quantized; no Středa analysis for C = −1; the current used for each figure is not given.

**Claims affected.** D-04, D-05, D-06, D-07.

**What would close it.** Field-trained zero-field values versus T and current; fans at the C = −1 D values.

## Topic 2: Paths in D that change with field

**What the paper does.** Figs. 3(d)–(g) follow lines in the (B, D) plane; D/ε0 changes by 0.014 V/nm (pink) and 0.14 V/nm (cyan) over 0.8 T.

**What standard practice requires.** Disclosure (given) and fixed-D data for comparison (given only at small field in Fig. 2).

**Assessment.** Gap: the near-zero Rxx values describe points chosen along a ridge, not one state at fixed D; the choice of path is not justified beyond obtaining smaller Rxx (p. 4).

**Claims affected.** D-11, D-12, D-07.

**What would close it.** Rxx, Rxy versus B at several fixed D up to 1 T.

## Topic 3: Symmetrization and antisymmetrization

**What the paper does.** "Standard procedure" (Methods 4).

**What standard practice requires.** The formula, including how sweep directions are paired, and raw data [C-001].

**Assessment.** Gap: formula and raw traces absent; residual negative Rxx; in the irregular insulating region Rxy is dominated by mixing.

**Claims affected.** F-01, C-02, D-02, D-08.

**What would close it.** Raw traces and the formula.

## Topic 4: Temperature dependence and gaps

**What the paper does.** Arrhenius fits in Figs. 1(h), 3(c) insets; Tc from heat maps.

**What standard practice requires.** Fit where T ≪ Δ and T < Tc, state convention and range, give uncertainty [C-001].

**Assessment.** Gap: ν = 2 fit runs to about 4.5 K against Δ/k_B = 1.3 K; different observables compared; no Tc criterion.

**Claims affected.** C-04, D-13, D-14, D-15, D-16.

**What would close it.** Lower-temperature points and Rxx(T) for both states.

## Topic 5: Sample, calibration and replication

**What the paper does.** One R8G/hBN device; n and D from capacitances calibrated by quantum Hall effect; twist angle from Brown-Zak oscillations and a formula (Methods 1–3).

**What standard practice requires.** Calibration data, uncertainties, and a second device or contact pair for an unexpected state.

**Assessment.** Sound: stacking identification and calibration route are described. Gap: one device, no contact-pair check, Fig. S1 absent, no capacitances or uncertainties, two values of δ.

**Claims affected.** B-01, B-02, D-04.

**What would close it.** Supplementary material with the calibration and a second contact configuration.

## Topic 6: Hartree-Fock calculation

**What the paper does.** 8 + 8 bands per flavour, 12 × 12 mesh, 16 random starts, charge-neutrality subtraction, εr = 5, d = 10 nm (Methods 5).

**What standard practice requires.** Convergence in mesh and bands, both subtraction schemes, parameter sensitivity [C-009].

**Assessment.** Sound: parameters and procedure are listed in unusual detail, multiple starts and an explicit flag for uncertain Chern numbers. Gap: no convergence or scheme test, no remote-band analysis, no R5G comparison.

**Claims affected.** E-01, E-02, E-07.

**What would close it.** Band-weight decomposition and the tests above.

## Topic 7: Availability

**What the paper does.** No data or code statement; supplementary figures cited but not posted.

**What standard practice requires.** A data statement and the supplementary material.

**Assessment.** Gap.

**Claims affected.** B-01, B-02, C-04, D-14.

**What would close it.** Deposit traces behind Figs. 1–3, HF code, and post the supplement.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data available | departs | Topic 7 |
| P-2 | analysis repeatable | departs (loops, fits) | Topics 3, 4 |
| P-3 | uncertainties stated | departs | C-03, C-04, D-13 |
| P-4 | uncertainties propagated | departs | B-01 |
| P-5 | D, n calibration | complies | Topic 5 |
| P-6 | absence control | not enough detail to tell | D-06, E-07 |
| P-7 | alternatives measured | departs | D-04, D-05, D-10 |
| P-8 | processing described | departs | Topic 3 |
| P-9 | raw data shown | departs | Topic 3 |
| P-10 | robust to fit choices | departs | D-14 |
| P-11 | evidence proportional | departs for zero-field claim | D-04 |
| P-12 | independent evidence | departs (transport only, one device) | Topic 5 |
| P-13 | abstract matches results | departs | A-06, E-01, D-05 |
| P-14 | same values everywhere | departs | D-08, E-05 |
| P-15 | numbers recomputable | departs for T_c comparison and gap ratio | D-15, D-16 |
| P-16 | figures show what text says | departs | C-02, C-06, E-04 |
| P-17 | separate panels, separate data | complies (no duplicated data seen) | Figs. 2, 3 |
| P-18 | devices and contacts stated | departs (one device, contacts not stated) | Topic 5 |
| P-19 | choice of D and paths | not enough detail to tell | Topic 2 |
| P-20 | zero-field quantization | departs at ν = 2; close at ν = 1 | D-05, C-01 |
| P-21 | Středa slope | complies for C = +1; departs for C = −1 and C = 0 | D-07, D-17, D-02 |
| P-22 | activation validity | departs | D-14, C-04 |
| P-23 | HF robustness | departs | Topic 6 |

## Effect on verdicts

No verdict changed.
