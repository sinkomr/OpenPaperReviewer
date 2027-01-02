# Methods deep-dive

## Topic 1: Harmonic detection and current dependence

**What the paper does.** Drives a 23 Hz current up to 5 µA and records transverse voltages at 3ω to 11ω (pp. 5–7, Fig. 2).

**What standard practice requires.** A log–log test of the exponent for each harmonic, the lock-in phase and quadrature, frequency independence, and a measured source and amplifier harmonic floor; Li et al. use a resistor test [C-002].

**Assessment.** Gap. No exponent is fitted. Read from Fig. 2a, V3ω at 2.5 µA is about 0.18–0.26 of its 5 µA value (I³ gives 0.125; I² gives 0.25). Log–log slopes of digitized traces from about 2 to 5 µA are mostly 1.9 to 2.6. 5ω traces give about 3 (2.7–3.5). The 7ω traces are too noisy to fix a power but lie well above an I⁷ curve anchored at 5 µA between 2.5 and 4 µA. The supplementary fits of I⁹ and I¹¹ (Fig. 2) and of I³, I⁵, I⁷ (Fig. 17) depart visibly from the data; the low-current fits in S3 (Fig. 12a–d) are closer. Sound: signals are well above scatter for 3ω and 5ω, θ and θ+180° traces agree, a series resistor shows no harmonics (Supplementary Fig. 13) and the signals do not change from 17 to 137 Hz (Supplementary Figs. 6, 9).

**Claims affected.** B-02, B-03, D-06, F-01.

**What would close it.** Log–log plots with fitted exponents from the raw data, both lock-in quadratures, two or three frequencies, and the same sweep on a resistor of matched impedance.

## Topic 2: Artefacts, above all heating

**What the paper does.** Supplementary Note 3: frequency sweep (capacitive coupling), a series 2 kΩ resistor (lock-in), DC two-probe I–V (contacts), and for Joule heating four arguments: no specific periodicity, no sign change across neutrality, independence of the data sampling interval, and linear DC I–V.

**What standard practice requires.** A quantitative comparison with the resistance's temperature and current dependence.

**Assessment.** Sound for source, lock-in and capacitive origins. Gap for heating: none of the four arguments tests it (block E-01). The main text gives reason to need the test: Rxx rises from about 2.33 kΩ near 28 K to about 2.94 kΩ at the lowest T (Fig. 1c), and the harmonics grow in the same range. Estimate: for R(t) = R0[1 + α ΔT(t)] with ΔT(t) = ΔT̄(1 − cos 2ωt), the 3ω to 1ω ratio is |α|ΔT̄/2. The observed V3ω/V1ω_xy = 18.5/2000 = 0.0093 needs |α|ΔT̄ = 0.019. With |α| = 0.012–0.02 per K (read from Fig. 1c), ΔT̄ = 0.9–1.6 K at a dissipated 62 nW (5 µA, 2.5 kΩ). Whether this device heats, or its electrons decouple, by that much cannot be estimated from the paper. The same assumption predicts a longitudinal third harmonic of order 0.0093 × 12.5 mV ≈ 120 µV, which is a direct test; neither v1 nor the recovered supplement shows Vxx at 3ω. The assumption that the mixed transverse signal has the temperature coefficient of Rxx is the weak point.

**Claims affected.** E-01, B-03, D-02, F-01.

**What would close it.** V3ω_xx at each angle, Rxx against d.c. current compared with Rxx(T), and a second substrate or thickness with different heat sinking.

## Topic 3: Lead geometry and mixing of longitudinal signal

**What the paper does.** Twelve leads on a disc; θ set by the current pair (p. 5).

**What standard practice requires.** Statement of which pairs are voltage probes, and the first-harmonic angle dependence.

**Assessment.** Gap. Supplementary Fig. 5 shows the first-harmonic Vxx is twofold (12.4–16.7 mV). V1ω_xy at 330° is −0.4 kΩ against a zero-field Hall resistance near 0.07 kΩ, so the transverse probes see mostly longitudinal-type voltage. Any nonlinearity of that resistance appears at Vxy. The θ-independent part of V3ω is −3.3 µV against a 22.7 µV angular part.

**Claims affected.** B-03, C-01, F-01.

**What would close it.** Antisymmetrize in magnetization and by Onsager-reciprocal lead exchange, so that the Hall-type part is separated from the symmetric part.

## Topic 4: Time-reversal parity

**What the paper does.** Measures at zero field; no field-trained pair of states is compared.

**What standard practice requires.** A Berry curvature multipole response reverses with magnetization [C-001] [C-002].

**Assessment.** Gap. This is the most direct test of the proposed mechanism.

**Claims affected.** B-03, F-01, G-02.

**What would close it.** Train the sample with ±B, return to zero and compare V3ω, V5ω.

## Topic 5: Replication, sample description and consistency

**What the paper does.** Main text shows one 5SL device (S1); the supplement adds a second 5SL (S2), a thin flake (S3) and a 6SL (S4). No methods section.

**What standard practice requires.** Sample preparation, thickness and composition determination, number of devices, data availability.

**Assessment.** Gap. Values disagree between panels: at 5 K, 5 µA, 330°, V3ω is about −13.7 µV in Fig. 3b against −18.5 µV in Figs. 2a and 3c (reading ±1 µV); the gate condition for Fig. 3b is "without applying gate voltages". V7ω at zero gate in Fig. 3a is about −0.9 µV against 0.6 µV in Fig. 3c (±0.2 µV). The generation efficiencies quoted at 1.8 K are mutually consistent with one V1ω_xx of about 13 mV, which was checked.

**Claims affected.** D-01, D-03, D-04, D-08, D-09.

**What would close it.** A methods section, the state and thermal history for each panel, and the source data.

## Topic 6: The model calculation

**What the paper does.** Isotropic Dirac surfaces; multipoles against Ef (pp. 9–11, Fig. 4).

**What standard practice requires.** A predicted voltage with its angle, gate and temperature dependence [C-001].

**Assessment.** Gap: no magnitude, no angle dependence, null at neutrality.

**Claims affected.** F-01, F-04, F-07.

**What would close it.** σ components times a measured scattering time, converted to voltage for this geometry.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs (v1 gives none) | Topic 5 |
| P-2 | Analysis repeatable | departs | Topic 5 |
| P-3 | Uncertainties stated | departs | D-03, D-04 |
| P-4 | Uncertainties propagated | departs | D-05 |
| P-5 | Instrument harmonic floor | complies (series resistor) | Topic 1 |
| P-6 | Condition where effect vanishes | complies in part | D-02 |
| P-7 | Alternatives measured | departs (heating) | E-01, Topic 2 |
| P-8 | Processing described | departs | Topic 5 |
| P-9 | Raw data and robustness | not enough detail to tell | Topic 5 |
| P-10 | Evidence proportional | departs | B-03, F-01 |
| P-11 | Conclusions match results | departs | F-01, D-02 |
| P-12 | Samples and values consistent | departs | Topic 5 |
| P-13 | Figures show what text says | departs | B-02 |
| P-14 | Beyond established limits | not applicable | — |
| P-15 | Number of samples | complies in part (four devices) | D-08, D-09 |
| P-16 | Effect sizes with uncertainties | departs | D-06 |
| P-17 | Choices disclosed | not enough detail to tell | Topic 5 |
| P-18 | Scatter fits measurement | complies | B-01 |
| P-19 | Harmonics follow I^N | departs | B-02, Topic 1 |
| P-20 | Heating quantified | departs | Topic 2 |
| P-21 | Reversal with magnetization | departs | Topic 4 |
| P-22 | Angle form allowed by symmetry | departs | F-06, F-01 |
| P-23 | Model predicts data | departs | Topic 6 |

## Effect on verdicts

No verdict changed.
