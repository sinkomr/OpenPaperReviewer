# Group B

### B-01: 16-port homodyne reconstruction

**Check.** The arrangement (two channels, each split into q and p arms) is described and Fig. 2a shows the reconstructed distributions; the method is standard [C-001]. Quadrature (vacuum) calibration, channel balance and handling of pump-off pulses are not described (P-13).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The described scheme does give joint quadratures of both pillars; calibration details are missing.

### B-02: 7 million points, sufficient statistics

**Claim (verbatim).** "the full phase-space distribution is based on the acquisition of 7 million data points, ensuring sufficient statistics."

**Internal evidence.** For single distributions 7×10⁶ points are ample. For the correlations, independent samples would give σ(ρ) ≈ 1/√N = 3.8×10⁻⁴. Fig. 4a shows point-to-point scatter of rms about 0.019 (digitized), some 50 times larger (deviation from a 2 ps running mean; with a 1 ps window it is about 0.009, still over 20 times larger), and the flat S trace of Fig. 3c also ripples by several ×10⁻³. Either far fewer points enter each delay, or an unstated noise source (drift of delay, overlap or pump) dominates. Also, the 500 Hz chopper at 50% duty means half of a continuous LO pulse train sees no pump; whether those pulses were removed is not said, and the 7×10⁶ count may include them.

**Literature.** No external source needed.

**Alternatives.** Slow drifts between delay points; fewer samples at long delays; vacuum shots included. None is excluded by the text.

**Standard practice.** State N per delay after selection, acquisition time, and show repeated delay scans (P-11, P-12). The claim needs this only where the statistics are pushed (long delays).

**Strongest reading.** The sample count suffices for the zero-delay distributions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; Methods, p. 10
- **Would settle it:** The number of retained samples per delay and two repeated scans at 100-200 ps.
- **Summary:** Enough for the Husimi maps; the scatter of the correlation traces is far above what 7 million independent samples would give and is unexplained.

### B-03: rings from phase averaging

**Check.** Ring-like distributions centred on the origin are expected for a finite amplitude with drifting phase relative to the LO; Fig. 2a agrees.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard interpretation consistent with Fig. 2a.

### B-04: larger amplitude in the left condensate

**Check.** Fig. 2a shows a larger radius in L. This compares two separate detection channels whose relative efficiency (spatial filter, overlap with the LO) is not reported. In the S state the experimental A_L − A_R is centred near +1 (Supp. Fig. 8) although the bonding state should sit mainly in the right pillar (p. 4), while the model gives about −0.5.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; Supp. Fig. 8; p. 4
- **Would settle it:** Channel efficiencies measured with a common reference beam.
- **Summary:** The radius is larger in the left channel; its reading as higher occupation needs a channel-efficiency calibration that is not given.

### B-05: circular variance as a measure

**Check.** Eq. 5 is the standard circular variance; it is invariant under a constant phase offset at each delay, as claimed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard and correct definition.

### B-06: Husimi width formula

**Check.** For A = A₀ + a₁cos ω₀t + η with Var(η) = σ², Var(A) = a₁²/2 + σ² (as in the paper's Eq. 4), so a width of two standard deviations would be 2√(a₁²/2 + σ²). The printed 2√(a₁²+σ²) equals the full swing 2a₁ only when σ = 0 and 2σ only when a₁ = 0. "Width" is not defined and the expression is not derived. Nothing downstream uses it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7, Eqs. 3-4
- **Would settle it:** A definition of the width and its derivation.
- **Summary:** The width is undefined and underived; it is not the two-standard-deviation width implied by the variance used in Eq. 4.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
