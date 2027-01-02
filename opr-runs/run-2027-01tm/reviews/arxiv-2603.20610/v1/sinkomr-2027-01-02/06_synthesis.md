# Review of "Intrinsic Topological Weyl Phase Transition Induced by a Magnetostructural Transformation in a Kagome Magnet"

| | |
|---|---|
| Paper | arXiv:2603.20610, v1 |
| Notices on the paper | none found on the arXiv listing or by the record lookup of the journal DOI |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. It reviews arXiv v1; the journal version listed on arXiv was not opened.

## 1. Summary

The paper reports neutron diffraction, magnetometry and Hall data on polycrystalline Mn3Ga, with DFT, and concludes that a magnetostructural transition near 295 K switches the material between two Weyl states. The structural side holds: magnetic order below 485 K, and a monoclinic distortion near room temperature, are well shown, as are a sign change and a change of size in the anomalous Hall conductivity. The topological side is much weaker. The Weyl nodes exist only in calculations, whose spin structures are not uniquely fixed by the powder data. The calculation does not reproduce the Hall enhancement the text attributes to it. The "topological Hall effect" is a fit residual with ordinary explanations left open. The main reason is that no measurement here is sensitive to Weyl nodes or to spin chirality.

**In plain language.** The material does change its crystal shape and magnetism near room temperature, and its electrical Hall signal changes with it. The claim that this is a switch between two kinds of "topological" electronic states comes from computer calculations, not from measurement. Some of the calculated numbers do not show what the text says they show.

## 2. What the paper establishes

- Magnetic order of the inverse-triangular 120° type below about 485 K, with a lattice anomaly and about 2.06 µB per Mn (B-01, B-02, B-04).
- A monoclinic distortion near 295 K, seen in lattice parameters, Rietveld comparison and magnetisation (C-01, A-02, C-03), with a MnO impurity identified (C-07).
- The Hall-tensor components and Weyl-node multiplicities allowed by each symmetry (D-02, D-04), and a Fermi-level shift consistent with earlier work (F-02).
- A large AF-type Hall step at 350 K (E-04), and a sign change of the Hall conductivity with about twice the magnitude at 100 K (E-02).

The high-Q comparison of monoclinic and orthorhombic fits, the identification of the impurity, and the disclosure that the processed Hall branches are not independent are well done.

## 3. Main problems

### 3.1 Critical

#### I-1: The topological Hall effect is not established (E-06, E-07)

The signal is what remains after subtracting R0 H and a term proportional to magnetisation, both fitted above 26 kOe and not tabulated. At 350 K the same analysis needs a further magnetisation-independent antiferromagnetic term (Fig. 8a,b); at 100 K that term is dropped without a test. Fig. 7c shows Hall steps of opposite sign competing at 200–300 K. Two anomalous Hall channels with different switching fields produce such humps without any spin chirality [C-004] [C-005]; the paper cites both works for the "hallmark". The refined structure is coplanar, and the field-induced canting is a proposal. The "anomalous phase with spin chirality" rests on the same residual. Minor Hall loops, a two-component fit, and in-field neutron data would decide.

### 3.2 Major

#### I-2: The transport data are presented as experimental proof of a Weyl-node reconstruction (E-03)

A polycrystal Hall measurement gives one averaged number per field. It does not locate Weyl nodes. The paper fits the 100 K anomalous Hall resistivity as proportional to magnetisation (Fig. 8c,d), so the larger signal tracks the larger net moment. The calculation does not supply the proof: at the Fermi level it shows no enhancement (Fig. 5b,d; see I-3), and the paper does not give the calculated Hall sign relative to the net moment for both phases. Ref. [25] saw the sign change in polycrystalline Mn3Ga and explained it without invoking Weyl nodes [C-003]. What is shown, a sign and size change (E-02), is compatible with a changed electronic and magnetic state; the title and abstract do not rest on the stronger statement. Resolving it needs spectroscopy or single-crystal, direction-resolved Hall data.

#### I-3: The calculated Hall conductivities do not say what the text says (D-05; D-01, minor)

Values digitised from the vector paths of Fig. 5 at the Fermi level:

| Phase | σzx (S/cm) | σyz (S/cm) | in-plane magnitude (S/cm) |
|---|---|---|---|
| hexagonal | 347 | 0 | 347 |
| monoclinic | 199 | −201 | 283 |

So the emergence of σyz comes with a smaller total, not an "enhancement of the total AHC". The result depends on where the Fermi level sits: 50 meV either way the monoclinic value is larger. The hexagonal value is about four times the 81 S/cm of ref. [29] for Mn3Ga [C-001], which the text calls slightly different. The curves oscillate strongly in energy and no k mesh or convergence test for the Hall conductivity is given. A converged calculation with a powder average would settle both.

#### I-4: The magnetic structures that feed the calculations are less fixed than stated (B-03, C-04)

Hexagonal phase: this review computed the powder-averaged magnetic intensities for the inverse-triangular structure at global spin angles of 0, 30, 60 and 90 degrees and found them identical. Powder data therefore cannot choose Cm′cm′ over Cmc′m′, yet the Hall-vector direction and node positions depend on it. Monoclinic phase: two models fit comparably and DFT picks one. Its net moment, 0.71 µB per Mn, exceeds the measured 0.25–0.33 µB per Mn at 50 kOe. Strong single-axis anisotropy in a powder could give about 0.36, so this does not refute the model, but the paper compares the magnetisation with the 2.56 µB ordered moment instead and does not address it.

#### I-5: The Weyl transition and the change of node type are calculations with limited support (D-06, D-07)

The two phases must differ in node multiplicity by symmetry, and Fig. 6 shows different node sets. But nodes are not tabulated, robustness to the unfixed spin angle is not tested, and "primary type-II" to a distinct state rests on one band cut in each phase. The supported form is: DFT on the two refined cells, with chosen spin structures, gives Weyl nodes of different number and arrangement, including at least one type-II pair before and one type-I pair after.

## 4. Minor and cosmetic points

- C-05: Table 2 shows Mn(2) and Mn(3) nearly cancelling (sum 0.41 µB) with Mn(1) carrying the net moment; the text says Mn(1) and Mn(2) cancel and Mn(3) carries it.
- B-05: the weak 350 K moment is allowed only perpendicular to a_H, not along it; Sec. 2.4 also says σyz where Fig. 5b has σzx.
- E-01: MR is not linear at 300–350 K, and refs. [37], [38] do not report linear MR as a Weyl signature.
- E-05: larger low-field peaks at 200–300 K are not discussed.
- E-08: R0, S_A, their errors and fit-window dependence are missing.
- C-02: the three-peak fit has areas near 1:1.4:2; hexagonal coexistence is not excluded.
- C-06: magnetisation should be compared with the spontaneous moment, not the ordered moment.
- B-06: DFT compares only the opposite-chirality structure.
- F-01: the annihilation statement matches ref. [17], with "may"; ref. [7] is cited.
- A-03: causes of the higher transition temperature are not separated.
- F-03: rarity is not demonstrated. F-04: the application outlook is too vague to test.
- D-03 (cosmetic): the degenerate plane is k_z = π/c, not 2π/c.
- A-01 (cosmetic): x = 2.94 is a 2.0 % deficiency, not 2.3 %.
- Methods wording for antisymmetrisation omits the field reversal; Fig. 7d axis says σyx, caption σxy.

## 6. References

Refs. [13], [15], [17], [25], [45], [48], [11] and [22] support their use. [29] supports the Fermi-level shift but not the agreement claimed for the Hall conductivity. [40] and [41] describe the hump signature and warn against reading it as proof of topological Hall effect. [37] and [38] do not support linear MR; [36] does, for a different film at low temperature. [23] and [24] were read as abstracts only and support part of what they are cited for. [7] and [21] could not be read.

## 7. Methods

Diffraction coverage and the structural comparison are sound. Magnetic-structure uniqueness is not discussed. Net moments from neutrons and magnetometry are not reconciled. The Hall decomposition lacks coefficients, errors and tests for a second channel. The DFT lacks convergence information and a node table. Transport bars had a separate heat treatment and no reported diffraction. Data are said to be on Zenodo; the record could not be read.

## 8. What would settle the open questions

Smallest set for the Critical finding:

1. Hall and magnetisation minor loops with a two-component fit, and in-field evidence of non-coplanar order (I-1).

Then:

2. Direction-resolved anomalous Hall data on single crystals, or ARPES, in both phases (I-2).
3. Converged AHC and node tables for both phases, including Cmc′m′ (I-3, I-4, I-5).
4. High-field magnetisation of the neutron powder, or polarised neutrons (I-4).
5. R0, S_A with uncertainties; diffraction of the transport bars.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: antiferromagnetic order below 485 K | established |
| B-03: Cm′cm′ structure | established in part |
| C-01: monoclinic transition near room temperature | established |
| C-04: canted structure with 0.71 µB/Mn net moment | established in part |
| D-06: topological Weyl phase transition | established in part |
| D-07: type-II to distinct Weyl state | established in part |
| E-02: AHC sign reversal and doubling | established |
| E-06: appearance of topological Hall effect | not established |

The introduction's statement that transport is experimental proof of the Weyl reconstruction (E-03) is also not established. It is rated Major, not as a headline claim, since the title and abstract do not depend on it.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Composition and deficiency | 1 | Partially Supported | Cosmetic | High |
| A-02 | Transition temperature | 2 | Supported | none | High |
| A-03 | Why the transition temperature is higher | 2 | Partially Supported | Minor | Medium |
| B-01 | Ordering at 485 K | 1 | Supported | none | High |
| B-02 | Spin-lattice coupling | 1 | Supported | none | Medium |
| B-03 | Cm′cm′ assignment | 2 | Partially Supported | Major | High |
| B-04 | Better than the previous model | 2 | Supported | none | High |
| B-05 | Direction of the weak moment | 1 | Contradicted | Minor | High |
| B-06 | DFT support for Cm′cm′ | 1 | Partially Supported | Minor | Medium |
| C-01 | Monoclinic transition | 2 | Supported | none | High |
| C-02 | Three-peak argument | 1 | Partially Supported | Minor | Medium |
| C-03 | Distortion modes | 1 | Supported | none | Medium |
| C-04 | Canted structure and its net moment | 2 | Partially Supported | Major | Medium |
| C-05 | Which sublattice carries the net moment | 1 | Contradicted | Minor | High |
| C-06 | Magnetisation shortfall | 1 | Partially Supported | Minor | High |
| C-07 | MnO kink | 1 | Supported | none | Medium |
| D-01 | Agreement with the earlier calculation | 2 | Contradicted | Minor | High |
| D-02 | Hall tensor symmetry | 1 | Supported | none | High |
| D-03 | Degenerate plane | 1 | Contradicted | Cosmetic | High |
| D-04 | Weyl quartets | 1 | Supported | none | High |
| D-05 | Calculated AHC enhancement | 2 | Contradicted | Major | Medium |
| D-06 | Weyl transition | 3 | Partially Supported | Major | Medium |
| D-07 | Type-II to distinct state | 3 | Partially Supported | Major | Medium |
| E-01 | Linear MR | 1 | Contradicted | Minor | High |
| E-02 | AHC sign and size | 2 | Supported | none | Medium |
| E-03 | Transport as proof of Weyl reconstruction | 3 | Unsupported | Major | High |
| E-04 | AFM Hall term at 350 K | 2 | Supported | none | Medium |
| E-05 | Where humps occur | 1 | Partially Supported | Minor | Medium |
| E-06 | Topological Hall effect | 2 | Unsupported | Critical | Medium |
| E-07 | Chiral phase | 2 | Unsupported | Major | Medium |
| E-08 | Hall decomposition fit | 1 | Partially Supported | Minor | Medium |
| F-01 | Weyl annihilation in Mn3Sn | 1 | Partially Supported | Minor | Medium |
| F-02 | Fermi-level shift | 1 | Supported | none | High |
| F-03 | Rarity | 3 | Partially Supported | Minor | Low |
| F-04 | Outlook | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhang et al., Strong anisotropic anomalous Hall effect and spin Hall effect in the chiral antiferromagnetic compounds Mn3X, Phys. Rev. B 95, 075128 (2017) | full_text | confirmed |
| C-002 | Yang et al., Topological Weyl semimetals in the chiral antiferromagnetic materials Mn3Ge and Mn3Sn, New J. Phys. 19, 015008 (2017) | full_text | confirmed |
| C-003 | Liu et al., Transition from anomalous Hall effect to topological Hall effect in hexagonal non-collinear magnet Mn3Ga, Sci. Rep. 7, 515 (2017) | full_text | confirmed |
| C-004 | Gerber, Interpretation of experimental evidence of the topological Hall effect, Phys. Rev. B 98, 214440 (2018) | full_text | confirmed |
| C-005 | Kimbell et al., Challenges in identifying chiral spin textures via the topological Hall effect, Commun. Mater. 3, 19 (2022) | full_text | confirmed |
| C-006 | Ali et al., Large, non-saturating magnetoresistance in WTe2, Nature 514, 205 (2014) | full_text | confirmed |
| C-007 | Huang et al., Observation of the chiral-anomaly-induced negative magnetoresistance in 3D Weyl semimetal TaAs, Phys. Rev. X 5, 031023 (2015) | full_text | confirmed |
| C-008 | Takiguchi et al., Quantum transport evidence of Weyl fermions in an epitaxial ferromagnetic oxide, Nat. Commun. 11, 4969 (2020) | full_text | confirmed |
| C-009 | Boeije et al., Structural and magnetic properties of hexagonal (Mn,Fe)3-δGa, J. Magn. Magn. Mater. 433, 297 (2017) | abstract | confirmed |
| C-010 | Song et al., Observation of structural distortion and topological Hall effect in noncollinear antiferromagnetic hexagonal Mn3Ga magnets, Appl. Phys. Lett. 119 (2021) | abstract | confirmed |
| C-011 | Niida, Hori, Nakagawa, Magnetic properties and crystal distortion of hexagonal Mn3Ga, J. Phys. Soc. Jpn. 52, 1512 (1983) | abstract | confirmed |
| C-012 | Nakatsuji, Kiyohara, Higo, Large anomalous Hall effect in a non-collinear antiferromagnet at room temperature, Nature 527, 212 (2015) | metadata | unverified |
| C-013 | Du et al., Consecutive topological phase transitions and colossal magnetoresistance in a magnetic topological semimetal, npj Quantum Mater. 7, 65 (2022) | full_text | confirmed |
| C-014 | Li et al., Field-linear anomalous Hall effect and Berry curvature induced by spin chirality in the kagome antiferromagnet Mn3Sn, Nat. Commun. 14, 1642 (2023) | full_text | confirmed |
| C-015 | Soluyanov et al., Type-II Weyl semimetals, Nature 527, 495 (2015) | full_text | confirmed |
| C-016 | Nayak et al., Large anomalous Hall effect driven by a nonvanishing Berry curvature in the noncolinear antiferromagnet Mn3Ge, Sci. Adv. 2, e1501870 (2016) | full_text | confirmed |
| C-017 | Lee et al., Evidence for a magnetic-field-induced ideal type-II Weyl state in antiferromagnetic topological insulator Mn(Bi1-xSbx)2Te4, Phys. Rev. X 11, 031032 (2021) | abstract | confirmed |
| C-018 | Krén and Kádár, Neutron diffraction study of Mn3Ga, Solid State Commun. 8, 1653 (1970) | metadata | unverified |

## Appendix C: Limits of this review

- The published journal version and its supplement were not opened.
- The Zenodo data record was not read (HTTP 429 twice); all values come from the PDF.
- Refs. [22], [23], [24] were read as abstracts only; [7] and [21] as records only. A repository copy of [23] was blocked by the session's network policy.
- Most sources were read as arXiv versions, by text search around the cited points.
- The powder-intensity, moment-vector, symmetry and powder-average estimates are this review's own calculations, not checked by a second person.
- Rietveld fits and DFT were not re-run.
- Phase 7 rechecked, in a separate context, the main calculations and sources behind the Critical and Major findings and the Contradicted verdicts; it was done by an AI agent, not a person.
