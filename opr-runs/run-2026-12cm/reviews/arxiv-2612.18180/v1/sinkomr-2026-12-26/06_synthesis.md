# Review of "A ruby-lattice chromium telluride: Cr2+ square pyramids and modulated magnetic order in Cs2Cr6Te7 and A4Cr7Te10 (A = Rb, Cs)"

| | |
|---|---|
| Paper | arXiv:2612.18180v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

Citation verification: partial

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports three Cr-poor alkali chromium tellurides: Cs2Cr6Te7, whose Cr atoms form a ruby lattice, and A4Cr7Te10 (A = Rb, Cs), a fragmented version of it, with magnetic order between 113 and 128 K. The crystallography holds up: distances, densities and occupancies recompute from the tables. The magnetic story holds only in part. The title and the discussion assign a modulated ground state to Cs2Cr6Te7, on which no neutron measurement is reported. The propagation vector is determined for the Rb compound and only compatible for the Cs one. The curvature of 1/χ is misdescribed for Cs2Cr6Te7, and the stated agreement with the independent Cs4Cr7Te10 study does not hold. The single most important gap is the missing wave-vector measurement on the ruby-lattice compound.

**In plain language.** The authors made new layered materials in which chromium atoms sit on an unusual geometric pattern, and the structures are well documented. They say all three materials have a magnetic pattern that repeats every three units, but the key experiment was done on only two of them, and it fixes the period firmly for only one. Some of the magnetic analysis disagrees with the paper's own graph and with another group's measurements.

## 2. What the paper establishes

- A new ruby-lattice Cr net in Cs2Cr6Te7 built from CrTe5 square pyramids, with Cr–Cr 2.72–2.88 Å (A-01, A-02), a defect model consistent with the occupancies (A-04) and a formal valence near +2.1 (A-06).
- Isostructural A4Cr7Te10 with a fragmented ruby lattice (A-07, A-08, A-09, A-10, A-13); exchange-path geometry (D-01) and the standard expectations for their signs (D-05).
- Magnetic transitions with small hysteretic moments in the measured powders (B-01, B-02), and fit values for θ (B-04).
- Extra Bragg reflections at base temperature in both A4 powders (C-01), indexed by k = (0, 2/3, 2/3) for the Rb compound (C-02). The paper states why no magnetic structure was refined, and states that the Cs vector is not unique.
- Background and priority statements that stood up to the search made here (A-14, E-01, E-02, E-08).

## 3. Main problems

### 3.1 Critical

No finding is rated Critical.

### 3.2 Major

#### I-1: No wave-vector measurement supports modulated order in Cs2Cr6Te7 (C-05)

The title names "modulated magnetic order in Cs2Cr6Te7", and p. 23 says all three compounds have a modulated ground state. Neutron diffraction is reported only for Rb4Cr7Te10 and Cs4Cr7Te10 (pp. 8–9, 21–23). What is shown for Cs2Cr6Te7 is order near 114 K with a small, non-saturating moment (Figure 4a, c), which a ferrimagnet, canted antiferromagnet or glass would also give. The abstract's neutron sentence is correctly limited to A4; the title, p. 23 and the conclusion need the same limit, or diffraction data on Cs2Cr6Te7.

#### I-2: The independent Cs4Cr7Te10 data do not agree as described (E-03, C-07)

Zhao et al. (arXiv:2604.12680v2) report crystals with a nearly temperature-independent susceptibility, no long-range order and an anomaly at 130 K. At 1 T their orientational average is about 0.0012 and 0.0014 emu mol⁻¹ per Cr at 300 and 150 K, if their mole is one formula unit; Figure 4d here gives 0.0033 and 0.010. That is a factor of 2.6 and 7. Only H∥b at 300 K agrees within 1.4. The unit of their mole is inferred from their Debye temperature. The transition temperatures are 113 and 130 K, and no temperature-dependent neutron data tie the reflections to either. A quantitative overlay, phase analysis of both specimens and an order-parameter scan would settle it.

#### I-3: The origin of the small moment is not established (B-03, C-06)

The moments are measured on powders whose phase purity is not shown in the main text. The Rb neutron specimen holds 5 mol % Rb7.8Cr16Te18O5, about 11 % of its Cr if counted per formula unit; its magnetism is not reported, and it is not said whether the magnetization specimen is the same batch. No ordered moment was refined, so "what remains of a nearly compensated structure" is a hypothesis. It would be falsified if phase-pure single crystals of these batches showed no spontaneous moment.

#### I-4: The Cs propagation vector is not determined (C-03)

The abstract gives k = (0, 2/3, 2/3) for both A4 phases. Page 23 says several vectors fit the Cs data about equally well. A long-wavelength measurement of Cs4Cr7Te10 would decide.

#### I-5: The susceptibility-curvature argument (B-06, B-07)

The text says 1/χ of both Cs phases lies below the Curie–Weiss line. In Figure 4d the Cs2Cr6Te7 curve lies above it from about 140 to 200 K (62.0 against 59.4 at 150 K; 75.5 against 73.2 at 170 K). The departure is small but has the opposite sign, so the ferrimagnet reading applies at most to Cs4Cr7Te10. No temperature-independent term was fitted.

![Figure 4d of the paper: inverse susceptibility with Curie-Weiss lines](figures/fig4d_susceptibility.png)

*What to look at: the blue (Cs2Cr6Te7) curve rises above its dashed line between about 140 and 200 K. From Fig. 4d of Röseler et al., arXiv:2612.18180v1; cropped, otherwise unchanged.*

#### I-6: Competition as the cause of the modulation is not tested (D-06)

The competing couplings are computed (unconverged, SI unseen) for Cs2Cr6Te7, where k is unmeasured, and the modulation is measured in A4, where no couplings are given. That A4 keeps the triangle edges and square diagonals (p. 24) does not fix its couplings, since the hexagon edges are replaced. A wave-vector calculation from A4 couplings would test it.

#### I-7: The d4 Cr2+ state is inferred from geometry (A-03)

Stoichiometry supports a formal valence near +2. No spectroscopy is reported, and short metal–metal contacts and covalency, both noted in the paper, can also set the coordination. X-ray absorption would test it.

## 4. Minor and cosmetic points

- B-08: the "about 2.5 µB" moment as a sign of competing interactions rests on a tangent Curie–Weiss fit; for Cs4Cr7Te10 the same route gives 1.5–1.7 µB against a DFT site average of 3.0 µB. Competition itself is argued separately from the exchange paths (p. 24).
- B-09: the Rb-for-Cs trend is assigned to interlayer spacing from two specimens that also differ in purity and cell shape.
- B-05: Figure 4d implies µeff ≈ 2.53 µB for Cs4Cr7Te10; text and Table 3 say 2.26.
- D-04: p. 20 reads the sign of θ as the sign of net exchange; p. 24 says it should not be.
- C-04: a collinear up–up–down sequence also has period three.
- A-05: EDS Te differs from refinement by 2.9 quoted standard deviations; Cr is given as 5.24 and 5.28.
- A-11: the basal bonds in A4 are not shorter than in Cs2Cr6Te7.
- A-15: the Cr:Te ratio is raised, not lowered.
- B-10: the Cs2 curve is still bending well above 2 T.
- E-04: the net moment is not the only disagreement with reference 39.
- E-05: the 2D-magnet reading of another group's entropy is asserted.
- E-07: "the only other examples" is not backed by a survey.
- Cannot evaluate: A-12, B-11, D-02, D-03, D-07 (Supporting Information), E-06 (source not opened).
- Typos: Table 2 header "Cr6-x"; Table 1 index-range labels for the Rb column; Figure 6 labels two paths J_o1; Figure 5 says 2 K for Cs while p. 9 gives 1.5 K for HRPT.

## 6. References

Reference 39 supports the structural agreement but not the susceptibility or transition-temperature agreement. References 16 and 9 support their use. References 37, 14, 31 and 38 were not opened.

## 7. Methods

Single-crystal structure work is sound. Magnetometry lacks phase analysis of the measured powders and a χ0 term. The neutron work is candid about why no structure was refined but covers two of three compounds, at base temperature and 150 K only. DFT results sit in an unavailable SI. No data deposit beyond the CCDC files is named.

## 8. What would settle the open questions

1. Neutron diffraction on Cs2Cr6Te7 (resolves I-1).
2. Single-crystal or quantified phase-pure magnetization of all three compounds.
3. An order-parameter scan and heat capacity on the Cs4Cr7Te10 batch.
4. Long-wavelength diffraction on Cs4Cr7Te10.
5. Susceptibility to higher temperature with a χ0 fit; a refit of the Cs4 data.
6. X-ray absorption for the Cr valence; couplings for A4Cr7Te10 with a wave-vector calculation.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Ruby-lattice Cr net | established |
| A-02: Square-pyramidal building units | established |
| A-03: Pyramid as Jahn–Teller fingerprint of d4 Cr2+ | established in part |
| A-08: Fragmented ruby lattice | established |
| A-13: Cr-poor route gives new lattices | established |
| B-01: Ordering temperatures | established |
| B-02: Measured moments and coercivities | established |
| B-03: Moments far below the ordered moment | established in part |
| C-01: New reflections, so not a simple ferromagnet | established |
| C-02: Propagation vector of Rb4Cr7Te10 | established |
| C-03: Same vector stated for both compounds | established in part |
| C-05: Modulated order in Cs2Cr6Te7 | established in part (small net moment; modulation not shown) |
| E-01: First chalcogenide and first Cr2+ ruby lattice | established |
| E-02: Rarity of the ruby lattice | established |
| E-08: Outlook and model-system statement | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Ruby-lattice Cr net | 2 | Supported | — | High |
| A-02 | Square-pyramidal building units | 2 | Supported | — | High |
| A-03 | Pyramid as Jahn–Teller fingerprint of d4 Cr2+ | 2 | Partially Supported | Major | Medium |
| A-04 | Cr4Te2-for-Cs defect model | 2 | Supported | — | Medium |
| A-05 | Refined composition against EDS | 1 | Partially Supported | Minor | Medium |
| A-06 | Formal valence stays divalent | 1 | Supported | — | High |
| A-07 | A4Cr7Te10 structure | 2 | Supported | — | High |
| A-08 | Fragmented ruby lattice | 2 | Supported | — | High |
| A-09 | Rb shrinks interlayer spacing | 1 | Supported | — | High |
| A-10 | Mostly divalent Cr in A4Cr7Te10 | 1 | Supported | — | Medium |
| A-11 | Pyramid bond lengths and size | 1 | Partially Supported | Minor | High |
| A-12 | Stacking disorder | 1 | Cannot Evaluate | Minor | Medium |
| A-13 | Cr-poor route gives new lattices | 2 | Supported | — | Medium |
| A-14 | Classical ruby-lattice ground state | 1 | Supported | — | High |
| A-15 | Ratio stated the wrong way round | 1 | Contradicted | Cosmetic | High |
| B-01 | Ordering temperatures | 2 | Supported | — | Medium |
| B-02 | Measured moments and coercivities | 2 | Supported | — | Medium |
| B-03 | Moments far below the ordered moment | 2 | Partially Supported | Major | Medium |
| B-04 | Weiss temperatures and two effective moments | 1 | Supported | — | High |
| B-05 | Effective moment of Cs4Cr7Te10 | 1 | Contradicted | Minor | High |
| B-06 | Curvature of 1/χ in the Cs phases | 2 | Contradicted | Major | High |
| B-07 | Ferrimagnet-like form and lower true θ | 2 | Partially Supported | Major | Medium |
| B-08 | Non-integer moment from Curie–Weiss and DFT | 2 | Unsupported | Minor | Medium |
| B-09 | Rb substitution trend and cause | 2 | Unsupported | Minor | Medium |
| B-10 | Non-saturation and linear rise | 1 | Partially Supported | Minor | High |
| B-11 | ZFC and FC separate at TC | 1 | Cannot Evaluate | Minor | Medium |
| C-01 | New reflections, so not a simple ferromagnet | 2 | Supported | — | Medium |
| C-02 | Propagation vector of Rb4Cr7Te10 | 2 | Supported | — | Medium |
| C-03 | Same vector stated for both compounds | 2 | Partially Supported | Major | High |
| C-04 | What a 2/3 component implies | 1 | Partially Supported | Minor | High |
| C-05 | Modulated order in Cs2Cr6Te7 | 2 | Partially Supported | Major | Medium |
| C-06 | Net moment as uncompensated remainder | 2 | Unsupported | Major | Medium |
| C-07 | Magnetic order is the reported 130 K transition | 2 | Unsupported | Major | Medium |
| D-01 | Exchange-path geometry | 1 | Supported | — | High |
| D-02 | DFT exchange signs | 2 | Cannot Evaluate | Minor | Medium |
| D-03 | Fixed-spin-moment DFT moments | 2 | Cannot Evaluate | Minor | Medium |
| D-04 | Sign of θ gives sign of net exchange | 1 | Contradicted | Minor | High |
| D-05 | Direct AFM and FM superexchange mechanism | 1 | Supported | — | Medium |
| D-06 | Competition causes the modulated order | 2 | Unsupported | Major | Medium |
| D-07 | Signs drawn for the A4 lattice | 2 | Cannot Evaluate | Minor | Medium |
| E-01 | First chalcogenide and first Cr2+ ruby lattice | 2 | Supported | — | Low |
| E-02 | Rarity of the ruby lattice | 1 | Supported | — | Medium |
| E-03 | Agreement with the other Cs4Cr7Te10 study | 2 | Contradicted | Major | Medium |
| E-04 | Only disagreement is the net moment | 1 | Contradicted | Minor | High |
| E-05 | Small entropy as 2D magnetism | 2 | Unsupported | Minor | Medium |
| E-06 | K2Cr3S4 precedent | 1 | Cannot Evaluate | Minor | Low |
| E-07 | Motif otherwise rare | 2 | Unsupported | Minor | Low |
| E-08 | Outlook and model-system statement | 1 | Supported | — | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhao, Z. et al., Cs4Cr7Te10: Interwoven Reconstructed Archimedean and Kagome Lattices with a Possible Phase Transition near 130 K (2026) | full_text | confirmed |
| C-002 | Jeschke, H. O.; Guterding, D.; Ghosh, P., Realization of the Ruby Lattice Antiferromagnet in Layered Transition-Metal Fluorides (2026) | full_text | confirmed |
| C-003 | Richter, J.; Schulenburg, J.; Honecker, A., Quantum magnetism in two dimensions (2004) | full_text | confirmed |
| C-004 | Ghosh, P. et al., Towards a quantum ruby lattice antiferromagnet (2026) | full_text | confirmed |
| C-005 | Ghazanfari, M. R. et al., Structural, Electronic, and Magnetic Curiosities of an Unprecedented Chromate(II), Chem. Mater. (2024) | metadata | unverified |
| C-006 | Guo, S. et al., Magnetic compounds with exotic Archimedean lattices, The Innovation 6, 100981 (2025) | metadata | unverified |
| C-007 | Kobayashi, S. et al., Competition between the direct exchange interaction and superexchange interaction, Inorg. Chem. (2016) | metadata | unverified |
| C-008 | Witteveen, C. et al., In-Plane Ferromagnetism and Critical Dynamics in Alkali-Deficient K1-xCrTe2 Single Crystals (2026) | full_text | confirmed |
| C-009 | Sheath, B. C. et al., Structures and Magnetic Ordering in Layered Cr Oxide Arsenides Sr2CrO2Cr2OAs2 and Sr2CrO3CrAs, Inorg. Chem. (2022) | none | unverified |
| C-010 | Mugiraneza, S.; Hallas, A. M., Tutorial: a beginner's guide to interpreting magnetic susceptibility data with the Curie-Weiss law, Commun. Phys. (2022) | full_text | confirmed |

## Appendix C: Limits of this review

- The Supporting Information was not available (no arXiv ancillary files, no published version): A-12, B-11, D-02, D-03, D-07 cannot be evaluated, and phase fractions, the k-search and the ZFC data were not seen.
- References 37, 14, 31 and 38 were not opened; some repository hosts could not be reached from this session.
- References 16, 9, 39 were read as arXiv versions; 16, 9 and the other long sources were read in the relevant passages, not end to end.
- Figure values were read from the rendered PDF; no raw data.
- Priority searches were brief and not exhaustive.
