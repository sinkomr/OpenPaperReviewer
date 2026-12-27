# Review of "Anisotropic Magnetic and Transport Properties of RAlGe (R = Y, Gd-Tm, Lu)"

| | |
|---|---|
| Paper | arXiv:2609.29794v1 |
| Notices on the paper | none found on the arXiv listing; the published version's Crossref record (doi:10.1016/j.jmmm.2026.174537) shows no correction |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. It reviews the arXiv v1; the published version was not read and some points may have changed there.

## 1. Summary

The paper surveys single crystals of RAlGe for R = Y, Gd-Tm, Lu by diffraction, magnetization, transport and specific heat, with DFT for YAlGe. The core survey holds: antiferromagnetic order from 5 to 39 K, a second transition for Tb-Ho, a change of easy axis from a to b, rich a-axis metamagnetism and dHvA oscillations in YAlGe are all shown directly. The main weakness is that numbers and statements in the text often do not match the figures. One headline statement needs narrowing: the magnetoresistance range. The de Gennes argument for RKKY exchange and the family-wide absence of site disorder need caveats.

**In plain language.** The authors grew crystals of a family of rare-earth compounds and measured how they become magnetic when cooled. The main picture is well supported. Several written numbers are wrong or overstated compared with the paper's own graphs, including an area that is ten times too small and a resistance change that is larger than any plotted.

## 2. What the paper establishes

- Structure and crystals: orthorhombic Cmcm, essentially single phase, with lanthanide contraction (A-01 to A-04).
- Antiferromagnetic ordering temperatures from magnetization, resistivity and specific heat that agree with each other (C-01), with a second transition for Tb-Ho and none above 1.8 K for Er and Tm (C-02).
- Effective moments close to free-ion values (C-05), easy a-axis for Tb-Ho and easy b-axis for Er and Tm (D-01), strong uniaxiality for Dy and Tm (C-09, C-17).
- Metamagnetism along a for Tb-Ho (C-15) and along b for Er and Tm, the latter seen in M to 55 kOe and resistance to 90 kOe (C-16).
- Metallic resistivity (F-01) and dHvA oscillations in two orientations implying small pockets (B-05, B-06).
- A PBE calculation for non-magnetic YAlGe that indicates a weak topological insulator (E-02).

Specific-heat limits (imperfect LuAlGe background, extrapolation below 1.8 K) are stated in the paper.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The magnetoresistance range reaches higher than any data shown (F-02)

The abstract and conclusion give up to 60-150 % at 2 K. Read from Figs. 3c,g and 5f-10f, the largest value is about 125 % (DyAlGe, 90 kOe); GdAlGe reaches 120 % at 55 kOe, and YAlGe and LuAlGe 35 % and 24 %. Resolve by showing the data that give 150 %, or by stating the range with its field.

## 4. Minor and cosmetic points

- The improved de Gennes scaling of θavg holds in that θavg is monotonic in dG and scatters less than TN (rms 8 % of the Gd value against 27 %), but Ho and Tm are still at 0.47 and 0.41 of the line through Gd and the values depend on how the average is taken; state the fit definition and residuals (D-04).
- "No significant site disorder" in the whole family rests on a single-crystal refinement of HoAlGe only, as Sec. 3.1 says; a DyAlGe refinement would test the earlier report [22], which was not opened here (A-05).
- Onsager areas are 10 times too small: 354 T gives 3.4e-2 and 272 T gives 2.6e-2 A^-2; the quoted 1.9 % and 1.4 % are right (B-04).
- YAlGe susceptibility signs for b and c are reversed between text and Fig. 3a (B-01).
- The conclusion says Gd-Ho for the 6-8 K transition; it is Tb-Ho, and Gd's is at 29.8 K (C-03).
- ErAlGe H||c reaches about 6.0, not 7.5, Bohr magnetons at 55 kOe (C-14).
- "Tm-, Dy-, and Ho-based" first-order transitions should read Tb (C-08).
- Ho: free-ion moment 10.6, not 10.3 (C-18); J = 8, not 9 (C-12).
- Gd RRR is labelled 37, its curve gives about 27; either way outside "10-20" (A-06).
- Table 1 volume uncertainties are incompatible with the b uncertainties (A-07).
- Sec. 2.2 gives a numerical Gaussian absorption correction and Table B.4 says multi-scan; both may have been applied, so say which. The Al site labelled 4a looks like 4b (from recollection of the space-group tables) (A-08).
- Fig. 13d gives the wrong sign for the b-axis Weiss temperature of Er. With the Weiss temperature of exchange set to the mean of the three directions, the three crystal-field routes agree (D-06, D-08).
- The a-to-b change is not set by the sign of B22 alone (D-07); the Stevens factor is positive for Er and Tm, not "Ho, Er" (D-05).
- Figure captions describe the susceptibility average wrongly (D-09).
- Metamagnetic fields for Tb look like onsets; state the criterion (C-06; see also C-10).
- "Low mass" is not measured (B-07); residual specific heat alone does not indicate another transition in ErAlGe (C-07).
- DFT: zone-wide gap and loops not displayed (E-01); other members not shown (E-03); agreement of 393 T with 354 T is about 11 % (E-04); the 272 T assignment is speculative (E-05); crystal-field level scales are given without levels (D-10).
- The "exceeding 1000 %" figure for CeAlGe-Si could not be checked against its source (F-03).
- Cosmetic, not registered as claims: field axes labelled T (K) in Figs. 3g and 5f; Fig. 3h y-label; duplicated legend entry in Fig. 6g; Fig. 9f label; "ErAlGe" in the TmAlGe resistivity sentence; "Fig. 11c and 11d" should be Fig. A.14; (g-J)^2 should be (g-1)^2; HoAlGe current direction differs between Figs. 8b and 8f.

## 6. References

[25] supports all three uses (C-001). [24] supports the ordering temperatures, and its high-field data are consistent with more transitions in TbAlGe above 70 kOe (C-002). [20], [21] and [23] support their uses at abstract level (C-004 to C-006). [22] (C-007) and [9] (C-008) could not be read. A later preprint (C-003) reports TN1 = 30.5 K (Dy) and 11.5 K (Ho), against 28.5 and 10.9 K here, and resistance ratios of about 30 and 44.

## 7. Methods

Three-probe determination of ordering temperatures and the blank-subtracted magnetization are sound. The crystal-field estimate uses an exchange Weiss temperature that is inconsistent with its own equations. The dHvA analysis identifies frequencies but measures no mass or mobility. The number of crystals per measurement and resistivity geometry uncertainty are not stated. Data are promised at a DataShare DOI that could not be checked here.

## 8. What would settle the open questions

No Critical finding. In order of weight:

1. The data set behind 150 % magnetoresistance, or a corrected range.
2. Correction of the text against the figures (Section 4).
3. θavg refitted by one stated definition and window, compared with TN scaling by residuals.
4. Single-crystal refinement of DyAlGe.
5. dHvA amplitude versus temperature; specific heat below 1.8 K.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: These RAlGe materials crystallize in an orthorhombic Cmcm crystal structure in w… | established |
| B-05: The field dependent magnetization measurements on non-moment bearing YAlGe show … | established |
| B-06: indicating the Fermi surface includes small, high mobility pockets | established |
| C-01: the RAlGe materials order antifferomagnetically at T N ranging from 5 K (TmAlGe)… | established |
| C-02: A second, lower temperature antiferromagnetic transition is also detected in the… | established |
| C-09: This behavior shows DyAlGe to have strongly uniaxial behavior in which the momen… | established |
| C-15: At T = 2 K, rich metamagnetism is observed when the external field is applied al… | established |
| C-16: whereas a single metamagnetic transition is observed (up to 70 kOe) with the fie… | established |
| C-17: Of these compounds, strongly uniaxial behavior is observed for DyAlGe and TmAlGe… | established |
| D-01: the crystal field favors an easy a-axis for R = Tb–Ho and an easy b-axis for R =… | established |
| E-02: DFT calculations indicate the nonmagnetic band structure contains nodal loops th… | established |
| F-01: All RAlGe materials show metallic transport behavior | established |
| F-02: have moderate positive magnetoresistance up to 60–150% at 2 K | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | We grew single crystals of the RAlGe family for R = Y, Gd-Tm, Lu | 1 | Supported | none | High |
| A-02 | These RAlGe materials crystallize in an orthorhombic Cmcm crystal structure in w… | 1 | Supported | none | High |
| A-03 | the PXRD patterns support successful growth of (essentially) single phase RAlGe … | 1 | Supported | none | High |
| A-04 | For R = Gd–Tm, Lu, all three lattice parameters decrease monotonically as the ra… | 1 | Supported | none | High |
| A-05 | we conclude that there is no (significant) site-occupancy disorder in the heavy … | 2 | Partially Supported | Minor | Medium |
| A-06 | residual resistance ratios, RRR = ρ(300 K)/ρ(1.8 K), in the range 10–20 for each… | 1 | Contradicted | Minor | High |
| A-07 | 10.52(2) … 248.05(1) | 1 | Contradicted | Minor | High |
| A-08 | a numerical absorption correction was applied based on Gaussian integration over… | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | For YAlGe, the magnetization is negative when the field is aligned along the a- … | 1 | Contradicted | Minor | High |
| B-02 | the susceptibility increases rapidly at low temperatures beginning below ≈50 K, … | 1 | Supported | none | Medium |
| B-03 | to modest, unsaturated, values of 35 % and 24 % at 55 kOe for YAlGe and LuAlGe r… | 1 | Supported | none | High |
| B-04 | represent cross sections of 3.4×10−3 Å−2 and 2.6×10−3 Å−2 | 1 | Contradicted | Minor | High |
| B-05 | The field dependent magnetization measurements on non-moment bearing YAlGe show … | 1 | Supported | none | High |
| B-06 | indicating the Fermi surface includes small, high mobility pockets | 2 | Supported | none | Medium |
| B-07 | are both consistent with small, low mass pockets | 2 | Partially Supported | Minor | Medium |
| C-01 | the RAlGe materials order antifferomagnetically at T N ranging from 5 K (TmAlGe)… | 2 | Supported | none | High |
| C-02 | A second, lower temperature antiferromagnetic transition is also detected in the… | 2 | Supported | none | High |
| C-03 | We also find a second, low temperature antiferromagnetic transition occurs at 6–… | 1 | Contradicted | Minor | High |
| C-04 | we assign transition temperatures of T N1 = 34.6 K and T N2 = 29.5 K, with good … | 1 | Supported | none | High |
| C-05 | the moment bearing RAlGe compounds (R = Gd-Tm) show paramagnetic Curie-Weiss lik… | 1 | Supported | none | High |
| C-06 | When H ∥ a, M undergoes two step-like jumps, at ≈ 12 kOe and 35 kOe, reaching 1.… | 1 | Partially Supported | Minor | Medium |
| C-07 | suggests that another magnetic transition would likely occur with further coolin… | 2 | Unsupported | Minor | Medium |
| C-08 | the lower transition in Tm-, Dy-, and Ho-based members is likely first-order in … | 2 | Contradicted | Minor | High |
| C-09 | This behavior shows DyAlGe to have strongly uniaxial behavior in which the momen… | 2 | Supported | none | Medium |
| C-10 | The H ∥ a data provides evidence for four metamagnetic transitions occuring belo… | 1 | Supported | none | Medium |
| C-11 | two metamagnetic transitions at approximately 38 kOe and 48 kOe | 1 | Supported | none | Medium |
| C-12 | recovers nearly the full Rln17 expected for free J = 9 Ho3+ ions by 40 K | 1 | Contradicted | Cosmetic | High |
| C-13 | M is isotropic until ≈20 kOe, upon which M rapidly jumps from ≈ 3 µB /Er to 7 µB… | 1 | Supported | none | High |
| C-14 | when H ∥ c, M continues to gradually increase, approaching 7.5 µB /Er at 55 kOe | 1 | Contradicted | Minor | High |
| C-15 | At T = 2 K, rich metamagnetism is observed when the external field is applied al… | 2 | Supported | none | High |
| C-16 | whereas a single metamagnetic transition is observed (up to 70 kOe) with the fie… | 2 | Supported | none | Medium |
| C-17 | Of these compounds, strongly uniaxial behavior is observed for DyAlGe and TmAlGe… | 2 | Supported | none | High |
| C-18 | matching the expected value of 10.3 for trivalent Ho local moments | 1 | Contradicted | Minor | High |
| D-01 | the crystal field favors an easy a-axis for R = Tb–Ho and an easy b-axis for R =… | 2 | Supported | none | Medium |
| D-02 | we find relatively poor, non-linear and non-monotonic scaling between T N1 and d… | 1 | Supported | none | High |
| D-03 | the deviation from the expected de Gennes scaling is greatest for R = Tb, Dy, an… | 1 | Supported | none | High |
| D-04 | The substantially improved linearity between dG and θavg support RKKY mediated e… | 2 | Partially Supported | Minor | Medium |
| D-05 | switches from negative values for R = Tb–Ho to positive for R = Ho, Er. | 1 | Contradicted | Cosmetic | High |
| D-06 | we indeed observe a change in sign of both B02 and B22 from positive values for … | 2 | Partially Supported | Minor | High |
| D-07 | the change from having an easy a- to b- axis on crossing from HoAlGe to ErAlGe i… | 2 | Contradicted | Minor | High |
| D-08 | The wide range of possible values may reflect either unaccounted for uncertainti… | 1 | Partially Supported | Minor | High |
| D-09 | The right axis shows the average of the individual inverse (M/H)−1 curves for ea… | 1 | Contradicted | Minor | Medium |
| D-10 | diagonalizing the approximate CEF Hamiltonians indicates that the scale of the C… | 2 | Cannot Evaluate | Minor | Medium |
| E-01 | With SOC in 12d, these nodal loops are all gapped out, giving a continuous gap b… | 2 | Partially Supported | Minor | Medium |
| E-02 | DFT calculations indicate the nonmagnetic band structure contains nodal loops th… | 2 | Supported | none | Medium |
| E-03 | The non-magnetic band structures of other RAlGe series are similar. | 1 | Unsupported | Minor | High |
| E-04 | with the highest frequency agreeing reasonably well with the experimentally meas… | 1 | Partially Supported | Minor | Medium |
| E-05 | it is possible this frequency corresponds to scattering between the two 229 T an… | 2 | Unsupported | Minor | Medium |
| F-01 | All RAlGe materials show metallic transport behavior | 1 | Supported | none | High |
| F-02 | have moderate positive magnetoresistance up to 60–150% at 2 K | 1 | Partially Supported | Major | High |
| F-03 | the magnetoresistance undergoes enormous spikes exceeding 1000% when the applied… | 1 | Cannot Evaluate | Minor | Low |
| F-04 | Very recent work on GdAlGe suggests the presence of strongly dispersive, Dirac-l… | 1 | Supported | none | High |
| F-05 | to the best of our knowledge, no data concerning the physical properties of TmAl… | 1 | Supported | none | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Laha et al., Single crystalline orthorhombic GdAlGe as a rare earth magnetic Dirac nodal-line metal, arXiv preprint (2025); published Phys. Rev. B 112, 125155 | full_text | confirmed |
| C-002 | Kumar et al., Anisotropic metamagnetism and magnetotransport of heavy rare-earth orthorhombic single-crystal TbAlGe, arXiv preprint (2026); published Phys. Rev. B 113, 174423 | full_text | confirmed |
| C-003 | Kumar et al., Multiple Field-Induced Transitions, Magnetocaloric Response and Anisotropic Magnetotransport in Orthorhombic RAlGe (R = Dy, Ho), arXiv preprint (2026) | full_text | confirmed |
| C-004 | Wang, Guo, Wang, Magnetic and transport properties of orthorhombic rare-earth aluminum germanide GdAlGe, J. Magn. Magn. Mater. 526, 167739 (2021) | abstract | confirmed |
| C-005 | Wang, Guo, Wang, Correlation between Slanted Magnetic Structure and Electromagnetic Responses in the RAlGe (R = Tb and Er) System, J. Phys. Chem. C 125, 21764 (2021) | abstract | confirmed |
| C-006 | Gouda, Nishioka, Angular-field magnetic phase diagram of b-plane at 4 K of YAlGe-type TbAlGe with zigzag-chain, J. Phys.: Conf. Ser. 2164, 012072 (2022) | abstract | confirmed |
| C-007 | Wang, Guo, Wang, Dynamic evolution from positive to negative magnetoresistance of RAlGe (R = Dy, Ho) with disordered orthorhombic structure, J. Alloys Compd. 902, 163623 (2022) | metadata | unverified |
| C-008 | Suzuki et al., Singular angular magnetoresistance in a magnetic nodal semimetal, Science 365, 377 (2019) | metadata | unverified |
| C-009 | Slade et al., Anisotropic magnetic and transport properties of RAlGe (R = Y, Gd-Tm, Lu), J. Magn. Magn. Mater. 656, 174537 (2026) | metadata | unverified |

## Appendix C: Limits of this review

The published version, raw data, DataShare record, and sources [9], [22], [44], [45], [48], [53], [54] were not read. Plot values are read by eye from 350-600 dpi renderings. The DFT was not rerun; the Wilson-loop crossing count was not independently verified. Crystal-field operator relations and Wyckoff positions rest partly on textbook recollection.
