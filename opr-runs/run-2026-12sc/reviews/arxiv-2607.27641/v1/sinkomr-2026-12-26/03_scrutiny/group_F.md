# Phase 3: Group F, Mechanism, theory and significance

### F-01: Magnitude correlates with superconducting state

**Claim (verbatim).** "with both its magnitude and nonlinear coefficient strongly correlated with the superconducting state" (abstract, p.1)

**Internal evidence.** At 3 µA V3ω falls from 79 µV at 0.25 K to 1 µV at 3 K (Fig. 2(a)); at 5 µA it falls from 171 µV to near zero by 0.9 T (Fig. 3(c)). The coefficient, however ill-defined (C-01), falls the same way (Figs. 2(c), 3(e)).

**Literature.** Expected for a superconducting nonlinearity [C-002], [C-004].

**Alternatives.** A normal-state background (D-05) is small. The correlation is expected for any mechanism tied to superconductivity and does not select one.

**Standard practice.** Adequate for a correlation claim.

**Strongest reading.** The claim holds as a correlation.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1(b), 2(a), 3(c)
- **Summary:** V3ω and V/I³ at low current collapse as temperature or field removes superconductivity.

### F-02: Response arises from fluctuating Cooper pairs

**Claim (verbatim).** "nonlinear transport arises due to fluctuating Cooper pairs" (abstract, p.1)

**Internal evidence.** The third harmonic follows from the measured 1f I–V (figures/harmonic_consistency.png), so it adds no information about why R depends on current. Most data are below Tc = 1.4 K, where the Gaussian expression does not apply, and the signal is largest at 0.25 K. TKT is never determined.

**Literature.** Inhomogeneity alone can produce nonlinear I–V in 2D superconductors [C-004]; thermal effects also create harmonics [C-002].

**Alternatives.** Depairing or percolation-path critical current, vortex flow, self-heating, contact heating: none excluded in the main text.

**Standard practice.** Each alternative tested by measurement (P-5).

**Strongest reading.** The signal arises from current-induced suppression of superconducting conduction in the transition; fluctuations may contribute near and above Tc.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 1(c),(d), 2
- **Would settle it:** A measurement separating fluctuation paraconductivity from critical-current, vortex and heating nonlinearity, such as pulsed I–V or a comparison above Tc with no free parameter.
- **Summary:** No measurement distinguishes fluctuations from other sources of a current-dependent resistance.

### F-03: TDGL semi-quantitative agreement

**Claim (verbatim).** "This nonlinear response is semi-quantitatively captured by the superconducting fluctuation within the time-dependent Ginzburg–Landau theory" (abstract, p.1)

**Internal evidence.** No theory curve appears in the main text. The range claimed is Tc ≲ T, where Fig. 2(d) has one point above Tc (2 K) and one at Tc, at which ε = 0 and the formula is at its limit. The conclusion calls the agreement quantitative; the abstract says semi-quantitative.

**Literature.** Third-harmonic detection of fluctuation conductivity was proposed with explicit expressions [C-002], which the paper does not cite.

**Alternatives.** A different mechanism with a similar magnitude.

**Standard practice.** Theory and data on one plot with uncertainties.

**Strongest reading.** A theory estimate is said to exist in the supplement.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.3, p.5; ref. [42]
- **Would settle it:** Fig. S23 with the inputs, the temperatures compared, and the measured V3ω/V1ω at those points.
- **Summary:** The comparison is only in the supplement.

### F-04: Fluctuation conductivity scaling

**Check.** For 2D Gaussian fluctuations σ(1) ∝ ε⁻¹ with a characteristic field ∝ ε^3/2, so σ(3) ∝ ε⁻¹ε⁻³ = ε⁻⁴ (reviewer's scaling estimate; the framework is in [C-002], [C-003]). ρ(3) = −σ(3)/[σn+σ(1)]⁴ is the correct inversion to third order; it tends to a finite limit, not infinity, as ε→0. Valid only for T > Tc and weak field.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002; C-003
- **Summary:** A nonlinear term of this strength near Tc follows from the two-dimensional Aslamazov–Larkin field scaling.

### F-05: Non-monotonic current dependence explained

**Claim (verbatim).** "This fluctuation-based picture explains the observed non-monotonic current dependence" (p.3–4)

**Internal evidence.** Fig. 1(c) has a low-resistance part and a linear high-current part; its Fourier analysis alone reproduces the rise and fall of V3ω. The fluctuation account is verbal and its regime boundaries (TKT) are not measured.

**Literature.** Not applicable.

**Alternatives.** Any saturating, current-driven resistive transition.

**Standard practice.** Quantitative prediction.

**Strongest reading.** V3ω peaks where the resistance is changing fastest with current.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1(c),(d)
- **Would settle it:** A calculation of V3ω(I) through the maximum from the proposed theory.
- **Summary:** The maximum follows from the I–V becoming linear at high current, with no need for this picture.

### F-06: Joule heating is not dominant

**Claim (verbatim).** "detailed analysis (see Section IX of [42]) confirms that Joule heating is not the dominant mechanism behind the observed third-order responses" (p.5)

**Internal evidence.** No heating test is in the main text. Power at 5 µA and about 1.5 mV is about 7.5 nW. A frequency check at audio frequencies cannot separate heating with a much shorter thermal time.

**Literature.** Heating-induced nonlinearity in superconductors is a classic effect [C-006] (abstract read).

**Alternatives.** Electron overheating in percolative paths.

**Standard practice.** Pulsed measurements.

**Strongest reading.** None can be judged from the main text.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.5; ref. [42]
- **Would settle it:** Pulsed or duty-cycle-dependent I–V, or an on-chip thermometer.
- **Summary:** The analysis is only in the supplement.

### F-07: Third order transport as a sensitive probe

**Claim (verbatim).** "Our results demonstrate that third-order nonlinear transport serves as a sensitive probe of superconducting transitions in percolative systems" (abstract, p.1)

**Internal evidence.** The 3f curve can be computed from the 1f curve (figures/harmonic_consistency.png).

**Literature.** Harmonic detection of superconducting nonlinearity is an earlier proposal [C-002].

**Alternatives.** dV/dI carries the same information.

**Standard practice.** A demonstration of added sensitivity.

**Strongest reading.** V3ω is a background-suppressed readout of current-dependent resistance in a superconducting transition.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 1(c),(d)
- **Would settle it:** A case where V3ω reveals something the first harmonic or dV/dI does not.
- **Summary:** V3ω tracks the transition, but no information beyond the first harmonic is shown.

### F-08: Generality of the mechanism

**Claim (verbatim).** "it reflects a general property of two-dimensional percolative superconductors, where an extended fluctuation regime enables a wide and robust window" (conclusion, p.5)

**Internal evidence.** All main-text data are from device A.

**Literature.** Not applicable.

**Alternatives.** Material-specific disorder or contacts.

**Standard practice.** Several materials.

**Strongest reading.** The effect is seen in this device.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.2, p.5
- **Would settle it:** The same measurement and theory test in other materials.
- **Summary:** One main device (plus one in the supplement) of one material cannot establish a general property.

### F-09: Foundation for higher-order transport

**Claim (verbatim).** "establish a foundation for exploring higher-order transport phenomena in strongly correlated systems" (abstract, p.1)

**Internal evidence.** Nothing on other correlated systems is shown.

**Literature.** Not applicable.

**Alternatives.** Not relevant.

**Standard practice.** A testable statement would name a system and an observable.

**Strongest reading.** The method can be applied elsewhere.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: abstract
- **Would settle it:** A concrete prediction or demonstration for another correlated system.
- **Summary:** The statement is too vague to test, and strong correlation is not established here.

## Group F summary

- Verdicts: 2 Supported, 1 Partially Supported, 4 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: F-01, F-02, F-03
- Registry changes made in this phase: none
