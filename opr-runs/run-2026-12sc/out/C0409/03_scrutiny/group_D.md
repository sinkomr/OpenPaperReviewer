# Phase 3: Group D, Magnetic field

### D-01: Field suppression of Tc and critical field

**Claim (verbatim).** "revealing a linear suppression of Tc that extrapolates to zero at Bc,⊥ ≈ 0.9 T. This behavior is well captured by the 2D Ginzburg–Landau (GL) relation" (results, p.4; Fig. 3(b))

**Internal evidence.** Points cover only B ≤ 0.3 T, T/Tc ≥ 0.66. The dashed line in Fig. 3(b) meets T = 0 at about 0.83 T, not 0.9 T; ξ would then be about 20 nm rather than 19.4 nm.

**Literature.** The linear GL form is standard and is used for this compound [C-007].

**Alternatives.** Not relevant.

**Standard practice.** Uncertainty on Bc (P-2).

**Strongest reading.** Tc falls about linearly with field and extrapolates to roughly 0.8–0.9 T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b)
- **Would settle it:** Fit parameters with uncertainty, and lower-temperature Tc(B) points.
- **Summary:** The linear trend holds over the data range; the plotted line reaches zero temperature near 0.83 T.

### D-02: Coherence length and mean free path

**Claim (verbatim).** "ξ0 = 1.35ξGL ≈ 26.2 nm, is significantly larger than the estimated mean free path l ≈ 7.4 nm, suggesting a percolative SC state with strong fluctuations" (results, p.4)

**Internal evidence.** 1.35 ξGL is the clean-limit conversion (ξGL(0) = 0.74 ξ0), used although l < ξ0; the dirty-limit relation ξGL = 0.855 (ξ0 l)^1/2 (textbook value, not checked here) would give ξ0 near 70 nm, which only strengthens l < ξ0. The route to l = 7.4 nm is not given.

**Literature.** Not applicable.

**Alternatives.** A uniformly dirty superconductor also has l < ξ0.

**Standard practice.** State how l was obtained.

**Strongest reading.** The film is probably in the dirty limit.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.4
- **Would settle it:** The mean-free-path calculation and a dirty-limit coherence length.
- **Summary:** l < ξ0 indicates disorder, not percolation or strong fluctuations.

### D-03: Critical field below the Pauli limit

**Claim (verbatim).** "This interpretation is supported by the relatively small Bc,⊥, well below the Pauli limit (Bp = 1.86Tc ≈ 2.6 T), consistent with previous reports [47, 48]" (results, p.4)

**Internal evidence.** Bp = 1.86 × 1.4 = 2.6 T is correct. But perpendicular Bc is set by orbital depairing, Φ0/2πξ², whatever the homogeneity.

**Literature.** Rhodes et al. and Tang et al. discuss enhancement above the Pauli limit for in-plane field [C-007], [C-010].

**Alternatives.** Ordinary orbital limiting.

**Standard practice.** Not applicable.

**Strongest reading.** Bc,⊥ is below Bp.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.4; C-007; C-010
- **Would settle it:** Nothing from perpendicular field alone; a direct measure of inhomogeneity would be needed.
- **Summary:** A perpendicular critical field below the Pauli limit is expected from orbital pair breaking.

### D-04: Quantum Griffiths singularity

**Claim (verbatim).** "quantum Griffiths singularities observed near the critical field (see Fig. S7 of [42] for details) also point to significant fluctuation or localization effects" (results, p.4)

**Internal evidence.** No scaling analysis appears in the main text.

**Literature.** Not applicable.

**Alternatives.** Ordinary temperature drift of crossing points from inhomogeneity.

**Standard practice.** Divergent exponent from finite-size scaling.

**Strongest reading.** None from the main text.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.4; ref. [42]
- **Would settle it:** The crossing points and activated-scaling analysis of Fig. S7.
- **Summary:** The evidence is only in the supplement.

### D-05: Field dependence and vanishing of the signal

**Claim (verbatim).** "the amplitude of the third-order longitudinal signal decreases rapidly with increasing B⊥ and vanishes at B⊥ ≈ 0.9 T, precisely matching the critical field Bc,⊥" (results, p.4; Fig. 3(c))

**Internal evidence.** Vector data: the trace at 5 µA is −171 µV at zero field, crosses zero at ±0.88 T and reaches +9.6 µV at ±2 T. The crossing moves from 1.12 T (0.5 µA) to 0.88 T (5 µA). So a signal of opposite sign, about 6% of the zero-field size, survives in the normal state and is not discussed. Fig. 3(c) is negative where Figs. 1 and 2 are positive, with no sign convention stated.

**Literature.** Third harmonic from temperature oscillation of a temperature-dependent resistance is expected in the normal state [C-002].

**Alternatives.** The normal-state background may be thermal or from contacts, and it adds to the low-field signal.

**Standard practice.** A normal-state control identified and subtracted (P-4), phase stated (P-3).

**Strongest reading.** The large negative third harmonic collapses as field destroys superconductivity, leaving a small signal of opposite sign.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(c)
- **Would settle it:** V3ω(B) up to several tesla with phase information, and the normal-state background identified.
- **Summary:** The signal falls strongly, but it changes sign rather than vanishing, at a current-dependent field.

### D-06: Zero-field anomaly and weak localization

**Claim (verbatim).** "A slight anomalous increase in the third-order signal near B = 0 T (for currents I < 2 µA) may arise from increased dwell time due to weak carrier localization" (results, p.4)

**Internal evidence.** The traces at 0.5–2 µA show a cusp at zero field. The paper hedges with 'may'.

**Literature.** Not applicable.

**Alternatives.** A zero-field minimum or maximum in critical current or vortex density.

**Standard practice.** A test of localization.

**Strongest reading.** A feature near zero field exists.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c)
- **Would settle it:** Magnetoresistance showing weak localization and its temperature dependence.
- **Summary:** No measurement of localization is offered.

### D-07: Field dependence of alpha star

**Claim (verbatim).** "The extracted nonlinear coefficient α∗ decreases monotonically, but nonlinearly, with increasing B⊥ and vanishes near 0.9 T" (results, p.4; Fig. 3(e))

**Internal evidence.** The paper concedes the fit is not exact. At 0 T, α* = 3.75 predicts 30 µV at 2 µA and 3.75 µV at 1 µA, against 67 and 14 µV measured (Fig. 3(c)). α* at the same nominal condition is 3.0 in Fig. 2(d) and 2.81 in Fig. 4(d); the error bar 3.0–4.5 excludes 2.81.

**Literature.** Not applicable.

**Alternatives.** The trend follows the collapse of the I–V curvature.

**Standard practice.** Residuals or log axes.

**Strongest reading.** The third harmonic at fixed current decreases monotonically with field.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-01
- **Basis:** paper: Figs. 2(d), 3(c)–(e), 4(d)
- **Would settle it:** A fit-independent measure, such as V3ω at fixed current against field.
- **Summary:** The downward trend holds, but the fitted values do not describe the data they are drawn from.

### D-08: Field result implies fluctuation origin

**Claim (verbatim).** "This simultaneous disappearance of nonlinear transport and the SC state reinforces the interpretation that the third-order response is governed by SC fluctuations and transient Cooper pairs" (results, p.4)

**Internal evidence.** The co-disappearance is shown (D-05).

**Literature.** Inhomogeneity alone gives nonlinear I–V that tracks superconductivity [C-004].

**Alternatives.** Critical-current breakdown, vortex motion, self-heating with a steep R(T).

**Standard practice.** A discriminating test (P-5).

**Strongest reading.** The third harmonic is tied to the superconducting state.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 1(c), 3(c)
- **Would settle it:** A measurement whose outcome differs between fluctuations, vortex flow, critical current and heating.
- **Summary:** Every superconductivity-related nonlinearity disappears with superconductivity.

## Group D summary

- Verdicts: 0 Supported, 4 Partially Supported, 3 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01, D-05
- Registry changes made in this phase: none
