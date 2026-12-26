# Phase 5: methods

## Topic 1: cryogenic power budget
**What the paper does.** Estimates per-chip dissipation and pump heat (Sec. I); schematic in Fig. 5.
**What standard practice requires.** Heat at every stage, as in [C-003].
**Assessment.** Gap. Pump attenuator heat is understated about 100-fold and bias resistors at 4.45 K are not counted.
**Claims affected.** A-01, A-02, A-04, E-01.
**What would close it.** A per-stage table and a measured heat load.

## Topic 2: SNTJ fit model
**What the paper does.** Two-stage fit (App. B) with HAC errors.
**What standard practice requires.** Signal and idler input terms and one stated reference plane [C-002], [C-004].
**Assessment.** Gap (B-02): Fig. 4(a,b) is reproduced by the printed model, which has no noise term; [C-001], cited for the method, includes idler and plane terms. Sound: in-situ impedance measurement, high-bias fitting of the SNTJ, bootstrap check of the errors.
**Claims affected.** B-02, C-01, C-07, D-02.
**What would close it.** Print the fitted model; release one raw sweep.

## Topic 3: loss calibration and reference plane
**What the paper does.** Cryogenic switch measurement of coupler and bias tee (Fig. 6); mismatch from room temperature.
**What standard practice requires.** One transmission value with its components [C-004].
**Assessment.** Gap: eta of 0.8, 0.7 and 0.85; the reference-cable discrepancy reaches 0.2 dB against a stated 0.1 dB.
**Claims affected.** B-01, B-03.
**What would close it.** A loss table and an uncertainty that covers it.

## Topic 4: QARC against semi-QARC
**What the paper does.** Separate cooldowns, different tunings.
**What standard practice requires.** A like-for-like comparison (judgement).
**Assessment.** Gap for attributing differences to the HEMT; sound that both configurations were measured with one source and the gain of each shown.
**Claims affected.** C-02, C-08, C-09.
**What would close it.** Both at one tuning.

## Topic 5: MR noise source
**What the paper does.** Fits Eqs. (18)-(19) and compares with the SNTJ.
**What standard practice requires.** Stated source temperature and a fit range in the assumed regime [C-004].
**Assessment.** Gap (D-01); tunings differ (D-03). Sound: the source swap keeps the rest of the setup.
**Claims affected.** D-01, D-02, D-03.
**What would close it.** T0, higher bias, one tuning.

## Topic 6: availability
**What the paper does.** No data or code statement.
**Assessment.** Gap: the fits cannot be rerun.
**Claims affected.** B-02.
**What would close it.** Deposit raw sweeps and fit code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 6 |
| P-2 | analysis reproducible | departs | B-02 |
| P-3 | uncertainties with components | departs | B-03, C-07 |
| P-4 | calibration carried through | departs | B-01 |
| P-5 | calibration described | not enough detail to tell | B-02, D-01 |
| P-6 | like-for-like comparison | departs | Topic 4 |
| P-7 | alternatives tested | departs | C-11 |
| P-8 | processing and raw data | not enough detail to tell | Topic 2 |
| P-9 | conclusions match results | departs | C-02, C-05 |
| P-10 | second independent measurement | departs | D-03 |
| P-11 | consistent values | departs | B-01, C-05, C-07 |
| P-12 | derived numbers recompute | departs | A-02, A-05 |
| P-13 | figures match text | departs | C-05, D-02 |
| P-14 | scatter against errors | not enough detail to tell | C-07 |
| P-15 | number of measurements stated | departs | 00_extraction |
| P-16 | idler input in fit | not enough detail to tell | B-02 |
| P-17 | one reference plane | departs | B-01, B-02 |
| P-18 | source regime and temperature | departs | D-01 |
| P-19 | heat at every stage | departs | A-01, A-02 |
| P-20 | OP1 at operating tuning | departs | A-04 |

## Effect on verdicts

No verdict changed.
