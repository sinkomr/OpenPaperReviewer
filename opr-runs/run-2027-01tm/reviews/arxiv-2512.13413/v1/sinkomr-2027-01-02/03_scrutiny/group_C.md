# Scrutiny, group C: Theory

### C-01: Lone-pair polarization field

**Claim (verbatim).** "This structure breaks inversion symmetry and generates a significant intrinsic electric polarization field, E , oriented along the x-axis." (Sec. 6.2, p.19-20)

**Internal evidence.** Asserted here; no calculation or measurement in v1. The text attributes the field to the crystal structure.

**Literature.** Bulk chiral Te belongs to the nonpolar point group D3, which forbids a bulk polarization along x as an equilibrium property. The same source gives point group C2 for 2D Te, which permits polarization along x from surfaces [C-005]. The authors' earlier paper reports a DFT polarization of about ±18 µC/cm² along x for a two-layer film [C-010].

**Alternatives.** A polarization in a two-layer calculation need not give a uniform internal field in a 10-20 nm degenerate film, where free carriers screen it.

**Standard practice.** State which symmetry permits the vector, for the measured thickness, and estimate the screened field (P-14).

**Strongest reading.** Symmetry allows a surface-related in-plane polarization along x in a thin film.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 6.2; C-005; C-010
- **Would settle it:** A calculation of the screened in-plane field at the measured thickness and density, or a measurement of it.
- **Summary:** Bulk Te is in a nonpolar class; a thin film may permit a surface-related polarization, but none of this paper's evidence establishes a uniform field acting on the carriers.

### C-02: Drift-Zeeman interaction

**Claim (verbatim).** "We identify its source as a novel magnetoelectric spin interaction, which emerges from the interplay between Te’s intrinsic polarization electric field" (Sec. 3.2, p.11)

**Internal evidence.** SI Eq. (52) has two terms from the same second-order expression; the one depending on position is discarded as not gauge invariant, which says the truncated calculation is not gauge invariant, so the retained term is not thereby established. The denominator (2λk)³ is replaced by a bandwidth Δ³ "if the chemical potential is not too close to the Weyl node", while the paper places the effect near the node. Dropping the term leaves γ with no value: λ, Δ and E are never given numbers, so the size of the splitting cannot be compared with anything. A uniform static field in a metal in equilibrium is also screened.

**Literature.** The premise E depends on C-01 [C-005].

**Alternatives.** The data need no new spin coupling: see E-01.

**Standard practice.** A gauge-invariant derivation, a number for the splitting, and an independent signature (P-6).

**Strongest reading.** Symmetry would allow a term of this form in a polar film; its size and relevance are unknown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: SI Sec. 2; C-005
- **Would settle it:** A gauge-invariant calculation with a numerical estimate of γEB against λkF, and a spectroscopic or oscillation-frequency test.
- **Summary:** The derivation drops a same-order term, replaces the energy denominator by hand, gives no magnitude, and no measurement detects the spin splitting.

### C-03: Quantum-geometric diffusion lowers R with field

**Claim (verbatim).** "We show that the time integral of the velocity auto-correlations promoted by the quantum metric between the spin-split conduction bands enhance diffusion, thereby reducing the resistance." (Abstract)

**Internal evidence.** Take d = (λ⊥kx, 0, λzkz − h), h = γz Ex By, which is the paper's Hamiltonian for B along y, ky = 0. Then (Δε)² = 4|d|² and gzz = (1/4)|∂d̂/∂kz|² = λz² dx²/(4|d|⁴). So (Δε)² gzz = λz² dx²/|d|² ≤ λz². It is bounded, and B only enters as a shift of kz. The paper instead holds gzz at its B = 0 value ("If we neglect the B dependence of the quantum metric"), so the B² growth of (Δε)² survives; that neglected dependence cancels it. The reviewer's Fermi-surface integral, summed over both bands, is independent of h, with or without a k² term, while μ lies above the shifted node (checked again in Phase 7, analytically and numerically). For a field component along z, dy opens a gap and the term can vary, but stays ≤ λz².

**Literature.** The algebra uses only the paper's Eqs. (4), (62) and (63).

**Alternatives.** Not applicable to a derivation.

**Standard practice.** Evaluate every factor at the same field (P-13).

**Strongest reading.** The metric term adds a zero-field interband conductivity; it does not produce the −B² resistance for B along y.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: SI Eqs. (62)-(63); paper: Eq. (6)
- **Would settle it:** Recompute Eq. (6) with gzz(k, B) and show the resulting field dependence.
- **Summary:** With the paper's own band splitting and quantum metric evaluated at the same field, the geometric term does not depend on B for B normal to the film.

### C-04: Saturation in the quantum limit

**Claim (verbatim).** "quantum geometric contribution diffusion, Dij ∝ gµν (∆En )2 ∼ n, saturates, suppressing the GNMR." (Sec. 3.3, p.14)

**Internal evidence.** With g ∝ ℓB² ∝ 1/B and (ΔE)² ∝ nB, where n is the Landau index, the product is ∝ n with no explicit B dependence. The paper presents this as an expectation ("is expected to be suppressed", p.14). A saturated term would end the fall in resistance but not produce the measured upturn, and no calculation is shown.

**Literature.** None cited.

**Alternatives.** Ordinary quantum oscillations and positive MR.

**Standard practice.** A Landau-level calculation (P-6).

**Strongest reading.** A heuristic.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-03
- **Basis:** paper: Sec. 3.3
- **Would settle it:** An explicit Landau-level conductivity calculation.
- **Summary:** A scaling heuristic for the end of the negative MR, with no calculation; it inherits the problem of C-03, and no other conclusion rests on it.

## Group C summary

- Verdicts: 0 Supported, 0 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03
- Registry changes made in this phase: none
