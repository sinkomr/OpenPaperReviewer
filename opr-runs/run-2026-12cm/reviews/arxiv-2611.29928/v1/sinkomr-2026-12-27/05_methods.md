# Phase 5: Methods deep-dive

## Topic 1: Separating pyroelectric from piezoelectric current

**What the paper does.** A pad electrode and a padless reference strip on the same film; amplitudes subtracted (Eq. 1); a factor 1.45 on the reference in Fig. 4b and at 1 Hz, not in Fig. 4c.

**What standard practice requires.** Matched reference or a measured transfer factor at each frequency, and subtraction in amplitude and phase; pyroelectric current is in quadrature with temperature [C-013].

**Assessment.** Gap. The two-electrode layout and the heater-off trace are sound ideas and work at 5 Hz. The factor's derivation is not stated (it matches the heater-off point of Fig. 4b at 5 Hz; a fit to Fig. 4a gives 1.34), it is not applied in the sweep, and no phase is used.

**Claims affected.** B-01, C-01, C-02, C-03

**What would close it.** Heater-off and heater-on waveforms of both electrodes referenced to the drive at each frequency.

## Topic 2: Pyroelectric coefficient of the film

**What the paper does.** Direct periodic-heating measurement against DC bias (Fig. 3b), refs [9]–[11].

**What standard practice requires.** Temperature amplitude measured, current detected phase-sensitively [C-009, C-011].

**Assessment.** Sound method; gaps are the missing uncertainty, data ending at +25 V, and the unstated bias of the sense pad.

**Claims affected.** A-06, B-06

**What would close it.** State uncertainty and sense-pad bias.

## Topic 3: Temperature of the active film

**What the paper does.** Thermistors on the two plates; the film is assumed to swing sinusoidally through the whole difference (Eqs. 2, 3).

**What standard practice requires.** Measured or modelled film temperature when a current is compared with Π·A·dT/dt.

**Assessment.** Gap: not measured. The 5 Hz trace is far from sinusoidal (second harmonic 31% of fundamental, from a fit to Fig. 4a).

**Claims affected.** B-06, C-03, D-04

**What would close it.** A thin-film thermometer on the pad, or a heater-current calibration.

## Topic 4: Mechanical switching

**What the paper does.** 15 V DC plus 15 V sinusoidal drive; contact assumed.

**What standard practice requires.** Displacement or contact-time measurement across the frequency sweep, and the resonance frequency.

**Assessment.** Gap: stroke, gap, contact duration and resonance are not reported. A uniform-beam estimate with assumed properties (speculative) puts the first resonance near 160 Hz, so 110 Hz could be in the dynamically amplified region; unloaded and contact-free assumptions dominate this estimate.

**Claims affected.** C-01, D-02, D-04

**What would close it.** Laser vibrometry or a contact-resistance signal against frequency.

## Topic 5: Thermal simulation

**What the paper does.** COMSOL transient of one contact, five values of Rth,c (Fig. 4d).

**What standard practice requires.** Geometry, properties and boundary conditions stated; periodic contact compared with data.

**Assessment.** Partly sound: the trend and time scale agree with a lumped estimate. Inputs are not stated and there is no overlay on data.

**Claims affected.** D-01, D-02, D-03, D-04

**What would close it.** State inputs; simulate the periodic cycle and overlay the current.

## Topic 6: Uncertainty, replication and availability

**What the paper does.** Single values; no error bars, repeats, device count, instrument description or data statement.

**What standard practice requires.** Uncertainties on derived values and a description of the current measurement.

**Assessment.** Gap. It matters most where a small difference of large numbers is taken (110 Hz).

**Claims affected.** B-05, B-06, C-01

**What would close it.** Report repeats, instrument, amplitude definition and raw traces.

## Topic 7: Harvesting metrics

**What the paper does.** Current amplitudes only.

**What standard practice requires.** Power or energy into a stated load, and drive consumption (reviewer's judgement; [C-014] compares harvesters by efficiency and output power).

**Assessment.** Gap.

**Claims affected.** E-05

**What would close it.** Load sweep and drive-power measurement.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and method repeatable | departs | Topic 6 |
| P-2 | uncertainties carried through | departs | A-06, B-06; Topic 6 |
| P-3 | instrument calibration described | departs | Topic 6 |
| P-4 | pyro-absent comparison | complies | heater off, B-02 |
| P-5 | alternatives tested by measurement | departs | B-02, B-03 |
| P-6 | processing steps described | departs | B-01; Topic 1 |
| P-7 | robust to correction factor | departs | C-02 |
| P-8 | independent lines for headline | departs | D-04 |
| P-9 | conclusions matched to results | departs | E-04, E-05 |
| P-10 | values consistent and recomputable | departs | B-04, C-03, D-02 |
| P-11 | devices and repeats stated | departs | B-05; Topic 6 |
| P-12 | phase-based separation | departs | B-01; Topic 1 |
| P-13 | power into load | departs | E-05; Topic 7 |
| P-14 | film temperature bounded | departs | Topic 3 |
| P-15 | contact characterised per frequency | departs | Topic 4 |
| P-16 | simulation specified and compared | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
