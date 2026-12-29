# Review of "Thermomechanical Anisotropy in Megluminium-Silicate Hybrid Bragg Stacks"

| | |
|---|---|
| Paper | arXiv:2612.36021v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures heat conduction and sound velocities in layered films of three silicates separated by the same organic cation, megluminium. The main measured result holds: in-plane over cross-plane conductivity is about 20 for hectorite and under 3 for ilerite, and the in-plane values and elastic constants recompute from the tables. The explanations are weaker than worded. The interfacial resistances are small differences obtained with one assumed interlayer conductivity, and their errors omit that assumption. The photoacoustic data behind every cross-plane value are not self-consistent for kenyaite (0.30, 0.39 or 0.50 W m⁻¹ K⁻¹ depending on which fitted quantities are combined). The claims about surface chemistry, sheet stiffness and Umklapp scattering are not isolated by the experiments.

**In plain language.** These films carry heat much better along the layers than across them, and how much better depends on which mineral the layers are made of. That is shown. Why it happens, especially the role of the chemistry of the layer surfaces, is suggested but not yet demonstrated. One set of measurements also disagrees with itself by more than its stated errors.

## 2. What the paper establishes

- Ordered layered films with the stated compositions and XRD spacings (A-01, A-02, A-03, A-05). TGA mass losses agree with the formulas.
- In-plane conductivities of 3.72, 1.19 and 0.87 W m⁻¹ K⁻¹ (B-01), and an anisotropy contrast between hectorite (20.6; 16–18 on the other routes of I-1) and ilerite (2.7) that survives the alternative analysis of the cross-plane data (B-04, B-06).
- The annealed hectorite film conducts 18 % better in-plane than the non-annealed one (B-07), and sheet boundaries cannot matter much (A-08).
- A consistent transverse-isotropic elastic description, strongly anisotropic for hectorite (C-02, C-03), with in-plane velocity rising with in-plane conductivity (C-04).
- Hectorite stacks follow parallel mixing in-plane (D-01), its sheets conduct about 3.5 times more than the others on that model (D-05), and hectorite has a large extra cross-plane resistance that is robust to the assumptions tested (D-08), well below that of the polymer-intercalated stacks of ref 24 (D-12).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The cross-plane analysis is not self-consistent (B-02, B-03)

The paper says the fitted effusivities and diffusivities agree with the measured density and heat capacity (§S2.6). From Table S1, e/√D gives a volumetric heat capacity 29 % above the measured one for MegKe and 10–12 % above for the two hectorite films, against errors of a few percent. Using e√D instead of ρc_pD raises k⊥ of MegKe from 0.30 to 0.39; e²/(ρc_p) gives 0.50. MegKe's anisotropy would then be 3.1 or 2.4, not 4.0, and its interfacial resistance 0.55 or about zero, not 1.4 × 10⁻⁹ m² K W⁻¹. MegIl is consistent. A fit sensitivity analysis or an independent k⊥ measurement would resolve it.

#### I-2: Interfacial resistances depend on an assumed interlayer conductivity (D-07, D-09)

R is found by subtracting the sheet and interlayer resistances from the total, with k_Meg = 0.181 W m⁻¹ K⁻¹ from a pressed pellet of neutral meglumine. The quoted errors contain only the error of k⊥. For k_Meg between 0.15 and 0.35, MegIl runs from −0.6 to 1.0 × 10⁻⁹ and MegKe from 1.0 to 2.3 × 10⁻⁹. "Negligible in Ilerite" should read "not resolved, under this k_Meg, with an upper bound of roughly 1–2 × 10⁻⁹". A k⊥ series against gallery height would give R without borrowing k_Meg. The excess in hectorite is not affected (D-08).

#### I-3: Surface chemistry is not isolated (D-10, E-02)

The three silicates differ together in surface groups, sheet composition, sheet thickness, layer charge, cation content and gallery height (Table 1). The data show that the model's extra resistance is largest for hectorite, not that surface chemistry causes it. Changing surface groups on one sheet structure at fixed gallery height would test it. Nanosheet choice as a tuning parameter is supported.

#### I-4: The in-plane model is tested only for hectorite (D-02)

For ilerite and kenyaite there is one composition each, and the sheet conductivity is obtained by inverting the model. The acoustic velocities are not a test of parallel mixing. Two or more gallery heights per silicate would test it.

#### I-5: The velocity power law does not identify a scattering mechanism (C-05)

The fits pool films with different nanosheet fractions, which changes stiffness and conductivity together. Within the new data the in-plane exponent ranges from 2.9 (MegHc against MegKe) to 6.8 (MegIl against MegKe). The paper notes the limited applicability of such models (§3.2), but its conclusion restates Umklapp control without that limit. Temperature-dependent conductivity would test Umklapp-limited transport.

#### I-6: Layer stiffness as the main factor is not shown (D-13)

One stiff silicate is compared with two softer ones that also differ in composition and structure, and sheet stiffness itself is not measured. Phonon calculations for the three sheets, or more silicates spanning stiffness, would help.

## 4. Minor and cosmetic points

- Cross-plane velocity exponents do not show interface scattering: one (2.7 ± 0.5) includes 3, and the other (0.9 ± 0.2) is not isolated from composition. The hectorite interface conclusion rests on the series model and stands (C-06).
- TEM repeat distances (1.1, 1.3, 1.9 nm) are 9–27 % below XRD (1.51, 1.41, 2.27 nm) without comment; an independent Fourier analysis of the panels confirms the TEM values (A-04).
- Fig. S2A shows MegHc and MegKe size modes below 1 µm, against "> 1 µm" (A-07).
- h-BN anisotropy is given as 20; the cited source gives about 88 (E-01).
- "Otherwise very similar properties" conflicts with Table 1 and Fig. S2A (E-03).
- Nematic order is shown at 4.6–11 wt%, not the sprayed 0.5 wt%; the abstract of ref 31 reports that meglumine-kenyaite sheets scroll on dilution (A-06). Please say whether the MegKe films contain scrolls.
- Only one kind of defect in one silicate was varied (B-08).
- k_sheet values and the MegKe–MegIl attribution are model-conditional (D-03, D-04); the MegIl–MegHc cross-plane difference is about two standard errors (D-06).
- The hydrogen-bonding explanation is not tested (D-11).
- The diameter-independence citation could not be checked (A-09), nor could the comparison silicate values (B-05) or the 90A agreement (C-01).
- Fig. 3 and Fig. S6 plot MegHcNA near 3.12; Table S1's D, ρ and c_p give 3.04 (noted under B-07).

## 5. Concerns raised at intake

None; the intake question was not asked because the run was automated.

## 6. References

Refs 24 and 25 support their use as read in full text (main articles). Ref 8 supports the h-BN in-plane value but not the anisotropy. Ref 31 supports delamination, and its abstract raises the scrolling question. Refs 23 and 45 could not be read beyond the abstract, so their uses are not judged. Refs 39–42 were not opened.

## 7. Methods

XRD, TGA and composition are sound and recompute. LIT is sound as described. BLS and the elastic analysis are sound, with limited oblique coverage. The gaps are the photoacoustic self-consistency, the fixed interlayer conductivity, different hydration conditions across techniques (vacuum, helium, 50 % humidity), unexplained TEM spacings, and no stated replication or data deposit.

## 8. What would settle the open questions

Smallest set for the main issues: items 1 and 2.

1. Photoacoustic fit covariance and raw phase data for all films, or thermoreflectance on MegKe (I-1).
2. k⊥ and k∥ at several gallery heights per silicate (I-2, I-4).
3. Surface modification of one silicate at fixed gallery height (I-3).
4. k(T) from about 100 to 350 K (I-5).
5. Lattice-dynamics calculations or more silicates (I-6).
6. XRD, BLS and k at one controlled humidity.
7. SAXS or microscopy of the 0.5 wt% MegKe suspension.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: anisotropy from 20.6 (Hc) to 2.7 (Il) | established |
| D-02: parallel-resistor in-plane model, evidenced by BLS | established in part |
| D-08: interfaces suppress cross-plane k in Hc | established |
| D-09: interfacial contribution negligible in Il | established in part |
| D-10: resistances depend strongly on surface chemistry | established in part |
| E-02: selection and surface chemistry as tuning parameters | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | dense, homogeneous, periodic films | 1 | Supported | none | Medium |
| A-02 | chemical formulas | 1 | Supported | none | Medium |
| A-03 | rational 00l series | 1 | Supported | none | High |
| A-04 | TEM "confirms" the stacking | 1 | Partially Supported | Minor | High |
| A-05 | gallery heights and volume fractions | 1 | Supported | none | High |
| A-06 | nematic suspensions at low concentration, sprayed flat | 1 | Partially Supported | Minor | Medium |
| A-07 | sheets larger than 1 µm | 1 | Contradicted | Minor | High |
| A-08 | sheet boundaries do not limit k∥ | 2 | Supported | none | Medium |
| A-09 | cited diameter independence | 1 | Cannot Evaluate | Minor | Low |
| B-01 | in-plane conductivities | 2 | Supported | none | Medium |
| B-02 | cross-plane conductivities | 2 | Partially Supported | Major | High |
| B-03 | e and D agree with ρc_p | 2 | Contradicted | Major | High |
| B-04 | anisotropy from 20.6 to 2.7 | 2 | Supported | none | Medium |
| B-05 | comparison with other charged silicates | 1 | Cannot Evaluate | Minor | Low |
| B-06 | layering alone does not give high anisotropy | 1 | Supported | none | High |
| B-07 | 18 % lower k∥ in the non-annealed hectorite | 1 | Supported | none | High |
| B-08 | point defects play a minor role | 2 | Partially Supported | Minor | Medium |
| C-01 | 90A geometry confirms the in-plane velocities | 1 | Cannot Evaluate | Minor | High |
| C-02 | velocities and Christoffel fit | 1 | Supported | none | High |
| C-03 | MegHc is the most acoustically anisotropic | 1 | Supported | none | High |
| C-04 | k∥ correlates with in-plane velocities | 1 | Supported | none | High |
| C-05 | velocities support Umklapp-limited in-plane conduction | 2 | Unsupported | Major | Medium |
| C-06 | cross-plane exponents below 3 show interface scattering | 2 | Unsupported | Minor | Medium |
| D-01 | hectorite k∥ is linear in volume fraction | 2 | Supported | none | High |
| D-02 | in-plane k follows a parallel-resistor model, "as evidenced by" BLS | 2 | Partially Supported | Major | High |
| D-03 | sheet conductivities of kenyaite and ilerite | 2 | Partially Supported | Minor | High |
| D-04 | MegKe–MegIl difference comes from volume fraction | 2 | Partially Supported | Minor | Medium |
| D-05 | hectorite sheets conduct about 3.5 times more | 2 | Supported | none | Medium |
| D-06 | MegIl interfaces scatter less than MegHc's | 2 | Partially Supported | Minor | Medium |
| D-07 | interfacial resistances from the series model | 2 | Partially Supported | Major | High |
| D-08 | interfaces suppress k⊥ in hectorite | 2 | Supported | none | Medium |
| D-09 | interfacial contribution negligible in ilerite | 2 | Partially Supported | Major | High |
| D-10 | interfacial resistance depends strongly on surface chemistry | 2 | Partially Supported | Major | High |
| D-11 | attribution to hydrogen bonding | 2 | Unsupported | Minor | High |
| D-12 | megluminium raises resistance less than PVP | 1 | Supported | none | High |
| D-13 | silicate-layer stiffness is the main factor | 2 | Partially Supported | Major | Medium |
| E-01 | literature conductivities and anisotropies | 1 | Contradicted | Minor | High |
| E-02 | selection and surface chemistry as tuning parameters | 2 | Partially Supported | Major | High |
| E-03 | "otherwise very similar properties" | 1 | Contradicted | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Wang et al. 2020 (ref 24) | full_text | confirmed |
| C-002 | Dörres et al. 2022 (ref 25) | full_text | confirmed |
| C-003 | Jiang et al. 2018 (ref 8), arXiv v1 | full_text | confirmed |
| C-004 | Philipp et al. 2020 (ref 23) | abstract | unverified |
| C-005 | Pietsch et al. 2026 (ref 31) | abstract | confirmed |
| C-006 | Toberer et al. 2011 (ref 45) | abstract | unverified |
| C-007 | Liu et al. 2014 (ref 10) | abstract | confirmed |
| C-008 | Jiang et al. 2017 (ref 9) | abstract | confirmed |
| C-009 | Slack 1962 (ref 6) | abstract | confirmed |
| C-010 | Wilkinson et al. 2016, FAIR principles | abstract | confirmed |
| C-011 | Mendioroz et al. 2009 (SI ref 4), lock-in thermography | metadata | unverified |
| C-012 | Horai 1971 (ref 39) | metadata | unverified |
| C-013 | Clauser and Huenges 1995 (ref 40) | none | unverified |
| C-014 | Gray and Uher 1977 (ref 41) | metadata | unverified |
| C-015 | Chen and Decker 1992 (ref 42) | metadata | unverified |
| C-016 | Ho, Powell and Liley 1972 (ref 7) | metadata | unverified |

## Appendix C: Limits of this review

- Supporting Information of refs 24 and 25 was not read.
- Refs 23, 31 and 45 were read as abstracts only (publisher refused; repository hosts not allowed by the network policy); refs 6, 9 and 10 also as abstracts only. Refs 7, 39–42 and the lock-in method paper were not opened; no statement or verdict rests on their content.
- No raw data are available; photoacoustic fits could not be repeated.
- Cell areas used for the density check and the typical metal-film contact resistance are established knowledge not checked against a source in this run.
- Size modes and figure values were read from rendered figures.
