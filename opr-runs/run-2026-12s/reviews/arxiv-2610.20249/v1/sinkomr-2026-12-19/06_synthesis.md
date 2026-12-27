# Review of "Bulk superconductivity in quintuple-layer square-planar nickelate La6Ni5O12"

| | |
|---|---|
| Paper | arXiv:2610.20249, version v1 (14 Oct 2026) |
| Notices on the paper | none found (arXiv abstract page and e-print checked on 2026-12-19); no journal version found |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

The paper's Extended Data Tables 1–3 and Extended Data Figs. 1–7 were not available (the PDF and the arXiv e-print do not contain them), so claims whose evidence is only there are marked Cannot Evaluate (A-06, A-09, C-02, D-12) or are judged on the main-text figures (D-07 is also Cannot Evaluate, because its comparison source could not be read). Ten of the 26 outside sources could be checked only at record level or not at all and are marked unverified; none of them carries a Critical or Major finding.

## 1. Summary

The paper reports that reducing high-pressure-grown La6Ni5O16 with LiAlH4 at 320 °C gives material with a superconducting onset near 18 K at ambient pressure, and that this is bulk superconductivity in La6Ni5O12 with nominal Ni valence +1.2. What holds: a T′-type n = 5 phase derived from La6Ni5O16 is the main phase of the reduced product (A-04); the onset is 18.3 ± 0.3 K in resistivity (zero resistance in one of three samples), in ZFC magnetization (≈ 26% shielding, between 22% and 30% depending on conventions), in torque and in the specific heat (B-08, D-01, D-09, E-10); the magnetization and torque loops are those of pinned vortices (D-10); and a pellet shows an entropy-conserving specific-heat anomaly corresponding to about a quarter of its electronic heat capacity (E-02 to E-04). Among the earlier work I found, this is the first ambient-pressure nickelate with a thermodynamically established bulk-type fraction; earlier crystal reports are trace-level (F-02). What is not established is that the superconducting component is stoichiometric La6Ni5O12 at +1.2: the paper's own thermogravimetry puts the average oxygen of the 320 °C powder at 12.7 (average Ni valence +1.48), the nearly stoichiometric 330 °C sample (12.2) is insulating, and no measurement ties the 25% to a phase or to the crystals that were measured (F-01, C-02). The statement that the work "establishes" a bulk-sample platform for other probes is not demonstrated (F-08).

**In plain language.** The authors cooked a layered nickel oxide in a hydrogen-releasing powder until it lost some oxygen, and found that part of it, about a quarter, becomes a superconductor at 18 K without any pressure. Four different kinds of measurement agree on that temperature, and a heat-capacity measurement shows the effect involves a real share of the material, not just a thin skin or a few threads. What the paper cannot yet say is which exact compound is the superconducting part, because the samples are mixtures and the measured oxygen content is higher than the formula in the title assumes.

## 2. What the paper establishes

- A new bulk synthesis of the quintuple-layer Ruddlesden–Popper nickelate La6Ni5O16 (A-01, A-02) and its topotactic conversion to a T′ square-planar phase as the main phase of the product (A-04, A-05). An independent group later reproduced the synthesis [C-010].
- A superconducting transition with onset 18.3 ± 0.3 K in two 320 °C crystals (B-07), zero resistance within the plotted floor (≤ 2.4% of the normal-state value) in one of them (B-08), and the same onset in ZFC susceptibility, torque and specific heat (D-01, D-09, E-10).
- Superconducting-type magnetic irreversibility (D-04, D-10) and a field-suppressed, entropy-conserving specific-heat anomaly (E-01, E-02, E-09), whose size corresponds to about 25% of the electronic heat capacity (E-03; 15–35% allowing for reading and baseline error). Together these support bulk-type superconductivity in about a quarter of the pellet (E-04).
- A trend with reduction temperature in transport (310 °C with a density-wave anomaly and a transition; 320 °C metallic with a transition; 330 °C insulating) (B-02, B-03, B-07, B-10), one crystal each.
- That, as far as I could find, no earlier nickelate shows ambient-pressure superconductivity with a thermodynamic bulk signature (F-02), and that bulk n = 5 crystals had not been grown before (A-01, F-03).

Methods done well: the raw ρ(T), χ(T), M(H) and Cp(T) curves are shown, not only fits; the specific-heat baseline passes an entropy-balance test that is sensitive at about 10% (E-09); the fraction from the specific heat agrees with the shielding fraction on different samples (E-03); the as-grown TGA oxygen content agrees with the nominal 16 within 0.1 (C-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The superconducting phase is not identified as La6Ni5O12 with Ni valence +1.2 (F-01, C-02)

The title and Discussion say that the compound La6Ni5O12, "with a nominal Ni valence of +1.2", is a bulk superconductor. What the data show is bulk-type superconductivity in about 25% of material reduced from La6Ni5O16 (E-03, E-04) in which the main phase is T′-type (A-04, A-05).

- The paper's own thermogravimetry gives an average oxygen content of 12.7 for the 320 °C powder and 13.1 for the 310 °C powder (p. 5), i.e. average Ni valences of +1.48 and +1.64 (calculation), against +1.2 for La6Ni5O12. The text calls the TGA value "likely slightly higher" than the intrinsic content, but an excess of 0.7 oxygen per formula unit is not slight: if the powder were only an O12 phase plus unreduced O16, 17.5% of it would be O16 (calculation). The phase fraction that would test this is in Extended Data Table 3, which was not available (A-06, C-02).
- The 330 °C reduction, whose powder is closest to stoichiometric (12.2, +1.28), gives an insulating crystal (S4; B-10; the oxygen content is from powder and the resistivity from a crystal, so the two are not the same specimen), and the 310 and 320 °C samples have the same onset of 18 K although their average oxygen differs by 0.4 and only one has a density-wave anomaly (B-02, B-07). This is more simply read as a superconducting component of fixed composition present in both than as a property of the nominal composition (an inference, not a measurement).
- No measurement puts the superconducting fraction in a particular phase or location: the shielding crystals, the pellet and the structurally characterized crystals are not shown to be the same (Topic 1, Topic 7 of `05_methods.md`). A closely related study in a trilayer nickelate leaves open that superconductivity sits in infinite-layer-like intergrowth defects [C-008]. Hydrogen from the LiAlH4 route is a known ingredient of superconductivity in reduced infinite-layer films and is invisible to most probes [C-007]; it is not examined here.
- The authors' strongest reply is that the powder pattern is dominated by the T′ n = 5 phase with only a "small fraction" of residual O16 (p. 4, Fig. 1g), that STEM of an annealed crystal shows five NiO2 planes with the apical sites empty (Fig. 1d, e), that the valence is called "nominal", and that the TGA average is said to be "likely slightly higher" with "more precise determination" left to future work (p. 5, 15). That supports the narrower claim below. It does not measure the oxygen of the superconducting 25%: the STEM is one local image (A-03), the pattern gives the main phase and not the superconducting part, and an excess of 0.7 oxygen per formula unit needs about 17.5% unreduced O16 if that were the only other phase (calculation), which is not obviously a "small fraction" and which the paper does not state.
- Discounting the paper's own caveat: the authors do state that oxygen is inhomogeneous (p. 5, 6). The conclusions nonetheless assign superconductivity to the nominal composition and valence (p. 7), which the paper's data do not support. The narrower claim that stands: ambient-pressure, bulk-type superconductivity at about 18 K in samples whose main phase is a T′-type n = 5 nickelate.

What would resolve it: the phase fractions of Extended Data Table 3 and their relation to the 25%; oxygen and hydrogen content with the structure and the superconducting fraction on the same crystal (single-crystal specific heat or calibrated magnetization).

#### I-2: "Establishes an unprecedented bulk sample platform" outruns the evidence (F-08)

The paper has made bulk-form samples (a 13 mg pellet and 0.2 × 0.2 × 0.06 mm cracked crystals) with a 25% superconducting fraction, and that part is novel (F-02). It has not shown that these samples serve any of the probes listed in the Discussion: the crystals are about 17 µg each at the stated typical size, and 41 µg on average for the seven pieces of the SQUID sample (0.287 mg / 7; calculation, assumed density 7 g cm⁻³), cleavage is not shown, and the crystals are cracked (F-09, A-07). The superconducting phase is not identified (I-1), and 75% of the volume does not superconduct. The authors can reply that specific heat on the pellet, torque and SQUID on crystals were done on these samples (Figs. 3, 4; Methods p. 16–18), that "paves the way" is forward-looking (Abstract), and that "unprecedented" rests on F-02. Those measurements establish superconductivity in the samples; they are not an experiment on the mechanism, and the sentence says "establish", not "may enable". The narrower claim that stands: first bulk-form ambient-pressure nickelate samples with a 25% fraction. A later independent group reports a 60% fraction in the n = 4 compound reduced with CaH2 [C-010], which suggests the route can be improved, but does not bear on this paper's samples. What would resolve it: a measurement that needs the platform (NMR, neutron, ARPES or STM) done on these samples.

## 4. Minor and cosmetic points

- Structure and composition: "apical oxygen atoms between adjacent NiO2 planes completely removed" rests on one local image (A-03); the "small fraction" of residual partially reduced phase has no number (A-06); cracks are described as small, many and massive in different places (A-07); the spacer-layer rationale for crack suppression is not what [25] says, and the crystals crack (A-08); the EDS ratio is only in the Extended Data (A-09).
- Transport: Hc2(0) = 34.2 and 41.5 T are extrapolations by one empirical form from data to 9 T, lie at or above the weak-coupling Pauli estimate of about 33 T, and a dirty-limit expression gives about 25–28 T (B-05, B-06); the causes of the residual resistance and of the insulating 330 °C state are untested (B-09, B-12); the "narrow window" is three temperatures (B-11).
- Oxygen content: no uncertainties, no replicate, hydrogen not addressed (C-01); the valence of the superconducting regions is not measured (C-04).
- Magnetization: the shielding fraction lacks a demagnetization correction and volume basis, and the FC signal stays positive (D-02, D-11); the 950 Oe is the minimum of the virgin curve, not a demonstrated Hc1 (D-05); Jc = 2000 A cm⁻² uses a formula with no units and may differ from a standard Bean estimate by a large factor (D-06); the comparison with [36] could not be checked (D-07); torque in arbitrary units cannot show a volume (D-08); the attribution of the 26% to oxygen inhomogeneity is untested (D-03); the 310 °C torque is only in Extended Data Fig. 7 (D-12).
- Specific heat: γn and β come from a 14–20 K window in which the lattice term is 70–85% of Cp, with a formal error of 1% (E-05); that γ0 is non-superconducting volume is assumed (E-06); α, Δ and the strong-coupling inference carry no uncertainty and depend on the 25% (E-07, E-08).
- Literature: the introduction's "all nickelate superconductivity has been restricted to thin-film ... or high-pressure" omits trace-level ambient-pressure bulk reports [C-008, C-009] (F-04); [24] is cited for two statements it does not make (F-05, F-07); the prediction of the n = 5 doping regime is in [26]; [18]'s text could not be opened (record only; unverified, C-023).
- Significance statements: the listed probes (F-09) and the "realistic path" to optimization (F-10) are not tested.
- Cosmetic: reference [24] has the wrong first-author initial and year (2016 instead of 2017); the text and captions call the reduction "hydrogen annealing" while the Methods use LiAlH4 in a closed tube; the Fig. 3d caption says the torque hysteresis "vanishes" at 25 K while the text says "significantly suppressed" and a small loop is visible; the shift per curve in Fig. 4a is ambiguous.

## 5. Concerns raised at intake

Not applicable: standard review; no concerns were given.

## 6. References

Opened and compared with the paper's use (files in `04_references/`):

- [26] LaBollita and Botana: supports the n = 5 analogy and the d8.8 filling (F-06). [9] Pan et al.: supports (Nd6Ni5O12 films). [38] Johnston: supports the α-model use. [8] Chow et al.: a thin-film paper despite its title; correctly cited as thin-film work. [17] Li et al.: supports the null result under pressure and names Sr and Ni problems, not planar oxygen defects (B-12).
- [24] Zhang et al.: an experimental and DFT study of trilayer Pr4Ni3O8; supports in part the p. 3 statement and does not support the p. 8 statement, which belongs to [26] (F-05, F-07); the record also differs from the citation (initial and year). [25] Segedin et al.: supports in part (spacers aid reduction in films; no crack-prevention statement) (A-08). [30] Pan et al. (2026): an experimental film study, supports in part as cited with theory papers (abstract only).
- Could not be read: [36] (only the abstract; the Jc value was not accessible, D-07), [39], [29], [23], [18], [27], [28] and the benchmark papers of Bean and of Werthamer et al. (record level only), and the thesis [40] (not reached). Their statements are marked unverified.
- Notices: author corrections exist on [15], [25] and [36]; I read those for [25] (grant-number format) and [36] (Hall-coefficient sign); neither touches a statement used here.
- Outside work brought in by the review: a hydrogen-in-nickelates paper (abstract only; the full text is behind a paywall) [C-007], two earlier trace-level ambient-pressure bulk reports [C-008, C-009], and a later independent paper on La5Ni4O10 that reproduces the La6Ni5O16 synthesis [C-010].

## 7. Methods

See `05_methods.md`. In brief: structural identification is convincing for the main phase; the TGA oxygen content lacks an uncertainty and a hydrogen check; resistivity is shown raw and consistent but only one sample reaches zero and Hc2 is an extrapolation; the magnetization data have the right sign and shape but lack stated demagnetization and volume; torque is uncalibrated; the specific-heat baseline passes an entropy-balance check but rests on a narrow fit window; provenance of the pellet and of the crystals is not stated; data and the Extended Data are missing.

## 8. What would settle the open questions

Smallest set that resolves the Major findings (no Critical finding):

1. Phase fractions with uncertainties for each reduction batch (Extended Data Table 3), plotted against the superconducting fraction (I-1).
2. Oxygen and hydrogen content, structure and superconducting fraction on the same crystal, for example single-crystal specific heat or calibrated magnetization with demagnetization correction (I-1).
3. One experiment that needs bulk samples (NMR, neutron, ARPES or STM) done on these samples (I-2).

Further: Hc2(T) from the specific heat and midpoint resistivity to high field (B-05, B-06); replicate TGA with a blank and an uncertainty (C-01); zero resistance on several 320 °C samples with a stated floor (B-08); magnetization of the pellet used for the specific heat (E-06); the specific-heat fit for several windows and with higher-order lattice terms (E-05); the units and dimensions in the Jc formula, and the Jc of [36] (D-06, D-07); the 25 K torque loop on a second crystal (D-10).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: "The SP phase is obtained by performing topotactic reaction on the quintuple-layer ... compound La6Ni5O16." | established |
| B-08: "onset transition temperature of ~ 18 K, as verified by both zero resistance and diamagnetic shielding effect" | established |
| D-10: "Pronounced hysteresis loops ... demonstrate the occurrence of vortex pinning." | established |
| E-02: "reveal a clear superconducting transition at ~18 K" | established |
| E-03: "a superconducting volume fraction of ~ 25%" | established |
| E-04: "which strongly supports the presence of bulk superconductivity" | established |
| F-01: "ambient-pressure bulk superconductivity at Tc = 18 K ... La6Ni5O12 with a nominal Ni valence of +1.2" | established in part |
| F-02: "the first realization of bulk superconductivity in nickelate superconductors at ambient pressure" | established |
| F-08: "establish an unprecedented bulk sample platform" | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | We successfully synthesized the quintuple-layer nickelate La6Ni5O16… | 2 | Supported | none | Medium |
| A-02 | Single-crystal X-ray diffraction data collected on selected crystals… | 1 | Supported | none | Medium |
| A-03 | with the apical oxygen atoms between adjacent NiO2 planes completely… | 1 | Partially Supported | Minor | Medium |
| A-04 | The SP phase is obtained by performing topotactic reaction on the… | 2 | Supported | none | Medium |
| A-05 | After topotactic reduction at 320 °C for 40 h, the measured powder… | 1 | Supported | none | Medium |
| A-06 | with a small fraction of incompletely deoxygenated (partially… | 2 | Cannot Evaluate | Minor | Low |
| A-07 | We note the presence of small cracks on the surface of the annealed… | 1 | Partially Supported | Minor | High |
| A-08 | Previous studies suggest that the fluorite spacer layer in… | 1 | Partially Supported | Minor | Medium |
| A-09 | The EDS data shown in the Extended Data Fig.4 shows the element… | 1 | Cannot Evaluate | Minor | Low |
| B-01 | The as-grown La6Ni5O16 sample displays metallic resistivity over the… | 1 | Supported | none | High |
| B-02 | Reduction at 310 °C preserves metallic transport at high… | 1 | Supported | none | High |
| B-03 | The anomaly near 94 K exhibits clear hysteresis between cooling and… | 1 | Supported | none | High |
| B-04 | The low-temperature resistive transition is systematically… | 2 | Supported | none | Medium |
| B-05 | yields μ₀Hc2 ≈ 34.2 T for the 310 °C-annealed crystal (Fig. 2d) | 1 | Partially Supported | Minor | Medium |
| B-06 | the corresponding empirical Ginzburg–Landau fit gives μ₀Hc2 ≈ 41.5 T… | 1 | Partially Supported | Minor | Medium |
| B-07 | Annealing at 320 °C yields a metallic normal state followed by a… | 2 | Supported | none | High |
| B-08 | Optimized reduction condition endows La6Ni5O12 with a… | 2 | Supported | none | Medium |
| B-09 | a small non-zero resistance persists at low temperatures, which is… | 1 | Unsupported | Minor | Medium |
| B-10 | Further increases in topotactic reaction temperature to 330 °C drive… | 1 | Supported | none | Medium |
| B-11 | Thus, clean superconductivity is stabilized within a narrow… | 2 | Partially Supported | Minor | Medium |
| B-12 | over-reduction risks introducing planar oxygen defects that suppress… | 1 | Unsupported | Minor | Medium |
| C-01 | the determined average oxygen contents are 13.1 (310 ℃), 12.7 (320… | 2 | Partially Supported | Minor | Medium |
| C-02 | the average oxygen content obtained from bulk TGA is likely slightly… | 2 | Cannot Evaluate | Major | Low |
| C-03 | Charge-neutrality considerations yield a nominal Ni valence of +1.2… | 1 | Supported | none | High |
| C-04 | ambient-pressure bulk superconductivity at Tc = 18 K can be achieved… | 2 | Partially Supported | Minor | Medium |
| D-01 | A diamagnetic response emerges at approximately 18 K, consistent… | 1 | Supported | none | High |
| D-02 | The superconducting shielding fraction is estimated to approach 26% | 2 | Partially Supported | Minor | Medium |
| D-03 | this fraction is likely limited by the inhomogeneity of oxygen content | 1 | Unsupported | Minor | Medium |
| D-04 | The field-dependent magnetization at 2 K displays a clear hysteresis… | 1 | Supported | none | Medium |
| D-05 | From the initial low-field response, we estimate a lower critical… | 1 | Partially Supported | Minor | Low |
| D-06 | Applying a spherical-sample approximation to the loop width yields a… | 1 | Partially Supported | Minor | Low |
| D-07 | This value demonstrates appreciable current-carrying capability in… | 2 | Cannot Evaluate | Minor | Low |
| D-08 | on an individual crystal further verify the occurrence of bulk… | 2 | Partially Supported | Minor | Medium |
| D-09 | changes sharply near 18 K (Fig. 3c), coincident with the transition… | 1 | Supported | none | Medium |
| D-10 | Pronounced hysteresis loops revealed by magnetization and torque… | 2 | Supported | none | Medium |
| D-11 | we conclude that the bulk superconductivity developed below this… | 2 | Partially Supported | Minor | Medium |
| D-12 | samples annealed at 310 °C also exhibit similar superconductivity in… | 1 | Cannot Evaluate | Minor | Low |
| E-01 | the unprocessed zero-H data of Cp(T)/T unambiguously reveal an… | 2 | Supported | none | Medium |
| E-02 | Specific heat measurements on a polycrystalline pellet of La6Ni5O12… | 2 | Supported | none | Medium |
| E-03 | a superconducting volume fraction of ~ 25% | 2 | Supported | none | Medium |
| E-04 | which strongly supports the presence of bulk superconductivity | 3 | Supported | none | Medium |
| E-05 | Our background analysis is validated by the fact that a fit… | 2 | Partially Supported | Minor | Medium |
| E-06 | arising from the non-superconducting part of the sample | 2 | Partially Supported | Minor | Medium |
| E-07 | gives a mean-field transition temperature Tc = 17.5 K and a… | 2 | Partially Supported | Minor | Medium |
| E-08 | Hence, the superconductivity in La6Ni5O12 is more likely to be… | 2 | Partially Supported | Minor | Low |
| E-09 | This result of Tc is reinforced by the analysis of entropy balance… | 2 | Supported | none | Medium |
| E-10 | We also remark that there is a good consistency among Tc determined… | 1 | Supported | none | Medium |
| F-01 | Here, we demonstrate that ambient-pressure bulk superconductivity at… | 3 | Partially Supported | Major | Medium |
| F-02 | This represents the first realization of bulk superconductivity in… | 3 | Supported | none | Medium |
| F-03 | However, bulk quintuple-layer nickelates have not yet been… | 1 | Supported | none | Medium |
| F-04 | So far, however, all nickelate superconductivity has been restricted… | 2 | Partially Supported | Minor | Medium |
| F-05 | multilayer SP-phase nickelates have also been predicted to exhibit… | 1 | Partially Supported | Minor | Low |
| F-06 | Previous theoretical calculations have suggested that… | 1 | Supported | none | Medium |
| F-07 | supports the theoretical prediction that the n = 5 system naturally… | 2 | Partially Supported | Minor | Medium |
| F-08 | Our results establish an unprecedented bulk sample platform for… | 2 | Partially Supported | Major | Medium |
| F-09 | These crystals provide sufficient volume for neutron scattering and… | 1 | Unsupported | Minor | Medium |
| F-10 | This experimental platform also creates a realistic path toward the… | 1 | Unsupported | Minor | Medium |
| G-01 | Nickelate superconductors, sharing a similar electronic environment… | 1 | Supported | none | Medium |
| G-02 | Exploring bulk superconductivity at ambient pressure is therefore… | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhang, J. et al., Large orbital polarization in a metallic square-planar nickelate (arXiv title: Mimicking… | full_text | confirmed |
| C-002 | LaBollita, H. and Botana, A. S., Correlated electronic structure of a quintuple-layer nickelate, Physical… | full_text | confirmed |
| C-003 | Ferenc Segedin, D. et al., Limits to the strain engineering of layered square-planar nickelate thin films,… | full_text | confirmed |
| C-004 | Pan, G. A. et al., Superconductivity in a quintuple-layer square-planar nickelate, Nature Materials 21, 160… | full_text | confirmed |
| C-005 | Johnston, D. C., Elaboration of the alpha-model derived from the BCS theory of superconductivity,… | full_text | confirmed |
| C-006 | Prozorov, R. and Kogan, V. G., Effective demagnetizing factors of diamagnetic samples of various shapes,… | full_text | confirmed |
| C-007 | Ding, X. et al., Critical role of hydrogen for superconductivity in nickelates, Nature 615, 50 (2023) | abstract | confirmed |
| C-008 | Ahn, H.-B., Chen, X. et al., Superconductivity at the metal-insulator phase boundary in a bulk nickelate at… | full_text | confirmed |
| C-009 | Huo, M. et al., Low volume fraction of high-Tc superconductivity in La3Ni2O7 at 80 K and ambient pressure,… | full_text | confirmed |
| C-010 | Zhang, R., Reiss, P., Krajewska, A., Isobe, M., Takagi, H. and Puphal, P., Ambient-pressure… | full_text | confirmed |
| C-011 | Li, Q. et al., Absence of superconductivity in bulk Nd1-xSrxNiO2, Communications Materials 1, 16 (2020) | abstract | confirmed |
| C-012 | Chow, L. E. et al., Bulk superconductivity near 40 K in hole-doped SmNiO2 at ambient pressure, Nature 642,… | abstract | confirmed |
| C-013 | Liu, Y. D. et al., Superconductivity and normal-state transport in compressively strained La2PrNi2O7 thin… | abstract | confirmed |
| C-014 | Pan, G. A. et al., Superconducting phase diagram of multilayer square-planar nickelates, Science 392, 1390… | abstract | confirmed |
| C-015 | Liu, Y. D. et al., Author Correction: Superconductivity and normal-state transport in compressively strained… | full_text | confirmed |
| C-016 | Ferenc Segedin, D. et al., Author Correction: Limits to the strain engineering of layered square-planar… | full_text | confirmed |
| C-017 | Lacorre, Ph., Passage from T-type to T′-type arrangement by reducing R4Ni3O10 to R4Ni3O8 (R = La, Pr, Nd),… | metadata | unverified |
| C-018 | Tallon, J. L., Storey, J. G. and Loram, J. W., Fluctuations and critical temperature reduction in cuprate… | metadata | unverified |
| C-019 | Bean, C. P., Magnetization of high-field superconductors, Reviews of Modern Physics 36, 31 (1964) | metadata | unverified |
| C-020 | Werthamer, N. R., Helfand, E. and Hohenberg, P. C., Temperature and purity dependence of the superconducting… | metadata | unverified |
| C-021 | Carrasco-Alvarez, A. A. et al., Electron-phonon mediated superconductivity in La6Ni5O12 nickel oxides,… | metadata | unverified |
| C-022 | Ko, E. K. et al., Author Correction: Signatures of ambient pressure superconductivity in thin film La3Ni2O7,… | metadata | unverified |
| C-023 | Wang, B.-X. et al., Synthesis and characterization of bulk Nd1-xSrxNiO2 and Nd1-xSrxNiO3, Physical Review Materials 4, 084409 (2020) | metadata | unverified |
| C-024 | Jung, M. C. et al., Electronic structure of higher-order Ruddlesden-Popper nickelates, Physical Review B 105, 085150 (2022) | metadata | unverified |
| C-025 | LaBollita, H. and Botana, A. S., Electronic structure and magnetic properties of higher-order layered nickelates La(n+1)Ni(n)O(2n+2) (n = 4-6), Physical Review B 104, 035148 (2021) | metadata | unverified |
| C-026 | Li, L., Torque Magnetometry in Unconventional Superconductors, PhD thesis, Princeton University (2008) | none | unverified |

## Appendix C: Limits of this review

- Extended Data Tables 1–3 and Extended Data Figs. 1–7 are cited by the paper and were not available; the arXiv record lists no ancillary files and the e-print is the same PDF. The CCDC deposits (2582907, 2582925) were not opened. I did not ask for the missing items (the run was automated). Claims resting only on them are marked Cannot Evaluate (A-06, A-09, C-02, D-12; D-07 is Cannot Evaluate because the Jc of [36] could not be read) or have a lower confidence (A-01, A-02, A-04, A-05, D-08).
- Ten sources are unverified (C-017 to C-026): nine were checked at record level only (the paper's references [23], [29], [39], [18], [27] and [28], the Bean and the Werthamer et al. benchmark papers, and one correction notice) and the thesis [40] could not be reached. No Critical or Major finding rests on them. Where a recalled formula was used (the Werthamer–Helfand–Hohenberg coefficient 0.69, the Pauli limit 1.84 Tc, the θD/50 rule for the T³ law), it is marked as recalled in the text.
- The torque method's source is a thesis [40] that could not be opened; the comparison Jc of [36] could not be read (abstract only).
- The Bean-sphere coefficient (about 17 against the printed 2.5) is my own derivation and was not checked against a source; it is used only for a note on D-06.
- The densities and cell used for the 7 g/cm³ estimate were guessed from the formula unit and are not the paper's.
- "First" claims were checked by searches of the arXiv and Crossref records with a few queries; an earlier report outside those searches cannot be excluded (F-02, A-01).
- I did not look at, and make no statement about, the authors.
