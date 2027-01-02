# Phase 3: Group D, Theory and model

### D-01: Boltzmann expression for α

**Claim (verbatim).** "the nonlinear magnetization coefficient αijk for a time-reversal-symmetric (nonmagnetic) system can be written as" (p. 3, Eqs. (2)–(4))

**Internal evidence.** Equations are stated; the derivation is in SVIII. α ∝ τ is required for a T-odd response to E² in a time-reversal-symmetric metal, and Eq. (4) is the standard Christoffel form of a metric.

**Literature.** Not checked against [15] or [64] term by term.

**Alternatives.** Disorder (side-jump, skew) contributions are not included; C-002 finds such terms important for the analogous nonlinear Hall effect.

**Standard practice.** Derivation supplied.

**Strongest reading.** A plausible intrinsic-band semiclassical expression.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. (2)-(4)
- **Would settle it:** The derivation in SVIII.
- **Summary:** Derivation is in the unavailable supplement; form (α ∝ τ) is what relaxation-time theory gives.

### D-02: Effective model inherits WTe2 symmetry

**Claim (verbatim).** "we establish an effective model that inherits the same symmetry constraints as WTe2" (p. 4, Eq. (5))

**Internal evidence.** H′ preserves time reversal (checked: k_a and the spin Pauli matrices are both odd) and removes the listed symmetries. The model has a gap (α = 0 below about 0.08 eV) and is two-dimensional, while the device is a ~7 nm semimetal flake.

**Literature.** [17] introduces a tilted Dirac model for bilayer WTe2 [C-013]; the present parameters (t/v = 0.3, m = 0.1 eV) are not tied to a measurement.

**Alternatives.** Not applicable.

**Standard practice.** State which features of WTe2 the model does not reproduce.

**Strongest reading.** A minimal model with low enough symmetry to allow α_caa.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (5), Fig. 4b; C-013
- **Would settle it:** A first-principles or fitted multilayer band structure.
- **Summary:** A generic gapped model with broken mirrors; parameters are not fitted to the 7 nm WTe2 device.

### D-03: Orbital exceeds spin in the model

**Check.** At εF = 0.2 eV the orbital curve is −4.8×10¹⁶ and the ×10 spin curve about −0.2×10¹⁶, a ratio near 250. The statement holds for this model and parameter set.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Summary:** Read from Fig. 4b, the ratio at 0.2 eV is about 250, allowing for the ×10 on spin.

### D-04: Computed magnetization values

**Check.** Orbital: 4.8×10¹⁶ × 1.1×10⁻¹² s × (5×10³ V/m)² = 1.32×10¹² µB/m² = 1.32×10⁻⁶ µB/nm². Spin: 0.019×10¹⁶ × 1.1×10⁻¹² × 2.5×10⁷ ≈ 5×10⁻⁹ µB/nm². Both agree.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, p. 5
- **Summary:** Recomputed from Fig. 4b with τ = 1.1 ps and E = 5×10³ V/m.

### D-05: Magnetization large enough to be detected

**Claim (verbatim).** "Therefore, this magnitude of magnetization is sufficient to be detected by our high-precision SMOKE spectroscopy" (p. 5)

**Internal evidence.** Asserted. The paper gives a magnetization and a noise floor in radians with no conversion between them.

**Literature.** Two opened sources give very different scales. Monolayer CrI3 at 633 nm gives about 5 mrad [C-008]; with ~15 µB/nm² (recalled moment and lattice constant) 1.3×10⁻⁶ µB/nm² would give ~0.5 nrad per layer, below the 10 nrad floor. Monolayer MoS2 probed near its exciton gives ~100 µrad measured (20–30 µrad estimated) for a valley magnetization of about 4×10⁻¹¹ A, that is 4×10⁻⁶ µB/nm² [C-004]; on that scale the same value would give about 6–30 µrad, above both the floor and the measured 0.39 µrad.

**Alternatives.** Kerr response per unit moment depends on material, wavelength and substrate; the two scales differ by more than four orders of magnitude, so neither settles the question for WTe2.

**Standard practice.** Compare the measured angle with one calculated for this material, wavelength and stack (P-22), as C-006 does.

**Strongest reading.** The model gives a nonzero magnetization that could be detectable; whether it is, or accounts for the data, is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 5; C-008; C-004
- **Would settle it:** A calculated Kerr angle for the model magnetization in the device's optical stack, compared with Fig. 3d.
- **Summary:** No magnetization-to-angle conversion is given, and published scales from other materials are too far apart to supply one.

### D-06: Orbital contribution dominates the measured magnetization

**Claim (verbatim).** "this nonlinear magnetization is dominated by the orbital contribution" (Abstract; p. 1)

**Internal evidence.** Fig. 4b for one parameter set. No experiment distinguishes spin from orbital, and the optical response per unit of each is not computed.

**Literature.** Orbital dominance in current-induced magnetization has precedent in weak-spin-orbit MoS2 [C-004]; WTe2 has strong spin-orbit coupling, as the paper says.

**Alternatives.** See C-04 for non-magnetic origins.

**Standard practice.** Parameter dependence of the ratio (P-12).

**Strongest reading.** In the effective model the orbital part of α_caa is much larger than the spin part.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: Fig. 4b
- **Would settle it:** A material-specific calculation with a Kerr response for both parts, or a measurement that distinguishes them.
- **Summary:** Shown only for a toy model; no measurement separates spin from orbital.

### D-07: Orbital part linked to quantum Christoffel symbol

**Claim (verbatim).** "this orbital contribution is intrinsically related to the quantum Christoffel symbol" (p. 5; abstract)

**Internal evidence.** Eq. (3) writes the orbital polarizability as an interband-orbital-moment term plus a Christoffel term. Fig. 4b plots only their sum.

**Literature.** Not needed for this point.

**Alternatives.** The moment term may dominate, in which case the computed orbital response has little to do with the Christoffel symbol.

**Standard practice.** Show the decomposition that the interpretation rests on.

**Strongest reading.** The semiclassical orbital coefficient contains a Christoffel-symbol term.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (3)
- **Would settle it:** Plot the two terms of F^O separately in Fig. 4b.
- **Summary:** Only one of two orbital terms contains the symbol, and its share is never evaluated.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01, D-06, D-07
- Registry changes made in this phase: none
