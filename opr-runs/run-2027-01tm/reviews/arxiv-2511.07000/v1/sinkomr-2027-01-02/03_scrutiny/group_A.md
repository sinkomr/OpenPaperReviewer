# Phase 3: Group A, Samples and measurement method

### A-01: Stoichiometry

**Check.** WDS gives B/Sm = 5.93 averaged over 15 points and XRD shows only (h00) reflections with a = 0.413 nm (recomputed from 2θ = 21.49°: 0.4131 nm). This establishes the SmB6 phase and composition to about 1%; it does not measure Sm vacancy density, which later claims invoke.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: SI Table I
- **Summary:** WDS B/Sm = 5.93 and the (h00) XRD pattern support SmB6.

### A-02: Joule heating

**Claim (verbatim).** "Joule heating effects are negligible (see SI-VI(a)) as the temperature rise is ≪ 0.1 K with 𝐼 ~ 5 mA during measurements, even at low 𝑇." (Results, p. 5)

**Internal evidence.** At 5 K, 5 mA and 0.8 mV give P = 4 µW and R = 0.16 Ω; the arithmetic is right. The reported bound ΔT/T ≤ 0.005 is on a sensor about 1 mm away on the puck, not on the sample. The other arguments (matching T*, Tg between techniques; a straight Arrhenius line; smooth fits) do not measure temperature.

**Literature.** Self-heating produces large nonlinear resistance in SmB6 at a few mA in thermally weakly anchored crystals [C-011]; current-driven negative differential resistance below about 5 K is also reported [C-010].

**Alternatives.** Self-heating. Estimate: to turn a 5 K linear response into the observed curve R must fall by about half, which from the 5 and 6 K curves needs ΔT ≈ 1 K, i.e. a thermal resistance of order 10^5 K/W at 4 µW (1 K / 4×10⁻⁶ W = 2.5×10⁵ K/W). That is large for a crystal mounted on a puck, so heating is unlikely but untested.

**Standard practice.** P-19: a pulsed or current-sweep-rate test, or a thermometer on the sample.

**Strongest reading.** The dissipated power is small enough that large self-heating is unlikely; the stated bound ≪0.1 K for the sample itself is not measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5, SI VI(a); C-011
- **Would settle it:** Compare pulsed and DC I-V at 5 K.
- **Summary:** Power is small, but the sample temperature rise was not measured.

### A-03: V′ taken as proportional to σ

**Claim (verbatim).** "where 𝑉 ′ ∝ sample’s magnetic susceptibility (𝜒) and 𝜎(𝜈)" (Results, p. 3; SI II)

**Internal evidence.** SI II argues |h_ac| ∝ I_induced ∝ σ(ν) and then reads V′ as σ. The pickup voltage is the time derivative of the flux from h_ac, so it carries a further factor ν; and the induced current itself is driven by an emf ∝ ν. In weak screening V ∝ ν² σ. The paper's own bulk data show V′ ∝ ν² (Fig. 3(b)), where σ cannot be rising as ν² at kHz.

**Literature.** The cited TCMI method paper states that bulk conduction gives quadratic frequency dependence, its Eq. (2) having V ∝ f² [C-002].

**Alternatives.** A V′ ∝ ν^p with p < 2 can arise from induced-current self-screening (skin-depth or sheet-inductance saturation) with a frequency-independent σ; nothing in the paper excludes this.

**Standard practice.** P-16: invert V′ and V″ to a complex sheet conductance with the coil geometry, calibrated on a reference conductor.

**Strongest reading.** V′ at fixed frequency tracks changes of the sample's conducting response; its frequency dependence is not σ(ν).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3(b), SI II; C-002
- **Would settle it:** Calibrate the coils with a known metal film and extract σ(ν) from the full complex mutual inductance.
- **Summary:** Induction adds frequency factors, so V′(ν) is not σ(ν).

## Group A summary

- Verdicts: 1 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03
- Registry changes made in this phase: none
