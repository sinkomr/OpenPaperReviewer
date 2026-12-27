# Review of "Superconductivity in structurally complex σ-Phase Re-X (X = V, Nb, Ta) and a derived medium-entropy alloys"

| | |
|---|---|
| Paper | arXiv:2609.29354, v1 (24 Sep 2026) |
| Notices on the paper | none found on the arXiv listing (opened 2026-12-19); no ancillary files |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high (phases 0 to 6); Phase 7 sub-agent: Claude Sonnet 5.5 (claude-sonnet-5-5); effort: 10 (numeric reasoning-effort tag shown to the sub-agent; scale not labelled) |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification is partial: six outside sources were opened in full (C-001 to C-005, C-012); nine more were checked only at the level of their bibliographic record or could not be reached (C-006 to C-011, C-013 to C-015), and the statements that rest on them are marked unverified in the text.

## 1. Summary

The paper reports four arc-melted polycrystalline σ-phase samples (Re0.76V0.24, Re0.56Nb0.44, Re0.60Ta0.40 and a Re0.56Nb0.19Ta0.19V0.06 "medium-entropy" alloy) with powder XRD, magnetization (two samples), specific heat and resistivity, and concludes bulk, type-II, weak-coupling BCS-like superconductivity with Tc = 4.46, 2.28, 1.76 and 1.64 K. The measurements are real and, for the V and Ta alloys, support a bulk superconducting state with a single-gap-like specific heat, and the observation that resistive Tc is higher than thermodynamic Tc is reported openly. What does not hold as written is the picture of four single-phase, homogeneous model samples: the resistive Tc is 58–74 % above the thermodynamic Tc for three of four samples, the Nb alloy has a two-step resistive transition and a rounded specific-heat anomaly, and the paper's argument against a secondary phase is not a test. The most important single reason is that this inhomogeneity bears on every derived quantity (Tc, ΔC/γnTc, gap ratio) of the Nb, Ta and MEA samples; the quoted jumps for the Nb and Ta alloys also disagree with the fitted gap ratios in the paper's own model.

**In plain language.** The authors made four metal alloys with a complicated crystal structure and showed that they all become superconducting at very low temperatures. The cleanest evidence is for the vanadium-containing alloy. For the niobium, tantalum and four-element alloys, the resistance drops to zero at a temperature a good deal higher than the temperature at which the bulk of the material changes, which hints that the samples are not uniform, and some of the numbers that describe the transition do not agree with the authors' own fits. The claim that these alloys are good model systems for studying spin–orbit coupling and disorder needs a controlled series of samples that the paper does not have.

## 2. What the paper establishes

- All four samples are indexed to the tetragonal σ (β-CrFe-type) structure with the expected cell parameters, with no unindexed reflections visible at laboratory-XRD sensitivity (A-01; partly A-02).
- Re0.76V0.24 and Re0.56Nb0.44 show strong diamagnetic shielding and hysteretic type-II magnetization (B-01, B-04); the V and Ta alloys have a heat-capacity step of about BCS size, which establishes bulk superconductivity there (C-06, G-01 in its narrowed form); all four samples reach zero resistance (D-07).
- Derived numbers recompute from the inputs given: ΘD, λ (μ* = 0.13), DOS, ξGL, Pauli fields and the mixing entropy 1.124R (C-01, C-03, C-05, E-03, F-01); κ ≫ 1/√2 where given (E-05).
- The resistive Tc exceeds the thermodynamic Tc by about 0.35 K for the V alloy and by 0.9–1.4 K for the Nb, Ta and MEA samples (D-04). The measurements that show this are reported with a hedged discussion of causes, and the paper states that µSR would be needed for the gap symmetry and that magnetization on the Ta alloy was not available (B-06).
- The paper states several limitations itself: the origin of the resistive Tc excess "cannot be established", the MEA gap ratio "may suggest deviations", and a definitive gap-symmetry determination needs further probes.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form that its evidence supports.

### 3.2 Major

#### I-1: Single-phase, homogeneous and bulk status of the Nb, Ta and MEA samples is not established (A-02, D-06, G-01)

- **What is wrong.** The abstract and conclusion say XRD "confirms" single-phase σ and that magnetization, resistivity and heat capacity "establish bulk type-II superconductivity in all compounds". Laboratory XRD with Le Bail fits and EDS at three points cannot exclude a minority phase or composition gradients, and three samples show signs of a Tc distribution: resistive Tc is +62 % (Nb), +74 % (Ta), +58 % (MEA) above the heat-capacity Tc (Table I, p. 6, p. 8); the Nb alloy has a two-step resistive transition at all fields (Fig. 4e inset); the Nb and MEA heat-capacity transitions are rounded, with the data up to ≈ 4.5 mJ mol⁻¹K⁻¹ (Nb, Fig. 3e) and ≈ 1.5 mJ mol⁻¹K⁻¹ (MEA, Fig. 6a) below the fit near Tc. The paper argues that persistence of the second step at high field "argues against impurity phases" (p. 6), but a minority phase with its own Hc2 would also persist, so the argument is not a test (D-06, itself a Minor caveat because the paper adds that "the precise origin cannot be established"). The paper itself attributes the resistive effects to "inhomogeneous superconducting regions" or "intrinsic disorder", while its abstract and conclusion state single-phase and bulk without that caveat. For the MEA the paper reports a uniform EDS map (Fig. 5b) and uniform SEM microstructure (p. 8), which do not exclude composition variations of a few at.%. Magnetization is missing for the Ta alloy and the MEA (stated on pp. 3 and 8), so shielding fraction and type-II behavior are not shown for them (G-01, B-06), although the reviewer's estimate from γn and Tc gives κ ≈ 60–75 for all four.
- **Evidence.** Paper: Table I; Fig. 3e; Fig. 4e; Fig. 6a; p. 3, p. 6, p. 8. C-001 reports that its σ-type Re–Mo sample was obtained as-cast by interrupting the heating after melting, and that in earlier studies of the Re–Mo diagram "most of the obtained samples contained at least two different solid phases"; phase purity in this family depends on the synthesis path.
- **What would resolve it.** Element maps and EDS across polished sections of the Nb, Ta and MEA samples, Rietveld refinement with agreement factors, magnetization of the Ta alloy and MEA, ac susceptibility of all four, and replication on a second sample.

#### I-2: The "fully gapped, weak-coupling BCS" statement and the quoted specific-heat jumps (C-11, C-08)

- **What is wrong.** The abstract says the electronic heat capacity is "consistent with a fully gapped, weak-coupling BCS superconducting state" for the family. The MEA has α = 1.45 and a jump of 1.05, both below BCS, which the paper itself reads as something that "may suggest deviations from conventional single-gap behavior" (p. 8); the Nb data do not follow the fitted curve near Tc (Fig. 3e); the V alloy has no Cel data below 1.8 K (T/Tc ≈ 0.4) and no residual γ is reported; the authors say gap symmetry would need µSR (p. 5). What is established is a single-gap α-model description of the V and Ta alloys and of the Nb alloy at low T. Separately, Table I gives ΔC/γnTc = 1.53(1) and 1.54(2) for the Nb and Ta alloys with fitted α = 1.67 in both (C-08, Minor): in the α-model the jump scales as α², ΔC/γnTc = 1.426 (α/1.764)², so α = 1.67 gives 1.28 (the C-002 table follows the same scaling; the reviewer's numerical evaluation gave 1.25), the fitted curves in Fig. 3e, f step by ≈ 1.3–1.4, and the quoted jumps correspond to α ≈ 1.83 against fitted 1.67(2) and 1.67(5). The Nb data points step by only ≈ 0.45–0.6 γnTc (Fig. 3e). For the V alloy and the MEA the quoted jump agrees with the model within about 1.6 standard errors. The corrected jumps leave "weak coupling" standing, so C-08 is a Minor correction; C-11 is Major because the headline statement holds only in the narrowed form. (Eq. 5 is misprinted: as printed Δ(1) = 0.23.)
- **Evidence.** Paper: Table I; Fig. 3d–f; Fig. 6a; Eqs. 4–5; p. 5, p. 8. C-002 reports ΔC/γTc between 1.40 and 1.52 in related alloys with the same fits.
- **What would resolve it.** The raw C(T), the explicit construction for ΔC and Tc, the entropy balance, Cel down to T/Tc ≈ 0.1–0.2 for all samples and a second probe of the gap.

#### I-3: The "model systems" premise: spin–orbit coupling is not varied in isolation (G-04, G-05)

- **What is wrong.** SOC is varied together with VEC (6.52, 6.12, 6.20), Re content (74, 57, 62 at.% by EDS) and cell volume (438, 486, 484 Å3), so the Tc trend (4.46, 2.28, 1.76 K) cannot be attributed to X (G-03); the conclusion (p. 9) itself lists SOC, VEC and disorder as possible causes, so G-04 alone is a Minor caveat. Disorder is not characterised (site occupancies not refined, no residual-resistivity analysis) and there is one MEA composition. With I-1 and I-2, the samples are not yet "model systems" (G-05).
- **Evidence.** Paper: Table I; p. 1; p. 8; p. 9.
- **What would resolve it.** A composition series at fixed Re content and VEC across X, documented site occupancy, and homogeneous samples.

## 4. Minor and cosmetic points

- Tc of the Nb alloy is 2.28 K (text, Table I), 2.42 K (Fig. 3e label, and implied by the Pauli field 4.5 T) and 2.32–2.38 K (magnetization); the V alloy is 4.46, 4.48, 4.49, 4.51 K in different places (C-07, E-02). The Hc2 fit lists Tc = 4.44(2) K for the Nb alloy (p. 7), presumably a misprint.
- Hc1 is determined by an onset method from Ref. [32] outside its demonstrated regime (N ≈ 0.5, polycrystals); Fig. 2e, f fit Tc = 4.73(3) and 2.37(1) K instead of the stated heat-capacity Tc; H*c1(0) for the Nb alloy is 29.7(6) Oe in the panel and 32.0(2) Oe in the text; the derived λ, κ and Hc disagree with the specific-heat condensation energy by factors 1.3 and 2.3 (B-05, E-04, E-06).
- The ZFC "complete magnetic shielding" after demagnetization correction is partly fixed by how N was chosen (B-02).
- Hc2(0) values differ by 13–20 % between probes while each is quoted with ±0.02–0.09 T (E-01).
- λe-ph is derived from Tc, so its "correlation" with Tc is circular (C-04); the λ uncertainty omits μ* (C-03); the Debye-temperature trend is not explained by atomic mass alone (C-02).
- "Surface superconductivity" is offered for a zero-field Tc shift of 1.3–1.4 K without a test; in the Saint-James–de Gennes picture the surface nucleation field vanishes at the bulk Tc (D-05, C-004).
- The abstract's "unconventional negative temperature coefficient" is seen only in the V alloy, and the text attributes it to disorder scattering (D-03).
- The "critical role of valence electron concentration" in σ-phase formation and the "narrow" stability window are asserted without composition series; the narrow single-phase window of the MEA has no data (A-04, A-05, F-02). The MEA's V content by EDS is 7.08 at.% against 6 nominal (F-04).
- VEC–Tc correlation is not monotonic among the Nb, Ta and MEA samples (G-08); the comparison with α-Mn alloys is between different structure types but Tc is comparable at similar VEC (G-07, supported by C-012 and C-002); the "comparatively little attention" statement sits beside an existing Re–Mo β-CrFe study (G-06); the outlook on data-driven design rests on one MEA sample (G-10).
- Cosmetic: the Pauli fields use a Tc different from Table I for two samples (E-02); Eq. (5) as printed does not close the gap at Tc; "EXPERIENTIAL" in the section title.

## 5. Concerns raised at intake

Not applicable (standard review; the intake question could not be asked because the run was automated).

## 6. References

- [12] (C-001): supports the existence of σ-phase Re-based superconductors; also shows that a β-CrFe Re–Mo alloy has been characterised by specific heat (G-06).
- [53] (C-002) and [52] (C-012): support a Tc–VEC increase within α-Mn Re–Os alloys (Tc 4–5 K at VEC 6.45–6.9); Tc comparable to the V alloy at similar VEC (G-07), though the trend does not order the Nb, Ta and MEA samples (G-08).
- [32] (C-003): supports the Hc1 onset method for single crystals with N < 0.077; the paper uses it for polycrystals with N ≈ 0.5 (B-05).
- [46]–[48] (C-007, C-013, C-014), [27]–[30] (C-009, C-010, C-015, C-011): could not be opened; the statements resting on them (surface superconductivity, narrow window, "reported in literature") are unverified.
- Records of 34 references with identifiers were checked and all match; 19 were not checked.

## 7. Methods

- Sound: structure type and cell parameters from XRD; arithmetic of ΘD, λ, DOS, ξ, Pauli field and mixing entropy; the heat-capacity anomaly of the V and Ta alloys; reporting of the Tc difference between probes.
- Gaps: no phase-purity evidence beyond lab XRD; N not tied to geometry; Hc1 method outside its regime; specific-heat constructions not stated and quoted jumps inconsistent with the fits; uncertainties are fit-only; one sample per composition; data on request only. See 05_methods.md for the nine topics and the checklist close-out.

## 8. What would settle the open questions

Smallest set resolving I-1 and I-2 (marked *):

1. * Element maps/EDS across polished sections and a Rietveld refinement with agreement factors for the Nb, Ta and MEA samples.
2. * Raw C(T) with the explicit Tc/ΔC construction, entropy balance, and Cel to T/Tc ≈ 0.1–0.2.
3. * ³He magnetization (and ac susceptibility) of the Ta alloy and MEA; shielding fraction from sample geometry.
4. Replication of the Nb, Ta and MEA samples and a statement of transition widths in ρ and C.
5. Hc1 on a bar-shaped sample or a second method; Hc from the integrated specific heat.
6. A composition series at fixed Re content and VEC across X, with site occupancies, and µSR or penetration-depth measurements.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: single-phase σ structure for all samples | established in part |
| C-11: fully gapped, weak-coupling BCS state from the heat capacity | established in part |
| D-04: resistive Tc above the Tc of other probes | established |
| G-01: bulk type-II superconductivity in all compounds | established in part |
| G-05: attractive family of model systems | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | were found to crystallize in a tetragonal CrFe-type structure | 1 | Supported | none | High |
| A-02 | Powder X-ray diffraction confirms that all samples crystallize in a si… | 2 | Partially Supported | Major | Medium |
| A-03 | the measured compositions closely match the nominal values | 1 | Supported | none | Medium |
| A-04 | These compositions lie within the narrow stability range of the σ phas… | 1 | Partially Supported | Minor | Low |
| A-05 | underscoring the critical role of valence electron concentration in ph… | 2 | Unsupported | Minor | Medium |
| B-01 | Both compounds exhibit a pronounced diamagnetic response below the sup… | 1 | Supported | none | High |
| B-02 | Following correction, the ZFC susceptibility χV (T ) approaches −1 at … | 1 | Partially Supported | Minor | Medium |
| B-03 | the considerably smaller FC signal reflects a reduced Meissner fractio… | 1 | Supported | none | Medium |
| B-04 | Evidence for type-II superconductivity is provided by field-dependent … | 1 | Supported | none | High |
| B-05 | the intrinsic lower critical fields were determined to be Hc1 (0) = 51… | 2 | Partially Supported | Minor | Medium |
| B-06 | Magnetization data for Re0.60 Ta0.40 are not available because its low… | 1 | Supported | none | High |
| C-01 | Using Eq. (1), the Debye temperatures were estimated to be 394, 377 an… | 1 | Supported | none | High |
| C-02 | The Debye temperature decreases systematically with the substitution o… | 1 | Partially Supported | Minor | Medium |
| C-03 | The resulting values of λel−ph are 0.57(4), 0.50(2), and 0.48(2) | 1 | Supported | none | High |
| C-04 | The systematic decrease in λel−ph across the series correlates with th… | 1 | Unsupported | Minor | High |
| C-05 | The resulting values of DOS(EF ) are 1.0, 0.76, | 1 | Supported | none | High |
| C-06 | All three compounds exhibit a pronounced anomaly at the superconductin… | 1 | Partially Supported | Minor | Medium |
| C-07 | The resulting values of Tc are 4.46, 2.28 and 1.76 K for Re0.76 V0.24 … | 2 | Partially Supported | Minor | Medium |
| C-08 | was estimated to be 1.52(1), 1.53(1), and 1.54(2) | 2 | Partially Supported | Minor | Medium |
| C-09 | These values are slightly larger than the weak-coupling BCS prediction… | 1 | Partially Supported | Minor | Medium |
| C-10 | These values are close to the weak-coupling BCS limit of 1.74 [37], in… | 2 | Partially Supported | Minor | Medium |
| C-11 | Analysis of the electronic heat capacity is consistent with a fully ga… | 2 | Partially Supported | Major | Medium |
| D-01 | the resistivity of the Re0.76 V0.24 sample increases with decreasing t… | 1 | Supported | none | High |
| D-02 | the low-temperature upturn is strongest in Re0.76 V0.24 , suppressed i… | 1 | Supported | none | Medium |
| D-03 | the normal-state resistivity exhibits an unconventional negative tempe… | 2 | Partially Supported | Minor | Medium |
| D-04 | the superconducting transition temperature values obtained from resist… | 2 | Supported | none | High |
| D-05 | This difference may be associated from surface superconductivity [46–4… | 2 | Unsupported | Minor | Medium |
| D-06 | Its persistence at high fields argues against impurity phases and inst… | 2 | Unsupported | Minor | Medium |
| D-07 | Upon cooling, the resistivity of each compound drops to zero, confirmi… | 1 | Supported | none | High |
| E-01 | the corresponding values of µ0 Hc2 (0) are 6.57(7), 2.50(5) and 1.92(2… | 2 | Partially Supported | Minor | Medium |
| E-02 | the corresponding Pauli limiting fields were estimated to be 8.4, 4.5,… | 1 | Partially Supported | Cosmetic | High |
| E-03 | were estimated to be 71 | 1 | Supported | none | High |
| E-04 | The resulting Ginzburg-Landau penetration depth λGL (0) were determine… | 2 | Partially Supported | Minor | Low |
| E-05 | these values clearly confirm that the studied alloys belong to the cla… | 1 | Supported | none | High |
| E-06 | 92 mT for Re0.76 V0.24 and 68 mT for Re0.56 Nb0.44 | 2 | Partially Supported | Minor | Low |
| F-01 | yields a configurational entropy of mixing of 1.124R, significantly hi… | 1 | Supported | none | High |
| F-02 | A single-phase formation was obtained only at a V concentration of 6 a… | 2 | Unsupported | Minor | Medium |
| F-03 | confirming the formation of a single-phase tetragonal σ-phase crystal … | 2 | Partially Supported | Minor | Medium |
| F-04 | The EDS result confirms that MEA is close to the nominal compositions | 1 | Partially Supported | Minor | Medium |
| F-05 | A clear jump in the heat capacity at the superconducting transition te… | 2 | Partially Supported | Minor | Medium |
| F-06 | which is smaller than the weak-coupling BCS value of 1.74, and may sug… | 2 | Supported | none | Medium |
| F-07 | the low-temperature resistivity upturn is strongly suppressed in Re0.5… | 1 | Supported | none | Medium |
| G-01 | Magnetization, electrical resistivity, and specific-heat measurements … | 2 | Partially Supported | Major | Medium |
| G-03 | A systematic suppression of Tc is observed upon changing transition me… | 2 | Partially Supported | Minor | High |
| G-04 | thus allowing a systematic variation of spin-orbit coupling while pres… | 2 | Partially Supported | Minor | Medium |
| G-05 | constitute an attractive family of model systems for investigating the… | 2 | Partially Supported | Major | Medium |
| G-06 | superconductivity in Re-based σ-phase compounds has received comparati… | 1 | Partially Supported | Minor | Low |
| G-07 | Re0.76 V0.24 has the highest VEC (6.52 el.), and its critical temperat… | 1 | Supported | none | Medium |
| G-08 | exhibit lower VEC = 6.12 and 6.20 el., and correspondingly lower criti… | 1 | Partially Supported | Minor | Medium |
| G-09 | Despite strong spin–orbit coupling associated with Re and inherent str… | 2 | Partially Supported | Minor | Medium |
| G-10 | The stabilization of the σ-phase medium-entropy alloy further suggests… | 1 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Shang et al., Re1−xMox alloys (ref. [12]) | full_text | confirmed |
| C-002 | Li et al., Re-based MEA/HEA, α-Mn (ref. [53]) | full_text | confirmed |
| C-003 | Xu et al., CaK(Fe1−xMnx)4As4 (ref. [32]) | full_text | confirmed |
| C-004 | Xie, Kogan, Khodas, Levchenko, surface superconductivity (arXiv:1708.03637) | full_text | confirmed |
| C-005 | Prozorov and Kogan, effective demagnetizing factors | full_text | confirmed |
| C-006 | McMillan 1968 (ref. [34]) | metadata | unverified |
| C-007 | Han et al. (ref. [46]) | metadata | unverified |
| C-008 | Joubert 2008 (ref. [2]) | metadata | unverified |
| C-009 | Jorda and Müller 1986 (ref. [27]) | metadata | unverified |
| C-010 | Knapton 1959 (ref. [29]) | metadata | unverified |
| C-011 | Roberts 1976 (ref. [30]) | none | unverified |
| C-012 | Chen et al., Re–Os-based MEA/HEA (ref. [52]) | full_text | confirmed |
| C-013 | Tsindlekht et al. (ref. [47]) | metadata | unverified |
| C-014 | Kushwaha et al. (ref. [48]) | none | unverified |
| C-015 | Bucher, Heiniger, Müller (ref. [28]) | none | unverified |

## Appendix C: Limits of this review

- References [46]–[48], [27]–[30] and [2] were not opened (publisher access denied or not available); the statements resting on them are unverified.
- No supplementary material exists; raw data are available only on request, so ΔC/γnTc, Tc constructions and the Hc2 fits could not be recomputed from raw data. Values read from plots carry reading uncertainties of ≈ 0.3 mJ mol⁻¹K⁻¹ (heat capacity) and ≈ 0.05 K, and the jump estimates from the figures are therefore indicative only.
- The thermodynamic Hc check (E-04, E-06) assumes 30 atoms per σ cell, per-atom molar quantities, and the weak-coupling relation condensation energy 0.2365 γV Tc² = Hc²/(2μ0), good to about ± 15 %.
- The α-model jump values (C-08) follow from the exact scaling ΔC/γnTc = 1.426 (α/1.764)², checked against the C-002 table and against a numerical evaluation of Eq. 4 with the standard gap interpolation (1.25 for α = 1.67); they show an inconsistency of about 0.2, not a precise correction.
- The five reference deep-dives cover the references that the Phase 1 triage put at high priority and that were obtainable.
