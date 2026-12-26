# Phase 5: Methods deep-dive

## Topic 1: Fabrication and film characterization

**What the paper does.** Pp. 1–2 and Fig. 1: grooved pipettes, Cr/Au contacts, Cr/Pt shunt, O2 ashing with stated plasma parameters, In of stated purity evaporated at 0.5–1 Å/s onto a pipette cooled by a LHe flow cryostat with LN2 shield, Al cap, baffles and He exchange gas; source ramp and hold times; ~8 h warm-up. SEM (with beam conditions), one TEM cross-section, AFM roughness compared with calibration films at 5–120 K.

**What standard practice requires.** Growth conditions including how the substrate temperature was measured (P-41), film thickness on the reported films (P-42), yield and best-vs-typical (P-31), and preparation details sufficient to reproduce (P-34). Ref 6 [C-002] gives the earlier version of the process.

**Assessment.** Sound in its level of procedural detail, which is greater than usual for this kind of letter and would let another group attempt the process. Gaps: In film thickness is not given; the yield and the effect of the changes called improvements (ashing, Pt shunt, baffles) are not shown (A-01, A-02, A-03); the apex temperature before deposition rests on a Pb transition that bounds it only below 7.2 K (A-04); the 114 K deposition temperature has no uncertainty and is measured 1 mm from the apex (A-07). The finding that the tip is near 114 K, far above the cryostat, is a useful, candid result.

**Claims affected.** A-01, A-02, A-03, A-04, A-07.

**What would close it.** Film thickness; yield statistics for the procedure and for its variants; an uncertainty for the roughness thermometry and a calibration on curved quartz.

## Topic 2: Calibration of flux and field noise

**What the paper does.** Effective area from the interference period (Fig. 2(b), B-01); transfer function ∂It/∂B by numerical differentiation of dc It(B, Iin) maps (Fig. 2(c)); noise = SSAA output noise from an audio spectrum analyzer (or a lock-in at one frequency) divided by the transfer function (p. 3; Fig. 2(f) at f ≈ 1.5 kHz).

**What standard practice requires.** Calibration at the working point and frequency where noise is quoted (P-43, P-26), stated uncertainty (P-21, P-22), and the amplifier noise floor (P-24).

**Assessment.** Sound in principle: the effective area is taken from the period, so flux and field values are mutually consistent (recomputed conversions agree, B-01, B-05). The paper itself shows (Fig. 4(f)) that at negative-slope working points the transfer function falls above ~1 kHz; for Fig. 2 the working points are not stated, so it cannot be confirmed that the dc transfer function applies at 1.5 kHz for every point in Fig. 2(f). If any Fig. 2(f) point was taken at a negative-slope working point, the dc calibration would overstate the transfer function and understate the noise. The 1.5 kHz extraction frequency is below the 2 kHz knee stated in the abstract (Q-2), a small inconsistency. No uncertainties; no amplifier floor for Fig. 2 (the current-state trace in Fig. 3(a) serves at low frequency).

**Claims affected.** B-03, B-04, B-05 (verdicts unchanged; confidence Medium).

**What would close it.** State the working-point regime for each Fig. 2(f) point, show the transfer function measured at 1.5 kHz for a few of them, and give an uncertainty.

## Topic 3: Low-frequency noise and its comparison with the literature

**What the paper does.** Fig. 3: output-noise spectra for one 340 nm sensor at three fields and in the current state; input-referred spectra; 1 Hz values for two sensors compared with four literature values (refs 29–32).

**What standard practice requires.** A current-state or zero-responsivity control (P-7), separation of flux and Ic noise (P-44), matched temperature and quantity in cross-laboratory comparisons (P-36, P-45), the number of sensors and the choice of working point (P-17, P-19, P-31).

**Assessment.** The current-state control is sound and shows the noise comes from the sensor. Gaps: no temperature for Fig. 3; working-point choice drives the headline (0.5–0.6 quoted vs 0.6–1.0 across working points, C-02); flux vs Ic noise not separated (C-01); the literature set mixes a flux qubit (extrapolated, [C-006]) with dc SQUIDs at millikelvin [C-003] and 4.2 K [C-005]; the earlier nSOT value of ~0.5 µΦ0 Hz−1/2 at 1 Hz [C-001] is omitted. Anton 2013 [C-004, abstract] shows strong temperature dependence of the low-frequency noise, so the unmatched temperatures matter.

**Claims affected.** C-01, C-02, C-03, C-04, C-05, C-06.

**What would close it.** Fig. 3 temperature; 1 Hz values for all working points with uncertainties and for more sensors; a comparison table with each reference's device type, temperature and how its value was obtained; inclusion of ref 4.

## Topic 4: Time-domain test of self-heating and the temperature estimate

**What the paper does.** Fig. 4(c–e): bias steps from the current state; It sampled at 7.5 µs and in steady state; transient curves at bath temperatures 1.59–1.85 K; intersection gives tip heating.

**What standard practice requires.** A control where the effect should be absent (P-7), the device's own temperature rather than the bath's (P-29), thermometer and settling time (P-28, P-30), and more than one line of evidence (P-11); for weak-link SQUIDs the established hot-spot description [C-007] gives the expected behaviour (P-46).

**Assessment.** The design is sound and the most informative measurement in the paper: the current-state step is a direct control for readout artefacts, and using the fast response at several bath temperatures as an internal thermometer is a good idea. Gaps: one sensor at one flux, in exchange gas; the 7.5 µs sample is already partly heated; the heating estimate sits at the edge of the calibrated range (D-05); no thermal model; bath thermometry and settling after each temperature change not described.

**Claims affected.** D-04, D-05, D-11.

**What would close it.** Repeat on several sensors and fluxes; extend the bath-temperature range; give a thermal model that predicts the time constant and temperature rise.

## Topic 5: Bandwidth measurement

**What the paper does.** Fig. 4(f–h): ac field from a wire 150 nm below the tip, in vacuum; |∂It/∂Φ| vs frequency at three negative-slope working points; current and referred flux noise.

**What standard practice requires.** Calibration of the drive and pickup checks (P-26, P-27), and a comparison that tests the claimed cause (P-9).

**Assessment.** Sound as a measurement of the sensor's response: measuring the noise alongside the signal shows the roll-off is in the sensor (D-07, D-09), and the advice to calibrate at the measurement frequency is well founded. Gap: only negative-slope working points and only vacuum were measured, so the attribution to self-heating (D-08) and the statement that bandwidth is "dramatically reduced" (relative to what) are not tested. The gain-bandwidth trade-off read from Fig. 4(f) is consistent with electrothermal feedback. The flux at which panels f–h were taken is not stated, and its Ic ≈ 81 µA differs from the 115 µA at 0.25 Φ0 in panel (a) (Q-12).

**Claims affected.** D-07, D-08, D-10.

**What would close it.** The same measurement at positive-slope working points and in exchange gas.

## Topic 6: Sample size, best values and uncertainty

**What the paper does.** 47 sensors in Fig. 2(f); five spectra in Fig. 2(d,e); two sensors in Fig. 3(c); one sensor for all of Fig. 4. No quantity has an uncertainty.

**What standard practice requires.** P-17, P-21, P-31, P-32.

**Assessment.** The 47-sensor population in Fig. 2(f) is a real strength: it shows typical as well as best performance, and the best value is labelled as such. The 1 Hz and self-heating results rest on two and one sensors respectively, and whether the 47 sensors span many fabrication runs is not stated. The absence of any uncertainty is a general gap.

**Claims affected.** C-02, C-03, D-04, D-05.

**What would close it.** Uncertainties for key values; counts of fabrication runs; 1 Hz and transient data for more sensors.

## Topic 7: Data and code availability

**What the paper does.** No data or code availability statement.

**What standard practice requires.** P-1, P-2.

**Assessment.** Gap. The analysis steps are simple and described in outline, but the 1 Hz extraction and the Fig. 4(d,e) transient extraction are not described in enough detail to repeat.

**Claims affected.** none directly.

**What would close it.** A data-availability statement and deposit of the spectra and time traces.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis repeatable | not enough detail to tell | Topic 7; C-02 |
| P-3 | Same value everywhere | departs | C-02 (500–600 vs 600–1000); Q-2; Q-12 |
| P-4 | Derived numbers recomputable | complies | B-01, B-05, B-06 |
| P-5 | Figures show what text says | complies | D-01, D-07; Fig. 2(f), 3(c) read |
| P-6 | Separate panels, separate data | complies | Figs. 2(d,e), 3(a,b), 4 inspected; no duplication found |
| P-7 | Control where effect absent | complies | C-01 (current state); D-03 (current-state step) |
| P-8 | Protection against expectation | not enough detail to tell | C-02 working-point choice |
| P-9 | Alternatives tested | departs | C-01, D-04, D-08, D-11 |
| P-10 | Tier-3 evidence | not applicable | no tier-3 claims |
| P-11 | Independent lines of evidence | departs | D-04, D-08 |
| P-12 | Conclusions match results | departs | A-01, C-03, D-04, D-11 |
| P-13 | Values beyond limits | complies | B-05, C-02 (consistent with refs 4, 6) |
| P-14 | Processing steps described | complies | Topic 2 (outline given) |
| P-15 | Unprocessed data shown | complies | Fig. 3(a) and 4(g) raw current noise shown beside referred noise |
| P-16 | Robust to processing | not enough detail to tell | C-02 (1 Hz extraction); D-05 (7.5 µs choice) |
| P-17 | Sample size stated | complies | 47, 2, 1 sensors stated; Topic 6 |
| P-18 | Effect sizes with uncertainties | departs | C-03, D-05 |
| P-19 | Representative choices disclosed | complies | B-05 ("best"); departs in abstract C-02 |
| P-20 | Scatter fits measurement | not enough detail to tell | B-04 (mixed temperatures) |
| P-21 | Uncertainties stated | departs | Topic 6 |
| P-22 | Uncertainties propagated | departs | Topic 2; A-07 |
| P-23 | Calibration described | not enough detail to tell | Topic 2; Bac drive uncalibrated (D-07) |
| P-24 | Noise floor stated | complies | Fig. 3(a) current state; not for Fig. 2 (Topic 2) |
| P-25 | Bandwidths/filters stated | complies | 50 kHz instrument bandwidth (D-03); analyzer settings not given |
| P-26 | Gain at frequency used | departs | Topic 2 (Fig. 2(f) at 1.5 kHz with dc calibration); complies for Fig. 4(f) |
| P-27 | Pickup at reference frequency | not enough detail to tell | D-08 |
| P-28 | Thermometer and sensor temperature | departs | A-04, A-07, D-05 |
| P-29 | Device temperature measured | complies | D-04/D-05 (tip temperature inferred in situ) |
| P-30 | Settling time | not enough detail to tell | Topic 4 |
| P-31 | Yield; best vs typical | departs | A-01, A-02; complies for B-05 |
| P-32 | Independent preparations | not enough detail to tell | B-04 |
| P-33 | Spread related to properties | not enough detail to tell | B-04 |
| P-34 | Preparation detail | complies | Topic 1 (thickness missing) |
| P-35 | Ageing/history | not enough detail to tell | not discussed |
| P-36 | Cross-lab comparison conditions | departs | B-07, C-03, C-04 |
| P-37 | TEM preparation | not enough detail to tell | A-05 |
| P-38 | How much examined | departs | A-05 (one TEM image) |
| P-39 | SEM conditions | complies | Fig. 1(c) caption |
| P-40 | AFM conditions | not enough detail to tell | A-06 |
| P-41 | Growth conditions and substrate temperature | complies | Topic 1 (temperature measured indirectly) |
| P-42 | Film thickness | departs | Topic 1 |
| P-43 | Transfer-function calibration | complies | B-01, B-03; partly Topic 2 |
| P-44 | Flux vs Ic noise | departs | C-01 |
| P-45 | Matched temperature in 1/f comparisons | departs | C-03 |
| P-46 | Hot-spot self-heating literature | departs | D-02, D-04, D-06 (not cited; consistent with it) |

## Effect on verdicts

No verdict changed.
