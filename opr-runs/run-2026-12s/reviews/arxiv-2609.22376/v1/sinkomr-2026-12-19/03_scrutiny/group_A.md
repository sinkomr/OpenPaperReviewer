# Group A: Data, simulation and the Rietveld reference

### A-01: Experimental patterns not used as labelled data

**Check.** The statement is repeated consistently in Sec. 2.2 (p. 4), Sec. 2.4 (p. 5) and Sec. 2.5 (p. 6), and Fig. 2 shows the experimental patterns entering only at stage 4. The labels are synthetic by construction (p. 3), so no experimental label exists to be used. The experimental mean patterns do shape the simulator ranges (A-02), which the paper discloses. The claim cannot be checked against code (the repository was not reachable), so it rests on the text.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** consistent across Sec. 2.2, 2.4, 2.5 and Fig. 2; no experimental labels exist

### A-02: Simulator ranges taken from the Rietveld refinements of the same samples

**Check.** Table 1 gives narrow ranges, for example LCO a = 2.815–2.820 Å (a 0.2 % window) and Al a = 4.045–4.065 Å, and the text says they were set from the mean-pattern refinements of the same two datasets (p. 7). So the simulator is tuned to these two specific samples. The claim as written (what was done) holds and is disclosed. Consequence for other claims: the experimental tests are within-sample, so they do not show that the network handles samples with other lattice parameters (see D-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Table 1 and the Sec. 3.1 text agree; tuning to the same samples is disclosed

### A-03: Weight fractions from the effective scale factor, Eq. (2)

**Check.** Eq. (2), w_i = m_i s_i V_i M_i / Σ_j m_j s_j V_j M_j, has the form of the standard Rietveld weight-fraction relation (scale factor × unit-cell mass × unit-cell volume, normalised), and the weights sum to 1 by construction. In Phase 7 the publisher abstract of Hill and Howard (C-011) was read; it states that the weight of a phase is proportional to the product of the scale factor, the unit-cell mass and the unit-cell volume, W_p = S_p (ZMV)_p / Σ_i S_i (ZMV)_i, which has the form of Eq. (2). Only the abstract of C-011 was read and the cited book [16] was not opened, so the confidence is Medium. The paper does not say how the experimental Rietveld scale factors were converted (A-07).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.2, Eq. (2); C-011
- **Summary:** Eq. (2) has the form of the standard Rietveld weight-fraction relation (Hill and Howard abstract read); the cited book [16] was not opened

### A-04: Pattern counts in the abstract

**Check.** The abstract says "ca. 10,000" SOFC and "ca. 20,000" battery patterns. Table 2 and Sec. 2.4 give 7,879 and 18,343 patterns inside the masks (reconstructions of 147 × 147 = 21,609 and 220 × 220 = 48,400 pixels). The SOFC figure is 21 % below "ca. 10,000" (7,879 / 10,000 = 0.79); the battery figure is 8 % below. The text of Sec. 3.2 repeats "ca. 10,000". The narrower statement that holds is 7,879 and 18,343. No conclusion depends on the rounding.

**Strongest reading.** The datasets hold 7,879 (SOFC) and 18,343 (battery) masked experimental patterns.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Abstract; Table 2, p. 9; Sec. 2.4, p. 5
- **Would settle it:** state the mask counts in the abstract
- **Summary:** masks hold 7,879 and 18,343 patterns, not about 10,000 and 20,000

### A-05: Rietveld fits of the mean patterns

**Check.** The R_wp values 13.6 % (SOFC) and 28.1 % (battery) are stated in the text (p. 7) and Fig. 4 shows the corresponding fits. In Fig. 4 (battery) the difference curve has its largest excursions at the two strongest peaks (about 2.05° and 4.65°, read from the page render). That the battery fit is poorer than the SOFC fit is visible. The numbers are as reported; what this means for the reference is dealt with in A-07.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** values stated in the text and consistent with the Fig. 4 fits

### A-06: Library split before mixture construction

**Check.** The claim holds for the pre-training pool as written: single-phase libraries were divided 80:20 before mixing (p. 5). The hardware set is described differently: "A separate calibration set of 20,000 simulated patterns" is "split into 16,000 training, 2,000 validation, and 2,000 test samples" (Fig. 2 caption; Sec. 2.5), and the text does not say that this split respects the library partition. If the 20,000 mixtures were built from one library and then split at the mixture level, test mixtures can share single-phase patterns with the mixtures used to fit the heads. Then the scores in Figs. 5 and 6 would be optimistic. The experimental maps are not affected. Without the code this cannot be settled.

**Strongest reading.** The pre-training pool and its held-out mixtures were built from separate library rows; for the hardware 16,000/2,000/2,000 split this is not stated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.2, p. 5; Sec. 2.5, p. 5–6; Fig. 2 caption
- **Would settle it:** the library row identifiers behind each of the 16,000/2,000/2,000 mixtures
- **Summary:** the split is stated for pre-training; for the hardware set it is not stated that it respects the partition

### A-07: Rietveld reference maps

**Claim (verbatim).** "The top row presents baseline weight fraction distributions derived from conventional non-linear least-squares Rietveld refinement" (Sec. 3.2, p. 9)

**Internal evidence.** The maps are shown (Figs. 7–9, top rows). Nothing in Sec. 2 or 3 describes how they were made: which parameters were refined per pixel, constraints, starting values, convergence criteria, how scale factors became weight fractions (Eq. (2) needs Z, M and V per phase), how the mask was defined, and the per-pixel R_wp or esd. Only the mean pattern refinement (Fig. 4, A-05) is reported, with R_wp of 28.1 % for the battery. These maps are the reference for every statement of agreement (D-02 to D-11). I checked that the plotted "relative error" is |HQNN − Rietveld| / Rietveld: the statistics recomputed from the first two rows agree with those of the third row to within 0.01 (extraction, section 3), so the reference enters as the denominator, which inflates relative error where the reference is small.

**Literature.** The round robin on quantitative phase analysis (C-008) reports "a great deal of variation" between the participating laboratories' results (obtained by several methods, Rietveld among them), and says that few details of how errors were derived were supplied and many participants gave no error at all; a Rietveld map without a described method or an uncertainty is therefore not an assessed reference. Only the abstract was read.

**Alternatives.** (i) A good reference: the maps look smooth and physical (Fig. 7), which suggests a sound refinement. (ii) A shared bias: the training ranges (A-02) and the reference come from the same structural models, so agreement partly reflects shared model assumptions, and neither is an independent measurement of the weight fractions. Nothing in the paper excludes either.

**Standard practice.** A per-pixel reference should come with its method, its parameter table and its uncertainty (P-24, P-4, P-9). None is given. The code repository (https://github.com/FindenLtd/hqnn-xrdct) and the data (zenodo) were not reachable from here, so what they contain is unknown.

**Strongest reading.** The paper shows maps labelled Rietveld that look physically sensible. Whether they are accurate enough to serve as the reference is not established by the paper.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.2 p. 9; Sec. 2 (no description); Figs. 7–9; C-008
- **Would settle it:** the per-pixel refinement protocol, a parameter table, and per-pixel esd for the weight-fraction maps
- **Summary:** the reference for every agreement claim has no described method or uncertainty

## Group A summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-02, A-05, A-07
- Registry changes made in this phase: none
- Phase 7: A-03 now rests on the Hill and Howard abstract (C-011) in place of recollection; the text on C-008 was narrowed to what its abstract says
