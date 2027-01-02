# Phase 5: Methods

## Topic 1: Lever-arm calibration and potential conversion

**What the paper does.** Extracts alpha = 8.9 ± 1.8 % from two diamonds near V_G = 0 to 0.1 V (Fig. 6) and converts the feedback gate voltage to potential with it (p. 4).

**What standard practice requires.** A calibration valid over the range in which it is used (judgement, P-10).

**Assessment.** Gap. The potentials imply a compensation of about ±2 V (0.2 V / 0.089), and Fig. 3d at 0.8-1.45 V has a period near 0.16 V against 0.07 V. The V_G range of the scans and any check of alpha there are not given.

**Claims affected.** C-04, C-05.

**What would close it.** Coulomb-peak spacing and diamond slopes across the full V_G range used, and a statement of which device and cooldown each figure shows.

## Topic 2: Comparison with simulation

**What the paper does.** COMSOL of the gates without the probe; scan height taken from the comparison; a constant offset subtracted; reference scan subtracted.

**What standard practice requires.** Free parameters stated and fixed independently where the comparison is offered as validation (judgement, P-11).

**Assessment.** Sound: the reference subtraction, three heights with known relative offsets, and an open statement of deviations. Gap: fitted height, no error band, no probe in the model, no position axis in Fig. 2e.

**Claims affected.** C-03, C-05, C-06. The two upper planes carry no free parameter beyond the one fitted height, and the comparison there is part of what supports C-03.

**What would close it.** Independent height, probe electrodes and body in the model, and residuals plotted.

## Topic 3: Resonator characterisation and rf sensitivity

**What the paper does.** Varactor sweep (Fig. 3b), a quoted bandwidth, a sideband sensitivity (App. III).

**What standard practice requires.** Bandwidth as FWHM of the reflected-power dip [C-001]; SNR, resolution bandwidth and power stated for the sideband method [C-001].

**Assessment.** Sound: in-situ matching to a deep minimum, and the Hann-window noise-bandwidth factor. Gap: the 290 kHz is the width near the bottom of the dip; SNR, bandwidth and rf power are missing.

**Claims affected.** D-02, D-03, D-05.

**What would close it.** Complex S11 fit; sideband spectrum; SNR against modulation frequency.

## Topic 4: dc and low-frequency sensitivity

**What the paper does.** Noise at 1.25 kHz divided either by the dc slope or by the 1.25 kHz lock-in gain.

**What standard practice requires.** Signal gain and noise at the same frequency (judgement, P-13).

**Assessment.** Gap for the dc-slope figure; the lock-in figure is consistent. Measurements were at 1.5 T with laser and actuator off; whether imaging used the same field is not stated.

**Claims affected.** B-03, B-04.

**What would close it.** Gain and noise spectra under imaging conditions.

## Topic 5: Replication, uncertainty and availability

**What the paper does.** One probe and one test sample; uncertainties on the dot parameters and temperature only.

**What standard practice requires.** Stated numbers of devices and scans; uncertainties on headline quantities; data availability.

**Assessment.** Gap: no data or code statement, no device count, no uncertainty on height, potential or sensitivities. Sound: uncertainties on Table II.

**Claims affected.** A-02, C-04, C-05.

**What would close it.** A data deposit with raw scans and V_G traces.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 5 |
| P-2 | Uncertainties propagated | departs | Topics 1, 2, 5 |
| P-3 | Controls and nulls | complies | claim C-02; Topic 2 |
| P-4 | Processing described and robust | not enough detail to tell | Topic 2 |
| P-5 | Conclusions matched to results | departs | claims C-05, E-03 |
| P-6 | Consistency and recomputation | departs | claims D-02, B-02 |
| P-7 | Sample numbers stated | departs | claim A-02; Topic 5 |
| P-8 | Bandwidth is dip FWHM | departs | claim D-02; Topic 3 |
| P-9 | Sideband inputs given | departs | claim D-03 |
| P-10 | Lever arm valid over range | not enough detail to tell | Topic 1 |
| P-11 | Height independent of model | departs | Topic 2 |
| P-12 | Thermal broadening regime | complies | claim B-02 |
| P-13 | Gain and noise matched | departs | claim B-03; Topic 4 |

## Effect on verdicts

No verdict changed.
