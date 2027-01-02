# Scrutiny, group A: Samples and bulk characterization

### A-01: Crystal structure

**Check.** The refinement reproduces the peak positions; intensity residuals are visible at a few peaks (preferred orientation is a likely reason) and do not bear on the lattice constant.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(g)
- **Summary:** Rietveld refinement indexes the observed peaks; value routine.

### A-02: Single-crystal quality

**Check.** Discrete spots and a (111)/(222) scan support single crystallinity; no rocking-curve width is given to quantify quality.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1(b), 1(g) inset, S1(b)
- **Summary:** Discrete Laue and SAED spots and (hhh) reflections support single crystals.

### A-03: Transition temperature

**Check.** Fig. 1(h) shows a sharp transition at 10 Oe and Fig. 1(j) a jump at 3.80(3) K. Published values are 3.58 K [C-004] and 3.6–3.8 K [C-001].

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1(h), 1(j); C-001; C-004
- **Summary:** Sharp diamagnetic and heat-capacity transitions, consistent with published 3.58–3.8 K.

### A-04: Heat-capacity transition

**Check.** A clear jump in Cel and in C/T against T² is shown; it establishes bulk superconductivity.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(j)
- **Summary:** The jump is plainly resolved.

### A-05: Heat-capacity jump size

**Check.** With γn = 2.59 mJ mol⁻¹ K⁻² and Tc = 3.80 K, γnTc = 9.8; the fitted curve peaks near 24.5, giving 1.49. The first point above Tc (about 11.4 at 4.0 K, against γnT ≈ 10.4) suggests a data-based value could be as low as 1.25. Either is a bulk jump of BCS size. This matters for A-06.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(j), Table S1
- **Summary:** Recomputed about 1.5 from the fitted jump; points just above Tc would give about 1.25.

### A-06: Critical field from magnetization

**Claim (verbatim).** "to obtain the critical field, HC (0) = 187.5(5) Oe" (II.b, Fig. 1(i))

**Internal evidence.** Calculation. The Rutgers relation, exact thermodynamics at Tc, is ΔC = (Tc/µ0)(dBc/dT)². With HC(T) = HC(0)(1 − t²) and HC(0) = 187.5 Oe, dBc/dT = 2 × 18.75 mT / 3.74 K = 1.00×10⁻² T/K, so ΔC = 3.74/(4π×10⁻⁷) × (1.00×10⁻²)² = 3.0×10² J m⁻³ K⁻¹. The paper's ΔC = 1.48 × γn Tc, with γn = 2.59 mJ mol⁻¹ K⁻² and molar volume 2.82×10⁻⁵ m³, is 5.1×10² J m⁻³ K⁻¹: 1.7 times larger. Independently of any shape at lower temperature, the jump needs a slope |dBc/dT| = √(µ0ΔC/Tc) = 13.1 mT/K at Tc, against 10.0 mT/K for the fit. Equivalently it needs HC(0) ≈ 244 Oe for a parabola (about 280 Oe with the BCS slope 1.74 HC(0)/Tc). A second route: BCS condensation energy 0.236 γn Tc² = Bc²/2µ0 gives Bc(0) ≈ 276 Oe. Also, both M–H insets show the 1.8 K signal vanishing near 110–125 Oe (±10), while the fit puts HC(1.8 K) = 144 Oe.

**Literature.** Bezotosnyi et al. [C-001] obtained 283 Oe from the entropy difference and 275 Oe from Tc(H) on SnAs. Their table quotes 178 Oe from Wang et al., close to this paper's value, so the literature is itself split.

**Alternatives.** The jump could be overestimated (A-05: data-based value 1.25 would need HC(0) ≈ 225 Oe, still well above 187.5). A field-calibration error, or reading the M–H peak, near (1 − N)HC, instead of the closing field could lower HC. The paper does not discuss any of this.

**Standard practice.** A type-I claim normally compares HC from magnetization with the condensation energy from C(T) (P-16). It is not done here.

**Strongest reading.** The magnetization signal disappears near the plotted fields; that these equal the thermodynamic critical field is inconsistent with the paper's calorimetry.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 1(h) inset, 1(i), 1(j), Table S1; C-001
- **Would settle it:** In-field specific heat, and integration of a reversible M(H) on the same crystal, both converted to Bc.
- **Summary:** The paper’s own heat-capacity jump and γn require a thermodynamic critical field of about 245–280 Oe.

### A-07: Coupling constant from C(T)

**Check.** Calculation: ln(ΘD/1.45Tc) = 3.63 gives λ = 1.512/2.296 = 0.66. The ±0.01 excludes the choice of µ*; 0.66 is often called weak-to-intermediate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SM Eqs. 9–11
- **Summary:** Inverted McMillan formula with ΘD = 204 K and assumed µ* = 0.13 reproduces 0.66.

### A-08: Isotropic s-wave gap

**Claim (verbatim).** "the superconducting gap symmetry exhibits isotropic s-wave behavior (Fig. 1(j)). Furthermore, the BCS energy gap ∆(0)/kB TC was estimated at 1.79(5)" (II.b, Fig. 1(j))

**Internal evidence.** Cel is shown from about 2 K to 4.6 K with a one-gap curve; below 2 K the curve is extrapolation. No alternative gap model is fitted.

**Literature.** Two other SnAs studies report fully gapped s-wave behaviour, with data to lower temperature or in field [C-001, C-003], so the conclusion is very likely right.

**Alternatives.** Anisotropic or two-gap forms can fit C(T) above t ≈ 0.5.

**Standard practice.** Data to about Tc/10 and a comparison of gap models (P-5).

**Strongest reading.** The specific heat between 2 K and Tc is consistent with a single s-wave gap of about BCS size.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(j); C-001; C-003
- **Would settle it:** Specific heat below 1 K with fits of competing gap models.
- **Summary:** Data stop near 2 K (t ≈ 0.53); consistent with s-wave but does not by itself fix isotropy.

### A-09: Fermi temperature

**Claim (verbatim).** "The effective electron mass m∗ = (ℏkF )2 γn /π 2 nkB2 in terms of electron mass me yields the value of 1.25(5)me , which further gives the value of TF as 53912(29) K." (SM p.14, Table S1)

**Internal evidence.** Calculation with the paper's inputs: n = 12/187.35 Å³ = 6.41×10²⁸ m⁻³; kF = 1.238×10¹⁰ m⁻¹; γn per volume = 91.8 J m⁻³ K⁻²; m* = ħ²kF²γ/(π²nkB²) = 1.43 me; TF = 4.75×10⁴ K. The ±29 K (0.05%) cannot follow from a 4% uncertainty on m*. kF is printed with exponent −10 where +10 is meant.

**Literature.** Bezotosnyi et al. quote m* = 1.41 me for SnAs [C-001], agreeing with the recomputation.

**Alternatives.** None needed: arithmetic.

**Standard practice.** Recompute derived numbers (P-10).

**Strongest reading.** TF is of order 5×10⁴ K, so the Uemura-plot placement is unchanged.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SM p.14, Table S1
- **Would settle it:** Corrected m*, TF and uncertainties.
- **Summary:** The stated formula and inputs give m* ≈ 1.43 me and TF ≈ 4.75×10⁴ K.

## Group A summary

- Verdicts: 6 Supported, 1 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03, A-06, A-07
- Registry changes made in this phase: none
