# Phase 3: Group A, Premises: topology, Floquet state and prior work

### A-01: monopole curvature of a Weyl node

**Claim (verbatim).** "Each resulting Weyl node carries a Berry monopole charge 𝐶 = ±1 and produces a curvature flux that diverges as Ω ∼ C/2𝑘 2 near the nodal point" (Introduction, p. 3)

**Internal evidence.** Standard form of the curvature of an isotropic linear Weyl node.

**Literature.** Agrees with the review of Armitage et al. [C-007] and with Burkov [C-001].

**Alternatives.** None that matters for this statement.

**Standard practice.** Nothing further needed. (Checklist P-6.)

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001; C-007
- **Summary:** Standard property of Weyl nodes.

### A-02: pocket size dilutes the curvature flux

**Claim (verbatim).** "A small pocket tightly enclosing the node samples this intense curvature at the monopole core and yields a strong anomalous photocurrent. A larger pocket progressively incorporates regions of weaker curvature, diluting the Berry curvature integral and diminishing the response." (Introduction, p. 3; also pp. 2, 4–5)

**Internal evidence.** The same page says the net flux enclosed by the pocket sets the response. By Gauss's theorem the flux of a monopole field C k̂/2k² through any closed surface around it is 2πC (C/2k² × 4πk²), whatever the radius. Enlarging a pocket does not reduce it.

**Literature.** Armitage et al. [C-007] state that the Berry flux through any surface enclosing the node is 2πC. Burkov [C-001] finds the intrinsic anomalous Hall conductivity of a Weyl metal to be set by node positions and charges and (almost) independent of the Fermi surface when E_F is near the nodes. The paper's own Δk formula matches the E_F-independent conductivity quoted in [C-002] and [C-003].

**Alternatives.** A Fermi-level dependence can arise from deviations from linear dispersion, from merged pockets, from Pauli blocking of the transitions, or from photocarrier velocity and scattering terms. None of these is modelled.

**Standard practice.** A kinetic calculation of the photocurrent for the pumped state as a function of E_F (P-13). (Checklist P-6, P-7.)

**Strongest reading.** The photocurrent may depend on E_F for other reasons; the stated geometric reason does not hold.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 3; C-001; C-007
- **Would settle it:** A derivation of J_Y(E_F) for the interband-pumped system that includes the Fermi-surface and occupation terms.
- **Summary:** The flux through a pocket enclosing a monopole does not depend on pocket size.

### A-03: pocket integral gives Δk/k_F²

**Claim (verbatim).** "the Berry curvature integral over the Fermi pocket scales as Δ𝑘/𝑘𝐹2 ," (SI S2, p. 19)

**Internal evidence.** SI S7 evaluates the integral itself: ∫0..kF (C/2k²) 2πk dk = πC ln(k_F/k_0) (Eq. S3), which increases logarithmically with k_F. Eq. S4 then states Δk/k_F², described as a Taylor expansion, with no steps. Expanding ln(k_F/k_0) about k_F0 gives a term +δk/k_F0, of the opposite sign. The integral is also written in two dimensions while the density relation used is three-dimensional.

**Literature.** No source is cited for the form.

**Alternatives.** None needed; this is algebra.

**Standard practice.** A derivation from the stated integral to the stated result. (Checklist P-7.)

**Strongest reading.** Δk/k_F² is the local curvature at radius k_F times a length, an ansatz, not the pocket integral.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI Eqs. S2–S4
- **Would settle it:** A derivation of Eq. S4, or its replacement.
- **Summary:** The paper's own integral is logarithmic and increasing, not 1/k_F².

### A-04: one Fermi-surface integral for four effects

**Claim (verbatim).** "all of which share the same Berry curvature integral over the Fermi surface as their mathematical origin" (Introduction, p. 2)

**Internal evidence.** The sentence lists the photogalvanic, anomalous Hall and nonlinear Hall effects.

**Literature.** Sodemann and Fu [C-006], cited as [12], state that the nonlinear Hall effect is set by the first moment (dipole) of the Berry curvature, unlike the conventional Hall conductivity, which is its zeroth moment.

**Alternatives.** None that matters for this statement.

**Standard practice.** Nothing further needed. (Checklist P-7.)

**Strongest reading.** These effects all involve Berry curvature, through different integrals.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-006
- **Would settle it:** Rewording to "all involve the Berry curvature".
- **Summary:** The cited work distinguishes the dipole from the integral.

### A-05: gate control of optical observables not previously shown

**Claim (verbatim).** "in topological semimetals, this geometry is sampled over Fermi pockets, suggesting electrical control by Fermi surface tuning, yet such control has remained largely limited to DC transport" (Abstract)

**Internal evidence.** The introduction repeats that the principle has not been extended to dynamic optical observables.

**Literature.** Reference [20] of the paper [C-003], an earlier preprint, reports electrical tuning of THz emission from gated 40 nm Cd3As2, about 60% at 90 V under circular pumping, and tunable chiral THz emission from Cd3As2. The paper calls [20] "our previous work" (p. 4) and cites it for mechanism and component separation, not as prior gate control. Its Fig. 3e traces reproduce those of Fig. 2a here (extrema agree within about 0.05 field units), and its quoted 60% matches the abstract here.

**Alternatives.** None that matters for this statement.

**Standard practice.** Stating what is new relative to [20]. (Checklist P-8.)

**Strongest reading.** Gate control of Berry-curvature-attributed THz emission is not widely established; it was already reported in [20].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003
- **Would settle it:** A statement of which data and results are new relative to arXiv:2501.16498.
- **Summary:** The cited preprint [20] already reports the gate tuning; the paper does not say so.

### A-06: circular pumping at 800 nm creates Floquet–Weyl states

**Claim (verbatim).** "Its pair of symmetry-protected Dirac nodes can be split into Weyl nodes of opposite chirality when time reversal symmetry is broken by circularly polarized photoexcitation, dressing the bands into Floquet Weyl states" (Introduction, p. 3)

**Internal evidence.** No measurement here probes the band structure or node splitting. Order of magnitude with the stated pump (1.02 mJ/cm², 35 fs, 800 nm): peak intensity about 2.9×10¹⁴ W/m², vacuum field about 4.7×10⁸ V/m, so Δk = e² v E²/ħ²ω³ ≲ 6×10⁷ m⁻¹ with v = 1.5×10⁶ m/s, against k_F = 2.1×10⁸ m⁻¹ (SI S2). This is an upper estimate.

**Literature.** Theory supports splitting under circular driving [C-008] (Na3Bi, first principles) and [C-009] (bicircular light). Murotani et al. [C-002] (9 µm interband pump, Hall response to a THz probe field, a different experiment from this one) find the Floquet–Weyl contribution in Cd3As2 minor compared with field-assisted photocurrent.

**Alternatives.** Photocarrier anomalous velocity, field-assisted injection, shift and photon-drag currents, photothermoelectric currents. Only some are addressed, by the quarter-wave-plate fit.

**Standard practice.** A spectroscopic signature of the Floquet state, or a sub-gap pump (P-13). (Checklist P-13.)

**Strongest reading.** Circular light can in principle split the nodes; that it does so measurably and dominates here is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-002; C-008; C-009
- **Would settle it:** Pump-photon-energy and fluence dependence of E_Y, with a sub-gap (mid-infrared) pump.
- **Summary:** The Floquet state is assumed; work on the same material, in a different geometry, found it minor under interband pumping.

## Group A summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03, A-06
- Registry changes made in this phase: none
