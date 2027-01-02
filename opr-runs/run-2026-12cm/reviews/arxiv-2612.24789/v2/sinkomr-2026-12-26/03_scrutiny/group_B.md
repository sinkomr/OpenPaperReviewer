# Phase 3: Group B: Matter-wave refocusing

### B-01: Harmonic quarter-period mapping

**Check.** Textbook result. Recomputed Eq. (1) for 171Yb, ωz = 2π×8 kHz, ωLS = 2π×1.33 kHz, n̄ = 0.9: sqrt(ħωz/2m) = 3.06 mm/s, divided by ωLS = 8357 s⁻¹ gives 0.366 µm, times sqrt(2.8) = 0.61 µm, matching the quoted ≈0.6 µm. Gravity shifts the focus by g/ωLS² ≈ 0.14 µm, which sheet alignment absorbs.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (1)
- **Summary:** Eq. (1) reproduces the quoted spread.

### B-02: Calculated 88 % and 92 % central-layer fractions

**Claim (verbatim).** "For a well-aligned sheet, the calculated fraction of atoms in the central layer increases from about 30 % [Fig. 2(a)] to about 88 % after the first round and 92 % after the second, the most that the position spread allows." (Sec. II)

**Internal evidence.** The simulation is described in SI S.III A: thermal wave packets in a Gaussian sheet, per-layer losses of 8, 9 and 25 %. The SI says these are on-axis values, "lower away from the axis", and that a 0.5 µm vertical offset lowers both to about 82 %. A Gaussian estimate of the central-layer loss, P(|z| > 1.1 µm) for σ = 0.62 µm, is 7.6 %, matching the 8 %.

**Literature.** No outside source is needed.

**Alternatives.** The cloud is extended horizontally (sheet waist 50 µm), so the ensemble value is below the on-axis value.

**Standard practice.** A simulation compared with data should average over the measured cloud size (P-11).

**Strongest reading.** On the sheet axis with perfect centring, the model gives 92 %. That is an upper value for the real cloud, not its expected value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI S.III A
- **Would settle it:** The same simulation averaged over the measured cloud profile.
- **Summary:** The 92 % is an on-axis, centred value; the main text does not say on-axis.

### B-03: Refocusing retains atoms from other layers

**Claim (verbatim).** "This process retains the atoms initially captured in the undesired layers." (Sec. I)

**Internal evidence.** No atom number is reported. The evidence is Fig. 2(a,c). The paper's drawn fit, read from the vector curves, gives a central-layer area (amplitude times width) 1.4 times larger after refocusing and a total area 0.50 of that before. Refits of the digitized markers give 1.7 to 1.85 and 0.60 to 0.92 with a fitted offset, and about 1.0 and 0.42 with zero offset. Moving every atom from a 32 % central start to a 90 % end would need about 2.8.

**Literature.** The same group reports about 30 % atom loss for ground-state clock sideband cooling in 2D, partly by leakage to 3P2 [C-001]. At least one cooling round, and possibly two, lies between the two images.

**Alternatives.** Absorption signal may not scale with atom number between a dense and a dilute cloud, and the paper's fit may use a wider column than the figure shows. The loss may come from cooling rather than from refocusing.

**Standard practice.** A scheme offered as better than slicing should state atom number before and after (P-14).

**Strongest reading.** Refocusing moves atoms from outer layers into the central one instead of removing them by design; the fraction of loaded atoms that ends up there is not measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a,c); SI S.III B; C-001
- **Would settle it:** Calibrated atom number before the first round and after each round, for the whole cloud and the central layer.
- **Summary:** No atom number is given; Fig. 2 profiles are compatible with substantial loss during preparation.

### B-04: Measured 95 % central-layer fraction

**Claim (verbatim).** "Bootstrapping of this fit over the experimental repetitions places 95+5−6 % of the atoms in the central layer, in agreement with the calculated 92 %" (Sec. II)

**Internal evidence.** SI S.III B drops layers whose amplitude is below 3 standard errors before forming the fraction. The drawn fit in Fig. 2(c) keeps two layers (amplitudes 5.38 and 0.58 OD), a fraction of 0.90; in Fig. 2(a) it gives 0.32. Refits of the digitized profile with all five layers give 0.81 to 0.83 (offset fitted, non-negative), 0.84 to 0.99 (signed amplitudes) and 0.75 (zero offset). The kept neighbor sits near the threshold, and dropping it gives 1.00; the bootstrap mean of 0.95 probably mixes both cases (inference).

**Literature.** No outside source is needed.

**Alternatives.** The outer amplitudes may be noise, or real populations.

**Standard practice.** Sub-threshold layers should be quoted with errors or an upper limit, not set to zero (P-8, P-13).

**Strongest reading.** Most atoms are in the central layer, roughly 0.8 to 1, against about one third before. This is consistent with 92 % but does not pin the fraction to 0.89 to 1. The cut is stated in the SI, and the single dominant layer (B-05) does not depend on it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI S.III B; Fig. 2(c)
- **Would settle it:** The bootstrap with no amplitude cut, from the raw 100 images.
- **Summary:** The error bar omits the effect of the amplitude cut; the fraction is roughly 0.8 to 1.

### B-05: Atoms recaptured into a single plane

**Check.** Fig. 2(c) shows one dominant plane, against several comparable planes in Fig. 2(a), and Fig. S3(b) shows the gain peaking at T/4. Outer layers are not excluded at the 10 to 20 % level (B-04), and atom loss is B-03; neither changes that a single dominant plane is formed.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(a,c), Fig. S3
- **Summary:** One dominant plane appears at the quarter period.

### B-06: Optimum at 188 µs

**Check.** Fig. S3(b) reads 70, 83, 95, 69 and 77 % across the scanned times, peaking at T/4. The absolute values share the cut of B-04, and the trend is visible in the profiles.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S3(b)
- **Summary:** Peak at the expected quarter period.

### B-07: Sheet trap frequency

**Check.** Fig. S2(b) shows the width oscillating at twice the fitted frequency. Recomputed T/4 = 1/(4×1330 Hz) = 188 µs; the calculated 1.29 kHz agrees to 3 %.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S2(b)
- **Summary:** Measured breathing oscillation, consistent with calculation.

### B-08: 1.35 s preparation

**Check.** Fig. 2(e) and Fig. S1 give the sequence; the two rounds are 336 and 346 ms.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(e), Fig. S1
- **Summary:** Matches the timing diagram.

## Group B summary

- Verdicts: 5 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-05
- Registry changes made in this phase: none
