# Group A: background, samples and methods

### A-01: quantization is exact and robust

**Check.** A textbook statement about the integer quantum Hall effect. References [1] and [2] were not opened; the assessment rests on general knowledge of the field.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Standard textbook result; cited references not opened in this run.

### A-02: existing explanations of quantization

**Check.** The gauge, edge-channel and bulk-topology pictures are standard; [3]–[9] have matching records but were not read.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Standard account of established theory; references not read.

### A-03: two samples and their mobilities

**Check.** The mobilities are stated, from 0.3 K measurements made after growth, not under the present conditions. The measured line widths are consistent in order: a half-width near 0.2 THz matches the lower mobility (e/(2πm*μ) ≈ 0.21 THz for m* = 0.067 m_e).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Stated sample values; the lower mobility agrees with the observed line width.

### A-04: DC plateaus around 3.5 T in both samples

**Claim (verbatim).** "the notable quantized plateaus found around 3.5 Tesla in the DC response (Fig. 3) for both samples." (p. 2)

**Internal evidence.** Fig. 3 shows a ν = 2 plateau in both. In (a) it spans about 3.1–3.9 T; in (b) about 2.8–3.4 T, centred near 3.0–3.1 T. This matches the densities: B(ν=2) = nh/2e = 3.4 T for 1.65 × 10¹¹ cm⁻² and 2.9 T for 1.4 × 10¹¹ cm⁻².

**Literature.** Not needed.

**Alternatives.** None relevant.

**Standard practice.** DC measurement is routine (Fig. S1 shows two temperatures).

**Strongest reading.** Both samples have a quantized ν = 2 plateau, centred near 3.5 T and 3.0 T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 3, p. 1 densities
- **Would settle it:** quoting the plateau centre for each sample.
- **Summary:** The higher-mobility plateau is centred near 3.0 T, not 3.5 T.

### A-05: Faraday-rotation formula for σxy

**Claim (verbatim).** "By defining the complex Faraday rotation as θ̂ = Txy/Txx and making the practical assumption that Txy ≪ Txx, one obtains σxy(ω) = n+1/Z0 θ̂(ω)/Txx(ω)" (Eq. 5, p. 6)

**Internal evidence.** From Eq. (4) and the stated definitions, with k = (n+1)/Z0:
σxy = (σrr − σll)/2i = k e^{iΔφ} (1/Trr − 1/Tll)/2i = k e^{iΔφ} (−2iTxy)/(2i (Txx² + Txy²)) ≈ −k e^{iΔφ} θ̂/Txx.
Eq. (5) has the opposite sign and drops the phase factor of Eq. (4). The data also appear with two signs: in Fig. 1, Re σxy at 0.3 THz is negative (about −2.5 e²/h at 3 T) and Im σxy at resonance is negative; Figs. 2, 3 and S3–S6 show Re σxy positive, and Eq. (1) applied to the Fig. 1 sign would give a negative DC value.

**Literature.** Not needed; this is algebra.

**Alternatives.** A different handedness or field-sign convention could explain the figures, but the paper states none.

**Standard practice.** One sign convention throughout (P-2, P-3).

**Strongest reading.** The magnitude of Eq. (5) holds to first order in θ̂ (with e^{iΔφ} restored).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. (4), (5) and definitions, p. 6; Fig. 1 against Figs. 2 and 3
- **Would settle it:** a stated sign convention and corrected Eq. (5) and Fig. 1.
- **Summary:** Eq. (5) has the opposite sign to Eq. (4); Fig. 1 and Figs. 2–3 use opposite signs.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
