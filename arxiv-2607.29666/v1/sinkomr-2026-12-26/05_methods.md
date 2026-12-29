# Phase 5: Methods deep-dive

## Topic 1: Avoided-crossing spectroscopy and the coupled-mode fit

**What the paper does.** |S21| against coil current at 10 mK (Fig. 5); complex fit by MCMC to a two-mode model with quadratic tuning (App. F, Fig. 12).

**What standard practice requires.** A visible splitting much larger than both linewidths, a model that follows from the equations of motion, and fit uncertainties.

**Assessment.** Sound measurement: the splitting is large and unambiguous, and the reviewer's independent digitisation gives 30.6 MHz. Gaps: the printed S21 expression has 2g² where its own equations give 4g²; no parameter uncertainties; the "simulated" dashed lines are the fitted bare frequencies; extra features outside the two-mode model are not discussed.

**Claims affected.** D-01 to D-07.

**What would close it.** Correct the equation, give the posterior widths, and show one or two fitted line cuts.

## Topic 2: Reflectometry of standalone devices and its calibration

**What the paper does.** Probe-station S11 at room temperature with a background calibration (Sec. IV); circulator-based reflection at 10 mK after digital background subtraction (Sec. V); attenuation budget with ±1–2 dB for phonon number (App. I).

**What standard practice requires.** A stated calibration plane or a de-embedding of the background, since absolute external coupling rates depend on it.

**Assessment.** Internal Q of well-resolved resonances is adequate. External rates are weakly constrained in absolute terms: γc differs by a factor of 2 to 4 between setups (Sec. V), and the LNOS inset of Fig. 4b does not reproduce γc = 117 kHz. The procedure for the room-temperature background and the fit uncertainties are not given.

**Claims affected.** B-02, B-03, C-05, C-06, D-05, D-13.

**What would close it.** Calibration standards at the device plane, or one device measured in both chains at room temperature; a table of fit parameters.

## Topic 3: Loss attribution

**What the paper does.** Compares Q with literature and a participation estimate (App. G), power sweeps (Fig. 4d,e), temperature sweep (Fig. 14).

**What standard practice requires.** Separation of channels by varying what each depends on; for LN resonators with aluminium on the active region, the electrode channel is a recognised, temperature-independent loss candidate [C-002].

**Assessment.** Gap. The room-temperature argument (Q rises on cooling, so room-temperature loss is material) is sound. The cryogenic argument is elimination based on material limits that are not derived, with no control on electrode coverage, cavity length or number of mirror cells. The main text (radiation) and App. G (radiation and metal) differ.

**Claims affected.** C-08, C-09, E-05, A-02.

**What would close it.** Qi against mirror-cell number (radiation) and against electrode coverage or metal (electrode), at fixed geometry.

## Topic 4: Sample size, selection and uncertainty

**What the paper does.** Room-temperature sweeps with means and standard deviations; cryogenic results for selected best modes; one coupled device.

**What standard practice requires.** Device counts, fit uncertainties and the rule for selecting shown devices.

**Assessment.** The sweeps with hatched non-working devices are a good disclosure of spread and failures. Missing: number of devices, number cooled, selection rule, uncertainties on g, κ, γ, C and cryogenic Qi, and data for the quoted maxima 810 and 690.

**Claims affected.** B-05, C-03, E-03, E-04.

**What would close it.** A table of all cooled devices with Qi and γc and the number fabricated, working and measured.

## Topic 5: Simulations

**What the paper does.** FEM design optimisation and radiation Q (Sec. II, App. J), electromagnetic simulation of the resonator with the EMC admittance as a load (App. E).

**What standard practice requires.** Geometry, material parameters and loss inputs stated.

**Assessment.** The admittance-loading method is a useful way to separate resonator loss. Unit-cell dimensions, electrode thickness and the imaginary density used for loss are not given, so neither the design nor the simulated loss can be reproduced. The quoted 63 and 33 MHz follow once the 3.3 fF IDT capacitance is added to the 10 and 10.1 fF resonator values. Table I's σg is off by about 1e3.

**Claims affected.** A-02, D-09, D-14.

**What would close it.** A geometry table and the simulation inputs.

## Topic 6: Consistency and availability

**What the paper does.** Summary tables (I, II); data on request; no code.

**What standard practice requires.** One value per quantity for one device; deposited data for headline results.

**Assessment.** Table I is consistent with the text apart from σg. Table II's "This work" rows combine different devices. Qm = 1200 in the coupled device against 1e4 standalone is not discussed. Data are only on request.

**Claims affected.** E-06, D-03, E-04.

**What would close it.** Deposit of the spectra behind Figs. 3–5 and the fit code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Analysis repeatable | not enough detail to tell | Topic 2 |
| P-3 | Uncertainties on headline values | departs | C-03, D-02, D-04 |
| P-4 | Propagation to derived values | departs | D-04, D-13 |
| P-5 | Calibrations described | departs | Topic 2 |
| P-6 | Control where effect absent | departs | D-01, D-08 |
| P-7 | Alternatives measured | departs | C-09, E-05 |
| P-8 | Processing steps stated | not enough detail to tell | Topic 2 |
| P-9 | Unprocessed data shown | departs | Topic 2 |
| P-10 | Robustness to processing | not enough detail to tell | Topic 2 |
| P-11 | Evidence in proportion | complies | D-01; departs for E-05 |
| P-12 | Independent lines for g | complies | D-02, D-05 |
| P-13 | Conclusions match results | departs | E-03, E-04 |
| P-14 | Values beyond known limits | complies | g and Q are within established ranges |
| P-15 | Same values everywhere | departs | E-06 |
| P-16 | Numbers recomputable | departs | D-14 |
| P-17 | Figures show what text says | departs | C-05, D-07 |
| P-18 | Separate panels, separate data | complies | Figs. 3, 4, 14 show distinct traces |
| P-19 | Sample numbers stated | departs | Topic 4 |
| P-20 | Spread with effect sizes | complies | B-02, B-04 |
| P-21 | Selection disclosed | departs | Topic 4 |
| P-22 | Scatter fits noise | complies | Fig. 4d,e scatter grows at low power as expected |
| P-23 | Loss channels separated | departs | Topic 3 |
| P-24 | Electrode loss tested | departs | Topic 3 |
| P-25 | Model consistent with equations | departs | D-06 |
| P-26 | Prediction inputs match conditions | departs | D-05 |

## Effect on verdicts

No verdict changed.
