# Review of "Anisotropic magnetotransport and optical response of the multiband low-carrier antiferromagnet DyPtSb"

| | |
|---|---|
| Paper | arXiv:2612.07675, v1 (4 Dec 2026); the arXiv record notes publication in Phys. Rev. B (doi:10.1103/lqnh-7d73), not compared |
| Notices on the paper | none found on the arXiv abstract page (opened 2026-12-17); publisher page not opened |
| Review | standard; started and finished 2026-12-17; Phase 7 done by a separate agent (fresh context) |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.0 (commit 539be44), unmodified |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high (phases 0-6; Phase 7 by a separate agent on the same model and effort) |
| Tool | Claude Code 2.1.351 (Claude Code) |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Phase 7 (verification of this review's own citations, numbers, quotations and ratings) was done by a separate agent that had the files but not the reasoning behind them; its log is `07_verification.md`.

## 1. Summary

The paper reports magnetisation, heat capacity, resistivity, magnetoresistance, Hall effect, angular magnetoresistance, infrared reflectivity and DFT results on single crystals of the half-Heusler antiferromagnet DyPtSb (T_N ≈ 2.2 K), and concludes that it is a multiband, low-carrier antiferromagnet whose transport is tied to a field-induced evolution of its electronic structure near 4 T, and that it lacks the optical signature of Dirac/Weyl semimetals. The measured curves and the basic characterisation hold up: the AFM transition, the nonlinear Hall response, the negative TMR and positive LMR, the plasma edge and Drude response, the absence of a GdPtBi-like linear σ1, and a calculated narrow gap at one functional and lattice parameter. What does not hold is the step from these data to the interpretations: the paper's own supplement shows that only one of the two angular-MR components changes sign near 4 T (D-04), the three-band Hall parameters at 2 K are inconsistent with the measured resistivity and magnetoresistance (C-03), a magnetisation-dependent Hall term and a purely magnetic crossover (spin scattering and crystal-field anisotropy of the Dy moments, also present at 4 K above T_N) are not excluded, and the calculated gap changes with the functional and by a factor of ten with a 1% lattice change. The most important reason is that the "field-induced modification of the electronic structure" is inferred from a field scale that is common to transverse MR, one angular harmonic and the AFM suppression, all of which a single magnetic crossover would produce, with no Fermi-surface measurement or calculation in the field-driven state. No finding reaches Critical; eight claims are Major.

**In plain language.** The authors grew crystals of a rare-earth alloy that becomes magnetic at 2.2 K and measured how its electrical resistance changes in a magnetic field and with the direction of the field, how it reflects infrared light, and what computer calculations predict. The measurements look reliable and show that the electrical behaviour changes at around 3 to 5 tesla. The paper then says this means the electron structure of the material changes with field, and that the material has several kinds of charge carriers; the data do not tell that apart from a simpler explanation in which the magnetic moments of the dysprosium atoms simply line up with the field. Some numbers in the figures also disagree with the numbers in the text.

## 2. What the paper establishes

- **Material and magnetism.** Crystals were checked by EDS (composition within about 2 at.% of nominal, A-01) and Laue diffraction (A-02). AFM order at T_N ≈ 2.2 K is shown by susceptibility and a λ-type heat-capacity anomaly that is field-suppressed (A-03, A-07), with a metamagnetic anomaly near 0.8 T (A-06) and a negative Curie-Weiss temperature (θP ≈ −14 K agrees with Fig. 1(b)). The AFM anomaly is suppressed between 3 and 5 T (A-09, narrower than "about 3 T").
- **Transport.** The resistivity is non-monotonic with a maximum near 37 K (B-01). At 2 K the TMR is negative at 9 T (−2.5%) and the LMR positive (+27%) (B-04); negative MR in both geometries argues against a chiral-anomaly origin (B-06). The Hall response is nonlinear below about 100 K, with a positive high-field slope (C-01), and the apparent carrier density is of order 10¹⁸ cm⁻³ with mobilities of 10²-10³ cm² V⁻¹ s⁻¹ (C-06), so the low-carrier description holds.
- **Angular MR.** The raw ρ(θ) shows both 180° and 90° harmonics (D-01); C₄ changes sign near 4.1 T at 2 K (D-03); at 4 K C₄ stays positive and the two-fold to four-fold crossover is also seen (D-06); the TMR minimum and the C₄ zero crossing are both at about 4 T (D-05, narrowed).
- **Optics.** The plasma-edge loss peak moves from 230 to 278 cm⁻¹ on cooling (E-02) and ω_p falls by 17% between 5 and 295 K (E-07); the optical dc conductivity agrees with transport in magnitude within 8-26% (E-01, narrowed). No linear-in-frequency σ1 of the GdPtBi kind is present in 130-2000 cm⁻¹ (E-04; a GdPtBi-size term would exceed the whole DyPtSb σ1).
- **Calculations.** MBJGGA gives a trivial non-magnetic structure with a 27 meV gap at the optimised lattice (F-01) and the bands change by tens of meV with polarisation and magnetisation direction (F-03). The paper's Bi-to-Sb argument is standard (G-03) and, as far as a limited index search shows, single-crystal DyPtSb has not been studied before (G-02, low confidence).
- **Methods done well.** The supplement shows the raw ρ(θ), the σxy fits and σ1 to 2.5 eV, which lets the claims be checked; transport, optics and Hall data are internally consistent in several recomputations (Eq. 3 reproduces σdc from ω_p and γ; TMR at 2 K agrees with ρ(θ = 0) to ≈ 7%; σxy(9 T) from ρxy and ρxx agrees within ≈ 20% reading uncertainty); the paper discloses the functional and lattice-parameter dependence of the band structure.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form its evidence supports.

### 3.2 Major

#### I-1: The field-induced change of the electronic structure at about 4 T is inferred, not shown (B-07, C-05, D-07, F-04, G-01)

The abstract and conclusion state that DyPtSb shows "a field-induced modification of the electronic structure near the crossover from the antiferromagnetic to the spin-polarized regime" and that its transport is "governed by … magnetic-field-induced evolution of the electronic states". What the data show (Fig. 1(d), 2(b),(c), S4(c)): at 2 K a field scale of 3-5 T, at which the AFM anomaly of C(T) disappears (A-09), TMR has its minimum (4.2 ± 0.3 T) and the four-fold AMR component C₄ changes sign (≈ 4.1 T); the LMR minimum is at 2.7 ± 0.3 T and C₂ does not change sign (B-03, D-04), and the "two independent transport measurements" share one dataset (D-05). Nothing in the paper measures or calculates the Fermi surface in this regime: no oscillations, ARPES or Fermi-surface calculation (p. 9: "beyond the scope"); the FM calculations (Fig. 7) are of a fully polarised state with band shifts of tens of meV and no transport calculation (F-04); the switch from a three-band fit at 2 K to a two-band fit at 4 K (C-05) rests on parameters that do not reproduce the measured resistivity (C-03). The premise that the upturn is "unexpected" (B-07) does not hold: at 4 T the magnetisation is 4.8 µB and still rising, and the sum of a saturating negative magnetic-scattering term and a positive orbital or anisotropic term has a minimum without any band change. The ordinary alternative, the cubic crystal-field anisotropy of the Dy³⁺ moments, would produce the same low-field to high-field change of the angular pattern at about the anisotropy field, and the paper's own 4 K data (above T_N, no AFM state) show the same crossover. Refs. [43] and [44], read in full, propose a Fermi-surface rearrangement for a similar MR rise as a hypothesis and in [43] explicitly untested. What is established is a magnetic crossover at 3-5 T affecting transport and its angular dependence. What would resolve it: quantum oscillations or ARPES across 3-5 T; M(θ, B) or torque magnetometry; the same AMR at 10-30 K; a fine-field-grid (0.25 T) TMR, LMR and C₄ set at 2, 2.5, 3, 4 K.

#### I-2: The multiband Hall analysis does not separate electron and hole pockets from other contributions (C-02, C-03)

The nonlinear Hall effect is real (C-01), but the abstract's "multiband transport with hole and electron type pockets" and the 2 K three-band parameters rest on fits of σxy alone. A magnetisation-dependent (anomalous or topological) Hall term, reported in the related DyPtBi that persists above T_N [C-001, C-002 abstracts], is not considered, although the Hall minimum at 0.6 T sits at the 0.8 T metamagnetic field and a minimum persists at 30 and 50 K. The 2 K parameters (n_h1 = 1.3 × 10¹⁸, n_h2 = 1.16 × 10¹⁸, n_e = 9.18 × 10¹⁷ cm⁻³; µ = 691, 3873, 4571 cm² V⁻¹ s⁻¹) imply ρ(0) = 0.65 mΩ cm against 4.4 mΩ cm measured (a factor of 6.8) and a +520% MR at 9 T against −2.5% measured; the electron density changes twelve-fold between 2 and 4 K; no uncertainties are given. What is established is a nonlinear Hall response with a positive high-field slope and hole-like carriers of order 10¹⁸ cm⁻³. What would resolve it: a joint ρxx/ρxy fit (or mobility spectrum) with parameter uncertainties and with a R_s M(B) term, at 2-8 K; or quantum oscillations.

#### I-3: The "narrow-gap semiconductor" statement depends on functional and lattice parameter (F-02)

The abstract states that the calculations revealed that the compound is a narrow-gap semiconductor. In the paper's own results MBJGGA at the optimised lattice gives 27 meV (non-magnetic) and ≈ 15 meV (FM), GGA gives a zero-gap inverted structure, and a 1% smaller lattice gives 0.25 eV (MBJGGA) or a trivial order (GGA) (Figs. 6, S7); the lattice parameter used is optimised and unreported, and no gap is measured (σ1 shows a Drude term and ρ(T) is not activated). The body of the paper states the dependence; the abstract does not. Refs. [16] and [62] (abstracts read) support the sensitivity. What would resolve it: the calculation at the experimental lattice parameter, and an optical or activation gap.

## 4. Minor and cosmetic points

**Minor (each verdict at most Minor; see Appendix A):**

- A-04: The red Curie-Weiss line of Fig. 1(b) has slope 0.085 mol Oe emu⁻¹ K⁻¹, which gives µeff ≈ 9.7 µB, not 10.41 µB; the free-ion value of Dy³⁺ is g√(J(J+1)) = 10.65 µB, not 10.48 µB (A-05 depends on it).
- A-05, A-08, A-09: M(7 T) ≈ 5.7 µB is still rising (not saturated); the Schottky hump is not a maximum and the T_m arrow is at ≈ 12 K, not 8 K; the AFM anomaly is gone at 5 T but present at 3 T.
- B-01, B-02, B-03: ρ(T) is semiconductor-like only between ≈ 40 and 300 K (factor 1.8); the activated-to-metallic reading is not tested; the MR upturn is at 4.2 T (TMR) and 2.7 T (LMR).
- B-05: the negative cusp-like magnetoconductivity has the sign and shape expected for weak antilocalisation (a classical orbital MR gives the same sign), but α is given as 10⁶ without sign or units, the correction is about five times the 3D quantum scale for L_φ = 100 nm, and each curve has four points; the assignment is not established.
- C-04: the two-band fits at 4-50 K have non-monotonic parameters and no uncertainties.
- D-04 (Minor after Phase 7; Contradicted): the abstract and p. 5 say that both the two-fold and four-fold components change sign near 4 T at 2 K; in Fig. S4(c) C₂ is negative at every field (−0.085 to −0.144 mΩ cm; the dashed zero line belongs to the C₄ axis) and only C₄ crosses zero (≈ 4.1 T). The abstract and Sec. III.C need correcting or a phase convention stating; the C₄ crossing and the TMR minimum at about 4 T stand.
- D-05 (Minor after Phase 7): TMR (minimum 4.2 T) and C₄ (zero at ≈ 4.1 T) share a field near 4 T, and B ⊥ I in both; the LMR minimum is at 2.7 T and C₂ does not cross zero, and the TMR and AMR data are from one sample and, at θ = 0, nearly one curve, so "independent" is too strong.
- D-02: the Eq. (2) fits miss structure as large as C₄ at 2 K and ≥ 5 T; the symmetry of the stated geometry (I ∥ [010], B ⊥ I) forbids a two-fold term for an aligned cubic crystal, so the geometry and alignment need stating (D-01).
- E-01, E-03: the Drude σdc matches transport in magnitude but varies by 25% against 85%; ω_p is about five times that of GdPtBi, not "slightly larger".
- E-05, E-08: a missing linear σ1 does not show missing crossings when E_F is unknown and the Drude weight is large (GdPtBi's own paper requires µ at the node); the plasma-frequency trend does not discriminate without E_F and v_F.
- E-06: the TaAs paper [52] reports a T² Drude width, not a T² Drude weight.
- E-09, E-10: Hall mobilities are 3-18 times the optical mobility; the 2.4 eV band of Fig. S6 is an absorption maximum beyond the measured range, not a gap.
- F-05, F-06: no σ1 was calculated; ref. [16] could be read only at abstract level, so the LuPtSb statement is not verified.
- G-04, G-05: the "close to the inversion boundary" statement rests on DFT alone; the generalisation to Sb-based half-Heuslers rests on one compound.

**Cosmetic:** "temperatures ranging from 450 K" for 4-50 K (p. 5); the Fig. 3 caption says B rotates in the (001) plane while the text says (010); supplement contents list "I ∥ [100], (100) plane" for the Fig. 3 data; Fig. S5 caption panel letters (c), (d) are (b), (c) on the figure and Fig. S5 is not discussed in the text; Sec. S6 is titled "Fermi surfaces" but shows band structures; the main text and supplement both have an "Eq. (2)"; T₀ in Fig. 2(a) is undefined; the resistivity maximum is "30 K" in the text, ≈ 37 K in the figure; the λ peak is at ≈ 2.0 K and the χ maximum at ≈ 2.3 K against T_N = 2.2 K; ref. 16 is called recent but dates from 2010.

## 5. Concerns raised at intake

None (standard review).

## 6. References

Eleven references were read for deep-dives (`04_references/`): full texts of [46], [56], [57], [58], [51], [52], [43] and [44]; abstracts only of [16], [53] and [54].

- Supported: [56] (n ∝ T³ in the thermal regime), [58] and [51] (T² Drude weight, with the low-T or small-µ condition), [46] for the existence of a linear σ1 in GdPtBi.
- Support in part: [57] (T² only at neutrality; µ² + π²T²/3 at finite doping), [52] (T² applies to the scattering rate, not the Drude weight), [46] for the plasma-frequency comparison and the triple-point inference, [43] and [44] (they propose a Fermi-surface rearrangement for a similar MR rise as an untested hypothesis and magnetic scattering).
- Could not access beyond the abstract: [16] (LuPtSb band order), [53] and [54] (optical responses of MCoSb and LiSnAl/LiSiIn, which the abstracts describe as non-metallic or semiconducting).
- Also read at abstract level: the DyPtBi papers [21], [25], [33] (support for the anomalous-Hall alternative and field-induced changes in related half-Heuslers), [62] (MBJ), and, for the novelty statement G-02, the HoPtSb study (C-015) and a 2026 thermoelectric study that includes DyPtSb (C-019).
- Not read: the remaining citations. All 41 DOIs that could be located were checked against the Crossref record (38 match, 3 not checked by the script and confirmed or left unchecked as described in `01_checklist_and_references.md`); no notice was found on any record.

## 7. Methods

Sound: identification of T_N by two probes; agreement of TMR with ρ(θ = 0); consistency of optical and transport σdc in magnitude; raw ρ(θ) and σxy shown in the supplement; honest statement of the functional dependence of the calculations. Gaps: no lattice parameter and no EDS uncertainty; no sample count, dimensions or contact geometry; the Curie-Weiss fit and plotted line disagree; the multiband Hall analysis lacks an anomalous term, ρxx consistency and uncertainties; the AMR geometry is stated inconsistently and alignment is not quantified; Kramers-Kronig extrapolations, the Drude-Lorentz table and ω_p^scr with damping are missing; the calculations use an optimised lattice parameter, no AFM state, no σ1 and no transport; no data or code statement (Topics 1-9 in `05_methods.md`).

## 8. What would settle the open questions

Most decisive first; the smallest set that resolves the Major issues is items 1, 2 and 4. There is no Critical finding.

1. Quantum-oscillation or ARPES measurements of the Fermi surface at 2 K across 3-5 T, or, as a cheaper test, AMR at 10-30 K and M(θ, B) torque magnetometry to see whether the 4 T crossover follows the crystal-field anisotropy (I-1).
2. A joint fit of ρxx(B) and ρxy(B) at 2, 3, 4, 6, 8 K with and without an R_s M(B) term, with uncertainties; or a mobility spectrum (I-2).
3. Correction of the C₂ sign-change statement in the abstract and Sec. III.C, with a stated phase convention for Eq. (2) (D-04, Minor).
4. The calculation at the experimental lattice parameter, with the 4f treatment stated, plus an AFM supercell and a calculated σ1 (I-3, F-04, F-05).
5. Reflectivity to below 50 cm⁻¹, stated extrapolations and a Drude-Lorentz parameter table with uncertainties; E_F and v_F estimates for the Dirac argument (E-01, E-05, E-08).
6. Repetition on a second crystal with dimensions, alignment accuracy and raw curves; EDS with uncertainty and a lattice parameter.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: DyPtSb is a half-Heusler antiferromagnet that orders at 2.2 K | established |
| C-02: nonlinear Hall response indicates multiband transport with hole and electron pockets | established in part (nonlinear Hall and hole-like carriers; electron pockets not separated from an anomalous term) |
| D-01: angular MR has two-fold and four-fold components | established |
| D-07: field-induced modification of the electronic structure near the AFM to spin-polarised crossover | established in part (a magnetic crossover at 3-5 T; a band change is a hypothesis) |
| E-04: no clear linear-in-frequency optical conductivity at low energy | established |
| F-02: ab-initio calculations reveal a narrow-gap semiconductor | established in part (MBJGGA at the optimised lattice; GGA gives an inverted zero-gap structure; no measured gap) |
| G-01: transport governed by multiband conduction and field-induced evolution of the electronic states | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | The measured composition, Dy:Pt:Sb = 31.3:35:33.7, is close to the nominal… | 1 | Supported | — | Medium |
| A-02 | The crystal quality and orientation were checked by Laue x-ray diﬀraction… | 1 | Supported | — | Medium |
| A-03 | single-crystalline DyPtSb, a half-Heusler antiferromagnet that orders at 2.2 K | 1 | Supported | — | High |
| A-04 | yielding an eﬀective magnetic moment µeﬀ = 10.41 µB and a… | 1 | Contradicted | Minor | Medium |
| A-05 | reaching approximately 6 µB in 7 T. This value is considerably… | 1 | Partially Supported | Minor | Medium |
| A-06 | the ﬁeld derivative, dM/dB, reveals a weak anomaly around 0.8 T,… | 1 | Supported | — | Medium |
| A-07 | A pronounced λ-type anomaly is observed at TN, conﬁrming the bulk… | 1 | Supported | — | High |
| A-08 | a broad hump centered around 8 K is visible, which can… | 1 | Partially Supported | Minor | Medium |
| A-09 | the ordering temperature shifts to lower temperatures with increasing ﬁeld, and… | 1 | Partially Supported | Minor | High |
| B-01 | The electrical resistivity exhibits semiconductor-like behavior | 1 | Partially Supported | Minor | High |
| B-02 | reﬂects a crossover between thermally activated carriers at high temperatures and… | 1 | Unsupported | Minor | Medium |
| B-03 | this trend changes above approximately 4 T, where the resistivity starts… | 2 | Partially Supported | Minor | High |
| B-04 | Although the transverse magnetoresistance remains negative up to 9 T, the… | 1 | Supported | — | High |
| B-05 | The low-ﬁeld magnetoconductivity exhibits a cusp-like behavior similar to that reported… | 2 | Partially Supported | Minor | Medium |
| B-06 | negative magnetoresistance is observed in both transverse and longitudinal conﬁgurations with… | 1 | Supported | — | Medium |
| B-07 | the high-ﬁeld upturn of the magnetoresistance above about 4 T is… | 2 | Unsupported | Major | Medium |
| C-01 | At low temperatures, ρxy(B) exhibits pronounced nonlinearity. The Hall signal is… | 1 | Supported | — | High |
| C-02 | the Hall response becomes strongly nonlinear at low temperatures, indicating multiband… | 2 | Partially Supported | Major | Medium |
| C-03 | at 2 K, σxy is best described by a three band… | 2 | Unsupported | Major | Medium |
| C-04 | σxy can be adequately ﬁtted using a two-band model comprising one… | 2 | Partially Supported | Minor | Medium |
| C-05 | This temperature dependent evolution of the Hall conductivity further corroborates the… | 2 | Unsupported | Major | Medium |
| C-06 | The apparent carrier densities are of order 1018 cm−3, the mobilities… | 1 | Supported | — | Medium |
| D-01 | Angular magnetoresistance measurements revealed occurrence of two-fold and four-fold symmetry components | 1 | Supported | — | Medium |
| D-02 | this expression reproduces the experimental data reasonably well over the entire… | 1 | Partially Supported | Minor | High |
| D-03 | both component changes sign around 4 T | 2 | Supported | — | Medium |
| D-04 | two-fold and four-fold symmetry components, both of which change sign near… | 2 | Contradicted | Minor | High |
| D-05 | this ﬁeld coincides with the ﬁeld above which the magnetoresistance starts… | 2 | Partially Supported | Minor | High |
| D-06 | at T = 4 K, the four-fold symmetry evolves gradually with… | 1 | Supported | — | Medium |
| D-07 | suggesting a ﬁeld-induced modiﬁcation of the electronic structure near the crossover… | 2 | Partially Supported | Major | Medium |
| E-01 | The optical spectroscopy revealed a temperature-dependent plasma edge and a Drude… | 2 | Partially Supported | Minor | Medium |
| E-02 | The value of ωpscr changes from approximately 230 cm−1 at 295… | 1 | Supported | — | Medium |
| E-03 | Their absolute values are slightly larger, but of the same order… | 1 | Partially Supported | Minor | Medium |
| E-04 | the optical conductivity of DyPtSb does not exhibit clear linear-in-frequency behavior… | 2 | Supported | — | Medium |
| E-05 | The absence of such power-law behavior suggests that DyPtSb lacks the… | 2 | Unsupported | Minor | Medium |
| E-06 | The resulting Drude spectral weight is therefore expected to follow WD… | 1 | Partially Supported | Minor | High |
| E-07 | DyPtSb does not exhibit this characteristic Dirac/Weyl-semimetal scaling, since ωp decreases… | 1 | Supported | — | Medium |
| E-08 | the absence of a Dirac-like optical power law, the opposite trend… | 2 | Partially Supported | Minor | Medium |
| E-09 | The Hall data provide a consistent picture of the dc transport… | 1 | Partially Supported | Minor | Medium |
| E-10 | a broad absorption band centered at around 2.4 eV, which serves… | 1 | Contradicted | Minor | Medium |
| F-01 | suggests that this compound is a semiconductor with a very narrow… | 2 | Supported | — | Medium |
| F-02 | The results of ab-initio electronic band structure calculations revealed that the… | 2 | Partially Supported | Major | Medium |
| F-03 | showing pronounced anisotropy of valence bands and strong sensitivity to magnetic… | 1 | Supported | — | Medium |
| F-04 | The pronounced anisotropy of the calculated electronic structure provides a possible… | 2 | Unsupported | Major | Medium |
| F-05 | The overall DOS obtained from the calculations is consistent with the… | 1 | Unsupported | Minor | Medium |
| F-06 | A topologically trivial band order is predicted (the s-type Γ6 states… | 1 | Cannot Evaluate | Minor | Low |
| G-01 | these observations show that the transport properties of DyPtSb are governed… | 2 | Partially Supported | Major | Medium |
| G-02 | the electronic and transport properties of … DyPtSb remain largely unexplored | 1 | Supported | — | Low |
| G-03 | replacing Bi with Sb reduces the strength of spinorbit coupling and… | 1 | Supported | — | Medium |
| G-04 | the present results suggest that it lies close to the boundary… | 2 | Partially Supported | Minor | Medium |
| G-05 | Sb-based half-Heusler compounds provide an interesting regime in which relatively small… | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. Chen et al., Unconventional Anomalous Hall Effect in the Canted Antiferromagnetic Half-Heusler Compound DyPtBi, Adv. Funct. Mater. 32, 2107526 (2021) (doi:10.1002/adfm.202107526) | abstract | confirmed (abstract only) |
| C-002 | H. Zhang et al., Field-induced magnetic phase transitions and the resultant giant anomalous Hall effect in the antiferromagnetic half-Heusler compound DyPtBi, Phys. Rev. B 102, 094424 (2020) (doi:10.1103/PhysRevB.102.094424) | abstract | confirmed (abstract only) |
| C-003 | F. Hütt et al., Linear-in-frequency optical conductivity in GdPtBi due to transitions near the triple points, Phys. Rev. Lett. 121, 176601 (2018) (arXiv:1803.00840) | full_text | confirmed |
| C-004 | B. Xu et al., Optical spectroscopy of the Weyl semimetal TaAs, Phys. Rev. B 93, 121110(R) (2016) (arXiv:1510.00470) | full_text | confirmed |
| C-005 | C. Liu et al., Temperature-dependent n-p transition in a three-dimensional Dirac semimetal Na3Bi thin film, Phys. Rev. B 96, 235412 (2017) (arXiv:1709.01209) | full_text | confirmed |
| C-006 | P. E. C. Ashby and J. P. Carbotte, Chiral anomaly and optical absorption in Weyl semimetals, Phys. Rev. B 89, 245121 (2014) (arXiv:1405.7034) | full_text | confirmed |
| C-007 | C. J. Tabert and J. P. Carbotte, Optical conductivity of Weyl semimetals and signatures of the gapped semimetal phase transition, Phys. Rev. B 93, 085442 (2016) (arXiv:1603.03722) | full_text | confirmed |
| C-008 | H. T. Chorsi et al., Widely Tunable Optical and Thermal Properties of Dirac Semimetal Cd3As2, Adv. Opt. Mater. 8, 1901192 (2020) (arXiv:1907.12105) | full_text | confirmed |
| C-009 | C. Dhital et al., Multi-k magnetic structure and large anomalous Hall effect in candidate magnetic Weyl semimetal NdAlGe, Phys. Rev. B 107, 224414 (2023) (arXiv:2302.05596) | full_text | confirmed |
| C-010 | S. Malick et al., Large magnetoresistance and first-order phase transition in antiferromagnetic single-crystalline EuAg4Sb2, Phys. Rev. B 110, 165149 (2024) (arXiv:2406.18252) | full_text | confirmed |
| C-011 | W. Al-Sawai et al., Topological electronic structure in half-Heusler topological insulators, Phys. Rev. B 82, 125208 (2010) (doi:10.1103/PhysRevB.82.125208) | abstract | confirmed (abstract only; full text not reached) |
| C-012 | W. Feng et al., Half-Heusler topological insulators: A first-principles study with the Tran-Blaha modified Becke-Johnson density functional, Phys. Rev. B 82, 235121 (2010) (doi:10.1103/PhysRevB.82.235121) | abstract | confirmed (abstract only) |
| C-013 | H. Joshi et al., A theoretical analysis of elastic and optical properties of half Heusler MCoSb (M=Ti, Zr and Hf), Heliyon 5, e01155 (2019) (doi:10.1016/j.heliyon.2019.e01155) | abstract | confirmed (abstract only; the paper's use not judged) |
| C-014 | M. B. Mansur et al., First-principles investigation of LiSnAl and LiSiIn half-Heusler compounds for optoelectronic applications, RSC Adv. 15, 38562 (2025) (doi:10.1039/d5ra04779j) | abstract | confirmed (abstract only; the paper's use not judged) |
| C-015 | K. Ciesielski et al., Structural, thermodynamic and magnetotransport properties of half-Heusler compound HoPtSb, J. Alloys Compd. (2020) (doi:10.1016/j.jallcom.2020.154467) | abstract | confirmed (abstract only) |
| C-016 | A. E. Dwight, J. M. Haschke and H. A. Eick, Crystal structure of DyNiSb, DyPtSb and related compounds (1974) | metadata | unverified (record only) |
| C-017 | K. Ueda et al., Noncentrosymmetric half-Heusler family of RAuSn with controllable band spin texture and colossal magnetoresistance, Phys. Rev. B 111, 035140 (2025) (doi:10.1103/PhysRevB.111.035140) | abstract | confirmed (abstract only) |
| C-018 | S. Hikami, A. I. Larkin and Y. Nagaoka, Spin-orbit interaction and magnetoresistance in the two dimensional random system, Prog. Theor. Phys. 63, 707 (1980) (doi:10.1143/ptp.63.707) | abstract | confirmed (abstract only) |
| C-019 | P. Miao et al., Exceptional Rare-Earth Half-Heusler Thermoelectrics With Sublattice Softening, Adv. Mater. (2026) (doi:10.1002/adma.73841) | abstract | confirmed (abstract only) |
| C-020 | Joint Committee for Guides in Metrology, Evaluation of measurement data: Guide to the expression of uncertainty in measurement, JCGM 100:2008 | none | unverified (not opened; no claim rests on it) |

Supporting quotations, access levels, URLs and notes are in `citations.json`. C-019 was added in Phase 7. Full texts (C-003 to C-010) are the arXiv versions; the published versions were not opened.

## Appendix C: Limits of this review

- Not read in full: [16] (paywalled), [53] and [54] (publisher hosts not reachable from this session), [21], [25], [33], [62] (abstracts only); all other cited works were not read. The statements about what [16], [53] and [54] contain are limited to their abstracts.
- The published PRB version of the paper (doi:10.1103/lqnh-7d73) was not opened or compared with v1.
- Raw data were not available; values read from figures carry the reading uncertainties stated (± 3-10% of the quantity), and the recomputations (Curie-Weiss moment, the Hall-parameter conductivity and MR, the HLN magnitude, the loss-function maximum) are my calculations from those readings, not from the authors' data.
- The novelty statement (G-02) rests on a limited title-and-abstract search of the OpenAlex index and not on a full literature search; the abstract of a 2026 thermoelectric study that includes DyPtSb (C-019) does not say whether its samples were single crystals.
- The Dy 4f treatment and the optimised lattice parameter of the calculations are not given in the paper, so the DFT results could not be checked or reproduced.
- Phase 7 was done by a separate agent (fresh context). It re-opened the arXiv full texts of C-003 to C-010 and the OpenAlex abstracts of the others, recomputed the derived numbers from the figures, and corrected the review where it found errors (see `07_verification.md`). Not reached in Phase 7: the full text of [16], [53], [54], the 2026 thermoelectric study C-019, the 1974 structure report C-016 and JCGM 100:2008 (C-020), so citation verification is partial.
