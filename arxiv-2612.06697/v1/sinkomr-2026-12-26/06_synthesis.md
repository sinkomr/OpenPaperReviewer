# Review of "Discovery of novel Ni-Based Layered Structure and its Derivatives"

| | |
|---|---|
| Paper | arXiv:2612.06697v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The supplementary material (Figs. S1-S8, Table S1) was not available.

## 1. Summary

The paper reports that replacing As by Sb in La2O2Ni5As3 gives orthorhombic La2O2Ni5Sb3, and that Cu substitution breaks this into two further layered phases, LaONi2-δCu2Sb2 and LaOCu2-δSb, with metallic resistivity and a 260 K anomaly in the first. The indexed diffraction patterns support the three cells and the phase separation, and resistivity supports metallic behaviour. The compositions and atomic positions are much less secure than the cells: δ is not given in the supplied files although the paper's EDS implies about 0.7 for the Ni-containing phase, refined positions are not shown, one quoted Ni-Sb distance (2.20 Å) is implausibly short, and two room-temperature lattice-parameter sets disagree. The claim of weak itinerant antiferromagnetic correlations is not established. No finding is Critical.

**In plain language.** The authors made three new layered materials containing nickel or copper and measured how X-rays scatter from them and how they conduct. The evidence that new layered structures formed is reasonably good. The exact recipe of two of them, some atom-to-atom distances and the magnetic interpretation still need support.

## 2. What the paper establishes

- Sb substitutes for As across the series (B-01), and the x = 0.33 and 0.67 compositions index as tetragonal (B-02).
- La2O2Ni5Sb3 has an orthorhombic cell at room temperature, shown by selective peak splitting and a whole-pattern fit (B-04).
- Cu substitution changes the lattice modestly below x = 0.4 (C-01) and then produces two further layered cells (C-02); one of them is obtained with no second phase seen in the fit (C-04).
- Three layered cells not found in earlier work by this review's searches (F-04), offered as candidates for further study (F-05).
- All three samples conduct metallically (E-01); LaONi2-δCu2Sb2 shows a change of slope near 260 K that fields up to 9 T do not remove (E-02).
- The La3Ni2O7 background (A-01), the 260 K value for the arsenide (A-04) and the nominal valence arithmetic (F-01) are correct.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Compositions of the two derivative phases are not determined (C-06, C-07)

The names carry δ, but no value is given in the supplied files (Table S1 may hold occupancies). From the EDS table of Fig. 3c, Ni/La = 19.74/15.17 = 1.30, Cu/La = 1.89, Sb/La = 1.84, so δ would be about 0.7. From Fig. 3d, Cu/La = 1.99, so δ is about 0, while Fig. 4c draws the Cu(2) site about half empty (δ near 0.5). The listed coordinates of LaOCu2-δSb put Cu(1) and Cu(2) 2.27 Å apart (computed by the review), which the paper does not discuss. The phases and cells stand; their formulas need measured compositions and refined occupancies.

#### I-2: Refined structure and bonding (D-01)

The coordinates given are called the initial model, yet the bond lengths discussed are exactly theirs, including Ni(2)-Sb(1) = 2.20 Å. That is 0.2 Å shorter than the Cu-As bond in the smaller-anion arsenide analogue [C-001] and 0.3 Å shorter than the Ni-Sb bond in the paper's own LaONi2-δCu2Sb2. A refined model should be chemically plausible [C-011]. Refined positions with uncertainties would resolve this.

#### I-3: Whether the distortion survives to 825 K (B-06)

At 825 K, Fig. 1c gives a − b = 0.008 ± 0.004 Å. The two data sets of the paper differ by 0.010 Å in a − b at room temperature, and the text says the peaks almost merge. The established statement is narrower: orthorhombic at room temperature, with the splitting shrinking on heating. A transition above 825 K is not excluded, nor is one somewhat below it.

#### I-4: Magnetic analysis (E-06, E-07)

1/χ is curved in all three panels of Fig. 4, no temperature-independent term is fitted, and the fit windows are not stated [C-012]. In panel a the 1/χ curve is not the reciprocal of the χ curve (at 300 K, about 3.0 × 10³ plotted against 5.3 × 10³ from χ). The per-Ni moment for LaONi2-δCu2Sb2 matches two Ni per formula unit, not the 1.3 that EDS implies. Cu in LaOCu2-δSb is nominally d10. A negative θ from such data does not show itinerant antiferromagnetic correlations.

## 4. Minor and cosmetic points

- The refinement gives a = 4.1979(1), b = 4.1688(2), c = 23.5516(9) Å; Fig. 1c at 300 K, from preliminary indexing, reads about 4.1815, 4.1632 and 23.483 Å, differences about 30 to 160 times the quoted errors. The text does not compare them. The orthorhombic cell stands (B-05).
- The text calls the LaOCu2-δSb sample a pure phase, but the refinement in Fig. 3b includes Cu2Sb; its weight fraction is needed (C-05).
- The abstract calls La2O2(Ni1-xCux)5Sb3 a known superconducting family; the known family is the arsenide (A-05).
- "As(1)-As(2)" 2.79 Å in an arsenic-free compound is the Sb-Sb distance (D-02).
- Fig. 2b plots LaOCu2-δSb at x = 1.0, where the text says only other phases remain (C-03).
- References [25]-[27] concern iron-based superconductors, not La3Ni2O7 (A-03); [11] is not the thin-film superconductivity paper (A-02, cosmetic). [26] has article number 180520; [7] is printed "Kerimer" for Keimer.
- The spin-density-wave reading of the 260 K kink has no magnetic evidence; it is stated as a possibility (E-05).
- The "units rather than valence" framing has no test (F-03).
- Geometry of the two derived units rests on coordinates not shown to be refined (D-03, D-04).
- Claims resting only on the missing supplement: B-03, C-08, E-03, E-04, F-02.
- The arXiv listing prints "2-x" where the PDF has "2-δ".

## 6. References

[28] supports the 260 K value; [29] reports the Ce and Sm analogues and supports only the form of the transition. [17] supports the La3Ni2O7 statement. [31] allows the Cu-Sb comparison, with 2.53 Å somewhat below the range computed from it. [11] and [25]-[27] do not support the sentences they are attached to. The other references were not deep-read.

## 7. Methods

Powder diffraction with whole-pattern fits and EDS is a reasonable basis for announcing new layered cells, and the splitting that shows orthorhombicity is visible in the raw patterns. The gaps: refined structural parameters, occupancies and phase fractions; continuity between the room-temperature and high-temperature lattice data; measured compositions; and a Curie-Weiss analysis with χ0 and stated windows.

## 8. What would settle the open questions

1. Post the supplement and CIF files: refined positions, occupancies, weight fractions (the smallest step, touching I-1, I-2 and the minor points on C-05 and B-05).
2. WDS or ICP composition of the single-phase samples, and neutron or electron-microscopy evidence for Ni/Cu order.
3. Same specimen with an internal standard at 300 K on both stages, then higher-resolution diffraction to above 825 K.
4. χ(T) refit with χ0 on single-phase material, M(H), and corrected Fig. 4a.
5. Specific heat and μSR or NMR through 260 K.

No Critical finding was made, so no set is marked for one.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: La2O2Ni5Sb3 is orthorhombic at room temperature | established |
| B-06: distortion persists to 825 K | established in part |
| C-02: phase separation above x = 0.4 | established |
| C-06: LaONi2-δCu2Sb2 synthesized | established in part |
| C-07: LaOCu2-δSb synthesized | established in part |
| E-01: metallic conduction | established |
| F-04: three new layered compounds | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | La3Ni2O7 superconductivity under pressure | 1 | Supported | none | High |
| A-02 | Infinite-layer superconductivity and its citation | 1 | Partially Supported | Cosmetic | High |
| A-03 | La3Ni2O7 multiband structure and its citations | 1 | Partially Supported | Minor | High |
| A-04 | Ts of La2O2Ni5As3 | 1 | Supported | none | High |
| A-05 | The starting family named in the abstract | 1 | Contradicted | Minor | High |
| B-01 | Sb substitutes for As | 1 | Supported | none | High |
| B-02 | Intermediate compositions are tetragonal | 1 | Supported | none | Medium |
| B-03 | Monotonic lattice expansion | 1 | Cannot Evaluate | Minor | High |
| B-04 | La2O2Ni5Sb3 is orthorhombic at room temperature | 2 | Supported | none | High |
| B-05 | Refined cell and reliability of the structure determination | 2 | Partially Supported | Minor | High |
| B-06 | Distortion persists to 825 K, transition above | 2 | Partially Supported | Major | Medium |
| C-01 | Lattice trend below x = 0.4 | 1 | Supported | none | Medium |
| C-02 | Phase separation above x = 0.4 | 2 | Supported | none | Medium |
| C-03 | Products at x = 1 | 1 | Contradicted | Minor | High |
| C-04 | Single-phase LaONi2-δCu2Sb2 | 1 | Supported | none | Medium |
| C-05 | Single-phase LaOCu2-δSb | 1 | Contradicted | Minor | High |
| C-06 | Synthesis of LaONi2-δCu2Sb2 | 2 | Partially Supported | Major | High |
| C-07 | Synthesis of LaOCu2-δSb | 2 | Partially Supported | Major | Medium |
| C-08 | Anomaly in LaOCu2-δSb lattice on heating | 1 | Cannot Evaluate | Minor | High |
| D-01 | Bond lengths and covalency in the Ni5Sb3 block | 2 | Unsupported | Major | Medium |
| D-02 | As-As bond quoted for the antimonide | 1 | Contradicted | Minor | High |
| D-03 | Geometry of the Ni2-δCu2Sb2 unit | 2 | Cannot Evaluate | Minor | Medium |
| D-04 | Geometry of the Cu2-δSb unit | 2 | Cannot Evaluate | Minor | Medium |
| E-01 | All three compounds are metallic | 1 | Supported | none | High |
| E-02 | Resistivity kink at 260 K | 2 | Supported | none | Medium |
| E-03 | No structural transition from 10 to 300 K | 1 | Cannot Evaluate | Minor | High |
| E-04 | No CDW satellites | 1 | Cannot Evaluate | Minor | High |
| E-05 | Kink as density wave or hidden order | 2 | Unsupported | Minor | Medium |
| E-06 | Curie-Weiss moments and Weiss temperatures | 2 | Partially Supported | Major | Medium |
| E-07 | Weak itinerant antiferromagnetic correlations | 2 | Unsupported | Major | Medium |
| F-01 | Nominal Ni valence range | 1 | Supported | none | High |
| F-02 | XPS cannot fix the Ni valence | 1 | Cannot Evaluate | Minor | High |
| F-03 | Tailoring of units rather than valence | 1 | Unsupported | Minor | Medium |
| F-04 | Three new layered compounds | 2 | Supported | none | Medium |
| F-05 | Candidates for further study | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Chen et al., iScience 2019, [28] | full_text | confirmed |
| C-002 | Chen et al., Inorg. Chem. 2019, [29] | abstract | corrected |
| C-003 | Hayward et al., JACS 1999, [11] | abstract | confirmed |
| C-005 | Fang et al., PRB 2008, [25] | abstract | confirmed |
| C-006 | Guo et al., PRB 2010, [26] | abstract | confirmed |
| C-007 | Ying et al., Sci. Rep. 2012, [27] | abstract | confirmed |
| C-008 | Sun et al., Nature 2023, [17] | full_text | confirmed |
| C-009 | Anand et al., PRB 2012, [31] | full_text | confirmed |
| C-010 | McCusker et al., J. Appl. Cryst. 1999 | abstract | corrected |
| C-011 | Toby, Powder Diffr. 2006 | full_text | confirmed |
| C-012 | Mugiraneza & Hallas, Commun. Phys. 2022 | full_text | confirmed |
| C-013 | Li et al., Nature 2019, [12] | abstract | confirmed |
| C-014 | Keimer et al., PRB 1992, [7] | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary Figs. S1-S8 and Table S1 were not available (not in the arXiv submission; no published version).
- Values from figures were read by eye and pixel position; uncertainties are as stated with each.
- [17], [28], [31] and [C-012] were read as preprints. [7], [11], [12], [25]-[27], [29] and [C-010] were read as abstracts only; the publisher refused the full text of [C-010].
- Novelty was checked by web search, not in crystallographic databases.
- Interatomic distances were computed by the review from the coordinates printed in the text.
