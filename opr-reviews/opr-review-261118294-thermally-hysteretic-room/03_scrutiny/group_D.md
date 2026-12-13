# Group D: Scaling analysis and mechanism

Passages re-read: p. 4; Fig. 4(a,b) (250 dpi); Fig. S6; Table S1 (EuTe4 rows); Fig. 1(d) for σ_bb.

Conversions used: 1 µm V^-1 = 10^-4 V^-1 cm. With ρ_bb ≈ 31-34 mΩ cm on warming at 280-360 K (Fig. 1(d)), σ_bb^2 ≈ 0.9-1.0 × 10^3 Ω^-2 cm^-2, matching the cluster of warming points in Fig. S6; the two other warming points lie at σ_bb^2 ≈ 3.2 × 10^3 (380 K) and ≈ 14.7 × 10^3 (400 K).

### D-01: Linear scaling at high temperature validates the scaling law

**Claim (verbatim).** "As shown in Fig. 4(b), in the high-temperature regime (280 K–400 K for the warming process and 240 K–380 K for the cooling process), the E_abb^2ω/E_b^2 and σ_bb^2 exhibits a clear linear relationship, validating the scaling law." (p. 4); summary: "While the high-temperature transport conforms to standard scaling law"

**Internal evidence.** Fig. S6: the cooling branch has about eight points spread from σ_bb^2 ≈ 1 to 15.5 × 10^3 lying close to a line, a reasonable linear relationship. The warming branch has five points clustered at σ_bb^2 ≈ 1 × 10^3, one at ≈ 3.2 × 10^3 and one at ≈ 14.7 × 10^3; its slope is set almost entirely by the 400 K point, so linearity is not tested on that branch (P-11, P-24). No residuals and no method for the quoted uncertainties are given (P-25). The fit windows (280-400 K and 240-380 K) differ between branches and are not justified. Over the warming window ρ_bb is almost constant except at 380-400 K, so σ is varied by just two points of the CDW switching, not by disorder at fixed band structure.

**Literature.** [C-002] derives the scaling with σ varied by static disorder; when σ is varied by temperature (phonons), its Eq. 10 adds a term linear in σ and mixes skew-scattering into the constant term. The two-parameter fit is therefore outside that work's assumptions here, where temperature changes the carrier population and the CDW domain state (p. 2) as well as scattering.

**Alternatives.** Any two-parameter line through two clusters looks linear. A different functional form (with a σ-linear term, [C-002]) is not tested.

**Standard practice.** Varying σ at fixed temperature (samples of different disorder), residuals, sensitivity to the window (P-11, P-24, P-27).

**Strongest reading.** On cooling, E_abb/E_b^2 is approximately linear in σ_bb^2 over 240-380 K; on warming the data are two clusters plus one point. A linear empirical relation holds; that it "validates the scaling law" in the sense of [C-002] is not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b), Fig. S6, Fig. 1(d); C-002
- **Would settle it:** the scaling measured on several crystals of different residual resistivity at fixed temperature, or the full form of [C-002] Eq. 10 fitted with residuals and window tests.

### D-02: Fitted η and ξ

**Check.** Reading Fig. S6: warming line from ≈ -2.7 µm V^-1 at σ^2 = 0 to ≈ -15.8 at 16 × 10^3, slope ≈ -0.82 µm V^-1 per 10^3 Ω^-2 cm^-2 = -8.2 × 10^-8 V^-1 cm^3 Ω^2; cooling from ≈ -3.2 to ≈ -11.8 at 17 × 10^3, slope ≈ -5.1 × 10^-8. Both η and ξ agree with the text (the rendered PDF prints "-3.2(3)"; the text layer drops the minus sign). How the uncertainties were obtained is not stated (P-25); for the warming branch, with one high-leverage point, they are likely understated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-03: Skew scattering dominates at high temperature

**Claim (verbatim).** "It indicates that the extrinsic mechanism (skew scattering) should dominate the nonlinear transport behaviors at high-temperature region." (p. 4)

**Internal evidence.** With the paper's own fit (D-02), the skew term ξσ^2 and the constant η can be compared directly. Warming, 280-360 K (σ^2 ≈ 1 × 10^3): ξσ^2 ≈ -0.82 µm V^-1 against η = -2.7 µm V^-1, so the skew term is about 23% of the total (-3.5 µm V^-1, matching Table S1's 3.581 at 300 K). It exceeds η only at 380 K (≈ -2.6 vs -2.7, about equal) and 400 K (≈ -12 vs -2.7). Cooling at 300 K (σ^2 ≈ 4.2 × 10^3): ξσ^2 ≈ -2.1 against η = -3.2 µm V^-1, about 40% (total ≈ -5.3, close to Table S1's 6.108). Skew scattering therefore dominates only above about 380 K on warming and above about 330 K on cooling (where σ^2 > 6 × 10^3); over most of the stated "high-temperature region", including room temperature, the η term is the larger one.

**Literature.** In a temperature scan the constant term of [C-002] Eq. 10 also contains a skew-scattering piece, so attributing all of η to intrinsic and side-jump terms is itself not supported; but this does not rescue the claim as written, which rests on η being small.

**Alternatives.** Not needed: the claim fails on the paper's numbers.

**Standard practice.** Report the fractional contribution of each term at each temperature.

**Strongest reading.** At 380-400 K on warming and above about 330 K on cooling, the σ^2-proportional term is the larger one in the fit.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4 fit values, Fig. S6, Fig. 1(d), Table S1; C-002
- **Would settle it:** the fraction ξσ^2/(ξσ^2 + η) at each temperature, with uncertainties; on the present numbers it is below 0.5 at 280-360 K (warming).

### D-04: Fully gapped semiconductor with Eg ≈ 196 meV at 55 K

**Check.** [C-003] reports "a spectral gap of the entire Fermi surface" by ARPES and "At 55 K, the maximum gap value is Eg = 196(7) meV". The citation is accurate for 55 K.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-05: Negligibly small intrinsic contribution is reasonable because there is no Fermi surface

**Claim (verbatim).** "Such a negligibly small intrinsic contribution is physically reasonable. ... the absence of a Fermi surface in this CDW-gapped state naturally dictates that the Berry curvature dipole should be vanishingly small." (p. 4)

**Internal evidence.** The premise is not met: η is not negligibly small, but the larger term at 280-360 K on warming (D-03). The argument applies a 55 K gap to 280-400 K, where ρ_bb ≈ 10-34 mΩ cm and where the paper itself describes metallic domain boundaries and thermally excited carriers (pp. 2, 4). A "vanishingly small" Fermi-surface property would also suppress the skew-scattering term the paper relies on, since both come from carriers at the Fermi level. η also contains side-jump terms (stated on p. 4) and, in a temperature scan, a skew contribution [C-002]; it cannot be used to bound the Berry curvature dipole alone.

**Literature.** [C-003] supports the gap at 55 K; it does not show the state at 280-400 K to be free of carriers, and it reports that the gap is hysteretic with temperature.

**Alternatives.** A finite BCD from thermally excited or in-gap carriers, which the paper mentions in the next sentence, would make η finite.

**Standard practice.** A calculation of the BCD for the CDW band structure, or a gate- or doping-dependence, would test the claim.

**Strongest reading.** The BCD of an ideally gapped CDW state would be small; whether it is small in these samples at 280-400 K is not shown, and the fitted η is not small.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-03
- **Basis:** paper: p. 4; Fig. S6; C-003; C-002
- **Would settle it:** a first-principles BCD for the polar CDW at the measured carrier density, compared with η.

### D-06: Different ξ on the two branches means different scattering

**Claim (verbatim).** "Furthermore, the linear fits reveal a noticeable difference in the slope ξ between warming and cooling processes. Since ξ represents the skew scattering coefficient, it indicates that scattering process may change due to the different configurations of CDW domains between warming and cooling processes." (p. 4)

**Internal evidence.** ξ = -8.2(2) and -5.1(3) × 10^-8 differ by much more than the quoted uncertainties, but the warming slope rests on one point (D-01), so the uncertainty is understated. Identification of ξ with skew scattering alone holds only under [C-002]'s fixed-band, static-disorder assumptions (D-01). The domain-configuration cause is not tested.

**Alternatives.** Different carrier densities on the two branches (the ρ difference is a factor of 3 at 340 K) change the coefficient without any change in scattering mechanism.

**Strongest reading.** The fitted slopes differ between branches; the cause is open.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: p. 4; Fig. S6; C-002
- **Would settle it:** a warming-branch fit with more points between 360 and 400 K, and an independent carrier-density measurement (Hall effect) on both branches.

### D-07: Low-temperature deviation and sign change

**Claim (verbatim).** "In contrast to the high-temperature regime, the low-temperature data deviate from the scaling law, particularly during the cooling process between 120 K and 220 K and the warming process between 180 K and 260 K [inset of Fig. 4(b)]. Furthermore, this deviation is accompanied by a sign change of E_abb^2ω/E_b^2." (p. 4)

**Internal evidence.** The inset of Fig. 4(b) shows points at σ_bb^2 ≈ 0.9-1.5 × 10^3 departing from the extrapolated lines and E_abb/E_b^2 rising through zero to positive values; the main panel shows warming values up to ≈ 54 µm V^-1 near σ^2 ≈ 1.8 × 10^3 (100 K, Table S1). This matches the V_abb sign change of Fig. 2(c). Since the "law" is only established as an empirical line over the high-temperature window (D-01), the statement amounts to: the low-temperature points do not lie on the extrapolated high-temperature line. That is shown.

**Literature.** [C-002] notes that competing terms can cause sign changes, so a sign change by itself is not a breakdown of scaling.

**Alternatives.** Not needed for the observation.

**Strongest reading.** Below about 220-260 K the data leave the high-temperature line and E_abb/E_b^2 changes sign.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b) and inset; Fig. 2(c); Table S1

### D-08: 180-degree polarisation flips explain the breakdown

**Claim (verbatim).** "However, at low temperatures, the domain evolution mainly involves the realignment of polarization directions across different layers. While such 180◦ polarization flips leave the in-plane mobility largely unaffected, they profoundly alter the symmetry-dependent nonlinear Hall signal, naturally leading to a breakdown of the scaling behavior and the corresponding sign reversal." (p. 4)

**Internal evidence.** The paper introduces this as "one possible explanation". No measurement of domain configuration, polarisation or mobility (no Hall data) is given. ρ_bb over 100-220 K is nearly identical on the two branches (Fig. 1(d)), while χabb at 100 K differs by a factor of about 4.6 (Fig. 4(a)); that difference is consistent with a change in polar configuration without change in ρ, which is the one observation pointing this way.

**Literature.** [39], [40], [42] (C-006, C-007, C-008) were not read beyond their records.

**Alternatives.** Non-ohmic contacts or higher-order terms below 100 K (B-08); changes in carrier density in a semiconductor (which alter ρ and the scaling coefficients together); inapplicability of a fixed-band scaling law (D-01).

**Standard practice.** SHG polarimetry or diffraction on the same crystal across 100-260 K.

**Strongest reading.** A hypothesis consistent with the branch dependence of χabb at fixed ρ; not tested.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4; Fig. 1(d); Fig. 4(a)
- **Would settle it:** temperature-dependent SHG anisotropy on the measured crystal on both branches between 100 and 260 K.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01 (summary statement), D-07
- Registry changes made in this phase: none
