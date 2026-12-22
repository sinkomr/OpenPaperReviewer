# Group D: Scaling and mechanism

### D-01: η2 linear in Gxx²

**Claim (verbatim).** "We find that η(n) exhibits a linear dependence on the square of conductance (Gxx )2" (p. 9)

**Internal evidence.** For n = 2, Fig. 3c needs three separate lines over temperature windows of 7, 3 and 4 points. The slope is negative (10–80 K), positive (100–150 K) and near zero (175–300 K); the intercepts differ in sign. Gxx² is not monotonic in T, so the same Gxx² has different η2. No rule for the window boundaries is given.

**Literature.** He (C-001) and Kang (C-007) use one line, η = aσ² + b.

**Alternatives.** Two or three points per trend follow a line almost by construction.

**Standard practice.** P-4, P-11. Fit table S1 unavailable.

**Strongest reading.** η2 can be piecewise parametrized; there is no single linear law.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Would settle it:** fit uncertainties and window-choice sensitivity (Table S1).
- **Summary:** Linearity holds only piecewise, with three windows and sign-changing slopes.

### D-02: η3 linear in Gxx²

**Claim (verbatim).** "A linear scaling behavior is shown in Fig. 3(f)" (p. 10)

**Internal evidence.** One line follows the trend roughly from 15 to 150 K; the 10 K point lies about 0.7 V⁻² below it, and points at Gxx² ≈ 0.148 and 0.161 ×10⁻⁶ S² (η3 ≈ −0.05, high temperature) lie about 0.8–1.2 V⁻² above it (read from the figure), and η3 takes both −0.95 and −0.06 near the same Gxx².

**Literature.** Scaling of the third-order coefficient with conductivity is standard (C-006).

**Alternatives.** η3 and Gxx² both change steadily with T over much of the range, which alone produces correlation.

**Standard practice.** Uncertainties, stated fit range (P-4, P-11).

**Strongest reading.** An approximate linear trend at low and intermediate temperature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f
- **Would settle it:** the fit with uncertainties and an explanation of the high-temperature points.
- **Summary:** The trend is approximate and high-temperature points depart from the line.

### D-03: Second order from skew scattering plus BCD or side jump

**Claim (verbatim).** "the second-order NLHE is consistent with contributions from skew scattering and a term compatible with either the Berry curvature dipole or side jump" (Abstract)

**Internal evidence.** Rests on reading A (slope) and B (intercept) of Fig. 3c. Within a window the form fits, best for 10–80 K (seven points through the sign change of η2). Slope and intercept change sign between windows (D-01), so no single pair of mechanism strengths is extracted.

**Literature.** The scaling reading assumes temperature changes only the scattering time, as in He (metallic film, carrier density changes < 2.3 % from 2 to 300 K) (C-001). Here the device is gated to near neutrality, the signal changes sign and Gxx is non-monotonic in T, so carrier population and the surface/bulk split change. He also notes that threefold surface symmetry forbids a BCD (C-001). The paper proposes a possible reduction to Cs for its disk-device angle data (p. 11), which would allow one, but does not connect this to the D1 fit or show the reduction there.

**Alternatives.** Skew scattering is allowed by symmetry and may well be present. Self-gating, thermoelectric and contact terms also depend on conductance through R(T).

**Standard practice.** P-8, P-11.

**Strongest reading.** Window by window, η2 is compatible with a skew-scattering (Gxx²) term plus a constant term; the data do not identify either term or give it one value. The paper's wording is "consistent with", and it reports that the slope varies with temperature (p. 9), so this narrower form stands.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,c; C-001
- **Would settle it:** scaling at fixed carrier density (disorder or thickness as the variable), after artefact controls.
- **Summary:** Only compatibility within temperature windows holds; sign-changing slopes and varying carrier population leave the mechanisms unidentified.

### D-04: Third order from BPT plus higher-order skew scattering

**Claim (verbatim).** "the third-order NLHE is consistent with contributions from the Berry connection polarizability tensor and higher-order skew scattering" (Abstract)

**Internal evidence.** Intercept ≈ −5.4 V⁻² (assigned to BPT) and positive slope (skew) from Fig. 3f; the intercept is an extrapolation below the lowest Gxx². Fig. 5c gives a two-fold angle dependence.

**Literature.** The form is that of the BPT literature (C-006, C-003), which also requires C3 breaking.

**Alternatives.** Hypothesis: in D5, Vxx varies as sin 2θ with half-amplitude 3.45 mV (Fig. 5a). An anisotropic sheet then has a linear transverse voltage varying as cos 2θ, the same form as V3ω (≈ −16 cos 2θ µV), which is about 0.5 % of 3.5 mV. A current-squared modulation of the resistance anisotropy (e.g. self-heating) would give this. Nothing in the main text excludes it; a BPT term can also give cos 2θ.

**Standard practice.** Linear Vxy(θ) and V3ω_xx(θ) (P-8, P-12).

**Strongest reading.** The η3(T) trend and the angle dependence are compatible with the stated form; they do not single out these mechanisms.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f, Fig. 5a,c; C-006
- **Would settle it:** linear Vxy(θ) and a heating-sensitive control beside V3ω(θ).
- **Summary:** Compatible with the BPT form but not discriminated from conductance-correlated or anisotropy-mixing signals.

### D-05: Fitted slopes show evolving skew scattering

**Check.** Attributing a slope that changes sign to the evolution of one mechanism presumes the model that the sign change calls into question (D-01); Fig. S5a unavailable.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Would settle it:** a model including carrier-density change with temperature.
- **Summary:** The slope variation does not isolate a change in skew scattering.

## Group D summary

- Verdicts: 0 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
