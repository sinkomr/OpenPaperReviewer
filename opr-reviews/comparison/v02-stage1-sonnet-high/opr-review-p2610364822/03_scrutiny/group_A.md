# Group A: Samples and microstructure

Evidence note. Four claims in this group (A-03, A-05, A-06, A-09) rest on SEM images and grain statistics that are not in v2. The arXiv listing has an earlier version (v1, 42 pp.) that does contain SEM micrographs; where I used it the block says "v1". Recomputations are in the work notes and are repeated in 07_verification.md.

### A-01: Reproducible preparation route

**Check.** The only evidence is Table 1 (two samples, Cu10wt%Nb-10-01 and Cu20wt%Nb-11-02) and the caption remark that "exceeded 50 prepared samples" were of good granular quality (p. 5). Data for x = 3, 5, 15 are not shown, although the claim names them. No batch-to-batch spread is given for any quantity (T_c, T_cJ, grain size). The annealing time is "one to two hours" on p. 6 and 48 h on p. 33, and the stated 1100 °C is above the melting point of Cu (1083 °C), so the route as written is not unambiguous (P-1, P-20, P-28). Table 1 masses and volumes imply densities of 22.5 and 26 g/cm³, which cannot be right, so the table itself is unreliable.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Summary:** Reproducibility is asserted; two samples are shown, no spread is given, and the stated anneal time and temperature are inconsistent.

### A-02: Cooling rate of about 2800 K/s

**Check.** The derivation is explicitly not shown (p. 5, Eqs 1-3). The constants are mislabelled (the Stefan-Boltzmann constant is called the "Wien constant", the thermal conductivity K is called a diffusivity and given in J/cm² °C), so the result cannot be reproduced from what is printed. No measured cooling rate or microstructural check is offered. The number is used only as a qualitative statement about rapid quench (P-2, P-4, P-17).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Summary:** A stated result with mislabelled constants and no shown derivation; it feeds no later quantitative claim.

### A-03: Mean Nb precipitate size of 1.0475 μm

**Claim (verbatim).** "The precipitates of Nb that we obtained with the use of these techniques have sizes, ⟨ D m ⟩ ≈ 1 . 0475 μm" (Conclusion, p. 33)

**Internal evidence.** Three values that do not agree. P. 5-6, captions of the images of sample 10-01: grains "smaller than 1 μm". P. 6 list, from the statistics of sample 11-02: D_m > 2.2 μm (mean diameter; the symbol before 2.2 is garbled in the PDF, the printed sign is ">"). P. 33: 1.0475 μm, for the sample whose I_c(H) is analysed (Cu20wt%Nb, i.e. 11-02). For sample 11-02 alone, p. 6 and p. 33 therefore disagree by more than a factor of 2. The last value is, to four digits, the same number that Eq. 61-62 derives from the oscillation period (Φ0/ΔH), so it is not an independent SEM statistic as presented. The SEM statistics are in Ref. [16], not in v2. In v1 the sample 11-02 micrograph (Fig. 6) shows particles of roughly 4-6 μm.

**Literature.** Ref. [16] is an SSRN record I could reach only as metadata (C-012). Not checkable.

**Alternatives.** The values may refer to different quantities (diameter, contact size); the paper does not say. If so, the conclusion's "size" is the interference-derived contact diameter, not a precipitate size.

**Standard practice.** A size claim needs the micrographs, the count, the distribution and the sectioning method (P-16, P-28). None is in v2.

**Strongest reading.** Grain sizes between about 1 and 2.2 μm are given for sample 11-02; no value is established.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 5-6 versus p. 33 and Eq. 62; paper: v1 Fig. 6
- **Would settle it:** the grain-size histogram from the SEM images, with the definition of the quantity measured.
- **Summary:** The paper gives three incompatible grain sizes, and the conclusion's value equals the interference-derived diameter; the structural base of the array picture is therefore not fixed.

### A-04: "Nanometric" Nb junctions

**Check.** The grain sizes the paper gives are "smaller than 1 μm" for sample 10-01 (captions, p. 5-6), and for sample 11-02, which carries the interference data, more than 2.2 μm (p. 6 list) or 1.0475 μm (p. 33), that is, micrometre scale (A-03). "Nanometric" is conventionally below 100 nm; sub-micrometre alone does not meet the word in the title, and the sample with the key data does not even reach sub-micrometre. The remaining part of the phrase, "Josephson junctions", is the interpretation judged in B-02 and E-06. The v1 micrographs show larger particles still (P-16).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5-6, p. 33
- **Would settle it:** the grain-size histogram (see A-03).
- **Summary:** The paper's own grain sizes are micrometre-scale, not nanometric.

### A-05: Very good regularity of grain spacing

**Claim (verbatim).** "there is a very good regularity in the spacing between the grains of Nb in the Cu matrix, and again, we did not find results similar to these in the literature." (p. 6)

**Internal evidence.** Regularity is asserted ("How can be observed in the figures" of [16]); no distribution, nearest-neighbour statistic or image is in v2. In v1 the micrographs of sample 11-02 show particles of unequal size at uneven separations (about 10 μm centre spacing, about 0.01 particles/μm², against 1.785 stated; see A-09). I judged this by eye from one micrograph, so it is a reading, not a measurement.

**Literature.** The paper surveys no work on ordered precipitate arrays or on the microstructure of rapidly solidified Cu-Nb, so the statement that no similar results were found in the literature has no search behind it (P-1). The one Cu-Nb source I opened (C-002, abstract only) describes percolating Nb chains, not ordered arrays, and does not settle the point.

**Alternatives.** The apparent regularity can arise from a narrow size distribution plus a minimum separation set by solute depletion, which is not a lattice. A single mean spacing does not imply periodicity.

**Standard practice.** A regularity claim needs a pair-correlation or nearest-neighbour-distance histogram (P-10, P-28).

**Strongest reading.** A mean spacing is quoted; regularity is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6; paper: v1 Fig. 6
- **Would settle it:** the nearest-neighbour spacing histogram from the SEM images.
- **Summary:** Regularity is asserted without statistics, and the one micrograph I could see (v1) does not show it. It matters because the interference reading (E-03, E-13) needs a single spacing.

### A-06: Nb migration out of the melt controls granularity

**Check.** The sentence says Nb migration "is determinant" for the granular properties. The evidence is a photograph and SEM "shown in Ref. [18]" and a promise of a report "elsewhere" (p. 4). Ref. [18], as I could see from its title and journal, is about fuel cells, which does not match the topic (C-009, metadata only). No Nb mass balance before and after, and no comparison of superconducting response with and without the Nb skin, is given. A layer of Nb on the surface could also carry current or screen field by itself and is not excluded (P-8, P-27, P-28).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, p. 9; C-009
- **Would settle it:** the photograph, SEM and an Nb mass balance (nominal against retained wt %).
- **Summary:** Causal claim with the evidence deferred to a reference that appears unrelated to the topic.

### A-07: Cu dissolved in Nb explains the lower T_c

**Check.** The argument is the 1.05 K difference between 9.25 K and 8.20 K and a solubility of 0.07 wt % Cu in Nb at 1100 °C (p. 19-20). No composition measurement of the grains is given ("will be showed elsewhere"). The 9.25 K reference value is cited to Onnes [1], which I could not open (C-011), and the same paper quotes 9.25 ± 2.02 K. The opened benchmark gives 9.22 K for ultrapure Nb (C-006, Table III), so the shortfall is near 1 K. Other ordinary causes of a depressed T_c in Nb (interstitial oxygen or nitrogen, strain, a proximity layer, small grain size) are not excluded; the paper's own fit gives a dirty-limit ξ, which points to impurity scattering but not to Cu specifically (P-8, P-15, P-26).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 19-20; C-006
- **Would settle it:** EDS/EDX or atom-probe composition of the grains, and the oxygen and nitrogen content.
- **Summary:** Plausible but untested attribution of the T_c depression; no composition data, and other causes remain open.

### A-08: Granularity differs from nominal composition below x = 10

**Check.** The sentence follows a citation to [36] but is the author's inference. No data for x = 3 or 5 are in the paper (the Conclusion names x = 3, 5, 15, 20 as prepared; the data are for x = 10 and 20). A comparison of nominal against retained Nb content, and of any granularity measure across x, is absent (P-1, P-20, P-28). The related literature opened (C-002, abstract) reports percolating Nb chains near 10-12 wt % and a dependence on cooling rate, which is compatible with a threshold in the range but says nothing about the paper's samples.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9
- **Would settle it:** SEM or magnetisation data for x = 3 and 5 against nominal content.
- **Summary:** Stated as an understanding, with no data for the compositions concerned.

### A-09: Mean grain spacing of 1.20 μm

**Claim (verbatim).** "and spacing ⟨ d m ⟩ ≈ 1 . 20 μm, spheroidal shape geometry,well behaved" (Conclusion, p. 33; p. 6)

**Internal evidence.** The paper's numbers on p. 6 and p. 33 cannot all hold. The grain density is 1.785 grains/μm². Counting full-diameter circles, the coverage would be 6.8 at D = 2.2 μm and 1.54 at D = 1.0475 μm, which is impossible. For random sections of spheres, the expected density at the nominal 20 wt % (Nb volume fraction 0.207) is 6f/(πD²) = 0.36 grains/μm² for D = 1.0475 μm and 0.08 for D = 2.2 μm, 5 to 20 times below 1.785. A density of 1.785/μm² corresponds to a mean centre spacing of 0.75 μm, not 1.2 μm. Both values are quoted from the images of [16], not in v2. In v1 sample 11-02 shows about 10 μm centre spacing and about 0.01 particles/μm² (read by eye from Fig. 6).

**Literature.** C-012, metadata only.

**Alternatives.** The spacing may be an edge-to-edge gap, or the density may belong to another sample: the captions describe sub-micrometre grains for sample 10-01, and for D of about 0.5 μm and f = 0.207 the same formula gives about 1.6 grains/μm², close to 1.785. The p. 6 list and the Conclusion, however, give D_m > 2.2 μm and 1.0475 μm for sample 11-02, so the numbers cannot belong to one grain population; the paper does not say which sample each refers to.

**Standard practice.** A spacing needs a stated definition, a count and a sample (P-16, P-28).

**Strongest reading.** A spacing near 1 μm is given, which cannot be reconciled with the paper's own density and size.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6 (d_m, D_m, density) against p. 33
- **Would settle it:** the SEM statistics, with the definition of d_m and the sample each came from.
- **Summary:** The spacing, grain size and grain density the paper gives do not fit together; E-13 compares an interference diameter with this spacing.

## Group A summary

- Verdicts: 0 Supported, 0 Partially Supported, 6 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03 (E-06, E-13 via A-09), A-06 (B-02), A-09 (E-13)
- Registry changes made in this phase: none
