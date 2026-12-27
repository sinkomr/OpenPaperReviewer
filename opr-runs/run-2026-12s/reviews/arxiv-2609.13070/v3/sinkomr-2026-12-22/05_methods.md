# Methods deep-dive

## Topic 1: NV T1 relaxometry at edges

**What the paper does.** Fits PL recovery to get Γ, scans across boundaries, subtracts the bulk value (Figs. 2, 3; SM S3-S4).

**What standard practice requires.** Intrinsic NV rate, NV height and axis, error bars, and a comparison of absolute noise with what the proposed source can emit, noise being tied to the source's transport properties [C-009].

**Assessment.** Sound: the peaks are large against scatter, appear at both boundaries and have a null (L3, 37°). Gap: no error bars, no intrinsic rate, no height calibration, and no absolute-magnitude check. The amplitude cannot be recomputed without the Supplement (B-06).

**Claims affected.** B-02, B-03, B-06, C-04, F-01.

**What would close it.** Publish Γ with uncertainties, intrinsic T1 of the probe and the absolute model amplitude with NL and all constants.

## Topic 2: Model fitting and gap extraction

**What the paper does.** Fits ΔΓ(T) to Eq. 1 with a gap and scattering (SM S5-S6).

**What standard practice requires.** Stated free parameters, residuals, uncertainties and a test of how strongly the data constrain the quoted quantity (P-3, P-4).

**Assessment.** Gap: none of these is in the main text; the curves miss the data above 55 K; the low-T slope of thermal noise does not depend directly on a bulk gap.

**Claims affected.** C-02, C-03, C-04, D-07, F-01.

**What would close it.** Parameter table, residuals, profile likelihood for εΔ per angle, and an independent gap measurement.

## Topic 3: Controls and alternatives

**What the paper does.** L3 across single-flake boundaries; devices at 37° and 24°; temperatures above Tc.

**What standard practice requires.** Controls matched to each alternative (P-6, P-7).

**Assessment.** Sound: the nulls argue against a generic optical or topographic edge artefact. Gap: none isolates a step where one flake drapes over the other, edge crystal orientation, or disorder specific to a device; 37° is a different device.

**Claims affected.** B-06, D-06, D-08.

**What would close it.** Non-45° overlaps with the same edge orientation and thickness; several devices per angle.

## Topic 4: Samples and replication

**What the paper does.** One data set per angle; 45°, 43°, 40°, 37° (and 24° in Fig. 3D, E).

**What standard practice requires.** Device count, verified angle and Tc per device (P-12, P-18).

**Assessment.** Gap: none is stated in the main text.

**Claims affected.** A-01, D-06, D-08, D-09.

**What would close it.** A device table and replicates near the critical angle.

## Topic 5: Gradiometry and current reconstruction

**What the paper does.** Scanning gradiometry at about 80 nm, inversion to Jx, Jy (Fig. 4).

**What standard practice requires.** Raw signal, topography, oscillation amplitude, forward-computed field (P-8, P-17).

**Assessment.** Gap: the period contradicts the proposed mechanism's flux quantization; J appears too small to reproduce the Bc shown; no topography or field-magnitude dependence.

**Claims affected.** E-01, E-04, E-05, E-06.

**What would close it.** Field series, topography, raw and forward-computed maps.

## Topic 6: Availability

**What the paper does.** Data on reasonable request; no code statement; Supplement cited but not posted with v3.

**What standard practice requires.** Deposited data and code; the Supplement available (C-AVAILABILITY).

**Assessment.** Gap: the model and most controls cannot be checked.

**Claims affected.** C-04, C-06, D-05, E-03.

**What would close it.** Post the Supplement and deposit data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data deposited | departs | Topic 6 |
| P-2 | Model and code detail | not enough detail to tell | Topic 2; C-03 |
| P-3 | Uncertainties stated | departs | Topics 1, 2; C-04 |
| P-4 | Uncertainty propagation | departs | C-04, D-07 |
| P-5 | Calibration described | not enough detail to tell | A-02, E-05 |
| P-6 | Nulls present | complies | B-05, D-04; E-03 in SM |
| P-7 | Alternatives tested | departs | Topic 3; B-06, E-04 |
| P-8 | Processing and raw data | departs | Topic 5 |
| P-9 | Evidence proportional | departs | B-06, B-07, E-04 |
| P-10 | Conclusions and limits | departs | E-04, C-01, C-04 |
| P-11 | Internal consistency | departs | D-03, C-01 |
| P-12 | Device counts | departs | Topic 4 |
| P-13 | Scatter and marked curves | complies | B-02; fits drawn as lines |
| P-14 | Noise magnitude | not enough detail to tell | B-06; Topic 1 |
| P-15 | Distance dependence | departs | B-03, A-02 |
| P-16 | Background and fluctuations | not enough detail to tell | B-04, C-06 |
| P-17 | Current reproduces field | departs | E-05 |
| P-18 | Twist and interface verified | not enough detail to tell | A-01, A-04 |

## Effect on verdicts

No verdict changed.
