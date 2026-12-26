# Phase 5: Methods deep-dive

## Topic 1: Switching-current measurement

**What the paper does.** Four-terminal, 20 mK, voltage source through 200 kΩ, 0.2 s per step, 50 µV threshold, separate sweeps for each polarity; 50 sweeps per polarity (Fig. 3a), 8 elsewhere (p. 8).

**What standard practice requires.** Threshold and ramp stated (done); polarity order randomized or interleaved; reference state tracked through the field history.

**Assessment.** Sound for showing a zero-field asymmetry: distributions are separated by about ten widths. Gap: the switching current after ±1 T is about 35 % below the zero-field-cooled value and this is not reported.

**Claims affected.** B-01, B-02, B-04.

**What would close it.** I_sw of both polarities against history, including a repeated zero-field-cooled reference.

## Topic 2: Field preparation and alignment

**What the paper does.** Reset at a high field, apply a preparation field in plane, return to zero, measure (Fig. 3c). Reset value, ramp rate, temperature during the excursion and alignment are not given.

**What standard practice requires.** Out-of-plane component nulled or bounded [C-001]; a test for trapped flux by warming above Tc [C-002].

**Assessment.** Gap. With Φ0/w² = 83 µT for a 5 µm strip, a 0.1° tilt gives 83 µT at only 48 mT of in-plane field. Neither test is reported.

**Claims affected.** B-05, B-08, D-01, D-03, E-04.

**What would close it.** Vector-magnet B_z nulling; warm to a few kelvin at zero field after preparation; chip rotated 90°.

## Topic 3: Nonlinear transport as a Néel readout

**What the paper does.** R_even at ±4 mA and 5 K on a different wafer (3 nm oxidized Al cap), 20 × 10 µm; orientation not stated.

**What standard practice requires.** A stated current–crystal geometry with an allowed signal, and reference states of known Néel orientation [C-004]; fields compared with the spin-flop field [C-003].

**Assessment.** Gap. The sign is not calibrated against domain imaging or current-written states, and the switching field (above 1 T) does not match the diode's (0.1 T).

**Claims affected.** C-05, C-06, C-07.

**What would close it.** R_even on the diode device above Tc, same protocol and fields.

## Topic 4: Magnetometry and imaging

**What the paper does.** MPMS3 moment bound on a 3 × 5 mm piece; XMLD-PEEM at two polarizations.

**What standard practice requires.** A bound compared with the field that matters for the device; quantitative dichroism with field history if remanence is the point.

**Assessment.** The bound is correctly computed (2.7e-3 µB/Mn) and excludes a full uncompensated plane. It corresponds to µ0 M ≈ 0.8 mT and does not address local stray fields. The images have no field history.

**Claims affected.** A-02, C-03, D-02.

**What would close it.** Scanning SQUID or NV magnetometry of a prepared bar; XMLD/XMCD after ±H.

## Topic 5: Replication, uncertainty and data

**What the paper does.** One bar of each orientation; error bars drawn on η and R_even without definition; no data or code availability statement.

**What standard practice requires.** Defined uncertainties, repeats of the history-dependent sweeps, available data.

**Assessment.** Gap. History dependence with point-to-point jumps of 10 % needs a repeat to show which features reproduce.

**Claims affected.** B-05, B-06, B-07.

**What would close it.** Repeated sweeps, device count, a data deposit.

## Topic 6: Instability calculation

**What the paper does.** Linearized pairing kernel for a 41-layer Al stack at T = 1 K (Ext. Data Fig. 3).

**What standard practice requires.** Transition temperatures comparable with measurement.

**Assessment.** Gap: the model puts the 2.0 nm film above 1 K against 0.35 K measured. It does not address the diode effect.

**Claims affected.** A-08.

**What would close it.** Calculated Tc against thickness.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 5 |
| P-2 | Uncertainties defined | departs | Topic 5 |
| P-3 | Field alignment calibrated | not enough detail to tell | Topic 2; B-08 |
| P-4 | Null control | departs | D-03 |
| P-5 | Alternatives tested by measurement | departs | D-01, D-02 |
| P-6 | Processing described | complies | Topic 1 |
| P-7 | Evidence for tier-3 claims | departs | C-05, D-03, E-03 |
| P-8 | Conclusions match results | departs | C-06, C-07 |
| P-9 | Consistency across figures | departs | B-04, B-07, C-06 |
| P-10 | Devices and repeats | departs | Topic 5 |
| P-11 | Out-of-plane component bounded | departs | Topic 2 |
| P-12 | Trapped-flux thermal test | departs | D-01 |
| P-13 | Field large enough to move Néel vector | departs | C-06 |
| P-14 | Geometry allows the signal | departs | C-05, D-03 |
| P-15 | Stray-field bound at relevant scale | departs | D-02 |

## Effect on verdicts

No verdict changed.
