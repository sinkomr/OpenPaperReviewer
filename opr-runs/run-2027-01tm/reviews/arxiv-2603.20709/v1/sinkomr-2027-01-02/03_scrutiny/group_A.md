# Phase 3: Group A, Samples and crystal structure

### A-01: Flux growth

**Check.** Sec. II gives the charge, flux ratio and thermal profile, and Fig. 1(a,c) with Table I show a crystal with the LaNiSb3 cell and near-nominal composition. Section II also calls the method "conventional solid-state synthesis", a wording slip.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. II; Fig. 1
- **Summary:** Growth recipe given; diffraction and EDX confirm crystals of the phase.

### A-02: Space group Pbcm

**Check.** Table I reports a Pbcm refinement with R1 = 0.0395. Applying the Pbcm operations to Table II gives multiplicities 4 (4c, 4d) and 8 (8e), hence Z = 8 as stated, with no unphysical short contacts (shortest Ni-Sb 2.59 Å). Volume 972.26 Å3 and density 7.69 g/cm3 recompute. The CIF is not provided, so confidence is Medium.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table I; Table II
- **Summary:** Single-crystal refinement with R1 = 0.0395 and sensible bond lengths supports the assignment.

### A-03: Abstract lattice parameters

**Claim (verbatim).** "with lattice parameters a = 13.0970(2) Å, b = 6.1400(4) Å, and c = 12.1270(4) Å." (Abstract; Sec. III.A)

**Internal evidence.** Table I (this work, 300 K) gives a = 13.0552(6), b = 6.1418(3), c = 12.1256(5) Å. The abstract and Sec. III.A give a = 13.0970(2), b = 6.1400(4), c = 12.1270(4) Å, and Sec. III.A cites [10] for them. The a values differ by 0.042 Å, about 70 times the larger quoted uncertainty (0.0006 Å). The volume from the abstract values is 975.2 Å3 against 972.26 Å3 in Table I.

**Literature.** Ref. 10 was reached only as an abstract, which gives the cell of β-CeNiSb3, not of LaNiSb3 [C-001]. The attribution could not be checked.

**Alternatives.** Two different crystals or instruments could give different cells, but the abstract presents its values as the result of "Structural characterization" of this work.

**Standard practice.** The refined cell of the sample studied should be the one quoted (P-18).

**Strongest reading.** The crystal measured here is Pbcm with the Table I cell.

Registered as not headline: no transport conclusion uses the cell constants, and replacing the numbers leaves every conclusion standing.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I; Sec. III.A
- **Would settle it:** State the measured cell (Table I) in the abstract, or say the quoted one is from ref. 10.
- **Summary:** The abstract gives the values attributed to ref. 10, not those measured in Table I.

### A-04: Agreement with published structure

**Claim (verbatim).** "The refined crystal structure of LaNiSb3 obtained in this work is consistent with that reported by Thomas et al. [10]." (Sec. III.A)

**Internal evidence.** No comparison is shown. If the Sec. III.A cell is the ref. 10 cell, a differs from Table I by 0.3%.

**Literature.** Only the ref. 10 abstract was reached; it reports the cell of β-CeNiSb3 and names the Ln = La compound in its title [C-001].

**Alternatives.** None to test.

**Standard practice.** A numerical comparison would normally be given (P-18).

**Strongest reading.** Same space group, on the evidence of the title of ref. 10.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-001; paper: Sec. III.A
- **Would settle it:** Table the ref. 10 LaNiSb3 cell and coordinates beside Table I.
- **Summary:** The published LaNiSb3 values could not be opened.

### A-05: La environments and nets

**Check.** Recomputed from Table I and II: La1 has 8 Sb neighbours within 3.39 Å (the next is at 3.60 Å) and La2 has 9 within 3.43 Å. The Sb5 sites form a nearly square net in the bc plane (neighbour distances 3.01 to 3.07 Å), consistent with the Conclusions.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table II
- **Summary:** Table II coordinates give 8 Sb neighbours for La1 and 9 for La2.

### A-06: La-La distance along a

**Claim (verbatim).** "The La–La separation along the a-axis is relatively large, approximately 8.32 Å" (Sec. III.A)

**Internal evidence.** Recomputed from Table II with the Pbcm operations and the Table I cell. La-La pairs whose vector is mainly along a are at 8.41 to 8.52 Å (a component 7.83 to 7.95 Å). There are also pairs at 5.96 to 6.06 Å with an a component of 5.1 to 5.2 Å. Neither set gives 8.32 Å.

**Literature.** Not applicable.

**Alternatives.** A different definition of the separation, or coordinates from ref. 10, could give 8.32 Å; the paper does not say.

**Standard practice.** A derived distance should follow from the tabulated coordinates (P-17).

**Strongest reading.** La layers are further apart along a than the in-plane La-La spacing.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table II
- **Would settle it:** Name the two La sites and symmetry operations behind the number.
- **Summary:** The Table II coordinates do not reproduce 8.32 Å.

### A-07: In-plane La-La distance

**Check.** The shortest La-La distance from Table II is 4.259 Å (then 4.373 Å), between sites displaced mainly in the bc plane.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table II
- **Summary:** Recomputed shortest La-La distance is 4.26 Å.

### A-08: Displacement parameters and refinement tables

**Claim (verbatim).** "Ueq is defined as 1/3 of the trace of the orthogonalised Uij tensor." (Table II caption; Table I)

**Internal evidence.** Table I lists 25 refined parameters. The Table II sites have 15 free coordinates; adding 8 isotropic displacement parameters, a scale factor and one extinction term gives 25. An anisotropic refinement, which the Uij definition implies, would need about 50. Also: Sb1 on site 4c has z = 0.0001, but 4c (x, 1/4, 0) fixes z = 0; Sb4 has x = 0.4464(0), an uncertainty of zero; La uncertainties of 0.0005 to 0.0009 in fractional units are large for the heaviest atoms; "2θ range 6.24 to 28.31" is a θ range, since the index h = 17 requires 2θ of about 55°.

**Literature.** Not applicable.

**Alternatives.** The Uij sentence may be default table text; the zero uncertainty may be a digit moved into parentheses.

**Standard practice.** A structure report states the displacement model and deposits a CIF (P-19).

**Strongest reading.** A refinement that fixes the space group and approximate positions (A-02 stands).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I; Table II
- **Would settle it:** Deposit the CIF and correct Tables I and II.
- **Summary:** 25 refined parameters imply an isotropic model, and several table entries cannot be right as printed.

### A-09: Origin of C and Cl lines

**Check.** The attribution is the ordinary one. Fig. 1(c) also shows intensity near 3.44 keV that carries no label and exceeds the drawn model curve; Sn Lα lies at about that energy (recalled, not checked against a table in this run). Sn, the flux, is not discussed or quantified; see Topic 1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c)
- **Summary:** Carbon tape and HCl are ordinary sources of these lines.

### A-10: Crystal quality

**Claim (verbatim).** "High-quality single crystals of LaNiSb3 were successfully grown" (Conclusions)

**Internal evidence.** Sharp (h00) reflections show an oriented crystal. The residual resistivity ratio read from Fig. 2(a,c) is 3.3 to 3.4, and the residual resistivity is 21 to 23 µΩ cm, which indicates considerable disorder. The EDX errors are 5 to 11% of each value.

**Literature.** Not applicable.

**Alternatives.** A low RRR may arise from Ni vacancies, Sn inclusions or substitution, or twinning; none is excluded.

**Standard practice.** A quality claim is normally backed by a stated measure (P-20).

**Strongest reading.** Oriented single crystals of the LaNiSb3 structure type were grown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a,c); Fig. 1(c)
- **Would settle it:** Report rocking-curve width, Sn content and RRR per crystal.
- **Summary:** No quality measure is shown that supports "high"; the measured RRR is about 3.3.

## Group A summary

- Verdicts: 5 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
