# Phase 3: Scrutiny, Group A: Samples, preparation and microstructure

Claims with two-digit ids (C-05) are claims; three-digit ids (C-003) are citations in `citations.json`. Checklist items P-n are in `01_checklist_and_references.md`.

### A-01: Compositions studied

**Check.** The abstract lists x = 3, 5, 15, 20 and omits 10; Sec. II.I lists 3, 5, 10, 15, 20; the Conclusion lists 3, 5, 15, 20. Only two samples are reported (Table 1: Cu10wt%Nb-10-01, Cu20wt%Nb-11-02). No data are shown for x = 3, 5 or 15.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1; paper: Sec. II.I, "we will only discuss our results"
- **Would settle it:** Data (or a statement that none exist) for the other compositions, and a consistent list of compositions.

### A-02: Nanometric Nb precipitates

**Claim (verbatim).** "nanometric Nb precipitates forming a three-dimensional array of Josephson junctions (3D-JJ) in a normal Cu matrix" (Title; Abstract; Sec. I (last paragraph))

**Internal evidence.** No SEM image or histogram is in the PDF; the captions say "Shown in Ref. [18]", a fuel-cell paper. The sizes given disagree: captions on pp. 4-6 say the grains are smaller than 1 µm; Sec. II.I gives a mean grain diameter D_m > 2.2 µm and a grain spacing d_m of 1.2 µm; the Conclusion gives ⟨D_m⟩ ≈ 1.0475 µm. Even the smallest value is of micrometre size, which is not nanometric in the usual sense (below about 100 nm).

**Literature.** [16] is the cited source of the micrographs; the record found is an SSRN preprint with the same title (metadata only, C-014). Its content was not reached.

**Alternatives.** The grains may be sub-micrometre in places (the captions) and the word "nano" may be used loosely; nothing in the paper settles this, since the images are absent and the sizes disagree.

**Standard practice.** A size distribution from many grains with the imaging conditions stated (P-37, P-38); neither is given. (checklist: P-37, P-38, P-16)

**Strongest reading.** The paper describes Nb grains of order 1 µm or larger in Cu. That is not shown in this paper either.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II.I micro-structural results, D_m > 2.2 µm; paper: Conclusion, ⟨D_m⟩ ≈ 1.0475 µm
- **Would settle it:** The SEM images and grain-size histogram of the measured strips, with a stated definition of grain size.

### A-03: Reproducible preparation route

**Claim (verbatim).** "We developed a simple, robust and completely reproducible route to prepare a set of very good granular superconducting properties of the system samples" (Conclusion (Sec. IV))

**Internal evidence.** More than 50 samples are said to have been prepared and said to be of "very good granular quality", but only two are shown, one per composition, and no measure of quality, yield or spread is given. The anneal time differs between Sec. II.I (1-2 h) and the Conclusion (48 h) (A-09), and the paper reports an uncontrolled "cocoon effect" that moves Nb to the surface (A-04). Both bear on reproducibility.

**Literature.** No outside literature is needed; the point is internal.

**Alternatives.** Not applicable: the claim is about the preparation, and the evidence needed is replicate samples.

**Standard practice.** Number of samples made, measured and showing the effect, with independent preparations and the spread between them (P-44 to P-46). (checklist: P-44, P-45, P-46, P-20)

**Strongest reading.** A route exists that produced two samples with Nb-rich grains in Cu. Reproducibility is not shown.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 1 caption; paper: Conclusion vs Sec. II.I (anneal time)
- **Would settle it:** A table of all samples made with composition, treatment, and whether each shows the two-step transition and the Ic(H) features.

### A-04: Cocoon effect (Nb migration to the surface)

**Check.** The evidence is a photograph and SEM images that are not in the PDF, and a separate report [16] whose journal version was not found (an SSRN preprint with the same title exists, C-014; contents not reached). The effect matters for what the measured strips contain: if Nb collects at the surface, the nominal 10 and 20 wt% need not describe the strips, and no composition measurement is given.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.I, evidence only in Ref. [16]/[18]; C-014
- **Would settle it:** The images and a composition map (EDX or similar) of the cross-section of the measured strips.

### A-05: Cooling rate of about 2800 K/s

**Check.** The derivation is not shown. Eq. 3 is written as a ratio of temperature differences to lengths, which has units of K per length and not K/s, and the result is quoted in K/s. The thermal conductivity of Cu is given as 3.8 J/cm² °C, which is not a conductivity unit, and σ is called the Wien constant. The number cannot be checked.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 1-3, units
- **Would settle it:** The full derivation with inputs (geometry, emissivity, contact area, time).

### A-06: Regular spacing of the Nb grains

**Claim (verbatim).** "there is a very good regularity in the spacing between the grains of Nb in the Cu matrix" (Sec. II.I (after the annealing description))

**Internal evidence.** The statement rests on SEM images and statistics that are not in this paper. The "graphic of the 5 and 6" is not what Figs. 5 and 6 show (ac susceptibility). Backscattered-electron images from a polished surface cover a small area; how many grains were measured is not stated. A grain spacing that is "regular" would need a spacing distribution.

**Literature.** [16] is the cited source and was not reached beyond its record (C-014); [18] is a fuel-cell paper (C-012) and cannot contain the images.

**Alternatives.** A spacing that is regular in the imaged section may differ in the interior or in the strips measured, given the Nb enrichment at the surface (A-04).

**Standard practice.** Micrographs with scale bars, grain counts and a spacing distribution (P-37); none are available here. (checklist: P-37, P-38, P-18)

**Strongest reading.** Nothing can be said from the material supplied.

- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II.I captions "Shown in Ref. [18]"
- **Would settle it:** SEM images with scale bars and the grain-spacing histogram for the measured strips.

### A-07: Quoted grain size, spacing and density

**Claim (verbatim).** "Through our analysis we obtainedthe following microstructural results found in the graph of Ref. [16]" (Sec. II.I (list of three bullets); Conclusion)

**Internal evidence.** The three values cannot all describe one structure. A density of 1.785 grains/µm² gives 0.56 µm² per grain, so a mean diameter above 2.2 µm (area above 3.8 µm²) cannot be reconciled with it; a hexagonally packed array at that density has centre spacing of about 0.8 µm, not 1.2 µm plus a diameter above 2.2 µm. The Conclusion then gives ⟨D_m⟩ ≈ 1.0475 µm, a different value and one that comes from the flux-quantum estimate (Eq. 62) and not from images. The inequality signs and the symbols are garbled in the text.

**Literature.** None needed.

**Alternatives.** The density might be a different quantity (for example a number per area of a different cut), but the text defines it as the mean grain density in the matrix.

**Standard practice.** One set of grain statistics with the definitions of d_m and D_m (P-16, P-37). (checklist: P-16, P-17, P-37)

**Strongest reading.** Some grains of about a micrometre in a Cu matrix; the three numbers as given are inconsistent.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II.I bullets (D_m > 2.2 µm and 1.785 grain/µm²); paper: Conclusion ⟨D_m⟩ ≈ 1.0475 µm
- **Would settle it:** The raw image statistics: grain areas, centre-to-centre distances, and the definition of d_m.

### A-08: Faster cooling gives a better grain distribution

**Check.** No comparison of samples made at different cooling rates is shown. The cited papers [14], [24]-[26] are on solidification and superconductivity of Cu-Nb alloys (records match; contents not read) and the paper does not say which of them gives the trend.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.I, no data shown
- **Would settle it:** Micrographs from samples made at two or more cooling rates.

### A-09: Anneal time and temperature

**Check.** Sec. II.I gives a hold of one to two hours at 1100 °C; the Conclusion gives 48 hours near 1100 °C (and 1083 °C). Both are above or at the quoted Cu melting point of 1083 °C, which would melt the Cu; the paper does not discuss this.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II.I vs Sec. IV
- **Would settle it:** The actual anneal schedule and atmosphere for each measured sample.

## Group A summary

- Verdicts: 0 Supported, 1 Partially Supported, 4 Unsupported, 2 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: A-06, A-07
- Registry changes made in this phase: none
