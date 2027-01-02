# Phase 5: Methods deep-dive

## Topic 1: Magnetotransport and identification of the reentrant state

**What the paper does.** Four-terminal lock-in transport below 10 Hz through heavily filtered lines (App. B); Rxx, Rxy and σ maps; three wiring configurations (Fig. 7).

**What standard practice requires.** Vanishing Rxx with Rxy at the integer value, separated from the parent plateau [C-009].

**Assessment.** Sound for the observation: both signatures are shown and repeated across configurations, and the filtering artefact at ν = −1 is stated and of the expected size. Gap: excitation current or voltage is not given, so heating and depinning cannot be assessed; electron temperature was not measured in this experiment.

**Claims affected.** B-01, B-11, C-02, E-07.

**What would close it.** State excitation and frequency; show one current dependence inside the pocket.

## Topic 2: Gate calibration of ν, ne and D

**What the paper does.** Parallel-plate conversion with ε ≈ 3.4 (App. A); h-BN thicknesses checked by AFM.

**What standard practice requires.** One stated calibration reproducing all axes.

**Assessment.** Gap. Fig. 6's D axis is the formula with ε omitted (a factor 3.4); its ne axis is 0.87 of the formula's; Fig. 12's density axis, markers and curves alike, is scaled by 1.115 relative to ν eB/h. The ν axis itself is consistent with the Hall plateaus. The offset in D between Figs. 2a and 3a is about 1 mV/nm. Ratios of D values and filling fractions are unaffected; absolute D, ne and the energy conversion depend on which convention the main-text maps use. That cannot be settled from the paper; similar transition fields in [C-005] favour the formula as written.

**Claims affected.** A-04, B-05, D-07, E-06.

**What would close it.** The capacitances used, the method that fixes ν, and the D offsets applied.

## Topic 3: Boundary extraction and Ginzburg–Landau fitting

**What the paper does.** Takes the Rxx = 100 Ω contour; fits Eq. (4) jointly at two temperatures for B ≥ 10 T; adjusts by hand at 8.5 and 9 T.

**What standard practice requires.** Residuals, parameter uncertainties, a test against data not used, and robustness to the threshold.

**Assessment.** The description of the (ν, D) contour is good by eye, and the model is openly phenomenological. Gaps: six parameters per field with no uncertainties; no other threshold; the one out-of-sample map (106 mK) differs little from a fitted one, although the sections of Fig. 3f, g test all temperatures and agree within about one temperature step; the T² form is not compared with another; the unit of the CνD axis is inconsistent with Eq. (4); the base of the logarithm in the colour scales is not stated (the values imply natural logarithm).

**Claims affected.** C-09, D-05, D-09, D-10; C-02 to C-04 stand with these caveats.

**What would close it.** Residual maps at all temperatures, fits at two other thresholds, a second trial form in T, and uncertainties.

## Topic 4: Model predictions

**What the paper does.** Derives Eq. (5) at balance and states a lower polarizability of the solid.

**What standard practice requires.** The domain of a prediction stated with it.

**Assessment.** The derivation at balance is correct, and Appendix D states that condition. Away from balance the same free energy gives a lower polarization than the liquid's but a larger differential response once |P| exceeds about Pc/√3 (claims E-02, E-03).

**Claims affected.** E-02, E-03, E-05.

**What would close it.** Plot dP/dh across the whole pocket from Eq. (2).

## Topic 5: Replication, uncertainty and availability

**What the paper does.** One device, two sections; thermal cycles mentioned (App. B) without data per cooldown. Uncertainties appear only for the manual fits at 8.5 and 9 T. No data or code statement.

**What standard practice requires.** Stated replication, uncertainties on headline quantities, and a data availability statement.

**Assessment.** Gap, which matters mainly for trend statements (D-03, D-04, D-05). The central observation is robust to it.

**Claims affected.** D-03, D-04, D-05, D-09.

**What would close it.** Uncertainties on T0 and ν0, a second device or cooldown, deposited raw maps.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 5 |
| P-2 | analysis described | not enough detail to tell | Topic 3 |
| P-3 | uncertainties on headline values | departs | Topic 5 |
| P-4 | uncertainty propagation | departs | Topic 5; D-09 |
| P-5 | gate calibrations consistent | departs | Topic 2 |
| P-6 | comparison without effect | complies | B-02, B-09 |
| P-7 | alternatives measured | departs | E-05; B-07 |
| P-8 | processing described | not enough detail to tell | Topic 3 |
| P-9 | threshold robustness | departs | C-09 |
| P-10 | independent lines | departs | B-11, E-01 |
| P-11 | conclusions matched | departs | E-03, E-05 |
| P-12 | same values everywhere | departs | B-05 |
| P-13 | numbers recomputable | complies | D-02; E-06 lacks arithmetic |
| P-14 | axes and units | departs | A-04, D-07, D-09, B-08 |
| P-15 | replication stated | complies | Topic 5 |
| P-16 | manual choices disclosed | complies | D-10 |
| P-17 | excitation and temperature | departs | Topic 1 |
| P-18 | Rxx and Rxy reentrance | complies | B-01 |
| P-19 | onset defined with uncertainty | departs | D-03, D-04 |
| P-20 | functional form tested | departs | C-02 (no other form); D-05 |
| P-21 | D-to-splitting conversion | departs | E-06 |

## Effect on verdicts

No verdict changed in Phase 5. Later changes are logged in `07_verification.md`.
