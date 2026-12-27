# Group E: Monte Carlo simulations

### E-03: Model includes random exchange, bulk DMI, cubic anisotropy and Zeeman terms

**Claim (verbatim).** "Here, a randomly varying exchange field was incorporated to mimic the site disorder present in the sample, in addition to other skyrmion stabilizing interactions such as bulk-type DMI, cubic anisotropy, and Zeeman terms." (Results, p. 4–5)

**Internal evidence.** The supplement's description of the same simulations lists "a randomly varying exchange field, bulk-type DMI, and Zeeman term, with constants A, D, and H" (Supp. Fig. 1 caption), and the parameter box gives A, D, H and Ms only. No anisotropy constant, disorder distribution or amplitude, lattice size, boundary conditions, temperature or number of Monte Carlo steps is given (P-29). The two descriptions disagree on whether cubic anisotropy was included.

**Literature.** None cited.

**Alternatives.** Not applicable.

**Standard practice.** A full parameter list sufficient to rerun the simulation (C-AVAILABILITY 2).

**Strongest reading.** The simulations included a random exchange field, bulk DMI and Zeeman energy; anisotropy and disorder strength are unspecified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5; paper: Supp. Fig. 1 caption and parameter box
- **Would settle it:** the full model and parameter list, including the anisotropy constant and disorder amplitude.
- **Summary:** The supplement's model omits cubic anisotropy and gives no disorder amplitude.

### E-01: Simulations show skyrmioniums with similar transitions

**Claim (verbatim).** "Monte Carlo simulations of the disordered skyrmion state revealed skyrmionium structures with similar transitions occurring through vortices with fractional topological charges (Fig. 4)." (Results, p. 4)

**Internal evidence.** Fig. 4 shows a simulated skyrmionium-like tube and four slices (the caption says "b-g"; only b–e exist). No fractional Q is calculated for any simulated vortex. Calculation from the Supp. Fig. 1 parameters: LD = 4πA/D = 4π × 10⁻¹¹ J/m / 3.93 × 10⁻³ J/m² = 32 nm; saturation field μ0HD = D²/(2A Ms) = (3.93 × 10⁻³)² / (2 × 10⁻¹¹ × 10⁶) = 0.77 T, so H = 0.14 T is h ≈ 0.18 HD; μ0Ms = 1.26 T. The sample has a helical period 2π/q0 = 121 nm, 4πMs = 1900 G (0.19 T), and a skyrmion phase at 0.015–0.035 T. The simulation is a generic chiral magnet with a period four times shorter, magnetization about seven times larger, at a reduced field where bulk skyrmions are metastable. The same A, D and Ms were used for the phantoms of [21] [C-001]. "Similar" is not quantified.

**Literature.** Skyrmioniums in bulk-DMI models are known ([65] [C-003], [66] [C-004]), so their appearance in such a model is expected.

**Alternatives.** That skyrmioniums arise from the initial state or the low reduced field and not from disorder; no run without disorder is reported.

**Standard practice.** P-29: matched or reduced-unit-matched parameters, controls without disorder, statistics over runs.

**Strongest reading.** One simulation of a generic disordered bulk chiral magnet contains a skyrmionium-like structure that merges with neighbouring domains through vortex-like points.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** E-03
- **Basis:** paper: Fig. 4; paper: Supp. Fig. 1 parameter box; C-001
- **Would settle it:** Q values for simulated vortices, a disorder-free control, and parameters scaled to the sample's period and field.
- **Summary:** A skyrmionium-like structure appears in a generic simulation, not one matched to the material; fractional Q is not computed.

### E-02: Field perturbations eliminate the structures in simulation

**Claim (verbatim).** "Field-induced perturbations, through in-plane ordering processes, were shown to eliminate the structures, suggesting the existence of the skyrmion bundles to be metastable in nature, consistent with experimental observations." (Results, p. 5)

**Internal evidence.** No figure, table or description of the perturbation protocol is given in the main text or supplement.

**Literature.** [66] [C-004] reports, for a 2D model and a 50 nm film, skyrmionium decay "induced by a tilted magnetic field", which makes the claim plausible but does not substitute for the simulation said to be done here.

**Alternatives.** Not assessable without the data.

**Standard practice.** Show the result.

**Strongest reading.** Asserted only.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5 (no figure); C-004
- **Would settle it:** the simulated field protocol and the before/after configurations.
- **Summary:** The simulated elimination of the structures is stated but not shown.

## Group E summary

- Verdicts: 0 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02 (C-02, F-03)
- Registry changes made in this phase: none
