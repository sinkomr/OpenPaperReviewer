# Group E: Mechanism and theory

### E-01: rules out conventional skew scattering

**Claim (verbatim).** "The temperature-induced sign reversal further rules out conventional skew scattering." (p. 8)

**Internal evidence.** The argument assumes one scattering channel and one carrier type, so that only the impurity potential sets the sign.

**Literature.** CoSi has electron and hole carriers with strongly temperature-dependent mobility [C-001]. Nonlinear Hall scaling involves several scattering processes with temperature-dependent weights [C-003].

**Alternatives.** Competing pockets of opposite sign, competing impurity, phonon and side-jump terms, and chemical-potential shift can all reverse a sign.

**Standard practice.** Scaling of E^2ω/E² against σ² over temperature (P-13).

**Strongest reading.** A single temperature-independent impurity mechanism in a single band would not reverse.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 8; C-001; C-003
- **Would settle it:** a multi-term scaling fit on devices of different disorder.
- **Summary:** Multiband and multi-process ordinary transport can also reverse the sign.

### E-02: T dependence excludes a dipole origin

**Check.** The data are in Fig. S3(f), not available. The dipole is already excluded by symmetry (A-02).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8
- **Would settle it:** the supplementary figure.
- **Summary:** The evidence is in the missing supplement.

### E-03: two nodes, +4 and -1, 11 meV

**Claim (verbatim).** "Our density functional theory (DFT) calculations [Fig. 4(a-c)] confirm that CoSi hosts two Weyl nodes close to Fermi level (denoted by W1 and W2), with opposite Chern numbers (+4 and -1, respectively), and are separated in energy by approximately 11 meV." (p. 9)

**Internal evidence.** Fig. 4(b,c) show windings +4 and -1. The Methods do not mention spin-orbit coupling, which a charge of 4 at Γ requires.

**Literature.** Prior calculations with spin-orbit coupling give +4 at Γ, -4 at R, and several Weyl points on each Γ-R line (four per line) [C-005]. Measured spin-orbit splitting near E_F is under 2 meV, an order below DFT [C-001].

**Alternatives.** Not applicable.

**Standard practice.** List all nodes in the energy window with multiplicity, total charge zero, and state the computational settings (P-15).

**Defence.** The Methods say "at least 2 Weyl points", so the two named are not offered as a full list; the omission matters for the weighting argument, which is judged in E-05.

**Strongest reading.** Nodes of these charges exist in DFT. They are not the only two: the point at (0.064, 0.063, 0.064) has cubic-symmetry copies, and the R-point bands carry a Fermi pocket visible in the Fig. 4(a) inset.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9-11, Fig. 4; C-005; C-001
- **Would settle it:** a node table with multiplicities and charges, with spin-orbit coupling stated.
- **Summary:** The charges are plausible, but the two-node picture omits symmetry copies and the R-point states.

### E-04: model gives opposite conductivity

**Claim (verbatim).** "As demonstrated by our model calculations (see Methods), inverting the Chern number inverts the sign of the Magnus Hall conductivity." (p. 9)

**Internal evidence.** Methods show that reversing d(k) reverses the triple product d̂(k)·(d̂(k')×d̂(q)). That step is correct, and since reversing d(k) leaves the band energies unchanged, the skew-scattering part of the conductivity, linear in that rate, changes sign with it. No conductivity is computed and no form of d(k) is given. An isotropic node would give zero second-order response [C-004], so a nonzero χ needs an anisotropy the paper does not specify.

**Literature.** Ref. 34 states that crystal anisotropy is required [C-004].

**Alternatives.** Not applicable.

**Standard practice.** Solve the Boltzmann equation with an anisotropic model or the DFT bands (P-14).

**Strongest reading.** For a given dispersion, the skew contribution is odd in the chirality. This does not show that W1 and W2, which are not mirror images, contribute with opposite signs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods; C-004
- **Would settle it:** a computed χ_xyz(T) from the tight-binding model.
- **Summary:** The sign flip under reversal of d(k) follows for the skew term, but no conductivity or dispersion is given.

### E-05: reversal is two-node thermal competition

**Claim (verbatim).** "We identify this reversal as the spectroscopic signature of the underlying topology, tracing the thermal competition between two energetically separated Weyl nodes with opposite chirality." (p. 10)

**Internal evidence.** No χ(T) is calculated. The weight -∂f/∂E at 11 meV from E_F, relative to its peak, is 0.27 at 50 K and 0.48 at 70 K, where χ is at its positive maximum: the "second node" already contributes. This takes one node to lie at E_F. Each W2 point has charge magnitude 1 against 4, but it has symmetry copies; the paper does not count them or compute either contribution, so why the second should win is not shown.

**Literature.** More states lie in the window than the two counted (E-03) [C-005].

**Alternatives.** Two-carrier transport [C-001], competing scattering processes [C-003], thermoelectric sign changes.

**Standard practice.** A quantitative χ(T) (P-6, P-14).

**Strongest reading.** A hypothesis compatible with a sign change.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 6, 9-10; C-005; C-001
- **Would settle it:** a calculated χ(T) from all states near E_F that reproduces the zero near 135 K without adjustment.
- **Summary:** No calculation supports the two-node account, and ordinary multiband explanations are open.

### E-06: 11 meV against peak separation

**Check.** The extrema of Fig. 2(e) sit near 70 K and 185 K (separation ~115 K). No relation says an energy separation should equal the distance between extrema in temperature.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 9, Fig. 2(e)
- **Would settle it:** the calculated χ(T).
- **Summary:** A numerical coincidence with no derivation.

### E-07: estimate agrees with the data

**Claim (verbatim).** "the estimate gives σ_sk ∼ 10−2 τ τ̃−1 AV−2 , providing a reasonable agreement with experimental data" (p. 9)

**Internal evidence.** Recomputed: n = 10²⁶ m⁻³, v_F = 10⁵ m/s, τ = 10⁻¹³ s and k_F from n give 1.8×10⁻² τ/τ̃ A/V². Agreement with 5×10⁻³ needs τ/τ̃ ≈ 0.3.

**Literature.** Ref. 34 uses τ/τ̃ = 0.01 for its material estimate [C-004]; ref. 31 takes 0.1 for Weyl semimetals [C-006]. These give 2×10⁻⁴ to 2×10⁻³; the upper end is within a factor of about three of the plotted value, which for an order-of-magnitude estimate is reasonable. The failing is the experimental number it is compared with (C-01).

**Alternatives.** Not applicable. If χ is the scale implied by Fig. 2(d) (C-01), τ/τ̃ would have to be about 2 (half-difference) to more than 30 (single component).

**Standard practice.** State τ/τ̃ and an independent basis for it (P-14).

**Strongest reading.** The estimate does not exclude a skew contribution at the plotted scale if τ/τ̃ is large.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-01
- **Basis:** paper: p. 9; C-004; C-006
- **Would settle it:** τ/τ̃ from a calculation or a scaling fit.
- **Summary:** The comparison uses a χ scale that does not follow from the plotted voltages, and the skew ratio needed is not stated.

### E-08: Magnus skew scattering is the mechanism

**Claim (verbatim).** "Theoretical analysis attributes the nonlinear Hall conductivity to skew scattering of self-rotating electron wave packets, whose chirality is dictated by the underlying band topology" (abstract)

**Internal evidence.** Rests on exclusion (E-01, E-02), a sign argument (E-04, E-05) and an estimate (E-07). The intrinsic origin of the voltage is itself open (B-05).

**Literature.** Inversion-symmetric-impurity skew scattering from band chirality is a proposed mechanism [C-004]; that does not show it acts here.

**Alternatives.** Thermoelectric and Nernst voltages, ordinary impurity skew scattering and side jump [C-003].

**Standard practice.** Disorder scaling and a quantitative calculation (P-6, P-13).

**Strongest reading.** A candidate mechanism.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** B-05, E-05
- **Basis:** paper: p. 8-10; C-003; C-004
- **Would settle it:** the B-05 controls, then a scaling analysis and a computed χ_xyz(T).
- **Summary:** The attribution is a hypothesis; no measurement discriminates it from ordinary mechanisms.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 5 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-08
- Registry changes made in this phase: none
