# Phase 3: Group E, Pinning and creep

### E-01: Field dependence of kp

**Check.** Fig. 6 (sample #2): kp changes by less than about 20 % between 0.1 and 1.3 T at each temperature.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 6 shows this behaviour at all six temperatures.

### E-02: Superior pinning

**Claim (verbatim).** "the present REBCO CC are characterized by superior pinning properties even at high frequencies" (Abstract; Sec. V B, Fig. 9)

**Internal evidence.** Fig. 9: at 74–78 K the tapes read 5.5–9×10⁴ N/m² against about 2×10⁴ for the previous-generation tapes and 10⁴ for the [24] film. The [21] films end at 65 K already below the tapes' 74 K values.

**Literature.** [27] was measured at 48 GHz, with λ0 = 120–130 nm and no creep [C-006]; [26] has no creep term [C-005].

**Alternatives.** A λ0 difference changes kp by some 20 %, well short of the factor of 3 or more.

**Standard practice.** P-11.

**Strongest reading.** Among the samples plotted, these tapes have the largest kp near 77 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** kp at 74–81 K exceeds every plotted literature set by more than the analysis uncertainties.

### E-03: Factor over previous-generation tapes

**Check.** Fig. 9: about 9×10⁴ against 2.4×10⁴ N/m² at 74 K, and 6.5×10⁴ against 1.7–2.2×10⁴ at 77 K. [27] was measured at 48 GHz on 150–200 nm films and analysed without creep [C-006]; frequency and λ0 differ between the two analyses.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Read from Fig. 9 the ratio is 3–4.

### E-04: Twenty times the crystal kp at the same η

**Check.** At 80 K Fig. 9 gives 4.2×10⁴ against 1.8×10³ N/m² (23 times). The crystal values at high temperature come from a creep-free fit with fp of a few GHz at 31.7 GHz, and [26] states that precise values there need an analysis with creep [C-005].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005
- **Would settle it:** Re-fit the crystal data with creep, or compare at 70 K and below.
- **Summary:** The ratio is as plotted, but the source says its analysis is imprecise above 70 K.

### E-05: Uncertainty of kp

**Check.** In the re-inversion, λ0 = 120 and 180 nm give kp = 9.5 and 6.8×10⁴ N/m² at 76 K against 7.9×10⁴ at 150 nm. λ0 is taken from literature on other samples. The statement can at most refer to the random part.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III B–C, Fig. 9
- **Would settle it:** Include λ0 in the error bars.
- **Summary:** The assumed λ0 alone moves kp by more than a marker.

### E-06: Core-pinning scale

**Check.** Bc = Φ0/(2√2 π ξ λ) is the usual Ginzburg–Landau relation; the printed form has no π. With ξ = 1.5 nm, λ = 150 nm the usual form gives Bc = 1.04 T and Bc²/μ0 = 8.6×10⁵ N/m², close to the fitted kp(0) = 10⁶; the printed one gives a value π² larger. 1 − t^1.52 describes Bc2, so ξ² ∝ 1/(1 − t^1.52); with that, Eq. 11 is recovered.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. V B, Eq. 11
- **Would settle it:** Correct the two expressions.
- **Summary:** Eq. 11 follows, but the Bc expression lacks π and 1 − t^1.52 is the form of Bc2, not of ξ.

### E-07: Eq. 11 fits kp(T)

**Check.** Fit for this review to sample #2 (Fig. 9, ±5 % read): rms in ln kp is 0.046 with Tc = 91 K (kp(0) = 1.0×10⁶ N/m²) and 0.12 with Tc = 90 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** With Tc = 91 K the rms deviation in ln kp is 5 %.

### E-08: Columnar defects anchor the cores

**Claim (verbatim).** "We can thus conﬁrm that in the low ﬁeld region, the highly oriented defect structure deﬁnitively plays a crucial role in anchoring the vortex cores" (Sec. V B, p.10)

**Internal evidence.** The evidence is the shape of kp(T) over t = 0.81–0.93. Fits for this review with Tc free: (1 − t²)^1.5 (Tc ≈ 89.2 K), (1 − t²)^2 (Tc ≈ 91.5 K) and Eq. 11 (Tc ≈ 91.6 K) all reach rms 0.02–0.025 in ln kp; kp(0) then ranges from 5×10⁵ to 9×10⁵ N/m².

**Literature.** The paper cites [73] for directional pinning in other films; no angular data exist for these tapes.

**Alternatives.** Nanoparticles, strain fields or mixed pinning can give similar temperature laws over this range.

**Standard practice.** P-4, P-6: a field-angle measurement would separate oriented from isotropic pinning.

**Strongest reading.** kp(T) is compatible with core pinning by columnar defects. The authors' case, that the tapes contain nanorods (Sec. III A) and that the weak-pinning forms fail, does not exclude other strong pinning.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 9, Sec. V B
- **Would settle it:** kp as a function of field angle, or kp(T) down to low temperature, on these tapes.
- **Summary:** Simple power laws fit the narrow 74–85 K window as well as the columnar-defect form, and no angular or control data are given.

### E-09: Creep-factor definition of Up

**Check.** From χ = [I0(u/2)]⁻² one has Up = 2kBT I0⁻¹(χ^(−1/2)). At 74 K, χ = 0.08: the correct form gives Up ≈ 33 meV, as plotted in Fig. 10; Eq. 12 as printed gives about 87 meV. The plotted values are right.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II, Eq. 12, Fig. 10
- **Would settle it:** Correct Eq. 12.
- **Summary:** Inverting χ = I0(u/2)^-2 gives an argument χ^-1/2, and the plotted Up follows that, not Eq. 12.

### E-10: Field dependence of creep

**Check.** In the re-inversion χ rises with field with or without the pair-breaking term in λ (76 K: 0.063 to 0.090 with it, 0.047 to 0.069 without), so the trend stands. Nearly constant kp (E-01) does not obviously follow from migration to weaker sites, and collective effects or the assumed b dependence could also act. The text says "suggests".

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Would settle it:** A measurement or model that separates site statistics from collective effects.
- **Summary:** The rise of χ and fall of Up are robust; the site-filling picture is one untested explanation.

## Group E summary

- Verdicts: 4 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
