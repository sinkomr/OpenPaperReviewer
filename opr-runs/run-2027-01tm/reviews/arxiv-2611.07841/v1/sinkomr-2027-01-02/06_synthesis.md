# Review of "Signature of chiral anomaly in a graphene-based heterostructure"

| | |
|---|---|
| Paper | arXiv:2611.07841v1 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper intercalates a monolayer or a four-times larger dose of Sr under epitaxial graphene on SiC and reports that the thicker sample shows a signature of the chiral anomaly in its graphene: a quadratic negative magnetoresistance with field parallel to current, with a matching temperature dependence. The resistance and oscillation differences between the two samples are plainly shown, and so is a small negative magnetoresistance. The anomaly reading is not established. The plotted magnetoresistance is flatter than B², the temperature fit contains a constant the stated law lacks, the control sample without any expected anomaly shows a four times larger negative magnetoresistance, no angle dependence is shown, and nothing assigns the effect to graphene. The single most important reason is that no measurement separates the anomaly from ordinary causes of negative parallel-field magnetoresistance.

**In plain language.** The authors made two stacks of graphene on silicon carbide with different amounts of strontium underneath. The thicker one lowers its electrical resistance very slightly in a magnetic field. They read this as a sign of an unusual quantum effect. Many ordinary things can do the same, and the measurements shown do not tell them apart.

## 2. What the paper establishes

- A (√3×√3)R30° Sr phase under graphene (B-01, B-05).
- The higher-dose sample has higher resistance, lower residual-resistance ratio and much weaker quantum oscillations (C-01, C-05, C-06, C-11); no Hall-resistance oscillations are detected in it (C-10).
- The monolayer sample shows clear oscillations with a quantum mobility near the quoted 850 cm²/Vs (C-08), and a negative parallel-field magnetoresistance that the paper reasonably does not attribute to the anomaly (D-01, D-03).
- The dimensional premise and the LaVO3/KTaO3 precedent are stated fairly (A-01, A-04).
- The conclusion says openly that the data are not a proof of the anomaly.

## 3. Main problems

### 3.1 Critical

#### I-1: The anomaly signature, and its location in graphene, are not established (E-06, E-07)

The evidence is a −0.5 % magnetoresistance at 9 T in one sample. Its field dependence (I-2) and temperature fit (I-3) do not single out the anomaly. The monolayer control gives −2.15 % without one (D-03). No angle dependence, planar Hall effect or perpendicular-field data are shown. The samples are four-contact squares, in which "field parallel to current" is only nominal. Parallel-field interference and roughness effects [C-006] are not tested. Negative longitudinal magnetoresistance can also arise without Weyl nodes, though the cited case is the quantum limit, far from these samples [C-007]. Current jetting is unlikely at these mobilities [C-005]. In the paper's favour, fcc Sr is predicted to have nodal lines near the Fermi level without spin–orbit coupling [C-008], so a topological origin in thick Sr is conceivable, but not shown. No measurement assigns any of it to graphene, and the Sr layer conducts in parallel (I-6).

*What would resolve it:* angle-resolved magnetoresistance on patterned bars, a Sr thickness series, and a Sr film without graphene.

### 3.2 Major

#### I-2: The magnetoresistance is not quadratic as described (D-04)

Slopes of the markers in Fig. 4b are −0.072 %/T (3–5 T) and −0.102 %/T (7–9 T): a ratio of 1.4 ± 0.2, where B² gives 2.0. A free power law over 4–9 T gives an exponent near 1.5. A weak antilocalization term with falling positive slope can only raise the ratio above 2. Fig. 6a shows the same misfit against its parabola, and its zero-field conductance corresponds to 387 Ω against about 404 Ω in Fig. 2. A negative, faster-than-linear magnetoresistance remains.

#### I-3: The temperature agreement rests on an unstated constant (E-03)

The stated law (T² + μ²/π²)⁻¹ falls to zero; the plotted curve levels off near 0.14. A constant plus a step-down near 10 K has three free numbers and would fit many mechanisms.

#### I-4: The fitted μ does not mean what is said (E-05)

In the cited model [C-001] μ is the chemical potential; the chiral one is μ5. The fitted 2.8 meV is over 100 times smaller than the graphene Fermi energy implied by the oscillations (about 0.4 eV). The quoted 9 meV for ZrTe5 was not found in the preprint of that work.

#### I-5: "Bulk-like" Sr is not shown, and the crystal assignment is doubtful (B-02, B-04)

No thickness is measured. By the paper's own dose (monolayer × 4) the layer is about 4 planes, 1.4 nm; about 2.8 nm if the monolayer needed only half its dose, and more if it needed less. The introduction cites films of 4 and 12 nm as too thin. Both samples share one lateral period, and the peaks that grow at 24° and 49° are forbidden in plane for a thick fcc(111) film. A measured thickness and an out-of-plane scan would settle it.

#### I-6: Parallel conduction in Sr is not considered (C-02)

"Graphene dominates" rests only on SiC being insulating. The Sr layer is a metal in parallel. Multi-carrier Hall analysis would size its share.

#### I-7: The role of three-dimensionality is not isolated (C-12)

The two samples differ in Sr dose and in defect signal. Added disorder, doping or a parallel channel could produce the transport changes. The paper hedges the link and names defects in §3.2, but its abstract offers only the 3D explanation.

## 4. Minor and cosmetic points

- 12-nm Te does show negative magnetoresistance under gate; its authors blame the zero-gate absence on carrier density (A-02).
- Positive in-plane magnetoresistance is not general to modified graphene; the paper's own sample is a counterexample (A-03).
- One GIXRD line does not exclude other phases (B-03). The D peak about doubles and no pristine spectrum is shown (B-06).
- Hall densities are not shown (C-03). The 3D oscillation is marginal (C-07); a mobility of 120 cm²/Vs would give a signal millions of times weaker than the one fitted (C-09).
- The defect and 3D explanations of resistance are untested (C-04).
- Perpendicular-field data are not shown for either sample (D-02, D-07).
- The weak antilocalization assignment is untested (D-05). [64], cited for anomaly plus antilocalization, leaves its negative magnetoresistance unexplained; [21] and [63] were not read (D-06).
- The DFT figure does not show the Dirac cone destroyed, and the restored one is still gapped (E-01, E-02).
- The coefficient falls six- to ninefold, not tenfold (E-04).
- "Dissipationless" overstates what a negative magnetoresistance shows (F-01). Priority was not checked exhaustively (F-02). Other work cited for "signature" includes tests absent here (F-03).

## 6. References

Supporting their use: [54], [61], [62], [44]. Supporting in part: [10], [7], [17], [35]. Not supporting (preprint read): [64]. Could not be checked: [16] (the 4-nm point), [21], [63], [36]. All 68 records were looked up; [56] carries a publisher correction and is cited only as background.

## 7. Methods

The monolayer synthesis is documented by two structural probes and an earlier study of the same recipe, and the calculation settings are given. Gaps: no thickness, a square transport geometry for a longitudinal effect, fits without errors or stated offsets, marginal oscillation data for the thick sample, one sample of each type, and no data statement.

## 8. What would settle the open questions

The first three are the smallest set for the Critical finding.

1. Angle-resolved magnetoresistance on patterned Hall bars, with the current path defined.
2. Measured Sr thickness and a thickness series.
3. A matched Sr film without graphene, or channel-resolved Hall analysis.
4. Raw R(B,T), fits with and without a constant, and competing laws.
5. Replicate growths; perpendicular-field data; out-of-plane diffraction.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: two nanostructures with 2D and 3D bulk-like Sr | established in part |
| C-11: suppressed conductivity and oscillations | established |
| C-12: effects tied to graphene in a 3D heterostructure | established in part |
| D-04: quadratic negative MR in the 3D sample | established in part |
| E-03: temperature dependence agrees with the anomaly | established in part |
| E-06: signature of the chiral anomaly | not established |
| E-07: signature in the built-in graphene | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | CA is associated with odd spatial dimensions [19,20]. Accordingly, the… | 1 | Supported | none | Medium |
| A-02 | 4-nm-thick PtSe2 [16] and 12-nm-thick Te [17] lack the negative… | 1 | Partially Supported | Minor | High |
| A-03 | this negative MR emerges in out-of-plane magnetic field [32-36]; the… | 1 | Partially Supported | Minor | Medium |
| A-04 | a CA signature in a 2D electron gas at the… | 1 | Supported | none | High |
| B-01 | One contains a monolayer of Sr corresponding to the (√3… | 1 | Supported | none | High |
| B-02 | synthesized two types of the Gr/Sr/SiC nanostructure – with 2D… | 2 | Partially Supported | Major | Medium |
| B-03 | In both materials, no side phases are detected.… | 1 | Partially Supported | Minor | Medium |
| B-04 | it is expected because the (√3 × √3)R30° superstructure in… | 2 | Unsupported | Major | Medium |
| B-05 | The distance between the neighboring Sr atoms is 4.26 Å… | 1 | Supported | none | High |
| B-06 | Sr intercalation does not affect significantly the graphene layer. In… | 1 | Partially Supported | Minor | Medium |
| C-01 | The resistance of 3D-Gr/Sr/SiC is noticeably higher than that of… | 1 | Supported | none | High |
| C-02 | the conductivity of the heterostructure is strongly dominated by the… | 2 | Unsupported | Major | Medium |
| C-03 | according to our Hall effect measurements, the carrier concentration in… | 1 | Cannot Evaluate | Minor | High |
| C-04 | The reduced conductivity of 3D-Gr/Sr/SiC may be associated with graphene… | 2 | Partially Supported | Minor | Medium |
| C-05 | the lower residual-resistance ratio (RRR) in 3D-Gr/Sr/SiC as compared to… | 1 | Supported | none | High |
| C-06 | the amplitude of oscillations in 3D-Gr/Sr/SiC is an order of… | 1 | Supported | none | High |
| C-07 | the oscillations in 3D-Gr/Sr/SiC comprise only two periods.… | 2 | Partially Supported | Minor | Medium |
| C-08 | the quantum carrier mobilities in the two Gr/Sr/SiC systems differ… | 1 | Supported | none | Medium |
| C-09 | to 120 cm2 V-1 s-1 in 3D-Gr/Sr/SiC.… | 2 | Unsupported | Minor | Medium |
| C-10 | no such oscillations are detected in the magnetic field dependence… | 1 | Supported | none | High |
| C-11 | the 3D heterostructure exhibits suppressed conductivity and quantum oscillations in… | 1 | Supported | none | Medium |
| C-12 | These effects may be associated with the graphene layer incorporated… | 2 | Partially Supported | Major | Medium |
| D-01 | Figure 4a demonstrates dependence of low-temperature MR in 2D-Gr/Sr/SiC on… | 1 | Supported | none | High |
| D-02 | the MR anisotropy for in-plane magnetic fields is rather low,… | 1 | Cannot Evaluate | Minor | High |
| D-03 | the negative longitudinal MR in 2D-Gr/Sr/SiC is not associated with… | 1 | Supported | none | Medium |
| D-04 | 3D Gr/Sr/SiC exhibits a signature of the chiral anomaly –… | 2 | Partially Supported | Major | Medium |
| D-05 | The other, relatively small contribution present at low magnetic fields… | 2 | Partially Supported | Minor | Medium |
| D-06 | A similar fusion of CA and weak antilocalization has been… | 1 | Cannot Evaluate | Minor | Medium |
| D-07 | it is difficult to compare the negative longitudinal MR in… | 1 | Cannot Evaluate | Minor | High |
| E-01 | the Sr intercalation to form 2D-Gr/Sr/SiC destroys the Dirac dispersion… | 2 | Partially Supported | Minor | Medium |
| E-02 | In contrast, the Dirac dispersion is restored in 3D-Gr/Sr/SiC.… | 2 | Partially Supported | Minor | Medium |
| E-03 | the functional form of the temperature dependence of the magnetoresistance… | 3 | Partially Supported | Major | High |
| E-04 | The coefficients drop by an order of magnitude with temperature… | 1 | Partially Supported | Cosmetic | High |
| E-05 | The optimized value of 𝜇 is rather low, about 2.8… | 2 | Contradicted | Major | Medium |
| E-06 | 3D Gr/Sr/SiC exhibits a signature of the chiral anomaly… | 3 | Unsupported | Critical | High |
| E-07 | the discovered signature of chiral anomaly in the built-in graphene… | 3 | Unsupported | Critical | High |
| F-01 | It can be of great practical value by providing a… | 1 | Partially Supported | Minor | Medium |
| F-02 | Different schemes have been proposed to observe the chiral anomaly… | 2 | Cannot Evaluate | Minor | Low |
| F-03 | we can only state that we observe a signature of… | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Q. Li et al., Chiral magnetic effect in ZrTe5, Nat. Phys. 12, 550 (2016) | full_text | corrected |
| C-002 | D. T. Son, B. Z. Spivak, Chiral anomaly and classical negative magnetoresistance of Weyl metals, Phys. Rev. B 88, 104412 (2013) | abstract | confirmed |
| C-003 | A. A. Burkov, Chiral anomaly and diffusive magnetotransport in Weyl metals, Phys. Rev. Lett. 113, 247203 (2014) | abstract | confirmed |
| C-004 | N. P. Ong, S. Liang, Experimental signatures of the chiral anomaly in Dirac-Weyl semimetals, Nat. Rev. Phys. 3, 394 (2021) | full_text | confirmed |
| C-005 | S. Liang et al., Experimental tests of the chiral anomaly magnetoresistance in the Dirac-Weyl semimetals Na3Bi and GdPtBi, Phys. Rev. X 8, 031002 (2018) | full_text | confirmed |
| C-006 | M. B. Lundeberg, J. A. Folk, Rippled graphene in an in-plane magnetic field: effects of a random vector potential, Phys. Rev. Lett. 105, 146804 (2010) | full_text | confirmed |
| C-007 | P. Goswami, J. H. Pixley, S. Das Sarma, Axial anomaly and longitudinal magnetoresistance of a generic three dimensional metal, Phys. Rev. B 92, 075205 (2015) | abstract | corrected |
| C-008 | M. Hirayama et al., Topological Dirac nodal lines and surface charges in fcc alkaline earth metals, Nat. Commun. 8, 14022 (2017) | abstract | confirmed |
| C-009 | J. Chen et al., Topological phase change transistors based on tellurium Weyl semiconductor, Sci. Adv. 8, eabn3837 (2022) | full_text | confirmed |
| C-010 | J. Chen et al., Field-effect chiral anomaly devices with Dirac semimetal, Adv. Funct. Mater. 31, 2104192 (2021) | full_text | confirmed |
| C-011 | H. Silotia et al., Possible signatures of chiral anomaly in the magnetoresistance of a quasi-2-dimensional electron gas at the interface of LaVO3 and KTaO3, Adv. Electron. Mater. 8, 2200195 (2022) | full_text | confirmed |
| C-012 | X. Hong et al., Colossal negative magnetoresistance in dilute fluorinated graphene, Phys. Rev. B 83, 085410 (2011) | full_text | confirmed |
| C-013 | I. S. Sokolov et al., Epitaxial graphene integrated with a monolayer magnet, Carbon 245, 120794 (2025) | full_text | confirmed |
| C-014 | B. Zhao et al., Weak antilocalization in Cd3As2 thin films, Sci. Rep. 6, 22377 (2016) | full_text | confirmed |
| C-015 | M. Monteverde et al., Transport and elastic scattering times as probes of the nature of impurity scattering in single-layer and bilayer graphene, Phys. Rev. Lett. 104, 126801 (2010) | full_text | confirmed |
| C-016 | C. Rylands et al., Phys. Rev. Lett. 126, 185303 (2021) [19] | metadata | unverified |
| C-017 | O. E. Parfenov et al., Mater. Horiz. 9, 2854 (2022) [21] | metadata | unverified |
| C-018 | Y. Zhang et al., Magnetochemistry 11, 39 (2025) [36] | metadata | unverified |
| C-019 | N. A. Anderson et al., J. Magn. Magn. Mater. 474, 666 (2019) [42] | metadata | unverified |
| C-020 | N. A. Anderson et al., Phys. Rev. Mater. 1, 054005 (2017) [43] | metadata | unverified |
| C-021 | J. Zhao et al., Nature 625, 60 (2024) [56] | metadata | unverified |
| C-022 | H. Zhang et al., J. Solid State Chem. 333, 124628 (2024) [63] | metadata | unverified |
| C-023 | Z. Jia et al., Nat. Commun. 7, 13013 (2016) [66] | metadata | unverified |
| C-024 | C.-L. Zhang et al., Nat. Commun. 7, 10735 (2016) [67] | metadata | unverified |
| C-025 | M. Behnami et al., Phys. Rev. B 112, 045101 (2025) [68] | metadata | unverified |
| C-026 | K. S. Novoselov et al., Nature 438, 197 (2005) | metadata | unverified |

## Appendix C: Limits of this review

- Most outside sources were read as arXiv preprints; published versions were not opened. [C-002], [C-003], [C-007], [C-008] were read at abstract or introduction level.
- [19], [21], [36], [42], [43], [56], [63], [66]–[68] and the Novoselov benchmark were checked as records only (unverified); no Critical finding or Contradicted verdict rests on them. [21], [63] and [36] were not read; [36] was refused by the network policy. The supporting information of [16] was not read.
- Values from figures were read or digitized from the PDF raster; Fig. 6a markers are partly hidden by the fit line.
- The Sr thickness is an estimate from deposition time, not a measurement. The fcc selection-rule argument and the fcc lattice constant rest on standard crystallography, not on a source opened here.
- No raw data are available.
