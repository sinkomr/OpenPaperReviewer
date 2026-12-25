# Group B: TDTR measurement and fitting

### B-01: Frequency independence shows robustness

**Internal evidence.** Fig. 2c,d: values vary by a few per cent with frequency, within the error bars. The observation holds.

**Alternatives.** An error in the fixed Pt thickness, Pt heat capacity or phase reference would shift all five values together and leave them constant.

**Standard practice.** Sensitivity and uncertainty propagation for fixed inputs (P-9) [C-002]; S3/S4 may contain it and are not available.

**Strongest reading.** Geff is reproducible across 5.4–12 MHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c,d; C-002
- **Would settle it:** Propagated uncertainty of Geff from the fixed inputs.
- **Summary:** Constancy shows repeatability across frequency, not absence of errors in fixed inputs that are common to all frequencies.

### B-02: Geff and κapp are weakly correlated

**Check.** Only the −0.8 figure is given. S3 and S4 are not available. The stated exception falls on the one sample whose κapp stands apart (D-03).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 4.3
- **Would settle it:** S3 and S4.
- **Summary:** The sensitivity and correlation analysis is only in the missing supplement.

### B-03: Geff falls with thickness, faster for amorphous films

**Internal evidence.** Read from Fig. 2: c ≈ 67.6, 60.2, 55.6 and a ≈ 70.4, 45.8, 36.5 MW m⁻² K⁻¹ for 2, 4, 8 nm. The differences (up to 34) are far larger than the error bars (about 2.5).

**Alternatives.** A thickness-dependent interlayer would contribute, but cannot easily produce the factor-two fall in the a series.

**Strongest reading.** The claim as written. The 8 nm a film is partly crystalline, and the 4 nm pair alone already shows the difference.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c,d
- **Summary:** The plotted values show comparable 2 nm conductances and a monotonic fall that is much steeper for the amorphous series.

### B-04: Film plus interfaces may be fitted as one interface

**Internal evidence.** Penetration depth δ = sqrt(κ/(π f C)) [C-002]. With C = 2.7e6 J m⁻³ K⁻¹ (assumed): κ = 2, f = 5.4 MHz gives 209 nm and δ/4.24 = 49 nm; κ = 0.26 gives 75 nm and δ/4.24 = 18 nm. So "49 nm" and "17 nm" are the thickness limits, not the depths, although the sentence can be read either way. At 12 MHz the limits are 33 and 12 nm. All films (≤ 8 nm) satisfy them.

**Literature.** Ref. 15 [C-001] was not opened, so the factor 4.24 is unverified.

**Strongest reading.** The claim as written; the wording could be clarified. The neglected film heat capacity (8 nm against 92 nm of Pt) is a few per cent effect not discussed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.3; C-002
- **Summary:** An estimate with the paper's own conductivities shows all films are thin against the penetration depth.

## Group B summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03
- Registry changes made in this phase: none
