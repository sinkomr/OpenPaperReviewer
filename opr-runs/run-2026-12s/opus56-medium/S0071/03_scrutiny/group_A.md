# Group A: Sample, electronic structure and excitation

Plot values were read from panels cropped at 330 dpi. "Digitized" and "refit" refer to work done for this review.

### A-01: calculated gap

**Check.** Reading Fig. 1c gives a valence maximum of −0.75 eV at Γ and a conduction minimum of +0.46 eV at T, so 1.21 ± 0.03 eV, indirect. An independent PBE calculation gives about 1.1 eV with the same band-edge positions [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c; C-002
- **Summary:** The plotted bands give 1.21 eV between Γ and T, in line with a published PBE value of about 1.1 eV.

### A-02: gap against measurement

**Claim (verbatim).** "similar to measured and reported values" (p. 4)

**Internal evidence.** No measured value is quoted.

**Literature.** The cited reference reports an electronic gap of 1.58 eV and an indirect optical gap of 1.48 eV [C-005]. The calculated 1.2 eV is 0.38 eV, or 24%, below the electronic gap. It does agree with a published PBE calculation, about 1.1 eV, whose authors point to the same shortfall [C-002].

**Alternatives.** None needed.

**Standard practice.** A PBE gap below experiment is expected. It matters here because Eh and Ee are measured across the gap: with the measured gap a 3.1 eV pump leaves at most 1.5 eV of excess energy, not 1.9 eV (P-4).

**Strongest reading.** The gap agrees with other calculations at the same level of theory.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-005; C-002
- **Would settle it:** State the measured gap and the shift applied to the calculated bands.
- **Summary:** The gap matches other PBE calculations but is 0.38 eV (24%) below the 1.58 eV measured in the cited paper.

### A-03: orbital character of the bands

**Claim (verbatim).** "The CBs are predominantly composed of Re 6d orbitals, while the VBs are hybridized with Re 6d and Se 4p orbitals" (p. 3, Fig. 1 caption)

**Internal evidence.** Fig. 1c shows blue (Re) conduction bands and mixed valence bands, as stated.

**Literature.** Rhenium has the configuration 5d5 6s2, so its valence d shell is 5d. "Re 6d" appears in the text, the caption and the legend.

**Alternatives.** None.

**Standard practice.** None needed.

**Strongest reading.** The CBs are mainly Re d states and the VBs mix Re d and Se 4p.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 1b, 1c
- **Would settle it:** Correct the label to 5d in text and figure.
- **Summary:** The Re and Se weights are shown, but the rhenium valence d shell is 5d, not 6d.

### A-04: carrier density

**Claim (verbatim).** "The excitation fluence used in transient XUV experiments was ~9 mJ/cm2, resulting in an excited carrier density of ~4.1 × 1021 cm-3" (p. 4; SI p. 16)

**Internal evidence.** 9 mJ/cm2 at 3.1 eV is 9e-3 J / (3.1 × 1.602e-19 J) = 1.8e16 photons/cm2. Dividing by 4.1e21 cm-3 gives 4.4e-6 cm = 44 nm, a reasonable depth at 400 nm if little light is reflected. The depth, reflection and incidence angle are not stated.

**Literature.** Published cell edges of about 6.6, 6.6 and 8.8 Å [C-003] give a cell of at most 382 Å3, one cluster. The density is then about 1.4 to 1.6 electron-hole pairs per cluster.

**Alternatives.** None.

**Standard practice.** The paper does not comment on how large this density is (P-13). At 3.1 eV per pair it is about 4.4 eV per 16-atom cell, which as heat would be of order 1000 K. The consequence for the interpretation is taken up in the methods review.

**Strongest reading.** The estimate is right to the precision given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 4; SI p. 16
- **Summary:** The two numbers agree for an absorption depth near 44 nm, though the inputs are not given.

### A-05: calculated static spectra

**Claim (verbatim).** "the BSE calculated ground state agrees well with the measured ground state reflectivity of the sample" (SI p. 18; Fig. S3)

**Internal evidence.** At the Re edge both curves dip near 45 eV; the calculated dip is about twice as deep. At the Se edge both dip near 55 eV, but above 57.7 eV the measurement falls from 0.889 to 0.874 at 60 eV while theory stays at 0.892. The plot ends at 60 eV; the transient data run to 62 eV.

**Literature.** Not needed.

**Alternatives.** A sloping background or a second absorption channel could cause the fall.

**Standard practice.** The 59.3 eV electron feature lies where the model fails to describe the static spectrum. Any energy shift applied to theory is not stated.

**Strongest reading.** The model reproduces the main dip at each edge.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S3a, S3b
- **Would settle it:** Show the comparison on an absolute scale to 62 eV with any energy shift stated.
- **Summary:** Agreement is fair at the Re edge; at the Se edge the curves diverge above 57 eV, where the electron signal is read.

### A-06: lattice parameters

**Claim (verbatim).** "Geometry optimizations employed an input Re6Se8Cl2 unit cell containing 16 atoms and were based upon the lattice parameters a = b = c = 6.67 Å" (SI p. 18)

**Internal evidence.** Fig. 1a shows layers stacked along c with a gap between them. The final relaxed cell is not given.

**Literature.** Single-crystal diffraction in the paper's own ref. 9 gives a ≈ 6.57, b ≈ 6.61 and c ≈ 8.80 Å at room temperature, read from its Supplementary Fig. 13 [C-003].

**Alternatives.** The numbers may be a misprint or a starting guess that relaxation corrected. The resulting gap and band edges agree with published ones, which favours that reading.

**Standard practice.** The relaxed cell should be reported.

**Strongest reading.** A 16-atom cell was relaxed; the bands look like those published.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI p. 18; C-003
- **Would settle it:** Give the relaxed cell and any van der Waals correction.
- **Summary:** The measured cell is about 6.6 × 6.6 × 8.8 Å; three equal edges do not describe this layered crystal.

## Group A summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-05
- Registry changes made in this phase: none
