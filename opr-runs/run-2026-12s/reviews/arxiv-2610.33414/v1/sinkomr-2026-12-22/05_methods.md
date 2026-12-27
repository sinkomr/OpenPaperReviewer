# Methods deep-dive

## Topic 1: Energy calibration

**What the paper does.** Reflectometry with a reference trace, absorption weighted over the pulse spectrum, input attenuation correction (p. 7; SI S1).
**What standard practice requires.** An uncertainty for delivered and absorbed energy, and loss channels bounded [C-003].
**Assessment.** Gap: no uncertainty, SI not supplied, off-resonance S11 ripple visible. Derivation: scaling Ppulse, Σ and α together leaves Eq. (1) invariant, so simulation–data agreement cannot test the energy scale.
**Claims affected.** A-01, A-02, B-01, D-02, D-05.
**What would close it.** Error budget; in-situ power calibration by noise thermometry.

## Topic 2: Threshold detection and statistics

**What the paper does.** 10,000 trials per point, CDF fits, Pdark < 5% criterion, one device.
**What standard practice requires.** Threshold, efficiency and dark counts with their time window [C-014].
**Assessment.** Counting statistics are sound. Gaps: quoted threshold differs from the plotted one; dark-count probability is per window, and no rate is given.
**Claims affected.** B-01, B-02, B-04.
**What would close it.** Tabulated Emid(Ib) and the window used.

## Topic 3: Relaxation-time measurement

**What the paper does.** Two identical pulses, Ib50(Δt), single exponential for Δt ≥ 12 ns.
**What standard practice requires.** A response linear in the fitted quantity, or a nonlinear fit; Josephson thermometry itself is established [C-021].
**Assessment.** The method is a good choice and shows a fast thermal response; the linearity argument does not hold and the large-Δt level is not reconciled with Figs. 2–3.
**Claims affected.** C-01, C-02, C-05, C-06.
**What would close it.** Weaker pulses, fit-window scan, full Eq. (1) fit.

## Topic 4: Thermal-parameter extraction

**What the paper does.** Σ from bolometry (SI S3), Gth = 3ΣATe², Ce = Gthτth, α against free-Dirac theory.
**What standard practice requires.** Stated A, n, vF and their uncertainties; a theory of the same power law [C-001]. Graphene Ce has matched theory at 15–100 K [C-020].
**Assessment.** Gap: A, n, gate voltage and dimensions are not stated; the cooling comparison mixes K⁻³ and K⁻⁴ coefficients. Using one device and three routes to the same parameters is a strength.
**Claims affected.** C-03, C-06, C-07, C-09, C-10.
**What would close it.** Device parameters; density dependence of Ce and Σ.

## Topic 5: Simulation and consistency across figures

**What the paper does.** Numerical solution of Eq. (1) (SI S4).
**Assessment.** Fig. 3(c) is matched well; Fig. 2(d) is not. Two values of α are used and the figures do not all say which.
**Claims affected.** B-05, C-07, D-02.
**What would close it.** One parameter table per figure, with uncertainty bands.

## Topic 6: Availability

**What the paper does.** No data or code statement; SI listed but not in the arXiv record.
**Assessment.** Gap.
**Claims affected.** A-02, C-03.
**What would close it.** Post SI, raw switching counts and simulation code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainty on headline values | departs | B-01, C-06; Topic 1 |
| P-3 | Energy calibration described | not enough detail to tell | Topic 1 |
| P-4 | Null and dark-count controls | complies | Fig. 2(c),(d) |
| P-5 | Alternatives tested | departs | D-03 |
| P-6 | Processing and fit range | departs | Topic 3 |
| P-7 | Unprocessed data shown | complies | Figs. 2–4 show switching probabilities |
| P-8 | Evidence for tier-3 claims | departs | C-06, D-03 |
| P-9 | Conclusions match results | departs | C-08, D-02, E-01 |
| P-10 | Limits and prior best | departs | E-01 |
| P-11 | Text and figures agree | departs | B-02, B-05; Topic 5 |
| P-12 | Derived numbers recomputable | departs | Topic 4 |
| P-13 | Sample and trial numbers | complies | one device, 10,000 trials |
| P-14 | Analysis choices disclosed | complies | threshold criterion and fit range stated |
| P-15 | Scatter against noise | departs | C-05 (B-04 complies) |
| P-16 | Like-for-like cooling theory | departs | C-09 |
| P-17 | Calibration error and losses | departs | Topic 1 |
| P-18 | Linear pulse-probe response | departs | C-02 |
| P-19 | Threshold and dark-count window | not enough detail to tell | Topic 2 |

## Effect on verdicts

No verdict changed in this phase (later changes are logged in 07_verification.md).
