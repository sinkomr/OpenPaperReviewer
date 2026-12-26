# Group A

### A-01: Probe depth exceeds pump depth

**Check.** The mid-IR depth is about 0.9–1.1 µm (S3) and the THz probe depth in the same material is given as about 5–15 µm [C-001], 5–10 µm [C-004]. A factor of about 20 is at the high end, at the low-frequency edge, but the point that the probe samples mostly unexcited material holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Order of magnitude agrees with the cited group's earlier values.

### A-02: Model choice changes magnitude

**Check.** Fig. 1d,e shows the linear and square-root reconstructions with similar shape and different σ2 at low frequency (about 21 against 9 at 0.4 THz, ±2 Ω⁻¹cm⁻¹). This also shows that the profile assumption matters by about a factor of two in σ2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The two curves differ as described.

### A-03: Fano description of the phonons

**Claim (verbatim).** "Their strongly asymmetric line shapes in equilibrium have been described with a Fano model [23]." (p. 3)

**Internal evidence.** Asserted by citation.

**Literature.** Homes et al. [C-003] say these lines are usually described with a Fano shape, which describes the 570 cm⁻¹ phonon at low temperature but fails as a line becomes more Lorentzian; for their tabulated parameters they use a rotated Lorentzian.

**Alternatives.** Not applicable.

**Standard practice.** P-7.

**Strongest reading.** As written: a Fano model has been used for these lines.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-003
- **Summary:** Ref. [23] discusses the Fano description, though it prefers a rotated Lorentzian for its fits.

### A-04: Only these phonons give the response

**Check.** Ref. [8] drove modes at 4.2, 10.1, 16.4 and 19.2 THz and found superconducting-like σ2 only for the last two [C-001]. The same source reports a similar σ2 for near-IR and visible pumping, which are not phonon drives, so the statement about phonons stands.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches the pump-frequency survey of Ref. [8].

### A-05: Same conditions as the THz experiment

**Claim (verbatim).** "These conditions match those of Ref. [8], so the extracted optical properties apply directly to the THz experiments." (p. 3)

**Internal evidence.** The paper gives 100 K and 7.8 mJ/cm². It gives no pump duration, bandwidth or peak field for the new mid-IR experiment (S1); S1 itself says the conditions are only "similar". The pump spot is 180 µm FWHM.

**Literature.** Ref. [8] used 100 K, about 8 mJ/cm², and two kinds of pulse: broadband (about 4 THz wide, about 150 fs) and narrowband (about 1 THz, about 600 fs), with peak fields of about 6 and 3 MV/cm [C-001]. Its setup used a different amplifier output (7 mJ, 80 fs against 4.5 mJ, 100 fs here).

**Alternatives.** Nonlinear changes of ε may depend on peak field as well as fluence, so equal fluence need not imply equal δ and R. The reviewer infers that the re-analysed THz data are the ~600 fs narrowband set (Ref. [8] Figs. 3–5; its broadband σ2 is visibly smaller), while S1 describes no chirping of the new mid-IR pump.

**Standard practice.** P-12, P-13: pulse duration, bandwidth and spot sizes should be matched and stated. The claim needs this.

**Strongest reading.** Temperature and nominal fluence match.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 3, S1; C-001
- **Would settle it:** State pump duration, bandwidth, spectrum and peak field for both experiments, and which Ref. [8] data set was re-analysed.
- **Summary:** Only temperature and fluence are shown to match; the pulse used for the THz data is not identified.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-05
- Registry changes made in this phase: none
