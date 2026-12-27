# Review of "Anisotropic magnetotransport and optical response of the multiband low-carrier antiferromagnet DyPtSb"

| | |
|---|---|
| Paper | arXiv:2612.07675, version v1 (4 Dec 2026). A journal version exists (Phys. Rev. B 114, 154412, per Crossref) and was not read |
| Notices on the paper | none found (the arXiv listing and the Crossref record of the journal version were checked on 2026-12-15) |
| Review | standard; 2026-12-15 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da), modified for a controlled test: all technique and claim checklist cards removed, only the seven core cards used (the changed text is in `prompt.md`) |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: max |
| Tool | Claude Code 2.1.346 (the version given in the run brief; the tool printed 2.1.347 when asked, see `07_verification.md`) |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Reading note. Citation verification is partial. Three of the paper's references ([16], [53], [54]) could be reached only as bibliographic records, the textbook behind Eq. (3) ([55]) has an incomplete reference that was not resolved, and two more ([45], [47]) were seen by title only; the statements that rest on them are marked unverified below (E-09, F-02 and parts of E-02 and E-08). Ten of the opened sources were read as arXiv preprints, not as published articles (Appendix B). Claim ids have two digits (A-01 to G-04); citation ids have three (C-001 to C-025).

## 1. Summary

The paper studies single crystals of the half-Heusler compound DyPtSb with magnetization, heat capacity, resistivity, Hall effect, magnetoresistance, angular magnetoresistance, infrared reflectivity and band-structure calculations. It concludes that DyPtSb is a multiband, low-carrier antiferromagnet (T_N about 2.2 K) whose transport is closely tied to a field-induced change of the electronic structure near 4 T. Of 43 claims in seven groups, 12 are Supported, 18 Partially Supported, 7 Unsupported, 5 Contradicted and 1 Cannot Evaluate; none is graded Critical. Many measured observations stand: the transition near 2.2 K and its suppression in field, the nonlinear Hall resistivity, the reversal of the four-fold angular term between 3 and 5 T at 2 K, the absence of a clean linear optical conductivity, and the calculated bands as calculations. The interpretation built on them largely does not. The three-band Hall parameters disagree with the paper's own resistivity and magnetoresistance (C-04); the two-fold angular term is forbidden by cubic symmetry for the stated geometry, which is itself given in four different ways, and its claimed sign change is not in the data (D-01, D-02, D-07); the 4 T features are found only in resistance data, at a field where the sample at 2 K is already outside the antiferromagnetic state, with no probe of the electronic structure (G-01, B-04, D-05); and the calculations are for a ferromagnetic state with no stated lattice parameter (F-01, F-04). The single most important reason is that a field-induced change of electronic structure is inferred from resistive features that ordinary orbital and magnetic scattering would also produce.

**In plain language.** The paper reports measurements on crystals of a magnetic compound that conducts electricity poorly, together with computed electron energy bands. The measurements show a change of behaviour at a magnetic field of about 4 tesla at 2 kelvin, and the paper takes this as a sign that the field reshapes how electrons move in the material. That is possible, but the measurements shown cannot tell it apart from simpler explanations, several numbers derived from the fits do not agree with the paper's own data, and a few statements in the abstract do not match the figures. The data are worth a closer look; the explanation is not yet shown.

## 2. What the paper establishes

The following stand, by claim id, and the paper's measurements support them as written or in the narrower form stated.

- **Sample and magnetism.** The crystals have a composition within about 2 atomic percent of 1:1:1 (A-01). A bulk transition near 2.2 K is seen in susceptibility and heat capacity and is suppressed by field (A-02); the heat-capacity anomaly is broadened at 3 T and gone at 5 T, so at 2 K the sample is outside the antiferromagnetic state above about 2 to 3 T (A-06). A broad heat-capacity hump near 8 K is reasonably read as a crystal-field Schottky anomaly (A-05). The 2 K magnetization, about 5.7 mu_B at 7 T and still rising, is well below the 10 mu_B saturation moment of Dy3+ (the narrow form of A-04).
- **Transport.** The magnetoresistance curves are described correctly (B-02). Negative magnetoresistance of the same order occurs in transverse and longitudinal geometries above 2.5 K, larger in the transverse one, so a dominant chiral-anomaly origin is unlikely (B-03). The Hall resistivity is strongly nonlinear and changes sign below about 50 K (C-01); with a purely ordinary Hall effect this needs more than one conduction channel, and the high-field slope fixes a net carrier density near 1.5 x 10^18 cm^-3 (narrow forms of C-02 and C-04). The resistivity rises on cooling by a factor of 1.8 between 300 K and about 35 K and falls below (narrow form of B-01).
- **Angular magnetoresistance.** The four-fold component reverses between 3 and 5 T at 2 K, visibly in the raw scans (D-03). At 4 K the dependence changes from two-fold-dominated up to 4 T to four-fold-dominated above (D-06). Components with 180 and 90 degree periods are present in the data and Eq. (2) follows the main shape (narrow forms of D-02 and D-04); a field scale near 4 T recurs in the magnetoresistance, the angular data and the heat capacity (narrow form of D-05).
- **Optics.** No clear linear-in-frequency conductivity appears between 130 cm^-1 and 18000 cm^-1 (E-03). A far-infrared plasma edge and a Drude response whose weight grows on cooling are seen, and the dc conductivity derived from them has the sign and the minimum near 35 K of the transport trend (narrow forms of E-01 and E-02). The carrier density is low, of order 10^18 cm^-3 (narrow form of E-08).
- **Calculations.** The calculated bands of the ferromagnetic phase differ from the non-magnetic ones and depend on the magnetization direction by tens of meV (F-03); the calculations place DyPtSb near the boundary between trivial and inverted order, and the outcome depends on functional, lattice parameter and magnetization (F-07). The non-magnetic MBJGGA run gives a 27 meV gap with trivial order (narrow form of F-01).
- **Methods that serve the claims well.** The raw angular scans are shown beside their fits (Fig. S4(a), (b)), which is what allows D-03, D-04 and D-07 to be checked. Eq. (3) is applied consistently and reproduces the quoted 133 S cm^-1. The paper shows its own calculated sensitivity to functional, lattice parameter and magnetic state, hedges several statements ("suggests", "can be attributed", "clear"), and states that following the Fermi surface in field is beyond the scope of the calculations. The symmetrization of the magnetoresistance and the antisymmetrization of the Hall data are stated.

## 3. Main problems

### 3.1 Critical

None. No claim was graded Critical: no headline claim was found not to stand in every form. Of the 11 headline claims, 4 are established and 7 are established in part (section 9). The one claim of the abstract that is contradicted by the paper's own figure, the sign change of the two-fold angular component (D-07), is graded Major because the abstract's sentence stands in a narrower form carried by D-03.

### 3.2 Major

#### 3.2.1 The field-induced change of electronic structure is inferred, not shown

Claims: G-01, G-03 (Partially Supported); G-02, B-04, C-05, F-04 (Unsupported); D-05 (Partially Supported). All are Major.

What is wrong. The abstract and Sec. V read a set of features near 4 T as a field-induced modification of the electronic structure. The features are the minimum of the 2 K transverse magnetoresistance near 4.5 T, the minimum of the longitudinal one near 2.5 T, and the reversal of the four-fold angular term near 4 T. The angular scans are magnetoresistance at fixed angles, and the minima of rho(0 degrees) and rho(90 degrees) at 4 T are the transverse-MR minimum seen again, so they are not two independent measurements (D-05). The heat capacity shows that at 2 K the antiferromagnetic anomaly is already gone at 3 to 5 T, so the "AFM state" of Sec. III.B is not the state at 4 T; the same upturn is seen above T_N. Orbital magnetoresistance of multiband carriers (of order 10% at 9 T for the mobility implied by the measured conductivity, `07_verification.md` section 2) added to a saturating spin-disorder term gives a minimum and an upturn without any change of the bands, and nothing in the paper separates the two. The two papers cited for a Fermi-surface change raise it only as an untested possibility [C-008] or as a likely extra term beside magnetic scattering at metamagnetic transitions [C-009]. The Hall-fit evidence is a change of fitted model between 2 K and 4 K on similar data (C-05), and the calculations are for a ferromagnetic state with no Fermi surface or conductivity (F-04). G-02 then states as shown ("show that ... governed by") what Sec. III.B hedged ("likely").

Evidence. Fig. 1(d) inset; Fig. 2(b), (c); Fig. S3(a), (b); Fig. S4(a), (c); Sec. V; C-008, C-009 (arXiv full texts).

What would resolve it. A probe of the electronic structure at 2 K across 3 to 5 T (quantum oscillations, photoemission or optics in field), or Hall data against magnetization with an analysis that removes the magnetic term using curves above T_N or a non-magnetic analogue such as LuPtSb.

#### 3.2.2 The multiband Hall analysis does not agree with the paper's own resistivity and magnetoresistance

Claims: C-04 (Contradicted); C-02, C-03 (Partially Supported); C-05 (Unsupported). All are Major.

What is wrong. The listed 2 K parameters (n_h1 = 1.3, n_h2 = 1.16, n_e = 0.918 x 10^18 cm^-3; mu_h1 = 691, mu_h2 = 3873, mu_e = 4571 cm^2 V^-1 s^-1) give a zero-field conductivity of 1536 S cm^-1, a resistivity of 0.65 mOhm cm, against about 4.5 mOhm cm measured (a factor 6.9), and a magnetoresistance of about +520% at 9 T against -3.7% measured (the second comparison is secondary: a negative magnetic term would offset part of the orbital one). The 2 K and 4 K sigma_xy curves are similar (at most 22% of the 9 T value apart, near 3 T; my digitization), yet the electron density changes about twelvefold between the two fits. Only sigma_xy is fitted, with no uncertainties and no model-selection test; a magnetization-related Hall term is not considered, although the low-field dip lies near the 0.8 T metamagnetic field and persists above T_N. The data do show nonlinearity and a net density near 1.5 x 10^18 cm^-3; the individual pockets are not determined.

Evidence. Sec. S3 and Fig. S3; Fig. 2(a), (b), (d); Fig. 1(c); recomputation in `07_verification.md`; C-016 and C-021 (abstract level) for the standard practice.

What would resolve it. A joint fit of rho_xx and rho_xy at 2 and 4 K with uncertainties and a model-selection statistic, a mobility-spectrum analysis, and Hall data against magnetization on the same crystal.

#### 3.2.3 Angular magnetoresistance: geometry, symmetry and an unsupported sign change

Claims: D-01 (Unsupported); D-02 (Partially Supported); D-07 (Contradicted). All are Major.

What is wrong. The current direction and rotation plane are given in four ways: I along [010] with B in (010), perpendicular to I (text); B in (001), which contains [010] (Fig. 3 caption); I along [100] with B in (100) (supplement list); I along [100] with B in (010), which contains I (Fig. S5). For the stated configuration, current along a cube axis and B perpendicular to it in a cubic F-43m crystal, only 4n harmonics are allowed (the argument is in `07_verification.md`), yet rho(90 degrees) exceeds rho(0 degrees) by 0.17 to 0.43 mOhm cm at every field in Fig. S4(a). A two-fold term therefore points to a tilt of the rotation plane, a current direction off the cube axis, current inhomogeneity or strain, none of which is excluded (no alignment accuracy, second crystal or repeat is given); a tilt alone would need a large angle (D-02). The statement that both components change sign near 4 T is not in the figure: C_2 stays between -0.085 and -0.144 mOhm cm at all fields, and the dashed zero line of Fig. S4(c) belongs to the C_4 axis, so the panel can be misread. The fits miss detail at 5 to 9 T (D-04).

Evidence. Sec. III.C; Fig. 3; Fig. S4(a), (c); Fig. S5; C-019 (abstract level; the symmetry argument is my own).

What would resolve it. One consistent geometry statement with the alignment accuracy and offset angle, a repeat on a second Laue-aligned crystal, and the fitted phases and residuals in a table.

#### 3.2.4 "Semiconductor-like" resistivity

Claim: B-01 (Partially Supported, headline, Major).

What is wrong. The resistivity rises on cooling only between 300 K and about 35 K, by a factor 1.8, and falls below; its 2 K value equals its 300 K value. An activated fit to the 300 K and 35 K readings gives about 2 meV (a gap of about 4 meV, my arithmetic), against the paper's calculated 27 meV, which would give a ratio near 50. The optical Drude weight grows on cooling (Fig. 5(b)), so the rise is not carrier freeze-out. The text itself ascribes the maximum to metallic transport from small pockets plus crystal-field scattering, and the cited HoPdBi paper resolves a similar maximum into parallel metallic and activated channels [C-011]. The abstract states the label without the temperature range.

Evidence. Fig. 2(a); Fig. 5(b); Sec. III.B; C-011.

What would resolve it. An Arrhenius analysis of the rising branch on several crystals, with the Hall density of the same crystals.

#### 3.2.5 Optical and transport conductivities agree in trend, not in size

Claims: E-01, E-02 (Partially Supported, Major).

What is wrong. The conductivity from the Drude parameters and Eq. (3) agrees in sign and in the position of the minimum near 35 K with the transport value, but the change between 35 K and 295 K is 26% in the optical data and 85% in transport, and the two differ by 11% at 5 K and 26% at 295 K; the paper says the trend is "more pronounced in the transport data". A single Drude term is used although the Hall data indicate at least two carrier types; the scattering rate (262 cm^-1 at 5 K) is twice the lowest measured frequency (130 cm^-1); only the screened plasma frequency carries an uncertainty; the rise of the scattering rate on cooling is unexplained.

Evidence. Fig. 4; Fig. 5(a), (b); Sec. III.D; recomputation in `07_verification.md`; C-020 (abstract level).

What would resolve it. The fit parameters with uncertainties, the extrapolations used, and an optical and transport comparison on the same crystal.

#### 3.2.6 The calculations do not fix the gap or connect to the measurements

Claims: F-01 (Partially Supported); F-04 (Unsupported). Both Major.

What is wrong. The gap is 27 meV (non-magnetic MBJGGA, trivial order), zero with inverted order (GGA), 0.25 eV for a 1% smaller lattice, and 15 meV with partial inversion (ferromagnetic MBJGGA+U). The lattice parameter is not stated and no experimental value is given, so which structure corresponds to the crystal is unknown; the antiferromagnetic state is not calculated. A 27 meV gap does not provide electrons and holes of order 10^18 cm^-3 at 2 K. The cited source confirms the strong functional dependence [C-010]. No Fermi surface, velocity or conductivity is calculated, so "can account for the observed transport anisotropy" (F-04) is not shown.

Evidence. Figs. 6, 7, S7; Sec. IV; C-010 (arXiv full text); C-014 could not be opened.

What would resolve it. The experimental lattice parameter and the calculation repeated at it, an antiferromagnetic run, and a calculated Fermi surface, magnetoresistance tensor and optical conductivity for comparison with the data.

## 4. Minor and cosmetic points

- A-03 (Contradicted, Minor): the line plotted in Fig. 1(b) gives about 9.7 mu_B and -12 K; the quoted 10.41 mu_B and -14 K are not reproduced from it (data about 15% above the quoted law; my digitization).
- A-04: the roughly 6 mu_B magnetization is compared with 10.48 mu_B, an effective paramagnetic moment; the saturation moment is 10 mu_B.
- B-05 (Unsupported, Minor): the weak-antilocalization fit has four points for two parameters, a two-dimensional form for a bulk crystal, a prefactor near 10^6 and no uncertainties [C-018, abstract level].
- D-04: Eq. (2) misses the plateau and notch at 2 K and 5 to 9 T by up to 0.2 mOhm cm; the amplitudes are defined as relative changes in Eq. (2) and plotted in mOhm cm.
- E-04: an absent linear conductivity does not show absent band crossings when the chemical potential puts the onset at or above the range searched.
- E-05 (Contradicted, Minor): the plasma frequencies are about 5 (unscreened) and 8 to 9 (screened) times those of GdPtBi in the cited source [C-001], not "slightly larger".
- E-06, E-07, E-08: the T^2 Drude-weight support is partly mis-aimed ([52] reports a T^2 scattering rate); the plasma-frequency trend does not exclude a doped Dirac pocket; narrow-gap semiconductor and semimetal are not distinguished.
- E-09 (Cannot Evaluate): the support from [53] and [54] could not be read.
- F-02: the LuPtSb parallel is unchecked, and [62] lists LuPtSb among topological candidates under MBJLDA [C-010].
- F-05, F-06 (Contradicted, Minor), G-04: the DOS comparison is qualitative; the 2.4 eV band labelled E_gap in Fig. S6 is not the gap (the paper's calculated gap is 27 meV); the platform statement is an opinion.
- Form and labelling: "450 K" in Sec. III.B for 4 to 50 K; "three Lorentz oscillators" in the text and four labelled in the figure; the Fig. 4 legend lists 200 K twice; the Fig. 2 caption lists panels (a) to (c) but (d) is cited; the Fig. S2 axis unit is given as ohm per metre; Figs. S5 and S6 are not cited in the text; the supplement index lists Fermi surfaces for Sec. S6, which shows GGA band structures; crystal surface given as (001) in Sec. II.A and (100) in Fig. S1.
- Reference list: [11] and [32] give venues that differ from their DOI records (Z. Phys. B; Communications Physics) [C-022, C-023, record level]; [19] has a garbled author name in the text layer; [55] is a textbook cited without publisher, edition or page, with a journal volume number [C-015]; [45] and [47] are cited for phonons of compounds "such as GdPtBi" but by title concern MeNiSn and NiTiSn [C-024, C-025, titles only].

## 5. Concerns raised at intake

Not applicable: this was a standard review and no concerns were given.

## 6. References

Opened and found to support their use: [51] (a T^2 Drude weight in a Cd3As2 film), [56], [57], [58], [59] (near-neutral scaling of density and Drude weight in Dirac and Weyl systems) and [62] (strong dependence of half-Heusler band order on the functional). Opened and found to support in part: [6] (HoPdBi: a Schottky anomaly isolated with a non-magnetic reference, a resistivity maximum described by parallel metallic and activated channels, weak antilocalization; no optical data, so "similar behavior" in E-02 can mean only the resistivity maximum); [43] and [44] (a Fermi-surface change is raised as an untested possibility, and as a likely extra term beside magnetic scattering at metamagnetic transitions); [46] (supports the linear conductivity of GdPtBi and the contrast drawn, not the statement that the plasma frequencies are of the same order); [52] (arXiv version: a weak decrease of the plasma frequency on cooling and a T^2 law for the Drude width, not for the weight). Not readable beyond the record, and therefore unverified: [16], [53], [54]; [55] is an incompletely cited textbook. Sixty-two of the 63 DOI records of the paper's reference list matched their reference text; [55] did not. Work the paper does not cite and that bears on it: dos Reis et al. on current jetting [C-017], Lu and Shen on weak antilocalization in three dimensions [C-018], Limmer et al. on angle-dependent magnetotransport of cubic crystals [C-019] (all abstract level).

## 7. Methods

Ten topics were reviewed (`05_methods.md`). Sound or partly sound: the growth route is fully given and the composition is near nominal (Topic 1); the ordering is seen in two thermodynamic probes and the field dependence of the heat capacity is useful (Topic 2); the magnetoresistance is shown in two geometries and the observation excluding a chiral-anomaly origin is robust (Topic 3); the nonlinear Hall resistivity and the net density are clear in the raw data (Topic 4); raw angular scans are shown and the four-fold reversal is visible in them (Topic 6); the reflectivity reference method is standard and Eq. (3) is applied consistently (Topic 7); the calculations show their own sensitivity openly (Topic 8). Gaps: no lattice parameter, composition spread or sample count (Topic 1); the Curie-Weiss numbers do not follow from the plotted line and no non-magnetic reference is subtracted (Topic 2); no jetting check and no separation of orbital and magnetic magnetoresistance (Topic 3); fitted Hall parameters that disagree with the resistivity and no model selection (Topic 4); an under-constrained weak-antilocalization fit (Topic 5); inconsistent geometry and a symmetry-forbidden harmonic (Topic 6); undescribed extrapolations and almost no uncertainties (Topic 7); no calculation of the measured quantities (Topic 8); quantities that disagree between techniques (Topic 9); no uncertainties, sample count or data availability statement (Topic 10). The checklist close-out answers all 30 items: 1 complies, 27 depart (P-29 in part), 2 cannot be told from the paper.

## 8. What would settle the open questions

In order of how much each would settle; the first and third would resolve the findings of 3.2.1 and 3.2.3, which carry the most weight.

1. A probe of the electronic structure in field at 2 K across 3 to 5 T (quantum oscillations, photoemission or optics), or Hall data against magnetization on the same crystal with the magnetic term removed (G-01, G-02, B-04, C-05, D-05).
2. A joint fit of rho_xx and rho_xy with uncertainties, a mobility spectrum and a Hall-against-magnetization analysis (C-02 to C-05).
3. A repeat of the angular scans on a second Laue-aligned crystal with one consistent geometry, the alignment accuracy, the fitted phases and residuals, and the allowed-harmonics analysis (D-01, D-02, D-07).
4. An Arrhenius analysis of the resistivity on several crystals, and the optical fit parameters with uncertainties and a same-crystal comparison with transport (B-01, E-01, E-02).
5. The experimental lattice parameter, calculations at it including the antiferromagnetic state, and a calculated Fermi surface, magnetoresistance tensor and optical conductivity (F-01, F-04, F-05).
6. Disclosures and corrections: the number and identity of crystals, uncertainties on quoted quantities, a data availability statement, the Curie-Weiss numbers, the text and figure on the sign change of C_2, the E_gap label (A-03, D-07, F-06).

## 9. Assessment of the headline claims

Eleven claims are marked headline. Counts of verdicts over all 43 claims: Supported 12, Partially Supported 18, Unsupported 7, Contradicted 5, Cannot Evaluate 1.

| Headline claim | Assessment |
|---|---|
| A-02: a half-Heusler antiferromagnet that orders at 2.2 K | established |
| B-01: the electrical resistivity exhibits semiconductor-like behavior | established in part (rise on cooling only between 300 K and about 35 K; metallic-like below) |
| C-02: Hall response indicates multiband transport with hole and electron pockets | established in part (more than one channel; the pocket parameters are not reliable) |
| D-02: angular magnetoresistance has two-fold and four-fold components | established in part (both periodicities are in the data; the two-fold term is symmetry-forbidden for the stated geometry and its origin is not shown) |
| D-03: the four-fold contribution reverses sign around 4 T (the abstract also says the two-fold one does, D-07, contradicted by Fig. S4(c)) | established |
| E-01: temperature-dependent plasma edge and Drude response consistent with transport | established in part (same trend and minimum, not the same size) |
| E-03: no clear linear-in-frequency optical conductivity | established |
| F-01: calculations reveal a narrow-gap semiconductor | established in part (a 27 meV gap in one calculation; zero gap or inversion in others) |
| F-03: anisotropy of valence bands and strong sensitivity to magnetic polarization | established (as a statement about the calculations) |
| G-01: field-induced modification of the electronic structure near the AFM to spin-polarized crossover | established in part (features coincide with the crossover; a change of electronic structure is not shown) |
| G-03: a multi-band low-carrier antiferromagnet whose transport is closely tied to its electronic structure | established in part (the first half; the close tie is not shown) |

No recommendation in a journal's terms was requested.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Composition close to nominal | 1 | Supported | none | Medium |
| A-02 | Antiferromagnet ordering at 2.2 K | 1 | Supported | none | Medium |
| A-03 | Curie-Weiss parameters 10.41 mu_B, -14 K | 1 | Contradicted | Minor | Medium |
| A-04 | Moment below free-ion value, strong CEF influence | 1 | Partially Supported | Minor | Medium |
| A-05 | Schottky anomaly near 8 K | 1 | Supported | none | Medium |
| A-06 | AFM state suppressed above about 3 T | 1 | Supported | none | Medium |
| B-01 | Resistivity 'semiconductor-like' | 2 | Partially Supported | Major | Medium |
| B-02 | Magnetoresistance observations | 1 | Supported | none | Medium |
| B-03 | Chiral anomaly unlikely as origin of negative MR | 1 | Supported | none | Medium |
| B-04 | High-field MR upturn taken as Fermi-surface modification | 2 | Unsupported | Major | Medium |
| B-05 | Low-field cusp attributed to weak antilocalization | 1 | Unsupported | Minor | Medium |
| C-01 | Nonlinear Hall resistivity | 1 | Supported | none | High |
| C-02 | Nonlinear Hall response indicates multiband transport | 2 | Partially Supported | Major | Medium |
| C-03 | Three bands at 2 K, two bands at 4 to 50 K | 2 | Partially Supported | Major | Medium |
| C-04 | Fitted densities and mobilities at 2 K | 2 | Contradicted | Major | High |
| C-05 | Hall evolution corroborates Fermi-surface reconstruction | 2 | Unsupported | Major | Medium |
| D-01 | Angular MR geometry | 1 | Unsupported | Major | Medium |
| D-02 | Two-fold and four-fold components | 2 | Partially Supported | Major | Medium |
| D-03 | Four-fold component changes sign near 4 T at 2 K | 2 | Supported | none | Medium |
| D-04 | Eq. (2) reproduces the data reasonably well | 1 | Partially Supported | Minor | Medium |
| D-05 | Same 4 T scale in MR and angular MR | 2 | Partially Supported | Major | Medium |
| D-06 | 4 K angular dependence | 1 | Supported | none | Medium |
| D-07 | Two-fold component changes sign near 4 T at 2 K | 2 | Contradicted | Major | High |
| E-01 | Plasma edge and Drude response consistent with transport | 2 | Partially Supported | Major | Medium |
| E-02 | omega_p and gamma account for sigma_dc(T) | 2 | Partially Supported | Major | Medium |
| E-03 | No clear linear-in-frequency conductivity | 2 | Supported | none | Medium |
| E-04 | No triple points because no linear conductivity | 2 | Unsupported | Minor | Medium |
| E-05 | Plasma frequencies 'slightly larger' than GdPtBi | 1 | Contradicted | Minor | Medium |
| E-06 | Drude weight proportional to T^2 (citations) | 1 | Partially Supported | Minor | High |
| E-07 | Argument against a dominant massless-Dirac contribution | 2 | Partially Supported | Minor | Medium |
| E-08 | Low-carrier, narrow-gap semimetal or semiconductor-like state | 2 | Partially Supported | Minor | Medium |
| E-09 | Consistent with calculated optics of Li- and Sb-based half-Heuslers | 1 | Cannot Evaluate | Minor | Low |
| F-01 | Calculations reveal a narrow-gap semiconductor | 2 | Partially Supported | Major | Medium |
| F-02 | Trivial band order, similar to LuPtSb | 1 | Partially Supported | Minor | Low |
| F-03 | Valence-band anisotropy and sensitivity to polarization | 2 | Supported | none | Medium |
| F-04 | Band anisotropy can account for transport anisotropy | 2 | Unsupported | Major | Medium |
| F-05 | Calculated DOS consistent with optical conductivity | 1 | Partially Supported | Minor | Medium |
| F-06 | 2.4 eV band as the energy gap | 1 | Contradicted | Minor | High |
| F-07 | Close to the trivial/inverted boundary | 2 | Supported | none | Medium |
| G-01 | Field-induced modification of the electronic structure | 2 | Partially Supported | Major | Medium |
| G-02 | Transport governed by multiband conduction and field-induced evolution | 2 | Unsupported | Major | Medium |
| G-03 | Multi-band low-carrier antiferromagnet tied to electronic structure | 2 | Partially Supported | Major | Medium |
| G-04 | Sb-based half-Heuslers as a platform | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [46] Hütt et al., Phys. Rev. Lett. 121, 176601 (2018), arXiv version | full text | confirmed |
| C-002 | [52] Xu et al., Phys. Rev. B 93, 121110 (2016), arXiv v1 | full text | confirmed |
| C-003 | [51] Chorsi et al., Adv. Opt. Mater. (2020), arXiv version | full text | confirmed |
| C-004 | [56] Liu et al., Phys. Rev. B 96, 235412 (2017), arXiv version | full text | confirmed |
| C-005 | [57] Ashby and Carbotte, Phys. Rev. B 89, 245121 (2014), arXiv version | full text | confirmed |
| C-006 | [58] Tabert and Carbotte, Phys. Rev. B 93, 085442 (2016), arXiv version | full text | confirmed |
| C-007 | [59] Tabert, Carbotte and Nicol, Phys. Rev. B 93, 085426 (2016), arXiv version | full text | confirmed |
| C-008 | [43] Dhital et al., Phys. Rev. B 107, 224414 (2023), arXiv version | full text | confirmed |
| C-009 | [44] Malick et al., Phys. Rev. B 110, 165149 (2024), arXiv version | full text | confirmed |
| C-010 | [62] Feng et al., Phys. Rev. B 82, 235121 (2010), arXiv version | full text | confirmed |
| C-011 | [6] Pavlosiuk et al., Sci. Rep. 6, 18797 (2016), publisher full text | full text | confirmed |
| C-012 | [53] Joshi et al., Heliyon 5, e01155 (2019) | record only | unverified |
| C-013 | [54] Mansur et al., RSC Adv. 15, 38562 (2025) | record only | unverified |
| C-014 | [16] Al-Sawai et al., Phys. Rev. B 82, 125208 (2010) | record only | unverified |
| C-015 | [55] Fox, Optical Properties of Solids (reference incomplete; DOI record does not match) | record only | unverified |
| C-016 | Nagaosa et al., Rev. Mod. Phys. 82, 1539 (2010) (benchmark for P-23) | abstract | confirmed |
| C-017 | dos Reis et al., New J. Phys. 18, 085006 (2016) (benchmark for P-24) | abstract | confirmed |
| C-018 | Lu and Shen, Phys. Rev. B 92, 035203 (2015) (benchmark for P-25) | abstract | confirmed |
| C-019 | Limmer et al., Phys. Rev. B 74, 205205 (2006) (benchmark for P-26) | abstract | confirmed |
| C-020 | Kuzmenko, Rev. Sci. Instrum. 76, 083108 (2005), ref. [37] of the paper (benchmark for P-27) | abstract | confirmed |
| C-021 | Chrastina, Hague and Leadley, J. Appl. Phys. 94, 6583 (2003) (benchmark for P-22) | abstract | confirmed |
| C-022 | [11] Aliev et al. (1990), reference-list record check | record only | unverified |
| C-023 | [32] Zhu et al. (2023), reference-list record check | record only | unverified |
| C-024 | [45] Popović et al., Solid State Commun. 74, 829 (1990), title only | record only | unverified |
| C-025 | [47] Hermet et al., RSC Adv. 3, 22176 (2013), title only | record only | unverified |

## Appendix C: Limits of this review

- One agent did all the work; no sub-agent tool was available, so Phase 7 was not done in a fresh context (`07_verification.md`).
- The review is of arXiv v1. A journal version exists and was not read; differences between the two are not assessed.
- Not reachable beyond bibliographic records: [16], [53], [54] (publisher and repository hosts refused the connection from this environment). [55] is an incomplete textbook reference that was not resolved. [11], [32], [45], [47] were checked only at record or title level. These are unverified and the statements that rest on them (E-09, F-02, parts of E-02 and E-08) are marked as such.
- Ten opened sources ([43], [44], [46], [51], [52], [56] to [59], [62]) were read as arXiv preprints, not as the published articles. The six benchmark sources of the ad hoc checklist items were read at abstract level only (C-016 to C-021), so what rests on them carries Medium confidence at most.
- No raw data are available and the paper has no data availability statement. Values marked as my digitization or my reading (the Curie-Weiss line, resistivity values, C_2 and C_4, the figures behind sigma_dc, S3(f) and the optical parameters) were read from figure pages by eye or by pixel analysis and carry reading errors of a few per cent; they are listed with their calculations in `07_verification.md`.
- The antiferromagnetic structure, the crystal-field level scheme and the lattice parameter are not given in the paper and could not be checked. The review did not repeat the density-functional calculations or the paper's fits; recomputations use the paper's quoted parameters.
- Verdicts of Contradicted rest on the paper's own figures and text (A-03, C-04, D-07, F-06) or on an opened source and the paper (E-05); none rests on an unverified source.
- The run was interrupted by a usage limit after the reference reading and was resumed; the reasoning of the earlier part was carried by the files of the output and work folders (`07_verification.md`).
- The tool version given in the run brief (2.1.346) differs from the one the tool printed (2.1.347).
