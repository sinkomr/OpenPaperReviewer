# Methods

## Topic 1: resonator kinetic inductance and its calibration

**What the paper does.** Quarter-wave Nb resonators terminated by MoTe2 devices; Eqs. 1, 2 and 8-13; Al and NbSe2 devices as controls.

**What standard practice requires.** A stated conversion with checkable prefactors and a measured background from reference or control resonators [C-005].

**Assessment.** Sound: the frequency resolution, about 1 ppm, and the controls. Gap: Eq. 1 is half the London result, the energy relation behind Eq. 13 may put currents low by about 1.27, and no L_K, λ(0), Q_l or Q_c is tabulated.

**Claims affected.** A-03, C-03, C-11.

**What would close it.** A per-device table of L_K, λ(0), f0, Q_l, Q_c, attenuation and power.

## Topic 2: temperature-independent assumptions of the resonator

**What the paper does.** Takes the whole shift of the loaded resonator as the sample's kinetic inductance.

**What standard practice requires.** The two-level-system shift, quadratic in T well below hf/2πk ≈ 27 mK, is measured or bounded [C-003]; the background is read from a reference resonator [C-005].

**Assessment.** Gap: no reference subtraction is described. The Al device, flat to about 1 kHz from 19 to 200 mK, limits a shift of this kind in a bare resonator to well below the Fδ ≈ 1.3×10⁻⁴ that would explain the MoTe2 data, but it lacks the MoTe2/NbN processing.

**Claims affected.** B-02, B-05.

**What would close it.** A reference resonator on the same chip, and f(T) up to 0.5 K with the TLS minimum located.

## Topic 3: fitting of the temperature dependence

**What the paper does.** f(0) from a quadratic fit, then a log-log slope (SI B); window T < Tc/3 in Fig. 2 and narrower per-device windows in Fig. 9.

**What standard practice requires.** f(0), amplitude and exponent fitted together, the window stated and varied, and gapped forms fitted alongside [C-002].

**Assessment.** Gap: the exponent is conditioned on f(0) (a joint fit gives 2.5; an error-weighted slope with the quadratic f(0) reproduces 2.12); the zero used in Fig. 5 differs from that of Fig. 2C by 2.64 fH at every point; Tc is not stated (110 mK is inferred from Fig. 2). The temperature ticks on the top axis of Fig. 2A do not match its lower axis (the "0.03 K" tick sits at 26 mK).

**Claims affected.** B-02 to B-08.

**What would close it.** Joint fits with covariance for all devices over one stated window, with residuals for power-law and multi-gap forms.

## Topic 4: current dependence, power and heating

**What the paper does.** Power sweeps at several temperatures; converts power to current by input-output theory; removes points by error-bar and onset rules.

**What standard practice requires.** A consistent power calibration, stated cuts, and a test separating heating from pair-breaking; the electron-phonon bottleneck follows a T⁵ law [C-004].

**Assessment.** Gap: exponents span 1.00-1.48; currents inferred for different devices cannot all satisfy Eq. 13; heating is not tested; the reviewer's one-constant heating model reproduces Fig. 3G to within 30 % in magnitude. Sound: Al and NbSe2 show no comparable power dependence, which localizes the effect to the MoTe2 devices.

**Claims affected.** A-05, C-03, C-04, C-09, C-10, C-11.

**What would close it.** δf against δ(1/Q) under power and temperature; pulsed readout at several duty cycles; Q(P) per device.

## Topic 5: energy scales

**What the paper does.** Places the crossover at Tc·Hc1/Hc2 without numbers.

**What standard practice requires.** The Doppler energy v_F p_s compared with πkT at the measured currents [C-001].

**Assessment.** Gap. Reviewer calculation, δλ²/λ² = v_F p_s/2Δ with Δ = 1.76 kTc, at 10 mK (the |I| regime needs δλ²/λ² ≳ 0.081). Rows are λ(0); columns are the measured δλ².

| λ(0) (nm) | 213 nm² | 950 nm² | 4411 nm² |
|---|---|---|---|
| 100 | 0.021 | 0.095 | 0.44 |
| 200 | 0.0053 | 0.024 | 0.11 |
| 350 | 0.0017 | 0.0078 | 0.036 |
| 500 | 0.00085 | 0.0038 | 0.018 |
| 700 | 0.00043 | 0.0019 | 0.0090 |
| 1000 | 0.00021 | 0.00095 | 0.0044 |

The ratio scales as δλ²/λ². Order-unity factors (angle averages, gap shape) are not included, and the estimate fails if the shift is not Doppler in origin. With Eq. 1 corrected, every entry halves.

**Claims affected.** C-03, C-07.

**What would close it.** λ(0) for these devices and the current density at each point.

## Topic 6: gap-structure inference

**What the paper does.** Maps T² and the I to I² change onto point nodes of an A2 triplet state (p.5).

**What standard practice requires.** The predicted exponents computed for the stated gap and current direction [C-002].

**Assessment.** Gap: 3D point nodes give an I², not |I|, response and T⁴ across the nodal axis; A2 does not force point nodes. The Methods derivation for line-node density of states is correct as far as it goes.

**Claims affected.** D-01, D-04, D-05.

**What would close it.** An explicit calculation for a stated order parameter and both current directions.

## Topic 7: samples, data and availability

**What the paper does.** Table I lists five devices; device labels are missing from Figs. 3G and 9 in places; a second b-axis temperature series is cited as SI but absent.

**What standard practice requires.** Sample identity on each figure, Tc per device, and data or code availability.

**Assessment.** Gap: no data or code statement, no Tc, excluded points not counted.

**Claims affected.** C-02, C-06, C-10.

**What would close it.** Deposit raw S21 sweeps and fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 7 |
| P-2 | Analysis repeatable from text | not enough detail to tell | Topic 3; Topic 4 |
| P-3 | Uncertainties stated with origin | not enough detail to tell | claim B-05 |
| P-4 | Uncertainties carried through | departs | claim B-05 |
| P-5 | Power and current calibration consistent | departs | claim C-11; Topic 4 |
| P-6 | Negative control | complies | claim C-01 |
| P-7 | Alternatives tested by measurement | departs | claim C-03 |
| P-8 | Processing steps described | not enough detail to tell | claim C-10 |
| P-9 | Robust to processing choices | departs | claim B-08 |
| P-10 | Evidence matches claim size | departs | claim E-01 |
| P-11 | Independent kind of measurement | departs | claim E-01 |
| P-12 | Conclusions no stronger than results | departs | claim E-01 |
| P-13 | Values within theory limits | departs | Topic 5; claim A-03 |
| P-14 | Same values everywhere | departs | claim B-05; claim C-04 |
| P-15 | Derived numbers recomputable | departs | claim A-03; Topic 1 |
| P-16 | Figures show what text says | departs | claim C-04; Topic 3 |
| P-17 | Numbers and exclusions stated | departs | claim C-10 |
| P-18 | Scatter against error bars | departs | Topic 3: Fig. 2B scatter (about 0.3 kHz) is smaller than the bars (0.75 kHz) |
| P-19 | Two-level-system shift bounded | departs | Topic 2 |
| P-20 | Self-heating excluded | departs | claim C-03; Topic 4 |
| P-21 | Free f(0) and gapped fits | departs | claims B-02, B-04 |
| P-22 | Node geometry gives the powers | departs | claim D-04 |
| P-23 | Doppler above thermal energy | not enough detail to tell | Topic 5 |

## Effect on verdicts

No verdict changed.
