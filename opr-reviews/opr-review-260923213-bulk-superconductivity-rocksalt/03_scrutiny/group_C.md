# Group C: First-principles calculations

Passages re-read: §II.D (p. 3), §III paragraphs 4–5 (p. 4), Fig. 3 (viewed at 250 dpi), §IV paragraph on [44], [45].

### C-01: PBE predicts LaN and FCC La to be semimetals

**Check.** Fig. 3a and 3b show bands crossing EF in both compounds, with N-character (blue) bands forming the valence band in LaN, as stated. The claim is about what the calculation predicts and the figure shows it. PBE is known to underestimate gaps and the paper's own introduction notes that other calculations find LaN to be a semiconductor [15, 17, 18]; that caveat bears on D-02, not on this claim (P-39).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-02: Stoichiometric rocksalt LaN is dynamically unstable

**Claim (verbatim).** "For the case of stoichiometric LaN, however, phonon calculations revealed that the nominal cubic, rocksalt structure is unstable (Figure 3c)." (§III, p. 4)

**Internal evidence.** Fig. 3c shows, of the six branches, a doubly degenerate branch reaching about −6.5 THz at Γ and imaginary over most of K–Γ–L, with the acoustic branches at 0 and a single branch at ~8 THz at Γ. That pattern is an imaginary transverse-optical (polar) mode, with the non-analytic correction placing the longitudinal mode at 8 THz. Several points are not addressed (P-37, P-38, P-43): (i) the Born effective charges and ε∞ used for the non-analytic correction come from DFPT on a compound that the same calculation shows is a semimetal (Fig. 3a), where these quantities are not well defined; this affects the LO branch, not the TO instability itself, but the treatment is not justified. (ii) The smearing method and width are not stated, although soft modes in metals and semimetals are sensitive to them and to Fermi-surface sampling; convergence is reported only for k-mesh, cutoff and supercell. (iii) No energy-versus-displacement (frozen-phonon) curve or lower-symmetry relaxed structure is shown, so the size and nature of the instability are not established beyond the harmonic spectrum. (iv) Rocksalt LaN has been synthesised for decades, so a 0 K harmonic instability of this magnitude is a strong statement that would benefit from functional dependence (e.g. LDA, PBEsol, or +U on La 4f/5d).

**Literature.** The paper cites [44] as also finding an unstable stoichiometric structure; only its record was reached [C-010].

**Alternatives.** Smearing or electronic-temperature artefact; functional dependence; a genuine but small instability exaggerated by the harmonic approximation.

**Standard practice.** Card T-FIRST-PRINCIPLES-EVIDENCE items 1–3 and 7: functional justification and convergence of the quantity behind the claim, and a calculation that could have disagreed.

**Strongest reading.** In this PBE setup with the stated settings, the harmonic phonons of stoichiometric rocksalt LaN have an imaginary polar TO mode at Γ.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; §II.D; C-010
- **Would settle it:** the instability's dependence on smearing and functional, and the energy surface along the unstable mode eigenvector.

### C-03: La27N26 SQS phonons are free of imaginary branches

**Check.** Fig. 3d shows unfolded spectral weight with no branch below zero apart from weight touching 0 THz at Γ, as stated. It is a single SQS configuration at x ≈ 0.037 (paper writes "x ≈ 0.04" and "LaN0.963"), not the refined x ≈ 0.06; the claim as written ("the unfolded dispersion is free of imaginary branches") is what the figure shows. Whether the result depends on the vacancy arrangement or supercell is not tested; that matters for C-04, not for this claim.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-04: Dilute N deficiency is sufficient to stabilise rocksalt LaN

**Claim (verbatim).** "This confirms that a dilute nitrogen deficiency consistent with the diffraction-refined stoichiometry is sufficient to stabilize the cubic LaN structure, in agreement with the N deficient observation." (§III, p. 4)

**Internal evidence.** The comparison is between a stoichiometric calculation (Fig. 3c, 2×2×2 supercell of the primitive cell) and one SQS La27N26 cell (Fig. 3d). The obvious control, a stoichiometric La27N27 cell computed with the same supercell, k-mesh and smearing, is not reported, so the difference cannot be attributed to vacancies alone rather than to cell size and Brillouin-zone sampling (P-38). Only one vacancy configuration and one concentration are computed; whether the system is stable at x ≈ 0.02 or requires x ≈ 0.06 is unknown, so "sufficient" is shown only for x ≈ 0.037. The "agreement with the N deficient observation" rests on B-02 (Partially Supported). Experimentally, only one N content is made, so the paper has no data showing that a less deficient rocksalt LaN cannot form. Electron doping from vacancies would shift EF, consistent with a Fermi-surface-driven softening, but this mechanism is not examined.

**Literature.** [44] (record only) [C-010].

**Alternatives.** The stabilisation may come from electron doping rather than vacancy-specific structural relaxation, or from finite-cell effects; neither is tested.

**Standard practice.** A calculation that could have disagreed: same-cell stoichiometric control and a concentration series (T-FPE 7).

**Strongest reading.** In these PBE calculations, one 1/27-vacancy SQS cell shows no imaginary modes, whereas the stoichiometric 2×2×2 calculation does; this is consistent with, but does not establish, vacancy stabilisation of the refined LaN0.94.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-02, B-02
- **Basis:** paper: Fig. 3c–d; §III p. 4; Table I
- **Would settle it:** phonons of stoichiometric La27N27 with identical settings, and of electron-doped (virtual-crystal or background-charge) stoichiometric LaN.

### C-05: [44] supports instability and a P1 transition

**Check.** Only the bibliographic record of [44] (Chen et al., Comput. Mater. Sci. 200, 110779, 2021) was reached [C-010]; its title ("LaN structural and topological transitions driven by temperature and pressure") is compatible with the use, but what it reports could not be read.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-010
- **Would settle it:** reading the full text of [44].

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01 (D-02, G-02), C-04 (G-04)
- Registry changes made in this phase: none
