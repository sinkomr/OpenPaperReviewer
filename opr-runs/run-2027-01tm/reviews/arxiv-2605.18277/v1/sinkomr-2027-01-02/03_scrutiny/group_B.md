# Phase 3: group B, second-harmonic signal and its symmetry

### B-01: parity in B

**Check.** Shown directly at 20 K with low noise. The statement is about this temperature; see D-05 for 10 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2d,e
- **Summary:** At 20 K V1ω is even and V2ω odd in B, ±0.43 µV at ±9 T.

### B-02: reversal with leads

**Check.** Shown directly. A voltage fixed in the laboratory frame by a heating gradient, which is even in current, reverses in the same way when V+ and V- are exchanged, so this test does not separate the two (see B-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2g
- **Summary:** Reversing current and voltage leads together reverses V2ω.

### B-03: current scaling

**Claim (verbatim).** "V2ω xx depends quadratically on I0 [Fig. 2(i)]" (Main text p. 5; Fig. 2i, Fig. 4a)

**Internal evidence.** The points in Fig. 2i follow I² at five temperatures. Fig. 4a plots ΔV2ω at 500 µA and 200 µA: the maxima read 0.865 ± 0.01 and 0.385 ± 0.015 µV, ratio 0.445 ± 0.02. I² gives (200/500)² = 0.16, that is 0.14 µV. Linear in I would give 0.40. Fig. 2i at 200 µA, 20 K, itself reads 0.07 µV (ΔV2ω 0.14 µV). The caption assigns the two traces to Supplementary Figs. S4(b) and S4(c), which were not available.

**Literature.** Intrinsic bilinear nonreciprocity gives V2ω ∝ I² [C-006].

**Reply from the paper.** The sentence cites Fig. 2i, which is quadratic. Fig. 2i also covers 200 µA at the same field and temperature, so the two panels conflict directly; Fig. 2i does not explain the Fig. 4a trace.

**Alternatives.** A mislabelled current, a different device or contact pair for one trace, or a real departure from I². The paper does not say which.

**Standard practice.** I² scaling across all currents used (P-16).

**Strongest reading.** V2ω ∝ I² holds for the data set of Fig. 2i. Whether it holds for the data in Fig. 4a is not established; as plotted it does not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2i; Fig. 4a
- **Would settle it:** The provenance of the 200 µA trace (device, contacts, field) and V2ω/I² against I.
- **Summary:** Fig. 2i is quadratic, but Fig. 4a's 200 µA trace is 0.445 of the 500 µA trace; quadratic scaling gives 0.16.

### B-04: the headline observation

**Claim (verbatim).** "we report a remarkable chiral transport in centrosymmetric candidate topological superconductor 2M-WS2 flakes observed via second-harmonic generation under an out-of-plane magnetic field" (Abstract)

**Internal evidence.** The second-harmonic signal is clear: 0.43 µV at 9 T, 500 µA, 20 K, linear and odd in B, following cos of the polar angle in two planes (Fig. 3a,b). It is about 1.0×10⁻³ of V1ω (0.42 mV). The selection rule (B along z only) excludes a chiral B·I term, I being along x, so the word "chiral" is the eMChA family name, not the observed geometry.

**Literature.** Ref. [9] reports a large Nernst coefficient in this material [C-001], which allows a thermoelectric second harmonic in the same geometry (B-05).

**Alternatives.** Joule-Nernst voltage: not excluded in the main text. Contact non-linearity and capacitive pickup: addressed only in the supplement.

**Standard practice.** Heating and thermoelectric tests, lock-in phase (P-13, P-14); the phase is not reported.

**Strongest reading.** Devices of 2M-WS2 show a B_z-odd second-harmonic longitudinal voltage (shown for one device).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2, 3; C-001
- **Would settle it:** Thermoelectric exclusion as in B-05.
- **Summary:** A B-odd second-harmonic longitudinal voltage is measured; that it is intrinsic chiral transport is not established.

### B-05: hidden symmetry breaking

**Claim (verbatim).** "strong and well-defined non-reciprocal transport is found in the putative centrosymmetric 2M-WS2, revealing a hidden symmetry breaking state in the material" (p. 5)

**Internal evidence.** The sentence is drawn ("Thus") from Fig. 2: parity in B and I, linearity in B, I² scaling. No structural or optical probe of inversion breaking is reported.

**Literature.** Ref. [9] measures a Nernst coefficient up to 3.7 µV K⁻¹ T⁻¹ near 25 K for a thermal gradient along b and B out of plane, but about 0.05 for a gradient along c [C-001]. Apparent nonreciprocity from Joule heating plus thermoelectricity is documented in FeSe [C-014].

**Alternatives.** Calculation: the paper puts I along c (x) and b along y (p. 4, 5). A heating gradient ∂T/∂y ∝ I² then gives E_x = ν B_z ∂T/∂y: second harmonic, quadratic in I, odd and linear in B_z, absent for in-plane B, reversed when leads are swapped. This reproduces Figs. 2d-i and 3a-c, and "P along b" is the gradient direction. Size: 0.43 µV needs ∂T/∂y·L = 0.43 µV/(ν B) = 16 mK for ν = 3 µV K⁻¹ T⁻¹, B = 9 T, probe spacing equal to width. Speculation: with I²R = 0.21 µW (R = 0.84 Ω) and an assumed 5×10 µm² flake on 285 nm SiO2 (κ = 0.05-0.5 W m⁻¹ K⁻¹), the mean flake temperature rise is 2-24 mK, of which only an unbalanced part drives the gradient. Contact heating and interface resistance would raise it; a lower ν in thin flakes would lower the voltage. The magnitude neither establishes nor excludes this origin.

**Reply from the paper.** p. 6 states Joule heating is excluded (S10(b), device #3), which was not available, so this verdict is provisional on that figure. The main-text data do not decide it. A Nernst voltage goes as νR/G (G: thermal conductance to the bath). From Figs. 2h, 2i and the bulk ν in Fig. 4a, V2ω falls about twentyfold from 20 to 80 K while ν falls to about 0.15 and R rises sevenfold, so G would have to rise about twentyfold. That is more than bulk SiO2 conductivity would give; an interface-limited path could give it (speculation), and the flake's own ν is unknown.

**Standard practice.** Heating estimate or on-chip thermometry, substrate or geometry variation, frequency and contact-resistance tests (P-13, P-17). The paper states a heating test exists (S10(b), device #3); the main text does not say what it varied.

**Strongest reading.** A second-harmonic voltage with the symmetry of (ẑ×Î)·B exists; either intrinsic polar nonreciprocity or a lateral thermal gradient would give it.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: p. 5; C-001; C-014
- **Would settle it:** Measure V2ω in devices with deliberately symmetric and asymmetric heat sinking, or against substrate thermal conductance, with the Nernst coefficient of the same flake; an intrinsic signal keeps γ' fixed, a thermal one follows the gradient and changes sign with it.
- **Summary:** The parity and I² tests are also passed by a Joule-heating Nernst voltage, and the paper's axes match the material's large Nernst channel.

### B-06: angle dependence

**Check.** Shown directly with fits. The in-plane residual (within about ±0.035 µV, Fig. 3c) is about 8% of the out-of-plane amplitude and has a smooth angle dependence, compatible with slight misalignment; "essentially zero" holds at that level.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a-c
- **Summary:** Cosine dependence on polar angle; in-plane rotation leaves at most about 8% of the signal.

### B-07: polar axis

**Claim (verbatim).** "this result [Figs. 3(a)-3(c)] indicates that P is along the y direction (b axis)" (Main text p. 5)

**Internal evidence.** Fig. 3a-c shows V2ω ∝ B_z. For I along x this fixes the y component of whatever vector enters (P×B)·I, if such a vector is the cause.

**Literature.** The same form arises from polar nonreciprocity [C-006] and, by calculation (B-05), from a temperature gradient along y.

**Alternatives.** Lateral thermal gradient. Also note that Fig. 2a shows a mirror Mb normal to b: a polar vector along b is odd under it, so inversion breaking alone is not enough; the mirror must break too. The paper does not discuss this.

**Standard practice.** Rotating the current direction in the plane to map P.

**Strongest reading.** The observed selection rule is that of an effective in-plane vector along b, whatever its origin.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-05
- **Basis:** paper: Fig. 3a-c; Fig. 2a
- **Would settle it:** V2ω for current along b and at intermediate in-plane angles on one flake.
- **Summary:** Angles show only that the signal follows B_z; a polar axis follows only if the signal is intrinsic, and b-polarity also needs the mirror Mb broken.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-04, B-05
- Registry changes made in this phase: none
