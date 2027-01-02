# Review of "EuIn2Sb2: epitaxially stabilized axion insulator candidate with strong spin-orbit coupling"

| | |
|---|---|
| Paper | arXiv:2609.02114v1 |
| Notices on the paper | none found on the arXiv page; a possible journal version could not be opened |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports MBE growth of EuIn2Sb2 films with an In-on-In, mostly rhombohedral stacking, antiferromagnetic order near 10.5 K, and proposes the compound as an ideal axion-insulator and higher-order-topological-insulator candidate. The synthesis and stacking are well supported by diffraction and atomic-resolution imaging, and in-plane antiferromagnetism is reasonably supported. The topological headline is not established beyond symmetry permission: no electronic structure exists here for the observed cell, the films are metallic, and a calculation the paper itself cites finds rhombohedral EuIn2Sb2 trivial (ferromagnetic state, not necessarily the same atomic arrangement). The low-temperature resistivity drop offered as possible edge or surface conduction has an untested ordinary explanation: superconductivity of the elemental indium seen in the paper's own diffraction pattern.

**In plain language.** The authors made a new layered crystal and showed convincingly how its atoms stack. It becomes magnetic when very cold. Whether it has the unusual electronic behaviour they hope for is still unknown, and a small resistance drop they find interesting may just come from leftover indium metal.

## 2. What the paper establishes

- A c-axis oriented epitaxial EuIn2Sb2 phase grown by MBE, with two rotational domains (B-01, B-05, E-05), lattice constants that reproduce the reciprocal-space map (B-03).
- In-on-In stacking with mostly same-orientation (rhombohedral) sequences, different from the EuSn2As2-type trilayer in its Fig. 1a (C-01, C-02, C-04, C-05). Imaging and diffraction are done well and agree with each other.
- A metallic film with a kink near 10.5 K and a second downturn near 3.6 K (D-01, D-03, D-04), and antiferromagnetic order with moments mainly in the plane (D-10).
- The magnetic symmetry permits a quantized axion classification (E-02), and atomic spin-orbit coupling exceeds that of EuSn2As2 and EuIn2As2 (A-03). A search found no earlier synthesis (A-02).

## 3. Main problems

### 3.1 Critical

No finding is Critical. A narrower form of each headline claim stands.

### 3.2 Major

#### I-1: Topological candidacy rests on symmetry and on predictions that do not transfer (E-01, E-04)

The abstract says stronger spin-orbit coupling and enhanced In–In hybridization make EuIn2Sb2 an **ideal** candidate. No In–In distance is reported and no band structure is shown (E-01). The body hedges ("may enhance") and p. 7 says calculations would help, but the abstract and summary still conclude "ideal". Of the works cited for "both the bilayer and trilayer structures have been predicted" (A-06), those opened concern EuIn2As2 [C-003, C-004]; only one of them can, by its title, concern EuIn2Sb2, and it was not readable [C-002, unverified]. Cuono et al., cited by the paper, state: "We find that EuIn2Sb2 in this structural phase is a robust trivial semimetal" [C-001]. Their calculation is ferromagnetic only and its atomic positions may differ from the observed ones, so it does not disprove candidacy; it does remove the basis for "ideal". The films are metallic (ρ ≈ 0.5 mΩcm) with no Hall data. What stands: a symmetry-compatible compound of undetermined band topology. Resolve with a hybrid-functional calculation of the measured structure with AFM order, then ARPES or Hall measurements.

## 4. Minor and cosmetic points

- D-06: the T* drop is probably not evidence for edge or surface conduction. Fig. 2a marks an elemental In reflection, named only in the caption. Bulk In superconducts at 3.4 K and a 5 nm film at 3.8 K [C-006]; the downturn starts near 3.6 K and is progressively removed by field. At 2.2 K ρ is 0.429 mΩcm at 0 T, 0.444 at 0.1 T and 0.459 at 0.5 T. The main difficulty for this explanation is that about half the drop survives at 0.1 T, above the bulk critical field of about 30 mT [C-008]; small or disordered inclusions can have higher critical fields, but that is speculation here. Edge conduction has no dedicated test. The EuSn2As2 study offered as analogy shows a slight decrease and does not attribute it to a conduction channel [C-005] (D-07). Rated Minor because the idea is offered only as a possibility and is absent from the abstract and summary. Check with AC susceptibility and ρ(T) below 30 mT, current dependence, and an In-free film.
- A-01: "has been predicted to host robust" states do not mention the disagreeing calculation.
- A-06: the predictions cited for "both the bilayer and trilayer structures" should say which compounds they concern; the opened ones concern EuIn2As2.
- A-04: "significantly strong spin-orbit coupling regime, especially compared to the existing EuA2X2 systems" conflicts with Fig. 1b, where synthesized EuMg2Bi2 has about twice the atomic value (≈1.3 vs ≈0.65 eV).
- A-05 (cosmetic): the R3̄m prediction is credited to a paper that takes it from other work.
- B-02: no image of the ~10 nm InSb cap; the In phase is absent from the text.
- B-04: the "weak (10 11)b reflection" is not a resolved maximum; the map shows a continuous rod, typical of stacking faults.
- B-06, C-03: about 27 orientation changes in about 89 layers (my reading of Fig. 3a), so faults are frequent rather than confined to limited regions; "high-quality" needs a measure.
- D-02: reproducibility across films rests on a supplement that was not available.
- D-05: one 0.1 T susceptibility trace does not exclude a weak transition.
- D-08: χ is given in emu/Oe, and the two orientations differ by about 5×10⁻⁹ emu/Oe at 30 K, where Eu²⁺ should be nearly isotropic. This suggests an untreated background; absolute values should not be used.
- D-09: "more gradually for the in-plane field" holds only at low field; in-plane M/Ms overtakes above about 1 T and saturates at ≈3.0 T against ≈3.6 T. The difference is close to the demagnetizing field (≈0.5 T, my estimate). An extra low-field rise along c (about a fifth of Ms by extrapolation) is unexplained.
- E-03: mirror Chern numbers depend on the unknown moment azimuth. E-06: "advanced platform" has no criterion.
- Wording: Fig. 1 caption omits In from the list of A elements; "equivalant", "even although", "expected for along the c axis", "establish as an ideal candidate".

![Fig. 4b: resistivity under out-of-plane fields, with the second downturn near 3.6 K](figures/fig4b_Tstar.png)

*What to look at (D-06): the drop below T\* in the 0–0.3 T curves. From Fig. 4b of Lee et al., arXiv:2609.02114v1; CC BY 4.0; cropped.*

## 6. References

[44] (Cuono et al.) does not support topological candidacy for EuIn2Sb2; it reports the opposite for its structure. [26] and [32] support the symmetry argument for EuIn2As2, not a prediction for EuIn2Sb2. [45] supports the existence of a small anomaly in EuSn2As2, shown as a slight decrease whose origin it leaves partly open (domain lock-in suggested for some features). [28] could not be read. Not cited: a reported rhombohedral β-EuIn2As2 [C-007, unverified], worth comparing with the "new" stacking (C-04).

## 7. Methods

Structure determination is sound: θ–2θ, reciprocal-space map, φ scan, HAADF-STEM and EDX agree; bond lengths and a fault probability are missing. Magnetometry lacks normalization and background description. Transport lacks Hall data and any superconductivity check. Phase purity is not localized, sample numbers are not stated, values carry no uncertainties, and data are on request.

## 8. What would settle the open questions

1. Electronic structure of the measured atomic arrangement with AFM order (I-1).
2. Hall carrier density and, if possible, ARPES (I-1).
3. Low-field AC susceptibility, ρ(T) below 30 mT, current dependence, In-free film (D-06).
4. Background-subtracted molar susceptibility, film area, Ms.
5. Refined coordinates and In–In distance; Qz line cut; fault statistics.

There are no Critical findings; items 1 and 2 are the smallest set that addresses the Major ones (I-1).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: epitaxial stabilization | established |
| C-01: In-on-In stacking | established |
| C-02: trilayer dominates | established |
| C-04: new trilayer structure | established |
| D-10: in-plane AFM at 10.5 K | established |
| E-04: ideal AXI/HOTI candidate | established in part |
| E-05: new family member | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Prior AXI/HOTI prediction | 1 | Partially Supported | Minor | Medium |
| A-02 | Not previously realized | 2 | Supported |  | Medium |
| A-03 | SOC above EuSn2As2, EuIn2As2 | 1 | Supported |  | Medium |
| A-04 | Strong-SOC regime vs existing | 1 | Contradicted | Minor | High |
| A-05 | Predicted bilayer/trilayer | 1 | Partially Supported | Cosmetic | Medium |
| A-06 | Predictions for both structures | 2 | Partially Supported | Minor | Medium |
| B-01 | Epitaxial stabilization | 2 | Supported |  | High |
| B-02 | InSb cap origin of peaks | 1 | Cannot Evaluate | Minor | Medium |
| B-03 | Lattice constants | 1 | Supported |  | Medium |
| B-04 | Bilayer RSM reflection | 1 | Partially Supported | Minor | Medium |
| B-05 | Two domains | 1 | Supported |  | High |
| B-06 | High-quality films | 1 | Unsupported | Minor | High |
| C-01 | In-on-In stacking | 2 | Supported |  | Medium |
| C-02 | Trilayer dominates | 2 | Supported |  | Medium |
| C-03 | Alternating stacking limited | 1 | Partially Supported | Minor | Medium |
| C-04 | New trilayer | 2 | Supported |  | Medium |
| C-05 | EDX confirmation | 1 | Supported |  | High |
| D-01 | Metallic with kink | 1 | Supported |  | High |
| D-02 | Kink reproducible | 1 | Cannot Evaluate | Minor | High |
| D-03 | Kink is TN of trilayer | 1 | Supported |  | Medium |
| D-04 | T* anomaly | 1 | Supported |  | High |
| D-05 | T* not magnetic | 2 | Partially Supported | Minor | Medium |
| D-06 | Edge/surface conduction | 3 | Unsupported | Minor | Medium |
| D-07 | EuSn2As2 analogue | 1 | Partially Supported | Minor | High |
| D-08 | χ(Bc) rises below TN | 1 | Partially Supported | Minor | Medium |
| D-09 | M(B) anisotropy | 1 | Partially Supported | Minor | High |
| D-10 | In-plane AFM at 10.5 K | 2 | Supported |  | Medium |
| E-01 | In–In hybridization | 2 | Unsupported | Major | High |
| E-02 | Symmetry compatibility | 1 | Supported |  | Medium |
| E-03 | Mirror Chern numbers | 2 | Partially Supported | Minor | Medium |
| E-04 | Ideal AXI/HOTI candidate | 3 | Partially Supported | Major | Medium |
| E-05 | New family member | 2 | Supported |  | High |
| E-06 | Advanced platform | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | G. Cuono, R. M. Sattigeri, C. Autieri, T. Dietl, Ab initio overestimation of the topological region in Eu-based compounds, Physical Review B 108, 075150 (2023) | full_text | confirmed |
| C-002 | S. Puthiya Covilakam, I. M. R. Verzola, R. A. B. Villaos, Z.-Q. Huang, F.-C. Chuang, EuA2X2 (A: In, Sn; X: Sb, Bi): A potential magnetic topological material with a higher-order topological phase in bulk and monolayer forms, ACS Applied Electronic Materials 7, 6859 (2025) | metadata | unverified |
| C-003 | Y. Xu, Z. Song, Z. Wang, H. Weng, X. Dai, Higher-order topology of the axion insulator EuIn2As2, Physical Review Letters 122, 256402 (2019) | full_text | confirmed |
| C-004 | S. X. M. Riberolles et al., Magnetic crystalline-symmetry-protected axion electrodynamics and field-tunable unpinned Dirac cones in EuIn2As2, Nature Communications 12, 999 (2021) | full_text | confirmed |
| C-005 | S. Pakhira, M. A. Tanatar, T. Heitmann, D. Vaknin, D. C. Johnston, A-type antiferromagnetic order and magnetic phase diagram of the trigonal Eu spin-7/2 triangular-lattice compound EuSn2As2, Physical Review B 104, 174427 (2021) | full_text | confirmed |
| C-006 | Z. Geng et al., Enhanced superconductivity in PbTe-In hybrids, arXiv:2402.04024 (2024) | full_text | confirmed |
| C-007 | Wu et al., Single-crystal growth, structure and thermal transport properties of the metallic antiferromagnet Zintl-phase beta-EuIn2As2, Physical Chemistry Chemical Physics 26, 8695 (2024) | none | unverified |
| C-008 | A. Kononov, V. A. Kostarev, B. R. Semyagin, V. V. Preobrazhenskii, M. A. Putyato, E. A. Emelyanov, E. V. Deviatov, Proximity-induced superconductivity within the InAs/GaSb edge conducting state, arXiv:1710.11375 (2017) | full_text | corrected |

## Appendix C: Limits of this review

- The supplementary material ([70]) was not supplied; no ancillary files on arXiv.
- A journal version may exist (Physical Review Materials page found by search); the publisher refused the fetch, so neither it nor any supplement there was checked.
- [28] and the β-EuIn2As2 report were not read. All other sources were read as arXiv versions.
- Values from figures were read from 300–600 dpi crops; the fault count and magnetization digitization are the reviewer's, not the paper's.
- Checklist items P-12 and P-13 rest on unverified judgement. Most background references were not checked.
- No raw data.
