# Group C: TDO melting lines

### C-01: HTDO matches the 0.1% resistance criterion

**Check.** The comparison is in Supplemental Fig. S6, not supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3
- **Would settle it:** Fig. S6.
- **Summary:** The evidence is in unavailable supplementary material.

### C-02: HTDO identified with the melting field

**Claim (verbatim).** "HTDO is identified with the vortex melting field Hm , which separates the vortex solid (blue) below it from the vortex liquid (red)" (p. 4)

**Internal evidence.** HTDO is the field where a TDO trace departs from a 30 K trace. No threshold, frequency or drive amplitude is given. The paper calls the 30 K trace a normal-state background, but Fig. 2(b) shows R ≈ 14 Ω at 30 K and 34 T (normal state about 65 Ω) and near zero below about 20 T; it is a trace without measurable screening, not a normal state.

**Literature.** The text rests the identification on earlier mutual-inductance work said to show "a sudden dissipative process due to vortex depinning". The published Ref. [52] defines TM as the onset of the imaginary signal and calls it melting; it reports no depinning analysis [C-001].

**Alternatives.** A radio-frequency screening onset can be an irreversibility or depinning line, or the point where film resistivity falls below the circuit's sensitivity. These move with frequency and noise. Nothing shown separates them from a melting transition.

**Standard practice.** A criterion with a number, its effect on Hm, and a comparison with a transition signature (P-3).

**Strongest reading.** HTDO is an onset of detectable diamagnetic screening, a reasonable proxy for an irreversibility line.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 3–4, Fig. 2(b), Fig. 3; C-001
- **Would settle it:** HTDO at two thresholds and two frequencies, against a resistive or thermodynamic melting signature.
- **Summary:** A dynamic screening onset is shown; equivalence with melting is assumed.

### C-03: Melting phase diagram for both orientations

**Claim (verbatim).** "we map the vortex melting phase diagram for both in-plane and out-of-plane magnetic fields." (abstract)

**Internal evidence.** H∥c: arrows in Fig. 3(a) agree with the points of Fig. 4 (33.6 T at 3 K to 3.9 T at 22 K). H∥ab: six arrows (8.2 to 31.5 T, 15 to 28 K) agree with Fig. 4. The seventh point, 38.0 ± 1.8 T at 10 K, has no arrow and lies above the 34 T maximum (data end at 34.5 T). At 34.2 T the 10 K trace is still 9.6 kHz below the high-temperature trace, against 0.8 to 2.3 kHz at the arrows of the other traces. The caption of Fig. 4 says the points are "taken from Fig. 3(b)". No extrapolation is mentioned. Error bars are labelled as field-measurement uncertainty, which does not match their size for a ±1 T class criterion.

**Alternatives.** The 38 T value was presumably obtained by extrapolating the trace or a fit; the paper does not say which.

**Standard practice.** Extrapolated points marked as such (P-11).

**Strongest reading.** Onset lines are measured for H∥c from 3 K and for H∥ab from 15 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-02
- **Basis:** paper: Fig. 3(b), Fig. 4, p. 2 (fields up to 34 T)
- **Would settle it:** the procedure behind the 10 K point, or data above 38 T.
- **Summary:** The in-plane line's lowest-temperature point is not a measurement within the stated field range.

### C-04: Exponent range for pancake vortices

**Claim (verbatim).** "The fitting yields an exponent nc = 1.7, which falls in the characteristic range of 1.5–2.0 for pancake vortices in cuprates[46, 54–56]." (p. 4)

**Internal evidence.** nc = 1.7 reproduces: an independent fit of the plotted H∥c points gives n = 1.70 and H0 = 40.0 T.

**Literature.** Ref. [54] attributes n = 1.5 in YBa2Cu4O8 to melting of an anisotropic three-dimensional lattice [C-004]. Ref. [53], cited for Eq. (1), fits n = 1.47 and also reads it as anisotropic-GL (3D) melting below a decoupling line [C-003]. The abstracts of [55] and [56] concern dissipation with in-plane field and give no melting exponent [C-006, C-005]. The full text of [46] was not reached [C-007].

**Alternatives.** Exponents near 1.3–2 arise from 3D anisotropic Lindemann melting, so n does not discriminate.

**Strongest reading.** nc = 1.7 is within values reported for cuprate melting lines.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-004; C-003
- **Would settle it:** a source that ties n = 1.5–2.0 specifically to decoupled pancakes.
- **Summary:** The cited sources read do not tie this exponent to pancake vortices.

### C-05: Pancake vortices from geometric confinement

**Claim (verbatim).** "For H ∥ c, the geometric confinement effect gives rise to pancake vortices." (abstract)

**Internal evidence.** The only evidence is nc (C-04) and its constancy, which is automatic for one fit over all temperatures.

**Literature.** Ref. [52], on the same material by mutual inductance, reports that strong interlayer coupling preserves 3D-like vortex lines up to a crossover near 200 T (a fit extrapolated from 14 T) [C-001].

**Alternatives.** Pancakes are a property of weakly coupled layers, not of small thickness. With the paper's ξc = 1.43 nm and a bilayer repeat s ≈ 1.0 nm (half of c ≈ 20.5 Å [C-015]), ξc is about twice s/√2 ≈ 0.73 nm, the continuum side of the Lawrence–Doniach crossover. A 3D or thickness-spanning vortex lattice is the ordinary alternative and is not tested (P-5, P-12).

**Strongest reading.** For H∥c the onset line curves upward with n ≈ 1.7.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: p. 4; C-001
- **Would settle it:** a flux-transformer or thickness-dependence measurement of c-axis vortex coherence.
- **Summary:** An exponent cannot establish pancake vortices, and earlier work on the material points the other way. It is stated in the abstract but the later argument does not use it, so it is not counted as headline.

### C-06: Josephson vortices from nab = 0.6

**Claim (verbatim).** "The smaller value of nab is a hallmark of Josephson-vortex behavior, where vortices are elongated along the layers and their melting is governed by the much weaker interlayer Josephson coupling [57]." (p. 4)

**Internal evidence.** A fit without the 10 K point gives nab = 0.61, so the value is stable.

**Literature.** Ref. [57] is a study of FeSe in which the in-plane-field melting line is unusual because of Pauli limiting; the text read does not discuss Josephson vortices [C-002].

**Alternatives.** n ≈ 0.5 is the textbook temperature law of the parallel critical field of a thin film (not checked against a source in this run), which the paper itself fits to Hab_c2; a melting line bounded by it inherits that shape. Pauli limiting does the same. ξc > s/√2 (C-05) also argues against a Josephson-vortex regime.

**Strongest reading.** The in-plane onset line curves downward with n ≈ 0.6.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; paper: p. 3
- **Would settle it:** angle dependence of HTDO near θ = 90° or a thickness series.
- **Summary:** The exponent has ordinary explanations and the cited work is not about Josephson vortices.

### C-07: Liquid region shrinks on cooling

**Check.** Fig. 3(c): Hc2 − Hm falls from about 19 T at 20 K to about 10 T at 3 K (two-band curve). At T = 0 the fits give 40 T and 44 T (50.5 T with the fit of Fig. 2(d)).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The narrowing is visible in the data.

### C-08: Broader liquid region from disorder

**Claim (verbatim).** "the vortex liquid region remains extensive over the entire temperature range, indicating that disorder suppresses the vortex solid phase and broadens the liquid regime." (p. 4)

**Internal evidence.** The sample 2 inset shows Hm far below Hc2 at all temperatures. Disorder is inferred from transition width; no independent disorder measure, and two films only. Fig. S8 was not supplied.

**Alternatives.** Oxygen content or a different Tc distribution.

**Strongest reading.** Sample 2 has a wider region between its onset line and Hc2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(c) inset
- **Would settle it:** a controlled disorder series.
- **Summary:** The observation is shown; the cause is not tested.

## Group C summary

- Verdicts: 1 Supported, 3 Partially Supported, 3 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03
- Registry changes made in this phase: none
