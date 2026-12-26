# Phase 5: Methods

## Topic 1: Gain measurement and reference

**What the paper does.** Single devices (Fig. 2), then the balanced assembly with retuned pump and DC because cabling differs (Sec. 3.3). A back-to-back hybrid measurement is the gain reference (Sec. 3.2).

**What standard practice requires.** A stated reference plane and either noise-calibrated or through-calibrated gain [C-005].

**Assessment.** Sound in using a bypass reference; gap in not defining the 0 dB level, instrument, signal power or averaging.

**Claims affected.** C-01, B-01, E-01.

**What would close it.** One paragraph on the VNA or analyser set-up and reference.

## Topic 2: Port leakage and image rejection

**What the paper does.** Bare-hybrid and with-TWPA leakage (Fig. 3), balanced rejection (Fig. 4), broadband signal and idler traces (Fig. 7).

**What standard practice requires.** Signal and idler ratios defined separately, with the measurement of the converted tone described and the balance compared with tolerances [C-004].

**Assessment.** The bare-hybrid control is sound and informative, and the degenerate spike is a good internal check. Gaps: how idler-frequency power was measured; which quantity Fig. 4 plots; the DC and pump state of Fig. 3; the averaging rule.

**Claims affected.** C-03, C-04, C-05, A-01.

**What would close it.** Both port spectra at signal and idler frequencies, and the averaging definition.

## Topic 3: Pump cancellation

**What the paper does.** Spectrum-analyser peaks at the two ports, corrected for cable loss (Fig. 5).

**What standard practice requires.** The correction values and a gain budget to device planes.

**Assessment.** The two-port ratio is a direct measurement. Gaps: cable losses not given; absolute levels at the device not traceable; single setting.

**Claims affected.** C-02, C-07.

**What would close it.** Loss table and output gain budget.

## Topic 4: Matching the two devices

**What the paper does.** DC offset needed to equalise phase delay, fitted with a fixed inductance ratio (Fig. 6).

**What standard practice requires.** The fit parameters, including I*, with uncertainties.

**Assessment.** A neat, direct method. Gaps: I* is not stated and is degenerate with the ratio; the length difference is misconverted; the measured offset is not then used to null the imbalance.

**Claims affected.** B-06, B-07, C-05.

**What would close it.** Independent I*, and rejection measured with per-arm DC trim.

## Topic 5: Gain ripple

**What the paper does.** A reflection-series model (Eqs. 26-34) and a visual comparison of Figs. 2 and 4.

**What standard practice requires.** Ripple compared at matched gain and wiring, with reflections characterised [C-005].

**Assessment.** The algebra is sound. The quantitative size of the predicted effect is never compared with the data.

**Claims affected.** D-02, D-04, D-05.

**What would close it.** Eq. 33 evaluated with the measured δ against measured ripple; S11/S22 of each arm.

## Topic 6: Noise, linearity, replication and data

**What the paper does.** Nothing on noise, compression, stability, repeats, temperature or data release.

**What standard practice requires.** Added noise for any low-noise statement [C-005]; operating conditions stated.

**Assessment.** Gap.

**Claims affected.** E-02, E-03.

**What would close it.** Noise and compression measurements, cryostat description, data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties on headlines | departs | C-01, C-02, C-03 |
| P-3 | Calibration and reference planes | not enough detail to tell | Topics 1, 3 |
| P-4 | Control with effect absent | complies (bare hybrids) | B-04; Topic 2 |
| P-5 | Alternatives tested by measurement | departs | C-05, D-04 |
| P-6 | Processing steps described | departs | Topic 2 |
| P-7 | Conclusions match results | departs | A-02, E-02, E-04 |
| P-8 | Values consistent across paper | departs | C-04, E-05 |
| P-9 | Derived numbers follow | departs | B-06, D-02; others comply |
| P-10 | Devices and repeats | departs (one pair, no repeats) | E-02 |
| P-11 | Signal and idler leakage with method | not enough detail to tell | C-03 |
| P-12 | Balance against tolerances | departs | C-05 |
| P-13 | Noise for low-noise claim | departs | E-03 |
| P-14 | Ripple tied to reflections | departs | D-04 |

## Effect on verdicts

No verdict changed.
