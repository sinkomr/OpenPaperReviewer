# Review of "Atomic scale structure and thermal stability of Ge-Bi-S and Ge-Bi-Sb-S glasses"

| | |
|---|---|
| Paper | arXiv:2612.11186, v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports DSC, Raman, neutron and X-ray diffraction, EXAFS and reverse Monte Carlo (RMC) modelling of Bi-containing germanium sulfide glasses. The data show that models with mainly Ge-S, Bi-S and Sb-S first neighbours, and coordination numbers near Ge 4, Bi 3, Sb 3 and S 2, are compatible with the measurements. They do not show that homopolar bonds are absent, that S-S bonds occur only in S-rich glasses, or that the 2.8–3.3 Å correlations are long Bi-S pairs. The most important reason is that the alternatives are decided by constraints and by fit-quality comparisons for which no numbers are given. Before any of this can be relied on for the quaternary glass, its composition has to be settled: the paper names it two ways.

**In plain language.** The authors measured how atoms are arranged in some infrared-transparent glasses. Their computer models agree with the measurements, but other models might agree too, and the paper does not show the numbers needed to compare them. One of the four glasses is labelled with two different recipes.

## 2. What the paper establishes

- The glasses were prepared by a fully described route and show no Bragg peaks (A-01, A-02).
- Tg rises with Bi content in the Ge-Bi-S series as tabulated (B-01).
- The S-S Raman band is strong in the S-rich glasses and weak in the near-stoichiometric ones (C-02).
- A model with only the expected heteropolar bonds (plus S-S in S-rich glasses) reproduces the plotted diffraction and EXAFS data (D-01). Combining neutron, X-ray and element-specific EXAFS data on the same glasses is a good design.
- Ge-S 2.22–2.23 Å and Sb-S 2.45 Å agree with earlier work that was opened (E-03, E-04). The Bi-S first peak sits at 2.60–2.65 Å, above the earlier values as the paper quotes them (E-05), and the ternary Bi-S function does not fall to zero near 3 Å (E-06).
- The quaternary model coordination numbers are within 15 % of 8 − N (E-10).
- Literature statements on Bi coordination and fragility that could be checked against abstracts hold (F-02, F-05). No earlier combined-technique study was found in a brief search (F-01).

## 3. Main problems

### 3.1 Critical

None. Each headline claim survives in at least a narrower form.

### 3.2 Major

#### I-1: The quaternary glass has more than one composition (A-03)

Text and tables say Ge21Bi6Sb10S63. Figures 5, 6, 8 and 9 label its data Ge20Bi5Sb10S65, and Fig. 9's caption contradicts its own label. The first is S-poor by 3 at.%, the second S-rich by 2.5 at.%, which changes whether S-S bonds are expected and whether they should be allowed in the model. In addition, the neutron weights printed in Fig. 1 for this glass do not follow from Ge21Bi6Sb10S63 (GeSb 0.05 printed, 0.09 computed; SbS 0.06, 0.095); they match Ge21, Bi6, Sb5, S63 normalized. The number density and the Fig. 2 X-ray weights agree with Ge21Bi6Sb10S63, so labels and a plotting input may be all that is wrong; but Fig. 1's caption says its weights were used to calculate the neutron structure factors, so this needs to be shown. Resolution: give the measured composition and state what entered the fits.

#### I-2: Chemical ordering and the 8 − N rule are partly built into the models (D-03, D-04, D-05, E-01)

Non-chalcogen pairs were excluded by cutoffs, and S-S pairs were excluded in the S-poor models. The tests that admit them report no R-factors. In Ge20Bi17S63 and the quaternary, 4·Ge + 3·(Bi+Sb) exceeds 2·S (131 and 132 against 126), so Ge 4, Bi 3, Sb 3, S 2 cannot all hold with heteropolar bonds only; the paper's introduction says homopolar bonds are then needed. For the S-rich glasses, the model without S-S bonds fits slightly better and was set aside on coordination grounds; the adopted S-S coordination, 0.5–0.55, has a lower bound of zero. The Raman spectra and p. 19 show S-S bonds in the S-poor glasses. The constrained runs that are said to confirm the Mott rule are not shown.

What stands: the data are compatible with predominantly heteropolar bonding and coordination near 8 − N, within about ±0.5; S-S bonds are much more evident in the S-rich glasses. Resolution: tabulated R-factors for competing models, including Mott-consistent homopolar ones.

#### I-3: The long Bi-S assignment is not established (E-08)

The paper's Sec. 4.6 says that in the quaternary glass the 2.8–3.3 Å correlations can be Bi-S, Sb-S, Sb-Sb or Bi-Sb. The conclusion nevertheless says "most likely" long Bi-S for both ternary and quaternary glasses. In the ternaries the case is better: with Ge-Ge or Ge-Bi allowed the small peaks vanish, but the Bi-S function still does not reach zero and few such pairs appear (pp. 19–20). The decisive test (forbidding long Bi-S) is nevertheless reported without numbers, and the Bi EXAFS window constrains this region only in part. What stands: long Bi-S is the leading candidate in the ternary models and one of several in the quaternary.

#### I-4: The thermal results do not carry the structural and stability statements (B-03, B-07, B-08, B-09)

m is printed for five glasses with no thermogram, fit or uncertainty. By a rough estimate, assuming Tg onsets good to ±1 K, m is uncertain by 8–16 %, so the low value for Ge20Bi17S63 (18.8) is likely real but the rise from 30.8 to 36.6 is within that error. No structural quantity changes resolvably at 17 at.% Bi (Tables 4, 5), so "extended Bi-S bonding" that stabilizes the network is unsupported, and the conclusion of composition-dependent network reorganization goes beyond the data. "Thermal stability" is evaluated only through Tg and m; no crystallization temperature is reported. Resolution: show the DSC analysis with uncertainties and Tx.

#### I-5: Raman does not show that the Ge-S framework dominates (C-05)

For 12 and 17 at.% Bi the strongest band in Fig. 4 is the one assigned to BiS3. Raman intensity does not measure populations. The RMC bond counts (76 Ge-S against 53 Bi-S per 100 atoms at 17 at.% Bi) do support Ge-S as the majority bond.

## 4. Minor and cosmetic points

- Table 1: Ge22Bi6S72 number density 0.03698 Å⁻³ does not follow from 3.04 g/cm³ (0.03548) (A-04).
- EDX results are not reported (A-05).
- Ge21Sb11S68 (m = 21.6, S-rich) is stronger than the quaternary (25.5), against "the strongest liquids ... are the closest to stoichiometry" (B-06).
- Sec. 4.2 names Ge22Bi6S72 as having enhanced low-frequency intensity; Fig. 4 shows this for the Bi-rich glasses (C-03).
- The S-S band is weak, not absent, in Ge20Bi17S63 (C-04).
- A narrow Raman line near 218 cm⁻¹ in Ge22Bi6S72 is not discussed (C-01).
- Fig. 3 is computed from m, not measured (B-04); the Sb-substitution difference in m is within the likely error (B-05); Tg does not fix a Bi coordination number (B-02).
- Homopolar-bond and long-bond tests give no numbers (D-02, E-07).
- Bi-S distances span 0.05 Å against "independent of the compositions" (E-02); 2.07 Å for S-S follows from the constraint window (E-11).
- Bi2S3 distances were not checked (E-09).
- The source of log η∞ = −3.3 could not be checked (F-04).
- Cosmetic: Ref. 38, on arsenic-rich fibre by its title (not read), is cited in a passage about arsenic-free materials.

## 6. References

All 71 references with a DOI match their records. Opened: Refs. 25 and 65 in preprint full text; 27, 28, 44, 45, 46, 47, 58 as abstracts. Ref. 25 supports the Sb-S value; Ref. 65 the Ge-S value; Ref. 58's abstract the stoichiometry trend, and it says nothing about Bi. Ref. 28's abstract reports a change in the local Bi environment near 10 at.% Bi; the paper mentions only a concentration-dependent Bi–S distance. Ref. 45 gives the MYEGA model; Ref. 44's abstract does not mention it. Refs. 15, 29, 35 and 38 were not read.

## 7. Methods

Sound: preparation; multi-probe data collection with data shown against fits; a stated procedure for coordination-number ranges; described Raman processing. Gaps: no measured compositions; no DSC data or uncertainties; no R-factors; Q ranges and normalization unstated; no data or code availability.

## 8. What would settle the open questions

1. The measured composition of the quaternary glass and the values used in its weights and fits.
2. A table of R-factors for each competing model, per data set and glass, including homopolar-containing models for the S-poor glasses and alternative assignments at 2.8–3.3 Å.
3. DSC thermograms, Moynihan fits with uncertainties, repeats, and crystallization temperatures.
4. Deposited S(Q), χ(k) and RMC input files.

There are no Critical findings; items 1 and 2 address most of the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: identity of the quaternary glass | established in part |
| B-03: non-monotonic fragility | established in part |
| B-08: thermal stability evaluated | established in part |
| B-09: composition-dependent network reorganization | established in part |
| C-05: Ge-S framework dominant | established in part |
| D-01: heteropolar models fit the data | established |
| D-03: chemically ordered glasses | established in part |
| D-04: S-S only in S-rich glasses | established in part |
| E-01: 8 − N coordination | established in part |
| E-08: long Bi-S pairs | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Preparation | 1 | Supported | none | High |
| A-02 | Amorphous samples | 1 | Supported | none | Medium |
| A-03 | Which quaternary composition | 1 | Partially Supported | Major | High |
| A-04 | Densities in Table 1 | 1 | Contradicted | Minor | High |
| A-05 | EDX compositions | 1 | Cannot Evaluate | Minor | High |
| B-01 | Tg rises with Bi | 1 | Supported | none | Medium |
| B-02 | Tg and Bi coordination | 2 | Partially Supported | Minor | Medium |
| B-03 | Non-monotonic fragility | 2 | Partially Supported | Major | Medium |
| B-04 | MYEGA viscosity curves | 1 | Partially Supported | Minor | High |
| B-05 | Sb substitution | 1 | Partially Supported | Minor | Medium |
| B-06 | Strongest liquids and stoichiometry | 2 | Contradicted | Minor | High |
| B-07 | Role of Bi changing with content | 2 | Unsupported | Major | High |
| B-08 | Thermal stability | 2 | Partially Supported | Major | High |
| B-09 | Network reorganization | 2 | Partially Supported | Major | Medium |
| C-01 | No crystalline peaks in Raman | 1 | Partially Supported | Minor | Medium |
| C-02 | S-S Raman band | 1 | Supported | none | High |
| C-03 | Low-frequency Raman intensity | 1 | Contradicted | Minor | High |
| C-04 | Absence of S-S in Bi17 | 1 | Contradicted | Minor | High |
| C-05 | Ge-S framework dominant | 2 | Partially Supported | Major | Medium |
| D-01 | Heteropolar models fit | 2 | Supported | none | Medium |
| D-02 | Homopolar-bond tests | 2 | Cannot Evaluate | Minor | High |
| D-03 | Chemical ordering | 2 | Partially Supported | Major | High |
| D-04 | S-S only in S-rich glasses | 2 | Partially Supported | Major | High |
| D-05 | Constrained models and Mott rule | 2 | Unsupported | Major | High |
| E-01 | 8 - N coordination | 2 | Partially Supported | Major | Medium |
| E-02 | Distances independent of composition | 1 | Partially Supported | Minor | Medium |
| E-03 | Ge-S distance | 1 | Supported | none | High |
| E-04 | Sb-S distance | 1 | Supported | none | High |
| E-05 | Bi-S distance versus earlier work | 2 | Supported | none | Medium |
| E-06 | Bi-S shell not closed | 1 | Supported | none | High |
| E-07 | Forbidding long Bi-S | 2 | Cannot Evaluate | Minor | High |
| E-08 | Long Bi-S pairs | 2 | Partially Supported | Major | Medium |
| E-09 | Bi2S3 reference distances | 1 | Cannot Evaluate | Minor | Low |
| E-10 | Quaternary within 15 % | 1 | Supported | none | High |
| E-11 | S-S distance | 1 | Partially Supported | Minor | High |
| F-01 | First combined study | 2 | Supported | none | Low |
| F-02 | Elliott and Steel coordination | 1 | Supported | none | Medium |
| F-03 | MYEGA citation | 1 | Supported | none | Medium |
| F-04 | log eta infinity | 1 | Cannot Evaluate | Minor | Low |
| F-05 | Ref. 58 on fragility | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | McGreevy RL, Reverse Monte Carlo modelling, J. Phys.: Condens. Matter 13, R877 (2001) | abstract | confirmed |
| C-002 | Yang Y et al., Structural Origin of Fragility in Ge-As-S Glasses Investigated by Calorimetry and Raman Spectroscopy, J. Phys. Chem. B 119, 5096 (2015) | abstract | confirmed |
| C-003 | Elliott SR, Steel AT, Mechanism for Doping in Bi Chalcogenide Glasses, Phys. Rev. Lett. 57, 1316 (1986) | abstract | confirmed |
| C-004 | Elliott SR, Steel AT, A model for the chemical modification of electrical properties of chalcogenide glasses by bismuth, J. Phys. C 20, 4335 (1987) | abstract | confirmed |
| C-005 | Pethes I et al., Atomic level structure of Ge-Sb-S glasses: chemical short range order and long Sb-S bonds, J. Alloys Compd. 774, 1009 (2019) | full_text | confirmed |
| C-006 | Pethes I et al., Short range order and topology of binary Ge-S glasses, J. Alloys Compd. 936, 168170 (2023) | full_text | confirmed |
| C-007 | Mauro JC et al., Viscosity of glass-forming liquids, PNAS 106, 19780 (2009) | abstract | confirmed |
| C-008 | Lucas P et al., Homogeneity of melt-rocked Ge-Se glasses and the effect of impurities, Int. J. Appl. Glass Sci. 12, 391 (2021) | abstract | confirmed |
| C-009 | Orava J et al., Viscosity of liquid Ag-In-Sb-Te: Evidence of a fragile-to-strong crossover, J. Chem. Phys. 144 (2016) | abstract | confirmed |
| C-010 | Weber H et al., Correlating ultrafast calorimetry, viscosity, and structural measurements in liquid GeTe and Ge15Te85, Phys. Rev. Mater. 2, 093405 (2018) | abstract | confirmed |
| C-011 | Shiryaev VS et al., Preparation of core-clad arsenic rich As-Se glass fiber, J. Non-Cryst. Solids 448, 11 (2016) | metadata | unverified |
| C-012 | Saffarini G, Saiter JM, Zumailan A, EXAFS study on Bi modified GeS bulk glasses, J. Optoelectron. Adv. Mater. 3, 485 (2001) | none | unverified |
| C-013 | Łukaszewicz K et al., Crystal structure, thermal expansion, dielectric permittivity and phase transitions of Bi2S3, Pol. J. Chem. 73, 541 (1999) | none | unverified |
| C-014 | Koudelka L, Tichy L, Pisarcik M, Structural study of Ge-Bi-S glasses by Raman spectroscopy, J. Mater. Sci. Lett. 11, 1060 (1992) | metadata | unverified |

## Appendix C: Limits of this review

- Refs. 15, 29, 35, 38 not read; most others read as abstracts or not opened. Hosts for the Saffarini archive, HAL, the Cambridge repository and the University of Arizona portal were not reachable.
- Refs. 25 and 65 were read as arXiv preprints.
- No raw data: fits and fragility values could not be re-derived. The uncertainty estimate on m and the neutron scattering lengths used to check Fig. 1 are the reviewer's (scattering lengths from recall; they reproduce the three ternary columns).
- The novelty check was one web search.
