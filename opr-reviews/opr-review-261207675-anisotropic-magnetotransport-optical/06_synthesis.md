# Review of "Anisotropic magnetotransport and optical response of the multiband low-carrier antiferromagnet DyPtSb"

| | |
|---|---|
| Paper | arXiv:2612.07675, version v1 (4 Dec 2026); the arXiv page links a published version, Phys. Rev. B 114, 154412 (2026), doi:10.1103/lqnh-7d73, which was not reviewed |
| Notices on the paper | none found (arXiv page and Crossref record checked on 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports magnetization, heat capacity, resistivity, magnetoresistance (MR), Hall effect, angle-dependent MR (AMR) and infrared reflectivity on single crystals of the half-Heusler DyPtSb, with DFT band structures, and concludes that DyPtSb is a multiband low-carrier antiferromagnet whose transport is governed by a field-induced change of its electronic structure near 4 T. The measurements themselves are mostly well presented and the descriptive results hold: antiferromagnetic order at 2.2 K, a low carrier density of order 10¹⁸ cm⁻³, a strongly nonlinear Hall effect, MR and AMR that change character near 3-4 T at 2 K, a small Drude response whose plasma frequency rises on cooling, and no linear-in-frequency optical conductivity. The interpretive chain does not hold as written. The abstract's statement that both AMR components change sign near 4 T is contradicted by the paper's own Fig. S4(c), where only the four-fold component does. The two-fold component is forbidden by cubic symmetry in the stated geometry and dominates even above T_N, so it is extrinsic or unexplained. The 4 T MR feature appears equally at 4 K, above T_N. The Hall nonlinearity is not separated from an anomalous Hall contribution of the Dy magnetization. The single most important reason the conclusion is not established is that no measurement distinguishes a field-induced band change from ordinary field-dependent magnetic scattering together with orbital MR.

**In plain language.** The authors made crystals of a magnetic compound and measured how it conducts electricity and reflects infrared light, especially in magnetic fields. The basic facts they report, such as the temperature at which the magnetism orders and the very small number of charge carriers, are well supported. Their main interpretation, that a magnetic field of about 4 tesla reshapes the material's electronic energy bands, is not shown: some of the evidence is misdescribed, part of the angular signal cannot come from the crystal itself, and simpler explanations were not tested. Their computer calculations show the material is close to a borderline between ordinary and "topological" electronic states, but that conclusion depends on calculation choices.

## 2. What the paper establishes

- **Magnetic order and thermodynamics.** Antiferromagnetic order at T_N ≈ 2.2 K from a χ cusp and a bulk λ anomaly in C(T), suppressed by about 3 T (A-03, A-07, A-09); a field-induced transition near 0.8 T at 2 K (A-05); composition close to 1:1:1 and oriented single crystals (A-01, A-02). The effective moment (10.41 μB) is consistent with Dy³⁺ (A-04, with a corrected reference value).
- **Transport phenomenology.** ρ(T) rises on cooling to a maximum near 30-40 K and then falls (B-01); MR at 2-4 K has a positive low-field peak, a negative region and an upturn above about 4 T (B-03, B-04); negative MR appears in both transverse and longitudinal geometries, which makes a chiral-anomaly origin unlikely (B-06); the Hall resistivity is strongly nonlinear at low temperature and its high-field slope gives an apparent carrier density of order 10¹⁸ cm⁻³ (B-08; recomputed in B-09). MR and Hall data were properly symmetrized and antisymmetrized.
- **AMR phenomenology.** Two-fold and four-fold components are present (C-02); at 2 K the four-fold component changes sign near 4 T, and at 4 K it does not (C-04, C-05).
- **Optics.** A far-infrared plasma edge (D-01) whose screened plasma frequency rises from about 230 to 278 cm⁻¹ on cooling, opposite to GdPtBi (D-02, D-05; confirmed against [46]); a Drude-derived σ_dc that follows the transport trend (D-04); no linear-in-frequency σ1 at low energy, in contrast with GdPtBi and TaAs (D-07). The use of a gold coating on the sample as reference and of Tanner's x-ray-function extrapolation is good practice (Topic 5).
- **Calculations.** As computed: MBJGGA gives a 27 meV trivial gap, GGA an inverted zero-gap state, 1 % compression a 0.25 eV gap, the FM phase partial inversion, and the bands depend on magnetization direction (E-02 to E-05). Reporting two functionals and a lattice-parameter variation makes the sensitivity of the band order transparent.

## 3. Main problems

### 3.1 Critical

Four headline conclusions do not stand as written. For each, what remains is a description of the data with the interpretation removed, not a narrower form of the same claim.

**K1. The abstract misstates the AMR result (C-09, Contradicted).** The abstract and Sec. III.C say both the two-fold (C2) and four-fold (C4) components change sign near 4 T at 2 K. Fig. S4(c), cited for this, shows C2 negative at every field (about −0.085 to −0.145 mΩ cm on an axis with no zero), and the polar plots in Fig. 3(b)-(g) keep their larger lobe at θ = 90° throughout. Sec. IV mentions only the four-fold sign reversal. Only C4 changes sign (C-04, Supported). Resolve: correct the abstract and text, and tabulate C2, C4 with uncertainties and the treatment of the phases ϕ2, ϕ4.

**K2. The "characteristic field near 4 T" is not shown to be an electronic-structure scale, nor an AFM-state feature (C-06, C-07, C-08; with B-07, Major).** The MR minimum and upturn near 4 T occur at 4 K as well as 2 K (Fig. 2(b)), and the AFM state at 2 K is already suppressed above about 3 T (Fig. 1(d) inset), contrary to Sec. V's "near 4 T in the AFM state". At 4 K the MR minimum is present but C4 does not change sign, so the coincidence between MR and AMR holds at one temperature only. The upturn has an ordinary explanation (negative spin-disorder MR saturating as the Dy moments polarize, leaving positive orbital MR), which the paper calls "unexpected" but does not test; the minimum moves to higher field with temperature, as paramagnetic polarization would. No band-structure quantity is measured as a function of field. Resolve: fit MR(B,T) with a magnetization-driven term plus an orbital term fixed by the Hall mobilities; quantum oscillations or constrained Hall densities across 3-5 T.

**K3. Multiband carriers with electron and hole pockets are not established from the Hall data (B-09; with B-12, Major, and B-10, B-11).** The Hall analysis fits σ_xy alone with an ordinary multiband form and no anomalous term, in a compound whose magnetization is large and nonlinear in the same field range and whose relatives (DyPtBi, DyPdBi, cited by the paper) show large anomalous Hall effects. An anomalous term of opposite sign to the ordinary one reproduces the observed negative-then-positive ρ_xy. The 2 K three-band parameters imply ρ ≈ 0.65 mΩ cm, against the measured ≈ 4.3 mΩ cm (B-11, Contradicted). The switch from three to two bands between 2 and 4 K, for σ_xy curves of nearly the same shape, is offered as evidence of reconstruction without residuals, uncertainties or a model-comparison test (B-12). Resolve: fit ρ_xy = R_0B + R_sM(B) with the measured M(B), then fit σ_xx and σ_xy together.

**K4. The overall conclusion does not follow from its inputs (F-02; with F-01, Major, and F-04, Minor).** "These observations show that the transport properties ... are governed by the combined influence of multiband conduction and magnetic-field-induced evolution of the electronic states" rests on K2, K3 and E-06 (M1 below). The descriptive statement (a low-carrier antiferromagnet whose MR and AMR change character near 3-4 T) stands, and F-01 stands in that narrower form; the generalization to Sb-based half-Heuslers as a class (F-04) rests on one compound and calculations. Resolve: as for K2 and K3.

### 3.2 Major

**M1. The two-fold AMR component cannot be intrinsic in the stated geometry, and the calculations cannot explain it (E-06; bears on C-06).** With I ∥ [010] and B in the (010) plane, B ∥ [001] and B ∥ [100] are equivalent under the cubic point group (with Onsager's relation), so an ideal crystal gives a 90°-periodic ρ(θ). The two-fold component nevertheless dominates at 4 K, above T_N (Fig. S4(b),(d)). It must come from sample shape and demagnetizing field (μ0M ≈ 1 T here), current distribution, misorientation or strain, none of which is discussed, and sample dimensions are not given. The magnetization-direction dependence of the bands (Fig. 7) can at most contribute to the four-fold part, and no transport quantity was computed. Resolve: AMR on a second crystal of different shape, a control well above T_N, and a calculated AMR.

**M2. The calculated band order is not anchored to the real compound (E-01, F-03).** The abstract states that calculations "revealed that the compound is a narrow-gap semiconductor", but the result flips with the functional (GGA: inverted, zero gap) and changes tenfold with a 1 % lattice change, and the lattice parameter used (GGA-optimized) is neither given nor compared with experiment; no experimental lattice parameter is reported. "Close to the boundary between trivial and inverted" is a fair summary of the calculations, but no measurement tests it.

**M3. The anti-Dirac argument is weaker than presented (D-10).** The absence of linear σ1 does not exclude crossings away from E_F (Pauli blocking at n ~ 10¹⁸ cm⁻³; D-08). The T² Drude-weight law holds only for E_F at the node, and one of its two cited experimental sources ([52], TaAs) reports T² for the scattering rate, not the Drude weight (D-09). Multiband Hall response does not discriminate. The paper's own hedge ("Dirac-like contributions cannot be excluded") is appropriate; "argue against" should be read as "no evidence for".

## 4. Minor and cosmetic points

- A-04, A-06: the free-ion values are mis-stated. g_J√(J(J+1)) for Dy³⁺ is 10.65 μB, not 10.48 μB, and the 7 T magnetization should be compared with g_J J = 10 μB; M is not saturated at 7 T.
- A-08: the Schottky attribution is untested; no lattice subtraction or CEF fit (as done in [6]), and short-range correlations (|θ_P|/T_N ≈ 6) are not excluded.
- B-02: the stated mechanism of ρ(T) (thermally activated carriers) conflicts with the optical ω_p rising on cooling; the high-temperature rise appears to be scattering-driven.
- B-05: weak antilocalization is not shown; the HLN prefactor α ~ 10⁶ and a 2D formula applied to bulk conductivity, with classical orbital MR not excluded.
- B-04 / Q-6: LMR at 2 K (+27 % at 9 T) and at 2.5 K (−7 %) differ sharply; temperature stability is not discussed.
- C-01: the Fig. 3 caption ("(001) plane") and the SI figure list ("I ∥ [100], B in (100) plane") contradict the text and schematic.
- C-03: Eq. (2) misses sharp higher-harmonic structure at 2 K, 5-9 T; C2, C4 are plotted in mΩ cm although Eq. (2) is for Δρ/ρ0.
- D-06: [6] (HoPdBi) has no optical data; the "similar behavior" concerns ρ(T) only. The scattering rate increasing on cooling is not explained.
- D-09: [52] is cited for a T² Drude weight it does not report.
- D-11: Fig. S6 shows σ1 beyond the measured range (to 25000 cm⁻¹ against 18000 cm⁻¹) and calls an extrapolated 2.4 eV maximum "the energy gap", contradicting the narrow-gap description.
- D-12: "narrow-gap semimetal or semiconductor-like" is too broad to test; [53] concerns about 1 eV-gap Co-based compounds.
- E-07: DOS-optics consistency is qualitative; no σ1 was computed.
- p. 7: plasma frequencies "slightly larger, but of the same order" than GdPtBi; [46] gives an unscreened value about five times smaller.
- Fig. 2 caption omits panel (d) and gives 2-100 K while panel (b) includes 300 K; Fig. 4(a) legend lists 200 K twice; Fig. S5 caption labels panels (c), (d) for (b), (c); φ and θ are used for the same angle; Fig. S5 (second AMR geometry) is not discussed.
- References: leading zeros dropped from APS article numbers in [1], [5], [13], [14], [25], [33], [34], [36], [48], [58], [59]; [32] is Communications Physics 6, 346 (2023), not "J. Phys. Commun."; [11] is Z. Phys. B; [16] (2010) is called "recent"; [35] is a publisher placeholder.
- No data-availability statement; no uncertainties on most fitted quantities.

## 5. Concerns raised at intake

Not applicable (standard review; no concerns given).

## 6. References

Six references were read in depth (Phase 4). [46] Hütt et al., GdPtBi (full text) supports its uses: linear σ1 at 50-800 cm⁻¹, and a Drude weight falling on cooling; its unscreened plasma frequency is about five times smaller than DyPtSb's, not "slightly". [51] Chorsi et al., Cd3As2 (full text) supports a quadratic temperature dependence of the Drude weight. [52] Xu et al., TaAs (full text) supports the paper only in part: the T² law there is for the Drude width, and Ω_p merely decreases slowly on cooling. [53] Joshi et al., MCoSb (abstract only) supports in part: a semiconductor-like optical response, but for gaps around 1 eV. [16] Al-Sawai et al. (abstract only) supports in part: band-inversion strength depends on lattice parameter; the LuPtSb specifics could not be read. [6] Pavlosiuk et al., HoPdBi (full text) supports the Schottky and ρ(T) analogies but has no optical data. Not opened: [43], [44] (Fermi-surface modification in other antiferromagnets), [54], [56]-[59] (Dirac/Weyl theory), [42], [62] (MBJ functional), and the anomalous-Hall references [18]-[27]. Record checks: 62 references resolved and matched through Crossref; venue mismatches for [32] and [11]; no retractions or corrections found.

## 7. Methods

- Samples (Topic 1): growth well described; no XRD phase identification or lattice parameter; which crystal was used for which measurement not stated; one data set suggests a different crystal.
- Transport geometry and AMR symmetry (Topic 2): symmetrization sound; sample dimensions, contacts, current and demagnetization not given; the two-fold AMR is symmetry-forbidden for an ideal crystal and unexplained.
- Hall analysis (Topic 3): σ_xy-only multiband fits with no anomalous term and no uncertainties; parameters at 2 K inconsistent with ρ_xx.
- MR analysis (Topic 4): chiral-anomaly exclusion sound; WAL fit not physical; the 4 T upturn not decomposed into magnetic and orbital parts.
- Optics (Topic 5): good reference and high-frequency practice; low-frequency extrapolation and its effect on ω_p and γ not stated; σ1 shown beyond the measured range.
- Calculations (Topic 6): two functionals and a lattice variation shown (good); lattice parameter, 4f treatment and AFM configuration missing; the calculations illustrate rather than predict.
- Consistency between techniques (Topic 7): optics and dc agree in trend; Hall and optical carrier trends disagree; abstract versus figure on C2.
- Uncertainties, replication, data (Topic 8): largely absent.

## 8. What would settle the open questions

The following resolve the Critical findings (K1-K4) and then the Major ones (M1-M3), most decisive first.

1. Anomalous-Hall separation, ρ_xy = R_0B + R_sM(B) using the measured M(B) at 2-30 K, followed by a simultaneous σ_xx/σ_xy two-carrier fit with uncertainties (K3, F-01).
2. A decomposition of MR(B,T) into a magnetization-driven negative term and an orbital term constrained by the Hall mobilities, across 2-10 K (K2).
3. Shubnikov-de Haas or de Haas-van Alphen measurements below and above 4 T at 2 K (direct test of Fermi-surface reconstruction: K2, K3, K4).
4. Correction of the abstract's C2 statement and a table of C2, C4 with uncertainties (K1).
5. AMR on a second DyPtSb crystal of different aspect ratio, and at a temperature well above T_N (e.g. 20 K), with sample dimensions stated (settles whether C2 is extrinsic: M1; bears on K2).
6. Powder XRD lattice parameter, and band structures at that value; a calculated σ1(ω) and AMR (M2, M3, M1).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: AFM order at T_N ≈ 2.2 K | established |
| B-01: semiconductor-like resistivity | established |
| B-08: strongly nonlinear Hall response at low T | established |
| B-09: nonlinearity indicates multiple carrier types (electron and hole pockets) | not established |
| C-02: two-fold and four-fold AMR components | established |
| C-04: the four-fold component changes sign near 4 T at 2 K | established |
| C-09: the two-fold component changes sign near 4 T at 2 K | contradicted |
| C-06: the common field scale links AMR and the electronic state | not established |
| C-07: field-induced electronic-structure change near the AFM to spin-polarized crossover | not established |
| C-08: common field indicates Fermi-surface reconstruction | not established |
| D-01: far-infrared plasma edge | established |
| D-04: Drude response consistent with dc transport | established |
| D-07: no clear linear-in-frequency σ1 | established |
| D-10: evidence against a dominant massless-Dirac contribution | established in part |
| E-01: calculations show a narrow-gap semiconductor (MBJGGA, trivial) | established in part |
| E-04: calculations place DyPtSb close to the trivial/inverted boundary | established |
| E-05: valence-band anisotropy with magnetization direction | established |
| E-06: band anisotropy can account for the transport anisotropy | established in part |
| F-01: AFM with low-carrier multiband transport | established in part |
| F-02: transport governed by multiband conduction and field-induced electronic evolution | not established |
| F-03: close to the trivial/inverted boundary, sensitive to polarization | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | EDS composition close to 1:1:1 | 1 | Supported | none | Medium |
| A-02 | Laue orientation and quality | 1 | Supported | none | Medium |
| A-03 | AFM order at 2.2 K | 1 | Supported | none | High |
| A-04 | μ_eff 10.41 μB close to free-ion 10.48 μB | 1 | Partially Supported | Minor | High |
| A-05 | Metamagnetic transition at 0.8 T | 1 | Supported | none | Medium |
| A-06 | 6 μB at 7 T reflects CEF | 1 | Partially Supported | Minor | High |
| A-07 | λ anomaly confirms bulk order | 1 | Supported | none | Medium |
| A-08 | 8 K hump is CEF Schottky | 1 | Partially Supported | Minor | Medium |
| A-09 | AFM suppressed above ~3 T | 1 | Supported | none | Medium |
| B-01 | Semiconductor-like ρ(T) | 1 | Supported | none | High |
| B-02 | ρ(T) from activated carriers to metallic pockets | 2 | Unsupported | Minor | Medium |
| B-03 | MR peak near 1 T, upturn above ~4 T | 1 | Supported | none | Medium |
| B-04 | TMR negative, LMR positive (~30 %) at 2 K | 1 | Supported | none | High |
| B-05 | Low-field cusp is WAL | 2 | Unsupported | Minor | Medium |
| B-06 | Chiral anomaly unlikely | 1 | Supported | none | Medium |
| B-07 | Upturn implies Fermi-surface change in AFM state | 2 | Unsupported | Major | Medium |
| B-08 | Nonlinear Hall, linear above 120 K | 1 | Supported | none | High |
| B-09 | Nonlinearity indicates multiple carriers | 2 | Unsupported | Critical | Medium |
| B-10 | Three bands at 2 K, two at 4-50 K | 2 | Partially Supported | Minor | Medium |
| B-11 | 2 K carrier densities and mobilities | 1 | Contradicted | Minor | High |
| B-12 | Hall evolution corroborates reconstruction | 2 | Unsupported | Major | Medium |
| C-01 | AMR geometry | 1 | Partially Supported | Cosmetic | High |
| C-02 | Two-fold then higher-order components | 1 | Supported | none | High |
| C-03 | Eq. (2) fits all fields well | 1 | Partially Supported | Minor | High |
| C-04 | C4 changes sign near 4 T (2 K) | 2 | Supported | none | High |
| C-09 | C2 changes sign near 4 T (2 K) | 2 | Contradicted | Critical | High |
| C-05 | C4 positive at all fields at 4 K | 1 | Supported | none | High |
| C-06 | Same field scale links AMR and electronic state | 2 | Unsupported | Critical | Medium |
| C-07 | Field-induced electronic change near AFM/polarized crossover | 2 | Unsupported | Critical | Medium |
| C-08 | Common field indicates Fermi-surface reconstruction | 2 | Unsupported | Critical | Medium |
| D-01 | Far-infrared plasma edge | 1 | Supported | none | High |
| D-02 | ω_p^scr 230 → 278 cm⁻¹ on cooling, unlike GdPtBi | 1 | Supported | none | High |
| D-03 | Single Drude term | 1 | Supported | none | Medium |
| D-04 | Optical σ_dc reproduces transport trend | 1 | Supported | none | Medium |
| D-05 | ω_p and ω_p^scr increase on cooling | 1 | Supported | none | Medium |
| D-06 | ω_p and γ account for σ_dc; as in HoPdBi | 1 | Partially Supported | Minor | Medium |
| D-07 | No linear-in-frequency σ1 | 1 | Supported | none | Medium |
| D-08 | No three-fold crossings | 2 | Partially Supported | Minor | Medium |
| D-09 | W_D ∝ T² expected and observed in Cd3As2, TaAs | 1 | Partially Supported | Minor | High |
| D-10 | Evidence against dominant massless-Dirac contribution | 2 | Partially Supported | Major | Medium |
| D-11 | 2.4 eV band estimates the energy gap | 1 | Contradicted | Minor | High |
| D-12 | Low-carrier narrow-gap semimetal or semiconductor-like | 2 | Partially Supported | Minor | Medium |
| E-01 | MBJGGA 27 meV trivial gap; narrow-gap semiconductor | 2 | Partially Supported | Major | Medium |
| E-02 | 1 % compression gives 0.25 eV gap | 1 | Supported | none | Medium |
| E-03 | GGA zero gap, inverted | 1 | Supported | none | Medium |
| E-04 | FM partial inversion; near the boundary | 2 | Supported | none | Medium |
| E-05 | Bands depend on magnetization direction | 1 | Supported | none | Medium |
| E-06 | Band anisotropy accounts for transport anisotropy | 2 | Partially Supported | Major | Medium |
| E-07 | DOS consistent with optics | 1 | Partially Supported | Minor | Medium |
| F-01 | AFM with low-carrier multiband transport | 2 | Partially Supported | Major | Medium |
| F-02 | Transport governed by multiband and field-induced electronic evolution | 2 | Unsupported | Critical | Medium |
| F-03 | Close to trivial/inverted boundary | 2 | Partially Supported | Major | Medium |
| F-04 | Sb-based half-Heuslers as a sensitive regime | 2 | Unsupported | Minor | Medium |

Counts: 24 Supported, 16 Partially Supported, 10 Unsupported, 3 Contradicted, 0 Cannot Evaluate (53 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Hütt et al., PRL 121, 176601 (2018) [paper ref 46] | full_text | confirmed |
| C-002 | Xu et al., PRB 93, 121110(R) (2016) [paper ref 52] | full_text | confirmed |
| C-003 | Chorsi et al., Adv. Opt. Mater. 8, 1901192 (2020) [paper ref 51] | full_text | confirmed |
| C-004 | Joshi et al., Heliyon 5, e01155 (2019) [paper ref 53] | abstract | confirmed |
| C-005 | Al-Sawai et al., PRB 82, 125208 (2010) [paper ref 16] | abstract | confirmed |
| C-006 | McGuire and Potter, IEEE Trans. Magn. 11, 1018 (1975) | abstract | unverified |
| C-007 | Prozorov and Kogan, Phys. Rev. Applied 10, 014030 (2018) | abstract | confirmed |
| C-008 | Published version of the paper, Phys. Rev. B 114, 154412 (2026), doi:10.1103/lqnh-7d73 | metadata | unverified |
| C-009 | Pavlosiuk et al., Sci. Rep. 6, 18797 (2016) [paper ref 6] | full_text | confirmed |

## Appendix C: Limits of this review

- The published Phys. Rev. B version was not reviewed; it may differ from arXiv v1.
- Full texts of [53] and [16] could not be reached (PMC, Cell Press and the repository were not reachable from this session; [16] has no open copy); both were judged from abstracts. C-006 (McGuire and Potter) was read only as an abstract, which does not address AMR symmetry in cubic crystals, so it remains unverified; the symmetry argument in this review rests on crystal symmetry, not on that source.
- Not opened: [43], [44], [54], [56]-[59], [42], [62], and the anomalous-Hall references [18]-[27]. Verdicts that mention them do not rest on them.
- No raw data are available; values were read from figures (e.g. ρ(2 K) ≈ 4.3 mΩ cm, C2 and C4 values), with the reading precision of the plots.
- The lattice constant used in the μ0M ≈ 1 T estimate (a ≈ 6.5 Å) is an assumed typical half-Heusler value, because the paper gives none; the estimate is order-of-magnitude only.
- The run had no tool for spawning sub-agents; all phases were run by one agent, including the Phase 7 verification (see 07_verification.md).
