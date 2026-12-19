# Review of "Quantized resistance limitations for graphene p-n junction devices"

| | |
|---|---|
| Paper | arXiv:2611.18318v1 |
| Notices on the paper | none found (arXiv abstract page opened 2026-12-19; no ancillary files) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high (Phases 0–6); Phase 7 ran in a fresh sub-agent of the same model, effort: none exposed |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper builds a Landauer-Büttiker (LB) solver that enumerates the quantized resistances (q·R_H) obtainable from epitaxial-graphene p-n junction devices of rectangular, Corbino and triangular layout, shows plateaus measured on two small rectangular devices that match the ideal model to about 0.3–0.6% at high field, and compares the layouts by the Shannon entropy of the distribution of accessible values. The measured part holds, but it covers only rectangular devices; the abstract's statement that the solver is validated for all three topologies is wider than that. The main finding, that rectangular checkerboards maximise "topological complexity" while Corbino geometries are "highly constrained", follows the number of boundary contacts of the grids chosen and not the topology: the paper's own Supplement shows Corbino rings with eight sectors equal or exceed the 4 × 4 rectangle at the same number of contacts, while a 3 × 5 rectangle (same contact count) is richer than any Corbino ring tested, so the order at equal contacts depends on the grid shape. The most important reason is that comparison at unequal contact count.

**In plain language.** The authors compute which fractions of a standard resistance a patterned graphene chip could produce, and measured a few of them on two small chips. Those measurements agree with the calculation. They then claim that one chip layout (a chequerboard) offers many more usable values than a ring layout. But their own extra plots show that the chequerboard simply had more contacts in the comparison; with equal numbers of contacts the ring does as well as or better than the square chequerboard, and the result depends on the shape of the chequerboard chosen. The paper also gives its entropy numbers in a different unit from the one in its equation, which does not change any ranking.

## 2. What the paper establishes

- Standard integer quantum Hall plateaus near ±12.9 kΩ in single p- and n-regions (A-02), and an ideal equilibrated-edge LB model that is standard and well defined (B-01). I reproduced the model's 2 × 2 results independently, including the number of distinct fractions (3 for ≤ 3 terminals, 7 for ≤ 4), which match the Supplementary panels.
- Seven multi-terminal configurations on two rectangular devices reach plateaus at 20/9, 32/23, 18/35, 1, 4/9, 3/7 and 4/3 of R_H within about 1% at |B| ≳ 6 T (A-04, A-05, narrowed). Three traces on one chain and three nontrivial traces on one 2 × 2 grid are distinct data.
- The enumeration counts are internally consistent: the total configurations in ten panels equal an exact function of the number of boundary segments (B-02 check), and every value in Fig. 4 matches the corresponding Supplementary panel (C-02, C-03).
- For all grids computed, the largest q is about 7.2 R_H (C-08, narrowed). The motivation (D-05) is stated and ordinary.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The entropy "hierarchy" follows the number of contacts, not topology (C-04, C-06, C-07, D-03)

The compared grids differ in boundary contacts P: P = 8, 12, 16 for the Corbino 4×4, triangular L-4 and rectangular 4×4 of Fig. 4(a–c) (their configuration counts, 4,228, 27,522 and 97,960 at N = 4, equal Σ_t C(P,t)·w(t) with w = 2, 12, 50, 180, which I recomputed for ten panels), and P = 12, 21, 28 in Fig. 4(d–f). Entropy follows P. At matched P in the Supplement: at P = 12, N = 4 triangular L = 4 (236 fractions, S = 4.39) and Corbino 3×6 and 4×6 (188–196, 4.35–4.41) exceed rectangular 3×3 (114, 3.63) and 2×4 (36, 2.70); at P = 16, N = 4 Corbino with three or more rings (461–486 fractions, S = 5.03–5.08) exceeds rectangular 4×4 (471, 4.72) and 2×6 (105, 3.59) but not rectangular 3×5 (1131, 5.61); the same order holds at N = 3 (Corbino 3.69–3.75; 4×4 3.59; 3×5 4.37) and N = 5 (Corbino 3×8 6.22; 4×4 5.72; 3×5 6.67). Within the rectangular family at P = 16, N = 4, entropy ranges 3.59–5.61 with aspect ratio, a wider spread than between topologies. The authors could reply that rectangles can take the entropy-maximising shape and that this shape (3×5) beats every Corbino ring at P = 16; that is correct and is why the finding is a Major narrowing and not a refutation, but Fig. 4 compares a square 4×4 rectangle, a 4×4 Corbino ring and an L-4 triangle, and at P = 12 no rectangle in the Supplement reaches the values of the Corbino 3×6/4×6 or triangular L-4 grids. So "rectangular checkerboards maximize ... Corbino geometries exhibit highly constrained resistance availabilities" holds for the unmatched grids chosen (and for the best-shaped rectangle at P = 16), not as a property of topology (C-04, Partially Supported). The causal statements about azimuthal symmetry (C-06) and open boundaries (C-07) are untested and are undercut by the same panels (the richness of a rectangle depends on its shape). The conclusion's "operational boundaries for any ... standards" (D-03) rests on this comparison, on grids up to 7 × 7 and ≤ 6 terminals, on the ideal model, and on a bound on q known only for tested sizes. What would resolve it: Fig. 4 redone at matched P and N for several aspect ratios per topology, with the grid labels defined.

#### I-2: Validation is shown for rectangular devices only (A-07, A-08)

The abstract says the solver "was validated by cryogenic multi-terminal transport measurements and LTspice simulations" for "all three topologies". The measurements are a 1 × 8 chain and a 2 × 2 grid (Figs. 1–2); no Corbino or triangular device is shown, no LTspice output is shown anywhere (A-06), and the periodic-boundary and oblique-coordinate code paths that produce Fig. 4(a, c, d, f) are unchecked. The paper calls the measured devices a "baseline verification" (p. 2) and says the Corbino and triangular versions needed "minor Python code modifications" (p. 8), but shows no test of those modifications. Corbino devices were measured against LTspice in earlier work [21] (abstract read), not here. In addition, in the Fig. 2(f) inset the terminals as drawn give 1/2 R_H in my independent calculation, not the annotated 3/7 R_H (Q-3, low confidence on the drawing; the same terminal set with the bottom-right drain moved to the upper-right side gives 3/7 in the same calculation). What would resolve it: a measured Corbino and triangular device, or an independent second implementation compared on listed configurations, and a narrowed abstract.

## 4. Minor and cosmetic points

- A-01: "outperforms other encapsulation methods" is asserted without data or a specific reference.
- A-03: no current dependence or breakdown test, although the text says 1 µA "ensures" and "prevents". The abstract of [14] notes metrology devices must carry about 100 µA; operation at such currents is untested.
- A-04, A-05: "closely match" and "stable" are not quantified: no deviation, uncertainty or field window is given; the 2 × 2 traces overshoot the targets by up to 8% at 2–5 T.
- A-06: LTspice agreement is asserted; no output shown.
- B-02: "mathematically intractable" and "factorial scaling" are not what the counts show (polynomial in P for fixed N, and the authors enumerated them).
- B-03: the "searchable database" for reverse lookup is neither provided nor demonstrated; there is no data or code availability statement.
- B-04: the inputs behind the Fig. 3 values are not given; cannot be reproduced.
- C-01, C-02, C-03: Eq. 4 specifies log base 2, but the Supplement's 2 × 2 Corbino panel (28/32 split) reports S = 0.69, the natural-log value (0.997 in bits). The reported entropies seem to be in nats; bits would be 1.44 times larger (2.49 becomes 3.59). Ranking unaffected.
- C-05: rectangular against triangular is within the reading uncertainty at small grids and N ≤ 3 in Fig. 4(g).
- C-08: bound "within an order of magnitude" holds for all computed grids (max 7.2) but is not shown for larger ones; the triangular maximum grows with L.
- D-01, D-02: that pnJ nodes "eliminate" parasitic contact resistances and thermal EMFs, and reduce decadic deviations, has no calculation; the devices shown carry metallic contacts at every terminal.
- D-04: the suggested Penrose, Voronoi and polygon tilings are not calculated and appear to conflict with the paper's own rule that an even number of tiles meets at each vertex (p. 7); the vertex statistics of Penrose tilings are recollection, unverified.
- Cosmetic: reference 2 lacks its first author's initial; the Supplement's density "1010 cm-2" has lost its superscript; the Fig. 4 grid labels ("4×4 Corbino") are undefined.

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

Records were checked for all 30 references (29 by automated lookup, one by hand; all match). Opened in full: [13] (supports the equilibrated-edge picture, A-07/B-01). Abstract only (publisher pages refused): [19], [20], [21], [14], [30]; [20] and [21] support the statement that earlier checkerboard and Corbino devices were compared with LTspice, which means the paper's measured validation for rectangular devices repeats prior work and its Corbino validation exists only there. Not read: [18], the source of Eq. 1 and of the Fig. 1(d) predictions (metadata only; unverified). The remaining references are background.

## 7. Methods

Quantum Hall measurements are plausible and consistent with the model but lack uncertainties, a measurement scheme and a current dependence. The LB solver is a standard model that I reimplemented independently for the 2 × 2 grid, and the enumeration is internally consistent; its Corbino and triangular code paths are not validated. The entropy analysis has an undefined enumeration, an unstated log base that differs from Eq. 4, and compares grids with unequal numbers of contacts. Figure 4 is consistent with the Supplement. No code or data are provided.

## 8. What would settle the open questions

1. Fig. 4 redone at matched boundary-contact count P and terminal number N, with several aspect ratios per topology, and the grid labels defined (settles I-1; smallest set to resolve the entropy conclusions).
2. One measured Corbino and one measured triangular device, or an independent second implementation compared on listed configurations, with the LTspice outputs (settles I-2).
3. Plateau values with uncertainties, field window, and current dependence for the devices shown.
4. The log base used, the enumeration rule, and release of code and configuration list.
5. A worked reverse lookup for a decadic target, and a star-mesh example for D-01/D-02.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-07: agreement "confirms" the LB solver without correction factors | established in part |
| A-08: solver validated for all three topologies by measurements and LTspice | established in part |
| C-04: rectangular maximises complexity, Corbino constrained | established in part |
| D-03: evaluation "defines the operational boundaries for any" pnJ standards | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | functionalization outperforms other encapsulation | 2 | Unsupported | Minor | Medium |
| A-02 | integer plateaus in single regions | 1 | Supported | none | Medium |
| A-03 | 1 µA prevents breakdown | 1 | Unsupported | Minor | Medium |
| A-04 | chain plateaus match 20/9, 32/23, 18/35 | 1 | Partially Supported | Minor | Medium |
| A-05 | 2 × 2 plateaus stable | 1 | Partially Supported | Minor | Medium |
| A-06 | LTspice confirms Fig. 1(d) | 1 | Unsupported | Minor | Medium |
| A-07 | agreement confirms the solver | 2 | Partially Supported | Major | Medium |
| A-08 | solver validated for all three topologies | 2 | Partially Supported | Major | High |
| B-01 | ideal equilibrated-edge LB model | 1 | Supported | none | High |
| B-02 | reverse engineering "mathematically intractable" | 1 | Partially Supported | Minor | High |
| B-03 | searchable database for lookup | 2 | Unsupported | Minor | Medium |
| B-04 | Corbino/triangular example CERs | 1 | Cannot Evaluate | Minor | Medium |
| C-01 | entropy as a measure of complexity | 1 | Partially Supported | Minor | High |
| C-02 | Corbino 4×4: 21 fractions, 2.49 | 1 | Partially Supported | Minor | High |
| C-03 | rectangular 4×4: 471 fractions, 4.72 | 1 | Partially Supported | Minor | High |
| C-04 | rectangular maximises, Corbino constrained | 2 | Partially Supported | Major | High |
| C-05 | progression maintained at larger grids | 1 | Partially Supported | Minor | Medium |
| C-06 | Corbino symmetry causes constraint | 2 | Unsupported | Major | High |
| C-07 | open boundaries minimise degeneracy | 2 | Unsupported | Major | High |
| C-08 | q bounded within an order of magnitude | 2 | Partially Supported | Minor | High |
| D-01 | pnJ nodes eliminate parasitics | 2 | Unsupported | Minor | Medium |
| D-02 | reduces decadic deviations | 2 | Unsupported | Minor | Medium |
| D-03 | defines operational boundaries for any standard | 2 | Partially Supported | Major | High |
| D-04 | Penrose/Voronoi tilings raise entropy | 1 | Unsupported | Minor | Medium |
| D-05 | high-resistance standards need values beyond R_H | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Williams, DiCarlo, Marcus, Science 317, 638 (2007), arXiv:0704.3487 | full_text | confirmed |
| C-003 | Ortolano, Callegaro, Meas. Sci. Technol. 26, 085018 (2015) | abstract | confirmed |
| C-004 | Patel et al., AIP Adv. 10, 025112 (2020) | abstract | confirmed |
| C-005 | Patel et al., J. Phys. D 53, 345302 (2020) | abstract | confirmed |
| C-006 | Liu et al., AIP Adv. 10, 035205 (2020) | abstract | confirmed |
| C-007 | Liu et al., J. Phys. D 53, 275301 (2020) | abstract | confirmed |
| C-008 | Rigosi et al., Physica B 582, 411971 (2020) | metadata | unverified |

## Appendix C: Limits of this review

- Reference [18] (the source of Eq. 1) and the full texts of [14], [19]–[21] and [30] could not be read (publisher pages refused the session's network proxy, HTTP 403); only Crossref abstracts were read. Statements resting on [18] (A-04 prediction, D-01) are unverified.
- Supplementary Material is image-only; values were read from plots and insets (insets are legible text; values read off axes carry the stated reading uncertainty). No code, LTspice files, raw data or configuration lists were available, so the paper's solver could not be rerun; my checks use my own implementation of the model from the Supplement's description.
- The mapping from panel names to the number of boundary segments P is inferred from configuration counts (exact for ten panels) and from the Supplement's formula for rectangular grids; it is not stated in the paper.
- The Penrose/Voronoi vertex statistics are recollection and were not opened.
- No outside source was opened for the claim that metrology typically needs MΩ-range calibrations beyond what the paper's own introduction says.
