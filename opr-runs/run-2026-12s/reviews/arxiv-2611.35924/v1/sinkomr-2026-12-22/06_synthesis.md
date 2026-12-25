# Review of "Discovery of 5d transition metal ferromagnet EuTaO3 epitaxial films"

| | |
|---|---|
| Paper | arXiv:2611.35924v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports epitaxial EuTaO3 films and calls them a ferromagnetic metal (Tc about 3 K) with Eu2+, mixed-valence Ta (2+ to 5+) and a ferromagnetic coupling between Eu 4f and Ta 5d electrons. The growth of epitaxial, metallic, perovskite-type Eu-Ta oxide films with predominantly divalent Eu, a saturating anomalous Hall effect and a small resistivity drop at low temperature is well shown. The stronger statements are shown only in narrower form. The composition is not measured. Ferromagnetic order is inferred from a positive Curie-Weiss intercept on a film unlike those used for transport. The Ta valences come from sputtered surfaces with no fit. No headline claim fails outright. The most important single gap is that long-range ferromagnetism is not demonstrated.

**In plain language.** The authors made thin crystalline films of a europium-tantalum oxide that conduct electricity and respond strongly to magnets at very low temperature. That much is convincing. Whether the material is truly a magnet in its own right, what its exact chemical recipe is, and what state the tantalum is in still need direct measurements.

## 2. What the paper establishes

- Epitaxial perovskite-type films on GSO, LSAT and STO with no detected impurity reflections, and a sharp rocking curve for the thin GSO film (A-01, A-05, A-08 to A-11).
- Metallic conduction on GSO and LSAT, about five times lower resistivity on GSO, and a small drop below 3.5 K in the GSO film (B-01, B-03, B-05, B-07).
- Low-fluence growth gives an insulating film with less reduced-Ta signal after equal sputtering (B-08, C-05).
- Predominantly divalent Eu, supported independently by the saturation moment (C-01, D-07).
- Curie-Weiss behaviour with the Eu2+ slope, no resolvable hysteresis (D-02, D-03).
- An anomalous Hall signal that saturates with field where M does, and a weak hump in the GSO film (E-02, E-08).
- The supplement discloses the thickness spread between methods and the three target phases.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Ferromagnetic order is not demonstrated (D-05, B-06)

The evidence is an S-shaped M(B) without hysteresis and a 1/M intercept of 3.3 ± 0.3 K, on a film on STO grown at 700 °C. At 2 K, M(B) scaled to its 5 T value (0.43 at 0.5 T, 0.63 at 1 T) is not far from free Eu2+ moments (0.46, 0.72); it is slightly above them at 0.25 T (0.29 against 0.25). This does not exclude order, since demagnetization would also round an ordered film's curve. The resistivity drop on a different film is tied to the transition only by temperature; no field dependence is shown, and superconductivity is not excluded. Resolve with Arrott plots [C-013], low-field ZFC/FC curves and field-dependent ρ(T), preferably on the same film.

#### I-2: Magnetization geometry or scale is inconsistent (D-06)

Fig. 4 labels M(B) out-of-plane. A flat film in that geometry cannot carry much more than 0.55 µB/Eu at 0.1 T or 1.4 at 0.25 T. The plots show about 0.83 and 2.3 (read from the figure; a 1.13 volume correction does not remove the excess; only the largest stylus thickness error in Fig. S7, a factor 1.56, nearly would, implying about 5 µB/Eu at saturation). Either the field was in plane, or the magnetic material is not a flat continuous film, or the scale or background is off. If the geometry and values are right, the intrinsic Weiss temperature would be higher than 3 K (by up to about 2.6 K).

#### I-3: Composition of the new compound is not measured (A-02)

No Eu:Ta or oxygen content is given, the target is a three-phase mixture and growth is non-equilibrium. A cation-deficient perovskite would look similar in XRD. RBS or ICP on the measured films would settle it.

#### I-4: Ta valence states rest on sputtered spectra without fitting (C-02, C-03, C-06)

Reduced Ta appears only after Ar+ sputtering, which by itself reduces Ta2O5 to suboxides [C-002]. The metallic-versus-insulating difference (Fig. S6(b)) argues that not all of it is artefact, but does not say how much is native. Reduced states are clearly present after sputtering, but the maxima at about -4.7 and -2.8 eV are spaced like one 4f spin-orbit doublet (the second too tall to be only that), no maximum lies at the Ta4+ line, and the deepest component could be closer to metallic Ta [C-003] than to Ta2+. The growth-energy conclusion rests on one insulating film that also used twice the repetition rate. Resolve with non-destructive HAXPES or XAS, constrained fits and a fluence series.

#### I-5: The ferromagnetic sign and 5d character of the coupling are not shown (E-05)

A saturating anomalous Hall effect shows that carriers feel the Eu magnetization. It does not fix the sign of the exchange or identify the orbital. XMCD or a calculation would.

## 4. Minor and cosmetic points

- E-03: RAHE is not proportional to M in Fig. S8: both fitted lines cross zero near 1.7 µB/Eu and RAHE/M falls about eight-fold or more from 2 to 50 K, probably through the linear high-field subtraction. The low-temperature attribution to Eu spins survives on Fig. 4(a-c); a fit R0 B + Rs M(B) with same-film M would test it.
- A-04: the GSO film is coherently strained in Fig. 1(d), so a = 0.397 nm, not 0.403; the map's Qx axis is offset by about -1.4 %.
- A-06: the 1.8 % mismatch does not follow from the listed values.
- A-03: the films are tetragonally distorted by the paper's own numbers; "cubic" needs "pseudocubic".
- A-07: AFM does not probe the interface.
- A-12: "EuTa3O7" should be Eu3TaO7.
- B-02: weak localization is not tested.
- B-04: "owing to improved crystallinity" is stated more firmly in the abstract than in the text, structure and resistivity come from different thicknesses, and two LSAT films in Fig. S6(a) differ about four-fold in sheet resistance.
- C-04: interstitial oxygen as the source of Ta5+ is unsupported.
- D-01, D-04: state the thickness uncertainty; 3 K is a Weiss temperature.
- E-01: a signal remains at 30 K.
- E-04: AHE driven by Eu spins is plausible; the offered proof fails.
- E-06: the GSO film (9.9 x 10^3 S/cm) does not reach the plateau regime; both films follow about σxx^1.6 [C-001]. The Fig. 4(f) caption should read ∝, not =.
- E-07: σAHE is comparable to the superlattice series, but several-fold below the EuMoO3 film and, at equal σxx, most EuTiO3 films.
- E-09, E-10: the topological Hall reading is untested, and mobilities differ about six-fold.
- F-01, F-02: outlook is untestable as worded; 2.2 K is not high-temperature superconductivity [C-006].
- Fig. S7 labels the STO film 58 nm; the text says 57 nm.

## 6. References

[14], [16], [13] and [17] support their use. [2] supports superconductivity but not "high-temperature". [11] and [18] were read as abstracts only. [19], read as an abstract [C-015], reports an anomalous Hall effect in EuO and the abstract does not mention the hump structure it is cited for. [12] could not be read. [15] was read as an abstract [C-011] (it has a 2006 corrigendum, doi:10.1038/nature04773, correcting axis units in one figure, which does not affect this use): it reports a conducting LaAlO3/SrTiO3 interface and does not itself mention oxygen deficiency, which the paper's wording implies; this supports the use only in part. Uncited close relatives: EuTaO3-xNx perovskites [C-010].

## 7. Methods

Sound: epitaxy characterization, a wide-angle impurity scan, a metallic-versus-insulating XPS comparison, independent moment check of Eu valence. Gaps: no composition analysis; XPS without fits or sputter control; magnetometry geometry and background unstated and on a non-equivalent film; Hall subtraction that biases high-temperature RAHE; no uncertainties or film counts; no data statement.

## 8. What would settle the open questions

Smallest set for the Major findings (item 4 addresses the Minor E-03):
1. Magnetometry (both orientations, Arrott, ZFC/FC) on an LSAT-grown transport film, with stated geometry.
2. RBS or ICP composition.
3. HAXPES or Ta L-edge XAS without sputtering.
4. Hall fit using same-film M(B), with raw Ryx shown.

Then: field-dependent ρ(T) below 5 K, XMCD or calculation, a fluence series, re-referenced RSM.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: new oxide EuTaO3 films | established in part |
| B-03: GSO resistivity one fifth of LSAT | established |
| B-05: resistivity drop below 3.5 K | established |
| C-01: Eu divalent | established |
| C-02: Ta 2+ to 5+ | established in part |
| C-06: high-energy growth gives valence and metal | established in part |
| D-05: ferromagnetic metal, Tc about 3 K | established in part |
| D-07: Eu 4f magnetization saturates | established |
| E-02: AHE where M saturates | established |
| E-05: ferromagnetic 4f-5d interaction | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Films are epitaxial on GSO and LSAT | 1 | Supported | none | High |
| A-02 | The films are the new oxide EuTaO3 | 2 | Partially Supported | Major | Medium |
| A-03 | The structure is cubic perovskite | 2 | Partially Supported | Minor | High |
| A-04 | GSO-film lattice constants | 1 | Contradicted | Minor | High |
| A-05 | LSAT-film lattice constants | 1 | Supported | none | Medium |
| A-06 | Lattice mismatches | 1 | Partially Supported | Minor | High |
| A-07 | Flat surface and interface | 1 | Partially Supported | Minor | High |
| A-08 | Narrow rocking curve on GSO | 1 | Supported | none | High |
| A-09 | Origin of Laue fringes | 1 | Supported | none | Medium |
| A-10 | No impurity phases | 1 | Supported | none | High |
| A-11 | Epitaxy on STO | 1 | Supported | none | Medium |
| A-12 | Phases in the target | 1 | Contradicted | Cosmetic | High |
| B-01 | Metallic conduction on GSO and LSAT | 1 | Supported | none | High |
| B-02 | Upturn from weak localization | 1 | Unsupported | Minor | Medium |
| B-03 | GSO resistivity one fifth of LSAT | 1 | Supported | none | Medium |
| B-04 | Resistivity gain owing to crystallinity | 2 | Partially Supported | Minor | Medium |
| B-05 | Abrupt resistivity drop on GSO | 2 | Supported | none | High |
| B-06 | Drop due to ferromagnetic transition | 2 | Unsupported | Major | Medium |
| B-07 | STO-film conduction from substrate | 1 | Supported | none | High |
| B-08 | Low-fluence film is insulating | 1 | Supported | none | High |
| C-01 | Eu is divalent in the bulk of the film | 2 | Supported | none | Medium |
| C-02 | Ta mixed valence 2+ to 5+ | 3 | Partially Supported | Major | Medium |
| C-03 | Peaks assigned to Ta2+ to Ta4+ | 2 | Partially Supported | Major | Medium |
| C-04 | Origin of Ta2+ and Ta5+ | 2 | Unsupported | Minor | Medium |
| C-05 | Less reduced Ta in insulating film | 2 | Supported | none | Medium |
| C-06 | High-energy growth gives valence and metallicity | 2 | Partially Supported | Major | Medium |
| D-01 | Saturation magnetization near Eu2+ | 1 | Partially Supported | Minor | High |
| D-02 | No hysteresis | 1 | Supported | none | Medium |
| D-03 | Curie-Weiss behaviour | 1 | Supported | none | High |
| D-04 | Tc from Curie-Weiss intercept | 1 | Partially Supported | Minor | High |
| D-05 | Ferromagnetic metal with Tc about 3 K | 2 | Partially Supported | Major | Medium |
| D-06 | M-H data are out-of-plane | 1 | Unsupported | Major | Medium |
| D-07 | Eu 4f magnetization saturates | 1 | Supported | none | High |
| E-01 | AHE appears below 20 K | 1 | Partially Supported | Cosmetic | High |
| E-02 | AHE where magnetization saturates | 2 | Supported | none | High |
| E-03 | RAHE scales linearly with M | 2 | Contradicted | Minor | High |
| E-04 | AHE driven by Eu 4f spins | 2 | Partially Supported | Minor | Medium |
| E-05 | Ferromagnetic 4f-5d interaction | 2 | Partially Supported | Major | Medium |
| E-06 | AHE scaling regimes | 2 | Contradicted | Minor | High |
| E-07 | σAHE compared with other Eu oxides | 1 | Partially Supported | Minor | High |
| E-08 | Small low-field hump on GSO | 1 | Supported | none | Medium |
| E-09 | Hump suggests topological Hall effect | 3 | Unsupported | Minor | Medium |
| E-10 | Mobility cannot explain THE difference | 2 | Unsupported | Minor | Medium |
| F-01 | Platform for emergent phenomena | 1 | Unsupported | Cosmetic | Medium |
| F-02 | High-temperature superconductivity in Ta perovskites | 1 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | N. Nagaosa, J. Sinova, S. Onoda, A. H. MacDonald, N. P. Ong, Anomalous Hall effect, Rev. Mod. Phys. 82, 1539 (2010) | full_text | confirmed |
| C-002 | I. Perez et al., Effect of Ion Bombardment on the Chemical Properties of Crystalline Tantalum Pentoxide Films, arXiv (2018) | full_text | confirmed |
| C-003 | R. Potluri et al., Fabrication and Structural Analysis of Trilayers for Tantalum Josephson Junctions with Ta2O5 Barriers, arXiv (2025) | full_text | confirmed |
| C-004 | Y. Kozuka et al., Epitaxially Stabilized EuMoO3: A New Itinerant Ferromagnet, Chem. Mater. 24, 3746 (2012) | full_text | confirmed |
| C-005 | T. Maruyama et al., Magnetotransport properties of perovskite EuNbO3 single-crystalline thin films, Appl. Phys. Lett. 113, 032401 (2018) | abstract | confirmed |
| C-006 | C. Liu et al., Two-dimensional superconductivity and anisotropic transport at KTaO3 (111) interfaces, Science 371, 716 (2021) | full_text | confirmed |
| C-007 | S. Mallik et al., Superfluid stiffness of a KTaO3-based two-dimensional electron gas, Nat. Commun. 13, 4625 (2022) | full_text | confirmed |
| C-008 | H. Okuma et al., Large Rashba spin-orbit coupling in metallic SrTaO3 thin films, Appl. Phys. Express 17, 093001 (2024) | abstract | confirmed |
| C-009 | K. S. Takahashi et al., Anomalous Hall effect derived from multiple Weyl nodes in high-mobility EuTiO3 films, Sci. Adv. 4, eaar7880 (2018) | abstract | confirmed |
| C-010 | J. R. Guarín et al., High-Temperature Synthesis of Ferromagnetic Eu3Ta3(O,N)9 with a Triple Perovskite Structure, Inorg. Chem. 62, 17362 (2023) | full_text | confirmed |
| C-011 | A. Ohtomo, H. Y. Hwang, A high-mobility electron gas at the LaAlO3/SrTiO3 heterointerface, Nature 427, 423 (2004) | abstract | confirmed |
| C-012 | H. Takatsu et al., Single-crystal thin film growth of the Mott insulator EuVO3 under biaxial substrate strain, J. Cryst. Growth 593, 126752 (2022) | metadata | unverified |
| C-013 | A. Arrott, Criterion for Ferromagnetism from Observations of Magnetic Isotherms, Phys. Rev. 108, 1394 (1957) | abstract | confirmed |
| C-014 | T. C. Fujita et al., Charge-spin-coupled electrical transport properties in EuMoO3/SrTiO3 superlattices, Phys. Rev. B 87, 205402 (2013) | abstract | confirmed |
| C-015 | T. Yamasaki et al., AHE in EuO films, Appl. Phys. Lett. 98, 082116 (2011) | abstract | confirmed |
| C-016 | H. Takei et al., Transport, magnetic, and magnetotransport properties of Ba3-xRxTa5O15, Phys. Rev. Mater. 8, 054405 (2024) | abstract | confirmed |

## Appendix C: Limits of this review

- [12] not read; [11], [13], [15], [18], [19] read as abstracts; most background references not checked.
- Values read from figures carry the stated reading uncertainties; no raw data exist for re-analysis.
- The search for earlier reports of EuTaO3 was short and cannot establish novelty.
- Items marked unverified judgement in the checklist rest on the reviewer's field knowledge.
