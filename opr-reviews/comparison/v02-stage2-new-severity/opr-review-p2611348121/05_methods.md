# Phase 5: Methods deep-dive

Numbers recomputed in this phase: 200 uV x 0.053 eV/V = 10.6 ueV (agrees with [15]'s "a few to about 10 ueV"); 2.4 mV / 0.2 mV = 12; 50 000 uV / 200 uV = 250; 1 - 0.95^6 = 0.265; 1 D = 0.208 eÅ, so 8.6 D = 1.8 eÅ, and 3, 4, 10 eÅ = 14, 19, 48 D.

## Topic 1: Electrostatic model of the device

**What the paper does.** Self-consistent Schrodinger-Poisson model of the stack (p. 2), with Thomas-Fermi lateral density, oxide permittivity 10, 18 electrons under the sensing dot, 1 electron under P3 (p. 2). Gate geometry in Fig. 1(a) and Fig. 2(d).

**What standard practice requires.** A model used to invert data is specified (geometry, materials, boundary conditions, voltages) and checked against at least one independent measured quantity, as the donor triangulation in [14] was checked against measured capacitances [C-004].

**Assessment.** Gap. Layer thicknesses match [15] for the Si cap and oxide [C-001]; the gate overlaps and the thermal oxide between layers in [15]'s device, gate thickness, simulated gate voltages and other permittivities are not stated, and no simulated quantity is compared with a measured one.

**Claims affected.** A-01, A-02, C-02, C-03, C-05.

**What would close it.** The simulated alpha_P and gate lever arms next to the measured ones, and a full geometry listing.

## Topic 2: Numerics (mesh and interpolation)

**What the paper does.** Local mesh refinement, 1 nm grid, higher-order spline interpolation (App. C); one mesh test, 3% and 0.1%, in a plane 1 nm above the well (App. B).

**What standard practice requires.** Convergence shown where the result is used and interpolation error against direct solves.

**Assessment.** Gap. Fig. 6(b) shows a step across the oxide/Si-cap boundary (about -23 to -14.5 ueV/mV, read from the plot), so interpolation has to be layer-wise; not described. The reported x-extent equals one grid step.

**Claims affected.** A-05, C-03.

**What would close it.** Direct-solve checks at random candidate positions in the oxide near the gate edge, with Angstrom-scale displacement.

## Topic 3: Experimental inputs

**What the paper does.** Takes the sensor shift (200 uV), alpha_P (0.053 eV/V) and five detuning lever arms with 95% bounds from [15] (p. 3, App. A).

**What standard practice requires.** Inputs quoted with uncertainties and with the assumptions behind them carried through (the JCGM guide listed on card C-UNCERTAINTY; not opened in this run).

**Assessment.** Mixed. The five lever arms and bounds reproduce Table I of [15] exactly [C-001]. Gaps: no uncertainty on the 200 uV or alpha_P; the lever arms depend on a temperature model with sensor heating (heating lever arms vary "significantly across experiments"), a tunnel coupling with a bound reaching zero (1.30 [0.00, 2.90] ueV), and tuning offsets of a few ueV; the intervals are chi-squared-based on 12 parameters. None of these systematics enters the localization.

**Claims affected.** B-01, B-02, B-04, C-04, C-08.

**What would close it.** The shift and alpha_P with uncertainties and the fit covariance from [15]; a re-run with T_eff and tuning offsets free.

## Topic 4: Acceptance rule and uncertainty

**What the paper does.** Six interval-overlap tests (p. 3); simulation intervals from permittivity (8 versus 10), electrons (16, 18, 20) and mesh error along one linecut (App. B).

**What standard practice requires.** A stated level for the combined result, correlated inputs handled jointly, and an uncertainty budget covering the main model inputs.

**Assessment.** Gap. The rule is clear and deterministic, but the confidence of the intersection is unstated, the inputs come from one fit, and the budget omits geometry, tuning and the experimental systematics.

**Claims affected.** E-01, E-02, E-03, C-03, C-08.

**What would close it.** A likelihood or stated-confidence region with joint covariance, and a wider sensitivity study at the candidate positions.

## Topic 5: Synthetic validation

**What the paper does.** Five synthetic TLFs from the same simulator (Figs. 3, 7; App. D); two uncertainty levels for the vertical 6 eÅ case.

**What standard practice requires.** Validation with a perturbed forward model, noise, many trials and coverage statistics; truth positions shown.

**Assessment.** Partly sound, partly a gap. The exact-model tests show that the search and the acceptance rule recover the truth where it is marked (Fig. 7, four cases) and show how precision depends on orientation and uncertainty. The tests are few, hand-chosen, noise-free, exact-model, and the truth is not marked in Fig. 3(b), (c). The honest statement on p. 5 that further validation is needed is consistent with this.

**Claims affected.** C-01, D-01, D-02, D-03, D-05, G-06.

**What would close it.** Perturbed-model, noisy, many-trial tests with recovery rates.

## Topic 6: Search space and alternatives

**What the paper does.** Window x -200 to -10 nm, y 160 to 300 nm, z 0 to 79 nm, 1 nm grid; interfaces and the well excluded; three axis-aligned orientations; 1 to 10 eÅ in 1 eÅ steps (p. 2). Charge traps excluded by Appendix A.

**What standard practice requires.** A search that includes the plausible alternatives, or a statement of what it cannot find.

**Assessment.** Gap for hosts and orientations, sound for charge traps. Interface sites, other orientations, positions outside the window and dipoles under 1 eÅ are not searched, so "the" accepted cluster is the only one in a restricted set. The charge-trap exclusion (Appendix A) has a margin of 12 to 250 times the measured shift for full charge exchange under P (computed above).

**Claims affected.** C-02, C-04, C-05, F-01, F-02, G-06.

**What would close it.** A search including interface sites, a finer orientation set and a wider window.

## Topic 7: Dipole magnitude against measured distributions

**What the paper does.** Searches 1 to 10 eÅ as "consistent with what has been measured experimentally [18]" (p. 2); finds 3 to 4 eÅ.

**What standard practice requires.** The fitted magnitude compared with independent measured distributions (C-EVIDENCE 4).

**Assessment.** Gap. [18] measured means of 0.54 eÅ (polycrystalline) and 0.96 eÅ (amorphous) and a maximum near 1.8 eÅ in alumina [C-002]; the result is about twice that maximum. This might reflect the model's effective dipole or the TLF's nature; the paper does not discuss it.

**Claims affected.** A-04, C-04.

**What would close it.** A comparison with measured dipoles in comparable dielectrics and an explanation.

## Topic 8: Consistency, availability and presentation

**What the paper does.** Consistent regional numbers (31 x 1 x 4 nm) across Abstract, p. 1, p. 4 and Conclusion; lever arms match [15]; Fig. 2 caption's 3, 4, 6 eÅ agrees with Fig. 8. No data or code statement.

**What standard practice requires.** The same value everywhere; data and code stated (C-AVAILABILITY); correct cross-references.

**Assessment.** Mostly sound on numerics, gaps in availability and presentation: no data or code statement; references [19] to [36] uncited; Fig. 7 caption and App. D point to Fig. 6 where Fig. 3(a) is meant; the printed formula for the shift has "e alpha_P" with alpha_P in eV/V; Fig. 8's non-monotonic dipole pattern (5 eÅ excluded, 4 and 6 kept) is not discussed.

**Claims affected.** none of the verdicts directly; cosmetic points.

**What would close it.** A data and code statement; corrected cross-references and unit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis described enough to repeat | departs | A-01, A-05; Topic 1 |
| P-3 | Uncertainty on headline quantities | departs | B-01, B-02, C-03; Topic 3 |
| P-4 | Input uncertainty propagated | departs | E-03; Topic 4 |
| P-5 | Calibration described | not enough detail to tell | B-01, B-04 |
| P-6 | Control or known-answer comparison | departs | C-01, D-01; Topic 5 |
| P-7 | Alternatives tested | departs | C-02, C-05; Topic 6 |
| P-8 | Processing steps described | departs | B-04; Topic 3 |
| P-9 | Raw data available | not enough detail to tell | Topic 3 ([15] has processed data online) |
| P-10 | Robustness to processing choices | departs | A-05, E-03 |
| P-11 | Evidence in proportion to claim | departs | C-02, C-05, G-06 |
| P-12 | Independent lines of evidence | departs | C-08 |
| P-13 | Conclusions match results | departs | G-06, G-07, D-05 |
| P-14 | Values against established limits | departs | A-04, C-04; Topic 7 |
| P-15 | Same value everywhere | complies | Topic 8 |
| P-16 | Recomputable numbers | complies | B-01, F-01 (recomputed above) |
| P-17 | Figures match text | departs | D-02; Topic 8 (cross-reference errors; truth not marked in Fig. 3) |
| P-18 | Separate data in separate panels | complies | Figs. 3, 7 show different results |
| P-19 | Number of independent units | departs | C-01, D-05, G-06 (one TLF) |
| P-20 | Effect sizes not thresholds | departs | E-01, E-02 |
| P-21 | Analysis choices disclosed | departs | D-01 (choice of cases), E-01 |
| P-22 | Spread fits the measurement | not enough detail to tell | D-02 |
| P-23 | Model checked against measured quantity | departs | A-01 |
| P-24 | Confidence level and coverage tests | departs | C-01, C-03, D-01 |
| P-25 | Dipole against measured distributions | departs | A-04, C-04 |
| P-26 | Effective TLF temperature | departs | B-04, G-07 |
| P-27 | Search covers alternatives | departs | C-02, C-05, F-01 |

## Effect on verdicts

No verdict changed.
