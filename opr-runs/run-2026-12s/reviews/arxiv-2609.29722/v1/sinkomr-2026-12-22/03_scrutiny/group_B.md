# Group B

### B-01: Range of coupling strengths

**Check.** Table I runs from 0.042 to 7.702 MHz, a factor of 180, consistent with the sentence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table I
- **Summary:** Table I spans 0.042 to 7.702 MHz.

### B-02: AAS ratios

**Check.** 2.164/1.067 = 2.03 and 2.057/1.058 = 1.94 (4% apart). Fig. 3(b) prints 1.069 MHz where Table I has 1.067; the difference is immaterial.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table I
- **Summary:** The two ratios are 2.03 and 1.94.

### B-03: AAS wavenumbers and velocities

**Claim (verbatim).** "the group velocities and Bloch wavenumbers are comparable in this case" (Sec. III.B)

**Internal evidence.** Table I: v_g = 2132 (AA) and 2858 m/s (AS); k = 0.201 and 0.118 π/a. The AAA pair has almost the same velocities (2153 and 2867 m/s), and there Sec. III.C invokes that difference.

**Literature.** Not applicable.

**Alternatives.** None needed.

**Standard practice.** P-13.

**Strongest reading.** Both pairs have velocities of the same order; they are not closer for AAS than for AAA.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I
- **Would settle it:** A statement of how close two crossings must be to count as comparable.
- **Summary:** The two crossings differ by 34% in group velocity and 70% in wavenumber.

### B-04: Why ASA is excluded

**Claim (verbatim).** "The ASA mode lies at the edge of the phononic band gap and is therefore strongly delocalized" (Sec. III.B)

**Internal evidence.** Fig. 10(g) shows ASA spread over the lattice and Table III gives 169 fg. App. B says AAA, SSS and ASA all 'exhibit broadly distributed displacement fields'; AAA (118 fg) and SSS (103 fg) are kept and supply the largest point in each panel of Fig. 4.

**Literature.** Not applicable.

**Alternatives.** The exclusion may have been chosen because ASA breaks the correlation; the paper's physical reason is plausible but no criterion shows it was applied uniformly.

**Standard practice.** P-16: an exclusion rule should be stated and applied to all modes.

**Strongest reading.** ASA is the least confined of the seven modes and is near the gap edge.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 10(g); Table III; App. B
- **Would settle it:** A localization measure for all seven modes and the threshold used.
- **Summary:** ASA is delocalized, but the exclusion rule is not stated and two other modes are also called broadly distributed.

### B-05: Correlation after effective-mass rescaling

**Claim (verbatim).** "exhibit strong linear correlations, with Pearson correlation coefficients of 0.93 and 0.99, respectively." (Sec. III.B, Fig. 4)

**Internal evidence.** Recomputed from Tables I and III: r = 0.928 (σz symmetric, 6 points) and 0.993 (antisymmetric, 7 points), matching the paper. Pooled 13 points: 0.87. Antisymmetric class with ASA (10 points): 0.19. All 16: 0.11. Without the rescaling the two classes give 0.76 and 0.74. The ratio 2g/(η√m) (MHz per table unit) runs from 0.37 to 2.41 (symmetric, factor 6.6) and 0.016 to 0.285 (antisymmetric, factor 18). Leave-one-out r stays at 0.84–0.99 and 0.96–1.00, and rank correlation is 1.00 and 0.96.

**Literature.** No outside source is needed; the check uses the paper's numbers.

**Alternatives.** Pearson r over a few points spread across an order of magnitude is set by the largest values (SSS, SSA, AAA). A monotone ordering explains the data without a linear law. The σz grouping and ASA exclusion are choices made with the data in hand.

**Standard practice.** P-8, P-16: results should be shown with and without exclusions. The exclusion is disclosed; its effect is not.

**Strongest reading.** For the well-confined L0 modes at one separation, η√m orders the splittings within each σz class. It does not predict their size to better than a factor of several.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table I; Table III; Fig. 4
- **Would settle it:** Predictions of 2g for anticrossings not used to set up the rule (for example L1, L2 or M2), with all modes included.
- **Summary:** The quoted coefficients reproduce only for 13 of 16 anticrossings; with all 16, r is 0.11, and the prefactor varies 6–18 times within a panel.

### B-06: Overlap primarily governs the coupling

**Claim (verbatim).** "We show that the coupling strength is primarily governed by the spatial overlap between the displacement fields of the corresponding isolated cavity and waveguide modes." (Abstract)

**Internal evidence.** Sec. III.B states that η alone 'does not reveal a universal scaling'. Over all 16 entries r(η, 2g) = 0.23. Table I covers L0 only; the abstract says 'snowflake-type phononic crystal cavities'. η is evaluated on two islands (Fig. 1(c)) with no test of that choice.

**Literature.** Not applicable.

**Alternatives.** (i) Derivation: η is built from energy-normalized fields, so it already carries the cavity amplitude, proportional to 1/sqrt(m_eff). Multiplying by √m_eff removes a factor that first-order coupling theory keeps, so the improved correlation has no derivation behind it. (ii) Elastic coupling between two structures acts through stresses at the shared region; a displacement overlap is a proxy. (iii) Symmetry and field amplitude near the waveguide-facing boundary could order the data equally well.

**Standard practice.** P-9, P-18. A design rule is normally tested on cases outside those used to build it.

**Strongest reading.** Spatial overlap is a useful qualitative indicator of which crossings of a given L0 mode are stronger (AAS and AAA pairs follow it).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I; Sec. III.B; Fig. 4
- **Would settle it:** The elastic-perturbation matrix element (strain and stiffness, not displacement dot product) compared with 2g for all modes and more than one cavity.
- **Summary:** Raw overlap correlates only after an ad hoc rescaling and an exclusion, and for one cavity at one separation.

## Group B summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05, B-06
- Registry changes made in this phase: none
