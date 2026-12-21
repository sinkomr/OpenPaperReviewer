# Phase 5: Methods deep-dive

## Topic 1: I–V measurement and the definition of the diode quantity

**What the paper does.** Current swept in both directions; η (Eq. 1) built from the switching and retrapping currents of one upward sweep.

**What standard practice requires.** The efficiency compares the critical currents of opposite directions [C-001].

**Assessment.** Gap. Both sweeps were taken, which is good practice and is what shows the absence of polarity asymmetry. The definition used measures hysteresis.

**Claims affected.** B-02, B-03, C-04, C-06, D-07.

**What would close it.** |Ic+| and |Ic−| from zero-to-resistive transitions, many repeats, both orders, finer current step.

## Topic 2: Sweep protocol and uncertainty

**What the paper does.** Step of 1 mA stated; sweep "+20 mA to −20 mA". Several transitions in Figs. 1b, 4a span 2 mA; Fig. 1c spans ±25 mA; both directions appear. No dwell time, sweep rate, repeats or uncertainties.

**What standard practice requires.** Stated uncertainties and rates.

**Assessment.** Gap. With a 1 mA step, η (the paper's ratio) carries about ±0.06 (CCR) and ±0.1 (14 T); a polarity difference below about 0.5–1 mA is not resolved.

**Claims affected.** C-04, C-05.

**What would close it.** Sweep parameters, repeated switching distributions.

## Topic 3: Comparability of the two cryostat measurements

**What the paper does.** Compares Fig. 4a with 4b (Mo) and 4c with 4d (NbN).

**What standard practice requires.** Unchanged device state, temperature, range and protocol.

**Assessment.** Gap. Mo: normal slope 7.3 Ω against 2.7 Ω and switching 12 mA against 4 mA. NbN: 10 K against 12 K, ±20 mA against ±4 mA, two sweeps against one.

**Claims affected.** C-01, C-02, C-03, C-07, D-03, D-06.

**What would close it.** R(T) in both systems; identical sweeps; sample-stage thermometry.

## Topic 4: Thermal tests and simulation

**What the paper does.** Schematic of mounts, quoted cooling capacities, room-temperature Energy2D model without heat source.

**What standard practice requires.** Tests that vary dissipation or time (pulsed bias, sweep rate, bath temperature), and a model at the operating temperature with the measured power [C-002].

**Assessment.** Gap. No direct test of heating. The CCR capacity quoted is unsourced and probably too high (unverified) [C-007].

**Claims affected.** E-01, E-02, E-03, E-04, D-03.

**What would close it.** Retrapping current against bath temperature and sweep rate; 4 K thermal model.

## Topic 5: Structural characterization

**What the paper does.** GI-XRD, Raman, SEM and cross-section of the Mo film; nothing for NbN.

**What standard practice requires.** Stated X-ray wavelength, phase refinement, composition.

**Assessment.** Sound for showing that oxide is present and for thickness; gap in phase fractions, composition (including N), the XRD wavelength, and any NbN data. The single Raman hump is weak evidence for MoO3 specifically [C-005].

**Claims affected.** A-02, A-04, A-05, C-08.

**What would close it.** XPS or SIMS depth profile; refinement; NbN characterization.

## Topic 6: Availability and replication

**What the paper does.** No data or code statement; one film per material; no repeats or cooldowns.

**What standard practice requires.** Numbers of devices and repeats, data access.

**Assessment.** Gap; secondary to Topics 1 and 3.

**Claims affected.** none beyond those above.

**What would close it.** Deposit of raw I–V files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 6 |
| P-2 | Analysis reproducible | not enough detail to tell | Topic 2; C-04 |
| P-3 | Uncertainties | departs | Topic 2 |
| P-4 | Calibration and thermometry | not enough detail to tell | Topic 3 |
| P-5 | Control present | departs | C-07, C-08 |
| P-6 | Selection disclosed | not enough detail to tell | Topic 6 |
| P-7 | Alternatives tested | departs | D-03, A-02 |
| P-8 | Processing described | not enough detail to tell | A-05 |
| P-9 | Evidence proportional | departs | D-06, D-07 |
| P-10 | Values beyond limits | departs | E-01 |
| P-11 | Consistency and arithmetic | departs | C-02, C-03; C-05 recomputes |
| P-12 | Figures match text | departs | A-04, B-02 |
| P-13 | Samples and repeats | departs | Topic 6 |
| P-14 | Efficiency from opposite-polarity switching | departs | B-02, C-04 |
| P-15 | Both sweeps compared | departs | B-02, C-06 |
| P-16 | Direct heating test | departs | Topic 4 |
| P-17 | Same device state | departs | Topic 3 |
| P-18 | Model at operating temperature | departs | E-04 |

## Effect on verdicts

No verdict changed.
