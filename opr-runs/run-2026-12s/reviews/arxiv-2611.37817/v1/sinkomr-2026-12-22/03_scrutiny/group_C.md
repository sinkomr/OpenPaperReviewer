# Group C: gate dependence of phase coherence

### C-01: gate tunes the WL feature

**Check.** Fig. 5(a) shows the magnetoconductance rising steadily from about 0.67 to 1.32 e²/πh at 4 T between Vg = 0 and 4 V. No leakage, hysteresis or negative-bias data are given.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5(a)
- **Summary:** Monotonic gate effect seen directly in the data.

### C-02: Lφ against gate voltage

**Claim (verbatim).** "the extracted Lϕ … increases from 48.05 ± 1.05 nm … at Vg = 0 V to 67.54 ± 1.34 nm" (p.7)

**Internal evidence.** Refitting the plotted fit curves gives Lφ = 49, 51, 55, 59, 66, 70 nm, within 2–4% of Fig. 5(b); refitting the dashed data with free parameters gives 43 to 67 nm. Here Lso does not fall far enough below Lφ for a visible antilocalization dip (below 0.01 e²/πh).

**Alternatives.** The prefactor A, not reported, is 0.37–0.57 and changes with gate; its trade-off with Lφ is not in the quoted errors (P-2).

**Strongest reading.** Lφ rises by about 40–55% from 0 to 4 V.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a,b)
- **Summary:** Independent refit reproduces the rise in Lφ.

### C-03: τφ nearly gate independent

**Claim (verbatim).** "The extracted phase-coherence time τϕ shows a weak gate dependence between 0 and 4 V, with an average value of 12.6 ps" (p.7)

**Internal evidence.** τφ = Lφ²/D. The implied D = 1.84 → 3.62 cm²/s doubles as σ doubles, and D = σπħ²/(e²m*) gives m* = 0.40 me, matching the literature value [C-004]. The method for D (Note 3) is not supplied.

**Alternatives.** Constancy is equivalent to Lφ ∝ √D. A one-parameter fit Lφ = 217 nm × √(σ/mS) reproduces all six points (rms 0.5 nm).

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b-d); C-004
- **Summary:** Consistent with Lφ and σ for a physically reasonable D.

### C-04: constant τφ implies electron-electron dephasing

**Claim (verbatim).** "The nearly gate-independent τϕ indicates that the increase in Lϕ under positive gate bias is due to enhanced carrier diffusion D … implying that electron-electron scattering is the main phase-relaxation mechanism." (pp.7-8)

**Internal evidence.** The first half follows from Eq. (5). The second does not: interaction dephasing in 2D depends on g = σh/e², the quantity the gate changes. The large-g (AAK) form gives τφ ∝ g/ln g. Here g = 1.3–2.5, where that logarithm is unreliable [C-014]; the self-consistent form of the same theory gives τφ rising about 35% over the gate range (8.7 to 11.7 ps), against a measured 12.6 ps with no trend.

**Alternatives.** Any gate-independent dephasing rate (magnetic impurities, two-level systems, external noise) gives the same Lφ ∝ √D. None is excluded. A weak gate dependence is compatible with interaction dephasing but does not select it.

**Strongest reading.** Lφ grows with gate mainly because D grows.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 5(c,d); C-002; C-014
- **Would settle it:** τφ against temperature at several gate voltages.
- **Summary:** A gate-independent dephasing time does not by itself identify electron-electron scattering.

### C-05: the AAK expression of Eq. (8)

**Claim (verbatim).** "the phase-coherence length Lϕ associated with inelastic electron-electron scattering with small energy transfer can be expressed as" (p.8, Eq. 8, cited to ref. 26)

**Internal evidence.** Eq. (8) is Lφ = (h²σ/πe²)[m* kT ln(σh/e²)]^-1/2 = 2ħg/√(m* kT ln g).

**Literature.** Eq. (3) of ref. 26 is Lφ = ħg/√(4m* kT ln g), four times smaller [C-002]. Eq. (8) matches Eq. (2) of ref. 24 instead [C-012]. From D = għ/(2m*) and 1/τφ = (kT/ħg) ln g, this review gets Lφ = ħg/√(2m* kT ln g), 2^(3/2) below Eq. (8). With m* = 0.4 me [C-004], Eq. (8) gives 170–190 nm and the derived form 60–67 nm, against 48–68 nm measured.

**Strongest reading.** Lφ ∝ g/√(T ln g) at large g; the printed prefactor is too large.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (8); C-002; C-012
- **Would settle it:** State and use a derived prefactor with m*.
- **Summary:** The printed prefactor differs from the cited source by a factor of four.

### C-06: linear Lφ(σ) as an AAK fit

**Claim (verbatim).** "The linear dependence between Lϕ and σxx fitted by the AAK theory indicates that the electron-electron interaction is the dominant phase-relaxation mechanism" (p.8)

**Internal evidence.** The line in Fig. 5(d) is not the AAK expression: it has an intercept of about 28 nm at σ = 0, and Eq. (8) goes as g/√ln g. At the plotted g = 1.27–2.50, Eq. (8) predicts Lφ(Vg)/Lφ(0) = 1.00, 0.93, 0.90, 0.91, 0.95, 1.01, against measured 1.00, 1.05, 1.13, 1.20, 1.33, 1.41. No prefactor or m* changes that shape.

**Literature.** The flat prediction comes from the ln g step, which holds for g ≫ 1 and is reported to fail below g ≈ 5 [C-014]. This review solved the self-consistent form given there, 1/τφ = (kT/ħg) ln(kTτφ/ħ), with m* = 0.4 me [C-004]: Lφ = 40, 43, 46, 53, 59, 65 nm, within 4–17% of the data, rising 63% against 41%. Ref. 26's test (constant Lφ/σ; here 980 → 700 nm/mS) is also a large-g test [C-002].

**Alternatives.** Lφ = const × √σ (constant τφ) fits as well as the line; other mechanisms are not excluded.

**Strongest reading.** Lφ(σ) is compatible, in size and trend, with interaction dephasing. The paper's own equation and straight-line fit do not show this, and compatibility does not establish dominance.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (8) and Fig. 5(d); C-002; C-014
- **Would settle it:** A theory valid at g ≈ 1–3 plotted over the data, with no free line.
- **Summary:** The data are compatible with interaction dephasing, but not through the printed equation or the straight-line fit.

### C-07: electron-electron interaction dominates at 1.7 K

**Claim (verbatim).** "the electron-electron interaction is the dominant phase-relaxation mechanism at 1.7 K" (Abstract)

**Internal evidence.** The abstract rests it on the gate dependence of Lφ. The argument as written fails: constant τφ is not diagnostic (C-04), and Eq. (8) as printed predicts no rise (C-06). The data themselves do not count against the claim: interaction theory evaluated self-consistently gives Lφ of about the measured size and trend [C-014], and the temperature series on another device (p = 1.2–1.4, B-06) is in the range usual for interaction dephasing.

**Alternatives.** Magnetic impurities, electron-phonon coupling and external noise are not tested (P-5). There are no gate-resolved temperature data.

**Strongest reading.** The Lφ data are consistent with electron-electron interaction as a main source of dephasing at 1.7 K. Dominance over other sources is not demonstrated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3(c), 5(c,d); C-014
- **Would settle it:** Lφ(T) down to 1.7 K at several Vg, compared with the interaction rate in magnitude and σ dependence.
- **Summary:** Consistent with interaction dephasing; the paper's argument does not show it is dominant.

### C-08: similar gate trends interpreted elsewhere

**Claim (verbatim).** "Similar gate-dependent trends have been reported in other 2D semiconductors such as MoS2 … and n-type tellurium …, where gate-dependent coherence was interpreted as electron-electron-interaction-induced dephasing." (p.8)

**Check.** Ref. 24 does interpret a near-linear gate dependence that way [C-012]. Ref. 23 reports Lφ rising with density but infers electron-electron dephasing from the temperature exponent [C-011].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-011; C-012
- **Would settle it:** Cite ref. 23 for the temperature-based argument.
- **Summary:** Correct for tellurium; for MoS2 the inference came from temperature dependence.

### C-09: gate modulates conduction and mobility

**Claim (verbatim).** "a top gate enables modulation of channel conduction and electron mobility" (Conclusions)

**Internal evidence.** σ doubles (Fig. 5d). No Hall density is given for the gated device, so mobility is not separated from density. A 20 nm Al2O3 gate (relative permittivity about 9) at 4 V would add up to about 1 × 10^13 cm^-2.

**Strongest reading.** The gate modulates the conductance.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5(d); paper: p.7
- **Would settle it:** Hall measurements at each Vg.
- **Summary:** Conductance modulation is shown; mobility modulation is not.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-06
- Registry changes made in this phase: none
