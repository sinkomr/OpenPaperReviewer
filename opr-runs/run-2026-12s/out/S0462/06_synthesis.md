# Review of "SrMn2Ge2: A metallic system with anomalous magnetotransport properties"

| | |
|---|---|
| Paper | arXiv:2611.04984v1 |
| Notices on the paper | none on the arXiv page; publisher page (10.1039/d6tc01028h) not reachable, so not checked there |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports structure, magnetometry, transport, heat capacity and DFT for polycrystalline SrMn2Ge2 containing about 5 wt.% ferromagnetic Mn5Ge3. The basic measurements stand: the structure type, the impurity content, a metallic resistivity, a positive magnetoresistance of about 50 % at 6 T, no heat-capacity anomaly below 300 K, and a calculated G-type ground state among the orders tested. Narrower than stated are the antiferromagnetic state with TN above 350 K (plausible from DFT and analogy, not shown by the susceptibility), the single power law n = 1.50 (the exponent drifts with field) and the strength of electronic correlation (it depends on the functional). The most consequential point is that the decrease of the "intrinsic" susceptibility, used as magnetic evidence, comes from the two temperatures where the impurity is not saturated.

**In plain language.** The authors made a new compound that contains a little of a magnetic by-product. It conducts like a metal and its resistance rises strongly in a magnetic field. How its atomic magnets are arranged has not been measured. Some explanations offered for its behaviour go further than the data.

## 2. What the paper establishes

- The ThCr2Si2-type structure and an impurity fraction consistent with the measured moment (A-01, A-02); c/a well below that of BaMn2Pn2 (A-04), and, with the calculated stacking energy, stronger interlayer coupling (A-05).
- The rise in susceptibility below 350 K is from the impurity, and the main phase has no sizeable ferromagnetic moment (B-01, B-02, B-03).
- Metallic resistivity with a low-temperature minimum and maximum that a field removes (C-01, C-02, C-03); positive MR of about 50 % at 6 T and about 61 % at 7 T (C-05); LaMn2Ge2 comparison (C-09).
- No heat-capacity anomaly, Dulong-Petit value, correct D_gamma arithmetic and a metallic ground state (D-01 to D-04).
- DFT: AFM-G lowest, calculated moments, functional dependence of the DOS, three-dimensional character and no flat band near E_F on the plotted path (E-01 to E-04, E-06).
- No earlier physical-property study was found, at low confidence (F-04).

The computational settings are reported in detail, two functionals are compared, and the paper states that neutron diffraction is needed and that it assumes the impurity does not dominate conduction.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The susceptibility does not show the antiferromagnetism or bound TN (B-04, B-06, B-08)

The high-field-slope method holds at 2-100 K. At 300 K the isotherm is still curved (slope about 0.026 muB/T at 2-4 T, 0.013 at 6-8 T), and 300 and 350 K are at and just above the Curie temperature of Mn5Ge3 [C-008, C-009]; the paper itself says the impurity begins to saturate only at 275 K and below. The decrease of chi_int from 8.5e-3 to 2.1e-3 cm3/mol happens only between these points and 100 K; from 100 to 2 K it is flat. An antiferromagnetic state with high TN remains plausible: AFM-G is lowest in DFT, and CaMn2Ge2 orders at 670 K [C-010]. It is not measured. Neutron diffraction would settle it.

#### I-2: There is no single power law (C-06)

From the marker positions in Fig. 3b, a fit over 1-6 T gives 1.48-1.57 for the four isotherms, so the quoted 1.50(8) is reproduced. But at 2 K the exponent is 1.71 over 1-2 T, 1.53 over 2-4 T and 1.38 over 4-6 T, and the other isotherms fall alike: 1.50 is a window average. The statement to keep is that the MR is sub-quadratic with an effective exponent falling with field.

#### I-3: The mechanism of the MR is not identified (C-07)

A non-quadratic field dependence does not by itself indicate correlated multiband transport or magnetic scattering. Ordinary multiband orbital MR, angular averaging, grain boundaries, cracks and metallic inclusions are untested, and strong inhomogeneity alone gives large quasi-linear MR in semiconductors [C-006], an effect not tested for in this metal. Hall data, Kohler scaling and a second sample would help.

#### I-4: The strength of correlation is not fixed (E-05)

The ratio of measured gamma to calculated DOS is 1.3-1.4 with PBEsol and 3.4-3.7 with r2SCAN. A parent functional of r2SCAN is reported to overstate magnetism in transition metals [C-005], there is no measured moment to choose, and the impurity's share of gamma is not removed. "Enhanced by 1.3 to 3.7, functional-dependent" is what the numbers support.

## 4. Minor and cosmetic points

- c/a = 10.9289/4.3052 = 2.5385, not 2.535(3) (A-03).
- Ge-Ge distance 2.627 Å is 7 % above the single bond; dimerization is not established (A-06), and the +2 Mn valence by analogy is qualitative (F-02).
- No chi_int data at 275 K (B-05); chi_int is about twice the BaMn2As2 powder average (B-07). The caption gives a fit range above 2 T, the text above 3 T.
- The shift of the resistivity minimum from 17 to 44 K follows from a positive MR that falls on warming; it does not show a magnetic origin (C-04).
- The impurity's effect on transport is assumed (C-08).
- 284 K is an effective Debye temperature, not shown to be better than the others (D-05); curvature in Cp/T does not point to an anomaly (D-06).
- Missing flat bands do not exclude instabilities (E-07).
- No measured structure or moment for SrMn2Ge2 supports the comparison of ground states (F-01); no evidence bears on topological transport (F-03).
- The structure-valence-magnetism correlation is series-dependent in ref. 38 (F-05); experimental data files were not seen (F-06).
- Sec. 3.5 lists three AFM orders, Sec. 2 and Table 2 four.

## 6. References

Refs. 22, 25, 27, 40, 42, 44, 45 and 50 support their use at the level read (abstracts for 22, 25, 40, 44, 45; full text otherwise). Ref. 38 supports its use in part. Ref. 24 (closed access) was not read; refs. 26 and 43 were not read.

## 7. Methods

The two-phase refinement and moment check are consistent. The slope subtraction is sound at low temperature only. Transport lacks Hall data and a fit-window check. Heat-capacity arithmetic is correct, with a simple lattice model. DFT is well documented but lacks an experimental moment. Experimental data are not deposited.

## 8. What would settle the open questions

1. Powder neutron diffraction: magnetic order, moment and, on heating, TN (I-1, I-4).
2. A sample with less or no Mn5Ge3, or a single crystal: chi, gamma and MR (I-1, I-3, I-4).
3. Hall effect and Kohler analysis; MR to higher field with local exponents (I-2, I-3).
4. ARPES or a functional comparison against the measured moment (I-4).

No Critical finding was made.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: c/a much smaller than in BaMn2Pn2 | established |
| A-05: enhanced interlayer interaction | established |
| B-08: AFM ground state, TN > 350 K | established in part |
| C-02: Kondo-like features (as a shape) | established |
| C-05: positive MR of about 50 % | established |
| C-06: power law n = 1.50(8) | established in part |
| D-01: no transition below 300 K | established |
| D-04: metallic ground state | established |
| E-04: three-dimensional Fermi surface | established |
| E-05: substantial electronic correlations | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Structure type | 1 | Supported | none | High |
| A-02 | Impurity fraction | 1 | Supported | none | Medium |
| A-03 | c/a value | 1 | Contradicted | Cosmetic | High |
| A-04 | c/a smaller than in BaMn2Pn2 | 1 | Supported | none | High |
| A-05 | Enhanced interlayer Mn interaction | 2 | Supported | none | Medium |
| A-06 | Ge-Ge dimerization and cT structure | 2 | Partially Supported | Minor | Medium |
| B-01 | Rise in chi below 350 K | 1 | Supported | none | High |
| B-02 | No FM ground state | 2 | Supported | none | High |
| B-03 | Impurity origin of the rise | 2 | Supported | none | High |
| B-04 | High-field slopes as intrinsic susceptibility | 2 | Partially Supported | Major | High |
| B-05 | chi_int much less than chi up to 275 K | 1 | Partially Supported | Minor | High |
| B-06 | Decrease of chi_int as AFM evidence | 2 | Unsupported | Major | High |
| B-07 | chi_int(2 K) compared with BaMn2Pn2 | 1 | Partially Supported | Minor | Medium |
| B-08 | AFM ground state with TN above 350 K | 2 | Partially Supported | Major | High |
| C-01 | Metallic resistivity | 1 | Supported | none | High |
| C-02 | Kondo-like features | 1 | Supported | none | Medium |
| C-03 | Field suppresses the features | 1 | Supported | none | High |
| C-04 | Shift of the minimum and magnetic origin | 2 | Unsupported | Minor | High |
| C-05 | Large positive MR | 2 | Supported | none | High |
| C-06 | Power-law exponent | 2 | Partially Supported | Major | Medium |
| C-07 | Multiband and magnetic scattering | 2 | Unsupported | Major | High |
| C-08 | Assumed negligible impurity effect | 2 | Cannot Evaluate | Minor | High |
| C-09 | LaMn2Ge2 MR | 1 | Supported | none | Medium |
| D-01 | No transition below 300 K | 1 | Supported | none | High |
| D-02 | Dulong-Petit | 1 | Supported | none | High |
| D-03 | D_gamma values | 1 | Supported | none | Medium |
| D-04 | Metallic ground state | 1 | Supported | none | High |
| D-05 | Debye fit and preferred Theta_D | 1 | Partially Supported | Minor | Medium |
| D-06 | Structural or electronic anomaly | 2 | Unsupported | Minor | Medium |
| E-01 | AFM-G lowest | 1 | Supported | none | High |
| E-02 | Calculated moments | 1 | Supported | none | Medium |
| E-03 | r2SCAN lowers the DOS | 1 | Supported | none | High |
| E-04 | Three-dimensional Fermi surface | 2 | Supported | none | Medium |
| E-05 | Substantial electronic correlations | 2 | Partially Supported | Major | Medium |
| E-06 | Nearest flat band | 1 | Supported | none | Medium |
| E-07 | No electronic instabilities | 2 | Unsupported | Minor | High |
| F-01 | Similar magnetic ground states and observed moment | 2 | Unsupported | Minor | High |
| F-02 | +2 valence by analogy | 2 | Unsupported | Minor | Medium |
| F-03 | Topological transport candidate | 3 | Unsupported | Minor | High |
| F-04 | Previously unexplored | 1 | Supported | none | Low |
| F-05 | Pn-Pn distance, valence and magnetism | 1 | Partially Supported | Minor | High |
| F-06 | All data available | 1 | Cannot Evaluate | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Mallik (doi:10.1063/1.120036) | abstract | confirmed |
| C-002 | Singh (doi:10.1103/PhysRevB.79.094519) | full_text | confirmed |
| C-003 | Jacobs (doi:10.1103/PhysRevMaterials.7.044410) | full_text | confirmed |
| C-004 | Pandey et al. (doi:10.1103/PhysRevB.88.014526) | full_text | confirmed |
| C-005 | Fu (arXiv:1808.09261) | full_text | confirmed |
| C-006 | Parish (doi:10.1038/nature02073) | full_text | corrected |
| C-007 | Johnston et al. (doi:10.1103/PhysRevB.84.094445) | full_text | confirmed |
| C-008 | Liu (doi:10.1063/1.2148332) | abstract | confirmed |
| C-009 | Synoradzki et al. (doi:10.3390/magnetism2010005) | abstract | confirmed |
| C-010 | Welter et al. (doi:10.1016/S0304-8853(98)00147-4) | abstract | corrected |
| C-011 | Hofmann (doi:10.1103/PhysRevB.69.174432) | abstract | confirmed |
| C-012 | Malaman (doi:10.1016/0925-8388(94)90140-6) | metadata | unverified |

## Appendix C: Limits of this review

- Only arXiv v1 was reviewed; the journal version and any supplementary files could not be reached, nor could the Zenodo deposit.
- Ref. 24 (G-type order of the Ca and Ba germanides) was not read.
- Values read from figures carry the stated reading uncertainties; no raw data were available.
- Record checks do not prove that no notice exists.
