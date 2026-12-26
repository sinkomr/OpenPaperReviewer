# Phase 3: Group C, Heat capacity and transport

### C-01: heat-capacity fit

**Check.** The fit reproduces Fig. S5: at T = 7 K it gives Cp/T = 162 mJ/mol/K², at T² = 90 K² about 228, matching the data. γ = 121 is close to the 0.115 J/mol/K² seen just above Tc (Fig. 3d). β = 0.41 corresponds to a Debye temperature near 470 K for 22 atoms. The quoted errors are fit errors only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p.4; Fig. 2c, S5
- **Summary:** Fit matches the plotted data and the sub-kelvin normal state.

### C-02: T⁴ term negligible below 7 K

**Claim (verbatim).** "reveals insignificant contribution from Cp/T ∝ T4 term under low temperatures" (p.4; Fig. S5)

**Internal evidence.** With the paper's own coefficients, βT² = 0.41×49 = 20.1 and αT⁴ = 0.0087×2401 = 20.9 mJ/mol/K² at 7 K. The two terms are equal there (crossover at √(β/α) = 6.9 K); at 6 K αT⁴ is still 11 against 15.

**Literature.** Not citation-dependent.

**Alternatives.** None: arithmetic.

**Standard practice.** P-7.

**Strongest reading.** The T⁴ term is small only well below 7 K (under 20 % of βT² below about 3 K). γ is not affected, since the term was included in the fit.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.4 fit coefficients
- **Would settle it:** Correct the sentence.
- **Summary:** At 7 K the T⁴ term equals the T² term.

### C-03: γ independent of field to 9 T

**Check.** Fig. S5 shows 0, 5 and 9 T data overlapping within their scatter (about ±0.008 J/mol/K²) below T² = 50 K².

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p.4; Fig. S5
- **Summary:** Data overlap within scatter.

### C-04: γ shows strong correlations like heavy fermions

**Claim (verbatim).** "γ (Mo4PtGa17) is comparable to many heavy-fermion systems … suggesting strong electronic correlations" (p.4)

**Internal evidence.** γ = 121 mJ/mol/K² is per formula unit with 22 atoms and four Mo (30 per Mo). Fig. 4c gives N(EF) ≈ 20 ± 3 states/eV/f.u. (U = 0), so the band value is π²kB²N/3 = 2.36×20 ≈ 47 mJ/mol/K². The ratio is γ/γband ≈ 2.6 (about 2.2–3.0 for the reading error). If the 20 were per spin it would be 1.3. N(EF) sits on the flank of a peak of ~45 states at −20 meV, where γband would be ~106.

**Literature.** Comparison values for UTe2, YMn2 and UAl2 (refs. 8, 27, 28) were not opened in this review.

**What speaks for the paper.** The same N(EF) gives a band Pauli susceptibility of only about 6.5×10⁻⁴ emu/mol against 5.4–6.2×10⁻³ measured, so exchange enhancement is large even though the mass enhancement is not.

**Alternatives.** A large γ can come from a large band DOS and ordinary electron–phonon and spin-fluctuation renormalization. The paper does not compare γ with its own DOS.

**Standard practice.** A claim of strong correlation normally quotes γ/γband (P-9).

**Strongest reading.** The molar γ is large for a d-electron compound; renormalization beyond DFT is a moderate factor of about 2–3.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, Fig. 4c
- **Would settle it:** Quote N(EF) from the DFT and the resulting mass enhancement, or measure m* by quantum oscillations.
- **Summary:** Much of γ is band DOS; enhancement over DFT is only about 2.6.

### C-05: metallic, RRR ~27

**Check.** Fig. 2f shows ρ falling monotonically from 4.1 mΩ cm to 0.15 mΩ cm. The ratio is independent of geometry. The absolute values are questioned under C-06.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p.6; Fig. 2f
- **Summary:** RRR follows from the data.

### C-06: T² coefficient and Fermi liquid

**Claim (verbatim).** "A(Mo4PtGa17) is 0.154 (9) μΩ cm/K2, suggesting Fermi-liquid behavior under low temperatures and strongly correlated electrons" (p.6; Fig. 2f)

**Internal evidence.** The inset fit to 10 K follows ρ0 + AT² over a change of only about 15 μΩ cm on 152, with scatter of a few μΩ cm; no exponent is fitted. The absolute scale is uncertain. In the dirty limit −μ0dHc2/dT = 4kB e N(0)ρ0/π; with N(0) from γ (8.3×10⁴⁷ J⁻¹m⁻³) and ρ0 = 1.515×10⁻⁶ Ω m this gives 3.5 T/K, five times the measured 0.68 T/K (Fig. S7). A clean-limit term would only raise the slope, and ρ0 and γ imply a mean free path of a few nm, well below the clean-limit BCS coherence length. ρ(300 K) ≈ 4.1 mΩ cm is also high, but this is weak evidence here: the paper calls the bands those of a heavily p-doped semiconductor, and integrating Fig. 4c above EF gives only about one hole per formula unit, for which a one-sheet Ioffe–Regel estimate (ρ = 3π²ħ/e²kF²l, l = 3–6 Å) is already about 1–2.5 mΩ cm.

**Literature.** [C-006] ties saturation to a mean free path near the atomic spacing and notes that the corresponding resistivity is large when the carrier concentration is small.

**Alternatives.** Grain boundaries, cracks and current paths in a multidomain cluster raise the apparent ρ by a geometric factor, which scales ρ0 and A alike and leaves RRR nearly unchanged. Several bands with very different diffusivities could lower the Hc2 slope below the single-band estimate without any geometric error. Even five times smaller, A would not be that of a simple metal, so electron–electron scattering is not in question; the size of A and the comparisons with other materials are.

**Standard practice.** Contact geometry, sample dimensions and a geometry uncertainty are not given (P-2, P-11).

**Strongest reading.** ρ is consistent with a T² law below 10 K; the value of A is uncertain and may be overestimated by a factor of several.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f, Fig. 3a, Fig. S7; C-006
- **Would settle it:** Resistivity of a single-domain crystal or a focused-ion-beam bar with measured geometry, and a free-exponent fit to lower temperature with field suppressing superconductivity.
- **Summary:** T² form fits, but the absolute scale of A is uncertain, possibly by several times.

### C-07: Kadowaki–Woods ratio

**Claim (verbatim).** "It is found that RKW(Mo4PtGa17) ~ 1.05 × 10-5 μΩ cm mol2 K2/mJ2, suggesting heavy-fermion-like behavior." (p.6)

**Internal evidence.** 0.154/121² = 1.05×10⁻⁵ μΩ cm mol² K²/mJ² recomputes. It inherits the geometry error of A. If ρ is high by the factor of five indicated under C-06, the ratio is about 2×10⁻⁶.

**Literature.** Ref. 39 gives 10 μΩ cm mol² K²/J² for many heavy fermions and 0.4 for transition metals, and shows that the ratio depends on carrier density and other material properties [C-003].

**Alternatives.** A multidomain geometric factor raises A without any change in correlations. A low carrier density, as the DFT bands suggest, also raises A/γ² without stronger correlations [C-003].

**Standard practice.** A comparison of this ratio across materials needs a reliable absolute A and ideally the normalization of ref. 39 (P-12).

**Strongest reading.** The quoted numbers give a ratio at the heavy-fermion value, but it cannot be used as evidence.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.6; C-003
- **Would settle it:** Re-measure A on a sample of known geometry.
- **Summary:** Ratio rests on an uncertain absolute resistivity and depends on carrier density.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-04, C-06, C-07
- Registry changes made in this phase: headline flags set to no where neither title nor abstract states the claim (among B-02, C-01, C-04, C-06, C-07, D-06, D-10, E-03, E-04); no splits or merges
