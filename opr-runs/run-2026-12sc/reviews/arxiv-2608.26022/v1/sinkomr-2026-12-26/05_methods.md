# Phase 5: Methods deep-dive

## Topic 1: Extraction of critical currents

**What the paper does.** Eq. 1 with Ic as the "onset" of the transition in dV/dI (p.5). Lock-in AC plus DC bias (p.9); S3 panels state Iac = 10 uA.

**What standard practice requires.** A stated voltage or resistance criterion, an AC amplitude small against the currents compared, and eta shown to be stable against the criterion (review's judgement, unverified as a standard).

**Assessment.** Gap. No criterion, no amplitude outside S3. For Fig. 2c the value changes from about 84% at the noise floor to about 2% at half the normal resistance. The sharp-jump data of etched devices are much less sensitive to threshold.

**Claims affected.** C-02, C-03, D-03, B-02.

**What would close it.** DC V(I) with a voltage criterion, eta versus criterion, raw curves.

## Topic 2: Switching statistics

**What the paper does.** Six or nine pairs of one positive and one negative ramp per condition; 0.05 uA/s for Device 14.

**What standard practice requires.** Switching currents are random variables with a rate- and temperature-dependent distribution [C-010]; a polarity difference is a difference between distributions.

**Assessment.** Gap, and the central one. Zero-field means of Ic+ - Ic- are consistent with zero in every dataset read (S6: +0.3 +/- 1.5 uA; S7: -0.5 +/- 1.2; S8: +0.5 +/- 2.6; S9: +1.5 +/- 2.3; standard errors, n = 6; readings +/-0.2 uA). Pooled, unlike-polarity pairs differ by 4.5 uA rms and same-polarity ramps by 4.6 uA. Sound part: showing repeated sweeps at all exposes the scatter that single-sweep studies would miss.

**Claims affected.** C-04, C-05, D-05, D-06, F-01.

**What would close it.** Hundreds of alternating-polarity ramps per condition, histograms, and the spread of Ic+ - Ic- against same-polarity differences.

## Topic 3: Field protocol and magnetic environment

**What the paper does.** Zero-field sweeps, 1 T field cooling then removal (S8, S9), measurements in applied fields (Fig. 4, S10, S11). No remanence or trapped-flux procedure is stated.

**What standard practice requires.** Remanence removal or calibration for zero-field diode claims, as in [C-001] and [C-002]; a memory test for training [C-002]; vortex mechanisms considered [C-005].

**Assessment.** Gap. Sound part: the field-odd result of Fig. 4 is clear.

**Claims affected.** D-07 (stands), D-09, D-10.

**What would close it.** Remanence procedure, field-removal memory test, angle dependence.

## Topic 4: Controls

**What the paper does.** Encapsulated baseline; Ti-doped oxidized and etched devices.

**What standard practice requires.** The control differs from the test in the variable tested only.

**Assessment.** Gap. The baseline is tested less stringently (single sweeps, 1.8 K) than the activated devices. The Ti devices differ in Tc, critical current and switching sharpness [C-007]. Sound part: the same device measured before and after hBN removal (Fig. 2a-b) is a good within-device control for disorder.

**Claims affected.** B-04, E-03.

**What would close it.** Repeated-ramp protocol on pristine devices; matched-T/Tc doping series.

## Topic 5: Sample records and consistency

**What the paper does.** Devices 1-16 across main text and supplement.

**What standard practice requires.** One label per device and one description per dataset.

**Assessment.** Gap. Fig. 2 is Device 11 in the figure and Device 12 in S3; -30.86% to 17.07% is Device 12 in the text and Device 13 in S4; S4's Device 13 (about 2.4 ohm) does not match the etched Device 13 (about 75 ohm); S13, S14 panel labels (19, 20) differ from captions (15, 16); final-oxidation text contradicts S3j-l.

**Claims affected.** C-02, C-06, D-03, E-02.

**What would close it.** A device table with geometry, thickness, treatment and figure for each.

## Topic 6: Data availability

**What the paper does.** Available on request; no code (p.9).

**What standard practice requires.** Deposited raw sweeps.

**Assessment.** Gap. The conclusions turn on threshold and statistics that only raw sweeps allow a reader to redo.

**Claims affected.** C-03, C-04.

**What would close it.** Deposit all raw V(I) and dV/dI sweeps with timestamps.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 6 |
| P-2 | uncertainty on eta, Ic | departs | C-03, Topic 1 |
| P-3 | control with effect absent | not enough detail to tell | B-04, E-03, Topic 4 |
| P-4 | alternatives tested by measurement | departs | D-06, C-07 |
| P-5 | onset criterion robust | departs | C-03, Topic 1 |
| P-6 | evidence matches claim size | departs | D-06, E-03, F-01 |
| P-7 | consistent samples and values | departs | Topic 5 |
| P-8 | sample size and scatter | departs | C-04, D-02, Topic 2 |
| P-9 | switching distributions per polarity | departs | C-04, D-05, Topic 2 |
| P-10 | AC excitation small | departs | C-03 |
| P-11 | heating and sweep order excluded | departs | C-05 |
| P-12 | residual and trapped flux | departs | D-06, Topic 3 |
| P-13 | vortex mechanisms tested | departs | D-09, D-10 |
| P-14 | memory after field removal | departs | D-09 |
| P-15 | control changes one variable | departs | E-03, Topic 4 |

## Effect on verdicts

No verdict changed.
