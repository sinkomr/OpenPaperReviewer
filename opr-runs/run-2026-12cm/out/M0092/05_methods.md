# Methods deep-dive

## Topic 1: Hue-to-pressure conversion in the applications

**What the paper does.** Describes two routes: Pgel = Eeff ε (Sec. 3.2) and a direct linear hue–pressure fit (Sec. 4.3). Secs. 4.4 and 5 do not say which was used.

**What standard practice requires.** A stated calibration applied unchanged to later data; the earlier work on this gel calibrates each sensor realisation [C-002].

**Assessment.** Gap. The deposit headers [C-001] give these relations, with H the measured hue:

| Data | Relation in the file header | kPa per hue unit |
|---|---|---|
| Fig. 7a | 0.07274 H − 2.318 | 0.073 |
| Fig. 8a | 0.368 (0.212923 H − 7.800909) | 0.078 |
| Fig. 8c–d | 0.3543 (0.212923 H − 7.800909) | 0.075 |
| Fig. 10c | 8/23 [0.8 (0.212923 H − 7.800909) + 5] − 1 | 0.059 |
| Fig. 11k | F = (0.212923 H − 7.800909) A − 304.9 mN | 0.213 |
| Fig. 12g | 0.578 (P − 9.020), P as for Fig. 11k | 0.123 |

For comparison, Eeff with the Fig. 2d slope gives 19.93 × 1.345/630 = 0.043 kPa per unit in the gel. The slopes span a factor of five. At the same hue, the Fig. 8 relations stay within about 0.3 kPa of Fig. 7a; Fig. 10c reads up to about 1 kPa lower, and Figs. 11k and 12g differ more. The Fig. 10c header also stretches the rheometer time axis by 1.601 to align its force peak with the pressure peak.

**Claims affected.** D-11, D-12, E-05, E-09, E-16, F-01.

**What would close it.** Reprocess all panels with one stated calibration per geometry and compare with independent forces.

## Topic 2: Colour calibration

**What the paper does.** White balance, hue against hyperspectral peak wavelength, linear fit (Sec. 2.6); Eq. 2 for strain.

**What standard practice requires.** Report scatter, test on data not fitted, state any offset or filter [C-002].

**Assessment.** Sound in using a spectral reference across the whole field. Gaps: 400 plotted points and R² 0.87 (points) against the stated 800 and 0.92; hue offsets (+30, +25, +13.57) and a 10 px Gaussian filter appear only in the deposit [C-001]; λ0 is 630 nm in Eq. 2 and 650 nm in the Fig. 10a header.

**Claims affected.** B-01, B-02, B-05.

**What would close it.** One hue definition, one λ0, residuals, and a known-displacement test.

## Topic 3: Mechanical model and its validation

**What the paper does.** Plate on local foundation, FEM, one punch experiment (Sec. 3).

**What standard practice requires.** Independent inputs and comparison data; simulation inputs as stated.

**Assessment.** Sound: the model is simple, its scaling is tested by FEM over wide moduli and thicknesses, and Fig. 6 agrees closely near this device's parameters. Gaps: h = 1.2 mm in code against 1.3 mm in text; FEM E 5.58 kPa, ν 0.45; experimental profile rescaled; optical force built from the modulus fitted on the same data; force intercept [C-001].

**Claims affected.** C-01, C-02, C-05, C-06, C-07, D-07.

**What would close it.** One parameter set; an unscaled profile; rheometer force as the comparison.

## Topic 4: Resolution, range and bandwidth

**What the paper does.** Takes resolution from the modelled ℓeff, range from one punch, bandwidth from a black-pixel count.

**What standard practice requires.** Test objects for resolution, calibrated amplitude and phase for bandwidth (unverified judgement; no benchmark opened).

**Assessment.** Gap for all three as device specifications.

**Claims affected.** D-01, D-05, D-08, D-09.

**What would close it.** Two-point test, punch-size series to saturation, frequency sweep.

## Topic 5: Replication and uncertainty

**What the paper does.** One device implied; single runs; few uncertainties (h, E_PDMS, fit errors).

**What standard practice requires.** Number of gels and devices, repeats, combined uncertainty.

**Assessment.** Gap. The number of devices is not stated; the gel is said to vary from sample to sample.

**Claims affected.** A-02, D-01, D-02, E-11.

**What would close it.** Repeat the Fig. 7 calibration on two or more devices.

## Topic 6: Availability

**What the paper does.** Deposits plotted data on Zenodo with per-file headers and a README.

**What standard practice requires.** Data and enough analysis detail to repeat.

**Assessment.** Sound for plotted values: the headers made most of this review's checks possible. Gap: no images, raw hue maps, FEM inputs or code.

**Claims affected.** A-05.

**What would close it.** Add images, notebooks and FEM input files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Plotted data available | complies | A-05; Topic 6 |
| P-2 | Code or repeatable analysis | departs | Topics 1, 6 |
| P-3 | One value per quantity | departs | B-02, C-06, E-15, D-10 |
| P-4 | Derived numbers recompute | departs | B-04, C-07, E-11 |
| P-5 | Figures match text | departs | D-03, E-04 |
| P-6 | Separate data for separate measurements | complies | no duplicated panel found in Figs. 8, 11 |
| P-7 | Unloaded or independent control | departs | D-12, E-09 |
| P-8 | Alternatives tested | departs | C-01 |
| P-9 | Independent lines of support | departs | C-07, D-07 |
| P-10 | Conclusions match results | departs | D-05, F-01 |
| P-11 | Values beyond limits addressed | not enough detail to tell | E-11 |
| P-12 | Processing described | departs | Topic 1 |
| P-13 | Unprocessed data available | departs | Topic 6 |
| P-14 | Robust to processing choices | not enough detail to tell | C-02, C-05 |
| P-15 | Devices and repeats stated | departs | Topic 5 |
| P-16 | Analysis choices disclosed | departs | E-02, E-09, E-16 |
| P-17 | Scatter fits measurement | complies | B-01 (Fig. 2d scatter is visible and large) |
| P-18 | Uncertainty stated and propagated | departs | Topic 5 |
| P-19 | Calibration and its use described | departs | Topics 1, 2 |
| P-20 | Same calibration used for data | departs | Topic 1 |
| P-21 | Independent force check | departs | C-07, E-09 |
| P-22 | Measured spatial resolution | departs | D-08 |
| P-23 | Amplitude and phase bandwidth | departs | D-09 |
| P-24 | Hertz indentation valid | complies | A-02 |

## Effect on verdicts

No verdict changed.
