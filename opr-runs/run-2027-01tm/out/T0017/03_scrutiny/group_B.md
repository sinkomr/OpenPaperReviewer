# Phase 3: Group B (Single-ion Kondo analysis)

### B-01: Transverse MR follows j = 1/2 scaling

**Claim (verbatim).** "For B ⊥ c the isotherms collapse onto the Schlottmann curve over three decades of reduced field (Fig. 2a), with a root-mean-square residual of 2 % of the amplitude." (§3.3, Fig. 2a)

**Internal evidence.** Fig. 2a shows the collapse and a residual band of about ±0.055 (3σ). The amplitude is free per temperature, so points at small B/B* collapse almost by construction; the informative range is B/B* ≈ 0.3–3.5. Deviations below 0.72 K are stated.

**Alternatives.** Other saturating forms could also collapse the data; that does not affect the statement that this one fits.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** The collapse is visible, with small structured residuals at low temperature that the paper states.

### B-02: Transport and magnetization scales agree for B ⊥ c

**Claim (verbatim).** "Magnetization measured on a crystal from the same batch also collapses for B ⊥ c (inset of Fig. 2a), with B0 = 7(4) T and T ∗ = 2.4(26) K, consistent with the transport scales" (§3.3, Fig. 2a inset)

**Internal evidence.** Uncertainties are 57 % on B0 and over 100 % on T*. The inset reaches only B/BM* ≈ 0.5, before curvature toward saturation. The paper does say the uncertainties are larger.

**Strongest reading.** The magnetization does not contradict the transport scales.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §3.3, Fig. 2a inset
- **Would settle it:** Magnetization to higher field (14 T or more).
- **Summary:** T* = 2.4(26) K is compatible with almost any value, so the agreement is a weak test.

### B-03: Scaling extends below the coherence maximum

**Claim (verbatim).** "The successful collapse extends below the 4.4 K coherence maximum: onset of lattice coherence does not immediately eliminate single-ion scaling of the field response." (§3.3)

**Check.** Fig. 2a includes isotherms down to 0.35 K, with the stated small deviations below 0.72 K. Confidence is Medium because per-isotherm amplitudes absorb temperature dependence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a
- **Summary:** Isotherms from 0.35 to 4.3 K collapse for B ⊥ c within small residuals.

### B-04: Longitudinal MR deviates from single-curve scaling

**Claim (verbatim).** "For B ∥ c, the nominal Kondo temperature remains similar, T ∗ ≈ 2.4 K, while B0 falls to approximately 5.0 T. An anisotropic doublet could account for different field scales, but the fit residual increases to 4 % and develops systematic structure" (§3.3, Fig. 2b)

**Check.** The residual in Fig. 2b has a clear sign-changing structure and the low-temperature data fall below the curve at B/B* > 4. This establishes that the single-curve model is inadequate for B ∥ c, not what replaces it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Summary:** Fig. 2b shows a clear oscillating residual that a single j = 1/2 curve cannot remove.

### B-05: Magnetization mismatch implies non-Kondo MR

**Claim (verbatim).** "Thus, the magnetic moments respond on a field scale more than three times smaller, additionally implying the longitudinal-field MR cannot be fully attributed to Kondo scattering." (§3.3)

**Internal evidence.** At 2 K the numbers are BM* = 1.9 T and B* = 6.5 T (ratio 3.4, as stated). The paper then fits Kondo plus an extra channel. In the reviewer refit of that model (Methods Topic 3), the Kondo field scale is 4.2 T at 1.35 K and 5.4 T at 2.7 K, still 2–3 times BM* at 2 K; with BM* ∝ T, BM* ≈ 0.4 T at 0.44 K against B* ≈ 3.9 T. So the disagreement the channel was introduced to explain is still there.

**Alternatives.** The magnetization scale and the resistive scale need not coincide for a lattice, for a crystal-field anisotropic doublet, for magnetic correlations, or for a distribution of Kondo temperatures on a randomly occupied Yb sublattice; disordered Kondo models give different field dependences of susceptibility and resistivity [C-011].

**Strongest reading.** A single-scale j = 1/2 description does not account for both quantities along c.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §3.3; paper: Fig. 3a; C-011
- **Would settle it:** A calculation of M and MR in one anisotropic or disordered Kondo model.
- **Summary:** The mismatch persists after adding the extra channel, so it cannot identify a non-Kondo contribution.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
