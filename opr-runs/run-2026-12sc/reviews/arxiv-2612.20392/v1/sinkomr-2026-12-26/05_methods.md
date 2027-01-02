# Methods deep-dive

## Topic 1: Multiplexed heterodyne signal chain

**What the paper does.** DDS comb, one LO, two I/Q mixers, per-tone complex demodulation and boxcar decimation (Sec. III, Figs. 4, 5, eqs. 1-7).

**What standard practice requires.** Stated tone power and DAC scaling, image level, noise spectrum and crosstalk [C-005, C-007].

**Assessment.** Sound in design: the equations are consistent, the data rate and DSP budget recompute. Gap: the image level is not shown, the 1/N scaling with fewer than 16 tones is unexplained, and no noise spectrum or crosstalk is given. The 50 MHz IF bandwidth is smaller than the 180 MHz array span.

**Claims affected.** B-05, B-06, C-03, D-06, E-01, E-02.

**What would close it.** An output spectrum, a noise spectrum per tone against tone count, a crosstalk matrix, and an LO and tone plan for the array.

## Topic 2: Resonator characterization

**What the paper does.** VNA amplitude and phase of the array (Fig. 3); one overlay (Fig. 6); light-off and light-on sweeps (Fig. 7).

**What standard practice requires.** Fitted f0, Qr, Qc, Qi; internal loss and frequency shift are linked for quasiparticles [C-001].

**Assessment.** Gap: no fits. Widths read from the figures give loaded Q of 2-5 x 10^4, not 10^5, and they differ between Fig. 6 and Fig. 7 by up to a factor of three, consistent with a different cooldown or setup.

**Claims affected.** A-02, A-05.

**What would close it.** A fit table before and after the fibre was installed.

## Topic 3: Validation against a reference instrument

**What the paper does.** Amplitude of one resonator, offline demodulation on the Red Pitaya side (Sec. IV-A).

**What standard practice requires.** Validation of the chain actually used, in amplitude and phase (judgement).

**Assessment.** Sound for what it covers: centre and width agree to 3 kHz and 6%. Gap: the on-board demodulator, phase and other resonators are not compared.

**Claims affected.** C-01, C-02, C-04.

**What would close it.** An on-board sweep of all resonators overlaid with the VNA.

## Topic 4: Optical response measurements and controls

**What the paper does.** One continuous on/off pair and one record per pulsed mode; laser not synchronized; shading marks light on (Figs. 7, 8).

**What standard practice requires.** Stated optical power, a recorded trigger, an off-resonance tone and repeats (judgement).

**Assessment.** The responses are clear against the noise. Gap: no off-resonance or dark-pixel reference, no laser power, no trigger record, three to five pulse intervals per record.

**Claims affected.** D-03, D-04, D-05, B-07.

**What would close it.** Record the trigger on a spare input, add an off-resonance tone, report power and pulse statistics.

## Topic 5: Data processing

**What the paper does.** Phase rotation per channel; 1.5 kHz notch filters on Fig. 8; amplitude normalized to the dark value.

**What standard practice requires.** Filter parameters and the unfiltered trace (C-PROCESSING).

**Assessment.** The steps are disclosed. Gap: notch widths are not given and no raw trace is shown, so the effect on edge shape (B-07) cannot be judged. Fig. 8a has a slow baseline drift of about 1-2 dB with the 20 ms drive period that is not discussed.

**Claims affected.** B-07, D-05.

**What would close it.** Raw and filtered traces with the filter definition.

## Topic 6: Availability

**What the paper does.** No data, code or firmware statement.

**What standard practice requires.** Repository or statement (C-AVAILABILITY).

**Assessment.** Gap: for a low-cost readout the firmware is the main product and it is not offered.

**Claims affected.** E-01.

**What would close it.** Publish the bitstream sources, scripts and data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Uncertainties and calibration | departs | A-05, D-03 |
| P-3 | Null controls | departs | Topic 4 |
| P-4 | Alternatives tested | departs | A-05, D-02 |
| P-5 | Processing described and shown | not enough detail to tell | Topic 5 |
| P-6 | Conclusions match results | departs | C-03, D-06, E-01 |
| P-7 | Consistent samples and values | departs | C-02, D-04 |
| P-8 | Derived numbers recompute | complies | B-03, B-04, B-09 |
| P-9 | Numbers of pixels and records | not enough detail to tell | Topic 4 |
| P-10 | Readout noise spectrum | departs | Topic 1 |
| P-11 | Image sideband shown | departs | B-05 |
| P-12 | Crosstalk measured | departs | B-06 |
| P-13 | Resonator fits | departs | Topic 2 |
| P-14 | Claimed channel count and bandwidth shown | departs | C-03, B-02 |

## Effect on verdicts

No verdict changed.
