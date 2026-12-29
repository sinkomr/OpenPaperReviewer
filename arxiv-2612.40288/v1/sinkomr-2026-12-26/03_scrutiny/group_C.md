# Phase 3: Group C, Stacking order (4D-STEM)

### C-01: host ordered, V on three sites

**Check.** Fig. 2b and S3 show a regular host and V columns on A, B and C sites. Ref. 20 [C-002] reports AB order interrupted by ABC sequences.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b, S3; C-002
- **Summary:** Images show it, and ref. 20 reports the same.

### C-02: coexisting domains throughout crystal

**Claim (verbatim).** "we find coexisting AB and ABC stacking domains present throughout the crystal" (Introduction, p. 2)

**Internal evidence.** Both stackings appear in all three lamellae, over depths of tens to hundreds of nanometres.

**Literature.** Coexistence is reported in refs. 20 and 21 [C-002, C-003].

**Alternatives.** Faults concentrated near the surface, or different elsewhere in the crystal.

**Standard practice.** Bulk diffraction of the crystal used.

**Strongest reading.** Both stackings are present in all three sampled near-surface regions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2, S5
- **Would settle it:** Single-crystal x-ray diffraction of this crystal.
- **Summary:** Three near-surface lamellae do not sample a whole crystal.

### C-03: EWPC quantifies stacking fractions

**Claim (verbatim).** "This analysis enables us to quantify the relative contributions of the stacking registries and thereby map their spatial variation across the three MOKE regions." (Results, p. 4; SI 3.2)

**Internal evidence.** Each map is thresholded separately by Otsu's method, and pixels with both or neither stacking occur, and Figs. 2f and S5d show two fractions adding to 100 % (normalization not stated). Two-layer fractions are about 37, 55, 71 % (Fig. 2f) and 49, 58, 62 % (S5d). Spot I moves by 12 points and III by 9 between the two fields of view, against a total I-to-III spread of 34 and 13 points. No uncertainty, threshold test or known-structure calibration is given.

**Literature.** EWPC is an established transform [C-008]; that work concerns strain mapping, not stacking fractions.

**Alternatives.** Thickness, bending or overlap of the two peak families (cross-talk the SI mentions) shifting the Otsu cut.

**Standard practice.** Threshold variation, a simulated mixed stack as a check, more than one lamella per spot (P-8, P-13).

**Strongest reading.** The maps order the three lamellae by two-layer content, I < II < III; the percentages are not established to better than about 10 points.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI 3.2, Figs. 2f, S5d; C-008
- **Would settle it:** Fractions against threshold, and layer-by-layer counts from HAADF images.
- **Summary:** The fractions depend on field of view and on thresholds that are not tested.

### C-04: hotspot III has longer coherent two-layer domains

**Claim (verbatim).** "the hotspot (III) is dominated by two-layer stacking domains, which maintain coherent vertical registries over longer length scales compared to the weakspot (I)." (Results, p. 4; Fig. 2d,e)

**Internal evidence.** Fig. 2e is mostly two-layer in the upper 60 nm and Fig. 2d mostly three-layer. No run-length distribution is given. In the wide-field S5, III is 62 % two-layer against 49 % for I.

**Literature.** No outside check needed.

**Alternatives.** Choice of the displayed field.

**Standard practice.** Domain-length statistics.

**Strongest reading.** The displayed field of III has more two-layer area than that of I.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2d,e, S5
- **Would settle it:** Run-length histograms for each lamella.
- **Summary:** Two-layer dominance is visible; the domain length is not measured.

### C-05: MOKE increases with two-layer fraction

**Check.** As an ordering of the three measured spots this holds: |N − S| ≈ 0.1, 0.55, 2.2e-5 rad and two-layer fraction rises in both Fig. 2f and S5d. It is a statement about three points, not a law (see C-06).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2f, S5d
- **Summary:** The ordering I < II < III holds for both quantities in both fields of view.

### C-06: MOKE strength scales with fraction

**Claim (verbatim).** "The strength of the polar MOKE signal scales with the proportion of two-layer stacking in V1/3NbS2, establishing a clear correspondence between stacking registry and magneto-optical response." (Results, p. 5; Fig. 2f)

**Internal evidence.** The signal ratio I:II:III is about 1:5:22 while the two-layer fraction is 37:55:71 %, or 49:58:62 % over wider fields. In the latter a 4-point change from II to III goes with a fourfold signal change, so no proportionality exists. With three points, a monotonic order in either direction arises by chance one time in three. |N − S| at 8 K is a difference of temperature-modulated signals, proportional to dθK/dT times a local temperature swing that is not measured; with onset temperatures differing between spots, it need not order like θK.

**Literature.** Refs. 20 and 21 [C-002, C-003] report that AHE is absent or changes channel in ABC material, which makes a link to two-layer content physically reasonable.

**Alternatives.** Differences in V content, local heating, domain population inside the laser spot, or optical constants; none measured.

**Standard practice.** Many more spots, blind to the MOKE value, and a static Kerr value (P-13, P-15).

**Strongest reading.** Among three spots, the one with most two-layer stacking has the largest T-modulated signal.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2f, S5d, 1e–g
- **Would settle it:** Stacking fraction at ten or more spots spanning the signal range, against static θK.
- **Summary:** Three spots give a rank order, not a scaling; the plotted quantity is a temperature derivative.

### C-07: only two-layer contributes to sigma_xy

**Check.** Ref. 21 [C-003] gives σyz for ABC and ref. 20 [C-002] no anomalous Hall effect in ABC crystals. Ref. 19 [C-001] studies AB-stacked crystals and does not compare the two stackings, so refs. 20 or 21 should be cited here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002; C-003
- **Summary:** Refs. 20 and 21 support the expectation; ref. 19, the one cited, only partly.

## Group C summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-06
- Registry changes made in this phase: none
