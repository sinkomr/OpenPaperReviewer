# Group B: Electrical transport and Hall effect

Passages re-read: II.A (p. 2), III.B (pp. 3-5), III.D (pp. 7-8), V (p. 10), Fig. 2 (zoomed), Fig. 5, S2, S3, Figs. S2-S3.

### B-01: Semiconductor-like resistivity

**Check.** Fig. 2(a): in zero field ρ rises from about 4.5 mΩ cm at 300 K to about 8.3 mΩ cm at 30-40 K, then falls to about 4.3 mΩ cm at 2 K. The rise on cooling over 300-35 K is what "semiconductor-like" describes; the rise is weak (factor below 2, not activated) and the low-temperature behaviour is metallic, which the text says. As a description of the data it holds.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: Origin of ρ(T): thermally activated carriers at high T

**Claim (verbatim).** "Such behavior is commonly observed in low-carrier HH compounds and reflects a crossover between thermally activated carriers at high temperatures and metallic transport associated with small Fermi pockets at low temperatures." (III.B, p. 4)

**Internal evidence.** No analysis of ρ(T) is given (no activation fit, no two-channel fit). The paper's own optics point the other way: Fig. 5(b) shows ω_p rising from about 150 meV (295 K) to 180 meV (5 K), so n/m* is about 44 % larger at 5 K than at 295 K, while the scattering rate γ rises on cooling (Fig. 5(b) inset). The text itself says the ω_p and γ evolution "accounts for" σ_dc (D-06). Thermally activated carriers would make ω_p grow with temperature. Against this, the two-band Hall fits (Fig. S3(f)) give n_h rising from about 1×10¹⁸ (4 K) to 4-8×10¹⁸ cm⁻³ (30-50 K), which would fit activation; the two probes disagree, and the paper does not discuss it.

**Literature.** For HoPdBi, [6] (C-009, full text) models a similar ρ(T) explicitly as "two parallel conducting channels of semiconducting and metallic character" with a fit. This paper asserts the mechanism by analogy without such a fit.

**Alternatives.** A rise of ρ on cooling driven by increasing scattering (spin-disorder or CEF scattering, which the paper itself suggests in the next sentence) with roughly constant carrier density; nothing in the paper separates the two.

**Standard practice.** A two-channel or activated fit of ρ(T), compared with the Hall and optical carrier densities (P-4, P-8).

**Strongest reading.** ρ(T) has the shape seen in other low-carrier half-Heuslers; its mechanism is not established, and the optical data suggest the high-temperature rise is driven by scattering rather than by activated carriers.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b) and inset; Fig. S3(f); C-009
- **Would settle it:** A quantitative two-channel fit of ρ(T) together with n(T) from Hall and ω_p(T) from optics on the same crystal.

### B-03: MR maximum near 1 T and upturn above about 4 T near T_N

**Check.** Fig. 2(b): TMR at 2 and 4 K peaks at about +14 % near 0.7-1 T, has a minimum of about −10 % near 4 T, and rises to about −3 % at 9 T. Fig. 2(c): LMR at 2 K peaks at about +9 % near 1 T and has its minimum (about +1.5 %) near 3 T; at 2.5 K the minimum is near 3.5 T. The described trend is visible; the turning field is "approximately 4 T" for TMR and closer to 3-3.5 T for LMR. Notably, the 4 K TMR curve, above T_N, is nearly identical to the 2 K curve, including the minimum near 4 T (relevant to C-07).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-04: TMR negative to 9 T, LMR positive with about 30 % at 9 T (2 K)

**Check.** At 2 K, TMR is negative from about 2.5 T to 9 T and LMR stays positive with about +27 % at 9 T (Fig. 2(b),(c)), as stated. The LMR at 2.5 K (about −16 % minimum, −7 % at 9 T) differs sharply from the 2 K curve over 0.5 K; temperature stability and reproducibility at 2 K are not discussed (P-33, Q-6). This is a note on the data, not on the stated observation.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-05: Low-field cusp attributed to weak antilocalization

**Claim (verbatim).** "The low-field magnetoconductivity exhibits a cusp-like behavior similar to that reported in several rare-earth HHs and can be attributed to the weak antilocalization effect (WAL)." (III.B, p. 4)

**Internal evidence.** Fig. S2 fits Δσ_xx with the HLN formula below 0.4 T using five field points per curve; the text says the prefactor α is "of the order of 10⁶" and L_φ falls from about 100 to 45 nm between 2 and 15 K. The HLN formula describes the sheet conductance of a two-dimensional diffusive system, where α is of order 0.5 per channel; α ≈ 10⁶ shows the formula is being used as a fitting function for a three-dimensional conductivity (P-10, P-28). Units in Fig. S2 are Ω⁻¹ m⁻¹ (3D), not sheet conductance.

**Literature.** [6] (C-009) applied HLN to HoPdBi by "fitting the sheet conductivity" and notes HLN is suited to "systems in which 2D WAL appears"; this paper does not convert to a sheet quantity.

**Alternatives.** (1) Classical multiband orbital MR: with the paper's own mobilities (μ_e ≈ 4571 cm² V⁻¹ s⁻¹, B-11), μB ≈ 0.23 at 0.5 T, so positive MR of several per cent at low field is expected classically. (2) Field-dependent magnetic scattering near the metamagnetic field (0.8 T at 2 K). Neither is excluded.

**Standard practice.** A WAL claim needs the regime (2D or 3D formula), a prefactor with physical meaning, and exclusion of classical MR (T-QUANTUM-TRANSPORT 4).

**Strongest reading.** There is a sharp positive low-field MR whose field dependence can be fitted by the HLN function; its origin is not shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: S2, Fig. S2 (α ~ 10⁶); C-009
- **Would settle it:** Fitting with a 3D weak-antilocalization formula alongside a classical multiband MR term constrained by the Hall fits, and checking the angle dependence of the cusp.

### B-06: Chiral anomaly unlikely

**Check.** Negative MR of comparable size appears in both geometries above 2 K (e.g. 4 K: TMR about −10 %, LMR about −15 %; 8 K: TMR about −26 %, LMR about −11 %; Fig. 2(b),(c)). Negative TMR cannot come from the chiral anomaly, so isotropic negative MR points to spin-disorder scattering (CL-TOPOLOGICAL-SEMIMETALS 3; P-34). The argument is standard and adequate for "unlikely".

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-07: High-field upturn implies Fermi-surface modification in the AFM state

**Claim (verbatim).** "This behavior suggests a modification of Fermi surface in the AFM state under an applied magnetic field, as previously discussed for other rare-earth-based intermetallics [43, 44]." (III.B, p. 5)

**Internal evidence.** The upturn above about 4 T is seen at 2 K and equally at 4 K (Fig. 2(b)), and the 8 K TMR also has a shallow minimum near 5-6 T. 4 K is above T_N = 2.2 K, and at 2 K the heat capacity puts the suppression of AFM order near 3 T (A-09). So at the fields where the upturn occurs the sample is not in the AFM state at either temperature.

**Literature.** [43], [44] (not opened in this run) are cited for Fermi-surface modification in other antiferromagnets; their applicability is not needed to judge this point, since the paper's own data place the feature outside the AFM state.

**Alternatives.** The ordinary picture: negative MR from suppressing spin-disorder scattering saturates once the Dy moments are polarized, and the positive orbital (multiband) MR, growing as (μB)², then dominates, giving a minimum and an upturn. The paper calls the upturn "somewhat unexpected because spin-disorder scattering should be substantially reduced once the moments become polarized", but that saturation is exactly the condition under which a positive orbital term becomes visible. The shift of the minimum to higher field with temperature (about 4 T at 2-4 K, 5-6 T at 8 K, beyond 9 T at 20 K) is what paramagnetic polarization (scaling roughly with B/T) would give. Nothing in the paper excludes this.

**Standard practice.** Separating the negative magnetic term (e.g. scaling with M(B)²) from a positive orbital term constrained by the Hall mobilities (P-7, P-8).

**Strongest reading.** The MR has a minimum near 4 T at 2-4 K followed by an upturn; a Fermi-surface change is one possible reading, not shown, and "in the AFM state" does not match the paper's own phase boundary.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b) (2 K, 4 K, 8 K curves); Fig. 1(d) inset
- **Would settle it:** Fitting MR(B,T) as a magnetization-driven negative term plus an orbital term fixed by the Hall fits; if the minimum and upturn are reproduced without a band change, the claim fails.

### B-08: Nonlinear Hall resistivity

**Check.** Fig. 2(d) and its inset show ρ_xy negative at low field (minimum about −0.4 mΩ cm near 0.7 T at 2-8 K), turning to a positive slope above about 1-2 T, with the curvature fading with temperature and the 120 K curve nearly linear. The data were antisymmetrized (II.A). Supported as an observation. The Sec. V wording "below about 100 K" and the III.D wording "hole-dominated transport above 50 K" are loose paraphrases of the same data, not contradictions.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-09: Nonlinear Hall indicates multiple carrier types (electron and hole pockets)

**Claim (verbatim).** "The pronounced nonlinearity of ρxy (B) at low temperatures points to the presence of multiple carrier types with different mobilities." (III.B, p. 5; abstract: "indicating multiband transport with hole and electron type pockets")

**Internal evidence.** The evidence is the shape of ρ_xy (Fig. 2(d)) and multiband fits of σ_xy (Fig. S3). The fits use only σ_xy and contain no anomalous term. Their parameters at 2 K imply a zero-field conductivity far above the measured one (B-11), so the fits do not describe ρ_xx and ρ_xy together.

**Literature.** The paper itself cites large anomalous Hall effects in the closely related Dy compounds DyPtBi and DyPdBi ([21], [25], [27]), and in GdPtBi, TbPtBi, HoPtBi ([18], [19], [23]); none was opened in this run, and the point does not depend on them.

**Alternatives.** An anomalous Hall contribution from the field-induced Dy magnetization. M(B) is strongly nonlinear in the same field range (Fig. 1(c): about 4 μB/f.u. at 3 T and 2 K, bending over), and even at 30 K the Brillouin argument g_JJμ_BB/k_BT ≈ 2 at 9 T makes M nonlinear. An anomalous term R_s M with sign opposite to a positive ordinary term gives exactly a negative low-field ρ_xy followed by a positive high-field slope as M saturates. The paper has M(B) at 2-8 K but does not test whether ρ_xy − R_0B scales with M. Electron and hole pockets remain a possible explanation; the data shown do not separate the two.

**Standard practice.** In a rare-earth magnet, separating ordinary and anomalous Hall terms (e.g. fitting ρ_xy = R_0B + R_s M(B) using measured M) and fitting σ_xx and σ_xy simultaneously before assigning carrier pockets (T-TRANSPORT 4; T-MODEL-FITTING 1, 5; P-7, P-16).

**Strongest reading.** The low-temperature Hall response is strongly nonlinear, and the high-field slope gives an apparent hole-like carrier density of order 10¹⁸ cm⁻³ (recomputed: ρ_xy ≈ 4 mΩ cm at 9 T gives R_H ≈ 4.4×10⁻⁶ m³ C⁻¹, n ≈ 1.4×10¹⁸ cm⁻³). Whether the nonlinearity comes from several carrier types or from an anomalous Hall term is not established.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d); Fig. 1(c); S3, Eq. S2 (no anomalous term)
- **Would settle it:** A fit of ρ_xy(B) at 2-30 K to R_0B + R_sM(B) with the measured M(B), compared with a simultaneous two-band fit of σ_xx and σ_xy.

### B-10: Three bands at 2 K, two bands at 4-50 K

**Claim (verbatim).** "at 2 K, σxy is best described by a three band model consisting of two-hole type pockets and one-electron type pocket. In contrast, for temperatures ranging from 4-50 K, σxy can be adequately fitted using a two-band model" (III.B, p. 5)

**Internal evidence.** Fig. S3(a)-(e) shows good visual fits: three-band (six parameters) at 2 K, two-band (four parameters) at 4-50 K. S3 states the two-band model "could not" fit 2 K but shows neither that failed fit nor residuals or a comparison criterion. The σ_xy curves at 2, 4 and 8 K have very similar shapes. No parameter uncertainties are given, and the 4-50 K parameters (Fig. S3(f)) jump non-monotonically (n_h about 1→8→4×10¹⁸ cm⁻³; n_e varies by an order of magnitude), which is typical of poorly determined, correlated parameters.

**Literature.** None cited.

**Alternatives.** Adding two parameters will always improve a fit; the need for a third band at 2 K may reflect the missing anomalous term (B-09) or the field-induced magnetic transition at 0.8 T within the fitted range, not an extra pocket.

**Standard practice.** Residuals, a model-comparison criterion and parameter uncertainties and correlations (T-MODEL-FITTING 2, 4, 5, 7; P-16).

**Strongest reading.** σ_xy at 2 K can be reproduced by a three-band model and at 4-50 K by a two-band model; that three bands are needed at 2 K is not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: S3, Fig. S3(a)-(f)
- **Would settle it:** Showing the best two-band fit at 2 K with residuals, and a model-comparison statistic, for fits that include σ_xx.

### B-11: Carrier densities and mobilities at 2 K

**Claim (verbatim).** "carrier concentration nh1 = 1.3×10¹⁸ cm−3 , nh2 = 1.16×10¹⁸ cm−3 , ne = 9.18×10¹⁷ cm−3 and mobilities µh1 = 691 ... µh2 = 3873 ... µe = 4571 cm2 V−1 s−1" (S3, SI p. 4)

**Internal evidence.** Recomputed from the quoted values, the zero-field conductivity of this three-band model is σ = eΣn_iμ_i = 1.6×10⁻¹⁹ × (8.98×10²⁰ + 4.49×10²¹ + 4.20×10²¹) ≈ 1530 Ω⁻¹ cm⁻¹, i.e. ρ ≈ 0.65 mΩ cm. The measured zero-field resistivity at 2 K is about 4.3 mΩ cm (Fig. 2(a)), and ρ at 2 K in field is 3.7-4.7 mΩ cm (Fig. S4(a)). The fitted parameters thus overstate the conductivity about 6-7 times. No uncertainties are given. (For comparison, the main-text order-of-magnitude statement, n ~ 10¹⁸ cm⁻³ and μ ~ 10³ cm² V⁻¹ s⁻¹, gives ρ ~ 6 mΩ cm and is consistent with ρ_xx.)

**Literature.** None cited.

**Alternatives.** A geometric-factor error in ρ_xx of a factor 6-7 is implausible for a four-probe measurement on mm-size crystals. The likelier cause is that σ_xy alone does not constrain the parameters (B-10) or that an anomalous Hall term is absorbed into them (B-09).

**Standard practice.** Fitting σ_xx and σ_xy together, so that the parameters reproduce the measured resistivity (T-TRANSPORT 4; P-4, P-16).

**Strongest reading.** The apparent carrier density is of order 10¹⁸ cm⁻³ and mobilities of order 10³ cm² V⁻¹ s⁻¹ (main-text statement); the specific 2 K three-band values are inconsistent with the measured ρ_xx.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** B-10
- **Basis:** paper: S3 (SI p. 4) values; Fig. 2(a) (ρ ≈ 4.3 mΩ cm at 2 K); Fig. S4(a)
- **Would settle it:** Refitting σ_xx(B) and σ_xy(B) simultaneously at 2 K and reporting parameters with uncertainties.

### B-12: Hall evolution corroborates Fermi-surface reconstruction

**Claim (verbatim).** "This temperature dependent evolution of the Hall conductivity further corroborates the possible Fermi surface reconstruction in DyPtSb." (III.B, p. 5)

**Internal evidence.** The only evidence is the switch from a three-band to a two-band fit between 2 and 4 K (B-10). The σ_xy curves at 2, 4 and 8 K look alike (Fig. S3(a)-(c)); the three-band parameters at 2 K are inconsistent with ρ_xx (B-11); and at 2 K the fit spans 0-9 T while the AFM state is suppressed above about 3 T (A-09), so most of the fitted range is not "in the AFM state" (S3 wording).

**Literature.** None cited.

**Alternatives.** Over-parameterization of a σ_xy-only fit; an unmodelled anomalous Hall term (B-09); the metamagnetic transition at 0.8 T changing scattering rather than the Fermi surface.

**Standard practice.** A Fermi-surface reconstruction is normally shown by quantum oscillations, ARPES, or a robust change in carrier density from fits constrained by σ_xx and σ_xy (P-7, P-16).

**Strongest reading.** The fitted models differ between 2 K and 4 K; this does not by itself indicate a change of the Fermi surface.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-10, B-11
- **Basis:** paper: Fig. S3(a)-(c); S3; Fig. 1(d) inset
- **Would settle it:** Quantum-oscillation or constrained two-carrier analysis above and below T_N at the same fields, showing a change in pocket sizes.

## Group B summary

- Verdicts: 5 Supported, 1 Partially Supported, 5 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03 (C-06), B-07 (C-06, C-08), B-09 (D-10, F-01, F-02), B-11 (D-12), B-12 (C-08)
- Registry changes made in this phase: none. In Phase 7 the severity of the headline claim judged Unsupported here was set to Critical (see 07_verification.md).
