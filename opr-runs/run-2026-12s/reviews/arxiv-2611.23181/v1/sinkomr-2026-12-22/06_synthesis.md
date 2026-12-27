# Review of "Multiple Field-Induced Transitions, Magnetocaloric Response and Anisotropic Magnetotransport in Orthorhombic RAlGe (R = Dy, Ho)"

| | |
|---|---|
| Paper | arXiv:2611.23181v1 |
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

The paper reports magnetization, heat capacity, magnetocaloric and high-field transport measurements on single crystals of DyAlGe and HoAlGe. The central experimental picture holds: each compound has two zero-field transitions (30.5 and 6.6 K; 11.5 and 8 K), several field-induced transitions with the field along a, a low-field easy a-axis, and a HoAlGe magnetocaloric effect of about 23 J/kg-K at 7 T that an independent integration of the plotted magnetization reproduces. An independent study of the same compounds agrees on the sequence of transitions. No finding is rated Critical. The main problems are that the large Sommerfeld coefficients and the quoted entropies do not follow from the paper's own heat-capacity figures, that HoAlGe moments along b do not stay below those along a as stated, and that the Weyl-semimetal framing is not supported for these structures. Lesser errors include the HoAlGe c-axis magnetocaloric panel and the classification of field-induced transitions.

**In plain language.** The measurements of where these two materials change their magnetic state look sound and largely agree with another laboratory. Some numbers calculated from the data, especially those from the heat measurements, are wrong or not justified. One of the magnetic-cooling graphs does not match the data it should come from, and a reported quantum effect is not shown.

## 2. What the paper establishes

- Orthorhombic (Cmcm) single crystals with lattice constants that agree with an independent study (A-01, A-03).
- Two bulk transitions in each compound, seen in susceptibility, heat capacity and resistivity (B-01, B-02, D-01, F-06).
- Multiple metamagnetic transitions for B∥a in both (C-01, C-05); DyAlGe b and c are featureless to 7 T (C-02).
- A very likely first-order lower transition in HoAlGe (D-03); likely also in DyAlGe (D-04).
- Suppression of TN1 by field along a in DyAlGe and movement of the HoAlGe lower transition along c (B-08, B-09).
- Magnetocaloric values near TN1 of 3.5 (DyAlGe) and 23 J/kg-K (HoAlGe), largest magnitudes of about 4.75 and 23, with sign reversal along a (E-01, E-02, E-04, E-06). Integration of the vector curves of Figs. 4a and 6a gives 3.2 and about 25 J/kg-K.
- Saturated, field-polarized states along a (F-09), and several magnetic phases below 7 T in both phase diagrams (F-07).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Sommerfeld coefficient and correlations (D-08)

Fig. 7 labels γ ≈ 1000 (Dy) and 600 mJ/mol-K² (Ho). The DyAlGe line runs through the paramagnetic region, while CP/T at the lowest temperatures is below about 0.15 J/mol-K² (read), which bounds γ from above. The HoAlGe line spans both transitions. The cited TbAlGe study gives 88 mJ/mol-K² [C-005]. The evidence for enhanced correlations is not there. Resolution: a low-temperature analysis with a magnon term or a non-magnetic reference.

#### I-2: Recovered magnetic entropy (D-09, D-10)

The background is fitted to each compound's own heat capacity, with no range or parameters. Fig. 8d reaches about 15.8 J/mol-K for HoAlGe (about 67 % of R ln17), not the quoted 11.88 (50 %). Fig. 8b reaches about 6.2 for DyAlGe. The quoted numbers are the curve values at TN1, marked by dotted lines in Fig. 8, but the text presents them as the recovered entropy. With LuAlGe as reference, another study finds nearly 80 % of R ln16 (Dy, 70 K) and nearly all of R ln17 (Ho, 40 K) [C-001]. Resolution: subtract a non-magnetic analog.

#### I-3: HoAlGe anisotropy beyond low field (C-07, C-08)

The text says moments off a do not saturate and stay substantially lower. In Fig. 6b, M∥b reaches about 9.0 µB at 14 T, equal to M∥a (8.9). Along c the data stop at 7 T. At 7 T the b and c moments are lower than a. The a-axis is easy at low field, and DyAlGe is strongly uniaxial; for HoAlGe the anisotropy along b shows as a higher saturation field, not a lower saturation moment.

#### I-4: Weyl-family framing (F-10)

The cited prediction relies on broken inversion symmetry [C-003]; these compounds are reported as centrosymmetric, for which the cited GdAlGe study finds a nodal-line metal [C-002]. A calculation in [27] for non-magnetic YAlGe, said to be similar across the series, finds gapped nodal loops and a weak topological insulator [C-001]. Nothing topological is measured here. The statement should be narrowed to chemical-family membership.

## 4. Minor and cosmetic points

- E-07: the HoAlGe c-axis curves (Fig. 9f) do not follow from Fig. 6c. The mean over 10–15 K should be about 0.6 J/kg-K, against about 6 plotted; the same check agrees for panels d and e. The a-axis results do not depend on it, but the panel should be recomputed.
- D-04: first order at 6.6 K in DyAlGe is likely [C-001] but not shown; the abstract should hedge it.
- F-04: three quantum-oscillation frequencies are quoted for HoAlGe with B∥c, but no such data or FFT are shown. The paper calls the analysis preliminary.
- F-08: the statement that one transition is strongly first order and the rest continuous conflicts with the several loops in Fig. 4a.
- E-01 (Supported, wording): "5–23 J/kg-K" holds as magnitudes; the DyAlGe 4.75 is an inverse effect, so the conclusion's "−∆SM" is wrong in sign for it.
- F-07 (Supported, caveat): Fig. 11a stops at 7 T although DyAlGe changes state up to about 10 T, and its FP label sits where M is about half of saturation.
- A-02: no refined composition to compare with EDS.
- B-04, B-07: exchange sign and short-range order inferred where crystal-field effects suffice.
- B-05: HoAlGe θP along a is the least negative (−1.29 K), not the most.
- B-06: GdAlGe TN1 is 35 K, not 30 K [C-002].
- C-03: 8.85 µB is a saturation, not spontaneous, moment; b and c reach about 0.7 µB.
- C-04: chirality is not indicated by a reduced moment.
- C-06: transition fields read about 0.2 T lower (1.5, 2.5, 3.1–3.4 T).
- D-05: FCC/FCW curves are cited but not shown. D-06, D-07: field dependence and first-order argument overstated. D-11: CEF explanation rests on D-09, D-10.
- E-03: four sign changes, not two. E-05: positive −∆SM does not indicate spin reorientation. E-08: no refrigeration capacity is computed.
- F-01: DyAlGe b, c data stop at 7 T. F-02, F-03: high-field "transitions" partly unclear. F-05: transport comparison uses different geometries.
- Wording and arithmetic: "J.mol⁻¹,K⁻¹", "liner fit", "magentic"; R ln 17 is 23.56 J/mol-K, not 23.43.

## 6. References

[27] (Slade et al.) is an independent study of both compounds; the paper cites it for transport behaviour but does not compare transition temperatures, magnetization or entropies with it [C-001]. [25] gives TN1 = 35 K for GdAlGe, not the 30 K used [C-002]. [5] supports Weyl behaviour for noncentrosymmetric members [C-003]. [26] reports γ = 88 mJ/mol-K² for TbAlGe [C-005]. [33] supplies a background expression for a different compound [C-008]. [10] and [32] were not opened; neither was [23] [C-004, C-006, C-009].

## 7. Methods

Growth, XRD and orientation are adequate (Topic 1). Magnetometry is informative but uses unequal field ranges and states no sample geometry or protocol (Topic 2). The DyAlGe a-axis and HoAlGe a- and b-axis magnetocaloric analysis reproduces; the c-axis does not (Topic 3). Heat-capacity background, γ and entropy are the weakest part (Topic 4). Transport geometries differ between compounds and oscillation analysis is missing (Topic 5). No data statement and no uncertainties on derived values (Topic 6).

## 8. What would settle the open questions

1. Heat capacity of LuAlGe or YAlGe as lattice reference, and a proper low-temperature fit (D-08 to D-11).
2. HoAlGe M(B) along c to 14 T and corrected statements on b (C-07, C-08).
3. Band-structure calculations for the magnetic states of Cmcm DyAlGe and HoAlGe (F-10).
4. Release of the isotherms and recomputation of Fig. 9f (E-07).
5. HoAlGe B∥c MR with 1/B analysis (F-04).
6. Up- and down-sweep fields for every transition, and warming and cooling data through 6.6 K in DyAlGe (F-08, D-04).

There are no Critical findings; items 1–3 address the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: DyAlGe transitions 30.5, 6.6 K | established |
| B-02: HoAlGe transitions 11.5, 8 K | established |
| C-01: DyAlGe metamagnetism along a | established |
| C-05: HoAlGe metamagnetism along a | established |
| C-08: anisotropy, a easy axis | established in part |
| D-03: HoAlGe first-order transition | established |
| E-01: maximum ∆SM 5–23 J/kg-K | established (as magnitudes) |
| E-04: sign reversal and spin configurations | established |
| F-06: multiple transitions by three probes | established |
| F-07: B–T phase diagrams | established (several phases below 7 T) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Structure and lattice parameters | 1 | Supported | none | High |
| A-02 | EDS against XRD composition | 1 | Unsupported | Minor | High |
| A-03 | Crystal quality from RRR | 1 | Supported | none | Medium |
| B-01 | DyAlGe transition temperatures | 1 | Supported | none | High |
| B-02 | HoAlGe transition temperatures | 1 | Supported | none | High |
| B-03 | Effective moments | 1 | Supported | none | High |
| B-04 | DyAlGe θP and exchange sign | 2 | Partially Supported | Minor | Medium |
| B-05 | HoAlGe most negative θP | 1 | Contradicted | Minor | High |
| B-06 | Departure from de Gennes scaling | 2 | Partially Supported | Minor | High |
| B-07 | Broad hump near 50 K | 2 | Unsupported | Minor | Medium |
| B-08 | Field suppression of TN1 (DyAlGe) | 1 | Supported | none | High |
| B-09 | TN2 along c | 1 | Supported | none | High |
| C-01 | DyAlGe metamagnetism along a | 2 | Supported | none | High |
| C-02 | DyAlGe b and c featureless | 1 | Supported | none | High |
| C-03 | DyAlGe moments | 1 | Partially Supported | Minor | High |
| C-04 | Modulated or chiral structure | 3 | Unsupported | Minor | Medium |
| C-05 | HoAlGe metamagnetism along a | 2 | Supported | none | High |
| C-06 | HoAlGe transition fields | 1 | Partially Supported | Minor | Medium |
| C-07 | HoAlGe hard-axis moments | 1 | Contradicted | Major | High |
| C-08 | Easy axis and anisotropy | 2 | Partially Supported | Major | High |
| D-01 | Two heat-capacity anomalies | 1 | Supported | none | High |
| D-02 | HoAlGe peak ratio | 1 | Supported | none | Medium |
| D-03 | HoAlGe first-order transition | 2 | Supported | none | Medium |
| D-04 | DyAlGe lower transition first order | 2 | Partially Supported | Minor | Medium |
| D-05 | FCC/FCW hysteresis | 1 | Cannot Evaluate | Minor | High |
| D-06 | Field dependence of TN1 and TN2 | 2 | Partially Supported | Minor | Medium |
| D-07 | Suppression as evidence of first order | 2 | Unsupported | Minor | Medium |
| D-08 | Large γ and correlations | 3 | Contradicted | Major | High |
| D-09 | DyAlGe magnetic entropy | 2 | Unsupported | Major | Medium |
| D-10 | HoAlGe magnetic entropy | 2 | Contradicted | Major | High |
| D-11 | CEF explanation of entropy | 2 | Unsupported | Minor | Medium |
| E-01 | Maximum ∆SM along a | 2 | Supported | none | Medium |
| E-02 | ∆SM near TN1 | 2 | Supported | none | High |
| E-03 | Number of sign changes | 1 | Contradicted | Minor | High |
| E-04 | Sign reversal and spin configurations | 2 | Supported | none | Medium |
| E-05 | Meaning of positive −∆SM | 2 | Unsupported | Minor | Medium |
| E-06 | Largest value along a near TN1 | 1 | Supported | none | Medium |
| E-07 | Fig. 9f against Fig. 6c | 1 | Contradicted | Minor | High |
| E-08 | Refrigeration capacity | 1 | Unsupported | Minor | High |
| F-01 | DyAlGe b, c to 14 T | 1 | Unsupported | Minor | High |
| F-02 | DyAlGe high-field transitions | 2 | Partially Supported | Minor | Medium |
| F-03 | HoAlGe transition above 20 T | 2 | Unsupported | Minor | Medium |
| F-04 | HoAlGe quantum oscillations | 2 | Cannot Evaluate | Minor | High |
| F-05 | Relative transport anisotropy | 1 | Partially Supported | Minor | Medium |
| F-06 | Multiple transitions | 2 | Supported | none | High |
| F-07 | B–T phase diagrams | 2 | Supported | none | Medium |
| F-08 | Order of field-induced transitions | 2 | Contradicted | Minor | High |
| F-09 | Field-polarized state | 1 | Supported | none | High |
| F-10 | Weyl-family membership | 3 | Unsupported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Slade et al., arXiv:2609.29794 | full_text | confirmed |
| C-002 | Laha et al., PRB 112, 125155 | abstract | confirmed |
| C-003 | Chang et al., PRB 97, 041104 | abstract | confirmed |
| C-004 | Klepp and Parthé, Acta Cryst. B 38, 1105 | metadata | unverified |
| C-005 | Kumar et al., TbAlGe, arXiv:2604.26758 | full_text | confirmed |
| C-006 | Wang et al., J. Alloys Compd. 902, 163623 | metadata | unverified |
| C-007 | Pecharsky and Gschneidner, J. Appl. Phys. 86, 565 | abstract | corrected |
| C-008 | Lipika et al., arXiv:2610.06732 | full_text | confirmed |
| C-009 | Bouvier et al., PRB 43, 13137 | metadata | unverified |

## Appendix C: Limits of this review

- No raw data; curve values come from the vector paths and rendered panels of the figures (M ± 0.15 µB; ∆SM about ± 15 %).
- References [10], [23], [32] and the reviews and background citations were not opened; many background records were not looked up (rate limit).
- The journal versions of [25], [27] and [26] were not read in full; [27] and [26] were read as preprints.
- Comparison with [27] takes its text; its figures were not digitized.
- Phase 7 is logged separately in 07_verification.md.
