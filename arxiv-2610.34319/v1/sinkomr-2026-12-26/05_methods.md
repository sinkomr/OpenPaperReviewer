# Phase 5: Methods deep-dive

## Topic 1: Sample and structural characterization
**What the paper does.** HFCVD film on Si; top and cross-section SEM; one Hall carrier density (pp. 4, 10).
**What standard practice requires.** Doping level, growth conditions and the data behind quoted values.
**Assessment.** SEM and thickness are sound. Gap: no boron concentration, no Hall data, growth given by citation only.
**Claims affected.** A-04.
**What would close it.** Hall data, boron content, grain-size histogram.

## Topic 2: Transport and I-V
**What the paper does.** Hall-bar R(T,H) to 300 mK; pulsed I-V with 50 ms pulses; AH fit of the low-voltage foot.
**What standard practice requires.** Fit windows, parameter uncertainties, a heating test, a stated junction model.
**Assessment.** Pulsing is a sound precaution and the R(T,H) set is clear. Gap: no pulse-width test, no fit windows, two free parameters per temperature, junction count not stated.
**Claims affected.** B-01 to B-04.
**What would close it.** Pulse-width series, fit residuals, a network model tied to the grain structure.

## Topic 3: Two-coil penetration depth
**What the paper does.** 30 kHz, ~1.6 mOe, quadrupole and dipole coils, numerical inversion, details by citation.
**What standard practice requires.** Numerical inversion for a finite film with background subtraction and normalization [C-010].
**Assessment.** The technique is well established and well suited; M′ and M″ raw curves are shown, which is good practice. Gap: no background or calibration for this run, no amplitude-independence test (important for a weak-link film), no uncertainty on λ.
**Claims affected.** C-02 (caveat only).
**What would close it.** Drive-amplitude series and an error budget.

## Topic 4: Phase-only analysis
**What the paper does.** Linear fit above 1.2 K through eq. (3); T² fit below 1.1 K; cutoff and E_c solved from the fits (p. 6).
**What standard practice requires.** A model used inside its range of validity, parameters fixed independently where claimed as a test. The 3D XY model orders at J/0.45417 [C-001].
**Assessment.** Gap, and the central one. See D-01, D-03, D-09.
**Claims affected.** D-01 to D-10, E-01, E-02.
**What would close it.** Monte Carlo of a phase model with grain-scale cutoff and couplings fixed by λ(0), including E_J(T).

## Topic 5: Consistency between techniques
**What the paper does.** E_J from I-V (31 K) and J_s from λ(T) (0.5 K).
**What standard practice requires.** Agreement in scale, or a quantified reason for the difference.
**Assessment.** Gap. A factor of about 60 is explained only in words. With a grain-scale cutoff, λ(0) gives 4 to 16 K, much closer to the I-V value. I′_c(T) and n_s(T) fall with temperature in similar proportion (D-01).
**Claims affected.** B-04, D-03, D-05.
**What would close it.** One network model for both data sets.

## Topic 6: Replication, uncertainty and availability
**What the paper does.** Two further films in the supplement; no uncertainties; no data statement.
**What standard practice requires.** Replication of the headline behaviour, uncertainties, available data.
**Assessment.** Showing the films that behave differently is good practice. Gap: the linear form is seen on one film.
**Claims affected.** E-03 to E-05.
**What would close it.** More films of low T_c; a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Uncertainties and calibration | departs | Topics 3, 6 |
| P-3 | Controls and alternatives tested | departs | D-01, D-07 |
| P-4 | Processing described and robust | not enough detail to tell | Topics 2-4 |
| P-5 | Evidence for tier-3 claims | departs | D-01, E-01 |
| P-6 | Internal consistency of values | departs | D-05, D-10, A-03 |
| P-7 | Replication | departs | Topic 6 |
| P-8 | Two-coil background and inversion | not enough detail to tell | Topic 3 |
| P-9 | Amplitude independence | not enough detail to tell | Topic 3 |
| P-10 | AH parameters constrained | not enough detail to tell | B-03 |
| P-11 | Validity of spin-wave and XY ordering | departs | D-01 |
| P-12 | Cutoff fixed independently | departs | D-03 |

## Effect on verdicts
No verdict changed.
