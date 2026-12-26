# Phase 5: Methods deep-dive

## Topic 1: Gain mapping and normalization

**What the paper does.** S21 with and without pump, averaged over 4–8 GHz against flux and power (Figs. 2, 4).

**What standard practice requires.** A stated reference and calibrated flux and power axes (reviewer's judgement).

**Assessment.** Sound for showing where gain appears. Gap: the normalization reference, the meaning of Φ (peak or mean) and the pump-power calibration are not stated. By this review's calculation, −66.5 dBm (the 4WM point) is a 3.0 µA peak current in 50 Ω, or 2.3 µA in the model line impedance of 86 Ω at that flux, against a 2.35 µA maximum supercurrent of a SNAIL with the App. B values. The pump would sit close to the supercurrent limit, so the quoted input power or the model Ic deserves a check.

**Claims affected.** B-02, B-03, B-04, B-06.

**What would close it.** State the reference and calibration; give the line attenuation.

## Topic 2: Field-profile extraction

**What the paper does.** Gaussian profile with one fitted Δ0 from a 4 GHz phase trace (Sect. IV).

**What standard practice requires.** Uncertainty and a test of the assumed shape (reviewer's judgement).

**Assessment.** The decay of the phase oscillations is a good, direct in-situ signature of non-uniform flux and is a strength. Gap: shape assumed, no uncertainty, departure above 4.5 Φ0, coil estimate not shown.

**Claims affected.** D-01, D-02, A-04, E-01.

**What would close it.** Multi-frequency fits, alternative shapes, coil and film simulation.

## Topic 3: Modelling

**What the paper does.** A three-mode linearized model with phenomenological loss (App. B) and a multi-mode harmonic balance with third-order expansion (App. C).

**What standard practice requires.** One parameter set, validity of the expansion, convergence, and a null case (reviewer's judgement).

**Assessment.** Sound: both are spatially resolved and use the fitted profile. Gaps: no uniform-field run; different Cg and plasma frequency in the two; Ic, CJ and truncation missing for the multi-mode model; pump phase amplitude above 1 rad with a third-order expansion; Eq. B7 uses i3/4 for the pump self-term where the expansion of B3 gives i3/8; the leakage conductance (κleak|Δp|², times a weight ≥1) is, at |Δp| ≈ 1.5 rad, an order of magnitude above the Qi = 200 term, so modelled loss is set mainly by a fitted phenomenology while the measured insertion loss is 0.5 dB (estimate by this review, unpumped versus pumped comparison not made in the paper).

**Claims affected.** F-01, F-02, F-03, E-02, E-05.

**What would close it.** Δ0 = 0 runs, convergence tests, released code.

## Topic 4: Reviewer's cross-check of the mechanism

**What was done (calculation by this review).** Fig. 3b was digitized (0.775 to 0.99). For each SNAIL the minimum phase, i1, i2 and L were solved with App. B values (α = 0.12, Ic = 2.1 µA, CS = 45.3 fF, Cg = 100 fF). Signal and idler were propagated cell by cell with da_s/dn = i g_n a_i* e^{iθ_n}, g_n = (i2/i1) Δp_n √(k_s k_i)/4, θ_n = Σ(k_p − k_s − k_i), undepleted pump with Δp_n = k_p √(2P√(L_n/Cg))/(ω_p φ0); no loss, reflections, SPM or XPM. Because δ exceeds 1 rad at −74 dBm, P was set to an effective −90 to −82 dBm; absolute gains are not comparable with data.

**Result.** At −86 dBm the largest 6 GHz gain over 0–10 Φ0 was 34, 29 and 29 dB (10, 11, 12 GHz) with the profile against 20, 4 and 3 dB uniform. At −90 dBm the profile gave 3 dB onsets near 0.4, 1.7 and 1.7 Φ0 and the uniform line none. At −82 dBm both exceeded 40 dB and no difference in onset remained.

**Assessment.** Inhomogeneity can raise 3WM gain for 11 and 12 GHz pumps, which supports the plausibility of the paper's idea. Onsets depend on the assumed pump amplitude and do not reproduce 2.0, 3.3 and 6 Φ0. Falsified if a full solution with Δ0 = 0 gives the same maps.

**Claims affected.** E-02, E-05 (plausibility only).

**What would close it.** The same comparison with the authors' full model.

## Topic 5: Noise calibration

**What the paper does.** 2D PNCF for losses, two-mode model, Callen–Welton photons (App. A).

**What standard practice requires.** Loss budget, fit constraints and uncertainty composition [C-007].

**Assessment.** Sound in design: temperature-swept calibrated source, idler noise included. Gap: apparent floor at 0.50, definition of ns + ni against Eq. A3, meaning of ±.

**Claims affected.** G-01, G-03.

**What would close it.** Publish constraints and budget.

## Topic 6: Data for excluded alternatives, availability

**What the paper does.** Cites broadband measurements in words; data on request; no code.

**What standard practice requires.** Data that carry an argument are shown; analysis reproducible (reviewer's judgement).

**Assessment.** Gap: the SHG and band-gap exclusions cannot be checked, and the stated 18 GHz edge equals the upper limit of the room-temperature amplifier (Fig. 6 caption).

**Claims affected.** C-01, C-02.

**What would close it.** Show the traces; deposit data and code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Uncertainties stated | departs | D-01, B-07, G-01 |
| P-3 | Calibrations described | departs | Topic 1 |
| P-4 | Null control present | departs | E-05 |
| P-5 | Alternatives measured | departs | C-01, C-02 |
| P-6 | Processing described | not enough detail to tell | Topic 1 |
| P-7 | Underlying data shown | departs | Topic 6 |
| P-8 | Conclusions match results | departs | F-02, G-03, E-06 |
| P-9 | Values beyond limits | not enough detail to tell | Topic 1 (pump current); noise is above the SQL |
| P-10 | Values consistent | departs | B-07, F-02, C-01 |
| P-11 | Numbers recomputable | departs | E-03 (A-04 complies) |
| P-12 | Device count and generality | departs | D-03, G-04 |
| P-13 | Scatter fits measurement | departs | G-01 |
| P-14 | Domains match coherence length | departs | E-02 |
| P-15 | Uniform-medium reference | departs | E-05, F-01 |
| P-16 | Profile unique and checked | departs | D-01, D-02 |
| P-17 | Expansion valid at pump level | departs | Topic 3, F-02 |
| P-18 | Losses and uncertainty carried | not enough detail to tell | G-01 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changes are logged in 07_verification.md.
