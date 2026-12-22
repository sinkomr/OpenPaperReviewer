# Review of "High-Entropy A-Site Disorder Enhances Oxygen Evolution Reaction Activity and Stability in Nickelate Thin Films"

| | |
|---|---|
| Paper | arXiv:2611.02796v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows epitaxial (La,Pr,Nd,Sm,Eu)NiO3 films on three substrates and reports that tensile strain brings Ruddlesden-Popper (RP) faults, a lower Ni valence, a changed O K pre-edge, DFT shifts of rare-earth 4f states, higher oxygen-evolution (OER) activity and, against LaNiO3, better stability. The measured strain dependence of valence, pre-edge, transport and activity, the modest calculated 4f shift, and the smaller loss of crystalline thickness than in one LaNiO3 film, stand. Parts of the mechanism and of the framing need narrowing: enhanced RE 4f/O 2p/Ni 3d hybridization is inferred without any calculation or measurement of it (D-05), the strain dependence of RP faults rests on single images (A-07, A-08), and the role of A-site disorder named in the title is not isolated, because no control varies disorder at matched average cation size (E-08). No finding is rated Critical.

**In plain language.** Stretching these thin crystal films makes them noticeably better at producing oxygen from water. The test film also wore less than a comparison film made of a simpler material. The paper's explanation of why, involving the mix of five rare-earth elements and their inner electrons, is only partly demonstrated.

## 2. What the paper establishes

- Films are epitaxial and, within map resolution, coherently strained, with flat surfaces and no visible cation clustering in the region mapped (A-01, A-03 to A-06).
- The average Ni valence falls from the compressive to the tensile films, seen in L2 fits, L3 line shape and resistivity (B-01, B-03).
- Valence-band spectra do not change with strain (D-01). The O K pre-edge moves down by about 0.2 eV, raising low-energy intensity (D-02), opposite to what Ni reduction alone predicts (D-03).
- In the calculations, low-lying 4f states move modestly toward the Fermi level (D-04).
- The tensile films carry several times the OER current of the LAO film and show clearer Ni redox peaks (E-01, E-02); among the three films, the LSAT one carries most (E-03).
- After 15 h the (5A)NiO3/LSAT film loses about 2 nm of diffracting thickness against about 4.5 nm for a LaNiO3/LSAT film, despite passing more current; a rough reading of the fringe spacing agrees (F-01 to F-04).
- The cited statements on substitution-induced vacancies and prior synthesis hold (G-01, G-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Enhanced hybridization is not shown (D-05)
The abstract states that calculations suggest tensile strain shifts 4f states and so enhances RE 4f/O 2p/Ni 3d hybridization. No overlap, bonding, charge or O-projected analysis versus strain is presented. In the perovskite model (Fig. 3b) the p and d projections show no strain shift while the f peak moves; in the RP model (Fig. 3c) they move toward the f peak, which makes stronger coupling possible without measuring it. Fig. 3d is a schematic; the cited analogue is Ce single atoms on CoO [C-018]. The shift itself stands (D-04), and the body also uses the weaker wording that the states "may modify" Ni-O interactions (p. 8). A strain-dependent COHP analysis or a computed O K spectrum would test the stronger statement.

#### I-2: RP-fault strain dependence rests on single images (A-07, A-08)
One image per substrate, from about 18 nm films rather than the films tested; no counted density. Calculations (Fig. 2d) and the valence trend point the same way, but the ordering LSAT < STO is not shown, yet is used to explain valence and activity. Count faults over stated areas on the tested films.

#### I-3: One film per condition cannot fix an optimum strain (E-04)
The LSAT film is highest, but after five cycles LSAT and STO give 487 and 457 µA/cm², about 7 % apart, after LSAT fell 23 % from cycle 1. The interpretation that moderate strain is best needs replicates and more strain states.

#### I-4: Cause of the activity is not isolated (E-06)
Structure, valence, spectra and conductivity all change together with substrate. The body says individual contributions cannot be determined (pp. 9, 12); the abstract states that the coupled changes, including the hybridization, "lead to" higher activity.

#### I-5: Disorder is never varied (E-08, G-04)
The only control made for this work is one LaNiO3 film. Partial substitution of La already raises activity through oxygen vacancies without high entropy [C-004]. NdNiO3 and two- or three-cation films of matched average radius would separate disorder from size and vacancy effects. What stands: tensile (5A) films are active, and the LSAT one beats one LaNiO3 film in current and thickness retention.

#### I-6: Literature benchmark is not like for like (E-07)
All plotted literature points are lower, and the LaNiO3 values of ref. 23 check out [C-003]. But they are five selected studies, not "most reported", with 5 nm (NdNiO3, ref. 24 [C-011]) and 10 nm (ref. 23) films against 13 nm, and unmatched protocols. Values from refs. 8, 24, 25 and 38 were not verified.

## 4. Minor and cosmetic points

- A-02: the tensile strains +1.75/+2.72 % correspond to a bulk parameter near 3.80 Å, not the stated 3.814 Å, which gives +1.42/+2.39 % (and -0.63 % on LAO with the quoted 3.79 Å, against -0.39 %). Table I of ref. 18 has both 3.814 (a_pc mean) and 3.801 (c_pc mean) [C-001].
- D-02: the total pre-edge gain is small (about 4-15 % in area, digitised by this review) and normalisation is unstated.
- D-04: the 4f shift is about 0.3 eV in the total peak, mostly Pr, at U(4f) below the 5-6.5 eV the paper's SI calls typical; one cation arrangement.
- D-06: the Fig. S6 caption's 0.5 eV shift is not borne out by Fig. 3b or S7.
- D-07: in Fig. S8 La does not shift, and the marked Eu peak is occupied.
- D-08: no shift guides for U(RE) < U(Ni).
- C-01: Fig. 2d zeroes each phase separately and gives no energy unit; it shows a trend, not relative stability.
- B-02: Ni valences carry no uncertainty; the Ni2+ standard differs from that of the cited reference [C-016].
- B-04: fault, vacancy and direct-strain contributions to resistivity are not separated.
- E-05: redox-peak size does not track the Ni2+ fraction.
- E-09: the ~100 µA/cm² value attributed to ref. 39 could not be checked (Cannot Evaluate).
- G-03: the strain comparison for NdNiO3 was not confirmed from the abstract of ref. 27 [C-007].
- Also: the LAO film is 11 nm in one place and 13 nm elsewhere; its c (about 3.90 Å, against 3.820 Å in ref. 21 [C-002]) is unexplained; refs. 20 and 39 are the same work; Fig. S1a labels (100)-(300) where the text discusses (001)-(003).

## 5. Concerns raised at intake

None (standard review).

## 6. References

The 51 main-text records match; one (ref. 34) has a published correction that affects nothing here. Refs. 10, 13, 18, 21 and 23 were read in full and support their use; the abstracts of 25, 26 and 33 support theirs. Refs. 28 and 35 support their use in part. Refs. 8, 38 and 39, the plotted values of 24 and 25, and the strain statement of 27 could not be verified. SI references were not checked.

## 7. Methods

Sound: epitaxy checked by reciprocal-space maps; valence direction from independent observables; all CV cycles shown; structural wear measured by XRD against a LaNiO3 film; a U scan reported. Gaps: no replicates; iR value, scan rate, electrode area and reference calibration unstated; XAS normalisation, detection mode and fit errors unstated; low-U, single-arrangement DFT with no bonding analysis; data only on request.

## 8. What would settle the open questions

1. Matched-radius, low-entropy and single-cation control films on the same substrates.
2. Strain-dependent COHP or a computed O K spectrum at U typical of 4f states.
3. At least three films per substrate with full electrochemical protocol and active-area estimate.
4. Counted RP-fault density on the tested films; oxygen-annealing series at fixed strain.
5. Stated bulk lattice parameter, XAS normalisation, and deposited data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-07: tensile strain promotes RP faults | established in part |
| B-01: Ni valence falls with tensile strain | established |
| D-02: more low-energy unoccupied states | established |
| D-04: 4f states shift toward E_F (DFT) | established (as a calculated, modest shift) |
| D-05: enhanced 4f/O/Ni hybridization | established in part (shift only; hybridization not shown) |
| E-01: tensile films more active than LAO | established |
| E-03: LSAT most active | established (for the three films) |
| E-06: coupled changes cause the activity | established in part |
| E-07: above single-A-site literature films | established in part |
| E-08: A-site disorder enhances activity and stability | established in part |
| F-03: more resistant than LaNiO3 | established |
| G-04: disorder and strain jointly tune defects and states | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | coherent strain | 1 | Supported | none | Medium |
| A-02 | strain values | 1 | Contradicted | Minor | High |
| A-03 | XRD quality | 1 | Supported | none | High |
| A-04 | as-grown roughness | 1 | Supported | none | Medium |
| A-05 | out-of-plane parameter | 1 | Supported | none | High |
| A-06 | A-site uniformity | 1 | Supported | none | Medium |
| A-07 | strain and RP faults | 2 | Partially Supported | Major | Medium |
| A-08 | fault density ordering | 2 | Unsupported | Major | High |
| B-01 | Ni valence trend | 2 | Supported | none | Medium |
| B-02 | Ni valence values | 2 | Partially Supported | Minor | Medium |
| B-03 | transport | 1 | Supported | none | High |
| B-04 | origin of resistivity rise | 2 | Partially Supported | Minor | Medium |
| C-01 | RP energetics | 2 | Partially Supported | Minor | Medium |
| D-01 | valence band | 1 | Supported | none | Medium |
| D-02 | O K pre-edge | 2 | Supported | none | Medium |
| D-03 | beyond valence | 2 | Supported | none | Medium |
| D-04 | 4f shift in DFT | 2 | Supported | none | Medium |
| D-05 | 4f/O/Ni hybridization | 2 | Partially Supported | Major | Medium |
| D-06 | size of shift | 2 | Contradicted | Minor | Medium |
| D-07 | RP element-resolved shifts | 2 | Contradicted | Minor | High |
| D-08 | U robustness | 2 | Partially Supported | Minor | Medium |
| E-01 | strain and activity | 2 | Supported | none | Medium |
| E-02 | redox features | 1 | Supported | none | High |
| E-03 | LSAT as most active | 2 | Supported | none | Medium |
| E-04 | optimum tensile strain | 2 | Unsupported | Major | Medium |
| E-05 | Ni2+ and redox charge | 2 | Partially Supported | Minor | Medium |
| E-06 | cause of activity | 2 | Partially Supported | Major | Medium |
| E-07 | literature benchmark | 2 | Partially Supported | Major | Medium |
| E-08 | role of disorder | 2 | Partially Supported | Major | High |
| E-09 | comparison with Patel | 1 | Cannot Evaluate | Minor | Low |
| F-01 | chronoamperometry | 1 | Supported | none | High |
| F-02 | XRD thickness loss | 2 | Supported | none | Medium |
| F-03 | stability against LaNiO3 | 2 | Supported | none | Medium |
| F-04 | post-OER composition | 1 | Supported | none | Medium |
| G-01 | cited substitution result | 1 | Supported | none | High |
| G-02 | prior synthesis | 1 | Supported | none | High |
| G-03 | cited RP behaviour | 1 | Partially Supported | Minor | Medium |
| G-04 | joint tuning by disorder and strain | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | doi:10.1063/1.5133710 | full_text | confirmed |
| C-002 | doi:10.1103/physrevmaterials.7.115802 | full_text | confirmed |
| C-003 | doi:10.1021/jacs.5b11713 | full_text | confirmed |
| C-004 | doi:10.1002/adfm.201803712 | full_text | confirmed |
| C-005 | doi:10.1021/acsami.8b21301 | abstract | confirmed |
| C-006 | doi:10.1021/acs.jpclett.0c01426 | abstract | confirmed |
| C-007 | doi:10.3390/sym14030464 | abstract | unverified |
| C-008 | doi:10.1063/5.0146005 | abstract | unverified |
| C-009 | doi:10.1002/adfm.201902449 | abstract | unverified |
| C-010 | doi:10.1038/s41563-020-00877-1 | metadata | unverified |
| C-011 | doi:10.1039/d3cc00325f | full_text | confirmed |
| C-012 | doi:10.1002/eem2.12119 | abstract | confirmed |
| C-013 | doi:10.1021/ja407115p | abstract | corrected |
| C-014 | doi:10.1002/adma.201806296 | abstract | corrected |
| C-015 | doi:10.1021/acs.nanolett.6b03986 | abstract | confirmed |
| C-016 | doi:10.1126/sciadv.abe2866 | full_text | confirmed |
| C-017 | doi:10.1021/jacs.5c08872 | abstract | confirmed |
| C-018 | doi:10.1002/adma.202302462 | abstract | confirmed |

## Appendix C: Limits of this review

- Ref. 8 was reached only as a record, and refs. 24-27, 33, 35, 38, 39 and the two protocol papers (C-013, C-014) only as abstracts; some repository and publisher hosts were not allowed by the session's network settings.
- No raw data, DFT input files or fit outputs were available.
- Values read from plots carry the stated reading errors; pre-edge areas come from colour-based digitisation of overlapping curves and depend on the baseline chosen.
- Statements about typical film-to-film scatter and about tensile strain narrowing nickelate bandwidth are expert judgement, not verified sources.
- Supplementary material was included in the PDF and read.
