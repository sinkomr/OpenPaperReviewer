# Group B: Tip and Josephson regime

Passages re-read: pp. 4–5, Fig. 2 (page 5), ED Figs 1–2 (pages 14–15).

### B-01: Tip calibrated on Pb(111), "very high quality"

**Claim (verbatim).** "We calibrated the superconducting tip on a Pb(111) thin film grown on Si(111) substrate (Extended Data Figs. 1-2), demonstrating the very high quality of the superconducting tip." (p. 4)

**Internal evidence.** ED Fig. 1b shows sharp SIS peaks at ±(Δt + Δs) ≈ ±2.7 mV with near-zero in-gap conductance; ED Fig. 1c a zero-bias Josephson peak and Andreev features; ED Fig. 1d a quadratic dependence of gJ on GN (the expected Josephson scaling). ED Fig. 2 shows gJ nearly constant (about 130–145 nS) along a 1.8 nm line on the s-wave Pb film, and photon-assisted side peaks. These are the standard demonstrations that the tip is superconducting and supports Josephson tunnelling.

**Literature.** gJ (or the pair current) scaling with EJ², and hence with GN², in the P(E) regime is described by Jäck et al. [C-006]; phase-diffusive STM Josephson tunnelling with Pb tips by Naaman et al. [C-005].

**Alternatives.** None needed for a calibration claim. Note: the calibration was on Pb; whether the same tip apex was used unchanged on Bi-2223 (after transfer between samples) is not stated (P-25).

**Standard practice.** Matches standard SJTM tip characterization. ED Fig. 2 also serves as a useful null control: on an s-wave sample the same kind of tip gives no atomic-scale Josephson contrast (P-7).

**Strongest reading.** As written, with "very high quality" meaning a well-defined Pb gap and robust Josephson coupling on Pb.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: ED Figs 1–2; C-005; C-006

### B-02: Δtip = 1.41 meV

**Check.** Fig. 2c shows tip coherence peaks near ±1.4 mV on Bi-2223 (in-gap states of the d-wave sample make the tip gap visible). Bulk Pb gaps of ~1.3–1.4 meV are standard; Naaman et al. estimate 1.33 meV for their Pb tip [C-005]. No uncertainty is given (P-21); this does not affect any conclusion.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-03: Phase-diffusive regime

**Check.** Fig. 2e shows I-V curves with current extrema near ±0.1 mV and Fig. 2d the zero-bias peak flanked by negative-conductance dips, the signature of phase-diffusive (P(E)) Josephson tunnelling described in Naaman et al. ("the Josephson current appears as a peak centered at small finite voltage") [C-005] and Jäck et al. [C-006]. Currents of ~1 pA at MΩ junction resistances and 85 mK are in the regime those works describe.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-04: gJ and Im on Bi-2223 originate from Josephson tunnelling

**Claim (verbatim).** "The zero-bias conductance (gJ) and the local maximum current (Im) originating from Josephson tunneling can be observed" (p. 5)

**Internal evidence.** Fig. 2d–e show the characteristic lineshape (zero-bias peak with negative dips; antisymmetric I-V with extrema at ±~0.1 mV), growing monotonically as the tip approaches (Iset 1.5 to 4.5 nA). The same lineshape on Pb (ED Fig. 1c) is confirmed as Josephson by gJ ∝ GN² (ED Fig. 1d). On Bi-2223 the scaling of gJ with GN is not shown: the Iset values of the individual curves are not listed, so it cannot be checked from Fig. 2f whether gJ ∝ GN² holds (P-36).

**Literature.** Kimura et al. observed Josephson tunnelling between a conventional superconducting STM tip and Bi2Sr2CaCu2O8+δ with the same finite-voltage peak [C-007]; Hamidian et al. report Ic increasing as RN decreases in SJTM on BSCCO [C-008].

**Alternatives.** A zero-bias anomaly from a tip state, a Kondo-like feature or Coulomb-blockade effects could produce a zero-bias feature, but not the antisymmetric I-V with negative-conductance flanks and sub-0.1 mV width tied to the Pb tip gap; the lineshape matches the Pb-film data.

**Standard practice.** The GN² scaling test on the cuprate is a standard confirmation and would close the point (P-36); the lineshape evidence is already the usual basis.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c–f; ED Fig. 1; C-007

### B-05: Im ∝ gJ

**Check.** Fig. 2f: seven points (gJ from ~0.5 to ~16 nS) lie on a straight line through the origin within symbol size. Im extraction (half the difference at ±90 μV) is stated in the caption.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-06: gJ and Im ∝ Ic²

**Check.** In the P(E) regime the pair current scales with EJ² ("The Josephson effect enters only through the scaling factor EJ²", Jäck et al. [C-006]); EJ ∝ Ic. Hamidian et al. likewise use "the maximum observable current Ic ∝ IJ²" [C-008]. The cited relation applies to the regime shown in B-03.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-07: ν0 = 27.9 GHz consistent with a 2.7 mm tip

**Check.** The quarter-wave monopole formula in ED Fig. 2e, ν0 = c/(4L), gives 3.00×10⁸ / (4 × 2.7×10⁻³) = 27.8 GHz, agreeing with 27.9 GHz. Jäck et al. (2015) describe the STM tip acting as a λ/4 monopole antenna whose eigenmodes enhance Cooper-pair tunnelling [C-021]. Side-peak positions in ED Fig. 2e (ν1–ν3) are not listed numerically; the claim is a consistency check and nothing depends on it.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group B summary

- Verdicts: 7 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04 (C-01 to C-03), B-06 (E-05)
- Registry changes made in this phase: none
