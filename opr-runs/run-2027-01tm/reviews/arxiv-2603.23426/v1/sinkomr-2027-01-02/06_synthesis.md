# Review of "Ferromagnetic Spin Glass State and Anomalous Hall Effect in Topological Semimetal Candidate Mn2Sb2Te5"

| | |
|---|---|
| Paper | arXiv:2603.23426v1 |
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

The paper reports magnetisation, AC susceptibility, heat capacity and Hall data on Mn2Sb2Te5 crystals and reads them as a ferromagnetic (reentrant cluster) spin glass with an anomalous Hall effect, and no observed Weyl signature because the Fermi level is too far from the nodes. The data show low-field irreversibility, a frequency-dependent AC peak near 11 K under a second anomaly near 18 K, and a hysteretic anomalous Hall signal that follows the magnetisation. The narrower reading stands: glass-like freezing and an anomalous Hall effect in a magnetically disordered crystal. The Weyl discussion does not stand as argued, mainly because the crystals are far from the ferromagnetic state the prediction assumes (about 0.6 muB per Mn at 7 T) and the test cited is a topological Hall effect that the cited work does not report. The fitted dynamic-scaling parameters are not established, the printed structural coordinates give an impossible 2.19 A contact, and several numbers fail recomputation or disagree with their figures (theta_D, the field effect on heat capacity, the Vogel-Fulcher convention, the Hall-axis unit).

**In plain language.** The crystals are magnetic in a messy, partly frozen way, and this shows up in their electrical response. The paper's explanation for why no exotic "Weyl" behaviour appears is not demonstrated. Some printed numbers and one crystal-structure table need correcting.

## 2. What the paper establishes

- A P-3m1-compatible pattern and a documented growth recipe (A-01; A-02 in part).
- A larger c-axis than in-plane response (B-02), low-field ZFC/FC splitting (B-03) that closes at higher field (B-04).
- Two AC susceptibility peaks (C-01); the lower one shifts with frequency (C-03) and the upper one does not visibly (C-04). An independent-barrier (Arrhenius) description is unphysical (C-09), and the shift per decade is about 0.02 (C-06).
- Positive Hall slope, hole-like (E-01); a hysteretic anomalous Hall signal following M(H) (E-03, E-04, E-05).

Two orientations, nine AC frequencies and a side-by-side comparison of Hall and magnetisation field scales are useful parts of the dataset.

## 3. Main problems

### 3.1 Critical

None. No finding removes a headline claim in every form.

### 3.2 Major

#### I-1: The Weyl explanation (F-07)

The paper says the Weyl phase stays elusive likely because the nodes are too far from the Fermi level. The prediction it relies on is for a fully ferromagnetic state [C-008], which the crystals do not reach (I-3), and the absence test is not sound (I-2). A high hole density is one possible reason; disorder and incomplete alignment are not excluded. The stated density, 3.67e20 cm-3, is probably right, although the Fig. 6a axis unit needs correcting (section 4). Resolution: M to saturation, rho_xx and rho_xy in SI units, and ARPES or quantum oscillations.

#### I-2: The Weyl test (E-07, F-05)

The paper says the Weyl state in Mn(Bi,Sb)2Te4 appears as a topological Hall effect [26]. The preprint of [26] reports an intrinsic anomalous Hall effect, a Berry phase and positive magnetoresistance, and no topological Hall effect [C-002]. Separately, absence of a topological term is judged by eye with no R0 B + Rs M decomposition. Resolution: compute the anomalous Hall conductivity and show the decomposition residual.

#### I-3: How ferromagnetic, and what kind of glass (B-09, C-05, C-11, D-01)

M(2 K, 7 T) is about 1.23 muB per formula unit, roughly 12 to 16% of full Mn alignment, and still rising. A ferromagnetic-like component is not a field-polarised ferromagnet, and antiferromagnetically coupled antisite Mn (ferrimagnetism, as discussed for MnSb2Te4 [C-006]) is not considered. The reentrant reading needs a ferromagnetic transition above the freezing [C-004], while the paper itself describes the 11-18 K region as short-range correlations and claims no long-range order, on heat capacity data with no lattice reference. Domain-wall dynamics or two phases are not excluded. A glass-like freezing near 11 K stands. Resolution: neutron diffraction, aging and memory, DC-field-dependent AC, M to saturation.

#### I-4: Dynamic scaling fit (C-07, C-08)

The critical exponent z nu is not reported. Using Tf read from Fig. 3d, it is about 1.8 at the quoted T_SG = 10.62 K, below the usual 4 to 12 [C-003], and moving T_SG between 10.50 and 10.68 K moves tau0 from 7e-9 to 7e-7 s (reviewer calculation). The quoted 5.01(6)e-8 s and the inference of clusters from it are therefore not established.

#### I-5: Structural model and the disorder explanation (A-04, F-09)

As tabulated, Mn2/Sb2 and Te2 share the same in-plane position and are 2.19 A apart, far too close for a bond (reviewer calculation). This may be a typographical error, but the antisite percentages cannot be checked from what is printed, and no composition measurement supports them. Intermixing is plausible by analogy with MnSb2Te4 [C-005]; its role as the cause of the difference from the Bi compound is untested.

#### I-6: Strength of the transport effect and the topology framing (E-06, F-10)

There is an anomalous Hall signal, but with no rho_xx, Hall angle or conductivity it cannot be called strong. Nothing measured probes band topology; the "compelling platform" statement rests on theory.

## 4. Minor and cosmetic points

- E-02: the 2 K slope in Fig. 6a is 0.0156 axis units per tesla (reviewer calculation). With the printed unit, mOhm-m, this gives 4.0e17 cm-3, not the stated 3.67e20. A unit of muOhm-m would give 4.0e20, and rho_xx in [39] [C-001] makes the label the likelier error. Correct it.
- F-06: with the stated density EF is 0.19 eV (paper: 0.17), still far above the node energy.
- D-03: the field effect on Cp/T is not negligible; Fig. 4 shows about 40% at the lowest temperature. The paper's own magnetic reading of the large gamma is unaffected.
- C-02: AC features near 13.5 and 37 K are called background or instrumental without a blank run.
- D-07: Fig. 5 has no measured points; label it schematic.
- A-02, A-03: no Rexp or chi-square; lattice values differ between text and table.
- A-05: the preprint of [39] reports XPS valence states, not antisite disorder. A-06: Mn3+ from antisites is not shown.
- B-01: onset is nearer 40 K. B-06: only a 2 K loop shown. B-07: no isotherms between 20 and 50 K. B-08: the first step is near 0.9 kOe, not 0.5 kOe.
- B-05: [38] is cited for a theory on Mn2Sb2Te5; [40] is the theory paper.
- C-10: Fig. 3d plots the reciprocal of its label and uses f where the text defines 2 pi f; with 2 pi f, Ea = 0.63 meV and T0 = 9.90 K.
- D-02: the 0 T / 9 T difference does not begin at 18 K. D-04: beta is in J mol-1 K-4; the inset is in Fig. 4, not Fig. 3. D-05: theta_D is 169 K, not 116 K. D-06: gamma is about 70 times the carrier estimate.
- F-01: [39] reported antiferromagnetism, not FM order. F-02: [39] already reported a spin-glass signature near 11 K. F-03: [40] predicts a Dirac semimetal, not gapped Dirac states, for the favoured stacking. F-04: node energy is given as 7 and 0.7 meV. F-08: Bi substitution is a reasonable but untested route.
- Cosmetic: "Fig. 3b" for the magnetisation loop (E-04) should be Fig. 2d; refs [32] and [66] are duplicates; "Wycoff" in the table.

## 6. References

[39] (preprint) supports the growth recipe but not the FM or antisite-XPS statements. [26] (preprint) does not report the topological Hall effect attributed to it. [40] (abstract) calls the favoured-stacking Mn2Sb2Te5 a Dirac semimetal. [38] (abstract) is a Mn2Bi2Te5 experiment. [49], [33], [64] (preprints) support their uses; [51] and [63] support them in part. [56] (book) was not read, so the canonical range in C-06 is unverified [C-012].

## 7. Methods

Sound: documented growth, two-orientation magnetometry, nine-frequency AC data, gamma and beta that reproduce from the inset. Gaps: structural model and composition, moment and Curie-Weiss analysis, narrow frequency window with the exponent omitted, no lattice reference for Cp, no rho_xx or Hall decomposition, data on request only.

## 8. What would settle the open questions

Smallest set first; items 1 to 3 address the Weyl, magnetic-state and structure issues.

1. Publish rho_xx and rho_xy with thickness and units; decompose into ordinary, anomalous and residual parts.
2. Pulsed-field M(H) to saturation and zero-field neutron diffraction.
3. Correct the atomic coordinates; add composition (ICP or EDS) and bond lengths.
4. AC susceptibility from 0.1 Hz with DC bias, aging and memory; report z nu, T_SG, tau0.
5. Magnetic heat capacity and entropy against a lattice reference.
6. ARPES or quantum oscillations for the Fermi level.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: antisite disorder, 22% and 15% | established in part |
| B-09: field-induced ferromagnetism | established in part |
| C-05: reentrant from a ferromagnetic state | established in part |
| C-11: spin-glass state | established in part |
| D-01: no long-range order from heat capacity | established in part |
| E-03: anomalous Hall effect | established |
| E-06: magnetisation strongly affects transport | established in part |
| F-09: disorder explains contrast with the Bi compound | established in part |
| F-10: compelling platform for magnetism and topology | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Growth recipe | 1 | Supported | none | High |
| A-02 | Space group and XRD match | 1 | Partially Supported | Minor | Medium |
| A-03 | Lattice parameters | 1 | Partially Supported | Minor | High |
| A-04 | Antisite occupancies | 2 | Partially Supported | Major | High |
| A-05 | Disorder reported by XPS | 1 | Unsupported | Minor | Medium |
| A-06 | Mixed valence from antisites | 2 | Unsupported | Minor | Medium |
| B-01 | Onset temperature | 1 | Partially Supported | Minor | High |
| B-02 | Easy axis | 1 | Supported | none | Medium |
| B-03 | ZFC/FC irreversibility | 1 | Supported | none | High |
| B-04 | High-field convergence | 1 | Supported | none | Medium |
| B-05 | Theory cited for field-driven FM | 1 | Unsupported | Minor | Medium |
| B-06 | Hysteresis up to 20 K | 1 | Partially Supported | Minor | High |
| B-07 | Paramagnetic above 20 K | 1 | Partially Supported | Minor | Medium |
| B-08 | Two-step magnetization | 2 | Partially Supported | Minor | High |
| B-09 | Field-induced ferromagnetism | 2 | Partially Supported | Major | High |
| C-01 | Two susceptibility peaks | 1 | Supported | none | High |
| C-02 | Minor features as artefacts | 2 | Unsupported | Minor | Medium |
| C-03 | Tf shifts with frequency | 1 | Supported | none | Medium |
| C-04 | No shift at Tc | 1 | Supported | none | Medium |
| C-05 | Reentrant spin glass | 2 | Partially Supported | Major | Medium |
| C-06 | Mydosh parameter | 1 | Supported | none | Medium |
| C-07 | Critical slowing-down fit | 2 | Unsupported | Major | High |
| C-08 | Clusters from tau0 | 2 | Unsupported | Major | High |
| C-09 | Arrhenius fails | 1 | Supported | none | High |
| C-10 | Vogel-Fulcher parameters | 1 | Contradicted | Minor | High |
| C-11 | Spin-glass state | 2 | Partially Supported | Major | Medium |
| D-01 | No long-range order | 2 | Partially Supported | Major | Medium |
| D-02 | Field deviation near 18 K | 1 | Partially Supported | Minor | High |
| D-03 | Negligible field effect | 2 | Contradicted | Minor | High |
| D-04 | Gamma and beta | 1 | Partially Supported | Cosmetic | High |
| D-05 | Debye temperature | 1 | Contradicted | Minor | High |
| D-06 | Enhanced gamma | 2 | Partially Supported | Minor | Medium |
| D-07 | Phase diagram | 2 | Unsupported | Minor | High |
| E-01 | Hole carriers | 1 | Supported | none | Medium |
| E-02 | Carrier concentration | 2 | Contradicted | Minor | Medium |
| E-03 | Anomalous Hall effect | 1 | Supported | none | Medium |
| E-04 | AHE is magnetic | 1 | Supported | none | Medium |
| E-05 | Steps align | 1 | Supported | none | Medium |
| E-06 | Magnetization strongly affects transport | 2 | Partially Supported | Major | Medium |
| E-07 | No topological Hall signature | 2 | Partially Supported | Major | Medium |
| F-01 | [39] shows FM order | 1 | Contradicted | Minor | High |
| F-02 | Novelty on site mixing | 1 | Partially Supported | Minor | Medium |
| F-03 | Predicted structure and gapped states | 1 | Contradicted | Minor | Medium |
| F-04 | Weyl point energy | 1 | Contradicted | Minor | High |
| F-05 | Topological Hall in Mn(Bi,Sb)2Te4 | 1 | Contradicted | Major | Medium |
| F-06 | Fermi energy estimate | 2 | Partially Supported | Minor | Medium |
| F-07 | Why Weyl is elusive | 2 | Unsupported | Major | High |
| F-08 | Bi substitution route | 1 | Partially Supported | Minor | Medium |
| F-09 | Disorder explains contrast with Bi analogue | 2 | Partially Supported | Major | Medium |
| F-10 | Platform for topology | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | A. Saxena and V. P. S. Awana, Growth and characterization of the magnetic topological insulator candidate Mn2Sb2Te5, J. Phys.: Condens. Matter 36, 085704 (2023) | full_text | confirmed |
| C-002 | S. H. Lee et al., Evidence for a Magnetic-Field-Induced Ideal Type-II Weyl State in Antiferromagnetic Topological Insulator Mn(Bi1-xSbx)2Te4, Phys. Rev. X 11, 031032 (2021) | full_text | confirmed |
| C-003 | V. K. Anand, D. T. Adroja, and A. D. Hillier, Ferromagnetic cluster spin-glass behavior in PrRhSn3, Phys. Rev. B 85, 014418 (2012) | full_text | confirmed |
| C-004 | C. V. Topping and S. J. Blundell, A.C. susceptibility as a probe of low-frequency magnetic dynamics, J. Phys.: Condens. Matter 31, 013001 (2019) | full_text | confirmed |
| C-005 | H. Li et al., Glassy magnetic ground state in layered compound MnSb2Te4, Sci. China Mater. 65, 477 (2022) | full_text | confirmed |
| C-006 | G. Shi et al., Anomalous Hall Effect in Layered Ferrimagnet MnSb2Te4, Chin. Phys. Lett. 37, 047301 (2020) | full_text | confirmed |
| C-007 | F. Lupke et al., Anti-site defect-induced disorder in compensated topological magnet MnBi2-xSbxTe4, Commun. Mater. 4, 82 (2023) | full_text | confirmed |
| C-008 | S. V. Eremeev, M. M. Otrokov, A. Ernst, and E. V. Chulkov, Magnetic ordering and topology in Mn2Bi2Te5 and Mn2Sb2Te5 van der Waals materials, Phys. Rev. B 105, 195105 (2022) | abstract | confirmed |
| C-009 | L. Cao et al., Growth and characterization of the dynamical axion insulator candidate Mn2Bi2Te5 with intrinsic antiferromagnetism, Phys. Rev. B 104, 054421 (2021) | abstract | confirmed |
| C-010 | B. H. Toby, R factors in Rietveld analysis: How good is good enough?, Powder Diffraction 21, 67 (2006) | abstract | confirmed |
| C-011 | N. Nagaosa, J. Sinova, S. Onoda, A. H. MacDonald, and N. P. Ong, Anomalous Hall effect, Rev. Mod. Phys. 82, 1539 (2010) | full_text | confirmed |
| C-012 | J. A. Mydosh, Spin Glasses: An Experimental Introduction (CRC Press, 2014) | none | unverified |

## Appendix C: Limits of this review

- Only arXiv v1 was reviewed; the journal version (10.1088/1361-648X/ae55f2) was not read.
- [38] and [40] were read as abstracts only; [56] not read (the canonical range in C-06 is unverified); C-010 read as abstract only; [39], [26], [49], [51], [33], [63], [64] and the Hall review were read as preprints. F-01, F-05 and A-05 rest on preprint versions.
- The remaining background references were checked for bibliographic record only.
- Values read from figures carry the reading uncertainty of embedded images at 120-190 dpi native resolution. The refit of the dynamic data uses Tf read from Fig. 3d.
- The typical Sb-Te and Mn-Te bond length used in A-04 is from the reviewer's knowledge.
- No raw data were available; no supplementary material exists.
