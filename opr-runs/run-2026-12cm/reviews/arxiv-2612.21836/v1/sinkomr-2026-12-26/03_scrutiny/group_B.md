# Phase 3: Group B, Chiral exchange bias of the bottom layer

### B-01: Loop shift changes sign with top-layer magnetization

**Claim (verbatim).** "Both loops exhibit a clear shift along the field axis, with shifts of opposite sign for opposite magnetizations of the top layer." (Sec. II B, p. 5, Fig. 3(a))

**Internal evidence.** Read from Fig. 3(a): centres about −4 ± 1 mT (red) and +5 ± 1 mT (blue). The sign flips with the top-layer state, which removes a fixed field offset as the cause. The domain images (Fig. 3b) show the two top-layer domains switching at different fields. One sample position, Ir 0.6 nm, Co 1.7 nm.

**Literature.** Loop shifts of this kind are the reported signature in orthogonal bilayers [C-002].

**Alternatives.** Field offset: excluded by the sign flip. Mechanism of the odd shift is judged in B-02.

**Standard practice.** Both polarities measured, which is what is needed.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(a)
- **Summary:** Fig. 3(a) shows two loops shifted in opposite directions by about 4–5 mT.

### B-02: Direct evidence of IL-DMI

**Claim (verbatim).** "Spatially resolved magneto-optical Kerr effect measurements reveal a chiral exchange bias for out-of-plane fields - an unidirectional shift of the perpendicular hysteresis loop - that provides direct evidence of the IL-DMI." (Abstract)

**Internal evidence.** The measured fact is a shift of the perpendicular loop that is odd in the top-layer magnetization (B-01).

**Literature.** Tilted easy axes are a known source of symmetry breaking in obliquely or wedge-deposited films, with tilts of a few degrees [C-009, C-010]. C-010, the paper's [19], finds 4.4° in a wedged Pt/Co stack, although IL-DMI was still the larger term there. Co/Ir/Co has strong oscillating IEC [C-008].

**Alternatives.** Symmetric exchange with tilted anisotropy. If the bottom easy axis is n = (sin θ, 0, cos θ) and the top layer exerts an in-plane exchange field B_J = J/(M_s t) along ±x, nucleation is set by the field along n, B_z cos θ + B_J sin θ, so the loop shifts by −B_J tan θ: odd in the top magnetization, changing sign with J. It has the same symmetry as D_y, and the paper's own micro-wedge along x would permit it. With assumed M_s = 1.4 MA/m and t = 1.4 nm, the measured 1.9–4.5 mT needs θ = 0.7–1.7° at |J| = 0.3 mJ/m² and 0.14–0.34° at 1.5 mJ/m²; 20 mT needs about 1.1° at 2 mJ/m². The best reply from the paper is that the bottom Co is grown before the Ir, so the Ir micro-wedge could act on it only through its upper interface, and the Co wedge lies along y. That makes a tilt toward x uncertain, not excluded: nothing measured bounds it. The rotated-substrate control (Fig. S4) would rotate tilt and D together. Stray and orange-peel fields without tilt are collinear and give no z bias.

**Standard practice.** A careful IL-DMI assignment bounds the tilt and measures J (P-14, P-15). The paper does neither.

**Strongest reading.** A unidirectional coupling between the layers that breaks in-plane mirror symmetry; IL-DMI is one candidate.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 5; C-009; C-008
- **Would settle it:** Measure the bottom-layer easy-axis tilt (angle- or in-plane-field-dependent switching) and J(d_Ir) on the same steps; or grow a control with Ir at normal incidence or with rotation.
- **Summary:** A bias odd in the top magnetization is shown; symmetric exchange through a slightly tilted bottom easy axis would give the same and is not excluded.

### B-03: Domain loops match saturated loops

**Claim (verbatim).** "The loops obtained in the two antiparallel domains closely match those measured after saturating the top Co layer into its two opposite in-plane single-domain states" (Sec. II B, p. 5)

**Internal evidence.** The caption states the plotted data are the saturated-state ones. Fig. 3(b) shows domain-dependent switching but no loops.

**Literature.** None needed.

**Alternatives.** Agreement in sign but not in size.

**Standard practice.** Overlaid loops.

**Strongest reading.** The sign of the bias follows the local top-layer domain (Fig. 3b).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3 caption
- **Would settle it:** Plot the two domain loops over the saturated-state loops.
- **Summary:** The domain loops are not shown; the images support only the sign of the local bias.

## Group B summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02
- Registry changes made in this phase: none
