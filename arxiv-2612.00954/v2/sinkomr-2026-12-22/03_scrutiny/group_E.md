# Phase 3: Group E, Model and symmetry

### E-01: C2z forbids second order

**Check.** Under C2z, j and E change sign and Bz does not, so χ_ijk = -χ_ijk = 0 for in-plane indices. The gauge argument for α3 = 0 also holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: S7.A
- **Summary:** Rotation by π reverses j and E and leaves Bz unchanged.

### E-02: Accounting for observations

**Claim (verbatim).** "A single-mirror model combining Rashba spin mixing and directional symmetry breaking accounts for the key observations." (Abstract; III B; IV)

**Internal evidence.** The mirror-symmetry rules (S7.B) are correct, but the preserved mirror is chosen to match the observed parities. Fig. 4 departs from Fig. 1c (E-03). The supplement drops α1 and one cubic term used in Table I.

**Literature.** The gate-capacitive model of [C-001] gives quadratic Hall-bar voltages with an antisymmetric transverse part and no spin physics; it does not by itself make one longitudinal contact pair even. An even longitudinal part from dρxx/dn times the mean channel potential and an odd transverse part from dρxy/dn are the reviewer's own expectation.

**Alternatives.** Capacitive self-gating (D-04).

**Standard practice.** Quantitative prediction with all parameters (P-19). (P-6, P-19)

**Strongest reading.** A Rashba model with a λkyσz term allows an even longitudinal and odd transverse second-order response for current along [100].

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 1c, 4; S7; S8; C-001
- **Would settle it:** Published code and parameters, and a prediction that differs from the self-gating one.
- **Summary:** The model permits the parities by construction but does not reproduce the data or exclude a simpler origin.

### E-03: Fit of Fig. 4

**Claim (verbatim).** "(a–b) Fitting oscillations of Rxxx (a) and Ryxx (b) with λ ̸= 0 and finite RSOI." (Fig. 4 caption)

**Internal evidence.** Above 4 T Fig. 1c is mostly negative (about -4e8 Ω/A at ±4.8 T, near 0 at ±6 T), while Fig. 4a is positive (about +0.3e8 at 4.8 T, +2.8e8 at 6 T). Peak values: longitudinal 1.0e9 model against 0.57-0.61e9 measured; transverse 3.1e9 against about 2.0e9. Transverse signs and overall shape are similar. No fit procedure, g_z, disorder density or broadening is given.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** Overlay with data and list fitted parameters (P-19). (P-2, P-13, P-19)

**Strongest reading.** The model reproduces the odd transverse shape and the large structure near ±3.6 T qualitatively.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4 against Fig. 1c,d
- **Would settle it:** An overlay on common axes with all parameters.
- **Summary:** The calculated longitudinal trace has the opposite sign and another scale over much of the range.

### E-04: Zero-field signal as side-jump

**Claim (verbatim).** "The temperature-stable longitudinal signal is therefore disorder-mediated." (S9.A)

**Internal evidence.** S9 argues intrinsic and clean terms vanish, then assigns the remainder to side-jump without a calculated value. Self-gating gives V2ω ∝ (d ln ρ/d ln n)·C·V·V with little T dependence while ρ(0) and the gate capacitance are constant. Its estimated size at 1 µA with one end grounded and no series resistance is about 0.3 µV (D-04), against about 2.2 µV in Fig. S14a, so it reaches the data only with series or contact resistance several times the bar resistance, which is not stated.

**Literature.** [C-001] shows gate-induced quadratic voltages.

**Alternatives.** Self-gating; Joule heating at µA currents.

**Standard practice.** Ground and balanced-drive test (P-15). (P-6, P-15)

**Strongest reading.** A quadratic longitudinal signal with weak temperature dependence exists at B = 0.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: S14; C-001
- **Would settle it:** Balanced drive at B = 0.
- **Summary:** Elimination of intrinsic terms does not exclude a circuit origin, which is also temperature stable.

### E-05: Source and size of λ

**Claim (verbatim).** "The strain and electrostatic terms add locally, and their noncancelling spatial contribution is represented by the effective transport coefficient." (S8)

**Internal evidence.** A uniform 1 meV nm needs, from the paper's numbers, a shear gradient of 2.59e-5 nm^-1 (0.9 strain if sustained over 35 µm) or an in-plane field of 3 MV/m (about 110 V across the bar). So gradients must alternate and only an unspecified residual survives; the cross-hatch is along <110> (S1.B), not the axis of the chosen mirror.

**Literature.** Strain gradients give local linear spin-orbit terms [C-004]; lateral potentials do so too [C-005]. Neither establishes a device-average value.

**Alternatives.** λ = 0 on average.

**Standard practice.** Estimate the average over the device (P-19). (P-19)

**Strongest reading.** Local terms of this form can exist.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: S1.B, S8; C-004; C-005
- **Would settle it:** A strain map and the averaged coefficient, or λ treated as a free parameter with a sensitivity study.
- **Summary:** Nothing shows that local gradients leave a uniform λ of 1 meV nm over a 200 × 35 µm bar.

## Group E summary

- Verdicts: 1 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
