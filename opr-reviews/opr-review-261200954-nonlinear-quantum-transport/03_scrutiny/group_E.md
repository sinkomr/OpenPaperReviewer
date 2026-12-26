# Group E: Phase shift relative to SdH

Re-read before judging: Sec. III.C, Fig. 1(b–d) at 300 dpi with insets, S6.F.

### E-01: Approximately π/2 phase shift at low field

**Claim (verbatim).** "In the low-field range, the nonlinear oscillations exhibit an approximately π/2 phase shift relative to the linear Shubnikov-de Haas oscillations." (Abstract)

**Internal evidence.** In Fig. 1(b–d), the three dashed lines at ≈ 1.6 T (ρxx minimum near ν = 4: 6.37/1.6 = 3.98), ≈ 1.85 T (ρxx maximum) and ≈ 2.1 T (ν = 3 minimum: 6.37/2.1 = 3.03) fall near zeros or small values of R2ω_xxx and R2ω_yxx, with second-order extrema on the flanks. This is the quarter-period offset claimed, for this interval. Sec. III.C extends the claim to |B| < 3 T; the insets (|B| < 1.4 T) show oscillations of matching period, but no phase is extracted (no plot against 1/B, no fitted phase, no uncertainty). The text and conclusion qualify it as "approximately" and "over selected low-field intervals" (P-22), and Sec. III.C says the phase departs from a quarter cycle at higher fields.

**Literature.** Not needed for the observation.

**Alternatives.** Not applicable to the observation (see E-02 for meaning).

**Standard practice.** A phase obtained from the oscillatory parts against 1/B over a stated window would be usual (P-30, P-15); optional given the qualified wording.

**Strongest reading.** As written, for the 1.6–2.1 T interval marked, with the wider range |B| < 3 T plausible from the insets but not quantified.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-02: π/2 phase shift confirms a symmetry-breaking spin texture

**Claim (verbatim).** "Therefore, observing the π/2 phase shift confirms the presence of a symmetry-breaking spin texture." (Sec. III.C)

**Internal evidence.** The argument in Sec. III.C is that the second-order response is the energy derivative of a transport weight (S6.F, E-03), so it vanishes at ρxx extrema and peaks on the flanks. That is what yields the π/2 offset. The argument holds for any second-order response proportional to ∂(transport weight)/∂E_F or ∂ρ/∂n, whatever its microscopic origin. The spin texture enters only as the paper's explanation of why the derivative is non-zero; the phase itself does not discriminate. The paper also states that the phase departs from π/2 at higher fields, as transport weight and derivative mix, so the phase is not a fixed signature.

**Literature.** In a gated GaAs 2DEG, second-order responses were modelled as R(2) ∝ Rxx ∂Rxy/∂n, i.e. a density derivative, by capacitive modulation of the density, with no spin-orbit coupling involved [C-001]. Such a response is also quarter-period shifted from the SdH oscillations. Theory links nonlinear SdH phases to spin textures, but through relative phases and beating patterns between model regimes [C-004], not through a π/2 offset from linear SdH.

**Alternatives.** Gate-capacitive density modulation [C-001]; any heating or self-gating mechanism proportional to ∂ρ/∂n. The paper tests none of them (P-53).

**Standard practice.** To attribute the phase to spin texture, show a property that a density-derivative mechanism would not produce: dependence on SOI strength (gate-tuned Rashba), on in-plane field, or on gate capacitance.

**Strongest reading.** The π/2 shift shows that the second-order signal behaves as an energy or density derivative of the linear transport weight near these fillings.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III.C; S6.F; C-001; C-004
- **Would settle it:** a measurement in which the spin texture is varied (in-plane field or gate-tuned Rashba coupling) at fixed density derivative, or with gate capacitance varied at fixed spin texture.

### E-03: Second-order response is an energy-differential quantity

**Check.** Eq. (S24) shows, in a relaxation-time reduction, that the ordinary second-order term at T = 0 reduces to −K(1)(µ) + ∂K(2)/∂ε at µ: an energy derivative of a transport weight. That is a standard property of second-order kinetic responses, and the claim is about the model.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group E summary

- Verdicts: 2 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02 (G-01)
- Registry changes made in this phase: none
