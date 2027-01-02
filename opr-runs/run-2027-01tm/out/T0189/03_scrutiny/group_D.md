# Group D: Magnetic field

### D-01: odd in field

**Check.** Figs. 3(a,b) show near-antisymmetric ΔE^2ω and Δχ at ±6 T, quadratic in J, fading by about 70 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown at both field signs over temperature.

### D-02: linear in field

**Claim (verbatim).** "The data presented in Fig. 3(d) clearly shows that Δχ follows a linear dependence on the magnetic field strength." (p. 8)

**Internal evidence.** At 30-100 K the points follow lines through the origin. At 10 K, Δχ/B falls from 0.0051 to 0.0043 A/V² per tesla between 1 and 6 T, a mild sublinearity larger than the error bars at low field. Fig. 3(c) includes 7 and 8 T, not used in 3(d).

**Literature.** Not needed.

**Alternatives.** The trend is the observation; its origin is D-05.

**Standard practice.** Fit residuals and both field signs (P-2).

**Strongest reading.** Approximately linear up to 6 T. The absolute scale of Δχ carries the C-01 problem; linearity does not.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(d)
- **Summary:** Linear to within modest curvature at 10 K.

### D-03: grows with mobility

**Claim (verbatim).** "a strong, linearly field-dependent modulation that grows with carrier mobility" (abstract)

**Internal evidence.** Δχ grows on cooling below 70 K. No mobility is measured on the devices; the link is to ref. 46.

**Literature.** In high-quality crystals the electron mobility drops abruptly above 50 K [C-001]. Those are as-grown crystals of another growth and batch, with RRR about 30.

**Alternatives.** Everything else that changes on cooling: resistivity, thermal conductivity, Nernst coefficient.

**Standard practice.** Hall and resistivity on the same device, and a comparison of Δχ against μ over devices (P-2, P-6).

**Strongest reading.** The modulation grows on cooling, in the range where CoSi crystals are known to gain mobility.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3(b), p. 7; C-001
- **Would settle it:** device mobility against temperature, or devices of different RRR.
- **Summary:** Growth on cooling is shown; growth with mobility is inferred from other crystals.

### D-04: field response differs between x' and y'

**Check.** Fig. 3(c) gives +0.074 V/m (x' drive) and -0.185 V/m (y' drive) at 8 T. The temperature is not stated, and the large ratio is not discussed against symmetry.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The two drive directions clearly differ.

### D-05: reflects the Weyl-node distribution

**Claim (verbatim).** "directly reflecting the topological Weyl nodes distribution near the Fermi level." (abstract)

**Internal evidence.** No calculation in a magnetic field, no link from Δχ to node energies or charges, no Fermi-level variation. The argument is an analogy with the linear Hall effect (D-06).

**Literature.** CoSi shows a large Nernst effect from high mobility and phonon drag [C-001].

**Alternatives.** (1) Nernst voltage from Joule-heating gradients: linear in B, odd, quadratic in J, larger at high mobility. At 42 K a 14 T Nernst coefficient of 190 µV/K [C-001] means gradients of order 10² K/m (mK over 10 µm) would give the ~0.02 V/m seen, assuming rough linearity in B. (2) The linear Hall angle, large here, rotating a longitudinal 2ω term into the transverse leads. Both share every listed feature. Neither is tested.

**Standard practice.** P-4, P-6, P-12.

**Strongest reading.** A field-odd, mobility-correlated 2ω signal.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-08
- **Basis:** paper: p. 7-10, Fig. 3; C-001
- **Would settle it:** a field-dependent calculation plus a thermal control separating Nernst and Hall-angle terms.
- **Summary:** No model or control connects the field signal to Weyl nodes, and ordinary thermomagnetic effects match it.

### D-06: carrier polarity and sign

**Claim (verbatim).** "since the second-order response scales quadratically with current, the polarity of the carriers no longer determines the sign of the effect." (p. 9-10)

**Internal evidence.** Asserted. The paper's own estimate, σ_sk ~ n e v_F (eτ/p_F)² τ/τ̃, is third order in the charge, so it changes sign with carrier charge as the linear Hall coefficient does. Quadratic dependence on field does not remove this.

**Literature.** Ref. 34 writes the same estimate [C-004].

**Alternatives.** Not applicable.

**Standard practice.** A particle-hole argument or calculation.

**Strongest reading.** The sign also depends on the scattering chirality and band anisotropy, not on carrier charge alone.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 9-10; C-004
- **Would settle it:** an explicit particle-hole transformation of the skew-scattering conductivity.
- **Summary:** The stated reason is not valid as given; second-order charge transport still depends on carrier charge.

### D-07: field response largely unexplored

**Check.** Ref. 43, which the paper lists only in a compilation, reports the field dependence of the second-harmonic Hall voltage in CoSi itself, odd in normal and in-plane fields [C-002, abstract only].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7; C-002; C-011
- **Would settle it:** a comparison with ref. 43 in the text.
- **Summary:** Prior field-dependent data on the same material are not discussed.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-03
- Registry changes made in this phase: none
