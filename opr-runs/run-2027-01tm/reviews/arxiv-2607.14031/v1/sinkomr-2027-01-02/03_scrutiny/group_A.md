# Group A: Samples and structure

### A-01: (00l) orientation and c

**Check.** Fig. 1A shows the (003), (006), (0015), (0018), (0021) series and no other film peak; Fig. S2A of the published version agrees. c = 30.13 Å here and 30.08 Å on p.5 differ by 0.17%; neither has an uncertainty, and both are about 1% below the 30.4–30.5 Å reported for films and crystals [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1A
- **Summary:** Only (00l) film reflections are indexed; c is consistent with the reciprocal-space value within 0.2%.

### A-02: Twelve-fold φ-scan

**Claim (verbatim).** "φ - scan reveals twelve distinct diffraction peaks separated by 30◦ , indicating the coexistence of two in-plane rotational variants" (p.4, Fig. 1B)

**Internal evidence.** Fig. 1B shows twelve peaks at 30° spacing.

**Literature.** Bi2Te3 is R-3m [C-002]. Its c axis is a threefold, not sixfold, axis, so one domain gives three (015) peaks.

**Alternatives.** Twelve peaks need four variants: two 30°-rotated orientations, each with its 60° twin.

**Standard practice.** The paper's statement that "Each variant preserves the intrinsic six-fold rotational symmetry" is not correct for (015).

**Strongest reading.** The film has several in-plane orientations with 30° spacing in total.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1B; paper: Fig. 1F; C-002
- **Would settle it:** A φ-scan analysis listing all twin and rotation variants, or domain mapping.
- **Summary:** Twelve peaks are seen, but (015) of rhombohedral Bi2Te3 is threefold, so two variants alone do not give twelve.

### A-03: In-plane lattice constant 3.95 Å

**Claim (verbatim).** "The lattice parameters a and c are found to be 3.95 Å, and 30.08 Å, respectively, which is in agreement with the expected layered stacking along the c axis." (p.5, Fig. 1C, D)

**Internal evidence.** Calculation. The φ-scan setting 2θ = 27.8348° with Cu Kα (1.5401 Å) gives d015 = λ/(2 sin 13.917°) = 3.201 Å. For a hexagonal cell 1/d² = 4/(3a²) + 25/c²; with c = 30.08 Å, 4/(3a²) = 0.09759 − 0.02763 = 0.06996 Å⁻², so a = 4.37 Å.

The map axes equal λ/(2d). Bi2Te3 (015) with a = 4.38 Å would lie at Qx ≈ 0.203, vertical ≈ 0.128. The Fig. 1D feature labelled "Bi2Te3 015" is at vertical ≈ 0.58, Qx ≈ 0.195, the in-plane position of BiFeO3 (λ/(2 × 3.95 Å) = 0.195). It cannot be the Bi2Te3 (015) reflection.

**Literature.** Film and bulk values are a = 4.38 Å [C-002].

**Alternatives.** A 10% compression of a van der Waals film by the substrate would be exceptional and conflicts with the paper's own graphoepitaxy description and 2θ setting.

**Standard practice.** The peak used should be identified and its expected position shown (P-27).

**Strongest reading.** c ≈ 30.1 Å; the in-plane value is not established.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.4, φ-scan goniometer settings; C-002
- **Would settle it:** Index the in-plane Bi2Te3 reflection with its expected position marked and report a with an uncertainty.
- **Summary:** The paper's own (015) diffraction angle implies a ≈ 4.37 Å; 3.95 Å is the BiFeO3 pseudocubic spacing.

### A-04: Abrupt interface

**Claim (verbatim).** "The cross-sectional view of element-resolved atomic mapping confirms a chemically abrupt interface with minimal interdiffusion between BFO and Bi2 Te3 ." (p.5, Fig. 1E)

**Internal evidence.** Fig. 1E maps Sc, Fe and Te, not Bi. The text itself reports small Bi-deficient regions and says their effect on spin transport "will be discussed later"; no such discussion follows.

**Literature.** Fig. S1 of the published version shows dark interfacial regions that its caption calls likely chemically disrupted [C-009].

**Alternatives.** Projection and beam damage can blur or mimic interfacial contrast.

**Standard practice.** Line profiles would quantify abruptness; none is given.

**Strongest reading.** Layers are distinct on the nanometre scale, with local interfacial disorder.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.5, Bi-deficiency sentence; C-009
- **Would settle it:** Quantified EDS or EELS line profiles with Bi included.
- **Summary:** No large-scale interdiffusion is seen, but the interface has Bi-deficient, chemically disrupted patches.

### A-05: BiFeO3 out-of-plane parameter

**Check.** Calculation: peak at ≈0.3885 in λ/(2d) units gives d = 1.982 Å and c = 3.96 Å, as stated. The axis label Å⁻¹ does not match these units (Cosmetic, noted in methods).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1C
- **Summary:** The plotted BFO (002) position gives 3.96 Å.

### A-06: Epitaxy of both layers

**Check.** Fig. 1F and published Fig. S1B, C [C-009] show an ordered BFO lattice and layered Bi2Te3 with boundaries between domains. The boundary rotation angle cannot be read from the images; it follows from the φ-scan.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1F; C-009
- **Summary:** Lattice images show ordered BFO and layered Bi2Te3 with domain boundaries.

### A-07: High-quality, scalable sputtered platform

**Claim (verbatim).** "this work also highlights sputter-deposited Bi2 Te3 as a high-quality and scalable platform for integrating quantum materials onto the devices." (Abstract)

**Internal evidence.** Established by the paper: (00l)-oriented Bi2Te3 sputtered at 150 °C, distinct layers, metallic behaviour and a WAL cusp at 12–70 nm. Against "high quality": several in-plane domain variants; a (006) rocking curve with a 1.75° broad component [C-009]; interfacial Bi-deficient patches; sheet carrier density of order 10^15 cm⁻²; a 5 nm film at several hundred kΩ per square. "Scalable" is not tested: no wafer size, uniformity or run-to-run data.

**Literature.** MBE or other Bi2Te3 films cited for comparison have about 10^13–10^14 cm⁻² [C-005].

**Alternatives.** Sputtering being a scalable industrial method in general is not evidence about these films.

**Standard practice.** A quality claim needs mobility, carrier density and reproducibility against a reference (P-20).

**Strongest reading.** Sputtering gives c-axis-oriented Bi2Te3 on BiFeO3 with strong donor doping.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: pp.4-7, Figs. 1-2; C-009; C-005
- **Would settle it:** Uniformity over a wafer, mobility and carrier density against thickness compared with published films.
- **Summary:** Oriented sputtered films are shown; high electronic quality and scalability are not.

## Group A summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
