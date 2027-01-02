# Group B: Crystal structure

### B-01: Layer spacing grows with cation size

**Claim (verbatim).** "The expansion in the interlayer distance is directly correlated with the size of the intercalating cation" (p3, Fig. 3)

**Internal evidence.** Table S1 values equal b/2 of every listed cell (recomputed: 7.41, 8.08, 8.63, 8.92, 9.26 Å).

**Literature.** Consistent with the Li cell of C-001 (b = 14.83 Å).

**Alternatives.** Water or solvent co-intercalation also expands layers; Fig. 9 shows water raises the spacing to 10.9 Å, far from the dry values, so the dry values are distinct.

**Standard practice.** Na is a partial, two-phase product and Li/Na compositions are not analysed; the monotonic trend for K, Rb, Cs does not depend on them. The paper calls the reflection (002); with b as the stacking axis it is (020) in the monoclinic cell.

**Strongest reading.** Spacing increases monotonically with ionic radius.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S1, Table 1
- **Summary:** Spacings rise monotonically Li to Cs and reproduce b/2.

### B-02: Structures of the K, Rb, Cs phases

**Claim (verbatim).** "The crystal structures of A0.5WTe2 compounds with A = K, Rb, Cs were solved from PXRD using EXPO2014,87 and refined by Rietveld methods" (p3-4, Table 1)

**Internal evidence.** I recomputed all distances from Tables S2-S4 and the Table 1 cells: W-W (e.g. Rb 2.794, 2.850, 3.146 Å), W-Te and the short A-Te ranges reproduce Table 2, and the minimum Te-Te distance (3.41-3.50 Å) is reasonable. Fits in Figs 4, S4, S5 show flat difference curves with Rwp 3.8-5.0 %.

**Literature.** Toby (C-007) advises judging fits graphically; the plots pass. The Li cell analogue matches C-001.

**Alternatives.** A smaller disordered cell also fits (a = 3.69 Å); the paper shows the weaker reflections require the doubled cell (Fig. S3; the volumes 412 and 825 Å3 are consistent with the stated transformation).

**Standard practice.** CIFs are deposited at CCDC (not opened in this review). Uncertainties and displacement-parameter units are handled in B-09.

**Strongest reading.** The P21/m models with the listed cells and coordinates describe the powder data.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 1, Tables S2-S4 (distances recomputed)
- **Summary:** Recomputed distances from the coordinates reproduce Table 2.

### B-03: Li phase cell agrees with Muscher

**Check.** Muscher et al. Table 1 gives 7.28(4), 14.83(9), 7.23(4) Å, β = 119.3(5)° [C-001]; agreement holds. The main text and the Fig. S6 caption quote different Li values (7.2813/14.8109 vs 7.28855/14.8297), a difference larger than the quoted esds, and "refines" here is a Le Bail profile fit only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001; paper: Fig. S6
- **Summary:** Matches Muscher Table 1 within its uncertainties.

### B-04: Muscher lacked a fully refined structure

**Claim (verbatim).** "Consistent with Muscher’s et al. observations – despite their lack of a fully refined structure" (p4)

**Internal evidence.** Used to frame the present structures as more complete.

**Literature.** The accepted manuscript reports Rietveld refinement to determine atom positions, excluding Li, plus single-crystal cell determination and DFT [C-001].

**Alternatives.** None.

**Standard practice.** State precisely that the Li positions were not refined.

**Strongest reading.** Li positions were not refined from X-ray data in that work; W/Te positions were.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** Wording that says which atoms were not refined.
- **Summary:** Muscher did Rietveld-refine W and Te positions; only Li was excluded.

### B-05: Layers preserved and shifted

**Check.** The refined coordinates keep W octahedrally surrounded by Te within W-Te 2.66-2.90 Å, and Fig. 5 shows a changed stacking; a similar layer slide is reported for the Li phase [C-001]. No quantitative shift vector is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, Tables S2-S4; C-001
- **Summary:** Refined models show intact layers in a new stacking, as reported for Li.

### B-06: Chains aligned along b

**Check.** The sentence says the layer shift along [10-1] lines up the chains along b, the stacking axis. Applying the P21/m operations to Tables S2-S4 bears this out: the mirror at y = 1/4 puts every W atom of one layer exactly above a W atom of the next (same x and z), so chains of adjacent layers are stacked along b. Each chain itself runs in the ac plane (W-W bonds have b components of at most 0.25 Å). "Registry of the chains along b" would be clearer wording.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p4, Fig. 5, Tables S2-S4 (symmetry applied)
- **Summary:** Chains of adjacent layers sit exactly above one another along the stacking axis b.

### B-07: Honeycomb arrangement of alkali ions

**Check.** Recomputed Rb···Rb distances (3.792, 3.926, 5.140 Å) match the quoted 3.7917(7)-5.140(1) Å, and the ordered model has full occupancy.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6, Table S3
- **Summary:** Coordinates give Rb-Rb 3.792, 3.926, 5.14 Å as stated.

### B-08: Both alkali sites eight-coordinate

**Claim (verbatim).** "The two crystallographically distinct alkali-metal positions exhibit distorted cubic coordination (CN = 8) environment" (p5, Fig. 7)

**Internal evidence.** From Table S3 and the Table 1 cell: Rb1 has Te at 3.577 (x2), 3.656 (x2), 3.672 (x2), 4.122 (x2) Å, so CN 8 with the stated 4.122 Å maximum. Rb2 has Te at 3.556, 3.584, 3.669 (each x2), and the next at 4.661 Å, so CN 6 under any cutoff below 4.66 Å. The same pattern holds for K (one site 6, one 8) and Cs (3.71-3.82 Å x6, then 4.70 Å vs 4.25 Å).

**Literature.** Not needed.

**Alternatives.** A typo in a coordinate could give the same mismatch; Table 2's distances nevertheless reproduce from these coordinates.

**Standard practice.** Coordination numbers should follow from a stated cutoff.

**Strongest reading.** One alkali site is distorted eight-coordinate; the other is six-coordinate.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S3 (recomputed)
- **Would settle it:** Correct the description, or state coordinates that give CN 8 for both sites.
- **Summary:** Rb2 has six Te within 3.67 Å; the next are at 4.66 Å.

### B-09: Refinement parameters as tabulated

**Claim (verbatim).** "All relevant crystallographic parameters are summarized in Table 1." (p4; Tables S2-S4)

**Internal evidence.** Table 1 gives cells and R factors. In Tables S2-S4, U(eq) is labelled pm2 but the values (0.018-0.037) are only sensible as Å2; K Te1 y is printed 0.076680(2) and x 0.582850(6), an esd near 6×10^-6 that PXRD cannot reach, while neighbouring W coordinates carry esds of 3×10^-4; identical U(eq) for all W (and all Te) indicates constraints that are not stated. Table 1 lists CCDC 2390030 for Rb.

**Literature.** Toby (C-007) discusses the limits of fit indicators.

**Alternatives.** Transcription errors in the tables.

**Standard practice.** State constraints, units and correctly scaled esds (or deposit CIFs).

**Strongest reading.** The cell and positions are usable; the printed precision and units are not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Tables S2-S4
- **Would settle it:** Check Tables S2-S4 against the deposited CIFs.
- **Summary:** Coordinate esds and displacement-parameter units are not credible as printed.

### B-10: Symmetry lowering to P21/m

**Check.** β ≈ 119° and the Rietveld fits support a monoclinic cell for K, Rb and Cs; Muscher finds a monoclinic cell on lithiation [C-001]. Zhu et al. report K-intercalated WTe2 keeping the Pmn21 cell [C-006], a different preparation and evidently a different product.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 1, Fig. S3; C-001
- **Summary:** Monoclinic cells with β ≈ 119° follow from the indexed patterns.

### B-11: Tungsten chain distortion

**Claim (verbatim).** "we note a distortion involving clustering of metal atoms when going to Rb0.5WTe2, with distances ranging be-tween 2.794(3) and 3.146(3) Å" (p5, Fig. 8, Table 2)

**Internal evidence.** Recomputed W-W distances match (2.794, 2.850, 3.146 Å; K 2.825/2.860/3.160; Cs 2.791/2.846/3.181) against 2.85 Å uniform in WTe2.

**Literature.** Muscher reports W4 clusters for the Li phase (2.75/3.10 Å) [C-001].

**Alternatives.** Powder data constrain W positions well since W scatters strongly; Te positions less so.

**Standard practice.** No further requirement.

**Strongest reading.** The chains are modulated into W4 units.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S3 (recomputed); C-001
- **Summary:** Distances reproduce and DFT on charged layers gives the same pattern.

### B-12: Distortion driven by added electrons

**Check.** Relaxing WTe2 in P21/m with -4 e per cell and no cations gives W-W 2.783-2.805 and 3.118 Å, versus 2.827-2.834 Å neutral (p8), which isolates charge from cation size. The claim is hedged ("likely").

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S11; C-001
- **Summary:** DFT on cation-free charged WTe2 reproduces the distortion.

### B-13: Cluster electron counting

**Claim (verbatim).** "This simplified assignment of cluster electrons will be corroborated by density functional theory in a following section." (p6)

**Internal evidence.** Counting is consistent: 4×2 d electrons plus 2 from Rb gives 10 per W4 unit.

**Literature.** CsNb4Cl11 and ReSe2 analogies are cited but not opened in this review.

**Alternatives.** Geometry change can follow from band filling without localised two-centre bonds.

**Standard practice.** A population or overlap analysis (e.g. COHP, ELF) would test the assignment.

**Strongest reading.** DFT shows that added charge produces the distortion; it does not test which electrons sit in which bonds.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p6, p8
- **Would settle it:** Bond-order or COHP analysis of the relaxed charged structure.
- **Summary:** DFT reproduces the geometry but no bonding analysis tests the assignment.

## Group B summary

- Verdicts: 9 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
