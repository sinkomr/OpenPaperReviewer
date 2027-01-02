# Phase 5: Methods deep-dive

## Topic 1: Pump-probe measurement

**What the paper does.** Degenerate 1030 nm pump-probe in transmission, balanced detection, lock-in; seven films against fluence; one film against temperature (S2, Fig. 2, 4c).

**What standard practice requires.** Detection of strain-induced optical changes as in picosecond ultrasonics [C-009].

**Assessment.** Sound for the observation: high signal to noise, thickness dependence as an internal test. Gap: no fluence or thickness calibration is described.

**Claims affected.** B-01, B-03, B-06.

**What would close it.** State how fluence and film thickness were measured, with uncertainties.

## Topic 2: Background subtraction and fits

**What the paper does.** Bi-exponential background, damped cosine (Eq. (1)) (pp. 4–5, Fig. 2a).

**Assessment.** Sound for frequency and amplitude trends: the oscillations are visible in the raw traces. Gap: fit window and fit uncertainties not given.

**Claims affected.** B-07, C-09.

**What would close it.** Quote fit ranges and uncertainties.

## Topic 3: Acoustic model and inputs

**What the paper does.** 1D heat and elastic equations (Eqs. (2)–(3)) with literature constants.

**What standard practice requires.** Thermal stress uses the volumetric expansion coefficient (3α_L for isotropic solids); measured α_L of Mn3Sn is about 1.3–1.6e-5 K⁻¹ [C-002]. Layer thicknesses and heat source should be stated.

**Assessment.** Gap. β is mislabelled or misused (C-04); the plotted curves behave as for d+3 nm (C-02); absorptance and substrate parameters are missing. The viscosity test (S4) is a sound sensitivity check.

**Claims affected.** C-02, C-04, C-09, C-10, C-11.

**What would close it.** Publish inputs and code; include the AlOx layer explicitly.

## Topic 4: Optical model and global fit

**What the paper does.** Eq. (4) with one complex coefficient fitted to four films; uncertainty from 1000 random starts (S5–S6).

**What standard practice requires.** The detection model includes both photoelastic change and boundary displacement (this review's basic optics, the phase being k0·ñ·d; [C-009] was read only as an abstract, which does not say this); uncertainty propagates input errors.

**Assessment.** Gap. Geometric term missing (D-03); ñ1 not stated; the fit is linear in the two unknowns, so restart scatter is not an uncertainty (D-06); three films are left out (D-04). The global fit across thicknesses is a useful test of consistency.

**Claims affected.** D-03, D-04, D-05, D-06, D-07.

**What would close it.** Corrected formula, per-film linear fits, propagated uncertainty.

## Topic 5: Samples and magnetic state

**What the paper does.** Two compositions, Mn3.1Sn0.9 and Mn2.98Sn1.02 (S1); no magnetic characterization of these films.

**What standard practice requires.** The magnetic phase is composition-dependent and is established by magnetization or transport on the film [C-003].

**Assessment.** Gap.

**Claims affected.** E-02, E-03, F-02.

**What would close it.** M(T) or Hall data on the measured films.

## Topic 6: Availability

**What the paper does.** Data on request; no code.

**Assessment.** Gap: the coefficient cannot be recomputed.

**Claims affected.** D-06, F-04.

**What would close it.** Deposit traces, strain calculation and fit code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6; B-05 |
| P-2 | Uncertainty through model inputs | departs | D-06 |
| P-3 | Calibration of fluence, thickness, temperature | not enough detail to tell | Topics 1, 3 |
| P-4 | Controls and alternative origins | complies | B-01 (thickness dependence); E-04 |
| P-5 | Background and fit robustness | not enough detail to tell | Topic 2; D-05 |
| P-6 | Conclusions matched to results | departs | F-02, E-04 |
| P-7 | Comparison with prior values | departs | D-07 |
| P-8 | Consistent values and recomputation | departs | C-02, B-02, C-11 |
| P-9 | Sample number and scatter | departs | D-04 |
| P-10 | Photoelastic plus displacement terms | departs | D-03 |
| P-11 | Optical constants stated | departs | D-03 |
| P-12 | Expansion and elastic inputs | departs | C-04, C-01 |
| P-13 | Magnetic phase of measured films | departs | E-02 |

## Effect on verdicts

No verdict changed.
