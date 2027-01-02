# Phase 5: Methods deep-dive

## Topic 1: Coherent-phonon measurement

**What the paper does.** Degenerate 830 nm, ~30 fs pump-probe at 80 MHz on one bulk crystal, 4.6 to 300 K, about 29 temperatures at 10 µJ/cm² (pp. 1-2; Figs. 1-3).

**What standard practice requires.** Stated spot sizes, polarization, scan averaging and residuals (unverified judgement).

**Assessment.** Sound for its main product: dense temperature series, seven resolved modes, small scatter, and a partial repeat at five fluences (Fig. 5). Gap: spot sizes, polarization, number of runs and residuals are not given.

**Claims affected.** A-04, E-04.

**What would close it.** Disclose them and show residuals.

## Topic 2: Heating

**What the paper does.** Single-pulse estimate, Appendix A.

**What standard practice requires.** A steady-state estimate at MHz repetition rates (unverified judgement); He et al. discuss laser heating in WTe2 [C-005].

**Assessment.** Gap: cumulative heating is not estimated, and neglecting diffusion is not a conservative direction for it.

**Claims affected.** A-06, E-02.

**What would close it.** Spot size, average power, thermal model or in-situ thermometry.

## Topic 3: Temperature-dependence fitting

**What the paper does.** Klemens, Balkanski and Fermi-factor forms, Eqs. (2)-(9).

**What standard practice requires.** Occupation factors evaluated at the phonon energy hν (definition), reported parameters with uncertainties.

**Assessment.** Gap, and the central one. Eq. (1) defines ω as ordinary frequency, and the reported coefficients reproduce the curves only with ħω in the exponentials, so every phonon energy in Eqs. (2)-(9) is divided by 2π (shown numerically for ω7 in B-01, and consistent with the Γ3ph values of Fig. 5(d) and the dashed curves of Fig. 3(f) for ω2). Further, Γ0, ω0 and ω_a are not reported for ω2, and the ~10% share does not follow from the terms.

**Claims affected.** B-01, B-02, B-04, B-05, C-03, E-01, E-02, F-01.

**What would close it.** Refit with hν; tabulate all parameters, covariances and term magnitudes.

## Topic 4: Electron-phonon model

**What the paper does.** Eqs. (6)-(9), parallel bands (Fig. 4).

**What standard practice requires.** Real and imaginary self-energy from one complex function [C-011]; band-structure or selection-rule support for the resonant states [C-004].

**Assessment.** Gap: no band calculation identifies the states. The linewidth form is sound [C-004]; the shared factor in Eq. (8) follows for idealized parallel bands [C-011], though the paper does not show it.

**Claims affected.** C-03, C-06, C-07.

**What would close it.** Computed mode-resolved self-energy.

## Topic 5: Data and code availability

**What the paper does.** No statement.

**What standard practice requires.** Data for the main results available (C-AVAILABILITY).

**Assessment.** Gap: fitted values had to be digitized from figures for this review.

**Claims affected.** none.

**What would close it.** Deposit traces, fit code and fitted parameters.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code | departs | Topic 5 |
| P-2 | uncertainties carried through | departs | B-05, E-01 |
| P-3 | heating and temperature axis | departs | A-06; Topic 2 |
| P-4 | control for anomaly | departs | C-03 |
| P-5 | alternatives tested | departs | C-03, E-03 |
| P-6 | processing described | not enough detail to tell | Topic 1 |
| P-7 | robustness to fit choices | departs | E-01 |
| P-8 | conclusions match results | departs | F-01, D-04 |
| P-9 | internal consistency | departs | B-05, C-02 |
| P-10 | samples and repeats | departs | E-04 |
| P-11 | hν in Bose and Fermi factors | departs | B-01, B-04; Topic 3 |
| P-12 | kinematics of decay channels | departs | B-02, B-06 |
| P-13 | Kramers-Kronig consistency | meets (parallel-band case) | C-05; Topic 4 |
| P-14 | ω_a reported and constrained | departs | C-03, E-01 |
| P-15 | carrier density and heating for fluence | departs | E-02, E-03 |

## Effect on verdicts

No verdict changed.
