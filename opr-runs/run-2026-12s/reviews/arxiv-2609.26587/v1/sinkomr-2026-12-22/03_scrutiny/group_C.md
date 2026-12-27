# Group C: electrical transport

### C-01: magnon-gap fit of ρ(T)

**Claim (verbatim).** "We have fitted the low temperature resistivity using the magnon gap relation" (Sec. III C)

**Internal evidence.** Fig. 3b shows curves through the data below about 7 K. The fit window and uncertainties of the four correlated parameters are not given (P-2, P-5). At 6 K the Table I values give ρ ≈ 17.0 µΩ cm for j∥[001], matching the figure.

**Literature.** The form is used for gapped ferromagnets in the works cited [18]-[22]; they were not opened.

**Alternatives.** A power law ρ0 + AT^n describes CeRu2Ge2 at low pressure with n > 2 [C-003, abstract]. No non-gapped form is compared (P-13).

**Standard practice.** Stated fit window, uncertainties, stability of Δ against them.

**Strongest reading.** The data are compatible with a gap of order 18-19 K within this model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I, Fig. 3b; C-003
- **Would settle it:** Fits over varied windows with covariances, against a power law.
- **Summary:** A gapped form fits, but neither its uniqueness nor the precision of the gap is shown.

### C-02: positive MR at low temperature

**Check.** Fig. 3c, d show positive MR at 2 K for both geometries (+18 % and +10 % at 9 T) and at 3 K at high field, both below TC. The abstract says "at low temperature", which this covers; at 4-7 K the MR is negative.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c, d
- **Summary:** Positive MR is measured at 2-3 K.

### C-03: the MR shows a magnon gap

**Claim (verbatim).** "We confirmed the presence of a magnon excitation gap in the resistivity, MR and the low temperature heat capacity data." (Abstract; the MR part)

**Internal evidence.** Appendix A differentiates Eq. 1 with respect to Δ and *assumes* dΔ/dB < 0 to get positive MR. No Δ(B) is measured, fitted or shown. The size fails on the paper's own numbers (calculation). For Fig. 3c (B∥[001], j∥[100]: ρ0 = 3.62, C = 0.2549, Δ = 19.22 K) the field-dependent term at 2 K is
CTΔ(1 + 2T/Δ)e^(−Δ/T) = 0.2549 × 2 × 23.22 × e^(−9.61) = 0.0008 µΩ cm,
with ρ(2 K, 0) ≈ 3.83 µΩ cm. An MR of +18 % is +0.69 µΩ cm. Even this term can reach that only if Δ falls to about 3.4 K at 9 T (0.2549 × 2 × (Δ + 4) e^(−Δ/2) = 0.69). The text, citing [17], says "the gap is robust with magnetic field upto B = 4 T", where the MR is already about +5 %. A constant Δ gives zero MR in Eq. A2.

**Literature.** For a field along the easy axis of a ferromagnet the Zeeman term raises the magnon gap (gµB B; with 1.99 µB, about 1.34 K/T), which suppresses magnon scattering and gives negative MR. This is a textbook argument, not checked against a source in this run.

**Alternatives.** Ordinary orbital (Lorentz) MR in a crystal with RRR ≈ 20-24; dismissed in one sentence without estimate (C-06). Domain or misalignment effects are not discussed.

**Standard practice.** MR(B) fitted with a stated Δ(B), or Δ extracted from ρ(T) at several fields (P-14).

**Strongest reading.** The MR is positive at 2 K; its origin is not determined. Sec. III C only says "we have tried to explain" and calls Appendix A qualitative, but the abstract says the gap is confirmed in the MR and the conclusion attributes the MR to it.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Table I, Fig. 3c, Appendix A, Sec. III D
- **Would settle it:** ρ(T) at several fields giving Δ(B), and Kohler scaling of the MR at 2 K.
- **Summary:** The assumed fall of the gap is not measured; with the fitted values the magnon term at 2 K is about 900 times smaller than the observed MR.

### C-04: MR negative from 5 K onwards

**Claim (verbatim).** "the MR becomes negative from 5 K onwards as the spin disorder contributions become dominant" (Conclusion)

**Internal evidence.** Fig. 3c: the 4 K curve is negative from zero to 9 T (about −10 % near 3 T) and the 3 K curve is negative near 2 T. Fig. 3d: 4 K is negative too.

**Literature.** Not needed.

**Alternatives.** None for the sign.

**Standard practice.** Text agrees with figure (P-8).

**Strongest reading.** Negative MR appears by 3-4 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c, d
- **Would settle it:** Correcting the stated onset.
- **Summary:** The 4 K curves are already negative.

### C-05: small MR above 50 K

**Check.** Curves at 50-300 K in Fig. 3c, d stay within about 2 % of zero.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c, d
- **Summary:** Figure agrees.

### C-06: Lorentz contribution negligible

**Claim (verbatim).** "In a good metal as the ωc τ term is very small, the Lorentz contribution will be very small [25]." (Sec. III C)

**Internal evidence.** No ωcτ estimate is given. ωcτ grows as ρ falls, so a good metal at low T is where orbital MR is largest.

**Literature.** Ref. [25] was not opened. Orbital MR of order 10 % at several tesla is common in clean intermetallic crystals (recollection).

**Alternatives.** This claim removes the main one.

**Standard practice.** Hall-based carrier density and ωcτ, or a Kohler plot (P-4).

**Strongest reading.** Not established either way.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III C
- **Would settle it:** Kohler scaling, or a Hall measurement.
- **Summary:** The ordinary orbital contribution is dismissed without an estimate.

## Group C summary

- Verdicts: 2 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
