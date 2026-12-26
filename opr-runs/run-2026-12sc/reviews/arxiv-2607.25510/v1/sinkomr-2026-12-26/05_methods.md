# Methods deep-dive

## Topic 1: Setpoint-dependent spectroscopy and junction control

**What the paper does.** Feedback stabilizes at (Vset, Iset), then opens; same lateral position; setpoints 0.1–50 nA (vortex, gap), 1–8 nA (1 T); T = 400 mK (Sec. IV, App. A).

**What standard practice requires.** Demonstrated junction stability over the height range, and stated energy resolution and Vset (unverified judgement).

**Assessment.** Gap. Sound in design: a fixed-position height series on one island is a direct, reproducible-in-principle knob, and the raw dots are plotted for every setpoint. But Vset, modulation, resolution, I(z), acquisition order, reversal and maps are absent.

**Claims affected.** A-01, C-01, C-02, E-01.

**What would close it.** Publish I(z) and G·R_N, Vset, modulation, up-and-down series and maps at high setpoint.

## Topic 2: Transport model

**What the paper does.** Product ρ(eV)·G_env(V), with G_env from the boundary sine-Gordon TBA of a two-barrier resonant level (Eq. (3), Apps. C, D).

**What standard practice requires.** Convolution with P(E) in weak tunneling [C-004]; the two-barrier mapping is derived near the symmetric point [C-003].

**Assessment.** Gap. TBA goes beyond perturbative P(E) for a flat density of states, which is a sound aim. Applying it multiplicatively to a structured density of states, and to a strongly asymmetric junction, is not derived. With Γt ∝ Iset the overcoupled assignment also conflicts with the current–height law (B-04).

**Claims affected.** B-04, B-05, C-04, D-02, D-03.

**What would close it.** A junction model that yields both I(z) and the spectra, with convolution.

## Topic 3: Fitting

**What the paper does.** Global fits with shared parameters, one monotonic λi per spectrum, free Teff, hand-built weights up to about 46 (vortex, one channel), 160 (two channel) (App. E, Fig. 7). Spectra normalized at 5 mV.

**What standard practice requires.** Residuals, uncertainties, sensitivity to weights and constraints (unverified judgement).

**Assessment.** Gap. Disclosing the weights and tabulating global parameters is good practice. λi, TB,i, residuals and uncertainties are missing; the weights sit on the features to be explained; monotonic directions are imposed and then read back as results; Teff ranges 0.51–1.89 K.

**Claims affected.** C-03, C-04, C-06, D-02, D-03, D-05, E-04.

**What would close it.** Unweighted residuals, λi tables, intervals, fits with constraints removed and Teff fixed.

## Topic 4: Controls and alternatives

**What the paper does.** 1 T normal-state series; high-tip vortex line scan (Fig. 5).

**What standard practice requires.** A case where the test should give the other answer, several vortices, and checks at several positions [C-002].

**Assessment.** Gap. The 1 T series is a relevant control but shows a 1–5% effect with incomplete suppression of superconductivity not excluded [C-005]. One vortex; no positive or known-trivial control.

**Claims affected.** A-02, A-04, C-05, E-01, E-02.

**What would close it.** Height series on several vortices and positions, field series, and a reference of known character.

## Topic 5: Normalization and consistency between measurements

**What the paper does.** Vortex and gap spectra normalized at 5 mV; 1 T spectra at 0 mV.

**What standard practice requires.** Absolute conductance when a prediction is in conductance units (unverified judgement).

**Assessment.** Gap. Absolute G is never shown. At 8 nA the 1 T zero-bias depression relative to the mean of ±5 mV is about 5% (read from Fig. 1(b)), against about 22% relative to 5 mV for the vortex series (Fig. 2(a)). The fit can absorb this with a different TB, but the difference is not discussed. Text quotes ω0 ≃ 0.42 meV (App. D) against 0.342/0.506 in Table I, and the intro gives rv ≃ 0.18 where Sec. V gives the single-channel 0.19; App. F says three fits where Table I says four.

**Claims affected.** A-05, B-05, C-05, D-03.

**What would close it.** Absolute spectra and one consistent set of numbers.

## Topic 6: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Data and analysis code, or a precise description (cards C-AVAILABILITY).

**Assessment.** Gap. The TBA implementation and per-spectrum parameters cannot be reproduced from the text alone.

**Claims affected.** C-04, D-02.

**What would close it.** Deposit spectra, currents, fit code and parameters.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs | Topic 6 |
| P-2 | uncertainties on parameters | departs | A-05, D-03; Topic 3 |
| P-3 | resolution and temperature calibration | departs | C-01; Topic 1 |
| P-4 | null or reversed control | not enough detail to tell | A-02, E-01; Topic 4 |
| P-5 | alternatives measured | departs | E-01; Topic 4 |
| P-6 | processing described | complies | App. E; Topic 3 |
| P-7 | robustness to fit choices, raw data | departs | D-02, D-05; Topic 3 |
| P-8 | independent evidence | departs | E-01 |
| P-9 | conclusions match results | departs | E-03 |
| P-10 | values consistent | departs | B-05; Topic 5 |
| P-11 | figures match text | departs | A-03, D-02 |
| P-12 | number of vortices and repeats | departs | C-01, E-01; Topic 4 |
| P-13 | junction stability | not enough detail to tell | A-01; Topic 1 |
| P-14 | P(E) convolution | departs | B-05; Topic 2 |
| P-15 | r fixed independently | departs | C-06, D-03 |
| P-16 | filter conditions | not enough detail to tell | C-05, E-02 |
| P-17 | mapping within regime | departs | B-04; Topic 2 |

## Effect on verdicts

No verdict changed.
