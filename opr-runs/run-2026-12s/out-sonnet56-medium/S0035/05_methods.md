# Phase 5: Methods deep-dive

## Topic 1: Current-sourced I-V measurement

**What the paper does.** Current sweeps "from 1nA to 100 µA in steps of ~99 nA" with a high-impedance SMU, ambient (p.12).

**What standard practice requires.** Step size fine enough for the features shown, stated dwell time and settling, and capacitance considered at nA currents (review's judgement).

**Assessment.** Gap. A 99 nA step gives about 1000 points over the range and cannot produce the points spaced about 0.1 nA in Fig. 2h or 0.2 nA in Fig. 3c, or turn-over at 0.1-25 nA (Figs. 2, 3). Other sweep settings must have been used and are not stated. At nA currents, charging 100 pF of cabling to 50 V at 2.5 nA takes 2 s, so dwell time matters. Current sourcing is a sound way to trace an S-shaped curve; one sweep direction does not by itself show bistability, and the dual sweep with hysteresis (Fig. 2i) is given at CG = 8 V only.

**Claims affected.** B-01 to B-05, D-04 to D-08, E-03.

**What would close it.** Full sweep settings per figure, both sweep directions, raw files.

## Topic 2: Consistency of values between figures

**What the paper does.** Reports turn-over at CG = 0 in several places.

**What standard practice requires.** One value per quantity, or stated differences in devices and conditions.

**Assessment.** Gap. CG = 0 (or open-gate, dark) turn-over: 183 V (Fig. 1d), about 72 V (4b), 68 V median (2d), 53 V (2a), 29 V (1g, 21 C), 17-19 V (2c). Turn-over current: about 15 uA (1d), 25 nA (2a, 3a), 5.5 nA (1g), 2.5 nA (2h), 0.1 nA (2c). At CG = 2 V and 21 C: 27 V median (2e) against 57 V (3e). Figs. 3c and 3a,b differ by ten in current. Fig. 2i (50 V at CG = 8 V) against Fig. 2e (at most about 23 V). Which device appears where is not stated.

**Claims affected.** B-01, B-02, B-04, C-01, D-01, E-03.

**What would close it.** A device table with geometry and the figures each device appears in.

## Topic 3: Controls and alternative explanations

**What the paper does.** Varies gate voltage, temperature, light and ramp rate.

**What standard practice requires.** A comparison in which the effect should be absent (C-CONTROLS).

**Assessment.** Gap. No single-junction, three-layer, uniform-channel or contact-only control; no gate current; no estimate of self-heating; no junction transfer data (not supplied).

**Claims affected.** C-01, C-02, D-03, D-08, F-02.

**What would close it.** Controls on the same flake with identical contacts and sweeps.

## Topic 4: Multiplication analysis

**What the paper does.** Fits ln(1-1/M) against ln V (Fig. 1f).

**What standard practice requires.** Definition of M and of the unmultiplied current, fit range, device [C-003].

**Assessment.** Gap. Voltage range 17-24 V does not belong to the 183 V curve; M is undefined; only the pre-saturation points are fitted; no uncertainty on n.

**Claims affected.** C-03, C-04, F-03.

**What would close it.** Raw data, M definition, fit-range sensitivity.

## Topic 5: Optical measurements

**What the paper does.** 532 nm on J2 at 0.74, 6.04 and 70 uW; photocurrent mapping.

**What standard practice requires.** Calibrated spot size and power density; separation of heating from photocarriers.

**Assessment.** Partly sound: the turn-over statistics with power are clear. Gap: spot size is stated as 0.1 um and about 1 um; no heating test or position control.

**Claims affected.** F-01, F-02, C-08.

**What would close it.** Measured spot profile, position and pulse dependence.

## Topic 6: Statistics and availability

**What the paper does.** Box plots with individual points (Figs. 2d, 2e, 2g, 3e, 4c).

**Assessment.** Showing all points is sound practice. Gap: device counts, selection and whether points are devices or sweeps are not stated; no data or code statement; the supplement was not supplied.

**Claims affected.** All device statistics.

**What would close it.** Counts, selection rule, data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Uncertainty and calibration | departs | Topics 4, 5 |
| P-3 | Controls | departs | Topic 3 |
| P-4 | Alternatives tested | departs | C-01, C-02 |
| P-5 | Fit and processing described | departs | Topic 4 |
| P-6 | Evidence for tier-3 claims | departs | C-01, G-02, G-03 |
| P-7 | Consistency | departs | Topic 2 |
| P-8 | Recomputed numbers | departs | B-06, C-03, Topic 1 |
| P-9 | Device numbers and selection | departs | Topic 6 |
| P-10 | Two stable states shown | departs | D-04, D-05 |
| P-11 | Miller fit traceable | departs | C-03 |
| P-12 | Heating against photogeneration | departs | F-02 |
| P-13 | Self-heating, capacitance excluded | departs | C-01, Topic 1 |

## Effect on verdicts

No verdict changed.
