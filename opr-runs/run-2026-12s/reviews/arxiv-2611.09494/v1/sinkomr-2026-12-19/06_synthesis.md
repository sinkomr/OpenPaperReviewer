# Review of "Interplay of Ni Order and Local Moments in Intercalated NixNbS2"

| | |
|---|---|
| Paper | arXiv:2611.09494, version v1 (6 Nov 2026) |
| Notices on the paper | none found (arXiv abstract page opened 2026-12-19; no correction, withdrawal or ancillary files) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports DC susceptibility of nine NixNbS2 single-crystal batches (EDX x = 0.10–0.57) with powder-XRD Ni order for six of them and DFT+U calculations for ordered Ni arrangements. It claims three magnetic regimes: long-range antiferromagnetic order only for 0.25 ≤ x ≤ 0.33 (TN up to 96 K), a reduced moment (≈1.8 µB) with no order for x ≤ 0.18, and a reduced moment with a short-range ordered state below 10–15 K for x ≥ 0.37; that the ordered-range moment (≈2.5 µB) agrees with DFT+U; and that the moment reduction is due to disorder-enabled reduced charge transfer, so that magnetism is governed by Ni order rather than concentration. The measured trends in µeff, TN and the low-temperature anomalies are well documented and the structural characterisation in the companion paper supports the ordered and disordered assignments for six samples. What is not established is the mechanism: no measurement or calculation probes charge transfer in disordered samples, order and concentration are not varied independently, and the magnetic states are assigned from χ(T) alone. The most important reason is that the headline conclusion, that the magnetism is "governed by the (dis)order of the Ni sublattice rather than by the Ni concentration alone" through reduced charge transfer, is inferred by exclusion from DFT on ordered arrangements and from a fit-dependent µeff–χ0 correlation.

**In plain language.** The authors grew crystals of niobium disulfide with different amounts of nickel between the layers and measured how magnetic they are. Crystals with 25–33 % nickel, where the nickel atoms form a regular pattern, show the expected magnetic behaviour and a computed magnetic moment that matches the measured one. Crystals with less or more nickel, where the pattern is irregular, show a smaller magnetic response. The authors conclude that the irregularity is the cause and that the nickel shares less of its electrons with the host, but they did not measure the electron sharing, and the amount of nickel and the regularity change together across their samples, so the data fit that idea without proving it.

## 2. What the paper establishes

- The composition series and its structure: EDX compositions for nine batches and, for six of them, superstructure reflections consistent with 2×2 order at x = 0.25, √3×√3 order at x = 0.33, mixed and largely disordered Ni at x = 0.37 and 0.46, and stripe order at x = 0.57 (A-03, A-04, A-05; the companion paper [C-001] gives the quantification).
- The susceptibility phenomenology: paramagnetic behaviour to 2 K for x ≤ 0.18 (B-03), anomalies at TN = 51, 60 and 96 K at x = 0.25, 0.30, 0.33 (B-04, B-06), and a field-sensitive 10–15 K FC–ZFC anomaly for x ≥ 0.30 (B-05, Fig. B1). The data are shown in full for each sample and both field directions.
- The moment values: ≈2.5 µB per Ni in the ordered range (C-01), and a markedly smaller high-temperature susceptibility per Ni at x ≤ 0.18 and x ≥ 0.37 (C-02, C-03). The direction of the reduction is robust to the fit: at x = 0.46 the total χ per Ni at 300 K is about 3.6 times smaller than a 2.5 µB Curie law would give.
- The DFT results as calculated: a Ni state that varies by ≤ 10 % across ordered arrangements at x = 1/9–1/2 (D-01), with the spin shared with S ligands; the cluster moment 2.4–2.5 µB is close to the measured value when g = 2.2 is used (D-03). The arithmetic of Table 2, the Pauli estimate and the lattice parameters (to 0.5 %) was reproduced.
- Methods done well: all raw χ(T) data are shown, ZFC and FC for both orientations; the selection of the best-TN batches is disclosed; the DFT inputs are fully specified; the structural work is published alongside.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The charge-transfer mechanism rests on exclusion and on outside data, not on measurement or calculation (E-01, C-05)

The abstract attributes the moment reduction to "a disorder-enabled reduction of the charge transfer from Ni to the NbS2 layers". No quantity that measures charge transfer or band filling was determined on these crystals; DFT was done for ordered arrangements only, where the Ni state hardly changes (Table 2), and the one calculation that approaches the claim (x = 1/2, hexagonal metric, nonmagnetic state) is "not shown" (D-07). The supporting experimental link is a correlation between a smaller fitted µeff and a larger fitted χ0 (C-05). In a three-parameter fit over 200–300 K the two are anticorrelated by construction (reviewer's calculation: correlation coefficient −0.99 to −1.00), and the Curie weight is conserved in χ0 only for x ≤ 0.18 (ratio 0.6–1.2) and not for x ≥ 0.37 (ratio 2.2–3.8, using Table 1). The outside ARPES comparison (E-06, Unsupported; rated Minor after Phase 7 because the paper itself says that the composition and ordering temperature of the NiNb3S6 crystals were not reported, that the data "point in this direction" and that a direct test is needed) sets two laboratories' data on nominal Ni1/3NbS2 of unreported composition against each other; the source of one of them says of its Fe and Ni energy distribution curves that it "cannot derive any strong conclusion due to the poor quality of our data" [C-002] and the other cautions that band fillings are "notoriously hard to assess precisely" [C-004]. The authors themselves write that ARPES across the series "would allow a direct test". What stands is the narrower statement that the moment reduction accompanies Ni disorder as inferred from diffraction and is not reproduced by DFT+U for ordered arrangements at U = 7 eV. What would resolve it: ARPES, XPS or Ni L-edge XAS on x ≈ 0.10, 0.18, 0.33 and 0.46 crystals, fits with χ0 fixed at several values over several windows, and DFT+U on explicitly disordered supercells.

#### I-2: Order and concentration are not independently varied (E-08)

"Governed by the (dis)order of the Ni sublattice rather than by the Ni concentration alone" requires a variation of order at fixed concentration. Each ordered structure occurs at essentially one composition (2×2 at 0.25, √3×√3 at 0.33, stripe at 0.57), each composition is one batch, and the structure is not known for x = 0.10, 0.16 and 0.30. The only test at fixed composition is the annealing of one x = 0.37 crystal (Fig. A1), without structure or µeff after annealing. The other batches grown at x = 0.25 and 0.33 are not reported and would be a direct test. Even the stripe-ordered x = 0.57 sample gives µeff of 1.3–1.6 µB against 1.9–2.3 µB calculated for the x = 1/2 stripe arrangement (E-03). What stands is a correlation between the inferred Ni arrangement and the magnetic parameters across nine single-batch samples. What would resolve it: µeff and TN for the other batches at x = 0.25 and 0.33, and for annealed or quenched crystals at fixed x = 1/3 with XRD after treatment.

#### I-3: "Long-range" antiferromagnetic order and the range 0.25 ≤ x ≤ 0.33 are inferred from susceptibility alone (B-07, B-11)

The abstract states that long-range AFM order "appears only for 0.25 ≤ x ≤ 0.33". The evidence is χ(T) anomalies. No magnetic structure, magnetization isotherm, specific heat, µSR or neutron result is shown for these crystals. Table 1 and Fig. 3(h) show a TN anomaly of 55(3) K at x = 0.37, outside the range; the explanation, that it comes from locally ordered regions destroyed by 10 min at 200 °C (Appendix A), rests on one crystal measured by susceptibility only (B-11), with no diffraction or composition after annealing. The range itself is three samples with an unsampled gap between 0.18 and 0.25, and the x = 0.25 and 0.33 samples are best-TN selections. What stands: AFM-type anomalies for EDX compositions 0.25–0.37, with that at 0.37 lost on annealing. What would resolve it: neutron or µSR on x = 0.25, 0.30 and 0.37 (as grown and annealed), or specific heat and M(H) on the same crystals, and XRD after annealing.

#### I-4: The "short-range ordered" state is not distinguished from freezing (B-10)

For x ≥ 0.37 (and 0.30) a ZFC maximum and FC–ZFC splitting at 10–15 K, suppressed in 1 T for x = 0.46 only (Fig. B1), are assigned to short-range order of ferromagnetically correlated Ni clusters coupled antiferromagnetically. These observations are the usual signature of spin-glass freezing and of blocked clusters as well; no ac susceptibility, ageing or memory test, or probe of the correlation length is shown. What stands is a field-sensitive freezing-like anomaly in samples with x ≥ 0.30. What would resolve it: ac χ(f) and memory protocols on x = 0.46 and 0.57, and µSR or neutron diffuse scattering.

## 4. Minor and cosmetic points

- Composition (A-01, A-07, C-01, C-02): x is not defined, the meaning of "2 at%" is not stated, and the composition uncertainty is not in the µeff error bars (±0.03 in x changes µeff by −12 % to +20 % at x = 0.10, since µeff² ∝ 1/x). The companion paper's refined Ni content exceeds EDX by up to 0.045 at x = 0.18.
- Fit conditioning (C-01, C-02, C-07): three parameters over 200–300 K with |θCW| up to 400 K; the fitted θCW of −130 to −250 K at x ≤ 0.18 is poorly constrained and does not by itself show that the moments are not local. The ordered-range µeff of 2.5 µB depends on the fitted χ0 (fixed at a host-like value, ≈1.9 µB).
- Table 1 against Fig. 4(b): µeff at x = 0.37 is 1.13(5)/1.09(3) in the table and ≈1.22/1.21 in the figure (±0.03); at x = 0.46 H ∥ c, 0.59(5) against ≈0.66 (C-03). The χ0 at x = 0.46 H ∥ c, 2.46(2), has an unusually small error bar (C-04).
- Fig. 4(e) shades the AFM region to x ≈ 0.38 while the text and abstract limit it to 0.33 (B-07).
- "Exceeds the host susceptibility by more than an order of magnitude" (B-02) compares per-Ni with per-Nb values; per Nb it is a factor of 2.5–12.
- The DFT–experiment agreement for µeff (D-03) relies on two choices (the NiS6 cluster and g = 2.2 from insulating Ni2P2S6); with the Ni polarization alone the calculated moment is 17–20 % below the measured one. The ligand polarization comes from one projection scheme only (D-02).
- The χ0 estimate (D-05) agrees for H ∥ ab only and is not shown to work for the parent compound, where the same estimate is about 3×10⁻⁴ below the measured value (the estimate for the parent uses N(EF) of the x = 1/9 calculation, an assumption).
- Claim E-02 (symmetry breaking), E-04 (Kondo less likely), B-08 (weak ferromagnetic component), B-09 (moment direction), C-07 and F-06 are hedged inferences without a test.
- "Highest TN reported so far (96 K)" (F-01): the cited Ref. [34] reports 95 K for a Ni1/3NbS2 crystal and is absent from the TN comparison. "Well-ordered" (F-02) is inferred from TN, while the companion paper reports about 9 % of Ni on the vacant site at x = 1/3.
- D-06: the reproduction of the orthorhombic distortion is not quantified. D-07: "not shown".
- E-05, E-07 (citations): [67] gives a qualitative resemblance only, and [43] attributes the Ni valence to other work and a deviation of about 0.19 from 2+.
- E-06 (differing ARPES band filling as evidence for order-dependent charge transfer): two data sets on nominal Ni1/3NbS2 of unknown composition are compared; the paper states that composition and TN were not reported for [67] and that a direct test is needed. Lowered from Major to Minor in Phase 7 (see 07_verification.md); the support it gives to I-1 is weak.
- No data or code availability statement.
- Ref. [28] and [40] could not be opened in full: D-04, F-03 are Cannot Evaluate.

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

Opened in full text: [44] (companion structural paper: supports the structural assignments for six samples, and reports disorder and stacking faults even at the ordered compositions), [67] (supports a qualitative resemblance of NiNb3S6 to NbS2 at EF; no quantification; the source calls its Fe and Ni EDC data poor), [43] (the 50 meV shift is right; the valence statement is attributed to other works and the deviation is about 0.19), [34] (supports the band-shift statement; reports TN = 95 K, not in the paper's comparison; cautions that band filling is hard to assess), [59] (supports g ≈ 2.19/2.15 for Ni2+ in Ni2P2S6). Opened only at record or abstract level: [28], [40]. Record checks by DOI or arXiv identifier of 23 references found no mismatch and no notice.

## 7. Methods

The measurement and data presentation are standard and complete in the sense that raw χ(T) is shown for every sample, with both field orientations and ZFC/FC; the selection of best-TN batches is disclosed. The main gaps are the three-parameter Curie–Weiss fit over a narrow window with no sensitivity analysis or composition term in the uncertainty; EDX quantification with an undefined x and an ambiguous uncertainty; magnetic states assigned from susceptibility only; DFT done at one U, with one magnetic configuration and for ordered arrangements; and single batches per composition (Phase 5, topics 1–9).

## 8. What would settle the open questions

Smallest set resolving the headline problems (marked *):

1. * Charge transfer probe across the series: ARPES, XPS or Ni L-edge XAS (x ≈ 0.10, 0.18, 0.33, 0.46) together with the Hall coefficient and specific heat (I-1).
2. * Order varied at fixed x: TN and µeff for the unreported batches at x = 0.25 and 0.33, and for annealed or quenched x = 0.33 crystals with XRD before and after (I-1, I-2, I-3).
3. * Fit robustness: µeff, θCW and χ0 versus fit window and with χ0 fixed, with a composition term in the uncertainty (I-1, C-01–C-03).
4. Neutron or µSR on x = 0.25, 0.30, 0.37 (as grown and annealed), plus M(H) and specific heat (I-3).
5. ac susceptibility and memory protocols on x = 0.46, 0.57 (I-4).
6. DFT+U on random and clustered Ni supercells, as a function of U, with a second partitioning of the spin (I-1; D-02, E-02).
7. Powder XRD for x = 0.10, 0.16, 0.30 and diffuse scattering for x ≤ 0.18 (A-02, A-07).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-06: TN from 51 K (x = 0.25) to 96 K (x = 0.33) | established |
| B-07: long-range AFM order only for 0.25 ≤ x ≤ 0.33 | established in part |
| B-10: x ≥ 0.37, short-range ordered state below 10–15 K | established in part |
| C-01: µeff 2.2–2.6 µB in the ordered range | established |
| C-02: x ≤ 0.18, µeff ≈ 1.8 µB, no order | established |
| C-03: x ≥ 0.37, µeff 0.6–1.6 µB, χ0 largest | established |
| D-01: Ni state insensitive to x in DFT+U (ordered arrangements) | established |
| D-03: measured µeff agrees with DFT+U | established |
| E-01: reduced charge transfer through disorder | established in part |
| E-08: governed by order rather than concentration | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | EDX homogeneity within 2 at% | 1 | Partially Supported | Minor | Medium |
| A-02 | x = 0.18 Ni is randomly distributed | 2 | Partially Supported | Minor | High |
| A-03 | 2×2 at x = 0.25 and √3×√3 at x = 0.33 | 2 | Supported | none | High |
| A-04 | x = 0.37 and 0.46 dominated by disorder | 2 | Supported | none | High |
| A-05 | x = 0.57 stripe order | 2 | Supported | none | High |
| A-06 | Minority phases do not contribute to χ | 1 | Supported | none | Medium |
| A-07 | Composition and Ni order determined for 0.10 ≤ x ≤ 0.57 | 1 | Partially Supported | Minor | High |
| B-01 | Parent compound | 1 | Supported | none | High |
| B-02 | Ni adds more than an order of magnitude to the host χ | 1 | Partially Supported | Minor | High |
| B-03 | x ≤ 0.18 paramagnetic to 2 K | 1 | Supported | none | High |
| B-04 | Anomaly at TN for 0.25 ≤ x ≤ 0.33 | 1 | Supported | none | High |
| B-05 | x = 0.46 and 0.57 low-temperature anomaly | 1 | Supported | none | High |
| B-06 | TN = 51 K at x = 0.25 to 96 K at x = 0.33 | 2 | Supported | none | Medium |
| B-07 | Long-range AFM order only for 0.25 ≤ x ≤ 0.33 | 2 | Partially Supported | Major | Medium |
| B-08 | Weak ferromagnetic component | 2 | Partially Supported | Minor | Medium |
| B-09 | Moments in the ab plane in domains | 2 | Unsupported | Minor | Medium |
| B-10 | x ≥ 0.37, long-range order gives way to a short-range ordered state | 2 | Partially Supported | Major | Medium |
| B-11 | Annealing destroys locally √3×√3 regions | 2 | Unsupported | Major | Medium |
| C-01 | µeff 2.2–2.6 µB in the ordered range | 2 | Supported | none | Medium |
| C-02 | x ≤ 0.18, µeff ≈ 1.8 µB, θCW strongly negative | 2 | Supported | none | Medium |
| C-03 | x ≥ 0.37, µeff 0.6–1.6 µB and χ0 largest | 2 | Supported | none | Medium |
| C-04 | Dome-like χ0 | 1 | Supported | none | High |
| C-05 | Missing Curie weight is transferred to χ0 | 2 | Partially Supported | Major | Medium |
| C-06 | |θCW| follows TN in the ordered range | 1 | Supported | none | High |
| C-07 | Large |θCW| at x ≤ 0.18 indicates unstable local moments | 2 | Unsupported | Minor | Medium |
| D-01 | Ni state insensitive to x | 2 | Supported | none | Medium |
| D-02 | Spin delocalized over the NiS6 cluster | 2 | Partially Supported | Minor | Medium |
| D-03 | Measured µeff agrees with DFT+U | 2 | Supported | none | Medium |
| D-04 | Delocalization explains the neutron moment of 1.05 µB in Ni1/3NbS2 | 2 | Cannot Evaluate | Minor | Low |
| D-05 | χ0 is consistent with the calculated electronic structure | 2 | Partially Supported | Minor | Medium |
| D-06 | Lattice parameters and orthorhombic distortion | 1 | Partially Supported | Minor | High |
| D-07 | x = 1/2, a nonmagnetic state close in energy | 2 | Unsupported | Minor | High |
| E-01 | Reduced charge transfer from Ni to NbS2 | 3 | Partially Supported | Major | Medium |
| E-02 | Disorder breaks the threefold symmetry and moves egσ toward EF | 2 | Unsupported | Minor | High |
| E-03 | The moment partially recovers at x = 0.57 | 2 | Supported | none | Medium |
| E-04 | Kondo screening is less likely | 2 | Unsupported | Minor | Medium |
| E-05 | ARPES of NiNb3S6 shows a hole pocket nearly as large as in 2H-NbS2 | 2 | Partially Supported | Minor | Medium |
| E-06 | Differing band filling between Ni1/3NbS2 crystals is explained by order-dependent charge transfer | 2 | Unsupported | Minor | Medium |
| E-07 | Ni0.19NbSe2: VHS shift of 50 meV and Ni valence between 1+ and 2+ | 2 | Partially Supported | Minor | High |
| E-08 | Magnetism is governed by order rather than by concentration | 3 | Partially Supported | Major | Medium |
| F-01 | The highest TN reported so far | 1 | Partially Supported | Minor | High |
| F-02 | High TN indicates a well-ordered Ni sublattice | 2 | Partially Supported | Minor | Medium |
| F-03 | Moment reduction in FexNbS2 at low x | 1 | Cannot Evaluate | Minor | Low |
| F-04 | Order of the intercalant "rarely addressed" | 1 | Partially Supported | Minor | Low |
| F-05 | The combination of composition and order on measured crystals | 2 | Partially Supported | Minor | High |
| F-06 | Order is as important as amount for thin films | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | N. S. Dhami et al., Ni ordering in the van der Waals gap of Ni-intercalated 2H-NbS2, arXiv:2611.05699 (2026) | full text | confirmed |
| C-002 | H. Tanaka et al., Large anomalous Hall effect induced by weak ferromagnetism in the noncentrosymmetric antiferromagnet CoNb3S6, Phys. Rev. B 105, L121102 (2022) | full text | confirmed |
| C-003 | A. S. Wadge et al., Magnetic frustration enforced electronic reconstruction in Ni-intercalated NbSe2, Phys. Rev. B 112, 235129 (2025) | full text | confirmed |
| C-004 | Y. Utsumi Boucher et al., Intercalation-induced states at the Fermi level ... in Ni1/3NbS2, Phys. Rev. B 109, 085135 (2024) | full text | confirmed |
| C-005 | K. Mehlawat et al., Low-energy excitations and magnetic anisotropy of the layered van der Waals antiferromagnet Ni2P2S6, Phys. Rev. B 105, 214427 (2022) | full text | confirmed |
| C-006 | M. Mugiraneza and A. M. Hallas, Tutorial: a beginner's guide to interpreting magnetic susceptibility data with the Curie-Weiss law, Commun. Phys. 5, 95 (2022) | full text | confirmed |
| C-007 | D. E. Newbury and N. W. M. Ritchie, Is scanning electron microscopy/energy dispersive X-ray spectrometry (SEM/EDS) quantitative?, Scanning 35, 141 (2013) | abstract | corrected |
| C-008 | Y. An et al., Bulk properties of the chiral metallic triangular antiferromagnets Ni1/3NbS2 and Ni1/3TaS2, Phys. Rev. B 108, 054418 (2023) | metadata | unverified |
| C-009 | S. Hu et al., Tunable magnetic states and spin dynamics in van der Waals crystal FexNbS2, New J. Phys. 27, 063501 (2025) | abstract | unverified |
| C-010 | X. Xu et al., Stoichiometry-controlled structural order and tunable antiferromagnetism in FexNbSe2, Phys. Rev. B 113, 134420 (2026) | metadata | unverified |
| C-011 | M. E. Fisher, Relation between the specific heat and susceptibility of an antiferromagnet, Philos. Mag. 7, 1731 (1962) | metadata | unverified |
| C-012 | J. A. Mydosh, Spin glasses: redux, Rep. Prog. Phys. 78, 052501 (2015) | abstract | unverified |
| C-013 | G. A. Bain and J. F. Berry, Diamagnetic corrections and Pascal's constants, J. Chem. Educ. 85, 532 (2008) | metadata | unverified |
| C-014 | M. Cococcioni and S. de Gironcoli, Linear response approach to the calculation of the effective interaction parameters in the LDA+U method, Phys. Rev. B 71, 035105 (2005) | metadata | unverified |
| C-015 | I. Timrov, N. Marzari and M. Cococcioni, Hubbard parameters from density-functional perturbation theory, Phys. Rev. B 98, 085127 (2018) | metadata | unverified |
| C-016 | S. S. P. Parkin and R. H. Friend, 3d transition-metal intercalates of the niobium and tantalum dichalcogenides. I. Magnetic properties, Philos. Mag. B 41, 65 (1980) (paper's Ref. [20]) | metadata | unverified |
| C-017 | N. Ramakrishna et al., Intercalation induced structural transition and magnetic properties in NixNbS2, Chem. Asian J. 20, e00796 (2025) (paper's Ref. [42]) | metadata | unverified |
| C-018 | J. Hubbard and W. Marshall, Covalency effects in neutron diffraction from ferromagnetic and antiferromagnetic salts, Proc. Phys. Soc. 86, 561 (1965) (paper's Ref. [60]) | metadata | unverified |
| C-019 | H. Nobukane et al., Coexistence of the Kondo effect and spin glass physics in Fe-doped NbS2, J. Phys.: Condens. Matter 32, 165803 (2020) (paper's Ref. [64]) | metadata | unverified |

## Appendix C: Limits of this review

- The full text of Ref. [28] (An et al.) and of Ref. [40] could not be opened: the TN of 84 K, the neutron moment of 1.05 µB and the Fe moments quoted by the paper are unchecked (D-04, F-03 Cannot Evaluate; part of F-01).
- Ref. [42] (polycrystalline NixNbS2) and the remaining literature references were checked at record level only.
- The benchmarks of the checklist other than C-006 and C-007 (Fisher, Mydosh (abstract only), Bain and Berry, Cococcioni and de Gironcoli) were not opened in full; statements about standard practice that lean on them are marked unverified judgement.
- No raw data or code were available; µeff, θCW and χ0 are taken from Table 1 and Fig. 4. The reviewer's calculations (noise test of the fit, Curie-weight comparison) are generated under stated assumptions and are not the paper's data.
- Values read from plots (about ±0.03 µB for Fig. 4(b); about ±0.2×10⁻³ for Fig. A1) carry the stated reading uncertainty.
- The companion paper [44] was read in its v2 (16 Nov 2026); the paper under review cites it without a version.
- No supplementary material exists for the paper; the main text refers to none.
