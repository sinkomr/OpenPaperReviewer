# Review of "Direct imaging of vortex lattices across fractional fillings in two-dimensional Josephson junction arrays"

| | |
|---|---|
| Paper | arXiv:2611.12548, v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper images vortices in square Au-Nb Josephson junction arrays with a scanning SQUID and reports ordered vortex lattices from f = 1/8 to 1/2, two coexisting motifs at f = 1/4, and different responses of the 1/2 and 1/3 states to small changes in filling. The central observations hold for most fillings: single-plaquette vortices are resolved, the structure factors match the expected lattices from 1/5 to 1/2 (apart from the mixed state at 1/4), both 1/4 motifs are present, and checkerboard point defects contrast clearly with domain walls near 1/3. The most important problem is that Fig. 2(d), labelled device S2, is the same image as Fig. S6(b), labelled device S1. In addition, the f = 1/8 image shows the assigned square lattice only in part, and its structure factor does not retain that lattice's peak pattern, although the paper says the experimental maps do.

**In plain language.** The researchers photographed tiny magnetic whirlpools arranging themselves into patterns on a chip. Most of the patterns are convincingly shown. One picture appears twice under two different chip names, so at least one label is wrong. The most dilute pattern is considerably more jumbled than the single arrangement assigned to it.

## 2. What the paper establishes

- Individual vortices are resolved plaquette by plaquette (A-06), and the transport oscillation period matches the array geometry (A-02, A-03).
- Near-single-domain lattices at 1/3, 2/5 and 1/2 (B-02), and Bragg-peak patterns matching the ideal lattices at 1/5, 3/10, 3/8 and 3/7 (B-03). The drawn unit cells have the lowest XY energy the review could find (B-05).
- Both a 4×4 and a 2×4 motif at f = 1/4 (C-01, C-07), with equal XY energies, reproduced independently (C-04). A weak anisotropy favours one 2×4 orientation (C-06), and the images show nearly all 2×4 patches in one orientation, which supports that suggestion.
- The checkerboard stays intact around isolated defects (D-01), while 1/3 breaks into domains (D-03). Together with the 1/4 mixture this shows how filling affects order (E-02).
- Some ordered states have no distinct feature in the transport curves shown (B-07).
- Methods done well: the comparison of imaging protocols (Fig. S4), a fixed analysis window for all fillings, and explicit definitions of S(q), η and the template score.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: One image carries two device labels (A-07)

Fig. 2(d) is captioned as device S2. Fig. S6(b) is captioned as device S1. They show the same scan, down to a short horizontal streak. The two devices have different lattice constants and junctions, so one label is wrong. The paper therefore does not show which device recorded Fig. 2(d), or that f = 1/4 was imaged in S2. The same scan is also counted twice in the area-fraction average (C-02). The f = 1/4 coexistence itself survives, because three other S1 images show it (C-01). A panel-by-panel list of device and cool-down would resolve this.

![Fig. 2(d) beside Fig. S6(b)](figures/fig2d_vs_figS6b.png)

*Left: Fig. 2(d), labelled S2. Right: Fig. S6(b), labelled S1. Compare the pale patches at top, the dark spots at lower left and the short streak near the bottom. From Figs. 2 and S6 of Li et al., arXiv:2611.12548v1; CC BY 4.0; panels cropped, rescaled and placed side by side.*

#### I-2: The f = 1/8 state matches the assigned lattice only in part (B-01, B-04)

The experimental structure factor in Fig. S9(a) is a broken ring with split peaks and has no peaks at (±1,0) and (0,±1), only weaker weight beside them, although Sec. S7 says the experimental maps retain the ideal patterns. The image has the right vortex density and patches of the assigned square cell, mainly in its lower rows. The same section attributes extra peaks to disorder, but the missing ones leave the statement and the single-lattice assignment unsupported for the image as a whole. The review finds a second lattice, with vectors (3,1) and (-2,2), degenerate with the square one in the XY model (-1.568723 EJ per site for both), and both neighbour types occur in the image. That a mixture of the two explains the ring is a hypothesis. The hierarchy claim therefore holds as lattices from 1/5 to 1/2 and short-range order at 1/8. Template matching against both lattices would settle it.

## 4. Minor and cosmetic points

- The text says the 1/8, 1/5, 3/10, 3/8 and 3/7 states typically form domains with broadened peaks, and that this likely weakens their transport signatures. Domains or disorder are seen at 1/8, 1/5, 3/8 and in typical 3/7 cycles, but the one 3/10 image is well ordered (B-08); no broadened peaks are shown at 1/5, 3/10 or 3/7 (B-09); and the link to transport is not tested (B-10). The sentences are hedged and no headline claim rests on them.
- Fig. 3(g) has no imaging points at 1/8, 3/10 or 3/8 (B-06), and the field calibration behind f and δf is not described.
- Repeated cool-downs are shown for three fillings only and vary at two (A-05).
- The area fractions count one scan twice and leave ± undefined (C-02). Their insensitivity to the threshold is arithmetic above 0.86; at 0.83 the review's re-read fractions rise by 5-6 points (C-03).
- "Substantially suppressed" order near 1/2 at larger δf has no data behind it (D-02).
- The walls at δf = -0.007 separate equal stripe orientations and so are not herringbone walls (D-04).
- The Gaussian fit misses the wing points and σ has no uncertainty (D-05).
- The explanation of the 1/2 against 1/3 contrast is plausible but untested (E-01).
- Fig. S5(g-i) field maps are labelled mT; the values correspond to µT (A-08).
- The Fig. S7 2/5 image appears to be the Fig. S6(h) scan, under a title that speaks of additional states, with no device named.
- Runge and Pannetier, EPL 24, 737 (1993), imaged vortex configurations and walls in superconducting networks and is not cited [C-009].

## 6. References

Sources [12], [19], [23] support the current-driven reversal; [3], [33], [34] support their uses. [45] supports the herringbone excitations but not for every wall shown. [30] shows weaker resistance dips at 1/4 and 1/5 but not the link to multidomain order (supports in part). [42] supports the expulsion criterion, with the island width unstated. [2] was read as an abstract (supports in part). [6] and [7] could not be judged from their abstracts; no open copy was found. In particular the earlier work on the 1/4 degeneracy was not confirmed, though the degeneracy was reproduced.

## 7. Methods

- Imaging and protocol: sound; tip disturbance at 0.2 K and cool-down counts not reported.
- Field calibration: procedure and uncertainty missing.
- Image analysis: clearly defined; binarisation threshold missing.
- Sample and image accounting: one scan with two device labels.
- Theory: reproduced for the computed fillings; five fillings lack a stated calculation.
- Transport comparison: different temperature and, for line cuts, different device from most imaging.
- Data and code: on request only.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. State device, cool-down and field for every image panel, and correct Fig. 2(d) or S6(b).
2. Template-match f = 1/8 against both degenerate lattices.
3. Report domain statistics, peak widths and η per filling over repeated cool-downs.
4. Measure S1 dV/dI line cuts near the imaging temperature.
5. Deposit raw scans, occupancy maps and code, with the threshold rule and zero-field procedure.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-06: individual vortices resolved | established |
| B-01: hierarchy imaged from 1/8 to 1/2 | established in part |
| B-07: some ordered states lack transport signatures | established |
| C-01: 4×4 and 2×4 orders coexist at 1/4 | established |
| C-04: the two motifs are degenerate in the XY model | established |
| D-01: checkerboard survives isolated defects | established |
| D-03: 1/3 staircase fragments into domains | established |
| E-02: results show what shapes coherence | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Prior imaging is limited | 1 | Supported | none | Medium |
| A-02 | Oscillation period | 1 | Supported | none | High |
| A-03 | Minima turn into maxima with current | 1 | Supported | none | High |
| A-04 | Flux trapping in islands negligible | 1 | Supported | none | Medium |
| A-05 | Protocol reproducibly yields configurations | 2 | Partially Supported | Minor | High |
| A-06 | Individual vortices resolved | 1 | Supported | none | High |
| A-07 | Fig. 2 images are from S2 and reproducible in S1 | 2 | Contradicted | Major | High |
| A-08 | Simulated field profiles | 1 | Partially Supported | Cosmetic | High |
| B-01 | Hierarchy from 1/8 to 1/2 imaged | 2 | Partially Supported | Major | Medium |
| B-02 | Single-domain states at 1/3, 2/5, 1/2 | 1 | Supported | none | High |
| B-03 | S(q) matches ideal at 1/5, 3/10, 3/8, 3/7 | 2 | Supported | none | High |
| B-04 | S(q) at 1/8 matches ideal | 2 | Contradicted | Major | High |
| B-05 | Unit cells agree with theory | 2 | Supported | none | Medium |
| B-06 | Fillings follow f = Ba²/Φ0 | 2 | Partially Supported | Minor | High |
| B-07 | Some ordered states lack transport signatures | 2 | Supported | none | Medium |
| B-08 | Fragile states typically form multidomain structures | 2 | Partially Supported | Minor | Medium |
| B-09 | Broadened Bragg peaks near 1/5, 3/10, 3/7 | 2 | Unsupported | Minor | Medium |
| B-10 | Reduced coherence explains weak transport | 2 | Unsupported | Minor | Medium |
| B-11 | Broadened Bragg peaks near 1/8 and 3/8 | 2 | Supported | none | High |
| C-01 | 4×4 and 2×4 orders coexist | 2 | Supported | none | High |
| C-02 | Area fractions 33, 26, 41 % | 2 | Partially Supported | Minor | Medium |
| C-03 | Fractions insensitive to criteria | 1 | Partially Supported | Minor | High |
| C-04 | Equal XY energies | 1 | Supported | none | High |
| C-05 | Neither motif strongly favoured | 2 | Supported | none | Medium |
| C-06 | Anisotropy could favour 2×4 | 2 | Supported | none | High |
| C-07 | S(q) shows both wavevector sets | 2 | Supported | none | Medium |
| D-01 | Checkerboard survives isolated defects | 1 | Supported | none | High |
| D-02 | Order suppressed only at larger deviations | 1 | Unsupported | Minor | High |
| D-03 | 1/3 staircase breaks into domains | 2 | Supported | none | High |
| D-04 | Walls are herringbone-type | 2 | Partially Supported | Minor | Medium |
| D-05 | Gaussian width 0.012 | 2 | Partially Supported | Minor | High |
| E-01 | Defect types reflect symmetry and degeneracy | 2 | Partially Supported | Minor | Medium |
| E-02 | Results reveal what shapes coherence | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Teitel and Jayaprakash 1983 | abstract | confirmed |
| C-002 | Halsey 1985 | abstract | confirmed |
| C-003 | Kolahchi and Straley 1991 | abstract | unverified |
| C-004 | Straley and Barnett 1993 | abstract | unverified |
| C-005 | Wang et al. 2026 | full_text | confirmed |
| C-006 | Denniston and Tang 1998 | full_text | confirmed |
| C-007 | Vu et al. 1993 | abstract | confirmed |
| C-008 | Hallen et al. 1993 | abstract | confirmed |
| C-009 | Runge and Pannetier 1993 | abstract | confirmed |
| C-010 | Poccia et al. 2015 | full_text | confirmed |
| C-011 | Lankhorst et al. 2018 | full_text | confirmed |
| C-012 | Bøttcher et al. 2023 | full_text | confirmed |
| C-013 | Stan et al. 2004 | abstract | confirmed |
| C-014 | JCGM 100:2008 | full_text | confirmed |
| C-015 | Rossner and Yamada 2004 | abstract | removed |
| C-016 | Bik et al. 2016 | abstract | corrected |
| C-017 | Munafò et al. 2017 | full_text | confirmed |

## Appendix C: Limits of this review

- Occupancy maps were read from the figure images, not from data; counts and fractions are approximate.
- The image comparison covered panels in Figs. 2, 3, S6 and S7; the cropped panels of Figs. 4, S4 and S5 were not compared pixel by pixel.
- The XY search for lower-energy states is finite and does not prove ground states.
- [2], [3], [6], [7], [33], [34], [42] and Runge and Pannetier were read only as abstracts; no open copy was found for the paper's references among them.
- [6] and [7] (C-003, C-004) remain unverified. Of the checklist benchmarks, C-016 was read as an abstract and C-015 was dropped.
- Fig. S6(i-l) images of 3/7 were not analysed in reciprocal space.
- Most background references were not checked for content, and those without identifiers were not looked up.
