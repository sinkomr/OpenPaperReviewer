# Group D: Laboratory measurements

### D-01: metal tip

**Check.** SI Fig. 22 and Note 14.2: SJ/hybrid direct 6.3-11.1σ (depth ≥ 1.5 nm), direct matrix 0.93-1.09σ, iterated 0.91-1.04σ.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches SI Note 14.2, including that the direct matrix force already fits.

### D-02: systematic formula bias

**Check.** At d = 1.3 and 1.8 nm the correction (111 and about 60 pN) is 5.3 and 6 times the between-approach s.d. (21 and 10 pN); one tip, eight approaches.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Ratios recomputed from the SI; applies to SJ and hybrid.

### D-03: CO tip approach

**Check.** SI Note 14.5 gives 1.20σ → 0.97σ and 9.2 pN inside the pointwise interval. The interval's measured coverage is below its nominal level (E-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches SI Note 14.5.

### D-04: measured amplitude halves approach-retract difference

**Check.** SI Note 14.7: 16.6 → 7.9 pN within 0.3 nm (6.9 → 3.4 pN overall), one ramp, first-order model; closure cannot distinguish the two (0.96 against 0.97σ), as the SI says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Shown for one ramp.

### D-05: triangulene closure

**Check.** SI Table 6: all iterated closures are 0.08-0.93σ and direct SJ/hybrid 1.70-6.41σ. The data were not de-noised, so values far below σ mean the model follows noise (stated in SI Note 14.9); two approaches include points after a frequency and phase jump (phase to -29.6°). The statement is about closure only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Closure values match Table 6; closure is not evidence that the force is right.

### D-06: correction at 568 pm

**Check.** SI Fig. 25f windows give about 20 to 105 pN, 1.6-2.0 times the scatter above 1.5 nm and comparable to it below.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches the windowed values in the SI.

### D-07: triangulene minimum at 341 pm

**Claim (verbatim).** "At 341 pm, where the attraction reaches −5.48 to −5.95 nN, iteration deepens the SJ and hybrid force minimum by 143 pN (2.6%) in the approach of Fig. 1c, and the three techniques then agree to within 29 pN (0.5% of the force minimum) along every curve" (p. 5)

**Internal evidence.** SI Fig. 26b inset and p. S62: the amplitude falls from 341 pm to 229-240 pm at the closest point. The reconstructions hold A at the far-end value. Read from the inset (1200 dpi), the fall starts below d ≈ 0.45 nm, so the force minimum (d = 0.09-0.18 nm) lies inside it, with A ≈ 295 pm at d = 0.09 nm and ≈ 310 pm at 0.18 nm (±10 pm). The piezo sets z, so the true closest approach there is about 30-45 pm farther than the d plotted (the paper's own shift rule, SI Note 14.7). By SI Note 15 (ΔF/F ≈ s ΔA/A, s between 0 and 1.5) a 9-14% amplitude error with s = 0.5-1 (assumed) changes the force by roughly 4-14%, about 0.25-0.8 nN: larger than the 143 pN correction. This is an order-of-magnitude estimate, since the amplitude varies along the curve and may not be in steady state. Neither check can see the error (B-08). The paper says that all reconstructions take the amplitude as constant (p. 5; SI Note 14.7), that an amplitude error is invisible to closure and agreement (p. 7), and, in the Fig. 26 caption, that the amplitude falls to 229 pm. It does not connect this fall to the quoted forces. No headline claim rests on their absolute values, so a stated uncertainty would leave the conclusions standing.

**Literature.** The inversion formulas assume constant amplitude (p. 5 of the paper; [C-009], record only).

**Alternatives.** The apparent minimum and its depth may be partly set by the unmodelled amplitude change. The paper shows for the CO-tip ramp that using the measured amplitude changes the result (SI Note 14.7), but does not do this here.

**Standard practice.** Model the measured amplitude, or restrict quoted forces to the range where it is constant (P-24, P-22).

**Strongest reading.** Under the constant-amplitude assumption, iteration moves the computed minimum by 143 pN and the three techniques agree to 29 pN; the force on the molecule near the minimum is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Fig. 26b, pp. S61-S62; Note 15; Note 14.7
- **Would settle it:** reconstruct approaches 8-10 with the measured A(d) in the forward model and report the minimum, its position and the shift against the constant-A result.
- **Summary:** The amplitude is held constant although it falls 9-14% at the quoted minimum and a third at the closest point.

## Group D summary

- Verdicts: 6 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
