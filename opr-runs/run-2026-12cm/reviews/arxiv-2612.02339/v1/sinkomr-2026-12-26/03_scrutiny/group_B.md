# 03 Scrutiny, group B: Samples, imaging and analysis

### B-01: Same nanotubes tracked directly

**Claim (verbatim).** "Here we track nanotubes of the same product directly" (Abstract)

**Internal evidence.** The product is named (p. 5). Longer tubes appear as elongated objects (Fig. 2a inset). For shorter tubes no image, spectrum or emission check is shown. Methods (p. 5) state a "605/70 nm bandpass filter … for short nanotubes and a 700 long pass filter … for long nanotubes". A 605/70 filter passes about 570-640 nm.

**Literature.** Ref. 1 Extended Data Fig. 1b shows E11 emission of these dispersions near 985 nm, and its tracking used a 900 nm long pass [C-001]. The paper's own mention of 30% quantum efficiency at 900 nm suggests near-infrared detection was intended.

**Alternatives.** (1) Filters swapped or misreported. (2) Resonance Raman light (the G band at 561 nm excitation falls near 616 nm). (3) Out-of-band leakage of E11 through the filter. (4) Luminescent or scattering impurities and aggregates. Nothing in the paper separates these; I could not open the filter's datasheet.

**Standard practice.** The imaged signal is identified by spectrum, filter check or a blank (P-21).

**Strongest reading.** Particles in a dispersion of this product, diffusing like micrometre rods, were tracked; D of about 2.45 µm²/s fits a 1 µm rod (bulk estimate kT(ln p+0.31)/(3πηL) ≈ 2.8 µm²/s for p ≈ 300-500). That they are the emitting (6,5) tubes is not shown for the shorter sample.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 5 Imaging; C-001
- **Would settle it:** An emission spectrum of the tracked objects, or the corrected filter set with a dye-free blank.
- **Summary:** The stated 605/70 nm filter excludes (6,5) emission, so the signal tracked for shorter tubes is unidentified.

### B-02: Two size classes

**Check.** Longer lengths come from ellipse fits (p. 6). The 1 µm figure is indirect (see F-05), and its D is consistent with a rod of that order. At 100 ms a 1 µm tube rotates by more than a radian, so blur is expected.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 5-7
- **Summary:** Longer lengths are fitted from images; 1 µm is consistent with the measured D.

### B-03: Two-point slope

**Check.** MSD = 4Dt + 4σ² − (4/3)DΔt (p. 5), so differences between lags cancel both terms; Savin and Doyle separate static and dynamic errors [C-007], and Michalet gives the same form [C-008].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-007; C-008
- **Summary:** Both errors add a lag-independent offset for Brownian motion.

### B-04: Two points near optimal

**Check.** σ²/DΔt = 0.12²/(2.45 × 0.1) = 0.059, and ref. 8 states the two-point rule for x ≪ 1 [C-008].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-008; paper: p. 6
- **Summary:** 0.0144/(2.45 × 0.1) = 0.059; the cited rule holds for x much below 1.

### B-05: Excitation intensity scale

**Claim (verbatim).** "Output powers of 10, 20, 50, 80, 100, 150 and 200 mW thus correspond to 0.25, 0.51, 1.3, 2.0, 2.5, 3.8 and 5.1 kW cm-2." (p. 5)

**Internal evidence.** P·0.5/(π(25 µm)²) reproduces the listed values (200 mW: 5.09 kW/cm²). The 50% transmission is an estimate with no measurement.

**Literature.** Ref. 1 reports laser power in µW [C-001]; the paper (p. 6) converts it to intensity as P/(πw²), which for a Gaussian focus is half the peak, about the mean intensity weighted by the focal volume. The tracking side should be on the same kind of average.

**Alternatives.** For a Gaussian of FWHM F, the peak is 4 ln2·P/(πF²) = 0.69 of the quoted value, since a disc of diameter F holds only half the power. Averaged over a 50 µm square it is 0.45 of the quoted value. At 200 mW: peak 3.5, field mean 2.3 kW/cm². Tracked tubes lie between these, weighted to the brighter centre.

**Standard practice.** Intensity at the particle from a measured sample-plane power and beam profile (P-4, P-22).

**Strongest reading.** The values are a nominal power density. The ratios between settings are right; the intensity at the tubes is about 0.45-0.69 of nominal if 50% transmission holds, and the transmission itself is unmeasured (80% would raise all values by 1.6).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 5 Excitation intensity; C-001
- **Would settle it:** Measured power at the sample and the local intensity at each track.
- **Summary:** Power over the FWHM disc is 1.45 times the Gaussian peak and about 2.2 times the field average, if the assumed 50% transmission holds.

### B-06: Exclusion of tracks

**Claim (verbatim).** "Trajectories whose MSD over the first three lags had a log–log slope below 1 or more than 1.4 were excluded as mislinked or immobile; the fraction excluded at each intensity was approximately 23%." (p. 6)

**Internal evidence.** Asserted. The window is narrow: the offset itself puts the expected slope near 1.2.

**Literature.** None cited.

**Alternatives.** I simulated 20,000 Brownian tracks (D = 2.45, σ = 0.12, Δt = 0.1 s, blur): the same window removes 27% at 25 frames, 10% at 50, 2% at 100. The removed fraction depends on track length, which the paper does not give, so the excluded tracks need not be mislinked or immobile. A true 8% drop in D still appears as 7-8% after the cut.

**Standard practice.** Results shown with and without the cut (P-9, P-18); not done.

**Strongest reading.** A symmetric quality cut that removes mostly noisy tracks and is unlikely to create the null.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6 Tracking
- **Would settle it:** Report s without the slope cut.
- **Summary:** A 23% cut is comparable with what noise alone removes from short tracks; it would not hide an 8% slowing.

### B-07: Heating is small

**Check.** Water viscosity changes about 2.4% per kelvin near 22 °C (textbook value), so D changes about 2.7% per kelvin and 0.3 K over 2.5 kW/cm² is 0.3%. The thermocouples sit on the glass, not in the spot, and the rise is near their 0.2 °C fluctuation; direct absorption by water at 561 nm is far too weak to matter.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 6 Temperature
- **Summary:** 0.3 °C at 2.5 kW/cm² gives about 0.3% per kW/cm² through water viscosity.

### B-08: Data deposit

**Claim (verbatim).** "Raw data are at 10.5281/zenodo.24654164." (Data availability)

**Internal evidence.** Asserted.

**Literature.** Not applicable.

**Alternatives.** An embargoed or not yet published deposit would explain it.

**Standard practice.** A resolving repository identifier (P-1).

**Strongest reading.** A deposit may be intended. At the review date doi.org returned "handle not found" for 10.5281/zenodo.24654164 and Zenodo answered "The persistent identifier is not registered".

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Data availability (DOI queried at doi.org and zenodo.org, 2026-12-26)
- **Would settle it:** A published deposit at a resolving DOI.
- **Summary:** The DOI was not registered on 2026-12-26.

## Group B summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-05
- Registry changes made in this phase: none
