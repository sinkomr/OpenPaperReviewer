# Group A: Observations of the contrast

### A-01: contrast reverses with bias

**Claim (verbatim).** "Unlike a conventional magnetic tip [19], this spin contrast reverses with bias voltage." (p. 4; Fig. S1)

**Internal evidence.** Fig. S1c has a negative relative phase amplitude at q_AFM (≈ −40) for the SmB6 tip and Fig. S1f a positive one (≈ +155) for Cr, read from the panels (±5). The new line cut (Fig. 1h) shows stripes clearly at negative bias and only faintly at positive bias; a reversal is not evident by eye there, so the support is the reproduced data.

**Literature.** The source reports ±30 mV topographs of one area with a π shift, confirmation with multiple tips for the contrast itself, and that the reversal survives thermal cycling (its Figs. 4 and S13) [C-001]. It attributes it to helical tunnelling.

**Alternatives.** Tip change between polarities: disfavoured by repeated observation in [19]. Set-point and relaxation effects on constant-current height: not analysed here (P-22).

**Standard practice.** A same-area, both-polarity image with a registry marker, which [19] provides. Optional: interleaved dI/dV maps at both polarities.

**Strongest reading.** SmB6-nanowire tips show a bias-polarity-dependent AFM contrast that Cr tips do not.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S1c; paper: Fig. S1f; C-001
- **Summary:** The reproduced phase-referenced FFT and the source paper show a π shift of the stripes between ±30 mV with SmB6 tips and none with Cr tips.

### A-02: bias induces a reversing tip magnetization

**Claim (verbatim).** "Our measurements reveal a striking voltage-induced magnetization: millivolt biases generate measurable tip magnetizations that reverse with the voltage." (Abstract)

**Internal evidence.** No magnetization is measured; it is read from the sign of a spin contrast. By the paper's Eq. 6 (T→0), I(V,Q)/I0 = ∫_0^{eV} m_t(ω,V) dω. For any measured I(V,Q), the voltage-independent choice M(ω) = d(I/I0)/d(eV) satisfies this identically. The V dependence of m_t is therefore not determined by these data (derivation; finite temperature adds the same thermal broadening to both descriptions).

**Literature.** Bias-dependent reversal of SP-STM contrast with static moments is a known behaviour arising from energy-dependent spin polarization of tip and sample [C-016, C-017] (abstracts read).

**Alternatives.** (i) Static tip cluster or magnetized apex whose spin polarization changes sign near E_F: not excluded. [19] raised a Sm cluster (T_N ≈ 14 K) and argued against it because conventional magnetic tips are not expected to reverse with bias [C-001]; energy-dependent static polarization weakens that argument [C-016, C-017]. Best reply: M(ω) = dI/dV must then change sign within about 1–2 meV of E_F (compare Fig. 3b), a special but not excluded property. (ii) Helical tunnelling [19, 22]: argued against theoretically (E-02). (iii) Energy dependence of the sample polarization: neglected by assumption (C-01), though the Cr control limits a substrate-only origin.

**Standard practice.** Independent readout of the tip moment (field training, known ferromagnetic target, repeated cool-downs) and a test that separates V dependence from energy dependence, for example dI/dV(V) at several set-point gaps (field at fixed energy). None is shown.

**Strongest reading.** SmB6 tips give an AFM contrast whose sign in constant-current topography depends on bias polarity.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Eqs. 6-8, pp. 10-11; C-016; C-017
- **Would settle it:** Measure I(V,Q) at fixed bias for several tip–sample separations: an E-field-induced moment scales with V/d, an energy-dependent static polarization does not.
- **Summary:** Only a bias-dependent contrast is measured; a tip magnetic spectral function that does not depend on applied voltage reproduces any I(V,Q) exactly, so a voltage-induced magnetization is not shown.

### A-03: odd exceeds even from 0 to 5 mV

**Claim (verbatim).** "Fig. 2b compares these components within the low-energy range V ∈ [0, 5] mV, showing that, away from strictly zero bias, the voltage-odd component is larger than the voltage-even component over the measured finite-bias range." (p. 6)

**Internal evidence.** Read from Fig. 2b (±10 a.u.), lowest point 1.5 mV: |g_odd|² ≈ 290 against |g_even|² ≈ 98; at 3.5–5 mV ≈ 95–115 against ≈ 17–25. The odd part is larger throughout 0–5 mV. The panel runs to 30 mV, where the order reverses above about 15 mV (≈ 20 against ≈ 95 at 29 mV).

**Literature.** Not a literature matter.

**Alternatives.** "Measured finite-bias range" read as the whole 1.5–30 mV of the panel would be false; the same sentence restricts the comparison to [0, 5] mV.

**Standard practice.** Show the noise floor at q away from Q_afm, and say what happens above the range quoted.

**Strongest reading.** As claimed, for 0–5 mV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Summary:** Within the stated 0–5 mV range the odd intensity exceeds the even one; above about 15 mV, outside that range, the order reverses.

### A-04: odd signal at Q at 2 mV

**Check.** A symmetric peak at |q| ≈ 0.12 Å⁻¹ stands about twice above neighbouring structure.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e
- **Summary:** A symmetric peak at |q| ≈ 0.12 Å⁻¹ stands about twice above neighbouring structure.

### A-05: Cr data are even in voltage

**Claim (verbatim).** "By contrast, the equivalent data for a magnetic chromium tip is even in voltage [See extended figure S1]." (p. 6; Fig. S1)

**Internal evidence.** Fig. S1 captions "height-profile"; Fig. 2 analyses dI/dV. The Cr data do show no contrast reversal.

**Literature.** The source reports no reversal with Cr tips [C-001].

**Alternatives.** None needed for the narrower statement.

**Standard practice.** The control should use the same observable and processing as the claim (P-6).

**Strongest reading.** Cr tips show no reversal of the topographic AFM contrast between ±30 mV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S1; C-001
- **Would settle it:** Show |g_odd|² and |g_even|² for the Cr tip from dI/dV line cuts.
- **Summary:** The Cr control is a phase-referenced FFT of topographic height at ±30 mV, not the odd/even dI/dV decomposition it is called equivalent to.

### A-06: canted Fe moments

**Check.** The cited SP-STM study reports surface spins canted out of the plane and away from the lattice axes.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-014
- **Summary:** The cited SP-STM study reports surface spins canted out of the plane and away from the lattice axes.

### A-07: Fano line shape

**Claim (verbatim).** "The local density of states g(x, V ) shown in Fig. 1c. displays the characteristic Fano lineshape of tunneling from the extended bulk SmB6 within the tip." (p. 6)

**Internal evidence.** Fig. 1c: minimum near −2 mV, narrow peak near +2 mV on a V-shaped background. No fit.

**Literature.** [19] reports the surface-state peak on the opposite side of E_F from bulk SmB6 spectra [C-001].

**Alternatives.** Sample (FeTe) density of states and tip apex states also shape the curve.

**Standard practice.** A Fano fit with parameters.

**Strongest reading.** The tip spectrum shows low-energy structure consistent with SmB6 states.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c
- **Would settle it:** A Fano fit and a reference spectrum of the same tip on a featureless metal.
- **Summary:** The spectrum has an asymmetric gap-like structure, but no Fano fit or bulk comparison is shown in this paper.

## Group A summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-02, A-05
- Registry changes made in this phase: none
