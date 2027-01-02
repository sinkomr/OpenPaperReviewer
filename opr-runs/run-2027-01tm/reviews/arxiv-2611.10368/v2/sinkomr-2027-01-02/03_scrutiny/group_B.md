# Group B

### B-01: AHE follows M

**Check.** Fig. 3a has the shape of Fig. 2a. A fit of ρ_zx = R0B + S M to digitized curves at low T gives R0 ≈ 0.0085 µΩ cm/T and S ≈ 0.078 µΩ cm/µB, residuals of a few 0.001 µΩ cm (reviewer calculation).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Hall curves scale with magnetization plus a linear term.

### B-02: AHE vanishing above 10 K

**Claim (verbatim).** "Above 10 K (Supplementary Materials Fig. S5), the AHE contribution vanishes, resulting in ρzx linear in field." (II, p. 4)

**Internal evidence.** Fig. S5 at 15, 20 and 30 K is linear, but the slopes differ: about 0.0148, 0.0134 and 0.0122 µΩ cm/T (read at 9 T, ±0.0005), all above the ordinary slope of about 0.0085 found at low T.

**Literature.** Eq. (1) is the paper's own form [C-002].

**Alternatives.** In a paramagnet M ∝ H, so an anomalous term S·χ·B is linear in field and hides inside the slope. The temperature dependence of the slope is what such a term would give. A T-dependent carrier density is the other possibility.

**Standard practice.** Subtract S·M(T) using measured M (P-11).

**Strongest reading.** ρ_zx is linear in field above 10 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S5, Eq. (1)
- **Would settle it:** Fit slope against χ(T) from 10 to 300 K.
- **Summary:** Linearity does not show that the anomalous term is zero; the slopes suggest it is not.

### B-03: Hole mobility

**Claim (verbatim).** "the carrier concentration nh and mobility µh are found to be nh = 7.8 × 1022 cm−3 and µh = 714.4 cm2 V−1 s−1 at the lowest measured temperature." (II, p. 4)

**Internal evidence.** n_h = 7.8×10²² cm⁻³ matches the high-field slope. The mobility does not follow: µ = σ/(ne) = (1/25.6×10⁻⁶ Ω cm)/(7.8×10²² cm⁻³ × 1.602×10⁻¹⁹ C) = 3.9×10⁴ S/cm / 1.25×10⁴ C/cm³ ≈ 3.1 cm²/V s. The paper gives 714.4, about 230 times larger. The corresponding mean free path is about 3 nm (free-electron estimate).

**Literature.** No outside source needed.

**Alternatives.** A two-band model could give a different mobility for a minority pocket, but none is fitted or mentioned.

**Standard practice.** Quote with uncertainty and the model used (P-2, P-8).

**Strongest reading.** n_h ≈ 8×10²² cm⁻³ in a one-band reading and µ ≈ 3 cm²/V s.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4, Fig. 1f, Fig. 3a
- **Would settle it:** Correct the value or state the multiband fit.
- **Summary:** The stated mobility is inconsistent with the stated density and resistivity by a factor of about 230.

### B-04: AHC of 160 S/cm

**Claim (verbatim).** "At T = 0.4 K, σAzx is found to be 160 S/cm" (II, p. 4)

**Internal evidence.** Extrapolating in Fig. 3b gives about 160; 0.105 µΩ cm/(25.6 µΩ cm)² = 160 S/cm (reviewer check). Figures start at 0.5 K, not 0.4 K. No uncertainty or fit window. σ_zx = −ρ_zx/ρ_xx² assumes ρ_zz = ρ_xx, which the Methods state but do not test; in this tetragonal crystal the value scales with ρ_xx/ρ_zz.

**Literature.** —

**Alternatives.** Contact geometry and thickness errors scale the value; none quantified.

**Standard practice.** Measure ρ_zz; give an uncertainty (P-2, P-13).

**Strongest reading.** About 160 S/cm at the lowest T, if ρ_zz = ρ_xx.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4, p. 7, Fig. 3b
- **Would settle it:** ρ_zz on the same crystal batch.
- **Summary:** The value follows from the data under an untested isotropy assumption and has no uncertainty.

### B-05: Large AHE below T_K

**Claim (verbatim).** "CeAuAl3 shows large AHE not only below the magnetic ordering temperature TN but rather below the Kondo temperature." (abstract)

**Internal evidence.** Fig. 3c gives 143–160 S/cm between T_N and 3.5 K, so a large AHE above T_N is shown. The wording ties it to T_K. Applying Eq. (1) at 10 K (see B-12) shows the anomalous coefficient is still close to its low-T value there.

**Literature.** Adroja et al. give T_K ≈ 3.5 K [C-003].

**Alternatives.** The AHE grows as the field-polarized moment grows; this alone produces the apparent onset on cooling, with no reference to a Kondo scale.

**Standard practice.** Compare σ_A/M across temperature (P-11).

**Strongest reading.** A large AHE is present whenever the Ce moments are polarized, from below T_N to at least 10 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, 3a, 3c
- **Would settle it:** σ_AH/M against T from 0.5 to 30 K.
- **Summary:** The AHE exists above T_N, but it does not set in at T_K.

### B-06: Plateau below T_K

**Check.** Fig. 3c: the extrapolated value changes from about 143 at σ_xx = 3.735×10⁴ S/cm to 160 at 3.90×10⁴, about 10 %. No uncertainties are shown; scatter is a few S/cm.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The extrapolated AHC is nearly flat below 3.5 K.

### B-07: Skew scattering scaling

**Claim (verbatim).** "The extrinsic skew scattering contribution shows the quadratic relationship between AHC and σxx (σzxA ∼ σxx2 ) [55]" (III, p. 5)

**Internal evidence.** A statement taken from [55].

**Literature.** Tian et al. write σ_ah = −(a_sk/σ_xx0 + b_sj/σ_xx0²)σ_xx² + σ_int, with ρ_sk = a_sk ρ_xx0 linear in the residual resistivity [C-001]. The σ_xx² dependence holds when T is varied at fixed disorder and is shared with side jump. Nagaosa et al. give σ ∝ σ_xx as the skew signature [C-002]. The paper's own Fig. 3d labels the skew region σ ∝ σ_xx.

**Alternatives.** —

**Standard practice.** State which variable is tuned (P-12).

**Strongest reading.** At fixed disorder, skew and side-jump terms together enter through σ_xx².

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; C-002; paper: Fig. 3d
- **Would settle it:** Reword with the Tian decomposition.
- **Summary:** σ_xx² is not a distinct signature of skew scattering.

### B-08: Skew scattering from 3.5 to 10 K

**Claim (verbatim).** "σAzx varies with σxx , reflecting the dominant extrinsic skew scattering for T = 10 K to 3.5 K (Fig. 3c)." (III, p. 6)

**Internal evidence.** Between 10 and 3.5 K, Fig. 3c has σ_xx from 3.704 to 3.735×10⁴ S/cm (+0.8 %) while σ_A goes from about 32 to 143 (×4.5). A term ∝ σ_xx gives +0.8 % and one ∝ σ_xx² gives +1.7 %.

**Literature.** Neither scaling law [C-001, C-002] gives such a change.

**Alternatives.** The change follows the polarization of M (B-12).

**Standard practice.** A scaling test needs σ_xx to vary substantially (P-12).

**Strongest reading.** σ_A and σ_xx both change with T; no scaling relation is shown. Skew scattering from fluctuating moments, which need not scale with σ_xx, is not excluded, but the paper (pp. 5–6) argues only from the σ_xx dependence.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Would settle it:** Scaling across samples of different disorder.
- **Summary:** A factor 4.5 in σ_A at almost constant σ_xx shows no skew-scattering scaling; the attribution is not established.

### B-09: Intrinsic plateau

**Claim (verbatim).** "This temperature-independent plateau (Fig. 3c) signifies that intrinsic Berry curvature contributions dominate below TK , producing an intrinsic σzx ≈ 160 S/cm." (III, p. 6)

**Internal evidence.** Below 3.5 K σ_xx varies by only about 4 %. Skew scattering (∝σ_xx) would change σ_A by about 6 S/cm and σ_xx² terms by about 12, comparable to the 15 S/cm variation seen. A plateau therefore cannot separate intrinsic, side-jump and skew parts.

**Literature.** σ_xx ≈ 4×10⁴ S/cm lies in the range where Nagaosa et al. find the intrinsic or side-jump terms usually dominate (10⁴–10⁶) [C-002]; Kotegawa et al. find mixed mechanisms in a related Ce compound [C-006].

**Alternatives.** Side jump is indistinguishable from intrinsic by scaling; skew is not excluded by this range.

**Standard practice.** Vary disorder (several crystals, RRR) and fit the Tian form (P-4, P-12). The crystals here have ρ(300 K)/ρ(low T) ≈ 2, so disorder is large.

**Strongest reading.** A nearly constant AHC of about 160 S/cm in the conductivity range where scattering-independent terms often dominate; consistent with intrinsic, not shown to be.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3c; C-002
- **Would settle it:** σ_A against σ_xx0 over crystals spanning at least a factor of three.
- **Summary:** The plateau does not discriminate between mechanisms.

### B-10: Hall angle

**Check.** atan(160/3.9×10⁴) = 0.24°, as stated. The comparison to [52] was not checked.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputes.

### B-11: Comparison with other Ce compounds

**Check.** Kotegawa et al. report about 550 S/cm for Ce2CuGe6 and about 100 for Ce2PdGe6 [C-006], so CeAuAl3 is within a factor of about 3.5 of both. Alam et al. report about 550 S/cm for σ_xy of CeAlSi [C-009], also within a factor of 3.5. The CePd2P2 value was not checked.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Comparable in order of magnitude; Ce2CuGe6 is 3.4 times larger.

### B-12: Fall of the AHC above T_K

**Claim (verbatim).** "At higher temperatures, σAzx shows strong temperature dependence and reaches ∼ 20 S/cm around 10 K." (II, p. 4, Fig. 3c)

**Internal evidence.** The plotted quantity is the zero-field intercept of a straight line through the high-field data. That is an anomalous term only if M is saturated in the window. At 10 K M is still rising (about 0.7 µB at 4 T, 1.0 at 7 T, Fig. 2a). Reviewer calculation from digitized Fig. 2a and 3a (1–6.5 T): the same kind of extrapolation at 10 K gives ρ ≈ 0.013–0.020 µΩ cm (about 20–30 S/cm, reproducing Fig. 3c). Fits of Eq. (1), ρ = R0B + S M, to the curves as drawn (vector coordinates) give S = 0.081–0.085 µΩ cm/µB at 10 K and 0.072–0.078 at low T with R0 free; with R0 fixed at 0.0085 they give 0.071–0.073 and 0.074–0.076. With R0 fixed at 0.0075–0.0095, S(10 K) = 0.066–0.079. A noise test on hand-read points gave a wide 68 % range (0.043–0.085) with R0 free. Unless R0 changes with T, the coefficient changes by no more than about 15 %, not by a factor of five. Fig. 3c's 10 K point is about 32 S/cm, although the text says about 20.

**Literature.** The paper cites Eq. (1) to [51]; Tian et al. use the same zero-field extrapolation for Fe films, whose magnetization is saturated [C-001].

**Alternatives.** A T-dependent R0 that exactly mimics the fit is possible but would need to be shown. Field-direction mismatch (M for H ∥ ab, Hall for H ∥ b) and digitizing error limit the precision.

**Standard practice.** AHE in a paramagnet is analysed against measured M (P-5, P-11).

**Strongest reading.** The linear-extrapolation intercept, which is how p. 4 defines σ_A, falls to about 20–40 S/cm at 10 K depending on the window; it is not shown to measure the anomalous Hall response there.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, Fig. 3a, Eq. (1)
- **Would settle it:** Fit R0 and R_S at every T with M(H) measured on the Hall crystal, H ∥ b.
- **Summary:** The drop comes from extrapolating an unsaturated magnetization; Eq. (1) with measured M leaves the coefficient nearly unchanged.

## Group B summary

- Verdicts: 4 Supported, 4 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-06, B-12
- Registry changes made in this phase: B-12 split from B-06; B-04 and B-12 marked not headline (the abstract states neither; B-05 is the headline form)
