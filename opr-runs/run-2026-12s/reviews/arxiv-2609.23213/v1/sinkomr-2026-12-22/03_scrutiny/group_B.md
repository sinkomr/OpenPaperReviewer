# Group B: Electronic structure and phonons

### B-01: LaN electronic structure

**Claim (verbatim).** "Both are predicted to be semimetals with the nitrogen atoms contributing to a modified valence band in the rocksalt LaN" (Sec. III, Fig. 3a)

**Internal evidence.** Fig. 3a: N-derived valence bands touch E_F near X, where a La band also reaches it: semimetallic. Fig. 3b (FCC La): several bands cross E_F widely; this is an ordinary metal, so 'Both ... semimetals' does not hold for La.

**Literature.** A screened-exchange calculation gives LaN a 0.75 eV gap [C-006] and a hybrid calculation a 0.62 eV gap [C-005]; semimetallicity is functional-dependent.

**Alternatives.** PBE underestimates gaps.

**Standard practice.** Spin–orbit treatment is not stated (P-2).

**Strongest reading.** PBE predicts semimetallic rocksalt LaN and metallic FCC La.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a,b; C-005; C-006
- **Would settle it:** State FCC La as a metal; test LaN with a hybrid functional.
- **Summary:** Fig. 3a supports a PBE semimetal for LaN; Fig. 3b shows FCC La as a many-band metal, not a semimetal.

### B-02: Stoichiometric LaN is unstable

**Claim (verbatim).** "For the case of stoichiometric LaN, however, phonon calculations revealed that the nominal cubic, rocksalt structure is unstable" (Sec. III, Fig. 3c; Abstract)

**Internal evidence.** Fig. 3c shows two optical branches imaginary (≈ −6.5 THz) at Γ. Methods report cutoff, mesh and supercell convergence tests.

**Literature.** An earlier study also finds rocksalt LaN dynamically unstable at 0 K [C-004].

**Alternatives.** The third optical branch sits near +8 THz at Γ, a large LO–TO splitting from applying Born charges to a system computed as semimetallic; free carriers would screen it. This affects the LO branch, not the imaginary transverse modes.

**Standard practice.** The non-analytic correction should be dropped or justified (P-27).

**Strongest reading.** Harmonic PBE theory at 0 K finds rocksalt LaN unstable.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; C-004
- **Summary:** Imaginary optical modes at Γ, in agreement with an earlier independent calculation.

### B-03: Non-analytic correction

**Claim (verbatim).** "The resulting Born effective charges and the high-frequency dielectric tensor were used as non-analytic corrections to phonopy and to calculate the phonon dispersions" (Sec. II.D)

**Internal evidence.** The step was performed, but the same calculation predicts a semimetal (Fig. 3a). Fig. 3c shows the resulting LO branch far above the unstable TO pair.

**Literature.** Nothing beyond the paper bears on this.

**Alternatives.** If a hybrid functional opens a gap [C-005], a correction would apply, but the Born charges here come from the PBE calculation the methods describe.

**Standard practice.** Metallic screening removes LO–TO splitting at Γ (recalled textbook result, not verified here).

**Strongest reading.** The correction was applied; its physical validity is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.D; Fig. 3a,c
- **Would settle it:** Recompute Fig. 3c without the correction.
- **Summary:** Born charges and a finite dielectric tensor are not meaningful for a computed semimetal; the LO branch is affected.

### B-04: Vacancies stabilize the lattice

**Claim (verbatim).** "This confirms that a dilute nitrogen deficiency consistent with the diffraction-refined stoichiometry is sufficient to stabilize the cubic LaN structure" (Sec. III, Fig. 3d; Conclusion)

**Internal evidence.** Fig. 3d: unfolded spectrum of one La27N26 cell (x = 1/27 = 0.037, not the refined 0.057), intensity reaching zero at Γ. Sec. II.D documents only the primitive-cell phonons; SQS construction, displacements, meshes and convergence for the defect cell are not given. 'Confirms' rests on one configuration.

**Literature.** An earlier study finds that rocksalt LaN is stabilized by temperature, without vacancies [C-004].

**Alternatives.** Room-temperature anharmonic stabilization would explain the cubic structure seen at 300 K equally well; nothing here tests it.

**Standard practice.** Convergence and a second configuration or composition would be expected (P-27).

**Strongest reading.** One ordered approximant at x ≈ 0.04 shows no resolved imaginary modes; this is consistent with, not proof of, vacancy stabilization of the observed phase.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d; Sec. II.D; C-004
- **Would settle it:** Phonons for several vacancy configurations and x, with documented settings, plus a finite-temperature calculation or low-temperature diffraction.
- **Summary:** One 54-site defect cell at x ≈ 0.04 with undocumented settings; thermal stabilization is not separated.

### B-05: Lattice parameter

**Check.** 5.308 Å agrees with the refined 5.299 Å. The primitive-vector length of an FCC cell is a/√2 = 3.753 Å; 2.654 Å is a/2 (the cell-file scale factor).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. II.D
- **Would settle it:** Relabel.
- **Summary:** 2.654 Å is a/2; the FCC primitive vector is a/√2 = 3.753 Å.

## Group B summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02
- Registry changes made in this phase: none
