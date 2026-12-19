# Review of "Ambient-pressure superconductivity in bulk single crystals of La5Ni4O10"

| | |
|---|---|
| Paper | arXiv:2611.12788, version v2 (20 Nov 2026) |
| Notices on the paper | none found (arXiv listing opened 2026-12-19: no correction, expression of concern or retraction) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports bulk single crystals of the four-layer nickelate La5Ni4O13 grown at 5-7 GPa, a CaH2 reduction of the crystals to the square-planar La5Ni4O10, and ambient-pressure superconductivity in the reduced crystals with an onset near 18-19 K. The central claim that the reduced crystals are bulk ambient-pressure superconductors is supported: resistance, ZFC magnetization and specific heat each show a transition at about the same temperature, and the specific heat indicates that about half of the electronic specific heat is gapped. Two statements need narrowing: the shielding fraction "above 60%" is quoted from raw 4πM/H without demagnetization or a consistent crystal size and volume (I-2); and the reduced phase is called "fully reduced" with a nominal Ni valence of +1.25 although the paper's own oxygen content (9.6) implies +1.05 (I-1), so "the layer number alone tunes the nickel valence" is not shown. A third, the reading of a resistance upturn near 90-100 K as charge order that fixes the doping position, needs only a caveat (Section 4, G-04). The single most important reason is that the oxygen content and Ni valence of the crystals that were measured are not established.

**In plain language.** The authors made small crystals of a layered nickel oxide, removed oxygen from them with a chemical treatment, and found that the treated crystals carry electricity without resistance below about 18 K (-255 °C) at ordinary pressure. Three different measurements agree that this is real and involves a large part of the crystal. What is less certain is how large that part is (the "above 60%" figure comes from an uncorrected magnetic measurement), what the electronic doping of the superconducting material is (their own oxygen measurement does not match what they assume), and whether the number of layers alone controls it (only one layer number was measured here).

## 2. What the paper establishes

- **Crystals.** Single crystals of monoclinic La5Ni4O13 (stacking period 17.83 Å, recomputed from Table 1) were grown from sol-gel precursors at 5-7 GPa, and La6Ni5O16 (21.65 Å) was reproduced (A-01 to A-04, A-08). The batch comparison in Fig. SM5 shows single-phase sol-gel batches and a La4Ni3O10-contaminated solid-state batch.
- **Reduction.** CaH2 reduction at 300 °C removes the apical oxygen and keeps the crystals single crystalline (C-01); the thermogravimetric arithmetic reproduces (C-06, C-07); the as-grown oxygen content is 12.89, within 1% of nominal.
- **Superconductivity.** Reduced crystals from both direct and indirect reduction show a diamagnetic onset near 18 K (D-01); a pinned type-II hysteresis loop is seen (D-03, in part); the over-reduced control crystals show no signal (D-05); an anomaly absent in the as-grown compound sits at the transition in the specific heat (E-01, E-05); a paint-contacted crystal reaches a resistance within a few percent of zero and responds to field (F-01); all four reduced crystals show a hysteretic resistance upturn near 100 K (F-03); the coherence lengths recompute from the quoted slopes (F-08). Together these support G-01: bulk ambient-pressure superconductivity with onset near 18-19 K in a large fraction of the crystal volume.
- **Methods done well.** The raw data are shown next to the fits (Fig. 3d-f, SM10); the as-grown compound serves as a specific-heat null; three Hc2 criteria and two model forms are reported with the main systematic named; the weaker crystals and the over-reduced crystals are displayed in the Supplement; the specific-heat discussion discloses the alternatives it cannot exclude (SM p. 19).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Oxygen content and Ni valence of the superconducting phase are not established (C-03, G-02)

The paper calls the reduced crystals "fully reduced" La5Ni4O10 (C-03) and says "the layer number alone tunes the nickel valence into the superconducting regime" (G-02). The oxygen content it measures is 9.605 by TGA (recomputed from 3.11 wt%) and 9.5(17) by EDX (p. 4, p. 3, Fig. 2j). That is 0.4 O per formula unit below the ideal 10, about 3.7 times the deviation of the as-grown sample from its nominal 13, and corresponds to a Ni valence of (2 × 9.605 - 15)/4 = +1.05, against the nominal +1.25 used in Fig. 4f and the Discussion. No uncertainty, sample mass or atmosphere is given for the TGA, whose Fig. 2j caption names only "reduced single crystals" without their number or batch; the EDX uncertainty (±1.7) spans O8 to O11. The independent n = 5 study places its optimum at a TGA oxygen content of 12.7, above its ideal 12.0, and says that its bulk TGA value is likely slightly higher than the intrinsic oxygen content [C-001], so the two studies' valences cannot be ordered by the nominal 1/n (La6Ni5O12.7 gives +1.48, this paper's O9.6 gives +1.05). The n = 3 point in Fig. 4f is a Pr-substituted compound with a few-percent superconducting fraction [C-002]. Only n = 4 is measured in this paper. The result "superconductivity in the unsubstituted square-planar n = 4 phase" stands; that the layer number is the control variable is an inference from nominal stoichiometry. Settling it needs the oxygen content and Ni valence of the measured crystals with uncertainties, and Tc against measured oxygen content for n = 4 and n = 5 crystals reduced together.

#### I-2: The shielding fraction is quoted without demagnetization or a consistent crystal size and volume (D-04, D-06, D-07)

The abstract's "shielding fraction above 60%" is read from Fig. 3b at 10 Oe, where one curve of the best crystal reaches 4πM/H ≈ -0.87 (±0.05 scatter); the same crystal gives -0.57 at 50 Oe, -0.36 at 100 Oe and -0.15 at 1 kOe, all below the quoted Hc1 ≈ 1060 Oe. The data are uncorrected, and the Supplement equates a raw -0.6 with "a reproducible shielding fraction of 60%" (SM p. 11). The paper describes the crystals in two ways that do not agree: "typically 200×200×100-200 µm3" with "a mass of roughly 0.01-0.02 mg", although those dimensions at 7.04 g cm-3 weigh 0.028-0.056 mg (D-07); and weighed masses of 0.009-0.012 mg for the best crystals in Fig. SM8, which for 200 µm platelets (the Fig. 3a caption) means 32-43 µm thickness. For the stated dimensions the Prozorov-Kogan formula gives N = 0.31-0.40 [C-010] and the 10 Oe value corresponds to about 52-60% (48-64% with their stated accuracy ΔN < 0.05); for platelets of the weighed mass N ≈ 0.17 and it corresponds to about 70%; if the stated dimensions are right and the moment was normalized with the weighed mass, the plotted value is too large by about 2.8 and the fraction would be about 20%. The paper says only that N is "minimal" (D-06) and does not say which normalization was used. ZFC shielding is also an upper bound on volume fraction, and no FC curve is visible. The specific-heat fraction of 56% is independent and of the same order, which keeps the bulk claim (G-01) standing; but it is measured on an unspecified set of crystals. The narrower statement that stands: the best crystals show raw ZFC shielding of -0.87 at 10 Oe and -0.57 at 50 Oe, which corresponds to a volume fraction of order 35-70% after correction; ">60%" is neither shown nor excluded. Settling it needs ZFC and FC curves from 1 Oe, the measured dimensions and mass of each crystal, the demagnetization factor computed from that geometry, and the volume used for the normalization.

## 4. Minor and cosmetic points

- **A-05 (Cosmetic).** The text says La5Ni4O13 and La6Ni5O16 crystallize "in the same space group"; Table 1 and Fig. 1e give P2/c and P21/c, and Fig. SM5 labels La5Ni4O13 "P21/c".
- **B-05 (Cosmetic).** Ref. 2 (square-planar Pr4Ni3O8) is cited for density-wave transitions in the RP n = 3 compounds; the statement is true for n = 3 but ref. 2 does not concern it [C-004, C-003].
- **G-07.** The abstract's first sentence says superconductivity in RP nickelates "has so far been confined" to high-pressure multilayers or strained films; the paper's own refs. 15 and 32 report bulk ambient-pressure cases [C-001, C-002].
- **A-06, A-07.** "Pressure is a necessary condition" is not tested (runs at 5 and 7 GPa only); the claim that precursor stoichiometry dominates holds within the authors' route, while the independent study obtained n = 5 from the 5:4 precursor at 5 GPa [C-001].
- **B-01, B-03.** One in-plane crystal (S1 ∥c) is not metallic above 160 K; the claimed factor of 10 in resistivity with n is far below the 1700-fold spread among the four n = 4 crystals, one of which shows about 3 µΩ cm for n = 5 and orientation labels that put the lowest resistivity along the stacking axis.
- **C-02, C-04.** "Free of residual higher-oxygen impurities" has no stated detection limit; the c-axis ratio trend of Fig. 2c is smooth for n = 2-4 but the n = 5 values have no stated source and differ from Table 1 (32.80 against 32.752 Å for n = 4; 43.61 against 43.31 Å for n = 5).
- **D-06, D-07 (Minor).** "The associated demagnetization factor is minimal" has no number and no correction; the stated dimensions give N = 0.31-0.40, the thinner platelets implied by the weighed masses give about 0.17, and the Fig. 3a caption calls the crystals platelets with a "small" factor. The stated mass (0.01-0.02 mg) does not match the stated dimensions (0.028-0.056 mg), while Fig. SM8 lists the weighed mass of each plotted crystal. Both are corrections after which the conclusions stand; what they do to the quoted fraction is treated in I-2.
- **D-02, D-03, D-08, D-09.** The "intrinsic Tc" statement is not tested against oxygen content; the Hc1 value has no stated method and is out of scale with Fig. 3b; of the 0.01 mg crystals three shield -0.55 to -0.63 while unlabelled crystals in SM8a shield -0.05 to -0.11; the reduction window rests on two reduction times.
- **E-02, E-03, E-04, E-06.** The quoted 53-57% for fSC varies only the fit windows; the jump comparison with BCS uses the height of a broadened peak; the "independent check" of the phonon background is a different compound; the Discussion drops the SM's statement that multiband superconductivity cannot be excluded, and calls the residual-γ region "a gapped insulating state with finite gamma".
- **F-02, F-04, F-05, F-06, F-07.** The residual resistance in Fig. 4c is about 5-6% of R(20 K), not 2%; the density-wave label has no bulk probe; γ ≈ 2.4 is one value in a 1.9-3.6 range and a lower bound; the three-dimensionality argument compares ξc(0) with the intra-block and spacer gaps instead of the block period (1.64 nm); the orbital extrapolation of Hc2∥(0) is 31-81 T depending on criterion.
- **G-04 (Minor).** The Discussion says that the coexistence of superconductivity with "an anisotropic charge order or MIT around 90 K" "shows that the compound resides in the lower doping regime of the dome and reveals clear analogy to cuprates". The only data are a hysteretic resistance upturn with no 14 T effect (Fig. 4a,e); the abstract itself says it "may arise from a partially gapped Fermi surface or from the non-superconducting volume fraction"; no specific-heat, susceptibility or diffraction probe crosses 90-100 K; the independent n = 5 study ties a 94 K hysteretic feature to incomplete reduction while calling its origin elusive [C-001]; and the doping position rests on the nominal valence of I-1. No title or abstract conclusion rests on it, so it is a caveat, not a finding that changes a conclusion. A bulk probe across 90-100 K would settle it.
- **G-03, G-05, G-06.** "Unambiguously" and "agree remarkably well" overstate; no crystallinity measurement supports "better crystallinity"; the dome-shift reading uses nominal valences.
- **Items with no claim attached (Cosmetic).** Tc_onset ≈ 18.7 K in the abstract does not appear in the text (17.2 K for sample S2; "Tc ≃ 18 K"); the anomaly is "near 90 K" in the abstract and "near 98 K" in the text, and Fig. 4e shows a minimum at 98-100 K; the Fig. 3 caption letters d, e, f are used twice and the text points to "Fig. 3d" and "Fig. 3c" for magnetization curves; Ref. 33 is printed with the formula Ni3O10 where its record reads Ni3O8; Table 1 lacks R factors and occupancies, and lists two Ni sites for La6Ni5O16; Methods lack TGA, EDX and mass-weighing descriptions; no data or code availability statement is given.

## 5. Concerns raised at intake

None: this was a standard review and the intake question was not asked because the run was automated.

## 6. References

Nine references and one outside source were read. Refs. 15 (the La6Ni5O12 study) and 32 (the trilayer study) were read in full text; their use in the paper is correct for what is cited (15 supports; 32 supports in part, since the n = 3 point involves Pr substitution and a few-percent fraction), but 15 also shows that bulk ambient-pressure superconductivity in a square-planar nickelate preceded this paper (G-07) and offers an alternative origin of the 94 K feature (G-04). Ref. 27 supports the susceptibility trend in part. From abstracts: refs. 33, 17, 14 support their statements; ref. 20 supports in part ("remains insulating" is stronger than the source); ref. 2 does not support the n = 3 density-wave statement (it concerns Pr4Ni3O8); ref. 24 could not be judged from its abstract. Refs. 25, 26, 34, 35, 38, 39, 40 and 41 were record-checked only and not opened. All 44 reference records match their DOIs or arXiv identifiers; ref. 39 carries an Author Correction (content not read).

## 7. Methods

The methods topics are in 05_methods.md. In brief: crystal growth and XRD identify the phases (sound; no R factors, no imaging); reduction and composition are the weakest topic (TGA and EDX do not fix the oxygen content or valence); the SQUID analysis lacks the demagnetization and volume correction; the specific-heat analysis is carefully described but depends on a phonon model without an in-field normal state or a stated sample mass; transport and the Hc2 analysis present their criteria and systematics openly but mix contacts and quote one anisotropy value; the quantities from different probes are not compared on the same crystals; no data or code are available.

## 8. What would settle the open questions

1. The oxygen content (with repeated TGA and stated conditions, and a hydrogen check) and an independent Ni valence for crystals from the superconducting batches (I-1). This and item 2 are the smallest set that settles the Major findings.
2. ZFC and FC magnetization from 1 Oe for each crystal with the computed demagnetization factor, the measured volume and a table of all crystals measured (I-2).
3. Specific heat of crystals that also have SQUID data, with sample mass, addenda fraction and a field that suppresses the anomaly to fix γn.
4. A bulk probe across 90-100 K (specific heat, magnetization, low-temperature diffraction) and a same-crystal comparison of the two contact methods (G-04).
5. Tc against measured oxygen content for n = 4 and n = 5 crystals grown and reduced in one study.
6. Angle-dependent Hc2 and higher fields, with the coherence length compared with the block period.
7. Deposit the raw M(T), Cp(T), R(T) curves, CIF files and fit scripts.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: bulk single crystals of La5Ni4O13 grown by HPHT | established |
| C-03: reduction "essentially to completion", a "fully reduced" La5Ni4O10 | established in part |
| D-04: shielding / volume fraction above 60% | established in part |
| E-01: a specific-heat jump confirms a bulk pairing transition | established |
| F-01: zero (near-zero) resistance | established |
| G-01: a bulk, ambient-pressure superconductor with onset about 18.7 K | established |
| G-02: the layer number alone tunes the Ni valence into the superconducting regime | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Bulk single crystals of La5Ni4O13 by HPHT growth | 2 | Supported | none | Medium |
| A-02 | Space group and Ni sites of La5Ni4O13 | 1 | Supported | none | Medium |
| A-03 | Single-phase Rietveld fit of crushed crystals | 1 | Supported | none | Medium |
| A-04 | Phase-pure n = 4 and n = 5 batches from the precursor ratio | 1 | Supported | none | Medium |
| A-05 | "Same space group" for n = 4 and n = 5 | 1 | Contradicted | Cosmetic | High |
| A-06 | Pressure is "necessary" for the higher-n phases | 2 | Unsupported | Minor | Medium |
| A-07 | Precursor stoichiometry, not pressure, selects n | 2 | Partially Supported | Minor | Medium |
| A-08 | The ambient-pressure limit on n is overcome | 1 | Supported | none | Medium |
| B-01 | Metallic, roughly linear in-plane resistance | 1 | Partially Supported | Minor | Medium |
| B-02 | Anomaly near 150 K in La5Ni4O13 | 2 | Supported | none | Medium |
| B-03 | Resistance falls by a factor of 10 with n | 1 | Unsupported | Minor | High |
| B-04 | Susceptibility maxima at 450 K and 300 K | 1 | Supported | none | Medium |
| B-05 | n = 2 and n = 3 RP compounds host density-wave transitions | 1 | Partially Supported | Cosmetic | Medium |
| C-01 | Single crystallinity preserved after reduction | 2 | Supported | none | Medium |
| C-02 | Single-phase I4/mmm powder fit, "free of" higher-oxygen impurities | 2 | Partially Supported | Minor | Medium |
| C-03 | Reduction "essentially to completion", a "fully reduced" La5Ni4O10 | 2 | Partially Supported | Major | Medium |
| C-04 | Linear c-axis contraction across n | 1 | Partially Supported | Minor | Medium |
| C-05 | EDX stoichiometry | 1 | Supported | none | Medium |
| C-06 | TGA of the as-grown sample | 1 | Supported | none | Medium |
| C-07 | TGA of the reduced sample | 1 | Supported | none | High |
| D-01 | Superconductivity in directly and indirectly reduced crystals | 1 | Supported | none | High |
| D-02 | Same Tc for every crystal, "intrinsic" to the fully reduced phase | 2 | Partially Supported | Minor | Medium |
| D-03 | Hysteresis loop and Hc1 ≈ 1060 Oe | 2 | Partially Supported | Minor | Medium |
| D-04 | Shielding fraction above 60% | 2 | Partially Supported | Major | Medium |
| D-05 | Background subtraction with over-reduced crystals | 1 | Supported | none | Medium |
| D-06 | Demagnetization factor "minimal" | 2 | Unsupported | Minor | Medium |
| D-07 | Crystal mass from the stated dimensions | 1 | Contradicted | Minor | High |
| D-08 | "All" 0.01 mg crystals show about -0.65 | 2 | Partially Supported | Minor | Medium |
| D-09 | Reduction conditions limit the superconducting fraction | 2 | Partially Supported | Minor | Medium |
| E-01 | A specific-heat jump confirms a bulk pairing transition | 2 | Supported | none | Medium |
| E-02 | Superconducting fraction fSC ≈ 56% | 2 | Partially Supported | Minor | Medium |
| E-03 | Size of the jump against the BCS value | 2 | Partially Supported | Minor | Medium |
| E-04 | Independent check of the phonon background | 2 | Partially Supported | Minor | Medium |
| E-05 | Broad transition from inhomogeneous oxygen reduction | 2 | Supported | none | Medium |
| E-06 | Three components explained by oxygen inhomogeneity, not multi-gap pairing | 2 | Partially Supported | Minor | Medium |
| F-01 | Near-zero resistance with untreated silver paint, finite with cured epoxy | 2 | Supported | none | Medium |
| F-02 | Residual of "roughly 2%" from surface decomposition | 1 | Partially Supported | Minor | Medium |
| F-03 | The 90-100 K resistive feature in all samples | 1 | Supported | none | Medium |
| F-04 | A density-wave-like transition | 2 | Unsupported | Minor | Medium |
| F-05 | Hc2 anisotropy and the power-law exponent | 2 | Partially Supported | Minor | Medium |
| F-06 | Anisotropic three-dimensional superconductivity | 2 | Partially Supported | Minor | Medium |
| F-07 | Hc2∥(0) ≈ 63 T against the Pauli limit | 2 | Partially Supported | Minor | Medium |
| F-08 | Coherence lengths and interplane distances | 1 | Supported | none | Medium |
| G-01 | A bulk, ambient-pressure superconductor with Tc,onset ≈ 18.7 K | 2 | Supported | none | Medium |
| G-02 | The layer number alone tunes the Ni valence into the superconducting regime | 3 | Partially Supported | Major | Medium |
| G-03 | "Unambiguously" bulk, with fractions that "agree remarkably well" | 2 | Partially Supported | Minor | Medium |
| G-04 | Coexistence with a 90 K order shows a lower-doping position and a cuprate analogy | 2 | Unsupported | Minor | Medium |
| G-05 | Raised Tc compared with films suggests better crystallinity | 1 | Unsupported | Minor | Medium |
| G-06 | A dome shift explains the near-equal Tc of n = 4 and n = 5 | 2 | Unsupported | Minor | Medium |
| G-07 | Superconductivity "so far confined" to high-pressure multilayers or films | 1 | Contradicted | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Shi et al., Bulk superconductivity in quintuple-layer square-planar nickelate La6Ni5O12, arXiv:2610.20249 (2026) (arxiv:2610.20249) | full_text | confirmed |
| C-002 | H.-B. Ahn et al., Superconductivity at the metal-insulator phase boundary in a bulk nickelate at ambient pressure, arXiv:2609.19686 (2026) (arxiv:2609.19686) | full_text | confirmed |
| C-003 | P. Reiss et al., High temperature transitions in Ruddlesden-Popper nickelates La(n+1)Ni(n)O(3n+1), arXiv:2606.27040 (2026) (arxiv:2606.27040) | full_text | confirmed |
| C-004 | J. Zhang et al., Large orbital polarization in a metallic square-planar nickelate, Nature Physics 13, 864 (2017) (doi:10.1038/nphys4149) | abstract | confirmed |
| C-005 | X. Chen et al., Competing Charge/Spin-Stripe and Correlated Metal Phases in Trilayer Nickelates (Pr1-xLax)4Ni3O8, Chemistry of Materials 34, 4560 (2022) (doi:10.1021/acs.chemmater.2c00371) | abstract | confirmed |
| C-006 | Q. Li et al., Absence of superconductivity in bulk Nd1-xSrxNiO2, Communications Materials 1, 16 (2020) (doi:10.1038/s43246-020-0018-1) | abstract | confirmed |
| C-007 | G. A. Pan et al., Superconducting phase diagram of multilayer square-planar nickelates, Science 392, 1390 (2026) (doi:10.1126/science.adp4440) | abstract | confirmed |
| C-008 | Z. Li et al., Epitaxial growth and electronic structure of Ruddlesden-Popper nickelates (La(n+1)Ni(n)O(3n+1), n = 1-5), APL Materials 8, 091112 (2020) (doi:10.1063/5.0018934) | abstract | confirmed |
| C-009 | M. Xu et al., Pressure-dependent insulator-metal-insulator behavior in Sr-doped La3Ni2O7, Advanced Electronic Materials 10, 2400078 (2024) (doi:10.1002/aelm.202400078) | abstract | unverified |
| C-010 | R. Prozorov and V. G. Kogan, Effective Demagnetizing Factors of Diamagnetic Samples of Various Shapes, Phys. Rev. Applied 10, 014030 (2018) (doi:10.1103/PhysRevApplied.10.014030) | full_text | confirmed |
| C-011 | M. Tinkham, Introduction to Superconductivity, 2nd ed., McGraw-Hill (1996) (no identifier) | none | unverified |
| C-012 | V. V. Poltavets et al., La3Ni2O6: A new double T'-type nickelate with infinite Ni1+/2+O2 layers, J. Am. Chem. Soc. 128, 9050 (2006) (doi:10.1021/ja063031o) | metadata | unverified |
| C-013 | V. V. Poltavets et al., Crystal structures of Ln4Ni3O8 (Ln = La, Nd) triple layer T'-type nickelates, Inorg. Chem. 46, 10887 (2007) (doi:10.1021/ic701480v) | metadata | unverified |
| C-014 | A. M. Clogston, Upper limit for the critical field in hard superconductors, Phys. Rev. Lett. 9, 266 (1962) (doi:10.1103/PhysRevLett.9.266) | metadata | unverified |
| C-015 | B. S. Chandrasekhar, A note on the maximum critical field of high-field superconductors, Appl. Phys. Lett. 1, 7 (1962) (doi:10.1063/1.1777362) | metadata | unverified |
| C-016 | N. R. Werthamer, E. Helfand and P. C. Hohenberg, Temperature and purity dependence of the superconducting critical field Hc2. III, Phys. Rev. 147, 295 (1966) (doi:10.1103/PhysRev.147.295) | metadata | unverified |
| C-017 | Y. Liu et al., Superconductivity and normal-state transport in compressively strained La2PrNi2O7 thin films, Nature Materials 24, 1221 (2025) (doi:10.1038/s41563-025-02258-y) | metadata | unverified |
| C-018 | Y.-T. Hsu et al., Fermi-liquid transport beyond the upper critical field in superconducting La2PrNi2O7 thin films, Nature Communications 17, 3760 (2026) (doi:10.1038/s41467-026-70250-4) | metadata | unverified |
| C-019 | K. Wang et al., Pauli-limited upper critical field and anisotropic depairing effect of La2.82Sr0.18Ni2O7 superconducting thin film, Materials Today 95, 103269 (2026) (doi:10.1016/j.mattod.2026.103269) | metadata | unverified |

## Appendix C: Limits of this review

- Values read from figures were read from enlarged panels (300 dpi or more) with reading uncertainties of ±0.03 in 4πM/H and ±0.5 K in temperature, as recorded in 00_extraction.md; the review had no access to the numerical data behind the figures, to CIF files or to the instrument settings.
- Estimates that are the reviewer's and not the paper's are marked in the text as estimates or calculations; the demagnetization factors N = 0.31-0.40 (stated dimensions) and about 0.17 (weighed masses) are calculations from an interpolation formula whose authors state an accuracy of ΔN < 0.05 for cuboids, and the ±10 mJ mol-1 K-2 systematic on γn is an estimate.
- Not opened: refs. 25, 26, 34, 35, 38, 39, 40, 41 (record checked at Crossref only; C-012 to C-019), the full text of refs. 2, 14, 17, 20, 24 and 33 (abstracts only), and the textbook benchmark for the Lawrence-Doniach crossover (C-011). The 3 GPa synthesis the paper cites to ref. 24 was not seen. The Author Correction on ref. 39 was not read.
- Because of these sources, the citation verification is partial: statements that rest on C-011 and on the record-only references are marked unverified. No Contradicted verdict and no Critical severity rests on an unverified source.
- The Supplemental Material is part of the PDF and was read; nothing the main text refers to was missing. The authors were not contacted and nothing about the authors was looked up.
- This is an AI-assisted draft for a qualified person to check.
