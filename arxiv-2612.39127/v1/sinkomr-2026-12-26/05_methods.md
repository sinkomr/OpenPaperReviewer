# Phase 5: Methods deep-dive

## Topic 1: Spectrum-analyzer powers and linewidth

**What the paper does.** Wide sweep (Fig. 1c) and a single zoom at RBW 2 kHz (Fig. 1d); ratios from peak labels.

**What standard practice requires.** Peaks compared at identical settings; RBW well below a quoted linewidth, as in the earlier work [C-001].

**Assessment.** Gap. The panels disagree by about 10 dB on the mode power; the line is not resolved, so 2 kHz is a bound. Showing the RBW filter shape over the data is a sound and useful step.

**Claims affected.** B-03, B-04, B-05.

**What would close it.** Both peaks from one setting; a zoom at RBW 20-200 Hz.

## Topic 2: Power calibration and efficiency definition

**What the paper does.** Quotes source power and raw analyzer and oscilloscope levels; no reference planes, losses or antenna responses.

**What standard practice requires.** A stated numerator and denominator at stated planes [C-001].

**Assessment.** Gap. The headline percentage is output-to-output; relative to the input pump it is about 0.1% (calculation, raw levels).

**Claims affected.** D-07, D-08, D-09, F-02, F-05.

**What would close it.** Two-port calibration to the probe tips, input, reflected and transmitted powers, and separate antenna transfer functions.

## Topic 3: IQ demodulation chain

**What the paper does.** IQ mixer, second signal generator, oscilloscope with a bandwidth limit.

**What standard practice requires.** Imbalance calibration or bound [C-002]; stated sampling and filtering; a common frequency reference.

**Assessment.** Gap for quantitative amplitude and phase; sound for showing onset and the frequency step. Using the same chain for pump and mode is a good comparison.

**Claims affected.** C-02, C-03, C-04, C-05.

**What would close it.** Disclose settings; record a CW reference tone and a pump-off trace.

## Topic 4: Controls

**What the paper does.** Pulsed pumping gives an on/off control in time; power is stepped between two levels.

**What standard practice requires.** Threshold sweep, field or frequency detuning, equal-antenna comparison device.

**Assessment.** Gap. The delayed onset is a strong internal control against linear spurs.

**Claims affected.** A-02, F-02.

**What would close it.** Power sweep and a reference device.

## Topic 5: Statistics and replication

**What the paper does.** One device, one operating point, single records.

**Assessment.** Gap for timing and reliability statements; no uncertainties anywhere.

**Claims affected.** D-01, E-03, E-04.

**What would close it.** Onset-time and frequency distributions over many pulses.

## Topic 6: Availability

**What the paper does.** No data or code statement; no supplement.

**Assessment.** Gap. **Claims affected.** none directly. **What would close it.** Deposit the traces.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainty and power calibration | departs | Topic 2; D-06, D-08 |
| P-3 | Controls and nulls | departs | Topic 4; A-02 |
| P-4 | Processing steps stated | departs | Topic 3 |
| P-5 | Evidence proportionate to claims | departs | F-05, D-09 |
| P-6 | Values agree across paper | departs | B-03, B-04, D-05 |
| P-7 | Repeats behind timing values | departs | Topic 5 |
| P-8 | RBW below linewidth | departs | B-05 |
| P-9 | Efficiency defined at planes | departs | D-07, D-08 |
| P-10 | IQ imbalance calibrated | not enough detail to tell | Topic 3 |
| P-11 | Sampling excludes pump IF | not enough detail to tell | C-03 |
| P-12 | 4WM assignment evidence | complies | B-02 (with [14]) |
| P-13 | Drift separated from phase diffusion | departs | C-05 |

## Effect on verdicts

No verdict changed.
