# Group A: Samples and characterization

Passages re-read: Sec. II (p. 3), Sec. III first paragraphs (pp. 3–4), Fig. 1 (rendered at 300 dpi), Fig. S2, p. 6 first paragraph.

### A-01: MBE growth of 1–3 UC FeSe on insulating STO

**Check.** The growth recipe is given in full (substrate preparation, degas and anneal temperatures, growth temperature, flux ratio, rate, post-anneal, FeTe capping) (P-28). Thickness is stated per sample only in the Fig. S2 legend (sample 1: 3 UC; samples 2–4: 1 UC) and no calibration (RHEED, STM coverage on the transport films, or cross-section) is shown for the transport samples (P-29). Growth of such films is routine, and no conclusion turns on the exact thickness, because the superconducting layer is the interfacial unit cell (A-04).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-02: Atomically flat terraces in STM

**Check.** Fig. 1(a) shows terraces with straight step edges over 200 nm × 200 nm. The caption states that the imaged film is on Nb-doped STO, whereas transport used undoped insulating STO, so the image characterizes the growth recipe rather than the measured films (Q-3). The claim says "a typical FeSe film", which the image supports.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-03: Tc^onset ≈ 40.6 K and Tc^zero ≈ 21.1 K for sample 1

**Claim (verbatim).** "exhibiting a superconducting transition with an onset temperature Tconset ≈ 40.6 K and zero resistance within the measurement resolution at Tczero ≈ 21.1 K." (p. 4; Fig. 1(b))

**Internal evidence.** Reading Fig. 1(b) at 300 dpi (x axis: 0 K at pixel 108, 40 K at pixel 373, so 6.6 px/K), the onset arrow points at about 40.7 K, consistent with 40.6 K and with the stated definition (deviation from the linear normal-state background, dashed red line). The Tc^zero arrow points at about 24.4 K and the plotted curve leaves zero near 25–26 K; no point of the curve at 21.1 K is distinguished from the flat zero baseline. Fig. S2 shows sample 1 (black) reaching zero near 26 K as well. So the onset value agrees with the figure but the zero-resistance value does not (P-3). The measurement resolution is not stated (P-31). The inset of Fig. 1(b) is labelled "1UC FeSe", whereas Fig. S2 lists sample 1 as 3 UC (Q-2); this is probably a generic schematic.

**Literature.** Not needed; values in this range are typical of FeTe-capped FeSe/STO (C-004 reports zero resistance for 1 UC films; not used as a benchmark for this value).

**Alternatives.** A tiny residual resistance below the plotted scale could persist down to 21.1 K, making 21.1 K the temperature at which the residual falls below the resolution; nothing in the figure shows this, and the arrow is not at 21.1 K.

**Standard practice.** A Tc^zero should be read from the data with the resolution stated (P-31, P-32). No uncertainty is given for either temperature (P-21).

**Strongest reading.** Sample 1 has Tc^onset ≈ 40.6 K and zero resistance (on the plotted scale) below about 24–26 K.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b) curve and arrows; Fig. S2 black curve
- **Would settle it:** the Rs(T) data near the transition on a logarithmic scale with the stated resolution, or a corrected label.

### A-04: Superconductivity localized in the first unit cell

**Check.** Reference [23] was opened (full text, arXiv:1201.5694): "the observed superconductivity behaviour is limited to the very first unit cell of the film above the interface" [C-007]. Reference [31] was not opened; the claim needs only one source. This matters for sample 1 (3 UC), whose superconducting layer is then also one unit cell thick.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-05: Strong anisotropy of critical fields in FeSe/STO

**Claim (verbatim).** "Given the strong anisotropy between out-of-plane and in-plane critical fields of FeSe/STO [24], even a small out-of-plane component of a magnetic field could significantly alter the behavior of anisotropic in-plane magnetoresistance." (p. 6)

**Internal evidence.** The paper's own polar scans (Fig. S4(a), sample 4, 14 T) show a sharp cusp at θ = 0, with R rising by roughly 10 Ω per degree at 17 K (from about 27 Ω at θ = 0 to about 58 Ω at θ = ±2.5°), which directly demonstrates the sensitivity the sentence asserts, in the regime of the experiment.

**Literature.** Reference [24] (full text read, arXiv:1311.5370) reports that "the upper critical field (Fig. 3b) is apparently higher than that in perpendicular field (Fig. 3a), which is consistent with the behavior of a typical two-dimensional (2D) superconductor" [C-004]. The source states the anisotropy qualitatively for 1 UC films; it gives no ratio. It supports the sentence in kind; the paper's own Fig. S4(a) supplies the quantitative sensitivity.

**Alternatives.** None relevant; a cusp in R(θ) at θ = 0 is the standard signature of a 2D superconductor.

**Standard practice.** A critical-field anisotropy ratio from the same samples would be stronger (P-33); the polar scan serves the purpose.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S4(a); C-004

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04, A-05
- Registry changes made in this phase: none
