# Group F: Carrier profiles, diffusion and transport

The numerical checks in this group use a reproduction of the paper's 1-D model: Eq. (4a) with the Table II coefficients (A = 10⁵ s⁻¹), the initial profile N₀(z) = (Φ/E_s) Q_abs(z) with Q_abs digitized again in Phase 7 from the Fig. 2d fill (pixel extraction at 600 dpi; surface 6.1×10⁻³ nm⁻¹, minima 0.9×10⁻³ at ≈ 146 nm and 0.33×10⁻³ at ≈ 204 nm; ± 0.1×10⁻³), a 2 nm mesh, no-flux boundaries, D(t) read off Fig. 6b, Φ = 50 μJ cm⁻², E_s = 2.384 eV. It gives surface N₀ = 8.0×10¹⁸ and mean N₀ = 3.2×10¹⁸ cm⁻³ (paper: 3.3×10¹⁸; −4%). With D(t) it reproduces Fig. 6c at the surface (6.9, 4.2, 1.49, 0.37×10¹⁸ at 1, 10, 100, 1000 ps against 7.0, 4.2, 1.55, 0.4 read from the figure) and at 205 nm (0.54, 0.87, 0.95, 0.35×10¹⁸ against ≈ 0.58, 0.81, 1.03, 0.42 read from the figure), so the reproduction is good to about 10–15%. (The first reproduction of Phase 3 used a Q_abs whose deepest minimum was too shallow; its values for the minimum near 205 nm were wrong and are replaced by this table.)

| Case | max/min of N(z) at 1 ps | at 10 ps | at 100 ps | at 1000 ps |
|---|---|---|---|---|
| D = 0 | 16.6 | 10.3 | 3.78 | 1.51 |
| D(t) as Fig. 6b | 12.9 | 4.85 | 1.64 | 1.05 |
| D = 0.0254 cm² s⁻¹ (μ = 1) | 15.1 | 6.6 | 1.66 | 1.06 |
| D = 5×10⁻⁴ cm² s⁻¹ (illustrative value, not from a source) | 16.5 | 10.1 | 3.39 | 1.23 |

### F-01: Higher-order recombination homogenizes the profile

**Claim (verbatim).** "both higher-order recombination … lead to homogenization of carrier density within 100 ps" (Abstract; Conclusions, p.9). The diffusion part is F-02.

**Internal evidence.** In the reproduction with D = 0 the contrast between the highest and lowest density falls from 16.6 at 1 ps to 3.78 at 100 ps and 1.5 at 1 ns: the surface decays ×5.2 against ×2.6 for the spatial mean (paper: "∼4" and 2.4; Fig. 6c: 4.5; with D(t) the reproduction gives 4.6 and 2.4), because the loss rate grows with N (τ_c ≈ 10 ps at the surface against ≳ 100 ps at the minima). This is a general property of the nonlinear terms for any B, C of the quoted size.

**Literature.** C-001, C-002 (recombination order at high density).

**Alternatives.** None for the direction of the effect; the amount depends on B, C (D-01).

**Standard practice.** A model-derived profile; not directly measured (see F-07).

**Strongest reading.** Nonlinear recombination alone reduces the density contrast by a factor of ≈ 4 within 100 ps for the paper's B and C.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Reproduction with D = 0: contrast falls 16.6 → 3.8 by 100 ps from the nonlinear loss alone.

### F-02: Diffusion homogenizes the profile

**Claim (verbatim).** "carrier diffusion lead to homogenization of carrier density within 100 ps" (Abstract; Conclusions, p.9)

**Internal evidence.** With D(t) from Fig. 6b the contrast at 100 ps is 1.64 against 3.78 for D = 0 (table above), so in the model diffusion more than halves the residual contrast. D is not measured: μ is bounded between 1 (electron drift mobility, C-008) and 7.3 cm² V⁻¹ s⁻¹ and moves linearly with T_e − T_l (C-08), and the D(t) shape does not matter: constant D = 0.0254 cm² s⁻¹ gives 1.66. The result depends on the floor value of D. The transport model carries a single electron-like mobility. For a charge-neutral electron–hole plasma the diffusion is ambipolar, D_a = 2D_eD_h/(D_e + D_h) for n = p, which is limited by the slower carrier. The abstract of Sakata et al. says only that the ratio of the electron to the hole drift mobility in a-Si:H was determined (C-011); neither its value nor which carrier is slower is in the abstract, so that the two differ and that holes are the slower carrier is the reviewer's recollection, not opened (corrected in Phase 7: Phase 3 had said the abstract shows they differ). For illustration, D = 5×10⁻⁴ cm² s⁻¹ gives 3.39 at 100 ps, close to D = 0 (3.78). No test with D = 0 is shown, and the spectra are not shown to require diffusion.

**Literature.** C-008, C-014 (electron mobility); C-011 (electron vs hole drift mobility); Hack et al. report a zero-field minority-carrier diffusion length of about 210 nm in thick a-Si:H devices (C-013).

**Alternatives.** Hole-limited ambipolar D; profile smoothing by the nonlinear recombination alone (F-01).

**Standard practice.** An assumed transport coefficient must be tested by fits with D = 0 and with alternatives (P-6, P-8, P-30).

**Strongest reading.** If D is at least about 0.026 cm² s⁻¹, diffusion in the model reduces the density contrast at 100 ps from ≈ 3 to ≈ 1.6; whether the carriers diffuse that fast has not been shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b,c, SM II.C, S3; C-008; C-011
- **Would settle it:** Fits with D = 0 and D(t) on all fluences, and a measurement of D, e.g. films of several thicknesses or spatially resolved imaging.
- **Summary:** In the model diffusion halves the residual contrast, but D is assumed (electron mobility, no ambipolar treatment) and untested.

### F-03: T_e stays elevated for 100 ps

**Claim (verbatim).** "Importantly, the electronic temperature remains elevated over a timescale of 100 ps due to the relatively slow rate of decay of the optical phonon population [63]." (Sec. III E, p.9)

**Check.** In Fig. 6a ΔT_e is ≈ 3.6 K for 1–5 ps and falls to ≈ 1 K by 100 ps, where ΔT_p and ΔT_l are equal; T_e − T_l, which drives μ in the model, is near zero by ≈ 100 ps, when D reaches its floor (Fig. 6b). In the model this follows from the assumed τ_pl ≈ 10 ps and heat fed in by recombination, not from a slow optical-phonon decay. Ref. [63] concerns lead halide perovskites (C-005); it does not report a-Si:H.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a,b; C-005
- **Summary:** Holds loosely inside the model; the cited source concerns perovskites.

### F-04: L_D(t)

**Check.** L_D = √(Dτ_c). At 2 ns: D = 2.5 nm² ps⁻¹, N ≈ 2×10¹⁷ gives 1/τ_c = BN + CN² = 2.6×10⁸ + 6×10⁷ = 3.2×10⁸ s⁻¹, τ_c = 3.1 ns, L_D = √(2.5 × 3100) = 88 nm (Fig. 6b: 85 ± 3 nm). At 1 ps: D = 7 nm² ps⁻¹, τ_c = 10 ps → 8–11 nm (Fig. 6b: ≈ 11 nm). The qualitative shape (fall in the first ps, then growth) follows from D(t) and τ_c(t). L_D here is a transient, hot-carrier-era quantity.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Recomputed L_D (88 nm at 2 ns, ≈ 8–11 nm at 1 ps) agrees with Fig. 6b given its inputs.

### F-05: Decay factors at 100 ps

**Check.** Fig. 6c (400 dpi): surface 7.0×10¹⁸ at 1 ps to 1.55×10¹⁸ at 100 ps, a factor 4.5 ± 0.3 against the text's "∼ 4"; the reproduction with D(t) gives 4.6 (from 1 ps) and 2.4 for the integrated density, as in the text. The surface factor in the text is slightly low.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Summary:** Fig. 6c gives ≈ 4.5 at the surface; the text says ∼4; the integrated factor 2.4 is plausible.

### F-06: Behaviour at 200 nm

**Claim (verbatim).** "At a depth of 200 nm, the initial carrier density is more than an order of magnitude lower than near the surface, resulting in a much longer effective τc . As a consequence, we observe that the local carrier density in this region instead exhibits a net rise after 100 ps." (Sec. III E, p.9)

**Internal evidence.** Fig. 6c re-read in Phase 7 (crops at 600 and 1200 dpi; axis calibrated on the 0, 1, 3, 5, 7×10¹⁸ ticks; ± 0.1×10¹⁸). At the Q_abs minimum near 205 nm (Fig. 2d: 0.33×10⁻³ nm⁻¹ against 6.1×10⁻³ at the surface, i.e. 18 times lower) the profile is ≈ 0.58×10¹⁸ at 1 ps, ≈ 0.81×10¹⁸ at 10 ps, ≈ 1.03×10¹⁸ at 100 ps and ≈ 0.42×10¹⁸ at 1000 ps. The surface is 7.0×10¹⁸ at 1 ps, so the 1 ps density at 205 nm is 12 times lower ("more than an order of magnitude" holds), and it rises by a factor of about 1.8 between 1 and 100 ps. The reproduction (table above) gives 0.54, 0.87, 0.95, 0.35×10¹⁸ at 205 nm and no rise with D = 0 (0.44 → 0.40). Phase 3 had read ≈ 0.95×10¹⁸ at 1 ps and a decrease, and had used a Q_abs with a too shallow minimum; that reading was wrong (the lower outline of the dip is drawn faintly under the translucent 10² ps fill). The paper's "after 100 ps" is read as "by 100 ps": the rise is between 1 and 100 ps and the density then falls again by 1000 ps.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6c, p.9; paper: Fig. 2d
- **Summary:** Fig. 6c shows ≈ 12× lower density at 205 nm at 1 ps and a rise of ≈ 1.8× by 100 ps; a reproduction agrees.

### F-07: Properly extracting the temporal and depth-resolved evolution

**Claim (verbatim).** "our model accounts for progressive carrier localization in time and thermally driven changes to electronic structure near the absorption edge, allowing us to properly extract the temporal and depth-resolved evolution of charge carriers." (Abstract)

**Internal evidence.** N(z, t) (Figs. 4a, 6c) is the solution of Eq. (4) for fitted B, C and assumed D; the depth information is inferred through the TMM profile, not measured. The spectra of one probe geometry sum over depth. Whether the fits are sensitive to the depth profile is untested: no fit with a uniform or Beer–Lambert generation profile is shown to be worse, no pump-wavelength variation (which would change Q_abs, Fig. 2c) is used. Inputs that affect N(z, t) are assumed or untested: A (C-04), D (F-02), C_S (C-09), the fluence scale (D-01). The reproduction in the table above, from the Table II coefficients and the Fig. 2d profile alone, gives the Fig. 6c profiles to about 10–15%, so the profiles follow from the stated model and inputs; that does not test them against the data.

**Literature.** Ref. [30] (4D electron microscopy of hot carriers in a-Si:H) is cited as background; it was not used as a comparison.

**Alternatives.** A model with different D, A or C_S and similar fit quality would give different N(z, t).

**Standard practice.** Validate an inferred depth profile by a different probe, or by sensitivity tests (P-6, P-8, P-13).

**Strongest reading.** The model yields a self-consistent N(z, t) for the 233 nm film that reproduces its spectra to about 30%; its depth dependence is inferred and not independently tested.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4a, 6c, p.9; paper: SM II.C, III.A
- **Would settle it:** Fits with alternative generation profiles and pump wavelengths showing that the data favour the TMM profile.
- **Summary:** N(z, t) is a model output whose depth dependence and inputs are not independently tested.

## Group F summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-02 (F-06, F-07), F-01
- Registry changes made in this phase: none
