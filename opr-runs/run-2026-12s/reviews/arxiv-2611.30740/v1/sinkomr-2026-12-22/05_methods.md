# Phase 5: Methods

## Topic 1: Switching-statistics measurement

**What the paper does.** Reset-write-read cycles with 500 ns writes and 1.5 µs period on a parameter analyzer (p. 13); Psw from counts (Figs. 2f, 3, 4a).

**What standard practice requires.** State reset conditions and verify reset success; test independence of cycles (a concurrent study compares measured noise with the binomial limit [C-006]).

**Assessment.** The protocol is the right one and Figs. 2f and 3b show raw records, which is sound. Gap: reset amplitude and reliability, read disturb, and correlation between cycles are not reported in the main text.

**Claims affected.** B-07, B-09.

**What would close it.** Reset-failure rate, autocorrelation or spectrum of the bit stream (Supplementary Figure 4 may hold the latter).

## Topic 2: Calibration map and readout

**What the paper does.** Fig. 2g is used as a lookup table; readout at 260 mV.

**What standard practice requires.** Readout tested on data not used for calibration; grid and counts stated.

**Assessment.** Gap: the grid, cycles per point and independence of test data are not stated; no readout away from 260 mV.

**Claims affected.** B-01, B-02, B-06, C-03.

**What would close it.** Blind readout across the range with a voltage-selection rule.

## Topic 3: Temperature, voltage and junction spread

**What the paper does.** Room temperature; apparently one junction.

**What standard practice requires.** Temperature dependence of a thermally activated sensor [C-007]; spread across junctions [C-008].

**Assessment.** Gap, and the most consequential one for use. From Fig. 2g, 1 mV of write voltage corresponds to about 1.2 mT. An estimate (τ0 = 1 ns, fixed barrier) gives about 0.26 mT/K. A 1 mV or 1 K error is therefore comparable to or larger than the quoted 0.35 mT resolution.

**Claims affected.** B-04, E-03, D-06.

**What would close it.** Psw(B) against temperature and over many junctions; a reference-junction or calibration scheme.

## Topic 4: Field application and calibration

**What the paper does.** Superconducting magnet probe station, perpendicular field.

**What standard practice requires.** State how the field at the junction was calibrated, including remanent field of the magnet (unverified judgement).

**Assessment.** Gap: no calibration or uncertainty of B; extracted fields are quoted relative to the set value.

**Claims affected.** C-04, B-06.

**What would close it.** Calibration with a reference probe.

## Topic 5: Decoding and dynamic inputs

**What the paper does.** NEF decoding in MATLAB; sinusoidal inputs and up to 50 junctions.

**What standard practice requires.** Say what is measured and what is synthesized; define the error metric.

**Assessment.** Gap: origin of dynamic data not stated; metric undefined; decoder parameters in unsupplied SI. The distribution plots in Figs. 4e and 4g show repeated trials, which is good practice.

**Claims affected.** C-05, C-06, C-07.

**What would close it.** A methods paragraph on generation of Fig. 4d-4g.

## Topic 6: System simulation

**What the paper does.** UNIPEN trajectories, Eq. 4 fields, measured response, SNN with a matched software baseline.

**What standard practice requires.** Seeds, validation split, device non-idealities.

**Assessment.** Sound: a same-architecture baseline and a stated train/test split. Gap: one split, no spread, identical ideal devices, h and training settings unstated, monopole-form field for a drawn sphere [C-012].

**Claims affected.** D-01, D-03, D-05, D-06.

**What would close it.** Code release; runs with spread and seeds.

## Topic 7: Availability

**What the paper does.** Data on request; no code statement; supplement not posted.

**Assessment.** Gap: the supplement carries the evidence for several statements and is not available with the preprint.

**Claims affected.** A-03, A-06, B-05, B-09, C-09.

**What would close it.** Post the supplement, data and code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs (on request only) | Topic 7 |
| P-2 | Code and analysis detail | departs | Topics 5, 6 |
| P-3 | Uncertainties stated | departs | B-02; D-01 |
| P-4 | Uncertainty propagated | departs | B-09 |
| P-5 | Calibrations described | departs | Topic 4 |
| P-6 | Effect absent where expected | not applicable; sign reversal serves | A-05 |
| P-7 | Held-out readout data | not enough detail to tell | Topic 2; C-03 |
| P-8 | Alternatives tested | not enough detail to tell | Topic 3; E-03 |
| P-9 | Processing steps described | departs | Topic 5; B-10 |
| P-10 | Raw data shown | complies | Figs. 2f, 3b |
| P-11 | Robust to processing | not enough detail to tell | Topic 5 |
| P-12 | Evidence proportional | departs in places | B-07; C-07 |
| P-13 | Independent lines of evidence | departs | C-01; Topic 3 |
| P-14 | Conclusions match results | departs | D-06; C-08 |
| P-15 | Values within limits | complies (near binomial) | B-09 |
| P-16 | Same values everywhere | departs (abstract wording, 250/260 mV) | 00_extraction; D-01 |
| P-17 | Numbers recomputable | departs | C-04, C-05, C-06, D-03 |
| P-18 | Figures show what text says | departs | C-04, D-05 |
| P-19 | Number of devices stated | departs | Topic 3 |
| P-20 | Temperature controlled | departs | Topic 3 |
| P-21 | Noise against binomial limit | not enough detail to tell | Topic 1; B-09 |
| P-22 | Junction spread measured | departs | Topic 3; D-06 |
| P-23 | Like-for-like comparison | not enough detail to tell | B-04, B-05 |
| P-24 | Range at fixed setting | departs | B-01 |
| P-25 | Seeds and splits | departs | Topic 6 |
| P-26 | Field model fits source | departs | D-05 |

## Effect on verdicts

No verdict changed.
