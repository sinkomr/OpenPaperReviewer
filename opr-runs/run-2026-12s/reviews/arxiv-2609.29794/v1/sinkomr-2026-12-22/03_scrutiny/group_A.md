# Phase 3: Group A, Samples and structure

### A-01: Crystals grown

**Check.** Flux recipe given (P-6) and eight diffraction patterns shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 2.1, Fig. 2a
- **Summary:** Growth is described and PXRD shows the target phase for all eight.

### A-02: Structure type

**Check.** Rietveld fits with Rwp 8-13 and a HoAlGe single-crystal refinement (R = 0.028); 4c has m2m symmetry. Agrees with prior reports [C-004, C-005].

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2, Table B.4; C-004; C-005
- **Summary:** PXRD fits for all members and a single-crystal refinement of HoAlGe.

### A-03: Phase purity

**Check.** Patterns show the expected reflections; weak impurity peaks are stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 3.1, Fig. 2
- **Summary:** Only weak extra peaks, which the paper states.

### A-04: Lanthanide contraction

**Check.** Table 1 values fall monotonically from Gd to Tm and Fig. 2 extends this to Lu.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c-f, Table 1
- **Summary:** Figure and table show monotonic contraction.

### A-05: Absence of site disorder

**Claim (verbatim).** "we conclude that there is no (significant) site-occupancy disorder in the heavy the RAlGe family" (Sec. 3.1)

**Internal evidence.** The HoAlGe refinement allowing mixed occupancy changed occupancies by under 1 % (stated; the constrained fits are not tabulated). Other members: RRR and, for YAlGe only, dHvA. RRR itself is misstated (A-06). DyAlGe, one of the two compounds reported disordered, has no single-crystal refinement.

**Literature.** [22] (C-007, not opened) reports disorder in arc-melted polycrystalline DyAlGe and HoAlGe. A later crystal study (C-003) reports RRR of about 30 (Dy) and 44 (Ho), well above the 11.5-15.5 here, so RRR of 10-20 does not mark the low-disorder limit for this family.

**Alternatives.** Differences between arc-melted and flux-grown samples; partial disorder in members not refined; modest RRR compatible with a few per cent of antisite disorder. Nothing measured excludes these outside HoAlGe.

**Standard practice.** P-5: single-crystal refinement of each compound at issue (at least Dy) would be normal for a family-wide statement. Neighbouring-compound inference is reasonable but should be worded as such.

**Strongest reading.** Flux-grown HoAlGe shows no significant site mixing; sharp transitions and metallic resistivity make gross disorder in the others unlikely.

**Severity (Phase 7).** Sec. 3.1 itself states that only HoAlGe was measured by single-crystal diffraction, and neither the abstract nor Sec. 5 repeats the family-wide statement; a stated limitation is at most Minor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.1, Table B.4
- **Would settle it:** Single-crystal XRD refinement of a DyAlGe crystal from the same batch.
- **Summary:** Ordered structure is shown for HoAlGe; extension to the family rests on indirect indicators.

### A-06: RRR range

**Claim (verbatim).** "residual resistance ratios, RRR = ρ(300 K)/ρ(1.8 K), in the range 10–20 for each member of the series" (Sec. 3.1)

**Internal evidence.** Panel labels: Y 16.7, Lu 12.9, Gd 37, Tb 15.5, Dy 15.5, Ho 11.5, Er 11.7, Tm 12.8. Gd lies outside 10-20 either way. From Fig. 5b at 400 dpi, rho(300 K) = 22.0 and rho(2 K) = 0.83 +/- 0.1 micro-ohm cm, ratio about 27 (24-30), so the label of 37 also appears inconsistent with its own curve. Other labels agree with their curves.

**Literature.** No outside source is needed.

**Alternatives.** A label typo, or a lower-temperature point not visible on the plot.

**Standard practice.** P-10, P-11.

**Strongest reading.** RRR is at least about 11 for every member.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5b
- **Would settle it:** The GdAlGe resistivity values at 300 K and 1.8 K.
- **Summary:** GdAlGe is labelled RRR = 37 in Fig. 5b; its curve gives about 27.

### A-07: Table 1 uncertainties

**Claim (verbatim).** "10.52(2) … 248.05(1)" (Table 1 (GdAlGe b and V))

**Internal evidence.** V = abc, so dV/V is at least db/b = 0.02/10.52 = 0.19 %, or about 0.5 A^3; the table gives 0.01 A^3. All six rows do this. The central values are consistent (4.0626 x 10.52 x 5.803 = 248.0). The HoAlGe single-crystal cell (a = 4.0344(3), V = 239.53(3)) also differs from the powder row (4.0306(1), 239.08(1)) by more than the quoted uncertainties.

**Literature.** None needed.

**Alternatives.** A dropped digit in the b uncertainty (0.002 A would still give about 0.05 A^3).

**Standard practice.** P-2.

**Strongest reading.** The central lattice parameters and their trend are unaffected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1
- **Would settle it:** The GSAS-II output with its covariance-based uncertainties.
- **Summary:** The volume uncertainty is far smaller than the b uncertainty allows.

### A-08: Absorption correction and site label

**Claim (verbatim).** "a numerical absorption correction was applied based on Gaussian integration over a face-indexed crystal" (Sec. 2.2)

**Internal evidence.** Sec. 2.2 states a face-indexed Gaussian numerical correction; Table B.4 says 'multi-scan'. These are different procedures. Separately, Table B.2 labels the Al site 4a while its coordinates (0, 0.5, 0.5) are those of 4b in the standard Cmcm setting (from recollection of International Tables, not opened).

**Literature.** None needed.

**Alternatives.** Both corrections may have been applied (diffraction software can apply a face-indexed numerical correction and then a multi-scan scaling; from recollection, not opened), with the table naming only one; or one entry is a template leftover. The paper does not say which.

**Standard practice.** P-10.

**Strongest reading.** The refinement converged with low residuals whichever correction was used.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.2, Table B.4
- **Would settle it:** The CIF file of the refinement.
- **Summary:** Table B.4 says multi-scan where Sec. 2.2 says numerical Gaussian; the paper does not show whether one or both were applied.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
