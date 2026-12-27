# Group E: Low-temperature hopping

Re-read for this group: p.8 para 3 to p.10 para 2; Fig. 5; S5.

### E-01: 2D Mott VRH describes 2–10 K; ES also acceptable

**Claim (verbatim).** "the temperature dependence is well described by two-dimensional Mott variable-range hopping … although Efros–Shklovskii (ES) hopping also provides acceptable fits over this limited temperature range [61]" (p.9)

**Internal evidence.** Fig. 5(a) shows straight lines of log ρb against T^(−1/3) for each Vg,min over 2–10 K; the data follow them closely. Residuals and goodness-of-fit numbers are not given, and ES fits are not shown anywhere, though S5 says "the Mott law gives a slightly better fit" and that ES cannot be excluded. Over a factor of five in temperature, p = 1/3 and p = 1/2 are hard to separate, as the paper itself says. A simple Arrhenius law with a gap-scale energy is excluded by the weak temperature dependence (ρ changes by less than ten times over 2–10 K).

**Literature.** The Mott and ES forms are standard [60, 61]. Ref. [63] gives the gate-screened Mott regime [C-003]; Ref. [36] predicts ES between puddles in ungated geometry [C-002]; SI [7] reports an ES-to-Mott crossover near a metal plane [C-010].

**Alternatives.** ES or another exponent; the paper acknowledges this, which is what the claim says.

**Standard practice.** Show both fits with residuals and an objective comparison (P-26). Optional here, because the claim itself admits that ES is not excluded.

**Strongest reading.** As written: the data are consistent with 2D VRH, Mott fits well, and ES is not excluded.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-02: TM and ρ0 values

**Check.** Fig. 5(b, c) show TM ≈ 97 K (untrained), ≈166 K at −1 V and 125–130 K for more negative Vg,min, and ρ0 ≈ 2.1, ≈5.6 and 4–4.5 h/e², as stated. Recomputing: ρ0 exp[(TM/T)^(1/3)] at 3 K for −1 V gives ≈250 h/e², consistent with Fig. 5(a). No parameter uncertainties are given, and TM and ρ0 are correlated in such fits, which bears on the interpretation (E-05) but not on the stated values.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-03: ES localization length ξ ≈ 250–350 nm

**Claim (verbatim).** "For ES hopping, assuming a given effective dielectric constant yields ξ ≈ 250–350 nm." (p.9)

**Internal evidence.** The TES values, the dielectric constant used and the calculation are not given in the main text, and S5 (cited) contains only the Mott estimate. The number cannot be recomputed.

**Literature.** The formula kB TES = 6.2e²/(κξ) is correctly taken from Ref. [63] [C-003].

**Alternatives.** Not applicable.

**Standard practice.** Give the fitted TES and κ (P-4).

**Strongest reading.** Cannot be judged from the material supplied.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: S5 (no ES estimate)
- **Would settle it:** The fitted TES values and the κ used.

### E-07: Mott localization length ξ ≈ 300–400 nm

**Check.** Recomputed from S5 in Gaussian units: g(0) = ακ/(e²d) = 0.1 × 17.4/(e² × 120 nm) ≈ 1.0 × 10¹² cm⁻² eV⁻¹, and ξ = [13.8/(g kB TM)]^(1/2) ≈ 350 nm for TM = 130 K; for TM = 166 K and 97 K, ≈310 and ≈405 nm, matching 300–400 nm. The formulas are as in Ref. [63] (α ≈ 0.1, β ≃ 14) [C-003]. Hop length R ≈ ⅓ξ(TM/T)^(1/3) gives ≈270 nm at 10 K and ≈470 nm at 2 K, as stated. The value of κ ≈ 17.4 as a "capacitance-weighted average" is not derived, and α is uncertain; ξ scales as (ακ)^(−1/2), so a factor-two change moves ξ by about 40 %. The estimate is presented as model-dependent, which is how it is supported.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-04: Large ξ favours hopping between puddles

**Claim (verbatim).** "they substantially exceed the characteristic decay length of a state in an intact gap, ħv/Δ ≈ 20–25 nm [36,62] … This comparison may favor a picture of charge-carrier hopping between extended electron and hole puddles separated by narrow tunnel barriers, as described in Ref. [36]" (p.9)

**Internal evidence.** ξ ≈ 300–400 nm (E-07) is an order of magnitude above 20–25 nm; this survives the factor-of-two uncertainties of the estimate. The band velocity v is not given; ħv/Δ = 20–25 nm with Δ = 20 meV implies ħv ≈ 0.4–0.5 eV·nm (v ≈ 6–8 × 10⁵ m/s), a plausible value.

**Literature.** Ref. [36] describes hopping between puddles with ξ = a/S set by tunnelling across narrow barriers, which can be large [C-002]. It treats ungated systems in which the low-T law is ES.

**Alternatives.** Hydrogen-like shallow impurity states in InAs have Bohr radii of tens of nm, still well below 300 nm, so they do not readily explain ξ ≈ 300 nm; extended band-tail states near a percolation threshold could. The paper's wording ("may favor") allows for this.

**Standard practice.** A hedged interpretation; nothing more is needed for the strength claimed.

**Strongest reading.** As written: the estimated ξ is much larger than an intact-gap decay length, which fits the puddle picture.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-05: Higher TM may reflect smaller ξ

**Check.** With kB TM = 13.8/(gξ²) and kB TES = 6.2e²/(κξ), a rise in T0 at fixed g or κ means a smaller ξ; the statement is conditional on exactly this ("provided that g and κ remain approximately unchanged"). Whether g is unchanged is not tested; the claim makes no stronger statement than the algebra allows.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-06: VRH parameters suggest modified disorder-assisted conduction despite an unchanged gap

**Claim (verbatim).** "Low-temperature data are consistent with variable-range hopping, whose training-dependent parameters suggest modified disorder-assisted conduction despite an unchanged bulk gap." (abstract)

**Internal evidence.** The low-T data are consistent with VRH (E-01). TM and ρ0 change with training (E-02), which is by definition a change in the hopping (disorder-assisted) conduction. The "unchanged bulk gap" comes from 80–110 K data in a different cooldown (D-04; the paper flags the shifted training sequence in the Fig. 5 caption).

**Literature.** Ref. [44] reports training-dependent Coulomb scattering in TQWs [C-009]; Ref. [36] links Coulomb disorder to hopping between puddles [C-002].

**Alternatives.** A change in g (density of localized states) rather than ξ, or a shift of the Fermi level within the impurity band, would also change TM; the claim only says "modified disorder-assisted conduction", which covers these.

**Standard practice.** Adequate for the hedged claim.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group E summary

- Verdicts: 6 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-06 (F-05)
- Registry changes made in this phase: E-03 split into E-03 (ES estimate) and E-07 (Mott estimate); applied in `02_claims_registry.md`
