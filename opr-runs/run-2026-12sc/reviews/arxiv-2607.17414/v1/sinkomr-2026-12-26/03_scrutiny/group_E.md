# Group E: Conclusions and significance

### E-01: Excellent agreement with simulations

**Claim (verbatim).** "We demonstrate excellent agreement with flux responses that are obtained from simulations" (abstract)

**Internal evidence.** The coupling-factor simulation is within about 9 % of the measurement in peak and width on one cut (D-08). The conclusion says the calculated flux response 'accurately reproduces' the experiment. The PSF-convolved curve is 29 % low in peak, which the body text reports (p. 9) and E-02 judges.

**Review calculation.** A 10 nm change of h moves the computed peak by about 17 %, more than the difference seen.

**Alternatives.** Free zero level and height can absorb differences of this size; one skyrmion, one cut.

**Standard practice.** Residual maps and uncertainties (P-2, P-7).

**Strongest reading.** Agreement to about 10 % for the coupling-factor simulation; 'excellent' is generous for one cut.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7(j), p. 9
- **Summary:** Holds for the coupling-factor simulation, to about 10 % on one cut; not for the PSF-convolved curve.

### E-02: Experiment confirms PSF and resolution

**Claim (verbatim).** "thereby confirming the calculated PSF and spatial resolution." (abstract)

**Internal evidence.** The data agree with the coupling-factor forward model (D-08), from which the PSF follows. The one prediction made with the calculated PSF itself, Φ_conv, misses the measured peak by 29 % (Fig. 7j). No resolution or probe width is extracted from the measurement, and no alternative width is compared.

**Literature.** [30] (arXiv v1) supports sub-100 nm resolution independently [C-002].

**Review calculation.** Scaling the kernel laterally by 0.7 or 1.4 changes the computed peak from 2.3 to 1.4 or 3.7 mΦ0 but the width little. The data can therefore constrain the probe size to some tens of percent if h and calibration are trusted; the paper does not do this.

**Alternatives.** Agreement at 10 % could arise from compensating height, offset and width.

**Standard practice.** Compare data with predictions for several probe widths (P-13).

**Strongest reading.** The measurement is consistent, at about 10 %, with the forward model behind the PSF. It does not confirm the deconvolved map or its 58-63 nm widths directly.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-06
- **Basis:** paper: Fig. 7(h)-(j); C-002
- **Would settle it:** A fit of the measured map with the computed kernel at stated h, showing which widths are excluded.
- **Summary:** The data support the forward model; they do not directly test the extracted PSF or its widths.

### E-03: PSF width introduced as a metric

**Check.** PSF width is a long-used resolution measure, and [30] already quotes a PSF FWHM for these probes [C-002]. The paper's contribution is its use of simulation to obtain it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** Wording that cites earlier use.
- **Summary:** Using it here is sound; introducing it is not new.

### E-04: Resolution well below 100 nm

**Check.** [30] (arXiv v1) reports better than 100 nm, a PSF FWHM of 87 nm and a resolved 65 nm helical modulation [C-002]; the model here gives 58-63 nm. The skyrmion map of this paper alone would not show it.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Supported with [30] and the model.

### E-05: PSF below 70 and 60 nm

**Claim (verbatim).** "exhibiting a full width at half maximum of the PSF below 70 nm in the x- and below 60 nm in the y directions." (conclusion)

**Internal evidence.** 63 and 58 nm in Fig. 7(g), from one noise-free model device.

**Literature.** [30] (arXiv v1): 87 nm from a measured derivative image at 35 nm [C-002], consistent with sub-100 nm.

**Review calculation.** 68 x 59 nm for an approximate outline (D-04).

**Alternatives.** 'Our SOL probes' generalises from one device; the y value is close to the bound.

**Standard practice.** Say computed, for one device.

**Strongest reading.** The model of one 15 nm device has a PSF of about these widths.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7(g), p. 9
- **Summary:** Holds as a computed property of one device; an independent estimate is close.

### E-06: Flux focusing limits resolution

**Check.** The kernel is several times wider than the 15 nm hole. In my calculation the surrounding film takes it to about 40 nm and averaging over the 50 nm thickness to about 60-70 nm, so thickness matters as much as lateral flux focusing. Noise limits were not studied.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Follows from the geometry.

### E-07: Removing film is the best improvement

**Check.** No simulation of an alternative geometry is shown. Stated as an expectation, with the inductance cost.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Would settle it:** Simulated PSF and inductance for trimmed geometries.
- **Summary:** An untested, clearly labelled expectation.

### E-08: Highest resolution to date

**Check.** [30] does not make this comparison and no survey of other probes is given. Whether it is meant among SOLs only is unclear.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Would settle it:** A table of reported resolutions of comparable probes.
- **Summary:** No comparison is offered.

## Group E summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: E-03 set to headline: no (a novelty statement in the conclusion).
