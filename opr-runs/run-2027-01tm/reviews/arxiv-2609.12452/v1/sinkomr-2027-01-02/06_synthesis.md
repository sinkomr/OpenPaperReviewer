# Review of "Enhanced anomalous Nernst effect in Pr-doped kagome and honeycomb magnet LaCo5"

| | |
|---|---|
| Paper | arXiv:2609.12452v1 |
| Notices on the paper | none found (arXiv abstract page) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports La1−xPrxCo5 crystals and their anomalous Hall and Nernst effects. The transport data are internally consistent and show a 300 K anomalous Nernst thermopower of 6.5 µV/K in the crystal labelled x = 0.45, above the 4.6 µV/K quoted for LaCo5. The other two doped crystals (4.3 and 4.1 µV/K) are below that value, so "Pr doping enhances the effect" holds for one composition only. The attribution to a Fermi-level shift and Berry-curvature redistribution has no measurement or calculation behind it, which is the most serious problem. The composition labels are not tied to a reported composition measurement.

**In plain language.** The material turns a heat flow into a sideways voltage. One of the three new samples does this better than the undoped material; the other two do slightly worse. The paper does not show why. How much praseodymium each sample really contains is not documented.

## 2. What the paper establishes

- Pr-containing crystals with the LaCo5-type structure that are metallic and ferromagnetic to 300 K (A-02, A-03, A-04, A-06, B-03, B-05, F-01).
- Anomalous Hall data and conductivities whose text values match the figures and recompute from ρyx and ρxx (C-02, C-03).
- A 300 K anomalous Nernst thermopower of 6.5 µV/K for the x = 0.45 crystal (D-02), about 40 % above the LaCo5 value as quoted from an earlier study that this review could not open (D-03).
- Rising thermopower with temperature up to 300 K (D-04), and a Nernst conductivity that agrees with the measured Seebeck, Nernst and resistivity data at 300 K (E-01). The α(T) curves bend below the fitted lines above 160 K (E-05).
- The Nernst and Hall loops were taken at both field polarities and saturate clearly.

## 3. Main problems

### 3.1 Critical

#### I-1: The stated cause of the enhancement is not shown (E-06, C-05, E-04, E-03)

The abstract attributes the enhancement "predominantly" to a Pr-induced Fermi-level modification redistributing Berry curvature (E-06). Nothing measures or calculates either for a doped composition. La and Pr are usually both trivalent, so a simple change of electron count is not expected, and Table I shows a change of c/a without volume compression. The supporting steps also fail:

- The variation of the anomalous Hall conductivity is assigned to the Fermi energy (C-05), but between 10 and 300 K it falls by factors of 5.8, 3.7 and 2.6 for x = 0.09, 0.21, 0.45, roughly as σxx to the power 2.2-2.5. An intrinsic contribution is roughly independent of σxx in good metals (Nagaosa et al., Rev. Mod. Phys. 82, 1539; read as preprint). These crystals (σxx = 1.0-2.4×10⁴ Ω⁻¹cm⁻¹) lie at the lower edge of that range, near the approximate bad-metal boundary, and temperature-driven scattering is not settled there, so this does not prove an extrinsic origin. But the change is steeper than the bad-metal power (1.6-1.8), and larger than the spread between compositions at one temperature (1.7 at 10 K, 1.3 at 300 K); a doping-induced Fermi shift is not isolated.
- The Nernst conductivity is said to follow the Mott relation (E-03). The relation as printed gives α → 0 as T → 0, but the fitted lines in Fig. 4(g-i) extrapolate to about 2.25, 1.8 and 2.95 A m⁻¹K⁻¹. For x = 0.45, α/T is 0.090 at 40 K and 0.034 at 160 K.
- Linearity is then read as proof of an intrinsic origin (E-04). The Mott relation normally holds for scattering-induced transport, and Pu et al. (PRL 101, 117208; read as preprint) showed it holds with an intrinsic anomalous Hall effect too, so it would not select a mechanism even if obeyed.

The authors could reply that the conclusion says "suggested to stem" and that α could turn to zero below 40 K. The abstract states the attribution without that hedge, and no data below 40 K are shown. A temperature-dependent ∂σ/∂E would also allow an offset over 40-160 K, but then the relation does not predict a straight line, and the paper does not examine it. Resolution: calculations for the measured compositions, α below 40 K, and a scaling analysis of ρyx against ρxx.

### 3.2 Major

#### I-2: Only one of three doped crystals is enhanced, and the design-strategy claim rests on it (D-01, F-09)

At 300 K the values are 4.3, 4.1 and 6.5 µV/K against 4.6 for LaCo5 (Fig. 4, Fig. 5; the 4.6 is the paper's quotation of an earlier study not opened here). The statement that "the doped systems exhibit significant enhancements" holds only for x = 0.45. One composition, one crystal shown, no figure of merit and an unshown mechanism do not yet make a design strategy (F-09). Resolution: restate for x = 0.45 and replicate a composition series.

#### I-3: Composition labels are not documented (A-01)

The nominal melt ratios give Pr/(La+Pr) = 0.038, 0.095 and 0.208; the crystals are labelled 0.09, 0.21 and 0.45. Flux-grown crystals can differ from the melt, so the labels may well be measured values, but no measurement or method is reported. Resolution: EPMA or ICP results with uncertainties.

#### I-4: "Negligible changes" in magnetic properties is not demonstrated (B-01)

Only easy-axis data of the doped crystals are shown; there is no LaCo5 curve, hard-axis loop, anisotropy field or Curie temperature. At 300 K the moments differ by about 9 % among the doped crystals. Resolution: same measurements on LaCo5 and along both axes.

## 4. Minor and cosmetic points

- Chemical pressure: Table I gives no volume reduction (A-05).
- LaCo5 saturation and Hall values used for comparison are not shown (B-04, C-04, Cannot Evaluate).
- "Weak" soft ferromagnetism contradicts moments of 7-8 µB/f.u.; ref. [28] concerns a superconductor-ferromagnet hybrid by its title, text not read (B-06). "Giant" AHE has no criterion (C-01). Co-sublattice dominance is not tested (B-02).
- Fits: x = 0.09 points at 120 and 160 K lie off the line by more than their bars (E-02). At 160 K, x = 0.09, the Fig. 4(a) inset (plotted at 150 K) differs from its loop, and 4(g) from the 4(d) loop; a 250 K point is plotted at 260 K in 4(g) (E-01).
- The initial dip of SAyx with x is within likely uncertainty (D-05); its Weyl-node explanation is untested (D-06); ref. [31] and ref. [26] were not accessible (D-07, D-08).
- Mn3Sn peaks near 200 K, not 160 K (F-04; Fig. 5 says 200 K). The Co3Sn2S2 300 K value was not found in the preprint of [9] (F-03). The 400-600 K outlook is an extrapolation (F-08).
- "x = 0.29" should read 0.21; "both compositions" refers to three; "anomalus" in the conclusion.
- Reference list: [1] (found record is on chiral interconnects) is cited for thermoelectric applications; [24] repeats [21], [25] repeats [20]; [32] is not cited; [22] is dated 2019 but the record found is 2023; [37] is dated 2020, record 2022; [35] first author appears as Feng, cited as Fan.
- No uncertainties in Table I; origin of error bars, sample dimensions and crystal count not given; data on request only.

## 6. References

Support their use: [18], [19], [23] (preprints), [36] (abstract). In part: [9]. Disagrees on the temperature: [10]. [30] does not make linear α(T) a signature of the intrinsic mechanism. Not accessible: [26], [28], [31]. [27] abstract does not state the 840 K Curie temperature. [14] and [2] carry corrections.

## 7. Methods

Hall-to-conductivity conversion is adequate and recomputes. Field-antisymmetrized loops saturate well. Gaps: measured composition, sample geometry and error budget, replicate crystals, a parent control in the same set-up, and a mechanism analysis consistent with α ∝ T.

## 8. What would settle the open questions

Smallest set for I-1: (1) DFT for the measured x≈0.45 composition predicting σxy and αxy; (2) α below 40 K and a ρyx-ρxx scaling analysis. Then: (3) EPMA/ICP compositions; (4) replicate crystals including LaCo5 with stated geometry factors; (5) hard-axis magnetization and TC; (6) measurements above 300 K.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: crystals with x = 0.09, 0.21, 0.45 | established in part |
| B-01: negligible change of magnetic properties | established in part |
| D-01: doped systems show enhanced ANE | established in part |
| D-02: 6.5 µV/K at 300 K | established |
| D-03: about 40 % above LaCo5 | established against the quoted LaCo5 value, which was not verified |
| E-06: caused by Fermi-level shift and Berry curvature | not established |
| F-09: practical design strategy | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystals of the stated compositions | 1 | Partially Supported | Major | Medium |
| A-02 | Chemical homogeneity | 1 | Supported | none | Medium |
| A-03 | Phase purity | 1 | Supported | none | Medium |
| A-04 | Lattice trend | 1 | Supported | none | Medium |
| A-05 | Chemical pressure | 1 | Partially Supported | Minor | Medium |
| A-06 | Metallic resistivity | 1 | Supported | none | High |
| B-01 | Negligible magnetic change | 2 | Partially Supported | Major | Medium |
| B-02 | Co sublattices | 1 | Partially Supported | Minor | Medium |
| B-03 | Ferromagnetic to 300 K | 1 | Supported | none | High |
| B-04 | Agreement with LaCo5 saturation | 1 | Cannot Evaluate | Minor | Medium |
| B-05 | Order above room temperature | 1 | Supported | none | High |
| B-06 | Weak soft ferromagnetism | 1 | Unsupported | Minor | Medium |
| C-01 | Giant AHE | 1 | Partially Supported | Minor | Medium |
| C-02 | Anomalous Hall resistivities | 1 | Supported | none | High |
| C-03 | Room-temperature AHC | 1 | Supported | none | High |
| C-04 | Threefold AHC enhancement | 2 | Cannot Evaluate | Minor | Medium |
| C-05 | AHC and Fermi level | 2 | Unsupported | Major | Medium |
| D-01 | Doped systems enhanced | 2 | Partially Supported | Major | Medium |
| D-02 | 6.5 µV/K | 2 | Supported | none | Medium |
| D-03 | 40 % above parent | 2 | Supported | none | Medium |
| D-04 | Temperature dependence | 1 | Supported | none | High |
| D-05 | Non-monotonic with x | 1 | Partially Supported | Minor | Medium |
| D-06 | Weyl-node origin of the trend | 2 | Unsupported | Minor | Medium |
| D-07 | Common in doped topological magnets | 1 | Cannot Evaluate | Minor | Low |
| D-08 | Prior LaCo5 result | 2 | Cannot Evaluate | Minor | Low |
| E-01 | α extraction | 1 | Supported | none | High |
| E-02 | Linear α(T) below 160 K | 1 | Partially Supported | Minor | Medium |
| E-03 | Mott relation followed | 2 | Contradicted | Major | High |
| E-04 | Intrinsic mechanism | 2 | Unsupported | Major | High |
| E-05 | Deviation above 160 K | 1 | Supported | none | High |
| E-06 | Mechanism of the enhancement | 2 | Unsupported | Critical | Medium |
| F-01 | Ferromagnetism preserved | 1 | Supported | none | High |
| F-02 | Above kagome benchmarks | 2 | Supported | none | Medium |
| F-03 | Co3Sn2S2 values | 1 | Partially Supported | Minor | Medium |
| F-04 | Mn3Sn values | 1 | Contradicted | Minor | High |
| F-05 | Co2MnGa value | 1 | Supported | none | High |
| F-06 | SmCo5 value | 1 | Supported | none | High |
| F-07 | TbMn6Sn6 values | 1 | Supported | none | Medium |
| F-08 | Higher temperatures | 2 | Unsupported | Minor | Medium |
| F-09 | Practical doping strategy | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. Xu et al., Anomalous Nernst effect in honeycomb and kagome magnet LaCo5 at room temperature, Mater. Today Phys. 38, 101269 (2023) (doi:10.1016/j.mtphys.2023.101269) | metadata | unverified |
| C-002 | Y. Pu, D. Chiba, F. Matsukura, H. Ohno, J. Shi, Mott Relation for Anomalous Hall and Nernst Effects in Ga1-xMnxAs Ferromagnetic Semiconductors, Phys. Rev. Lett. 101, 117208 (2008) (arXiv:0807.4942) | full_text | confirmed |
| C-003 | N. Nagaosa, J. Sinova, S. Onoda, A. H. MacDonald, N. P. Ong, Anomalous Hall effect, Rev. Mod. Phys. 82, 1539 (2010) (doi:10.1103/RevModPhys.82.1539) | full_text | confirmed |
| C-004 | S. N. Guin et al., Zero-Field Nernst Effect in a Ferromagnetic Kagome-Lattice Weyl-Semimetal Co3Sn2S2, Adv. Mater. 31, 1806622 (2019) (doi:10.1002/adma.201806622) | full_text | confirmed |
| C-005 | M. Ikhlas et al., Large anomalous Nernst effect at room temperature in a chiral antiferromagnet, Nat. Phys. 13, 1085 (2017) (doi:10.1038/nphys4181) | full_text | confirmed |
| C-006 | L. Xu et al., Anomalous transverse response of Co2MnGa and universality of the room-temperature alpha/sigma ratio across topological magnets, Phys. Rev. B 101, 180404 (2020) (doi:10.1103/PhysRevB.101.180404) | full_text | confirmed |
| C-007 | A. Miura et al., Observation of anomalous Ettingshausen effect and large transverse thermoelectric conductivity in permanent magnets, Appl. Phys. Lett. 115, 222403 (2019) (doi:10.1063/1.5131001) | full_text | confirmed |
| C-008 | X. Xu et al., Topological charge-entropy scaling in kagome Chern magnet TbMn6Sn6, Nat. Commun. 13, 1197 (2022) (doi:10.1038/s41467-022-28796-6) | full_text | confirmed |
| C-009 | W. A. J. J. Velge, K. H. J. Buschow, Magnetic and Crystallographic Properties of Some Rare Earth Cobalt Compounds with CaZn5 Structure, J. Appl. Phys. 39, 1717 (1968) (doi:10.1063/1.1656420) | abstract | unverified |
| C-010 | Z. Yang et al., Domain-wall superconductivity in superconductor-ferromagnet hybrids, Nat. Mater. 3, 793 (2004) (doi:10.1038/nmat1222) | metadata | unverified |
| C-011 | S. Noguchi et al., Bipolarity of large anomalous Nernst effect in Weyl magnet-based alloy films, Nat. Phys. 20, 254 (2024) (doi:10.1038/s41567-023-02293-z) | metadata | unverified |
| C-012 | Y. Li et al., Enhanced Anomalous Nernst Effect by Tuning the Chemical Potential in the Topological Kagome Ferromagnet Fe3Sn2, Phys. Rev. Applied 19, 014026 (2023) (doi:10.1103/PhysRevApplied.19.014026) | abstract | confirmed |
| C-013 | Y. Sakuraba, K. Hyodo, A. Sakuma, S. Mitani, Giant anomalous Nernst effect in the Co2MnAl1-xSix Heusler alloy induced by Fermi level tuning and atomic ordering, Phys. Rev. B 101, 134407 (2020) (doi:10.1103/PhysRevB.101.134407) | full_text | confirmed |
| C-014 | Y. Pan et al., Giant anomalous Nernst signal in the antiferromagnet YbMnBi2, Nat. Mater. 21, 203 (2022) (doi:10.1038/s41563-021-01149-2) | full_text | confirmed |
| C-015 | X. Zhang, S.-C. Zhang, Chiral interconnects based on topological insulators, Proc. SPIE 8373, 837309 (2012) (doi:10.1117/12.920325) | metadata | unverified |
| C-016 | D. Xiao, Y. Yao, Z. Fang, Q. Niu, Berry-Phase Effect in Anomalous Thermoelectric Transport, Phys. Rev. Lett. 97, 026603 (2006) (doi:10.1103/PhysRevLett.97.026603) | metadata | unverified |
| C-017 | W. Zhou et al., Seebeck-driven transverse thermoelectric generation in magnetic hybrid bulk materials, Appl. Phys. Lett. 122, 062402 (2023) (doi:10.1063/5.0126870) | metadata | unverified |
| C-018 | Feng et al., Giant and Robust Anomalous Nernst Effect in a Polycrystalline Topological Ferromagnet at Room Temperature, Adv. Funct. Mater. 32, 2206519 (2022) (doi:10.1002/adfm.202206519) | metadata | unverified |
| C-019 | A. Sakai et al., Iron-based binary ferromagnets for transverse thermoelectric conversion, Nature 581, 53 (2020) (doi:10.1038/s41586-020-2230-z) | metadata | unverified |
| C-020 | K. Biswas et al., High-performance bulk thermoelectrics with all-scale hierarchical architectures, Nature 489, 414 (2012) (doi:10.1038/nature11439) | metadata | unverified |

## Appendix C: Limits of this review

Not read: [26] (publisher refused; no open copy found), [28] and [31] (repository hosts blocked). The 4.6 µV/K parent value therefore rests on the paper's own quotation. Preprints stand in for published versions of [9], [10], [18], [19], [23], [30], [37], [38] and Pu et al. Lattice-constant or moment data for PrCo5 were not opened, so no Vegard-law test of x was made. Values read from plots carry the stated reading uncertainties. No raw data were available. Reference-list remarks on [1], [2], [14], [22] and [35] rest on bibliographic records only.
