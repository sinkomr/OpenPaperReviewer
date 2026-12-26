# Phase 3: group E, Spectroscopy and mapping

### E-01: CO detection

**Claim (verbatim).** "Highlights include the detection of CO emission line in the galaxy NGC253" (Abstract, p.1; Fig. 11)

**Internal evidence.** Fig. 11: 12.8 ± 1.4 K at 230.0 GHz (9σ); the redshifted line is near 230.35 GHz, within a channel. Other channels serve as a null and are consistent with zero.

**Literature.** CO(2-1) of the NGC 253 nucleus is bright [C-001, C-002]. The companion says this is one double-position-switch observation with error bars from scatter between on-off segments, dominated by residual drift [C-003].

**Alternatives.** A single bad channel or switching residual could mimic one point; the coincidence with a known bright line makes this unlikely. A repeat or a second pixel would exclude it. The amplitude is judged in E-02.

**Standard practice.** Integration time and a repeat observation would be good to have. (P-6, P-18)

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Abstract, p.1; Fig. 11
- **Summary:** One channel at the CO(2-1) frequency stands about 9 error bars above zero and about 25 others are consistent with zero.

### E-02: spectrum amplitude

**Claim (verbatim).** "Example preliminary spectrum of starburst galaxy NGC 253 observed by the central pixel." (Fig. 11 and caption, p.13)

**Internal evidence.** Channel width in velocity is c/R = 1500 km/s for R = 200. A channel mean of 12.8 K needs I = 12.8 × 1500 = 19,000 K km/s (top-hat of that width; a Lorentzian needs more).

**Literature.** SMA CO(2-1) of the centre gives 1.0e3 K km/s at 20 arcsec, and the brightest positions at about 1 arcsec reach 5-6.5e3 K km/s [C-001]. The single-dish JCMT value in a 23 arcsec beam is 1060 K km/s ±10% [C-002]. The SMA recovers 79% of the single-dish flux [C-001]; even scaling the 6.5e3 peak by 1/0.79 (8.2e3, generous because the missing flux is extended) leaves a factor 2.3 (1.6 at R = 300). SuMAC’s beam is about 8 arcsec, so I should lie between these: a channel mean of 0.7-4 K, taking 1.0-6.5e3. Even the 1 arcsec peak is 3 times short (2 times if R were 300).

**Alternatives.** Continuum is removed or near zero in other channels. A quoted line-peak temperature (rescaled by an assumed line width) would explain it but is not stated. A missing beam-dilution correction in the planet gains (D-01) would give an excess of this order (hypothesis).

**Standard practice.** State units, channel width and integration time, and compare with single-dish values (P-26). "Preliminary" does not say the scale is uncertain by this much. (P-11, P-26)

**Scope.** The caption quotes no number; the quantity judged is the plotted T_b of Fig. 11 (companion: 12.8 ± 1.3 K [C-003]).

**Strongest reading.** A line is present; the temperature scale as plotted is not credible as a channel brightness temperature.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 11; C-001; C-002; C-003
- **Would settle it:** Integrated line intensity from SuMAC compared with a single-dish spectrum convolved to the same beam.
- **Summary:** 12.8 K over an R ∼ 200 channel needs about 3 times the highest integrated CO reported at the nucleus’s brightest 1 arcsec positions (2.3 allowing for missed flux).

### E-03: earlier CO observations

**Claim (verbatim).** "previously detected by instruments such as IRAM and JCMT—which reveals active star formation and outflow structures in its core.17" (Sec. 4.2.1, p.11)

**Internal evidence.** Imported statement.

**Literature.** Ref 17 reports JCMT and IRAM CO observations of the nucleus [C-002]. The abstract and the parts of the text read do not mention an outflow. In Phase 7 a fetch tool searching the whole article page reported no outflow mention; the article was not read in full directly, so the verdict is unchanged.

**Alternatives.** Not applicable.

**Standard practice.** Cite a source for the outflow.

**Strongest reading.** IRAM and JCMT detected CO there.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-002
- **Would settle it:** The full text of ref 17.
- **Summary:** The earlier detections are confirmed; the outflow statement was not found in the part of ref 17 that was read.

### E-04: Orion KL maps

**Claim (verbatim).** "mapping the Orion KL region" (Abstract, p.1; Fig. 12)

**Internal evidence.** Fig. 12 shows four channel maps from devE with the main peak and a southern source coincident with 850 µm contours.

**Literature.** Contours are from JCMT SCUBA-2.

**Alternatives.** Scan artefacts would not follow the independent contours.

**Standard practice.** Noise level and beam per map would be good to have.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Abstract, p.1; Fig. 12
- **Summary:** Maps in four channels show the KL peak and southern source.

### E-05: mapped area

**Check.** Fig. 12 declination ticks run from -5°21′ to -5°25′, at least 4 arcminutes, with beams of 5-10 arcsec. "6″ × 6″" is presumably 6′ × 6′ (inference).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 12
- **Would settle it:** The scan parameters.
- **Summary:** Fig. 12 spans several arcminutes, so arcseconds is a unit error.

### E-06: 230 GHz excess from CO

**Claim (verbatim).** "the region appears particularly bright in the 230 GHz channel, where significant CO(J = 2 → 1) emission has been detected.18" (Sec. 4.2.1, p.12)

**Internal evidence.** The 230.02 GHz panel has a larger bright core than the 199, 250 and 293 GHz panels. No line-free neighbouring channels (228, 232 GHz) or per-channel calibration errors are shown.

**Literature.** Ref 18 uses SMA CO(2-1) imaging of the Orion KL outflow [C-006] (abstract read).

**Alternatives.** Channel-to-channel gain error or a broader beam; continuum interpolation from adjacent channels would separate them.

**Standard practice.** Show a continuum-subtracted 230 GHz map. (P-4, P-9)

**Strongest reading.** The 230 GHz channel is brighter, consistent with CO.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 12; C-006
- **Would settle it:** Line map after subtracting adjacent channels.
- **Summary:** The 230 GHz map is visibly brighter; how much of the excess is CO is not quantified.

### E-07: morphological agreement

**Check.** In all four panels the bright KL source and the southern source lie on the 850 µm contour peaks.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Peaks coincide with the contour maxima.

### E-08: LIM scans

**Claim (verbatim).** "and preliminary line intensity mapping scans." (Abstract, p.1; Sec. 5)

**Internal evidence.** Sec. 3.2 and Sec. 5 describe azimuth scans centred on galaxy clusters; no map, spectrum or noise result is shown.

**Literature.** Ref 9 was not found.

**Alternatives.** Not applicable.

**Standard practice.** One figure or a number would support the highlight.

**Strongest reading.** Such scans are reported to have been made.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Abstract, p.1; Sec. 5
- **Would settle it:** A time-stream or noise spectrum from a LIM scan.
- **Summary:** No LIM data appear in this paper; the companion was not found.

## Group E summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 2 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
