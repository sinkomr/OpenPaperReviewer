# Group B: Electrodynamics of the YBCO films

### B-01: Strongly negative ε′ following Eq. 1

**Check.** Fig. 2b shows ε′(ν) at 5 K reaching about −5 × 10^5 near 7 cm-1 with the Eq. 1 curve through the points; Fig. 3a shows ε′(7.2 cm-1) ≈ −4.9 × 10^5 at 5 K. Eq. 1 is the textbook London (condensate) response [10]. No residuals or fit ranges are given (P-32), which matters little for this routine statement.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: λL(0) ≈ 0.30 µm

**Claim (verbatim).** "Extrapolation of λL(T) to zero temperature gives λL(0) ≈ 0.30 µm for the present 30-nm-thick YBa2Cu3O7−δ films." (Sec. III.A)

**Internal evidence.** Recomputed from B-01: ε′ = −(νpl/ν)^2 = −4.9 × 10^5 at 7.2 cm-1 gives νpl ≈ 7.2 × 700 ≈ 5040 cm-1, and λL = 1/(2πνpl) ≈ 3.2 × 10^-5 cm ≈ 0.32 µm at 5 K, consistent with the plotted λL ≈ 0.30 µm in Fig. 3c. No uncertainty is given and the extrapolation procedure from the lowest point (5 K, T/Tc ≈ 0.06) is not stated (P-21, P-33); the extrapolation is short, so its effect is small.

**Literature.** See B-04.

**Alternatives.** If the two films differ (A-02), the value is an average. For a 30-nm film much thinner than λ, Eq. 1 gives the intrinsic λ only if the film thickness is right; thickness is from XRD on a control sample (P-28).

**Standard practice.** A value with uncertainty including thickness error would be normal; optional for the conclusions.

**Strongest reading.** λL(0) ≈ 0.3 µm, internally consistent, uncertainty unstated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-03: λ(0) values quoted from de Vaulchier et al.

**Claim (verbatim).** "these authors obtained λ(0) ≈ 1750 Å (0.175 µm) for a high-quality film, while a lower-quality film exhibited λ(0) ≈ 3600 Å (0.36 µm)." (Sec. III.A)

**Internal evidence.** Citation only.

**Literature.** The abstract of [26], opened in this run, gives "λ(0) = 1570 Å" for the high-quality film and "λ(0) = 3400 Å" for the lower-quality film [C-005]. Both numbers in the paper differ from these. The full text, not reached, could contain other values (for example from a different analysis), so the mismatch is with the abstract.

**Alternatives.** Transcription error, or values from a different part of [26].

**Standard practice.** Quoted values should match the source (P-38).

**Strongest reading.** [26] reports a high-quality film with λ(0) well below 0.2 µm and a lower-quality film with λ(0) ≈ 0.34 µm; the specific numbers quoted are not those in its abstract.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.A p. 4; C-005
- **Would settle it:** checking the values against the full text of [26] and correcting them.

### B-04: 0.30 µm not anomalous for thin films

**Claim (verbatim).** "Thus, our value λL(0) ≈ 0.30 µm should not be regarded as anomalously large for a YBCO thin film; rather, it falls within the experimentally observed range of penetration depths reported for thin-film samples." (Sec. III.A)

**Internal evidence.** Rests on B-02 and on the comparison values.

**Literature.** The abstract of [26] gives λ(0) = 3400 Å for a lower-quality YBCO film [C-005], close to 0.30 µm, so the comparison holds even with the abstract's values. The single-crystal range attributed to [25] could not be checked; its abstract describes a measurement of the change in λ(T), not of λ(0) [C-006].

**Alternatives.** None needed for this modest statement. The source also links the larger λ(0) to lower film quality, which the paper acknowledges ("depend strongly on film quality").

**Standard practice.** Adequate.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-05: Linear-in-T superfluid density, consistent with d-wave

**Claim (verbatim).** "In YBCO, [νpl SC(T)]^2 decreases approximately linearly with temperature at low T/Tc, the behavior that is consistent with the d-wave symmetry of the SC order parameter in YBCO." (Sec. III.A)

**Internal evidence.** Fig. 3d (inset) shows YBCO points at T/Tc ≈ 0.06, 0.22, 0.33, 0.45 lying close to the dashed straight line, then falling below it. That is four points below T/Tc ≈ 0.5, with no error bars and no fit statistics; a T^2 form with a slightly different intercept is not excluded by eye. The contrast with the flat MoRe curve (B-06) is clear.

**Literature.** Linear λ(T) is the established signature of clean d-wave YBCO in crystals [25] and high-quality films; the abstract of [26] states that lower-quality films with λ(0) ≈ 0.34 µm show T^2 dependence, attributed to extrinsic disorder [C-005], and the abstract of [25] says the linear term is often absent in thin films because of defects [C-006]. The present film (λ(0) ≈ 0.30 µm) resembles the lower-quality case, so a linear term is possible but not the expected default.

**Alternatives.** Disorder-induced T^2 behaviour (dirty d-wave); a T dependence that reflects film inhomogeneity or differences between the two films (A-02). Not tested by a fit comparison (P-16, P-31).

**Standard practice.** A fit of linear and power-law forms to [νpl]^2(T) with uncertainties, using more low-T points, is normal for this claim.

**Strongest reading.** The superfluid density decreases with temperature at low T/Tc much faster than in the fully gapped MoRe film, which is consistent with a nodal gap; that the decrease is linear rather than T^2 is not established.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d; C-005; C-006
- **Would settle it:** more data points below 30 K with uncertainties and a comparison of linear versus T^2 fits.

### B-06: YBCO vs MoRe temperature dependence differs qualitatively

**Check.** Fig. 3d shows MoRe [νpl]^2 flat below T/Tc ≈ 0.5 (two-fluid fit), YBCO falling steadily; Fig. 3c the corresponding λL. The MoRe data are from [11,12], whose abstracts confirm such data exist [C-001, C-002].

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-07: Residual sub-gap σ at 5 K consistent with earlier YBCO data

**Check.** Fig. 2a and 6a show σ at 5 K of ≈ 12 × 10^3 S/cm at 7 cm-1 falling to ≈ 1–2 × 10^3 S/cm above 25–30 cm-1, clearly above zero. Consistency with earlier YBCO THz data is cited to [14], read here only as an abstract that discusses the d-wave gap but not this specific behaviour [C-009]; the statement is standard in the field but the literature half is unverified here.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group B summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01 (C-08), B-05 (C-09)
- Registry changes made in this phase: none
