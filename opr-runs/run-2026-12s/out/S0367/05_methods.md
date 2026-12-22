# Methods deep-dive

## Topic 1: Device and transport measurement

**What the paper does.** Shadow-evaporated Al/AlOx/Al, four-wire dc at 80 mK, Fraunhofer minimum at 17 mT to remove supercurrent (p.4, p.9, Ext. Fig. 5).

**What standard practice requires.** Characterisation of the undriven junction and a way to separate Cooper-pair from quasiparticle current.

**Assessment.** Sound. Undriven traces are symmetric, the Fraunhofer pattern is shown and the zero-field diode is also shown. Gap: Methods R□ (10 kΩ µm²) disagrees with RN A (2560 Ω µm²); the capacitance estimate rests on a literature specific capacitance of 100 ± 25 fF/µm² (C-007), so C and βC carry at least ±25%.

**Claims affected.** A-03, A-04, A-05.

**What would close it.** One consistent set of junction parameters.

## Topic 2: Drive amplitude and phase calibration

**What the paper does.** Gap-closing calibration against √Pmw (SI 3, Fig. 10).

**What standard practice requires.** Calibration at each drive frequency at the measured junction, and a phase reference when two tones are combined (reviewer's judgement, unverified).

**Assessment.** Gap. Calibration at f on Device 1 and at 2f only on Device 3; no phase calibration; P*mw units wrong (0.23 √W, not 0.23 W). The labelled Vac = V1 = 2V2 = 2.10 Δ/e conflicts with the measured zero current at zero bias (claim B-03).

Calculation (reviewer, recomputed independently in verification). Static current: I0(V) = (1/eRN) ∫ n(E) n(E+eV) [f(E) − f(E+eV)] dE with BCS density of states, Δ = 189 µeV, Dynes Γ = 0.02 Δ (SI Table 1), RN = 160 Ω, T = 80 mK. Quasi-static dc current: I(V) = average over one period of I0(V + V1 sin x + V2 sin(2x+θ)), θ = −π/2.

| V1, V2 (µV) | I(0) (nA) | V at −50 nA (µV) | V at +50 nA (µV) |
|---|---|---|---|
| 397, 198 (labelled 2.10 Δ/e) | 558 | −105 | −95 |
| 291, 58 (SI Fig. 12) | 17 | −116 | 24 |
| 253, 127 (SI 6, Eq. 45) | 70 | −149 | −4 |
| Fig. 2c data (read) | about 0 | −150 ± 10 | 35 ± 5 |

With a much sharper gap edge (Γ = 3×10⁻⁴ Δ) the rows become 578, −107, −97; 0.3, −146, 31; and 43, −189, 1. In both cases the labelled amplitude gives hundreds of nA at zero bias. A total peak of 2.10 Δ/e (V1 = 265, V2 = 132) gives about 140 nA.

**Claims affected.** B-02, B-03, B-04.

**What would close it.** Junction-level V1, V2 and θ for each trace, with calibration maps at both frequencies on Device 1.

## Topic 3: Tien-Gordon model

**What the paper does.** Eqs. (3)–(4) and SI 5, with Gaussian broadening; curve labelled "Numerical fit".

**What standard practice requires.** Stated parameters equal to measured ones, or declared fit parameters; a check of how far the result differs from the quasi-static limit, which holds when the nonlinearity is broad compared with ħω/e (C-005, C-006).

**Assessment.** The formalism is standard, apart from a sign: with Eq. (1), Σ pn I0(V + nhf/e) gives the mirrored polarity; V − nhf/e agrees with the time average. Reviewer's calculation: pn = |Fourier coefficient|² of exp[i(α1 cos x + α2 cos(2x+θ))], α1 = eV1/hf, α2 = eV2/2hf, f = 1.405 GHz, θ = −π/2; both sum and time average broadened by σ = 3 µV; V from −250 to 100 µV in 2 µV steps; Γ = 0.02 Δ. For (V1, V2) = (291, 58), (397, 198) and (253, 127) µV the median difference is 0.5, 2.3 and 2.5 nA and the maximum 14, 28 and 31 nA; with the printed sign the median is 160, 960 and 300 nA. The gap-edge width is not large compared with hf/e = 5.8 µV, so the agreement is a numerical result, not automatic. Parameters in SI Fig. 12 (V1 = 291, V2 = 58, T = 200 mK) differ from the experiment's.

**Claims affected.** B-06, B-07, B-09.

**What would close it.** Code release; model at calibrated amplitudes for several phases.

## Topic 4: Switching current and supercurrent-diode analysis

**What the paper does.** η_S from positive and negative switching currents (Eq. 5, Fig. 3).

**What standard practice requires.** A voltage criterion, resolution and, for stochastic switching, repeated sweeps (reviewer's judgement, unverified).

**Assessment.** Gap: none of the three is stated. η_S near 1 rests on onset-of-voltage as the criterion. The angle dependence is peaked, not sinusoidal.

**Claims affected.** D-02, D-03.

**What would close it.** State the criterion; show η_S versus θ with repeats.

## Topic 5: RSJ simulation

**What the paper does.** Overdamped RSJ with series resistance (SI 7).

**What standard practice requires.** A junction model matching the damping; here βC ≈ 200 calls for a capacitive term (reviewer's judgement, unverified).

**Assessment.** Gap: no capacitance, inconsistent parameters between captions, no quantitative comparison.

**Claims affected.** D-07.

**What would close it.** RCSJ simulation with measured values.

## Topic 6: AC rectification and absolute-diode test

**What the paper does.** Low-frequency bias, 500 averages (Fig. 4, Ext. Figs. 7, 8).

**What standard practice requires.** For a blocking claim, current and voltage over the whole reverse half-cycle into a defined load (reviewer's judgement, unverified).

**Assessment.** Rectification is clearly shown. The "absolute" case is current-biased hysteresis. Fig. 8d has a sign inconsistent with Fig. 8c.

**Claims affected.** E-02, E-05.

**What would close it.** Voltage-biased or loaded test; corrected Fig. 8d.

## Topic 7: Availability and statistics

**What the paper does.** Data and code on request; two devices show diode behaviour.

**What standard practice requires.** Deposited data for main results.

**Assessment.** Gap: no repository, no uncertainties, no repeat counts.

**Claims affected.** E-02.

**What would close it.** Deposit traces and code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code deposit | departs | Topic 7 |
| P-2 | Analysis repeatable | departs | Topics 3, 5 |
| P-3 | Uncertainties | departs | Topic 7; claim C-03 |
| P-4 | Calibration described | departs | Topic 2 |
| P-5 | Null control | complies | claim B-08 |
| P-6 | Alternatives tested | departs | claims B-09, D-05 |
| P-7 | Fit parameters disclosed | departs | claim B-07 |
| P-8 | Consistent values | departs | claims A-03, B-03, B-04 |
| P-9 | Recomputable numbers | departs | claims A-04, A-05, B-06 |
| P-10 | Figures match text | departs | claims D-02, E-02, E-05 |
| P-11 | Conclusions match results | departs | claims F-03, F-09, F-10 |
| P-12 | Prior best stated | departs | claim F-07 |
| P-13 | Devices and repeats | not enough detail to tell | Topic 7 |
| P-14 | Quantum vs quasi-static | departs | claim B-09 |
| P-15 | Calibration at each frequency and phase | departs | Topic 2 |
| P-16 | Model parameters | departs | claim B-07 |
| P-17 | Damping in model | departs | claim D-07 |
| P-18 | Voltage criterion | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
