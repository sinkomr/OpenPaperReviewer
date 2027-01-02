# Methods deep-dive

## Topic 1: Circuit model and loss extraction

**What the paper does.** A lumped circuit (Fig. 1b) simulated in ADS; R_dissipation chosen to match the change of dip depth (Sec. III, App. C); element values partly designed, partly adjusted.

**What standard practice requires.** Fit of the complex response giving f0 and internal and external quality factors, with uncertainties [C-009].

**Assessment.** Gap. The model reproduces f0 (242 MHz) and the depth change, but its width (33 MHz) is about ten times the measured 3–4 MHz; the external contribution alone would be about 13 MHz [C-001, C-009]. Eq. 2 omits a series capacitor that moves f0 by 32 MHz. The two devices appear to be simulated with and without the 5 kΩ branch.

**Claims affected.** A-02, A-05, A-07, B-03, E-02, G-03.

**What would close it.** A calibrated complex fit of the measured trace; a bare resonator and a CdTe-free control.

## Topic 2: rf-to-conductance conversion and field stability

**What the paper does.** Sixth-order polynomial of ln G in V_rf at zero field (App. A), applied to the bias map; curves at field are offset before comparison (Figs. 4c, 8c, 8f).

**What standard practice requires.** Calibration at the conditions of use, with offsets and their sizes disclosed.

**Assessment.** The zero-field conversion is sound (agreement with dc to about 10%). Gap in field: offsets up to 47 µV on a 115 µV range are not quantified, and without them the zero-field conversion errs by about 30% at 0.3 T and up to a factor of two at 0.4 T [C-001]; shape is preserved and per-field calibration is possible.

**Claims affected.** B-04, C-01, D-04, D-06.

**What would close it.** Unoffset curves and per-field calibration with residuals.

## Topic 3: Speed and noise

**What the paper does.** Compares wall-clock times of one dc and one rf map (Sec. III).

**What standard practice requires.** SNR against integration time, or times at equal SNR [C-004].

**Assessment.** Gap. Converted rf noise is about four to six times the dc noise (second-difference estimate) [C-001]. rf power is not stated.

**Claims affected.** C-02, G-04.

**What would close it.** Noise against averaging time for both methods; stated rf power and a power dependence.

## Topic 4: Capacitive sensing

**What the paper does.** Top gate wired to the resonator; 1.25 MHz shift over 2 V; parallel-plate comparison (Sec. V).

**What standard practice requires.** Separation of device capacitance from parasitics [C-004].

**Assessment.** Gap. No control; the shift rate barely changes across turn-on; the estimate uses PbTe's permittivity for the gate dielectric.

**Claims affected.** F-02, F-03, F-05, F-06, F-08.

**What would close it.** Identical gate without nanowire; capacitance-noise measurement.

## Topic 5: Samples and replication

**What the paper does.** Three devices, one per function (App. A), stacks given.

**What standard practice requires.** For a feasibility demonstration one device can suffice, stated as such.

**Assessment.** Sound for feasibility; it does not support statements about PbTe devices in general.

**Claims affected.** G-01, G-02, F-08.

**What would close it.** Repeat on further devices.

## Topic 6: Data availability

**What the paper does.** Zenodo deposit with raw data and notebooks [C-001].

**What standard practice requires.** Data and analysis available.

**Assessment.** Sound. The deposit allowed the resonance, field and capacitance analyses of this review. The ADS circuit files and the C_parasitic measurement were not found in it.

**Claims affected.** none.

**What would close it.** Add the circuit simulation files and the characterization data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | complies | Topic 6 |
| P-2 | Uncertainties on derived values | departs | A-04, A-05, F-05; Topic 1 |
| P-3 | Calibrations described | departs | A-04, D-04; Topic 2 |
| P-4 | Control for claimed effect | departs | F-02, G-03 |
| P-5 | Alternatives tested | departs | F-02, F-03; Topic 4 |
| P-6 | Processing and offsets described | departs | D-04, C-01; Topic 2 |
| P-7 | Conclusions matched to results | departs | G-04; Topic 3 |
| P-8 | Values against established limits | departs | A-03, F-04, F-05 |
| P-9 | Agreement across text and figures | departs | B-01, B-05, D-06, E-02 |
| P-10 | Number of devices | complies | Topic 5 |
| P-11 | Scatter fits measurement | complies | Figs. 2-5 and raw traces show expected noise; F-07 |
| P-12 | Model reproduces f0, width, depth | departs | A-05; Topic 1 |
| P-13 | Sensitivity measured | departs | F-06, C-02; Topic 3 |
| P-14 | rf power stated | departs | C-01; Topic 3 |
| P-15 | Speed at equal SNR | departs | C-02; Topic 3 |
| P-16 | Capacitance separated from parasitics | departs | F-08; Topic 4 |

## Effect on verdicts

No verdict changed.
