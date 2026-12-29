# Group D: Microwave-only imaging

### D-01: Microwave-only herringbone image

**Claim (verbatim).** "With the DC bias line disconnected, the microwave response alone images the Au(111) herringbone reconstruction" (Abstract; Sec. V, Fig. 4a)

**Internal evidence.** Fig. 4a shows diagonal stripes of the orientation seen in Fig. 4c, despite row-to-row jumps as large as the stripe contrast. The tip height was set beforehand with DC feedback, which the paper states.

**Literature.** Lee et al. already reported Au(111) microwave images with bias and current amplifier disconnected, at 2.5 GHz [C-002].

**Alternatives.** Scan-synchronous pickup would not be expected to follow the herringbone angle.

**Standard practice.** P-4: DC line removed is a good null for DC leakage.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, 4c
- **Summary:** Diagonal stripes with the orientation and spacing of the topography are visible in the microwave map.

### D-02: 20 pm height sensitivity

**Claim (verbatim).** "resolving height changes of about 20 pm" (Abstract; Secs V, VI)

**Internal evidence.** The only numbers are 'a few tens of picometers' and 0.015 dB per 20 pm. No noise floor, repeat scan or error is given; row jumps of about 0.02-0.04 dB appear in Fig. 4a. From the vector traces of Fig. 4d: at the plotted alignment, magnitude and height have correlation r = 0.0 (0.02-0.04, depending on the axis mapping; 52 points). The best linear map x' = a x + b (a 0.85-1.25, b within 1.5 nm) reaches r = -0.54 at b = +0.95 nm, with slope 0.009 dB per 20 pm and residual 0.009 dB. Separately, the circuit sensitivity implied by the step data (0.23 dB x fractional loss of junction conductance at 0.9 MOhm) predicts roughly 0.09-0.13 dB for 20 pm at a tunneling decay of about 23 per nm, several times the observed value (the ratio of the standard deviations of the two traces gives 0.016 dB per 20 pm). A junction resistance during the map well above 1 MOhm, or a different circuit response with the bias line disconnected, would explain it.

**Literature.** None.

**Alternatives.** Drift of height or baseline during a long constant-height map.

**Standard practice.** P-8, P-12.

**Strongest reading.** The microwave map shows the herringbone corrugation, of a few tens of pm, as a periodic pattern.

**Defence check.** Fig. 4d shows four oscillations of 0.02-0.04 dB, well above the point-to-point scatter (about 0.003 dB from second differences), so corrugations of a few tens of pm are seen as a pattern. It does not fix the 20 pm figure: after the best shift and scale the residual against height is still 0.009 dB rms, about 12 pm at 0.015 dB per 20 pm, and drift cannot be separated from noise.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, 4b, 4d
- **Would settle it:** Two consecutive maps (forward and backward) with their difference as noise, and RJ logged before and after.
- **Summary:** A corrugation of tens of pm is visible as a pattern; a 20 pm resolution is not shown by a noise or correlation analysis.

### D-03: Map matches DC topography

**Claim (verbatim).** "matches the DC topography recorded beforehand on the same region (Fig. 4c, d)." (Sec. V, Figs 4c,d)

**Internal evidence.** Stripe orientation and period agree. In Fig. 4d the minima and maxima of the two traces drift apart: microwave features near 3.1, 5.25, 8.35, 10.25 nm against height maxima near 3.15, 5.55, 9.05, 11.2 nm; the correlation at zero offset is about 0.0 and reaches about -0.5 only when shifted by +0.75 to +1 nm (about +0.5 at -0.75 nm).

**Literature.** None.

**Alternatives.** Lateral drift or creep between the two scans would explain the mismatch; the paper does not mention or correct it.

**Standard practice.** P-7, P-12.

**Strongest reading.** The microwave map and the topography show the same kind of periodic pattern.

**Defence check.** Figs 4a and 4c show stripes of the same orientation and period, and the Fig. 4c caption says the topography was taken before the map, so drift between the two is expected. The conclusion that the microwave map images the herringbone (D-01) stands once drift is stated; the finding is a missing caveat and correction.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d
- **Would settle it:** Drift-correct the two images, show the two-dimensional cross-correlation and state the shift applied.
- **Summary:** Orientation and period match; the plotted line traces are uncorrelated point by point.

### D-04: Atomic resolution caption

**Claim (verbatim).** "showing atomic resolution" (Fig. 4a caption)

**Internal evidence.** Fig. 4a shows the herringbone only. Nearest-neighbour Au spacing is 0.288 nm; a 0.24 nm pixel cannot sample that lattice (Nyquist needs about 0.12 nm or finer for rows 0.25 nm apart). The 4f step trace at 0.1 nm does not show atoms either.

**Literature.** Lee et al. showed atomic resolution on Au(111) in microwave-only mode [C-002], so it is possible in principle.

**Alternatives.** Step edges and herringbone are nanometre-scale features.

**Standard practice.** P-6.

**Strongest reading.** Nanometre-scale lateral features are resolved.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Would settle it:** An atomically resolved map or its Fourier transform with Bragg peaks.
- **Summary:** No atomic lattice is visible and the 0.24 nm pixel is close to the 0.29 nm Au spacing.

### D-05: Step contrast above capacitive

**Claim (verbatim).** "Across a monatomic step, the contrast is more than three orders of magnitude larger than the capacitive channel can produce" (Abstract; Sec. V, Fig. 4f)

**Internal evidence.** CH steps of 0.230 and 0.065 dB against a capacitive bound of 1.6e-4 dB; CC traces show 0.006 and 0.002 dB steps.

**Literature.** None.

**Alternatives.** Height-dependent stray coupling would also act in the same way in the capacitance model; the CC null removes it.

**Standard practice.** P-4: constant-current null.

**Strongest reading.** The step contrast is far larger than the capacitive channel can produce and is a junction-resistance effect. This entry covers the qualitative excess; the factor is D-06.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4f, Sec. V
- **Summary:** The constant-current null and the capacitance estimate exclude the capacitive channel; the stated factor is taken up in D-06.

### D-06: Factor of a thousand at both setpoints

**Claim (verbatim).** "which moves the magnitude by at most 1.6 × 10−4 dB, more than three orders of magnitude less than observed" (Sec. V, p. 6; abstract)

**Internal evidence.** 0.229/1.6e-4 = 1430; 0.066/1.6e-4 = 413.

**Literature.** None.

**Alternatives.** None.

**Standard practice.** P-7.

**Strongest reading.** More than 400 times at both setpoints, above 1000 at 0.9 MOhm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4f
- **Would settle it:** Quote the factor per setpoint.
- **Summary:** The ratio is about 1400 at 0.9 MOhm but about 410 at 3.1 MOhm.

### D-07: Setpoint dependence as predicted

**Claim (verbatim).** "depends on the junction setpoint as the model predicts." (Abstract; Sec. V)

**Internal evidence.** Both about 10 % above prediction; vector traces give 0.230 and 0.065 dB.

**Literature.** None.

**Alternatives.** The same 10 % excess at both setpoints suggests a small scale offset, not a different mechanism.

**Standard practice.** P-2: prediction uncertainty not given.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4f
- **Summary:** Predicted 0.209 and 0.060 dB against measured 0.229 and 0.066 dB.

### D-08: Contrast vanishes in constant current

**Check.** Vector traces give steps of 0.006 and 0.002 dB; isolated spikes of up to 0.05 dB at the edge do not change the conclusion.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Constant-current traces step by 0.006 and 0.002 dB.

## Group D summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: the step-contrast statement was split into D-05 and D-06
