# Review of "Surface-switchable nonreciprocity protected by Fermi arcs in Weyl semimetal TaAs"

| | |
|---|---|
| Paper | arXiv:2606.17395v1 |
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

The paper reports second-harmonic resistance of opposite sign on the two FIB-milled c-faces of TaAs devices, present up to 300 K, with odd angular harmonics, and attributes it to chiral Fermi arcs. The sign reversal is shown clearly and in several devices, and it is an interesting observation. The attribution to Fermi arcs is not established. A thermal (Nernst) voltage from Joule heating, or nonreciprocity of the damaged surface layer, would also reverse between opposite faces, and neither is tested. Several supporting statements disagree with the paper's own figures: the thickness independence, the low-current linearity and the field dependence of the three-fold term.

**In plain language.** The researchers cut tiny bars from a special crystal and found that an electrical signal on one side is the mirror image of that on the other. They say this comes from unusual surface electron states. Other, more ordinary causes, such as uneven heating, could give the same pattern and have not been ruled out.

## 2. What the paper establishes

- Opposite-sign, field-odd R2ω on the two sidewall probe pairs (B-02), present at 300 K in device D6 (C-01).
- Nearly identical linear resistivity on both sides (A-06) and positive magnetoresistance (A-05).
- A clear departure from a single sine in the angular dependence at higher fields (B-07, D-01).
- Side-surface signals several times smaller than top and bottom ones in the one control device (B-08).
- The R2ω sign does not follow the Hall sign (C-07), which argues against a Seebeck-type effect that tracks the dominant carrier, though not against a Nernst one.
- SdH pockets consistent with published TaAs values for the α orbit (A-03).
- Done well: both faces are probed on the same device; FIB-deposited platinum contacts are avoided; field sweeps are repeated at five currents (ED Fig. 3); the authors state openly that a Boltzmann model does not reproduce the size of the third-order term.

## 3. Main problems

### 3.1 Critical

#### I-1: Fermi-arc origin is not established (E-01, E-02, E-03)

The case rests on sign reversal between opposite faces plus exclusions. Effects odd about the device mid-plane can give the same reversal, and two are concrete. First, a temperature gradient along c pointing out of each sidewall, with the field component normal to the substrate, gives a Nernst voltage along the current that is linear in B at low field, follows sin θ and reverses between faces. The main heat path into the substrate does not produce it, so its size depends on unknown sidewall cooling. TaAs has a large Nernst response, though not measured in this orientation [C-014], and the paper's own thermoelectric reference attributes second harmonics to Seebeck and Nernst effects [C-001]. Second, the measured faces are amorphized over 10–20 nm and Ta-rich (paper, p. 4 and Methods; [C-008]), so magnetochiral transport of that layer or its interface is a candidate. Whether either dominates is unknown; the review does not claim it does. The observation stands; "unambiguously demonstrate" and "direct probe" do not.

A further question applies to every local explanation, the paper's included. This is the reviewer's own electrostatic argument, not tested and for an expert to check: in a bar uniform along its length, the steady-state voltage gradient along the current is the same on both faces. Opposite signs therefore need something that varies along the bar or between the probe pairs. The paper does not discuss this.

Resolution: change the thermal asymmetry (heat-sink one face) and see whether R2ω follows; map potential and transverse voltage along a device; run the identical process on a non-topological polar semimetal.

#### I-2: Arc endpoints are named as crucial without a test (D-13)

The abstract says the large third-order term highlights the crucial role of the arc endpoints. The body says the endpoint singularity was not included in the calculations and "may underlie" the term (p. 6). The cited theory predicts a divergent surface Berry curvature [C-010], not this field-odd signal.

Resolution: remove the statement from the abstract, or compute the response with the endpoints and compare.

### 3.2 Major

#### I-3: Thermal and surface explanations are not excluded (B-03, B-04, B-05)

The Hall-sign test (ED Fig. 4) addresses only a carrier-sign thermoelectric effect. The text says all measurements were in the linear regime, but R2ω/I on the bottom face at +5 T falls from about 57 to 39 mΩ/mA between 0.1 and 0.3 mA and to 12 at 1.0 mA (ED Fig. 3b). Currents for Figs. 2a,c,d and ED Figs. 8–10 are not given; the Fig. 2a curves coincide with the 0.5 mA curves of ED Fig. 3, where R2ω/I at 5 T is under half its 0.1 mA value. The signal depends on the face, so it is not a uniform bulk property, but that is all the sign reversal shows.

![R2omega against B at five currents](figures/ed_fig3.png)

*Compare the spacing of the curves with the current labels, especially on the bottom face. From Extended Data Fig. 3 of Li et al., arXiv:2606.17395v1; cropped.*

#### I-4: The side-surface control is weaker than stated (B-08, B-09)

The control carries current along c, unlike the main devices, and shows about 2 mΩ at I ∥ B, where a sin θ response vanishes (ED Fig. 5c), so the contrast does not isolate Fermi arcs (B-09). The "order of magnitude" is also only partly borne out (B-08, minor): ED Fig. 5d gives about 5 against the left face, more than 10 against the right face at high field and 2–3 near 1 T.

#### I-5: Thickness and protection arguments do not match the figures (C-02, C-03, C-04)

Fig. 3 values of R_s2ω/JB span 1.5–8, averaging about 2.6 below 1 µm and 6.3 above 4 µm. The 2D coefficient in ED Fig. 6b spans a factor of about 35, and about 6 above 1 µm. ED Fig. 6b also appears to lack the factor 2 of its caption formula, and ED Fig. 6a has a 5.8 µm point with no listed device, and its 1.8 µm value does not match ED Fig. 6b. Topological protection is not tested.

![Resistivity and normalized second-harmonic sheet resistance against thickness](figures/fig3.png)

*The lower panel's band covers a factor of five, with thin devices mostly low. From Fig. 3 of Li et al., arXiv:2606.17395v1; cropped.*

#### I-6: Harmonics do not behave as a third-order fingerprint (D-02, D-03, D-04, D-05, D-12)

Three-fold structure is strong at 0.3 T (ED Fig. 10, D3 and D7), so it is not absent below 1 T. In D1 (top face) the sin3θ amplitude peaks at 2 T (about 2.1 mΩ) and is about 0.25 mΩ at 8.9 T (ED Fig. 9c). Odd angular harmonics follow from symmetry for many responses and are reported without Fermi arcs [C-004]. No third-order coefficient is extracted to compare with any benchmark.

#### I-7: The two-arc-topology explanation is not tested (D-09)

The cited photoemission studies compare terminations of cleaved surfaces in NbP, TaP and NbIrTe4 [C-005], [C-006], [C-007]. No device is linked to an arc topology, and the measured faces are milled.

## 4. Minor and cosmetic points

- A-01: "unresolved" should say what was not measured; helicoid arc states have been reported [C-015].
- B-08: side-surface signals are mostly several, not uniformly ten, times smaller; the Top and Bottom labels of ED Fig. 5d appear exchanged relative to Fig. 2a.
- A-02: Fig. 1e prints masses 0.132 and 0.835 mₑ; text and ED Fig. 2b give 0.057 and 0.139.
- A-04: matching frequencies do not by themselves confirm Weyl fermions.
- B-01: the probed faces are milled, not pristine.
- B-06: the downturn at low current is clear only on the bottom face.
- C-05: the thin-device drop of γ′ is not shown to be an artefact of ρ.
- C-06: the TEM cited is of NbGe2.
- D-06: sin7θ cannot be checked (figures not supplied).
- D-07: "ten devices" are ten thickness sections on nine devices.
- D-08: "type-A/type-B domains" are inferred from the signal itself.
- D-10: symmetry also allows B_x B_y² terms; Fig. 4a says M_x, caption and text M_y.
- D-11: the g-factor estimate's derivation is not supplied.
- E-04: no previous attempts are cited for the priority claim.
- "Extended Data Fig. " lacks a number; the data statement has no identifier.

## 6. References

Supports use: Bachmann et al. [C-008]; Vergniory et al. [C-012]. Supports in part: Arnold et al. [C-002]; NbAs thermoelectric study [C-001] (abstract only); twisted trilayer graphene [C-004]; ARPES studies [C-005]–[C-007]; endpoint theory [C-010], [C-011]; NbGe2 TEM [C-009]. Could not be read: Ideue et al. [C-013]. The lookup found no retraction or expression of concern among the references. It found a correction on ref. 8 (10.1038/s42254-021-00378-3), an erratum on ref. 11 (10.1038/nphys3493) and a correction on ref. 17, Vergniory et al. (10.1038/s41586-020-2304-y; not opened); none bears on a number used here.

## 7. Methods

Thermal second harmonic: not excluded. Probe geometry: the face contrast is unexplained for a uniform bar. Controls: not like for like. Surface condition: not characterized for TaAs. Harmonic analysis: procedure and uncertainties missing. Normalization: internal factor-2 discrepancy. Data: no dataset identifier, no error bars. Sound practice: opposite faces on one device, no deposited platinum, multiple currents and devices.

## 8. What would settle the open questions

Smallest set for the Critical findings: items 1–3.

1. Thermal and geometry tests: show where along the bar the face contrast arises; heat-sink one sidewall or add a heater; measure Nernst response on the same device; frequency dependence.
2. The same FIB recipe, geometry and current axis on a non-topological polar semimetal.
3. Cross-section TEM and a milling-energy series.
4. Currents on every figure, and R2ω/I against I at high field.
5. A device table (dimensions, ρ, current, R2ω) and a replot of ED Fig. 6.
6. Harmonic amplitudes against B for every device; a fitted third-order coefficient with uncertainty.
7. Figs. S1–S8, the Supplementary Information and a dataset DOI.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: Sign reversal of R2ω | established |
| B-03: Surface rather than bulk origin | established in part |
| C-01: Room-temperature signal | established |
| C-02: Topologically protected response | established in part |
| D-12: Exceptionally large third-order response | established in part |
| D-13: Arc endpoints are crucial | not established |
| E-01: Fermi-arc-induced nonlinear transport | not established |
| E-02: Chirality of Fermi arcs demonstrated | not established |
| E-03: Direct probe of arcs | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Arc chirality was unresolved | 2 | Partially Supported | Minor | Medium |
| A-02 | SdH frequencies and masses | 1 | Partially Supported | Minor | High |
| A-03 | Pocket assignment | 1 | Supported | none | Medium |
| A-04 | Oscillations confirm Weyl fermions | 2 | Partially Supported | Minor | Medium |
| A-05 | Only positive magnetoresistance | 1 | Supported | none | High |
| A-06 | Linear response is the same on both sides | 1 | Supported | none | Medium |
| B-01 | Devices probe opposite surfaces | 2 | Partially Supported | Minor | Medium |
| B-02 | Sign reversal of R2ω | 2 | Supported | none | High |
| B-03 | Surface rather than bulk origin | 2 | Partially Supported | Major | Medium |
| B-04 | Thermoelectric origin ruled out | 2 | Unsupported | Major | High |
| B-05 | Measurements in linear regime | 2 | Contradicted | Major | High |
| B-06 | High-field non-monotonicity is intrinsic | 2 | Partially Supported | Minor | Medium |
| B-07 | Angular dependence at 0.5 T and 2 T | 1 | Supported | none | High |
| B-08 | Trivial surfaces ten times weaker | 2 | Partially Supported | Minor | Medium |
| B-09 | Contrast proves arc origin | 3 | Unsupported | Major | Medium |
| C-01 | Room-temperature signal | 2 | Supported | none | Medium |
| C-02 | Topologically protected response | 3 | Partially Supported | Major | Medium |
| C-03 | Rs2ω thickness independent | 2 | Contradicted | Major | High |
| C-04 | 2D coefficient sample independent | 2 | Contradicted | Major | High |
| C-05 | Thin-device drop is an artefact of damage | 2 | Unsupported | Minor | Medium |
| C-06 | TEM confirms amorphous layer | 1 | Partially Supported | Minor | High |
| C-07 | Sign independent of Hall sign | 1 | Supported | none | High |
| D-01 | Higher angular harmonics present | 2 | Supported | none | High |
| D-02 | Harmonics as Fermi-arc evidence | 3 | Unsupported | Major | High |
| D-03 | sin3θ absent below 1 T | 2 | Contradicted | Major | High |
| D-04 | sin3θ grows with field | 2 | Contradicted | Major | High |
| D-05 | sin5θ validates higher order | 2 | Partially Supported | Major | Medium |
| D-06 | Terms up to sin7θ | 2 | Cannot Evaluate | Minor | High |
| D-07 | Reproducible across all devices | 2 | Partially Supported | Minor | Medium |
| D-08 | Equal, random domain types | 2 | Unsupported | Minor | High |
| D-09 | Two arc topologies explain types | 3 | Unsupported | Major | Medium |
| D-10 | Symmetry form of Eq. (1) | 2 | Partially Supported | Minor | Medium |
| D-11 | Boltzmann needs unphysical g | 2 | Cannot Evaluate | Minor | Medium |
| D-12 | Exceptionally large third-order response | 3 | Partially Supported | Major | Medium |
| D-13 | Arc endpoints are crucial | 3 | Unsupported | Critical | High |
| E-01 | Fermi-arc-induced nonlinear transport | 3 | Unsupported | Critical | Medium |
| E-02 | Chirality of Fermi arcs demonstrated | 3 | Unsupported | Critical | Medium |
| E-03 | Direct probe of arcs | 3 | Unsupported | Critical | Medium |
| E-04 | First observation in TaAs | 2 | Cannot Evaluate | Minor | Low |
| E-05 | Abundance of topological semimetals | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhang et al., Thermoelectric Origin of Giant Nonreciprocal Charge Transport in NbAs Nanobelts, Phys. Rev. Appl. 15, 034084 (2021) | abstract | confirmed |
| C-002 | Arnold et al., Chiral Quasiparticles at the Fermi Surface of the Weyl Semimetal TaAs, Phys. Rev. Lett. 117, 146401 (2016) | full_text | confirmed |
| C-003 | Tokura and Nagaosa, Nonreciprocal responses from non-centrosymmetric quantum materials, Nat. Commun. 9, 3740 (2018) | abstract | confirmed |
| C-004 | Zhang et al., Angle-resolved transport non-reciprocity and spontaneous symmetry breaking in twisted trilayer graphene, Nat. Mater. 23, 356 (2024) | full_text | confirmed |
| C-005 | Souma et al., Direct observation of nonequivalent Fermi-arc states of opposite surfaces in the noncentrosymmetric Weyl semimetal NbP, Phys. Rev. B 93, 161112 (2016) | full_text | confirmed |
| C-006 | Xu et al., Observation of Weyl nodes and Fermi arcs in tantalum phosphide, Nat. Commun. 7, 11006 (2016) | full_text | confirmed |
| C-007 | Ekahana et al., Topological Lifshitz transition of the intersurface Fermi-arc loop in NbIrTe4, Phys. Rev. B 102, 085126 (2020) | abstract | confirmed |
| C-008 | Bachmann et al., Inducing superconductivity in Weyl semimetal microstructures by selective ion sputtering, Sci. Adv. 3, e1602983 (2017) | full_text | confirmed |
| C-009 | Li et al., Absence of diode effect in chiral type-I superconductor NbGe2, Commun. Phys. 8, 70 (2025) | full_text | confirmed |
| C-010 | Wawrzik et al., Infinite Berry Curvature of Weyl Fermi Arcs, Phys. Rev. Lett. 127, 056601 (2021) | full_text | confirmed |
| C-011 | Zhang and Nagaosa, Surface spectroscopy and surface-bulk hybridization of Weyl semimetals, PNAS 121, e2313488121 (2024) | full_text | confirmed |
| C-012 | Vergniory et al., A complete catalogue of high-quality topological materials, Nature 566, 480 (2019) | full_text | confirmed |
| C-013 | Ideue et al., Bulk rectification effect in a polar semiconductor, Nat. Phys. 13, 578 (2017) | metadata | unverified |
| C-014 | Caglieris et al., Anomalous Nernst effect and field-induced Lifshitz transition in Weyl semimetals TaP and TaAs, Phys. Rev. B 98, 201107 (2018) | full_text | confirmed |
| C-015 | Sanchez et al., Discovery of topological chiral crystals with helicoid arc states (2018 preprint) | full_text | confirmed |
| C-016 | Moll et al., Transport evidence for Fermi-arc-mediated chirality transfer in the Dirac semimetal Cd3As2, Nature 535, 266 (2016) | full_text | confirmed |
| C-017 | Wawrzik et al., preprint of C-010 (cited for top/bottom arc reversal; dropped in Phase 7) | full_text | removed |
| C-018 | Khan et al., Surface conduction and reduced electrical resistivity in ultrathin noncrystalline NbP semimetal, Science 387, 62 (2025) | full_text | confirmed |
| C-019 | Moll, Focused Ion Beam Microstructuring of Quantum Matter, Annu. Rev. Condens. Matter Phys. 9, 147 (2018) | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary Information and figs. S1, S2, S4, S6, S7, S8 were not available (no arXiv ancillary files; no published version found).
- Refs. 34, 41, 14 and Tokura–Nagaosa were read as abstracts only; ref. 30 was not opened. Other sources were read as arXiv versions.
- Figure values were read from rendered panels, with the uncertainties given; no raw data were available.
- The prior-work search was limited and cannot show that no earlier report exists.
- The checklist's benchmark for harmonic field scaling (P-16) is unverified judgement.
