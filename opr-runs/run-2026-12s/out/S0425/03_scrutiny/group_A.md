# Group A: Framework and theory

### A-01: one spin per cell gives trivial geometry

**Check.** For a single-component Bloch state the projector 1−|u⟩⟨u| annihilates any pure phase change, so Eq. (1) vanishes (P-18). Supplementary S1 is missing but is not needed for this textbook result.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A one-component Bloch state has no quantum geometry.

### A-02: definition of the periodic part

**Check.** Bloch's theorem writes ψ_nk = e^{ik·r} u_nk, so the periodic part is u_nk = e^{−ik·r} ψ_nk; the text after Eq. (1) has the opposite sign (P-10). Nothing later uses the expression numerically.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: text after Eq. (1), p. 2
- **Would settle it:** Change the exponent's sign.
- **Summary:** The periodic part is e^{-ik·r}ψ, not e^{ik·r}ψ.

### A-03: two-band metric and Berry curvature

**Check.** With u+ = (cos θ/2, e^{iφ} sin θ/2) the standard results are g = ¼ ∂d̂·∂d̂ and Ω± = ∓½ d̂·(∂d̂×∂d̂) in the convention Ω = −2 Im Q. Eqs. (3) and (4) agree.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Eqs. (3)-(4) are the correct two-band expressions.

### A-04: intensity formula for a two-band ferromagnet

**Claim (verbatim).** "for a two-band FM magnon system, the INS intensity can be written as … I(Q,ω) = C(Q) ∑_{n=±}[1 + n sin(θ_k) cos(φ_k + φ_G)] δ(ω − ω_{n,k})" (p. 3)

**Internal evidence.** S3, where it is derived, was not supplied. It can be checked directly: projecting the spinors of p. 3 on (1, e^{−iG·r_AB})/√2 gives |amplitude|² = ½[1 ± sin θ cos(φ+φ_G)], as Eq. (5) has.

**Literature.** The two-band pseudospin form of the cross-section near magnon touchings is given by Shivam et al. [C-004]. Scheie et al. report intensity proportional to 1 ± cos φ_k around K in Gd [C-002].

**Alternatives.** Not applicable to a derivation.

**Standard practice.** The result assumes linear spin-wave theory, two equivalent sublattices, no exchange that mixes magnon creation and annihilation, and thermal and Debye-Waller factors absorbed in C(Q) (P-18). The Methods say unequal spins can be handled but do not show how.

**Strongest reading.** Holds under those conditions, which Gd meets to good accuracy [C-002].

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. (5); C-002; C-004
- **Summary:** Eq. (5) follows from the stated spinors for an equivalent-sublattice two-band ferromagnet.

### A-05: J depends only on the wavefunction

**Check.** Given Eq. (5), C(Q) cancels in J, leaving sin θ cos(φ+φ_G). "Independent on material properties" means no explicit coupling constants appear; θ and φ still depend on them. The premises are those of A-04, and the two intensities must be taken at the same Q (B-02).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Given Eq. (5), the normalised difference depends only on the spinor angles.

### A-06: two reciprocal-lattice vectors fix d̂x and d̂y

**Check.** The determinant of the 2×2 system is sin(φ_G1 − φ_G2), and Eq. (M.1) is its correct inverse (P-11).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Eq. (M.1) is the correct inversion.

### A-07: sign of the Berry curvature from symmetry

**Claim (verbatim).** "The sign of Ω^{ij}_±(k) can be determined at high-symmetry points based on symmetries (see Method)." (p. 4)

**Internal evidence.** The Method section says that only the sign of d̂z at one high-symmetry point is needed; it gives no procedure or symmetry rule for finding it. Eq. (5) contains sin θ, which is unchanged by θ → π−θ, so these intensities carry no information on the sign of d̂z.

**Literature.** None cited.

**Alternatives.** The sign is set by time-reversal-odd quantities, such as the sign of a Dzyaloshinskii-Moriya coupling relative to the magnetization. Point-group symmetry relates the signs at different k but does not by itself give the absolute sign.

**Standard practice.** An independent input would be stated, for example polarized neutrons or a known interaction sign (P-2). The argument that sign changes of d̂z can be tracked from the zeros of |d̂z| also assumes every zero is a crossing, which needs checking case by case.

**Strongest reading.** |Ω| can follow from the intensities for a two-band system; its sign needs outside information. Gd is unaffected because Ω = 0 there.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (5); Method 1
- **Would settle it:** A worked procedure, for the massive-Dirac case, that fixes the sign from stated inputs.
- **Summary:** The intensities are blind to the sign of d̂z and no method for fixing it is given.

### A-08: the formula for d̂y in Methods

**Claim (verbatim).** "d̂_y(k) = (1/√3) J(k + G) + (2/√3) J(k + G′)" with G′=(0,-1,2) (p. 7)

**Internal evidence.** With r_AB = (1/3,−1/3,1/2), φ_G = 2π G·r_AB is 0 (mod 2π) for G=(0,0,2) and 2π/3 for G′. Eq. (7-1) then gives J(k+G′) = −½ d̂x − (√3/2) d̂y, as the Fig. 2 caption also states. Solving: d̂y = −(1/√3) J(k+G) − (2/√3) J(k+G′). Eq. (M.1) gives the same. The printed formula has the opposite overall sign (P-10, P-11).

**Literature.** Not applicable.

**Alternatives.** It may be a transcription slip; the text does not show which sign the analysis code used.

**Standard practice.** Code or a worked check would settle it.

**Strongest reading.** d̂y is recoverable from the general Eq. (M.1), p. 7 (A-06). If the printed form was used, Fig. 2c and the winding sense are reversed; |n| = 1 and the metric of Eq. (3), p. 3, do not change under d̂y → −d̂y, so the conclusions stand after correction.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (7-1); Eq. (M.1); Fig. 2 caption; Method 2
- **Would settle it:** The analysis code, or confirmation of the sign with Fig. 2c recomputed from Eq. (M.1).
- **Summary:** The printed d̂y formula has the sign opposite to Eq. (M.1) with the paper's phases.

### A-09: the tensor follows from experiment without interaction models

**Claim (verbatim).** "Following this framework, the QGT can be entirely constructed from experimental measurement without prior knowledge of microscopic magnetic interactions." (p. 4)

**Internal evidence.** d̂x, d̂y (A-06) and, for |d̂|=1, |d̂z| follow from intensities and the sublattice positions. No exchange constants enter. The sign of d̂z does not follow (A-07). In the demonstration d̂z = 0 is imposed from symmetry (E-06), and Fig. 3a-c also assumes the Dirac 1/q² law (D-02).

**Literature.** Wu et al. reach the same reconstruction, with symmetry-adapted fits where the data do not fix all components [C-001].

**Alternatives.** Not applicable.

**Standard practice.** The assumptions of the two-band form should be listed with the claim (P-18); a bound or norm check on measured data would test them (P-19).

**Strongest reading.** For a two-band collinear ferromagnet of known structure, with the Eq. (5) assumptions, the quantum metric can be reconstructed from mode intensities; the sign of the Berry curvature cannot.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. (3)-(7); Method 1; C-001
- **Would settle it:** A statement of the assumptions and a demonstration on a system with nonzero d̂z.
- **Summary:** Holds for the metric in a two-band ferromagnet, not for the sign of the Berry curvature.

## Group A summary

- Verdicts: 5 Supported, 1 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03, A-04, A-06, A-07
- Registry changes made in this phase: A-07 changed from headline to not headline (the abstract's extraction claim is carried by A-09; Gd has no Berry curvature).
