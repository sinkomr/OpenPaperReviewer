# Phase 3: Group B, Timing components and photon-number assignment

### B-01: EMG mixture describes the histograms

**Claim (verbatim).** "The TOA histograms are described by sums of exponentially modified Gaussian (EMG) components" (Abstract; Sec. IV, Fig. 2)

**Internal evidence.** Fig. 2 shows six histograms with the summed curves following the peaks and tails. The EMG formula of Eq. (2) is the standard one. No residuals or reduced chi-square are given; in the lowest-power A panel the curve misses some points, and in the top B panel the constant background sits above the pre-pulse data.

**Literature.** An EMG sum weighted by photon-number probabilities is used for SNSPD arrival times [C-001].

**Alternatives.** Several parameter sets can fit overlapping, weakly structured data; this affects the labels (B-02, B-03) more than the descriptive claim.

**Standard practice.** Residuals and stated constraints (P-7, P-15) would strengthen it; the claim as descriptive does not need them.

**Strongest reading.** The histograms shown are well described by EMG mixtures.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; C-001
- **Summary:** The red mixture curves follow the three displayed histograms per device; no residuals or goodness of fit are given.

### B-02: components assigned to n = 8

**Claim (verbatim).** "the wider device exhibiting components assigned to photon numbers up to n = 8." (Abstract; Sec. IV, Fig. 2b; Sec. VI)

**Internal evidence.** Fig. 2b shows a regular sequence of peaks, and lower powers move weight to later ones, which supports ordering by photon number. The labelling is said to use temporal order and power dependence of the areas (Sec. III). The fits to show it are in the unavailable supplement, and the annotated ⟨n⟩ values are not proportional to P (B-03). With ⟨n⟩ = 8.96 a Poisson source gives n ≥ 8 with probability 0.67, so if the top component is the earliest possible one it contains '8 or more', not 8.

**Literature.** The reference analysis weights EMG components by Poisson probabilities for coherent light [C-001].

**Alternatives.** Labels shifted by one or more, or a top component pooling all higher n, would give a similar-looking sequence. A position-dependent response under a focused spot could also contribute structure; the power dependence argues against it being the whole effect.

**Standard practice.** Photon-number labels are normally anchored by the scaling of µ with attenuation, or by detector tomography (P-16).

**Strongest reading.** Device B shows eight ordered timing components that shift weight to earlier times as power rises; that the k-th is exactly k photons is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-03
- **Basis:** paper: Fig. 2; Sec. III; C-001
- **Would settle it:** A power series with calibrated attenuation in which one global µ proportional to P, one set of timing parameters and Poisson weights (top bin n ≥ Nmax) fit all histograms.
- **Summary:** Eight timing components are visible in Device B; their photon-number labels rest on a Poisson analysis that the displayed numbers do not support.

### B-03: areas follow the conditional Poisson law

**Claim (verbatim).** "Their normalized areas follow the conditional Poisson description expected for coherent-state illumination, supporting the assignment of the resolved timing components to photon-number classes." (Sec. IV, Fig. 2)

**Internal evidence.** Two checks, both from Fig. 2. (i) For coherent light the mean is proportional to power. ⟨n⟩/P is 4.71, 1.58, 1.78 per µW for A (0.21, 1.70, 5.11 µW) and 3.84, 4.43, 5.21 per µW for B. (ii) The reviewer traced the coloured envelopes of the Fig. 2a image and fitted EMGs (rms under 1 px; fitted τ of 495 ps for n=1 and 31 ps for n=5 agree with the text's 490 and about 34 ps). Observed area fractions against conditional Poisson over n=1-5: at ⟨n⟩=2.68, n=1 to 5 are 0, 0.57, 0.23, 0.19, 0.02 against 0.21, 0.28, 0.25, 0.17, 0.09; no n=1 component is drawn. The other consecutive ratios at that power (n3/n2 = 0.39, n4/n3 = 0.83, n5/n4 = 0.09) rise and then fall, whereas Poisson ratios ⟨n⟩/(k+1) only fall (0.89, 0.67, 0.54 at 2.68), so no choice of mean or shift of labels fits them. In all three rows the sum of the traced fills matches the drawn total-fit curve to about 2 % (2-3 px), so the fills share one scale. At ⟨n⟩=9.08, n5/n4 is 0.94 against 1.8 (about 30 if the top bin holds all n ≥ 5). At ⟨n⟩=0.99, n1/n2 is 1.08 against 2.0.

**Literature.** Poisson weighting is the expected law for coherent light [C-001].

**Alternatives.** Photon-number-dependent click efficiency could change the weights, but then they are not conditional Poisson; it also cannot give an n=1 component at 0.21 µW and none at 1.70 µW with the fitted n=2 to n=1 ratio. A per-component rescaling of the drawing is excluded by the match to the total-fit curve.

**Standard practice.** A global fit with µ proportional to P (P-16). Device B's log axis has no ticks, so only A's areas were checked.

**Strongest reading.** Weight moves to earlier components as power rises, qualitatively as expected. A quantitative Poisson law is not shown, and the displayed Device A numbers are inconsistent with it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a component areas; paper: Fig. 2 annotations; C-001
- **Would settle it:** The supplementary Poisson fits with residuals, the fitted areas as a table, and ⟨n⟩ plotted against calibrated power.
- **Summary:** Component areas traced from Fig. 2a disagree with Poisson weights at the annotated means, and those means are not proportional to optical power.

### B-04: ⟨n⟩ rises with power

**Check.** Fig. 2 gives 0.99, 2.68, 9.08 (A) and 3.07, 7.08, 8.96 (B) in order of power. The sentence claims only an increase.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The annotated means increase monotonically with power in both devices; their non-proportionality is treated in B-03.

### B-05: incident power annotation

**Claim (verbatim).** "The annotations give the incident optical power P and the fitted Poisson mean ⟨n⟩fit" (Fig. 2 caption)

**Internal evidence.** E = hc/λ = 3.86×10^-19 J at 515 nm. N = P/(f E) = 0.21×10^-6 W / (10^5 s^-1 × 3.86×10^-19 J) = 5.4×10^6 photons per pulse, against ⟨n⟩ = 0.99. At 5.11 µW it is 1.3×10^8 against 9.08. For P to be the power on the device the overall detection probability per photon would need to be about 2×10^-7 (0.7×10^-7 at the top power).

**Literature.** None needed.

**Alternatives.** P is probably measured before attenuators or elsewhere upstream; the paper does not say, and 'incident' reads as at the detector.

**Standard practice.** Power at the detector plane or a stated transmission (P-4).

**Strongest reading.** P is a relative drive level; it is not shown to be the power incident on the strip.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2; Sec. II
- **Would settle it:** State the plane at which P is measured and the attenuation and coupling to the strip.
- **Summary:** At 100 kHz, 0.21 µW is 5×10^6 photons per pulse against a fitted mean near 1; the point where power is measured is not stated.

### B-06: parameters stable across power

**Claim (verbatim).** "For a given photon-number component, the fitted timing parameters remain broadly stable over the optical-power range in which the corresponding component is well populated." (Sec. IV)

**Internal evidence.** Figs. 3-5 show averages over power. Peak positions in Fig. 2a appear to move between powers (the n=4 peak sits near 75.31 ns at 5.11 µW and 75.35 ns at 1.70 µW, read ±0.01 ns), which may or may not fall within 'broadly stable'. The error bars of Device B µ1 (about ±0.27 ns) are comparable to the n=1 to 2 spacing if they are the power spread.

**Literature.** None.

**Alternatives.** Parameters could be shared by construction in a global fit, which the paper does not say.

**Standard practice.** Power-resolved parameters (P-7).

**Strongest reading.** Cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV
- **Would settle it:** Plot µn, σn, τn against power for each n.
- **Summary:** No parameter-versus-power data are shown.

### B-07: no new peaks at high power

**Check.** In Fig. 2 the top traces show no component earlier than n5 (A) or n8 (B). Only three powers are displayed and the maximum explored is not stated, so the statement rests partly on data not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Summary:** The highest powers shown have the same earliest peak as the middle powers; only three powers per device are displayed.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-03
- Registry changes made in this phase: none
