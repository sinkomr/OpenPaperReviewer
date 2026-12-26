# Phase 5: Methods deep-dive

## Topic 1: Definition of the noise spectral density

**What the paper does.** Quotes dBc/Hz for loopback and KID data (§4) and frequency and dissipation bases (Fig. 9) without a formula.

**What standard practice requires.** A stated quadrature and normalisation, for example the explicit phase PSD of Sinclair et al. 2022 [C-002].

**Assessment.** Gap. Amplitude, phase or summed-quadrature definitions differ by up to 3 dB, and the carrier used for on-resonance bases can differ by the resonance depth.

**Claims affected.** D-08, D-12, E-02, E-03.

**What would close it.** The formula, the reference carrier and the sidedness.

## Topic 2: Common-mode removal

**What the paper does.** PCA templates over 100 s: 2 components in digital and 8–10 in IF loopback (§4.2, §4.3). Raw and cleaned spectra are shown for 1000 tones (Fig. 7).

**What standard practice requires.** The order stated for every data set and its effect on the signal checked (P-7, P-16, reviewer judgement).

**Assessment.** Sound in showing raw data for 1000 tones; gap elsewhere. The order for 10 and 100 tones and for Fig. 9 is not stated. Removing k templates from N channels also removes of order k/N of independent noise (estimate), which matters at N = 10 and not at N = 1000.

**Claims affected.** D-07, D-10, D-12.

**What would close it.** Flat level against number of components for each tone count.

## Topic 3: Absolute levels and noise budget

**What the paper does.** Converter SNR and spectrum-analyzer readings are turned into dBm/Hz and summed (§4.1, §4.2, §4.4).

**What standard practice requires.** A reference plane, the power there, instrument floors and crest factor.

**Assessment.** Gap. The ADC density does not follow from the stated input at the generator reference (D-02), no analyzer floor is shown, and the LNA estimate is below the room-temperature term it is said to exceed (E-01).

**Claims affected.** D-02, D-04, D-05, D-08, E-01.

**What would close it.** A level diagram for each configuration.

## Topic 4: Controls on the KID measurements

**What the paper does.** Compares IF loopback, off resonance and on resonance with the same tone count (Fig. 9).

**What standard practice requires.** The on/off comparison, with a stated margin (about 3 dB in Sinclair et al. 2024 [C-004]).

**Assessment.** Sound design; this comparison is what carries the on-sky result (E-07). The dark result sits at the margin (E-03), and tone power is not varied to separate readout sources.

**Claims affected.** E-01, E-02, E-03.

**What would close it.** A tone-power sweep on and off resonance.

## Topic 5: LO and IF chain

**What the paper does.** One shared LO, loopback at 400 MHz only.

**What standard practice requires.** Noise and image rejection over the claimed tuning range.

**Assessment.** Gap. The baseline tones are placed on both sidebands, yet IQ image levels are not reported.

**Claims affected.** B-06, B-07, D-10, D-11.

**What would close it.** An LO-frequency sweep and an image-rejection measurement.

## Topic 6: Replication and uncertainty

**What the paper does.** Median over tones with a 68 % band; one 100 s record per loopback configuration.

**What standard practice requires.** Stated record lengths, repeats and uncertainty on quoted levels.

**Assessment.** The tone-to-tone spread is well shown. Repeatability, record length for Fig. 9 and uncertainties on levels quoted to 0.1 dB are not given; two 100-tone IF loopback values differ by 0.4 dB.

**Claims affected.** D-09, E-03.

**What would close it.** Repeat runs.

## Topic 7: Availability

**What the paper does.** No availability statement or links.

**What standard practice requires.** Repository, licence and version [F-03 comparison, C-005].

**Assessment.** Gap.

**Claims affected.** C-02, F-03.

**What would close it.** Links to tagged releases and to the noise time streams.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | F-03; Topic 7 |
| P-2 | Uncertainty and calibration | departs | D-02, D-03; Topic 6 |
| P-3 | Control for each effect | not enough detail to tell | B-07, D-05; Topic 4 |
| P-4 | Alternatives measured | departs | D-11, E-01 |
| P-5 | Processing described | departs | Topic 2 |
| P-6 | Raw beside processed | complies | Fig. 7; D-06 (1000 tones only) |
| P-7 | Robust to processing choices | not enough detail to tell | Topic 2 |
| P-8 | Evidence matches conclusions | departs | B-02, B-06, D-12, F-01 |
| P-9 | Values consistent | departs | D-01 (tone frequency) |
| P-10 | Numbers recompute | departs | D-02, D-07; A-01 complies |
| P-11 | Panels show separate data | complies | Figs. 7–9 (the 1000-tone cleaned curve is stated to be the same data in Figs. 7 and 8) |
| P-12 | Replication and choices stated | departs | Topic 6 |
| P-13 | Scatter fits measurement | complies | Figs. 6–9 |
| P-14 | PSD definition | departs | Topic 1 |
| P-15 | On/off resonance margin | complies | E-07; marginal in E-03 |
| P-16 | Cleaning does not bias | not enough detail to tell | Topic 2 |

## Effect on verdicts

No verdict changed.
