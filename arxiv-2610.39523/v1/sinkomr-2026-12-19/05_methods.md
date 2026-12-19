# Phase 5: Methods deep-dive

Sources used: C-001, C-002 (full text), C-003 (full text), C-005 (abstract). Calculations are those of Groups B–D.

## Topic 1: The I-V protocol and the definition of nonreciprocity

**What the paper does.** DC current sweeps from +20 mA to −20 mA in 1 mA steps (p. 3) in both cryostats, with the traces named forward (I+) and backward (I−); η from Eq. 1 with I_C+ the switching current and I_C− the return current of the same sweep leg (p. 8). Dwell time, sweep rate and the number of repeats are not given; Fig. 4d (NbN, 14 T system) shows a forward sweep only.

**What standard practice requires.** The diode signal is the difference between the critical currents of the two polarities, and equally between the two return currents, with both sweep orders and sweeps from zero in each polarity as a check against heating (C-001 main text and Methods; C-002 Eq. 7). A field-induced effect is expected to change sign with the field (C-002).

**Assessment.** Gap. With these definitions η measures the width of the hysteresis, as the figures show (C-05, B-03). The loops themselves are clear, are shown over the same range for Mo in both cryostats and show the main features at the scale of the plot. The 1 mA step is a quarter of the switching current in the 14 T system, so the 14 T value of η is uncertain by about ±0.14.

**Claims affected.** B-03, B-05, C-01, C-03, C-05, C-07, D-04, F-01.

**What would close it.** The raw sweeps with I_c+, |I_c−|, I_r+, |I_r−| and uncertainties; sweeps in the reverse order and from zero in each polarity; a smaller step.

## Topic 2: Thermometry and comparability of the two cryostats

**What the paper does.** Oxford Mercury iTC in the CCR; the 14 T system's temperature measurement is not described. Both are reported at the nominal "T = 4.5 K". The Tc in the 14 T system is never shown. The same source and voltmeter are said to be used, but the source is named as either of two models (p. 3).

**What standard practice requires.** A comparison between two cryostats establishes that the sample temperature is the same (for example, the same Tc from R(T) in each, or the same I-V at low power) (P-26).

**Assessment.** Gap. The switching current is about 3 times lower in the 14 T system (4.0 to 4.2 against 12.1 mA) and the resistive branch is 2.8 against 7.5 Ω. The effective temperature that would reproduce the first difference, if I_c ∝ (1 − T/Tc)^n with n = 1 to 2, is 5.0 to 5.4 K against the nominal 4.5 K (calculation with Tc = 5.8 K; a hypothesis, not a measurement). The difference in resistive slope is a second sign of a different film state, mounting or contacts. The statements that the 14 T mounting thermalizes better (C-02) rest on a schematic.

**Claims affected.** C-01, C-02, D-01, D-07, E-03.

**What would close it.** R(T) and I-V in both systems on one film and one set of contacts, with a thermometer on the sample.

## Topic 3: Self-heating: is the thermal explanation quantified?

**What the paper does.** A qualitative argument with [32], [33], and the simulation (Topic 5). No power, thermal conductance, sweep-rate or temperature dependence is given.

**What standard practice requires.** A hot-spot interpretation is checked against a power balance and against the dependence of the switching and return currents on the bath temperature and thermal link (C-005 abstract describes the model; P-25).

**Assessment.** Gap, with a plausible picture. From Fig. 4a and Fig. 1a, R_n = 7.5 Ω; P_sw = (12.1 mA)² × 7.5 Ω = 1.1 mW; P_r = (2.0 mA)² × 7.5 Ω = 30 µW; heating the film by 1.3 K (4.5 → 5.8 K) with 1.1 mW needs a film-to-bath conductance of at most 0.85 mW/K. The tape of Fig. 5 with the paper's own room-temperature k = 0.12 W m⁻¹ K⁻¹ gives 14 mW/K (0.12 × 24×10⁻⁶ m² / 2×10⁻⁴ m = 14.4 mW/K; 200 µm, 24 mm²), 17 times too much; the link would need to be at least 17 times worse, which is possible at 4 K (recollection; not verified). The retrapping-to-switching ratio changes from 0.17 to about 0.7 between the cryostats (C-01), which in the hot-spot model means a better link in the 14 T system; the ratio of the return currents (3.0/2.0 = 1.5 ± 0.4) would correspond to a heat-transfer coefficient larger by about 2.3 (1.2 to 3.8) if I_r ∝ √h, an assumption of the hot-spot model (C-005) which the paper does not apply. All of this is consistent with a thermal origin and none of it is shown by the paper.

**Claims affected.** D-01, D-02, D-04, D-07, F-01.

**What would close it.** I_sw and I_r against sweep rate and bath temperature; the power at I_r; one cryostat with the exchange gas varied.

## Topic 4: The NbN reference

**What the paper does.** A 100 nm NbN film, "NbN-100 nm", measured at 10 K in the CCR (±20 mA, both legs) and at 12 K in the 14 T system (±4 mA, forward leg only). No growth, Tc, R(T), thickness method or structure is given.

**What standard practice requires.** A reference film is characterized as the sample is and measured under the same protocol and at the same reduced temperature (P-27).

**Assessment.** Gap. The CCR trace is a hysteretic loop (C-06) and shows that hysteresis occurs in a second material. The 14 T trace is a smooth curve with no switching over a five times narrower range; the paper gives no Tc, so the temperature relative to Tc is unknown. η "zero" has no meaning for that trace (C-09). The absence of weak links in NbN is asserted (C-08).

**Claims affected.** C-06 to C-10, D-07.

**What would close it.** NbN R(T), Tc and structure; the same range and both legs in both systems at the same T/Tc.

## Topic 5: The thermal simulation

**What the paper does.** Energy2D on a layered stack with room-temperature constants; an initial temperature difference; two conditions, conduction and conduction plus convection; no Joule source and no helium model (p. 9).

**What standard practice requires.** Constants and interfaces valid near 4 K, the dissipated power, and a relaxation time that can be compared with a measured one (P-28).

**Assessment.** Gap. The model shows that adding a heat path equilibrates faster, which is expected. The layers' own relaxation times at room temperature are about 3 ms (0.5 mm Si) to 0.5 s (0.2 mm tape) (calculation, p. 9 constants), against the minutes of Fig. 6, so the time scale of the figure comes from the model's boundary and not from the sample. The paper states this limitation itself on p. 9 ("a qualitative representation") but the Conclusion claims the simulations "reproduce" the dynamics.

**Claims affected.** D-05, C-02.

**What would close it.** See D-05.

## Topic 6: Structural characterization

**What the paper does.** GI-XRD at a synchrotron beamline (wavelength and angle not given), Raman at 532 nm (power not given), SEM plan view and cross-section (Fig. 3).

**What standard practice requires.** Stated wavelength, reference patterns and, for grazing incidence, the probed depth; at least two bands for a Raman phase assignment (C-003: 820 and 1000 cm⁻¹ for MoO₃).

**Assessment.** Mixed. The cross-sectional thickness (128 nm) is clear (A-03). The XRD labels cannot be checked and the text and the figure disagree on which peaks are Mo (A-05); the Raman band is a single weak hump on a rising background and is cited to a MoO₂ paper (A-06). The techniques establish oxide signals, not where the oxide is (A-07).

**Claims affected.** A-04 to A-07, E-01, E-02.

**What would close it.** See A-04 to A-07.

## Topic 7: Uncertainty, data and availability

**What the paper does.** No uncertainty is given on Tc, switching currents, η or the thickness; the traces appear as straight-line segments; no data or code statement; film geometry not given though J_C and J_sw are used; one Mo film and one NbN film (the abstract and methods use plurals).

**What standard practice requires.** Uncertainties on the headline quantities; raw data for the key traces; the number of independent samples (P-1, P-3, P-9, P-19).

**Assessment.** Gap. Each is a Minor point in itself; together they mean that the comparison of η between cryostats (C-03) has an unstated, large uncertainty at 14 T and that every conclusion rests on single traces of one film in each system.

**Claims affected.** C-03, C-04, A-01, A-03.

**What would close it.** A table of I_sw and I_r for both legs with uncertainties, from repeated sweeps and from more than one film, and the data in a repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 7 |
| P-2 | Protocol and analysis detail | departs | Topics 1, 7; C-03 |
| P-3 | Uncertainty stated | departs | A-01, C-03; Topic 7 |
| P-4 | Uncertainty carried into η | departs | C-03, C-04 |
| P-5 | Thermometry and calibration | departs | Topic 2; C-02 |
| P-6 | Control comparison | departs | C-08, D-07; Topic 4 |
| P-7 | Alternatives tested | departs | D-01, E-01, E-03; Topic 3 |
| P-8 | Processing steps described | not enough detail to tell | Fig. 1–4 traces drawn as line segments; Q-12 |
| P-9 | Raw data shown | departs | B-02; Topic 7 |
| P-10 | Robustness of I_sw, I_r, η to the step | departs | C-03; Topic 1 |
| P-11 | Evidence for tier-3 claims | not applicable | no tier-3 claim in the registry |
| P-12 | Independent lines of evidence | departs | D-07, F-02, A-07 |
| P-13 | Conclusions matched to results | departs | F-01, F-02, E-02, D-05 |
| P-14 | Values beyond established limits | complies | A-01 (the enhancement over bulk is stated and discussed); A-02 |
| P-15 | Same values everywhere | departs | C-10, D-06; Fig. 1b, 4a values agree; the number of films is stated differently in the abstract, methods and results |
| P-16 | Numbers recomputed | complies | C-03, C-04 (η = 0.72, 0.17; 77.5%, 4.4-fold); C-09 (0.80–0.82 against 0.84) |
| P-17 | Figures show what the text says | departs | A-05, B-03, B-05, E-02 |
| P-18 | Separate measurements, separate data | departs | Fig. 1b, 2b and 4a appear to be one trace (B-02); not stated as replotted |
| P-19 | Number of independent samples | departs | Topic 7 |
| P-20 | Effect sizes with uncertainties | departs | C-03 |
| P-21 | Analysis choices disclosed | departs | Topic 7 (representative traces, one temperature, one sweep order) |
| P-22 | Scatter fits the measurement | not enough detail to tell | the traces are line segments; no scatter is visible |
| P-23 | Diode defined as I_c+ against \|I_c−\| and I_r+ against \|I_r−\| | departs | B-03, C-05 |
| P-24 | Sweep order, start from zero, B-odd tests | departs | B-03, B-05, D-04 |
| P-25 | Self-heating quantified | departs | D-01, D-02; Topic 3 |
| P-26 | Like-for-like cryostat comparison | departs | C-01, C-02, C-10; Topic 2 |
| P-27 | NbN reference characterized and matched | departs | C-08, C-09, C-10; Topic 4 |
| P-28 | Simulation relevant at 4 K | departs | D-05; Topic 5 |
| P-29 | Phase assignment traceable | departs | A-04, A-05, A-06; Topic 6 |

## Effect on verdicts

No verdict changed.
