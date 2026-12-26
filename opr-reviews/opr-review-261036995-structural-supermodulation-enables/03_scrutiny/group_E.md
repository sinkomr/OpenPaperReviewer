# Group E: Excitation-wavelength dependence (measurements)

Re-read for this group: pp. 5–7, Fig. 4d–f at 300 dpi, Table I, Methods (two instruments; "polarized" stated only for the 532 nm setup; power "adapted according to the laser wavelength"; Eq. 4).

### E-01: Anisotropies at 458 nm

**Claim (verbatim).** "upon excitation at 458 nm, the ∼52 and ∼118 cm−1 modes exhibit a moderate anisotropy (19% and 40%), whereas the ∼61 and ∼460 cm−1 modes develop a clear polarization dependence." (p. 5)

**Internal evidence.** The numbers match Table I (19, 40; 25 and 22 for ~61 and ~460 cm−1). Fig. 4d shows visible xx/yy differences at ~61, ~118 and ~460 cm−1. No uncertainties are given (P-3). The 458 nm data were taken on the HORIBA LabRAM, a different instrument from the 532 nm data (WITec), and the Methods do not describe its polarization optics, analyzer or polarization response (P-5, P-23). At 532 nm the near-isotropy of ~61 and ~460 cm−1 shows that the WITec setup does not add a large artificial contrast; no such check exists for the HORIBA data, where precisely these reference modes become anisotropic.

**Alternatives.** Polarization-dependent throughput of the second spectrometer (grating efficiency differs for the two polarizations and depends on wavelength); a different spot on the crystal; laser heating at an unstated power (P-19). Nothing in the paper excludes them.

**Standard practice.** When anisotropies are compared between instruments, each instrument's polarization response is calibrated, for example with an isotropic reference sample or a polarization scrambler (P-5).

**Strongest reading.** On the second setup at 458 nm the xx and yy intensities of these modes differ by the stated percentages; how much of this is the sample is not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Methods (spectral acquisition), Fig. 4d, Table I
- **Would settle it:** the same xx/yy measurement on an isotropic reference (or with a scrambler) on the HORIBA setup at 458 and 660 nm.

### E-02: Anisotropies at 532 nm

**Check.** Table I gives 95, 54, 65% for ~27, ~52, ~118 cm−1 and 5, 3% for ~61, ~460 cm−1; Fig. 4e and the 181-angle maps (Fig. 4a–c) show the large contrast for 27 and 118 cm−1 and the near-isotropic ~61 cm−1 band. No uncertainties are given; the 95% for the weak 27 cm−1 peak is bounded by how close its minimum is to the noise (Q-3). Fig. 1e's fitted 27 cm−1 curve shows a much smaller relative modulation, presumably because it is fitted to intensities without background subtraction while r uses background-subtracted spectra (Eq. 4); the paper does not say so (Q-2). The values are supported by the figures as measured on this setup.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-03: Anisotropy almost suppressed at 660 nm

**Claim (verbatim).** "Finally, at 660 nm, the directional response is almost entirely suppressed, and only a weak residual anisotropy (9%) of the ∼118 cm−1 mode remains (Fig. 4f, Tab. 1)." (p. 5)

**Internal evidence.** Table I reports a value at 660 nm only for the ~118 cm−1 mode; all other entries are "-". Fig. 4f shows a spectrum cut by a filter edge at roughly 70–100 cm−1, so the ~27, ~52 and ~61 cm−1 modes are not accessible, and the ~118 cm−1 peak sits on the rising edge. The ~290 and ~460 cm−1 bands, clear at 458 and 532 nm, are not visible above the noise at 660 nm. "The directional response" of the crystal is therefore measured through one mode, on a filter edge, in a noisy spectrum, on the second instrument (E-01).

**Alternatives.** Filter-edge transmission changing with polarization; reduced signal-to-noise that biases r toward zero; the instrument effects of E-01.

**Standard practice.** P-20: the low-wavenumber cut-off of each setup should be stated, and a conclusion about all modes should rest on modes that are measured.

**Strongest reading.** At 660 nm, on the second setup, the ~118 cm−1 mode shows a 9% xx/yy difference; no other mode could be evaluated.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4f, Table I
- **Would settle it:** 660 nm data with a low-wavenumber filter (as used at 532 nm) and adequate signal on the 290 and 460 cm−1 bands.

### E-04: Contrast peaks at 532 nm and nearly vanishes at 660 nm (H-3)

**Claim (verbatim).** "Multi-wavelength measurements (458, 532, 660 nm) show that resulting in-plane contrast peaks at 532 nm and nearly vanishes at 660 nm" (Abstract)

**Internal evidence.** For the one mode measured at all three wavelengths, the ~118 cm−1 mode, r = 40%, 65%, 9% (Table I): the contrast is indeed largest at 532 nm and smallest at 660 nm. For the SM modes, ~27 cm−1 is reported only at 532 nm and ~52 cm−1 at 458 and 532 nm. For ~61 and ~460 cm−1, the contrast is larger at 458 nm than at 532 nm, so "in-plane contrast" in general does not peak at 532 nm; the abstract's statement holds for the SM-related modes and the 118 cm−1 mode. The 532 nm point comes from one instrument and the 458/660 nm points from another, with no cross-calibration of polarization response (E-01), and the 660 nm point rests on a single mode on a filter edge (E-03). Single measurements, no uncertainties, one crystal (P-16).

**Literature.** No source was opened that reports the excitation dependence of Bi-2212 phonon anisotropy; [42] could not be opened [C-007].

**Alternatives.** Instrument and filter effects (E-01, E-03) could produce or enlarge the difference between 532 nm and the other two wavelengths; nothing excludes them.

**Standard practice.** An excitation-dependence claim normally uses one calibrated setup, or cross-calibrates two, and more than three energies (P-5, P-34).

**Strongest reading.** For the ~118 cm−1 mode, the measured xx/yy contrast is larger at 532 nm (first setup) than at 458 nm and much smaller at 660 nm (second setup); whether the difference is a property of the crystal alone is not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I, Fig. 4d–f, Methods
- **Would settle it:** all three wavelengths measured on one setup, or on two setups cross-calibrated with an isotropic reference, with uncertainties from repeated scans.

### E-05: Factors of ~5 and ~40

**Check.** From Eq. 4, Ixx/Iyy = (1 + r)/(1 − r). For r = 0.65, 1.65/0.35 = 4.7; for r = 0.95, 1.95/0.05 = 39. Both agree with ~5 and ~40.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-06: Tensor ratios 1.5, 2.2, 1.1

**Check.** With Ixx/Iyy = |Raa/Rbb|² in parallel geometry, |Raa/Rbb| = sqrt((1 + r)/(1 − r)): r = 0.40 gives 1.53, r = 0.65 gives 2.17, r = 0.09 gives 1.10. All three agree. They inherit the instrument caveats of E-01 and E-03, and they treat the intensity ratio as a pure tensor ratio, without correction for the different absorption and reflection of light polarized along a and b (P-35).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-07: ~52 cm−1 shoulder on an isotropic ~61 cm−1 peak

**Check.** Fig. 4b shows a weaker shoulder near 52 cm−1 following the 27 cm−1 angular pattern and a stronger ~61 cm−1 band with little angular variation; Table I gives 5% for ~61 cm−1 at 532 nm.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group E summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-03, E-04, E-06 (Group F; D-06)
- Registry changes made in this phase: none
