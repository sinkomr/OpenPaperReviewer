# Phase 5: methods deep-dive

## Topic 1: coupled simulation

**What the paper does.** Solves the EM problem at 120 GHz, maps the field into a piezoelectric solve swept near 3.9 GHz (Sec. III).

**What standard practice requires.** A linear model is solved with source and response at one frequency, with the source's spatial phase at that frequency. No outside source is used for this; it follows from linearity.

**Assessment.** Gap. Frequency and velocity matching, the two things that make the concept work, are not in the model. The spatial pattern and the IDT comparison are a sound illustration of polarity.

**Claims affected.** B-01, B-02, B-04, B-05.

**What would close it.** A single-frequency coupled solve with a finite or travelling-wave meander and stated dimensions.

## Topic 2: S-parameter calibration

**What the paper does.** Calibrates before cooldown, measures open, short and load afterwards, applies a one-port correction (Sec. V, App. A). Disclosing the drift and the correction is good practice.

**What standard practice requires.** Calibration at the measurement plane and temperature, with a transmission standard for S21; corrected passive data satisfy |S11|^2 + |S21|^2 <= 1.

**Assessment.** Gap. The passivity bound is broken on 14 % of the band (maximum 1.76 at 11.99 GHz), S21 reaches 0 dB, Eq. A2 is inconsistent with Eq. A1, and no transmission correction is described.

**Claims affected.** D-01, D-02, D-03, D-04, D-05, E-03.

**What would close it.** Two-port cryogenic calibration or a through line; raw data.

## Topic 3: gating and time domain

**What the paper does.** Gates, applies a Kaiser window, inverse transforms (Sec. V, Fig. 6).

**What standard practice requires.** Gate limits, window parameter and frequency step stated; the whole time axis shown; arrivals tied to path length with more than one length.

**Assessment.** Gap. The parameters are missing, 0-70 ns is not shown, one length exists, and both marked windows contain the same spectral lines (99.9 % of the plotted energy between 5.3 and 6.2 GHz apparent).

**Claims affected.** E-01 to E-05.

**What would close it.** Full-range trace, gate parameters, per-packet spectra, second delay length.

## Topic 4: drive power and linearity

**What the paper does.** Drives 14 dBm in the spectrum-analyser sweep (App. B); VNA power is not stated.

**What standard practice requires.** A drive below the switching current, checked by a power sweep.

**Assessment.** Gap. The I-V data (switching near 18 uA) put the limit tens of dB below 14 dBm for any plausible line impedance.

**Claims affected.** F-01, F-02, F-03.

**What would close it.** Stated chip-plane power and a power sweep.

## Topic 5: controls, replication, dimensions

**What the paper does.** One delay-line device; DC superconductivity of both wires shown (Fig. 4c, sound). Dimensions given: aperture 640 um, spacing 500 um.

**What standard practice requires.** A null device and a second length; a dimensioned design including pitch.

**Assessment.** Gap. No control; pitch, width, leg count and acoustic wavelength are missing; the SEM does not show a 640 um transducer.

**Claims affected.** A-01, C-02, G-01.

**What would close it.** Layout table, control and length series.

## Topic 6: availability

**What the paper does.** Data on request; no code.

**What standard practice requires.** Raw spectra and analysis code deposited.

**Assessment.** Gap; the calibration and time-domain steps cannot be repeated.

**Claims affected.** D-01, E-03, F-02.

**What would close it.** Deposit raw S-parameters, calibration measurements, ESA spectra and scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Uncertainty and calibration | departs | Topic 2; D-01 |
| P-3 | Null measurement present | departs | Topic 5; G-01 |
| P-4 | Processing steps and raw data | departs | Topics 2, 3 |
| P-5 | Evidence matches claims | departs | G-01, G-02 |
| P-6 | Values agree across paper | departs | D-04, D-05, C-02 |
| P-7 | Device count and choices | departs | Topic 3, 5 |
| P-8 | Calibrated, passive S-parameters | departs | Topic 2 |
| P-9 | Drive power within superconducting range | departs | Topic 4; F-01 |
| P-10 | Acoustic delay separated from others | departs | Topic 3; E-03 |
| P-11 | Model solves coupled, matched problem | departs | Topic 1; B-01 |

## Effect on verdicts

No verdict changed.
