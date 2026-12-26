# Review of "Multiple Field-Induced Transitions, Magnetocaloric Response and Anisotropic Magnetotransport in Orthorhombic RAlGe (R = Dy, Ho)"

| | |
|---|---|
| Paper | arXiv:2611.23181, v1 (17 Nov 2026) |
| Notices on the paper | none found (arXiv landing page checked 2026-12-13) |
| Review | standard; 2026-12-13 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports flux-grown single crystals of orthorhombic (Cmcm) DyAlGe and HoAlGe and characterizes them by magnetization to 14 T, heat capacity, resistivity and magnetoresistance to 35 T. The central magnetic results hold: two antiferromagnetic transitions in each compound (B-01, B-02), an easy a axis (C-07), cascades of hysteretic metamagnetic transitions along a and, in HoAlGe, along b and c (C-01, C-05), further transitions above 20 T (F-02, F-03), and sign-changing magnetocaloric responses with a 7 T maximum of ≈ 3.5 J/kg K (Dy) and ≈ 23 J/kg K (Ho) (E-04). These agree closely with an independent single-crystal study of the same compounds [C-001]. Several secondary quantitative analyses do not hold. The Sommerfeld coefficients (~1000 and ~600 mJ/mol K²) are contradicted by the paper's own CP/T data (D-07). The entropy fractions depend on a lattice background forced to meet the data at 40–50 K (D-09). The first-order character claimed for both lower transitions is shown only for HoAlGe, partly from data not displayed (D-04, D-05). The abstract's 5 J/kg K for DyAlGe disagrees with the body (E-05). The framing as "Weyl semimetal family" members rests on predictions for a different, tetragonal structure (G-04, G-05). The single most important reason the headline survives is that its magnetic observations are thermodynamic, measured along several probes, and reproduced elsewhere; the most important weakness is the heat-capacity analysis.

**In plain language.** The authors grew crystals of two rare-earth compounds and measured how they become magnetic on cooling and how magnetic fields switch them between several magnetic states. Those measurements look sound and match another group's results. Some numbers derived from the heat measurements are not right, and a few interpretive statements go beyond what was measured. The claim that the materials are topological is borrowed from related compounds with a different crystal structure.

## 2. What the paper establishes

- **Samples.** Both compounds form the orthorhombic Cmcm structure (A-02), with good Rietveld fits (Fig. 2), Laue-oriented crystals (A-01) and EDS compositions consistent with 1:1:1 (A-04, within EDS accuracy). Lattice parameters decrease from Dy to Ho as expected (A-03). The high RRR values (A-05) are consistent with low disorder.
- **Transitions.** DyAlGe orders at ≈ 30.5 K and ≈ 6.6 K, HoAlGe at ≈ 11.5 K and ≈ 8 K, seen consistently in χ, CP and ρ (B-01, B-02, D-01, F-01), within ~2 K of [C-001]. Effective moments match free-ion values (B-03). TN1 is suppressed strongly only for B ∥ a in DyAlGe (B-07), and TN2 of HoAlGe moves with B ∥ c (B-08). The DyAlGe TN is about twice the de Gennes expectation from GdAlGe, consistent with the CEF explanation (B-09; [C-001], [C-002]).
- **Anisotropy and metamagnetism.** The a axis is the easy axis in both compounds (C-07), with several hysteretic metamagnetic steps along a at 1.8 K that close above ~7 K (C-01, C-05), none along b and c in DyAlGe to 7 T (C-02), and further steps along b and c in HoAlGe (C-05). The present data extend [C-001] to 14 T and show the ≈ 9 T step and saturation near 10 T in DyAlGe that [C-001] anticipated.
- **High-field transport.** Clear MR features near 30 T (DyAlGe, B ∥ c) and 24–27 T (HoAlGe, B ∥ a), with weaker ones for DyAlGe B ∥ b (F-02, F-03).
- **Heat capacity.** A δ-like CP spike at TN2 of HoAlGe, about seven times the TN1 anomaly (D-02).
- **Magnetocaloric effect.** −∆SM changes sign near TN1 and TN2 (E-01); the maxima along a for 0–7 T are ≈ 3.5 J/kg K (Dy) and ≈ 23 J/kg K (Ho), in regions where M(B) is reversible and of plausible magnitude (E-04).
- **Phase diagrams.** B–T diagrams for B ∥ a with several field-induced regions and a field-polarized state (G-01), on which the sign changes of −∆SM track the boundaries (G-06).
- **Method done well.** The combination of χ, M(B), CP and ρ on oriented crystals along all three axes, extended to 35 T, gives several independent probes for each transition.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**First-order character of the lower transitions (D-04, D-05).** The abstract states that the transitions at 6.6 K (Dy) and 8 K (Ho) are both first order. For HoAlGe the shown evidence is the δ-like CP spike and an abrupt χ step (Figs. 5, 7(b)); the thermal hysteresis between FCC and FCW χ that the paper calls part of its "strong evidence" is not in any figure (D-03, Cannot Evaluate), and field suppression of a CP peak does not itself indicate first-order character. [C-001] reaches the same "likely first order" conclusion for HoAlGe on similar evidence. For DyAlGe the body offers no argument, and the Conclusion says "unlike DyAlGe, HoAlGe strongly suggests a first-order transition", contradicting the abstract. Established: HoAlGe's 8 K transition is abrupt and very probably first order. Would resolve it: heating and cooling relaxation curves through TN2 showing a latent-heat arrest, or the FCC/FCW χ(T) data, for both compounds.

**Abstract value of the maximum entropy change (E-05).** The abstract and Conclusion give a maximum ∆SM "≈ 5−23 J/kg-K"; §III.C gives 3.5 J/kg K for DyAlGe, which is what Fig. 9(a) shows for the conventional maximum. The only Dy value near 5 is the inverse-MCE extremum (≈ −4.7 J/kg K at 20 K). "Significant" is unquantified, and elsewhere the same effect is called "moderate". Established: ≈ 3.5 (Dy) and ≈ 23 J/kg K (Ho) conventional maxima, with sign changes in both. Would resolve it: stating which extremum is quoted and using one value throughout.

**Topological framing (G-05, with G-04).** The abstract's closing claim, model systems for MCE "in topologically nontrivial intermetallics", relies on calling the compounds members of the "RAlGe Weyl semimetal family". The cited prediction [C-009] concerns the tetragonal, inversion-breaking I41md structure; the cited GdAlGe study [C-002] describes the orthorhombic structure as an inversion-symmetric nodal-line metal, and the paper itself calls the compounds centrosymmetric. No topological evidence for DyAlGe or HoAlGe is presented. Established: model systems for MCE in strongly anisotropic 4f intermetallics with many field-induced transitions. Would resolve it: band-structure calculations for the magnetic Cmcm phases, or ARPES.

## 4. Minor and cosmetic points

- **γ contradicted (D-07, D-08).** The horizontal "fits" in the Fig. 7 insets give the total CP/T at 32–45 K (Dy) and 12–14 K (Ho). The Dy inset shows CP/T ≈ 0.2–0.3 J/mol K² near 10 K, below the claimed γ ≈ 1.0, which is impossible since CP/T ≥ γ; the Fig. 8 "electronic and lattice" fits are also far below γT. "Enhanced electronic correlations" has no remaining basis. The authors' own TbAlGe paper gives 88 mJ/mol K² [C-003].
- **Entropy recovery (D-09, D-10).** The lattice background is a model fitted to meet the data at 40–50 K, which sets Cmag to zero there by construction. The HoAlGe value quoted (11.88 J/mol K, 50%) is the value at TN1; Fig. 8(d) plateaus at ≈ 15.5 J/mol K. R ln 17 = 23.55 J/mol K, not 23.43. With LuAlGe as reference [C-001] recovers ≈ 80% of R ln 16 (Dy) and nearly R ln 17 (Ho). The Dy entropy at TN1 (≈ 5.7 J/mol K) equals R ln 2, a ground-doublet signature not mentioned.
- **θP misread (B-05).** HoAlGe θP for B ∥ a is called "most negative"; Fig. 5 gives −1.29 K, the least negative.
- **θP interpreted as exchange (B-04).** The positive θa of DyAlGe reflects the crystal-field term along the easy axis [C-001]; it does not show ferromagnetic exchange along a.
- **50 K hump (B-06).** Most simply a single-ion CEF effect [C-001]; short-range correlations are not shown.
- **Saturation moments (C-03, C-04, C-06).** "Spontaneous" should be "saturated"; 0.5 µB at 7 T for Dy b/c is ≈ 0.7 µB in Fig. 4. 9 µB is 90% of gJ·J and does not point to a modulated or chiral structure. In HoAlGe, M along b reaches ≈ 9 µB at 14 T, not "substantially lower".
- **Triangular arrangement (C-08).** The statement that metamagnetism is "observed only for B ∥ a" contradicts the HoAlGe data reported just before; the structural explanation is untested.
- **TN2 field dependence (D-06).** Nonmonotonic in HoAlGe, not visible for DyAlGe in Fig. 7(a).
- **MCE interpretation (E-02, E-03, E-06, E-07, E-08).** Negative −∆SM below TN1 is the ordinary inverse MCE of an antiferromagnet (no FM phase is shown); positive −∆SM above TN1 is the ordinary paramagnetic MCE, not a sign of spin reorientation; "more anisotropic MCE" in HoAlGe is undefined, and by the a/b ratio DyAlGe is more anisotropic; the 4f-anisotropy explanation of the Ho value is untested; no refrigerant capacity is computed, though the Conclusion refers to one.
- **Quantum oscillations (F-04).** Stated for HoAlGe with B ∥ c, but Fig. 10 has no such panel (wiggles appear for B ∥ b), and no oscillatory signal or FFT is shown.
- **First-order assignment in the phase diagram (G-02).** More than one metamagnetic step is hysteretic (Fig. 4(a) at ≈ 6 and ≈ 9 T), so "only the penultimate" is not shown, nor are the others shown to be continuous.
- **Frustration (G-03).** Similarity to TbAlGe is shown; frustration is not tested.
- **Weyl family label (G-04).** See 3.2.
- **Cosmetic.** Figure captions of Figs. 3, 5 refer to "fig. 2", Fig. 4 to "fig. 3"; RRR defined two ways and called both "high-quality" and "fair"; TN1 of Dy given as 30.5 and 30 K; the Gd-analogue TN quoted as 30 K is the second transition of GdAlGe (35 K is its ordering temperature, [C-002]); the Conclusion proposes 41.5 T measurements "beyond … conventional measurements up to 14 T" although 35 T data are already reported; ref. [10] (1982, RPtSi) is cited as "recent studies"; refs [54], [55] are not cited; ref. [6] has a markup artefact; "the a-axis, which is the orthorhombic axis" is not meaningful; EDS uncertainties of 0.01 at.% are not credible as accuracies (A-04).

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

- [27] Slade et al. (full text, [C-001]): supports its use (transport anomalies). It is also the main independent measurement of both compounds and agrees with the present transition temperatures, easy axis and metamagnetic fields, while differing on entropy recovery and decomposing the Weiss temperatures into CEF and exchange parts. The paper cites it but does not compare with it.
- [25] Laha et al. (full text, [C-002]): supports in part. Dirac-like dispersion in GdAlGe is reported as cited; the Gd TN quoted is the source's lower transition (30 K) rather than its ordering at 35 K, without changing the de Gennes conclusion.
- [26] Kumar et al., TbAlGe (full text, [C-003]): supports the structural and phase-diagram comparison; gives γ = 88 mJ/mol K² for the sister compound.
- [5] Chang et al. (full text, [C-009]): supports in part; its Weyl predictions are for the tetragonal I41md structure, not the Cmcm compounds studied.
- [23] Wang et al. ([C-006]) and [44] Pecharsky and Gschneidner ([C-007]): could not access (metadata only). No verdict rests on them.

## 7. Methods

Phase identification, orientation and the multi-probe magnetic characterization are sound (Topics 1, 2). Gaps: no refined occupancies or site-disorder test and no EDS accuracy (Topic 1); no masses, demagnetisation, CW fit ranges, and offset χ curves with unstated offsets (Topic 2); no calorimetry method, a model lattice background without a nonmagnetic reference, and an invalid γ extraction (Topic 3, the most consequential); no field/temperature steps, branch or error for the Maxwell-relation MCE, and the HoAlGe maximum at the edge of the data (Topic 4); no transport or high-field methods at all (Topic 5); many numerical and textual inconsistencies (Topic 6); unstated sample identity and uncertainties, and no comparison with [27] (Topic 7); no data availability (Topic 8).

## 8. What would settle the open questions

There are no Critical findings. Most decisive first:

1. Heating and cooling relaxation curves (latent heat) or FCC/FCW χ(T) through TN2 of both compounds (D-03, D-04, D-05).
2. CP of nonmagnetic LuAlGe or YAlGe on the same calorimeter, with Cmag, SM to ≥ 70 K and γ recomputed (D-07, D-08, D-09, D-10).
3. One consistent maximum −∆SM in abstract, body and Conclusion, with field/temperature steps, branch, error band, HoAlGe isotherms to ~25 K and a refrigerant capacity (E-04, E-05, E-08).
4. Band-structure calculations for the magnetic Cmcm phases, or removal of the Weyl-family framing (G-04, G-05).
5. The quantum-oscillation signal against 1/B and its FFT, with the correct field direction (F-04).
6. A comparison table with [27] (TN, θavg, critical fields, entropy) and a CEF analysis of the anisotropic θP (B-04, B-06).
7. Zero-field and in-field neutron diffraction to identify the phases and test the modulated/chiral suggestion (C-04, C-08, G-01, G-02).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: Cmcm structure with stated lattice parameters | established |
| B-01: DyAlGe TN1 = 30.5 K, TN2 = 6.6 K | established |
| B-02: HoAlGe TN1 = 11.5 K, TN2 = 8 K | established |
| C-01: DyAlGe hysteretic metamagnetic transitions for B ∥ a | established |
| C-05: HoAlGe metamagnetic transitions in all directions | established |
| C-07: a is the easy axis in both | established |
| D-04: HoAlGe lower transition is first order ("strong evidence") | established in part |
| D-05: first-order transitions at 6.6 K (Dy) and 8 K (Ho) | established in part |
| E-04: −∆SM maxima 3.5 (Dy) and 23 J/kg K (Ho) for 0–7 T along a | established |
| E-05: significant MCE, maximum ≈ 5–23 J/kg K | established in part |
| F-02: DyAlGe transitions above 20 T for B ∥ b, c | established |
| F-03: HoAlGe transition above 20 T for B ∥ a | established |
| G-01: multiple field-induced phases and a field-polarized phase | established |
| G-05: model systems for MCE in topologically nontrivial intermetallics | established in part |
| G-06: ∆SM sign reversal tracks field-tuned spin configurations | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Al self-flux growth of single crystals | 1 | Supported | none | High |
| A-02 | Cmcm structure, lattice parameters | 1 | Supported | none | High |
| A-03 | Agreement with earlier work; lanthanide contraction | 1 | Supported | none | Medium |
| A-04 | EDS composition agrees with XRD | 1 | Partially Supported | Minor | High |
| A-05 | RRR indicates high-quality crystals | 1 | Supported | none | Medium |
| B-01 | DyAlGe TN1 30.5 K, TN2 6.6 K | 2 | Supported | none | High |
| B-02 | HoAlGe TN1 11.5 K, TN2 8 K | 2 | Supported | none | High |
| B-03 | µeff matches free-ion values | 1 | Supported | none | High |
| B-04 | Positive θa means FM exchange along a | 2 | Unsupported | Minor | High |
| B-05 | HoAlGe θP most negative for B ∥ a | 1 | Contradicted | Minor | High |
| B-06 | 50 K hump: short-range correlations with CEF | 2 | Partially Supported | Minor | Medium |
| B-07 | DyAlGe TN1 to ~20 K at 7 T only for B ∥ a | 1 | Supported | none | High |
| B-08 | HoAlGe TN2 shifts for B ∥ c | 1 | Supported | none | High |
| B-09 | DyAlGe TN above de Gennes scaling | 2 | Supported | none | High |
| C-01 | DyAlGe hysteretic MMTs for B ∥ a | 2 | Supported | none | High |
| C-02 | No MMTs for B ∥ b, c in DyAlGe | 1 | Supported | none | High |
| C-03 | Saturation 9 µB at ~10 T; 0.5 µB other axes | 1 | Partially Supported | Minor | High |
| C-04 | Reduced moment hints modulated/chiral structure | 2 | Unsupported | Minor | High |
| C-05 | HoAlGe MMTs in all directions | 2 | Supported | none | High |
| C-06 | HoAlGe much lower moments off the a axis | 1 | Partially Supported | Minor | High |
| C-07 | a is the easy axis | 2 | Supported | none | High |
| C-08 | Triangular R arrangement causes a-only metamagnetism | 2 | Unsupported | Minor | Medium |
| D-01 | Two bulk CP anomalies | 1 | Supported | none | High |
| D-02 | HoAlGe TN2 peak ~10× TN1 peak | 1 | Supported | none | High |
| D-03 | FCC/FCW thermal hysteresis at TN2 | 2 | Cannot Evaluate | Minor | High |
| D-04 | HoAlGe lower transition first order | 2 | Partially Supported | Major | Medium |
| D-05 | First-order transitions at 6.6 K and 8 K | 2 | Partially Supported | Major | High |
| D-06 | TN1 falls with field; TN2 nonmonotonic | 1 | Partially Supported | Minor | Medium |
| D-07 | γ ~ 1000 and ~ 600 mJ/mol K² | 2 | Contradicted | Minor | High |
| D-08 | Enhanced electronic correlations | 2 | Unsupported | Minor | High |
| D-09 | Entropy 25% (Dy), 50% (Ho) of R ln(2J+1) | 2 | Partially Supported | Minor | Medium |
| D-10 | Reduced entropy from CEF splitting | 1 | Partially Supported | Minor | Medium |
| E-01 | −∆SM sign flips twice for Dy B ∥ a | 1 | Supported | none | High |
| E-02 | Sign flip shows AFM over FM phase | 1 | Partially Supported | Minor | Medium |
| E-03 | Positive −∆SM signals spin reorientation | 2 | Unsupported | Minor | High |
| E-04 | Peak −∆SM 3.5 and 23 J/kg K | 2 | Supported | none | Medium |
| E-05 | Abstract: significant MCE, 5–23 J/kg K | 2 | Partially Supported | Major | High |
| E-06 | HoAlGe MCE more anisotropic; max for a | 1 | Partially Supported | Minor | Medium |
| E-07 | Large Ho value from 4f anisotropy | 2 | Unsupported | Minor | Medium |
| E-08 | Significant magnetocaloric potential | 2 | Unsupported | Minor | Medium |
| F-01 | Metallic ρ with anomalies at TN1 | 1 | Supported | none | High |
| F-02 | DyAlGe transitions above 20 T for b, c | 2 | Supported | none | Medium |
| F-03 | HoAlGe transition above 20 T for a | 2 | Supported | none | Medium |
| F-04 | HoAlGe QO for B ∥ c at 131, 314, 576 T | 2 | Unsupported | Minor | High |
| G-01 | Multiple phases and FP phase | 2 | Supported | none | Medium |
| G-02 | Only penultimate transition first order | 2 | Unsupported | Minor | Medium |
| G-03 | TbAlGe-like magnetism from exchange and frustration | 2 | Partially Supported | Minor | Medium |
| G-04 | Members of Weyl family; Weyl platforms | 2 | Unsupported | Minor | High |
| G-05 | Model systems for MCE in topological intermetallics | 2 | Partially Supported | Major | High |
| G-06 | ∆SM sign reversal reflects field-tuned spins | 2 | Supported | none | Medium |
| G-07 | GdAlGe Dirac-like dispersion [25] | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Slade et al., J. Magn. Magn. Mater. 656, 174537 (2026); arXiv:2609.29794 | full_text | confirmed |
| C-002 | Laha et al., Phys. Rev. B 112, 125155 (2025); arXiv:2506.17502 | full_text | confirmed |
| C-003 | Kumar et al., Phys. Rev. B 113, 174423 (2026); arXiv:2604.26758 | full_text | confirmed |
| C-004 | Xu et al., arXiv:1507.06133 (2015) | abstract | confirmed |
| C-005 | Pecharsky and Gschneidner, J. Appl. Phys. 86, 565 (1999) | abstract | confirmed |
| C-006 | Wang, Guo and Wang, J. Alloys Compd. 902, 163623 (2022) | metadata | unverified |
| C-007 | Pecharsky and Gschneidner, J. Magn. Magn. Mater. 200, 44 (1999) | metadata | unverified |
| C-008 | Klepp and Parthé, Acta Cryst. B 38, 1105 (1982) | metadata | unverified |
| C-009 | Chang et al., Phys. Rev. B 97, 041104 (2018); arXiv:1604.02124 | full_text | confirmed |

## Appendix C: Limits of this review

- No supplementary material exists. The FCC/FCW susceptibility data (D-03) and the quantum-oscillation analysis (F-04) are described but appear nowhere, so they could not be checked.
- No raw data were available; values were read from figures rendered at 100–250 dpi, to an accuracy of a few percent.
- Elsevier pages (sciencedirect.com, linkinghub.elsevier.com) could not be reached, so refs [23] and [44] were checked only at the record level [C-006, C-007]; ref. [10] likewise [C-008]. Refs [31], [32], [33], [45]–[48] and the papers cited for frustration were not opened. No verdict rests on an unopened source.
- The benchmarks for the Maxwell-relation and MCE-error items were read at abstract level only [C-004, C-005].
- The review was run in a single agent with no sub-agents and no human check.
