# Group B: crystal structure

### B-01: average cell

**Check.** Table S1 gives a = 9.13411(9), c = 15.5755(2) Å, R1 = 0.0289 for 1642 reflections and 68 parameters, consistent with the text. One oddity: Ir1 z = 0.50266(17) carries an esd too large for the (5) on D(Sm-Ir1) = 3.3454(5) Å, probably a misprint.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard refinement with low residuals.

### B-02: √2 × √2 × 1 superstructure

**Claim (verbatim).** "Sm2Ir8Al31 adopts a commensurate (√2 × √2 × 1) superstructure derived from a UIr4Al15-like average structure." (p. 7)

**Internal evidence.** Fig. 2b shows weak reflections about two decades below the main ones at periodic positions, and Fig. 2c shows them on a map. a_S/a_N = 12.9169/9.13411 = 1.41414, √2 within 3 × 10⁻⁵. A supercell refinement converges (R1 = 0.033).

**Literature.** Not needed.

**Alternatives.** Twinning, multiple scattering or λ/2 contamination could add weak reflections; none is discussed. A converged ordered model with 221 parameters and full Ir occupancy makes them unlikely explanations.

**Standard practice.** Precession images with indexed layers and a CIF with checkCIF report would normally accompany this (P-13); they are optional for the claim as worded.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Superlattice reflections and a converged supercell refinement support it.

### B-03: space group P-42(1)m

**Claim (verbatim).** "The diffraction data can be described using the noncentrosymmetric tetragonal space group P4̅21m." (pp. 6-7)

**Internal evidence.** Tables S1 and S2: 6162 reflections, R1 = 0.033, residual 3.5 e Å⁻³. Site multiplicities were checked and give 8 Sm and 32 Ir per cell.

**Alternatives.** A centrosymmetric or lower-symmetry supercell might describe the data as well. No alternative refinement, Flack parameter, twin law or R value for the superlattice reflections alone is given (P-13). The claim says only "can be described".

**Standard practice.** A noncentrosymmetric assignment would normally report absolute-structure and alternative-model tests.

**Strongest reading.** As written: this model describes the data. Uniqueness, and the absence of inversion as a physical property, are not shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The model fits well; uniqueness is not claimed by this sentence and not demonstrated.

### B-04: smooth lattice parameters, 100-330 K

**Check.** Fig. S2 (inspected at 300 dpi) shows a near-linear rise in a, c and V with no step. Below 295 K warming and cooling points sit at different temperatures (100, 150, 200, 250 K), so hysteresis is tested only above 295 K. Both legend series are labelled "a". At 300 K the plotted a is about 0.003 Å above Table S1, far more than its esd, which may reflect the remounting.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** No step is visible; hysteresis is tested only near room temperature.

### B-05: split Al06, elongated Al07

**Claim (verbatim).** "the Al06 position becomes unstable and splits into two nearby positions, while Al07 develops a strongly elongated, cigar-shaped displacement ellipsoid" (p. 8)

**Internal evidence.** Table S2: Al06 occupancy 0.58(2) and Al08 0.40(1), 1.28 Å apart (computed here), so they cannot both be occupied. Al07 Ueq = 0.062(2) against about 0.01 for other Al. Fig. 3a,c show the elongation. In the supercell Al19 (0.74) and Al23 (0.32) remain partial and Al18 keeps Ueq = 0.044.

**Literature.** Ref. 30's UIr4Al15 has full occupancies, Ueq(Al6) = 0.0141 and Ueq(Al7) = 0.0100 [C-001].

**Alternatives.** Absorption-correction artefacts can distort light-atom ellipsoids near Ir; the difference from the U analogue refined with the same procedures argues against that.

**Standard practice.** Anisotropic displacement tensors would be tabulated (P-2); optional here.

**Strongest reading.** As written. "Becomes unstable" describes the refined model, not an observed instability.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S2; C-001
- **Summary:** Occupancies and displacement parameters show it.

### B-06: origin of the extra Al

**Check.** In UIr4Al15 the four Al6 sites hold 4 Al per 4 U; here Al06 plus Al08 hold 5.52 per 4 Sm, and the other Al sites are full in both, so the difference of 1.5 Al per cell sits wholly on these sites. The pattern fits each site holding one Al (0.58) or a pair (0.40).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The occupancy bookkeeping places the excess Al on the split site.

### B-07: superstructure attributed to Al ordering

**Claim (verbatim).** "The superstructure thus reflects a local rearrangement and ordering of the Al sublattice while largely preserving the underlying Ir–Al framework." (p. 11)

**Internal evidence.** Table S2 shows Al sites resolving into distinct supercell positions, partly (Al19, Al23 still fractional). The paper does not say which atoms' displacements produce the superlattice reflections. In a calculation made for this review (supercell mapped onto the average cell with one best-fit origin shift), several Ir sites (Ir2, Ir3, Ir4) lie 0.07-0.10 Å from the nearest average-cell Ir position. Ueq of average-cell Ir1 is 0.0099 Å², against 0.0046-0.0065 Å² for the supercell sites derived from it (Ir2-Ir4). A static shift of 0.07-0.10 Å adds about 0.0016-0.0033 Å² to Ueq (d²/3), comparable to most of that difference.

**Literature.** Not needed.

**Alternatives.** Ir displacements, which scatter far more strongly than Al (Z = 77 against 13), may carry much of the superlattice intensity. Nothing in the paper excludes this (P-14).

**Standard practice.** A mode decomposition or a refinement with Ir held at average positions would apportion the superstructure.

**Strongest reading.** Al partly orders in the supercell, the Ir-Al network keeps its topology, and Ir positions also shift by up to about 0.1 Å.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table S2, pp. 16-17
- **Would settle it:** Superlattice-reflection R values for supercell models with only Al, or only Ir, allowed to break the average symmetry.
- **Summary:** Ir sites also move by up to about 0.1 Å, which the Al-only account leaves out.

## Group B summary

- Verdicts: 6 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-05
- Registry changes made in this phase: none
