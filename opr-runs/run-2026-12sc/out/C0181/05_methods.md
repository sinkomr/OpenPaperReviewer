# Phase 5: Methods deep-dive

## Topic 1: Specific heat and gap fitting

**What the paper does.** Fits zero-field C with a two-gap α-model plus residual term, after subtracting a lattice term with a temperature-dependent Debye coefficient fitted at 7 T (SM, Eqs. 13-15).

**What standard practice requires.** Comparison of models with equal freedom [C-016]; anisotropic-gap alternative where the literature supports one [C-002].

**Assessment.** Gap. The data are dense and the fit reproduces when recomputed. The single-gap comparison appears to hold the residual fixed, and no anisotropic model is fitted.

**Claims affected.** B-01, B-03, B-05.

**What would close it.** Both alternatives fitted with free residual and lattice terms, with residual plots.

## Topic 2: Normal-state transport and length scales

**What the paper does.** Compensated two-band fit (10-50 K); Wiedemann-Franz at 9 T; mean free paths and coherence length (SM).

**What standard practice requires.** Length scales that follow from the printed inputs.

**Assessment.** Sound for the two-band fit and Lorenz ratios. Gap in the mean free paths, which are ten times too small as printed; the regime is clean, not dirty.

**Claims affected.** A-06, A-07, E-04.

**What would close it.** Corrected values and a lifetime estimate below Tc [C-010], [C-011].

## Topic 3: Thermal conductivity decomposition

**What the paper does.** Two BRT channels with fixed weights; Debye-Callaway phonons with three fitted parameters; Eq. (19) in the mixed state.

**What standard practice requires.** A statement of which parameters the data can constrain.

**Assessment.** Sound description of the data; weak test of the electronic split, since phonons are about 95% of κ at 2.1 K.

**Claims affected.** C-02 to C-06.

**What would close it.** Fit covariances, and a refit with the assignment reversed.

## Topic 4: Thermal Hall measurement

**What the paper does.** One-heater, three-thermometer setup; field antisymmetrization; zero-field cooling before each sweep.

**What standard practice requires.** Error bars, thermometer field calibration, and a noise floor for a signal that is about 0.2% of κxx at low field (unverified judgement).

**Assessment.** Zero-field cooling and antisymmetrization are sound steps. Gap: no error bars; κxy at 0 T is ±0.4e-3 W K-2 m-1; field and temperature sweeps disagree at 2.1-2.25 K.

**Claims affected.** D-02, D-07.

**What would close it.** Repeated sweeps by both protocols with uncertainties.

## Topic 5: Thermal Hall two-band analysis

**What the paper does.** Eq. (1) with be - bh = µ0H, one free value per field.

**What standard practice requires.** The fitted model stated as used.

**Assessment.** Gap. The drawn curves use field-suppressed gaps, sqrt(1 - H/Hc2(T)), which the supplement states for the κxx model but not for Eq. (1). The curves miss the 0.5 T data by up to 0.6e-3 W K-2 m-1 T-1, and Eq. (1) does not reproduce the 2.1 K peak.

**Claims affected.** D-03 to D-07, F-02.

**What would close it.** Code, corrected equation, fit uncertainties.

## Topic 6: Samples and availability

**What the paper does.** Transport and magnetometry on one disk cut into a bar; specific heat on a second crystal (Tc 5.95 against 5.8 K).

**What standard practice requires.** Stated sample numbers and data access.

**Assessment.** Using one piece for magnetization and transport is good practice. One crystal per technique, no data or code statement, RRR of the measured bar not given.

**Claims affected.** D-01, B-03.

**What would close it.** A second transport sample and deposited data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties and calibration | departs | A-03, A-04; Topic 4 |
| P-3 | Controls and alternatives | departs | D-03, E-02, F-02 |
| P-4 | Processing and fits described | departs | D-04; Topic 5 |
| P-5 | Evidence proportionate to assignment | departs | F-02, F-03 |
| P-6 | Internal consistency | departs | A-06, D-02, D-07 |
| P-7 | Sample number and scatter | not enough detail to tell | Topic 6 |
| P-8 | Equal-freedom gap model comparison | departs | B-01, B-03 |
| P-9 | Lifetimes below Tc constrained | departs | A-07 |
| P-10 | Clean or dirty limit consistent | departs | A-06 |
| P-11 | Low-field artefacts excluded | not enough detail to tell | D-02; Topic 4 |

## Effect on verdicts

No verdict changed.
