# Group D: Analytical lensing model

### D-01: conductance model with a tip-induced phase

**Claim (verbatim).** "The expression for the conductance thus becomes" (p.6)

**Internal evidence.** Calculation. With T = t²/|1 - r e^(2iθ)|² and t = 1 - r, T = 1/(1 + 4r sin²θ/(1-r)²), so Feff is right. Integrating a Lorentzian R²/(R² + ∆x² + y²) over y from -L/2 to L/2 gives 2R²/√(R²+∆x²) × arctan(L/2√(R²+∆x²)), so Eq. 3 is the straight-path phase for a fractional wave-vector change ηVtip. Defects: Eq. S7 integrates from -Lc to Lc, which would give θ = 2kF Lc, not the kF Lc of Eq. 2; the text does not say whether L in Eq. 3 is the junction length (600 nm) or Lc.

**Literature.** Ref. [20] gives this Fabry-Pérot form, with reflection set by a field-dependent exp(-π ħv kx²/eE) [C-001]. The paper's exp(-2kx²/kF²) is not derived there. Matching the two (calculation) implies a junction in which the density rises from zero to its cavity value over 2/(π kF) ≈ 5 nm, against 80 nm in the simulation (Table S1).

**Alternatives.** Not applicable.

**Standard practice.** State the assumed junction profile and every parameter (P-12).

**Strongest reading.** A heuristic phase model: independent x-slices, straight paths, one tip-induced phase per slice.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. 2-3, S6-S10, Table S1; C-001
- **Would settle it:** a derivation with consistent limits and a stated interface profile.
- **Summary:** The interference form is standard; the interface law and limits are not consistent.

### D-02: tip perturbation is small

**Claim (verbatim).** "vtip represents a local contribution of Lorentzian shape, but of much smaller amplitude than the nominal value of Vtip ." (p.6)

**Internal evidence.** The paper defines ηVtip as the fraction of the Fermi energy induced by vtip, and uses η = 0.1 V⁻¹ (Fig. 2g): 0.7 at the 7 V plotted, 1.0 at the 10 V of the maps. It expands in δVtip/(µp + <Vtip>) (p.13). Calculation: at normal incidence ky = |µp + V| is linear in V, so the linearized phase itself is acceptable for near-normal modes. Straight paths are not: with a peak fraction 0.7 and R = 430 nm, the largest transverse gradient (0.65 × 0.7 kF/R) over 530 nm gives kx ≈ 0.5 kF, against kx "locally conserved" (p.12). The paper's own lever arm also implies a smaller term: 0.28 × 7 V = 2.0 V back-gate equivalent on average, about 5.7 V at the peak if the average is 0.35 of the peak, hence a local part of roughly 0.2-0.3 of EF at the plotted kF (square-root density law).

**Literature.** Not needed.

**Alternatives.** η could be a free scale absorbing something else; its origin is not given.

**Standard practice.** Fix η from the measured lever arm and tip profile (P-10).

**Strongest reading.** The local term may be moderate physically (about 0.3 of EF by the estimate above); the value used in the model is not shown to be small or to follow from the electrostatics.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.6, Eq. 3, Fig. 2g caption, p.13
- **Would settle it:** electrostatics giving vtip/EF at each Vtip, and a model without linearization.
- **Summary:** The model's η puts the local term at 0.7-1 of the Fermi energy, uncalibrated.

### D-03: excellent agreement of model and data

**Claim (verbatim).** "An excellent agreement is obtained between the experimental curves (dashed lines) and the theoretical ones" (p.7)

**Internal evidence.** At 600 dpi, Fig. 2g: green follows well for |Vtip| > 2 V, but near zero the model peaks at about 0 V where data are near their low, and the data peak near 1.5 V. Red: model high and data low between about -2 and 0 V; broadly unlike in the centre. Purple agrees in the main peak and 2-4 V dip, not near -1 V or below -3 V. The fine structure does not match. Scales are arbitrary; no fit measure or fit procedure is given; the range stops at ± 7 V although data reach ± 10 V.

**Literature.** Not needed.

**Alternatives.** Agreement of the broad envelope may follow from the common background subtraction.

**Standard practice.** Absolute ∆G, stated free parameters, residuals or a correlation value (P-13).

**Strongest reading.** Partial qualitative resemblance in two of three traces.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2g
- **Would settle it:** quantitative comparison over all of Fig. 2d, against a null model.
- **Summary:** Visible mismatches, including near-opposite behaviour in the middle trace.

### D-04: radius dependence supports lensing

**Claim (verbatim).** "the main harmonic increases systematically as the Lorentzian radius decreases, which supports the lensing interpretation" (p.7)

**Internal evidence.** Fig. S4 varies R in the model only; the period grows because δθ in Eq. 3 scales with R. No experiment varies the effective radius. The main text omits "period", which the SI states (p.13).

**Literature.** Not needed.

**Alternatives.** Any phase proportional to R gives this.

**Standard practice.** Vary tip height in experiment and compare (P-4).

**Strongest reading.** A property of the model.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S4, Eq. 3
- **Would settle it:** fixed-kF data at several tip heights.
- **Summary:** A model's parameter dependence is not evidence for it.

### D-05: model identifies coherent electron lensing

**Claim (verbatim).** "An analytical model identifies the origin of this local response with coherent electron lensing, in which the tip modifies the phase accumulated along interfering trajectories." (abstract)

**Internal evidence.** The paper defines the lensing as the position-dependent phase itself (p.6: "This is, in all respects, a coherent lensing effect"), with straight paths and kx "locally conserved" (p.12); no deflection or focusing is computed, so "lens" adds nothing testable to "local phase shift". The identification rests on Fig. 2g, where agreement is partial (D-03), with an uncalibrated amplitude (D-02), and no simpler description is compared.

**Literature.** Ref. [56] is a general optics text, not opened [C-009].

**Alternatives.** Local electrostatic gating of a Fabry-Pérot cavity described without this model (see C-07).

**Standard practice.** Show the model beats simpler descriptions (P-4, P-6).

**Strongest reading.** A position-dependent tip phase is a plausible contributor to the fringes.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-02, D-03
- **Basis:** paper: Eqs. 2-3, p.12-13, Fig. 2g
- **Would settle it:** a quantitative fit over Fig. 2d that requires the x-dependent phase, with parameters fixed independently.
- **Summary:** A local phase model is plausible; the data do not yet identify it as the origin.

## Group D summary

- Verdicts: 0 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05
- Registry changes made in this phase: none
