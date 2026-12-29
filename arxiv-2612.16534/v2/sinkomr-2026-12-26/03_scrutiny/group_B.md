# Group B: Test of the theorem

### B-01: Desaturation and conversion to probabilities

**Claim (verbatim).** "the relative population transfer provides a direct measure of the probability function when the approximations required for Fermi’s golden rule are properly considered" (p.3; App. B; SM I)

**Internal evidence.** α collapses onto one curve against rescaled power (Fig. S1). The correction f(α)/α is about 2.3 at the α = 0.58 cut (computed from Eq. S1 with C0 = 0.615, C1 = 2.46). The bootstrap (SM II B 2) varies shot noise, T and threshold, not C0, C1, Ω, EF or the background. The SM itself attributes the unexplained part of the ΔF mismatch to the α–probability relation (SM p.7). ξ: recomputed ∫s²dt/τ = 0.30 for a Blackman pulse, and the widths 4.42 and 7.15 kHz follow from 372 and 230 µs.

**Strongest reading.** The transferred fraction gives the spectral shape in the weak-drive regime; where α is large it rests on an empirical correction.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM I, Fig. S1
- **Would settle it:** Spectra at two drive strengths giving the same P(W) after correction.
- **Summary:** Heuristic desaturation corrects up to about twofold; its uncertainty is not carried into ΔF.

### B-02: Fit procedure

**Check.** Applying a one-parameter fit of this form to points extracted from Fig. S2 reproduces the plotted ΔFfit to a mean of about 0.03 EF and ΔF̃fit within 0.09 EF (05_methods, Topic 2). The description is adequate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a, SM II B
- **Summary:** Re-implementing it on the extracted points reproduces ΔF closely.

### B-03: Agreement within uncertainties

**Claim (verbatim).** "The observation that the functional form of the measured ejection spectra and the modified injection spectra (and vice versa) agree within the experimental uncertainties" (p.3)

**Internal evidence.** Points, lines and bands were extracted from the vector graphics of Fig. 2a. The data were Gaussian-smoothed (σ = 0.082 EF) and compared with line and 1σ band, errors added in quadrature. Orange line (from ejection) vs injection data: at W/EF = −0.6, line 0.160±0.017, data 0.41±0.05 (5σ); at −0.5, 0.35 vs 0.66 (6σ); at −0.2, 0.93±0.04 vs 0.71±0.03 (−5σ). Blue line vs ejection data: at −0.3, 0.50±0.04 vs 0.83±0.06 (5σ); at −0.2, 0.25 vs 0.56 (4σ); near the peak (−0.6 to −0.4) they agree within 2σ. Raw points binned at 0.1 EF give the same picture. Smoothing the ejection data at the paper's own width for that side (about 0.131 EF, SM II B) leaves deviations of 4 to 5σ on the blue line at −0.3 and −0.2. These are standard errors of the local mean; a single shot scatters more, but the offsets run the same way over many points and frequencies. Every one of the eight couplings in Fig. S2 with curves in both columns analysed shows deviations above 3 standard errors of the data in at least one direction, with the same sign pattern (the transformed curve is too steep).

With the exponent left free, least squares on the plotted points within the plotted windows prefers values from about 0 to 4 EF⁻¹ (over four choices of smoothing and weighting) instead of β = 5.26 EF⁻¹ (05_methods, Topic 2).

**Alternatives.** Resolution and smoothing flatten the ideal relation, but a forward model of static-impurity spectra with the stated pulses still gives steeper exponents than the data in all 16 directions under each processing choice (05_methods, Topic 3). That indicates those two effects do not explain the mismatch; it does not identify the cause.

**Standard practice.** A χ² or residual plot for the transformed curves (P-12) is absent.

**Strongest reading.** The transformed spectra overlap the measured ones roughly, near the peaks and in tendency; they do not agree within the drawn uncertainties.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a, Fig. S2
- **Would settle it:** Residuals and χ² of each transformed curve against the other spectrum, with all uncertainty terms.
- **Summary:** Points extracted from Fig. 2a differ from the lines by 3–6 combined standard errors.

### B-04: The theorem is satisfied across couplings

**Claim (verbatim).** "The measured work distributions satisfy the theorem across a broad range of interactions." (Abstract, p.1)

**Internal evidence.** The relation fixes one ΔF per coupling for both directions. Fig. 2b gives ΔF̃fit above ΔFfit at all nine couplings, by 0.08–0.19 EF, mean 0.126 EF (the SM quotes 0.13). At the five couplings with 1/kFa ≤ 0 the difference is 1.3 to 3.7 times the combined error bars; at 1/kFa = −1.03 the values are −0.17 and −0.03 EF, a factor of six. Shape deviations are given in B-03.

**Literature.** For ideal spectra the relation is exact [C-001, C-002], so a deviation reflects the measurement or its analysis, not the theorem.

**Alternatives.** Resolution and interaction mismatch explain 0.05 EF of 0.13 EF in the paper's own simulation (SM p.7).

**Standard practice.** Report one ΔF with a consistency test (P-11).

**Strongest reading.** Across the range, the measured spectra are compatible with the theorem to an accuracy of roughly 0.1–0.2 EF in ΔF, after systematic effects that are only partly understood.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a, Fig. 2b, Fig. S2
- **Would settle it:** Matched-condition spectra with higher resolution, showing ΔFfit and ΔF̃fit converge.
- **Summary:** Holds only approximately: the two directions give different ΔF and shapes deviate beyond errors.

### B-05: Explanation of the mismatch

**Claim (verbatim).** "Thus, the measured difference between ∆Ffit and ∆F̃fit can be explained to a considerable extent by the finite spectral resolution and the mismatch in interaction strength." (SM II C, p.7)

**Internal evidence.** The SM gives both numbers: a measured mean difference of 0.13 EF and a simulated 0.05 EF, about 40%, and attributes the rest to the relation between transferred fraction and probability (SM II C, p.7). A determinant calculation by this review, with the stated pulse widths and each side's coupling, gives 0.03 to 0.07 EF depending on smoothing, consistent with 0.05. Processing alone, without pulse broadening, gives up to about 0.05 EF, so the split between causes is uncertain. The main text says "partially attributed".

**Strongest reading.** Resolution and mismatch account for roughly 40% of the difference, which the wording "to a considerable extent" covers.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SM II C, Fig. S3
- **Summary:** The paper's simulation gives about 40% of the observed difference; an independent repeat is consistent.

### B-06: Non-equilibrium control

**Claim (verbatim).** "This highlights that the TCFT (1) would fail to describe the measured spectra if the equilibrium is not yet reached." (p.3)

**Internal evidence.** Fig. 1b(3) shows the ejection shape changing with hold time. The theorem is not applied to the early-time spectra, and even equilibrated spectra deviate from it (B-03), so a failure would need a stated measure.

**Alternatives.** A shape change need not prevent a comparably good one-parameter fit.

**Strongest reading.** Ejection spectra before equilibration differ from equilibrated ones.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1b(3), p.3
- **Would settle it:** The same fit and a goodness-of-fit number for the 0 ms spectrum.
- **Summary:** No Crooks transformation of non-equilibrated spectra is shown.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-04
- Registry changes made in this phase: none
