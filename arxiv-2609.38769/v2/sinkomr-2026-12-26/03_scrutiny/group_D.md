# Phase 3: Group D, Noise and NEP

### D-01: Lowest-load spectra consistent with GR noise

**Check.** Fig. 4 shows a flat spectrum from about 1 Hz with a roll-off near 1-2 kHz, as quasiparticle-number noise would give. It is one detector, and 'consistent with' is all that is claimed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Summary:** One representative KID shows a flat spectrum with a lifetime roll-off.

### D-02: White noise rises with temperature

**Check.** Fig. 4 shows this for 4.2, 210, 376 and 600 fW. The text calls these fractional-frequency spectra while the axis is NEP, which does not affect the claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** Visible directly in Fig. 4.

### D-03: No TLS or 1/f contribution

**Claim (verbatim).** "two-level-system noise, which typically has a 1/ (f ) spectrum [11], or 1/f noise from the readout chain, does not substantively contribute to the measured detector noise at 250 mK." (Sec. IV B, p. 5)

**Internal evidence.** The representative KID is flat from about 1 Hz. The population is measured at 10 Hz only. The same section says 10 Hz was chosen 'to avoid low-frequency excess noise from the readout chain', which sits uneasily with the absence of 1/f readout noise.

**Literature.** HD25 finds a TLS power law dominating at low load in its devices [C-001]. Reference [11] is titled as a paper on the equivalence of temperature and pair-breaking response [C-008]; it could not be opened, and the title does not suggest it supports the TLS spectral shape.

**Alternatives.** TLS noise below the white level at 10 Hz in this KID but larger in others.

**Standard practice.** Quadrature or population spectra (P-3).

**Strongest reading.** In the representative KID, neither TLS nor 1/f noise dominates above about 1 Hz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; paper: Sec. IV B
- **Would settle it:** Stacked spectra of the population at several loadings.
- **Summary:** Shown for one KID; the population spectra are not shown and the text mentions low-frequency readout excess.

### D-04: Transition from GR floor to photon scaling

**Claim (verbatim).** "Under increasing blackbody loading, the measured noise transitions from a thermal generation-recombination-dominated floor to photon-noise-limited scaling" (Abstract)

**Internal evidence.** I read the ten medians from Fig. 5 and compared them with sqrt(K^2 + 2 h nu P (1.17)/0.67), K = 1.1e-17, nu = 0.81 THz. Measured over model is 0.97-1.02 at all ten loads. NEP goes from 1.12e-17 to 6.05e-17 W/sqrt(Hz), and at the top three loads follows P^1/2.

**Literature.** This is the behaviour reported for Al detectors under a photon flux [C-004] and in HD25 [C-001].

**Alternatives.** Readout noise would not follow P^1/2 through the measured responsivity; TLS would not scale this way.

**Standard practice.** An amplitude-quadrature check would add independence (P-3); optional here.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Summary:** The medians follow floor plus photon term within about 3%.

### D-05: Majority photon-limited by about 400 fW

**Claim (verbatim).** "with the majority of detectors achieving photon-noise limited operation by approximately 400 fW incident power" (Abstract)

**Internal evidence.** At 3.69e-13 W the median is 2.90e-17; (1.1/2.90)^2 = 0.14 of the noise power is the floor. Equality of floor and photon power falls near 65 fW, so 'by approximately 400 fW' is conservative. 'Photon-noise limited' is not defined and no count of detectors meeting it is given; the spread in Fig. 5 is narrow enough that a majority is safe.

**Literature.** Not applicable.

**Alternatives.** A few detectors with high floors may not be photon limited; this does not affect 'majority'.

**Standard practice.** Give the criterion and the count (P-11).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Summary:** At 369 fW the detector floor is only about 14% of the median noise power.

### D-06: Median detector NEP

**Claim (verbatim).** "with a median detector noise limited NEP of N EPdet = 1.1 × 10−17 W Hz." (Abstract)

**Internal evidence.** The median at 6.44 fW reads 1.12e-17, which includes about 10% photon power, so the floor is close to 1.1e-17. The unit should be W/sqrt(Hz) (the body has it right; the abstract prints W sqrt(Hz)). It is a fit to medians referred to incident power at 10 Hz, without uncertainty or population spread.

**Literature.** Value differs from the single-pixel figure quoted elsewhere (see F-01).

**Alternatives.** The absolute value scales with the computed incident power (C-05).

**Standard practice.** Uncertainty and spread (P-2, P-7).

**Strongest reading.** As written, with the unit corrected.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; paper: Sec. IV B
- **Summary:** Reproduced from the lowest-load median; the unit is misprinted and no uncertainty or spread is given.

### D-07: Detector share of noise at flight loading

**Claim (verbatim).** "At expected flight loadings (∼ 200 fW), detector noise contributes ≈ 15% of the total noise." (Sec. IV B, p. 6; also Sec. VI)

**Internal evidence.** Median NEP at 206 fW is 2.28e-17. Floor share of power is (1.1/2.28)^2 = 0.23. Photon-only NEP is 1.97e-17, and 2.28/1.97 = 1.16, so '15%' is the excess in amplitude over photon noise alone. The paper does not say which it means.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Define the quantity (P-6).

**Strongest reading.** Detector noise raises the NEP by about 15% over photon noise at 200 fW; it is about 23% of the noise power.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5; paper: Sec. IV B
- **Would settle it:** State the definition.
- **Summary:** 15% is the increase in noise amplitude; the detector share of noise power is about 23%.

### D-08: Detectors meet the LW requirement

**Claim (verbatim).** "At flight-like loading, nearly all of the characterized detectors show photon-limited scaling and satisfy the TIM long-wavelength sensitivity requirement." (Sec. V, p. 6)

**Internal evidence.** No number, loading or reference plane is given for the requirement. The LW Limit line in Fig. 5 reads 1.54e-17 W/sqrt(Hz). The median total NEP is 1.79e-17 at 103 fW and 2.28e-17 at 206 fW, above that line; only the detector floor (1.1e-17) is below it. Photon noise alone at 206 fW (1.97e-17) exceeds the line, so at flight loading it can only be a detector-noise allowance, which the paper does not say. Read that way, the lowest-load distribution, where detector noise dominates, lies almost entirely below the line, with a tail to about 2e-17. The caption, however, places the specification on the 1.10e-17 floor line (D-10); at that value only about half of the detectors would pass. 'Nearly all' is not counted.

**Literature.** The group's 2019 TIM overview requires detector noise to be sub-dominant to photon noise and reports prototypes outperforming that specification; no requirement value was found in its text [C-010].

**Alternatives.** If the plotted 1.54e-17 is the detector-noise requirement, the claim is probably right.

**Standard practice.** State the requirement and the fraction passing (P-10, P-11).

**Strongest reading.** The median detector noise floor lies below the plotted LW line, and at about 200 fW the median detector is photon dominated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; paper: Sec. V; C-010
- **Would settle it:** The requirement's value and definition, and the fraction of all yielded KIDs that meet it.
- **Summary:** The text states no requirement and no count; the plotted line and the caption disagree, and only the plotted value would let nearly all detectors pass.

### D-09: Sensitivity sufficient for science

**Claim (verbatim).** "∼ 15% contribution of the detector noise, which will be sufficient for TIM’s key scientific objectives [2]." (Sec. VI, p. 6)

**Internal evidence.** No propagation from detector noise to forecast significance is given in this paper.

**Literature.** The forecast, read as its arXiv preprint, states that TIM KID noise is subdominant to the telescope emission contribution and assumes a median LW NEI [C-011]. No detector-noise threshold was found in it.

**Alternatives.** Not applicable.

**Standard practice.** Show the margin against the assumed NEI (P-10).

**Strongest reading.** The forecast assumes subdominant detector noise, and a 15% amplitude increase on photon noise is modest.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-011
- **Would settle it:** Convert the measured NEP at flight loading to NEI and compare with the forecast's value.
- **Summary:** The cited forecast assumes detector noise is subdominant; it states no 15% tolerance in the passages read.

### D-10: Caption position of the LW line

**Claim (verbatim).** "the dashed black line (sitting on top of the maroon dash-dot line) is the LW science spec." (Fig. 5 caption, p. 7)

**Internal evidence.** Read from a 400 dpi render: the dashed line is at 1.54e-17 and the maroon floor line at 1.10e-17, a factor 1.4 apart. They do not overlap. This matters for reading D-08: the requirement value cannot be taken from the caption and the plot together.

**Literature.** Not applicable.

**Alternatives.** The caption may describe an earlier version of the plot.

**Standard practice.** P-6.

**Strongest reading.** One of caption or line is wrong.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Would settle it:** Give the LW value in the text.
- **Summary:** The dashed LW line is plotted at about 1.54e-17, well above the 1.10e-17 floor line.

### D-11: Sensitivity result independent of thermal model

**Check.** NEP_inc comes from Sxx and dx/dP fitted to optical data (Eqs. 4, 7, 9); Eqs. 1-2 do not enter.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 9
- **Summary:** Eq. 9 uses only Sxx and the optical responsivity.

### D-12: Lifetime correction negligible

**Check.** A roll-off near 1 kHz or above means a lifetime of order 100 microseconds, so 2*pi*10 Hz*tau is about 6e-3 and the factor in Eq. 9 differs from 1 by about 2e-5.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** Roll-off is near a kilohertz or above, the NEP is quoted at 10 Hz.

## Group D summary

- Verdicts: 7 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04, D-08
- Registry changes made in this phase: none
