# Phase 3: Group D, Twinning geometry and the two bulk mechanisms

### D-01: Maximum rule

**Claim (verbatim).** "the experimentally measured upper critical field in the heterogeneous media is, approximately, equal to the largest Hc2 for the monocrystals aligned along x and y axes" (Sec. III.2, p. 5; Eq. (1))

**Internal evidence.** The argument is that with half the volume superconducting the resistance falls more than twofold. That meets 0.5ρn but does not by itself meet 0.1ρn. For current along c through domains that run along c, a shunt path would make the rule reasonable.

**Literature.** None cited.

**Alternatives.** Percolation and proximity coupling between domains.

**Standard practice.** An effective-medium estimate at the criterion used (P-6).

**Strongest reading.** The resistive onset follows the more robust orientation, approximately.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.2
- **Would settle it:** A two-component transport estimate at each criterion.
- **Summary:** Plausible for a shunting c-axis geometry; the stated argument does not cover the 0.1ρn criterion.

### D-02: Domain anisotropy axes and twin planes coincide

**Claim (verbatim).** "The nematic domains in FeSe are oriented not arbitrary but either along x or along y basal-plane axes, which results to tetragonal modulation. ... Moreover, the boundaries between nematic domains in FeSe are also oriented mostly along the main x or y axes." (Sec. V, p. 9)

**Headline.** Judged not headline: it is a geometric premise in Sec. V that the abstract does not state; the headline explanation (E-03) is judged separately.

**Internal evidence.** The ellipses of mechanisms (i) and (ii), whose principal axes are the orthorhombic axes of each domain (Sec. III: most conducting axis along a or b), and the slabs of mechanism (iii), which follow the twin planes, are all aligned with the same x, y.

**Literature.** Song et al. find twin boundaries at about 45° to the Fe–Fe (orthorhombic a, b) directions [C-003]. Tanatar et al. image domains bounded along tetragonal [100] and detwin along tetragonal [110], which becomes orthorhombic a or b [C-001]. The paper's a = 3.77 Å is the tetragonal cell.

**Alternatives.** Reading x, y as tetragonal axes makes the twin planes right and the dispersion and gap axes wrong by 45°; reading them as orthorhombic axes does the reverse.

**Standard practice.** State which cell the axes refer to and how the disk was oriented (P-9).

**Strongest reading.** Twin planes lie along two orthogonal in-plane directions. An orthorhombic anisotropy in each domain, combined by Eq. (1), would then peak at 45° to the twin planes. Lobes along the twin planes would thus argue against mechanisms (i) and (ii) more directly than the paper does.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-003; C-001
- **Would settle it:** Orient the measured crystal by X-ray and mark tetragonal and orthorhombic axes on Figs. 2 and 3.
- **Summary:** Orthorhombic axes are at 45° to the twin planes, while the paper's models put both along x and y.

### D-03: Axis and diagonal formulas

**Check.** From Eq. (3), Hc2(0) = Hx and Hc2(90°) = γHx, so the maximum is Hx·max(1, γ). The ratio axis/diagonal, √((1+γ²)/2), used for γ is nonetheless right for γ > 1.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Eqs. (1), (3), (4)
- **Would settle it:** Correct the expression.
- **Summary:** Taking the maximum of the two ellipses gives Hc2(0)·max(1, γ), not Hc2(0)/min(1, γ).

### D-04: Dispersion anisotropy too small

**Claim (verbatim).** "This anisotropy in electron dispersion is by far insufficient to explain the observed tetragonal anisotropy of Hc2 , which would correspond to β ≈ γ − 1 ≈ 0.6." (Sec. IV.2, p. 7)

**Internal evidence.** The algebra of Eqs. (9)–(12) recomputes. But β < 0.025 is taken from the dc resistivity, which sums all pockets and depends on anisotropic scattering, while the paper itself assumes Hc2 is set by one band. Equation (12) also gives β = (γ²−1)/(γ²+1) = 0.41 for γ = 1.54, not 0.6.

**Literature.** Tanatar et al. attribute the resistivity anisotropy mainly to anisotropic inelastic scattering, not to the Fermi surface [C-001]. Bristow et al. find that FeSe's Hc2 needs a two-band description [C-007].

**Alternatives.** Strong, oppositely oriented anisotropies on hole and electron pockets that largely cancel in the total conductivity.

**Standard practice.** Bound vF anisotropy from ARPES or quasiparticle interference for the band argued to set Hc2 (P-2).

**Strongest reading.** With its maxima at 45° to the twin planes (D-02) and no sharp cusp at them, the mechanism does not account for Fig. 3; its size is not bounded by the argument given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV; C-001; C-007
- **Would settle it:** Use band-resolved Fermi velocities.
- **Summary:** Resistivity anisotropy does not bound band anisotropy in a multiband metal; the shape and axis arguments still count against the mechanism.

### D-05: Gap anisotropy unlikely to be large enough

**Claim (verbatim).** "Such a strong d-wave modulation of SC order parameter is unlikely, because all unconventional SC order parameters are suppressed by crystal disorder." (Sec. IV.3, p. 7)

**Internal evidence.** No disorder estimate is given; the paper calls its crystals of very high quality.

**Literature.** Sprau et al., cited by the paper as [7], report extremely anisotropic, nodeless gaps in FeSe with maxima oriented orthogonally [C-008].

**Alternatives.** The relevant objection to mechanism (ii) is that near Tc the GL mass tensor is rank 2 per domain, and the axis argument of D-02; neither needs this premise.

**Standard practice.** Use the measured gap function (P-3).

**Strongest reading.** A single-band two-fold gap gives rounded maxima after combining by Eq. (1).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. IV.3; C-008
- **Would settle it:** Evaluate Eq. (8) with the measured gap functions.
- **Summary:** The gap of FeSe is reported to be extremely anisotropic, so disorder cannot be assumed to remove anisotropy.

### D-06: Both bulk mechanisms give rounded maxima

**Check.** Recomputed: for a max/min of 1.33 the combined ellipses have a half width of 26° and for 1.6 of 24°, against about 10° in Fig. 3.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The maximum of two ellipses is smooth at the axes.

### D-07: Bulk anisotropies do not explain the data

**Claim (verbatim).** "The anisotropy of electronic dispersion and of order parameter in nematic FeSe domains do not explain the observed Hc2 anisotropy, as they give its insufficient value and wrong shape" (Abstract; Sec. V)

**Internal evidence.** Shape: D-06 is supported and Fig. 3 lobes are sharp. Value: D-04 and D-05 rest on a bound and a premise that do not hold. The axis mismatch of D-02 is a further argument the paper does not use.

**Literature.** [C-003] for the 45° geometry.

**Alternatives.** Non-GL (nonlocal, multiband) effects are not treated.

**Standard practice.** Fit and residuals (P-12).

**Strongest reading.** In a one-band GL picture with a maximum rule, bulk orthorhombic anisotropy cannot give the sharp lobes.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3, 5, 6; C-003
- **Would settle it:** Drop the amplitude argument or make it with band-resolved data.
- **Summary:** The wrong-shape argument holds within the model; the insufficient-value argument does not.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-06
- Registry changes made in this phase: none
