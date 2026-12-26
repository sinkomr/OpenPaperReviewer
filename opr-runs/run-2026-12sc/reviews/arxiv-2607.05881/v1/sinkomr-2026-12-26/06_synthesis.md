# Review of "Chiral-Structured Superconductors TrX4 (Tr = Rh, Ir; X = Ge, Si): A Platform for Mixed-Parity Pairing and Topological States"

| | |
|---|---|
| Paper | arXiv:2607.05881, v1 |
| Notices on the paper | none found (arXiv abstract page) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports superconductivity in RhGe4 and IrGe4 crystals and in polycrystalline IrSi4, assigns all three the chiral space group P3121, and argues that the stronger spin–orbit coupling of Ir produces mixed singlet–triplet pairing. The transition temperatures and bulk superconductivity are well supported. The pairing conclusion is not: the two probes give opposite s:p weights for IrGe4 (84:16 from heat capacity, 29:71 from penetration depth), and two s-wave gaps fit nearly as well as s+p. Handedness is measured only for examined RhGe4 and IrGe4 pieces, not for IrSi4, and bulk superconductivity of RhGe4 and IrGe4 in this structure had been reported before.

**In plain language.** The three materials do superconduct, at the stated temperatures. Whether the superconducting electron pairs are of an unusual, mixed kind is not shown by these data. The "left or right handed" crystal structure was checked directly for two of the three materials, and only for the pieces looked at. Two of the three superconductors were already known.

## 2. What the paper establishes

- Tc of about 2.6, 1.1 and 2.5 K, consistent across resistivity, magnetization and (for the germanides) penetration depth (A-01).
- Bulk superconductivity in all three from specific-heat jumps near the weak-coupling value (B-01), type-II behaviour (B-03), and Hc2 extrapolations for RhGe4 and IrSi4 stated as model values (B-04). The IrSi3 impurity does not explain the IrSi4 transition (A-06).
- Weak-to-moderate coupling (B-08) and plausible λ(0) estimates (B-09).
- A nodeless gap in RhGe4, well described by s-wave fits (C-02, C-04).
- The penetration-depth data, reaching 0.055 K with two specimens agreeing where their ranges overlap, show that IrGe4 is not described by one isotropic gap. This is a sound measurement; the interpretation is what goes further.
- Screw-protected and Kramers-type crossings in an IrSi4 calculation (D-02), and the RhGe4 shortest Ge–Ge distance (A-05).

## 3. Main problems

### 3.1 Critical

#### I-1: The mixed-parity conclusion is not established (C-05, C-06)

The abstract and conclusions say stronger spin–orbit coupling leads to mixed parity pairing and that IrGe4 shows "clear evidence" of s+p. In heat capacity, IrGe4 s+p (adj. R² 0.9995) and s+s (0.9994) are indistinguishable; in superfluid density, 0.9997 and 0.9994 (Tables S5, S6). The inset of Fig. 5d does show s+p following the data better than the two-gap s fit near 0.15–0.35 K, by about 0.01 in ρs; this disfavours that fit but does not determine parity or exclude an anisotropic s-wave gap. The p weight in heat capacity is 11.3 % for RhGe4 and 15.7 % for IrGe4, so the claimed enhancement is 4 points with no uncertainties; in superfluid density it is 0 and 71 %. Both probes do put it higher in IrGe4, but the RhGe4 heat-capacity s+p fit is worse than a single s gap. A two-component weight is also not a triplet fraction, and two compounds that differ in several ways cannot isolate spin–orbit coupling. What the data support is that IrGe4 departs from a single isotropic gap. A spin-sensitive probe (Knight shift, μSR) or a Rh1−xIrx series would settle it. The paper itself notes on p. 16 that more sensitive probes would be more definitive; the conclusions do not carry that caveat.

### 3.2 Major

#### I-2: The gap-model fits do not select the models they are used for (C-01, C-03, C-08)

Models are ranked on differences of 0.0001–0.0006 in adj. R² with no parameter errors. The "slight discrepancies" between probes are a reversal of the majority component. The spin-split fit uses |g| = sin θ, which for point group D3 requires αzz = 0 [C-007]; with its ν = 0.158 the second band has line nodes (the SI calls the model qualitative; the main text does not). A joint fit of both data sets with errors and a symmetry-allowed g-vector would show what is constrained.

#### I-3: Handedness is not established for all three compounds (A-03, A-10; A-08 minor)

STEM is shown for RhGe4 and IrGe4 only. IrSi4 is polycrystalline with powder XRD, which cannot separate P3121 from P3221, as the paper itself argues. For the germanides the result applies to the pieces examined: earlier crystals of this family were P3121 from one ingot and P3221 from another [C-001]. No rejected P3221 simulation and no grain count are given. STEM or resonant diffraction on several grains of each batch would settle it.

#### I-4: The stated limit of diffraction, and so the indispensability of STEM, is wrong for single crystals (A-07, A-11, D-06)

Page 10 says conventional single-crystal and powder XRD alone cannot unambiguously assign the hand of these "nanocrystals" because the two space groups share Wyckoff positions. Resonant scattering lets single-crystal XRD determine absolute structure [C-005], and the paper's own Tables S1 and S2 report Flack parameters of 0.044(16) and 0.06(5). The statement is right for powder data. STEM remains a useful local check [C-004].

#### I-5: Two of the three superconductors were already reported (D-05)

Nakamura et al. (2023), which the paper cites in the text for crystal growth and de Haas–van Alphen results (and in Table S7 for the two germanides), confirmed bulk superconductivity in IrGe4 and RhGe4 from specific heat [C-001]. The Abstract and Introduction do not say so. New here, as far as the paper shows, is IrSi4, plus more detailed characterization of the germanides.

#### I-6: The Weyl-point statement is broader than the calculation shown (D-03)

Only IrSi4 is shown. Its marked points are at about 0.12, 0.46 and 0.58 eV above EF (Fig. 6b), and an unmarked Kramers degeneracy at A lies essentially at EF, so the statement is reasonable for IrSi4 with SOC. For RhGe4 and IrGe4 it rests on band structures that are not shown, and no calculation without spin–orbit coupling shows what SOC changes.

## 4. Minor and cosmetic points

- EDX in Fig. S1 gives Ge/Rh = 3.28 and Ge/Ir = 4.99, not 4 (A-02).
- The Table I IrGe4 Ge(3) coordinates imply an Ir–Ge distance of 1.49 Å and Ge–Ge of 2.05 Å (A-04). Ge1/Ge2 labels differ between Table I and Table S4.
- Table I IrSi4 coordinates give a shortest Si–Si distance of 2.56 Å, not 2.43 Å (A-12).
- Fig. 3b plots 4πχ of −1.4 to −1.7; the "~90 %" corrected value is not shown (B-02).
- γ and β differ between p. 14 and the Table S5 footnotes (B-07).
- Table S6 lists the larger IrGe4 s+s gap as 0.175 meV (1.85 kBTc) against 2.85 kBTc in the SI text; recomputation shows only the text value can give the reported fit, so the table entry should be about 0.27 meV (C-07).
- STEM fixes the hand of the RhGe4 pieces examined, in agreement with the Flack value; state how many and show the rejected P3221 model (A-08).
- The suggestion of topological surface superconductivity is not tested (B-06): the IrGe4 resistive transition survives to about 1600 Oe at 0.4 K against about 150 Oe or less from heat capacity and magnetization. The text says the data exclude surface mechanisms but shows no analysis; filaments, twin boundaries or a second phase are not tested, and the cited AuBe study names surface and boundary origins [C-008]. The IrGe4 normal-state resistivity is about 2 µΩ cm in Fig. 3a and 12 µΩ cm in Fig. S4b, so the specimen should be identified. The sentence is hedged and is not in the Abstract or Conclusions.
- The IrGe4 Hc2 data rise linearly; "divergence" is too strong, and the cited NbGe2 and PdTe2 features are surface fields (B-05).
- STEM of IrGe4 is the minimum two-image set (A-09).
- Only the IrSi4 band structure is shown (D-01); the "observation of strong resistivity anisotropy" appears nowhere (D-04).
- The arXiv listing abstract gives 1.6 K for RhGe4; the PDF gives 2.6 K.
- The ρs formula is printed without its square; ref. 34 is cited where ref. 36 is probably meant; the listing says 5 main figures and there are 6; the SI link reads "DOI"; "RESULTS AND DISSCUSSION".

## 6. References

Nakamura 2023 (abstract) supports what it is cited for but also contains the prior superconductivity and two-handedness results. Dong & Ma supports the STEM method. Pyon supports the absence of superconductivity in IrSi3 down to 2 K, not 1.8 K. Hayashi supplies a model with a tetragonal g-vector. Smidman gives a D3 g-vector with two independent terms. Lv, Leng and Rebar, cited around the Hc2 feature, attribute similar features to surface or boundary superconductivity. Skaggs et al., listed but never cited, predicted a Weyl point in IrGe4. LaRhSi3 (ref. 43) was not read.

## 7. Methods

Heat capacity and low-temperature TDO are good measurements and carry the sound conclusions. Single-crystal refinements and STEM support the structure of the germanide crystals. Gaps: no uncertainties on fitted gap parameters, uncorrected shielding fractions, unstated specimen and geometry details, errors in the structural tables, DFT without a no-SOC comparison, and no data or code deposit.

## 8. What would settle the open questions

1. A spin-sensitive measurement through Tc on RhGe4 and IrGe4, or a Rh1−xIrx series (I-1). Smallest set for the Critical issue, together with item 2.
2. A joint heat-capacity and superfluid-density fit with uncertainties and a D3-allowed g-vector (I-1, I-2).
3. STEM or resonant diffraction on IrSi4 and on several germanide grains (I-3).
4. Angle, current and surface-treatment dependence of the IrGe4 resistive transition on a named specimen (B-06).
5. Bands with and without SOC, with node energies and charges (I-6).
6. Corrected CIFs, EDX/WDS and demagnetization-corrected susceptibility.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: three superconductors with Tc 2.6, 1.1, 2.5 K | established |
| A-10: chiral structure P3121 directly confirmed | established in part |
| A-11: STEM overcomes diffraction ambiguity | established in part |
| B-01: bulk superconductivity | established |
| B-03: type-II | established |
| C-05: SOC enhances the triplet component | not established |
| C-06: clear evidence of s+p in IrGe4 | not established |
| D-03: Weyl points near EF, robust against SOC | established in part |
| D-05: expands the chiral superconductor family | established in part |
| D-06: STEM indispensable | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Three superconductors and their Tc | 2 | Supported | none | High |
| A-02 | EDX stoichiometry | 1 | Contradicted | Minor | High |
| A-03 | All three in P3121 | 2 | Partially Supported | Major | High |
| A-04 | Table I coordinates | 1 | Contradicted | Minor | High |
| A-05 | Shortest Ge–Ge contact | 1 | Supported | none | High |
| A-06 | IrSi3 impurity | 1 | Supported | none | High |
| A-07 | Diffraction said unable to assign handedness | 2 | Contradicted | Major | High |
| A-08 | STEM assigns RhGe4 | 2 | Partially Supported | Minor | Medium |
| A-09 | STEM of IrGe4 | 2 | Partially Supported | Minor | Medium |
| A-10 | Direct confirmation of chirality | 2 | Partially Supported | Major | High |
| A-11 | STEM overcomes diffraction ambiguity | 2 | Partially Supported | Major | High |
| A-12 | Shortest Si–Si contact | 1 | Contradicted | Minor | Medium |
| B-01 | Bulk superconductivity | 2 | Supported | none | High |
| B-02 | Shielding fraction | 1 | Unsupported | Minor | High |
| B-03 | Type-II | 1 | Supported | none | Medium |
| B-04 | Hc2(0) of RhGe4 and IrSi4 | 1 | Supported | none | High |
| B-05 | IrGe4 low-temperature Hc2 | 2 | Partially Supported | Minor | High |
| B-06 | Topological surface superconductivity | 3 | Unsupported | Minor | High |
| B-07 | Specific-heat fit values | 1 | Partially Supported | Minor | High |
| B-08 | Coupling strength | 1 | Supported | none | High |
| B-09 | λ(0) estimates | 1 | Supported | none | Medium |
| C-01 | Gap models from specific heat | 3 | Unsupported | Major | High |
| C-02 | RhGe4 nodeless | 2 | Supported | none | Medium |
| C-03 | Spin-split two-band fit | 3 | Unsupported | Major | High |
| C-04 | RhGe4 described by a singlet state | 2 | Supported | none | Medium |
| C-05 | SOC raises the triplet part | 3 | Unsupported | Critical | High |
| C-06 | Clear evidence of s+p in IrGe4 | 3 | Unsupported | Critical | High |
| C-07 | Two-gap values in the SI | 1 | Supported | none | Medium |
| C-08 | Slight discrepancies between probes | 2 | Contradicted | Major | High |
| D-01 | Similar band structures | 1 | Unsupported | Minor | High |
| D-02 | Weyl points in IrSi4 | 1 | Supported | none | Medium |
| D-03 | Weyl points near EF, robust against SOC | 2 | Partially Supported | Major | Medium |
| D-04 | Resistivity anisotropy | 1 | Unsupported | Minor | High |
| D-05 | Family expanded | 2 | Partially Supported | Major | Medium |
| D-06 | STEM indispensable | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | N. Nakamura et al., Fermi Surface and Superconducting Properties of α-IrSn4, α-RhSn4, IrGe4, and RhGe4 with Trigonal Chiral Structure, J. Phys. Soc. Jpn. 92, 034701 (2023) | abstract | confirmed |
| C-002 | C. M. Skaggs et al., IrGe4: A Predicted Weyl-Metal with a Chiral Crystal Structure, Inorg. Chem. 62, 19395 (2023) | abstract | confirmed |
| C-003 | S. Pyon et al., Superconductivity in Noncentrosymmetric Iridium Silicide Li2IrSi3, J. Phys. Soc. Jpn. 83, 093706 (2014) | full_text | confirmed |
| C-004 | Z. Dong and Y. Ma, Atomic-level handedness determination of chiral crystals using aberration-corrected scanning transmission electron microscopy, Nat. Commun. 11, 1588 (2020) | full_text | confirmed |
| C-005 | S. Parsons, H. D. Flack and T. Wagner, Use of intensity quotients and differences in absolute structure refinement, Acta Crystallogr. B 69, 249 (2013) | full_text | confirmed |
| C-006 | N. Hayashi et al., Temperature dependence of the superfluid density in a noncentrosymmetric superconductor, Phys. Rev. B 73, 024504 (2006) | full_text | confirmed |
| C-007 | M. Smidman, M. B. Salamon, H. Q. Yuan and D. F. Agterberg, Superconductivity and spin-orbit coupling in non-centrosymmetric materials: a review, Rep. Prog. Phys. 80, 036501 (2017) | full_text | confirmed |
| C-008 | D. J. Rebar et al., Fermi surface, possible unconventional fermions, and unusually robust resistive critical fields in the chiral-structured superconductor AuBe, Phys. Rev. B 99, 094517 (2019) | full_text | confirmed |
| C-009 | G. Chang et al., Topological quantum properties of chiral crystals, Nat. Mater. 17, 978 (2018) | full_text | confirmed |
| C-010 | R. Prozorov and R. W. Giannetta, Magnetic penetration depth in unconventional superconductors, Supercond. Sci. Technol. 19, R41 (2006) | full_text | confirmed |
| C-011 | B. Lv et al., Type-I superconductivity in noncentrosymmetric NbGe2, Phys. Rev. B 102, 064507 (2020) | full_text | confirmed |
| C-012 | H. Leng, C. Paulsen, Y. K. Huang and A. de Visser, Type-I superconductivity in the Dirac semimetal PdTe2, Phys. Rev. B 96, 220506 (2017) | full_text | confirmed |
| C-013 | M. Yao et al., Observation of chiral surface state in superconducting NbGe2, Phys. Rev. Materials 9, 034803 (2025) | full_text | confirmed |
| C-014 | Y.-H. Chan et al., Symmetry-enforced band crossings in trigonal materials: Accordion states and Weyl nodal lines, Phys. Rev. Materials 3, 124204 (2019) | full_text | confirmed |
| C-015 | N. Kimura et al., Type II/1 Superconductivity with Extremely High Hc3 in Noncentrosymmetric LaRhSi3, J. Phys. Soc. Jpn. 85, 024715 (2016) | metadata | unverified |
| C-016 | T. Shang et al., Simultaneous nodal superconductivity and time-reversal symmetry breaking in the noncentrosymmetric superconductor CaPtAs, Phys. Rev. Lett. 124, 207001 (2020) | full_text | confirmed |

## Appendix C: Limits of this review

- Nakamura et al. and Skaggs et al. were read as abstracts only (no open full text reached). The LaRhSi3 paper (C-015) was not opened and no finding rests on it, so citation verification is partial.
- Other sources were read as arXiv preprints where noted in the citation table.
- No raw data, CIF files or fitting code are available; fits were not repeated. Bond lengths, ratios and estimates were recomputed from printed values.
- Background references without printed identifiers were not looked up.
- No person has checked this review.
