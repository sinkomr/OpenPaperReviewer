# Methods deep-dive

## Topic 1: Wiring and heat load

**What the paper does.** DC and microwave share one line with 20 dB at 4 K, 20 dB at 100 mK and a custom Eccosorb filter at 15 mK (Fig. 7b, App. D).

**What standard practice requires.** Dissipation budgeted per cryostat stage [C-003].

**Assessment.** Gap: the paper compares dissipation in one 50 ohm resistance at the chip current and estimates thermal noise carefully, but gives no per-stage DC heat load and no stage thermometry (reviewer estimate in A-04, A-05: total load per qubit is not raised for bias up to Φ0/2). Sound: attenuation measured with a network analyser; thermal photon number and Johnson flux noise estimated with stated assumptions.

**Claims affected.** A-04, A-05, A-06

**What would close it.** A stage-by-stage table and temperatures against bias current.

## Topic 2: Coherence and flux-noise measurement

**What the paper does.** Repeated T1/T2 at both flux-insensitive points (119 and 57 repetitions), an 18-point sweep, Gaussian dephasing fits with exponential fits as a cross-check (App. F, G).

**What standard practice requires.** Comparison with a same-process reference measured the same way [C-001].

**Assessment.** Sound: repeated measurements, distributions shown, two fit models disclosed. Gap: one qubit; reference qubits are on another device; the sweep and the repeated data disagree at 4.30 GHz without comment.

**Claims affected.** C-04 to C-07, E-02, E-03

**What would close it.** A same-chip reference and dates for the two data sets.

## Topic 3: Filter characterization and decay limit

**What the paper does.** Test device with three filters at 4 K, full finite-element comparison, circuit simulation of the T1 limit (Sec. III, App. F).

**What standard practice requires.** Measured transmission plus a validated model.

**Assessment.** Sound: the filter is measured separately and agrees with simulation to 2.6 dB or better. Gap: the T1 limit is simulation only; the cable-loss correction is not described.

**Claims affected.** B-02, B-03, C-03, C-07

**What would close it.** Line-limited T1 test with a second filter strength.

## Topic 4: Gates and flux pulses

**What the paper does.** DRAG pi-pulse calibration, Clifford RB, predistortion filters and cryoscope (App. E).

**What standard practice requires.** Gate length, decoherence limit and RB settings stated [C-001]; same distortion metric as the benchmark [C-006].

**Assessment.** Mostly sound: decoherence limit computed, readout correction tested. Gap: sequence and shot numbers missing; distortion tested on one 100 ns pulse.

**Claims affected.** D-01 to D-04

**What would close it.** State RB settings; extend cryoscope.

## Topic 5: Crosstalk protocols

**What the paper does.** DC: bias sweeps with linear fits; pulsed: net-zero pulses with odd-part extraction; drive: Rabi-rate ratios (App. H).

**What standard practice requires.** A protocol whose signal is nonzero for the effect sought, and a like-for-like comparison [C-005, C-004, C-002].

**Assessment.** DC and drive measurements are sound and transparent, with both normalizations given. Gap: pulsed protocol timing is not stated, and no conventional-line control exists.

**Claims affected.** F-02 to F-05

**What would close it.** Sequence diagram, positive control, same-layout comparison.

## Topic 6: Calibration of current and M

**What the paper does.** Current referred from room-temperature voltage with bias-T resistance and 41 dB attenuation (App. E).

**What standard practice requires.** Uncertainty carried from calibration into derived quantities.

**Assessment.** Gap: no uncertainty on the attenuation or M.

**Claims affected.** A-03

**What would close it.** Propagate the attenuation uncertainty.

## Topic 7: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** A data and code availability statement with a repository.

**Assessment.** Gap: none of the data behind Figs. 4, 5, 8, 9 can be reanalysed from a public source.

**Claims affected.** all quantitative claims

**What would close it.** Deposit data and analysis code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 7 |
| P-2 | uncertainties and calibration | departs | A-03; Topic 6 |
| P-3 | same-device controls | departs | C-06, E-03, F-03 |
| P-4 | processing described and robust | not enough detail to tell | F-04; Topic 5 |
| P-5 | conclusions match results | departs | F-03 |
| P-6 | values consistent and recomputable | departs | C-01, C-05; Topic 2 |
| P-7 | replication and sample numbers | complies | C-04; B-06 (one qubit for most results) |
| P-8 | heat load per stage | departs | A-04; Topic 1 |
| P-9 | line decay bounded | not enough detail to tell | B-02, C-07 |
| P-10 | same-process coherence reference | departs | C-06 |
| P-11 | RB settings and mode | departs | D-01 (sequence numbers not stated) |
| P-12 | crosstalk protocol and comparisons | departs | F-02, F-04 |
| P-13 | distortion metric matched | departs | D-04 |

## Effect on verdicts

No verdict changed.
