# Group B: Theory and assumptions

### B-01: Isolated MZM in the r < 1/2 regime

**Check.** Ref. [39] states that for r < 1/2 the Majorana-coupled conductance grows on cooling and reaches 2e²/h at T = 0, with 2e²/h − G ∝ T^((2−4r)/(1+2r)) [C-001]; Ref. [41] applies this to a vortex [C-002]. Eq. (1) matches. It holds for a single Majorana channel below its crossover scale.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001; C-002
- **Summary:** Matches the cited theory, within its stated conditions.

### B-02: Ordinary resonance is only suppressed

**Claim (verbatim).** "By contrast, an ordinary vortex-core resonance remains part of the local sample spectral density, dressed by environmental low-energy suppression." (Sec. I, p. 2)

**Internal evidence.** Asserted, then built into Eq. (3).

**Literature.** Refs. [39] and [41] say a trivial zero-energy state generically splits and is suppressed, but with symmetric couplings it flows like a Majorana [C-001, C-002]. This paper itself says an undercoupled channel becomes more visible (Sec. VI).

**Alternatives.** An ordinary resonance with Γt < Γe moves toward full transmission as the tip approaches, so the direction of flow separates MZM from trivial only one way.

**Standard practice.** The conditions under which the dichotomy holds should be stated (P-16).

**Strongest reading.** A generic, asymmetrically coupled trivial state is suppressed by dissipation; special or undercoupled cases need not be.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. VI; C-001; C-002
- **Would settle it:** A statement of the coupling conditions, with the undercoupled case.
- **Summary:** True generically, not for every ordinary resonance, as the paper's own second channel shows.

### B-03: Sign change of the backscattering amplitude

**Check.** Eq. (C16) gives λ ∝ |Γt−Γe|/(Γt+Γe), which has the stated behaviour. It assumes λ ∝ √R0 near full transmission (small λ); it saturates at 1 for Γt ≫ Γe, outside that regime [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: App. C; C-003
- **Summary:** Correct algebra for a near-symmetric resonant level.

### B-04: Dominant channel is overcoupled

**Claim (verbatim).** "the observed flow is consistent with the overcoupled regime Γt > Γe" (Sec. I, p. 2)

**Internal evidence.** The regime is inferred from the direction of the flow; Γt, Γe and λi are not reported. The paper states Γt ∝ t0² and, at fixed Vset, Iset ∝ |t0|² (Sec. IV), with exponential height dependence over the whole range (App. A). Calculation: for a level coupled to two reservoirs, current over a bias window wide compared with Γt+Γe is I ∝ ΓtΓe/(Γt+Γe); narrow windows give G ∝ 4ΓtΓe/(Γt+Γe)². If Γt ≥ Γe at 0.1 nA, raising Γt 500-fold raises I by at most a factor 2 in the first case, and lowers G in the second. The setpoint rises 500-fold.

**Literature.** The mapping is from Ref. [37], a near-symmetric two-barrier dot with small asymmetry [C-003]; Γt/Γe ≫ 1 is far outside it.

**Alternatives.** The likeliest reply is that other channels, such as the paper's own undercoupled second channel, carry the current. An overcoupled level's conductance then falls as about 1/Γt while the total rises with Γt, so it could not remain dominant at 50 nA. The paper's Iset ∝ |t0|² is stated "In the weak-tunneling limit", which for a single level means Γt ≪ Γe. The flow could instead come from tip-induced changes (A-01).

**Standard practice.** The assignment should be tested against the current–height law (P-17).

**Strongest reading.** The observed peak-to-dip change can be parametrized by a boundary scale that rises with setpoint.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV (Iset ∝ |t0|²), App. A, Sec. VI; C-003
- **Would settle it:** Fitted λi and TB,i against setpoint, with a junction model that reproduces I(z) and the spectra together.
- **Summary:** A dominant overcoupled level cannot carry a current that grows in proportion to tip coupling over 0.1–50 nA.

### B-05: Correction to the product approximation

**Claim (verbatim).** "The thermal-window estimate of the correction is therefore of order (T /ω0 )2 ≃ 7 × 10−3" (App. D, p. 11)

**Internal evidence.** The paper applies the estimate to the zero-bias curvature and says corrections "can be larger near sharp superconducting coherence peaks" (App. D). Arithmetic: (0.0345/0.42)² = 6.7×10⁻³. With Table I (ω0 = 0.342 or 0.506 meV, Teff = 0.93 or 1.89 K) and the fitted background (bv = 3.75 against a peak of 1), (kTeff/ω0)²/4.75 is 1–2%. At zero bias the kernel is thermal, so the estimate holds there in order of magnitude. The fits, however, use the product form over ±5 mV.

**Literature.** In P(E) theory the rate is a convolution with P(eV − E) [C-004]; at finite bias an Ohmic environment gives a power-law tail E^(2r−1). Calculation (ours; T = 0, weak tunneling, constant matrix elements): G/G_env = 2r∫0^eV ρ(E)(eV−E)^(2r−1)dE/(eV)^(2r). With Table I parameters this differs from ρ(eV) by up to about 6% for the vortex ansatz, but lowers the Δ2 = 1.44, Γ = 0.29 meV Dynes peak from 1.49 to 0.96 at 1.7 mV.

**Alternatives.** A convolution would change gap edges and peak heights, so fitted Δ, Γ, r could move; only a refit would say by how much.

**Standard practice.** DCB analyses of structured densities of states convolve with P(E) in weak tunneling (P-14).

**Strongest reading.** The product form is adequate near zero bias and for the smooth vortex ansatz, and uncontrolled for the gap spectra.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: App. D, Eqs. (D7)–(D9), Table I; C-004
- **Would settle it:** Refit with the convolution (weak-tunneling limit) and compare parameters and residuals.
- **Summary:** The estimate holds at zero bias, but not for the finite-bias gap structure that the product form is also used to fit.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-05
- Registry changes made in this phase: none
