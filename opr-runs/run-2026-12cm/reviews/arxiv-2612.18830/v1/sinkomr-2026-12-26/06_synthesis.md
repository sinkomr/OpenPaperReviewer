# Review of "Interfacial vitrification dominates plant-protein adsorption at air-water interfaces: a paradigm shift with implications for the protein transition"

| | |
|---|---|
| Paper | arXiv:2612.18830, v1 |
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

The paper reports AFM of transferred films, in-situ GISAXS and temperature-dependent adsorption curves for six pulse globulin extracts, and concludes that their air–water interfaces vitrify, that this is governed by short-range surface interactions, and that the unfolding-and-gelation picture is wrong. The measurements show heterogeneous films that differ between proteins and keep changing over hours. They do not show vitrification. No mechanical property or dynamics of a formed film is measured, and the step from fitted adsorption exponents to "glass, not gel" does not follow (D-07). The reported temperature laws were built into the fit (D-04, D-08). The most important reason is that no measurement here is shown to come out differently for a gel.

**In plain language.** The authors looked at how proteins from beans and lentils form a skin on water. The pictures and X-ray data show a patchy skin that slowly changes. The paper says the skin behaves like a glass and not like a jelly, but it never pushes on the skin or watches how its parts move, so it cannot tell the two apart.

## 2. What the paper establishes

- The three common-bean extracts show closely similar gel banding (A-01) and, on average, lower zeta-potential magnitude than the other three, with BBG not separated statistically from LG and MBG (A-02).
- Transferred films differ visibly between proteins (B-01), and in the common beans junction and skeleton density rise and length scales fall with surface pressure (B-02). The textures resemble phase-separation patterns (B-04).
- Globule-sized features of about 10 nm persist (B-06).
- In-situ GISAXS shows early changes in near-specular intensity (C-02) and, for five proteins, an empirical two-slope form of the Yoneda cut (C-03).
- Fitted exponents are mostly below 1 (D-05).

Methods done well: in-situ scattering to complement dried films, detector limits for BBG and systematic fit misfits stated, raw adsorption curves with replicate counts and standard deviations, temperature-corrected clean-surface tension, and disclosed fit constraints.

## 3. Main problems

### 3.1 Critical

#### I-1: Vitrification is not demonstrated (D-07, E-01, E-04)

The case for a glass over a gel is that fitted exponents are mostly below 1, while gels are said to give compressed exponentials near 1.5 (p. 13). The paper words its result as "consistent with" a glass. The fitted curve is the rise of surface pressure during adsorption, not a relaxation or correlation function of a formed film. The compressed forms in the literature concern scattering correlation functions of particular colloidal gels [C-002, C-003], and one of those sources also derives sub-unity exponents in other regimes. Ref. 29, cited for the 1.5 value, is a gas-sorption scattering study of an aerogel with no relaxation content [C-001]. The paper's ref. 12 finds stretched relaxation at protein interfaces, attributes it mainly to exchange of momentum with the bulk, and calls them disordered viscoelastic solids [C-004]. No modulus, yield, particle motion or waiting-time dependence is measured. The claimed reshaping of understanding rests on this, and a soft-glass description of a protein monolayer was published in 2003 on rheological evidence [C-005].

To resolve: interfacial rheology (frequency sweeps during film growth, step strain at several ages, a gel-point criterion such as [C-012]) on these films, with a known gel-forming protein for comparison.

#### I-2: Neither gelation nor unfolding is ruled out (E-03)

No gel test is made. Against unfolding the evidence is the lateral size of selected AFM features, and the Discussion states that conformation was not directly established (p. 18). Nothing observed excludes a network of intact globules. The cited cruciferin study reports retained trimers together with a gel-like interface, at an oil–water boundary [C-006]; the earlier pulse-protein study cited in the Introduction reports heterogeneous network structures, for lentil and faba bean mostly of intact globulins [C-007].

To resolve: a conformational probe at the interface together with the rheology of I-1.

#### I-3: No evidence that short-range interactions govern (E-02)

No interaction is varied. Zeta potential and a hydrophobicity index are reported but not related to any dynamic quantity.

To resolve: film dynamics under a salt series and controlled surface modification of one protein.

### 3.2 Major

#### I-4: Temperature laws and trends are inputs of the fit (D-04, D-08)

The fit penalizes departures from Arrhenius (β) and VFT (α) forms, forces both times to decrease with temperature and confines T0 to −10…5 °C (pp. 31–32, 62). The points in Supplementary Fig. 12d,e lie on the curves. For the example (KBG), B = 5.12 K and T0 = 271.13 K, so D = B/T0 ≈ 0.019 and τ_α changes only from about 5.3×10³ s to 4.6×10³ s between 20 and 60 °C. Calculation from those values:

- τ(T) = τ0 exp[B/(T − T0)], with τ0 = 4232 s.
- 5 °C: T − T0 = 7.02 K, τ = 4232 × e^0.729 = 8.8×10³ s.
- 60 °C: T − T0 = 62.02 K, τ = 4232 × e^0.0826 = 4.6×10³ s.

That is not the steep super-Arrhenius slowdown of the usual picture of vitrification [C-010], and in Fig. 4a no protein’s τ_α changes by more than about 1.25-fold from 20 to 60 °C. The β activation energy of the example (6 kJ/mol) is below the range Johari and Goldstein report for molecular glasses (21–50 kJ/mol) [C-011]; from Fig. 4d it ranges from near zero (PPG) to about 24 kJ/mol (LG, inside that range), so this is context only. The paper states the constraints; what is not shown is that the data follow these laws without them.

To resolve: unregularized fits temperature by temperature with profile-likelihood uncertainties.

#### I-5: The adsorption model is not validated (D-01, D-02)

Surface pressure is already about 13 mN/m at 2 s in the example, and up to about 25 mN/m in other raw curves, where π ∝ √t from dilute diffusion theory [C-013] is not expected to hold (the √t law itself is not stated in the abstract read); no comparison with a diffusion coefficient is made. Only one of 42 fits is shown, and no R² or RMSE table is given.

To resolve: all fit overlays and residuals, t_c, k_d and c for every curve, and a transport test.

#### I-6: GISAXS does not carry the structural reading (C-01, C-04, C-06)

The ratio maps extend to lengths above 10⁴ nm while the stated resolution limit is q = 0.003 Å⁻¹ (about 209 nm). Each exponent is fitted over about 0.6 decade, some m1 values fall below the 3–4 surface-fractal window, and m1, m2 and L_break hardly change from π ≈ 0 to 23 mN/m. A signal that does not change is not by itself evidence of kinetic arrest. No blank, repeat or radiation-damage test is reported.

To resolve: protein-free compression through the same pipeline, repeats on fresh spots, a physical scattering model.

#### I-7: Ageing may be accumulation, not rearrangement (B-05)

At a constant 12 mN/m the protein-rich area of BBG rises from about 23 % to 66 % and of KBG from 35 % to 70 % in 2 h (Fig. 1g); PBG does not change. Protein remains in the subphase while barriers hold the pressure, and trough area and adsorbed amount are not reported.

To resolve: barrier-area traces and ellipsometry or reflectivity during a hold on a protein-free subphase.

#### I-8: Surface chemistry as the main target is not shown (E-08)

No foam or emulsion property is measured and no surface descriptor is related to an interfacial parameter. Soluble-protein concentration may differ up to about 1.6-fold between extracts (calculated from Supplementary Table 1, if 0.1 % means extract powder; the methods are not explicit for all experiments), and the common beans also differ in extraction route. The narrower statement that stands: the common beans differ despite similar banding, so surface chemistry is worth testing.

## 4. Minor and cosmetic points

- BBG's charge is not significantly different from LG or MBG (A-02).
- LG is not densely packed at 13 mN/m by the paper's area metric and does change (B-03).
- Lateral particle size cannot exclude partial unfolding (B-07).
- Time scales come from a fit bounded by 10 s and 10,800 s; LG at 5 °C sits at the bound (D-03).
- Λ does not fall from 1.2 for BBG; it stays near 0.5 (C-05).
- LG and MBG also have n_α well above 1 at 10 °C (D-06).
- The rising α share does not show faster collective motion (D-09).
- Earlier glass descriptions of protein layers are not cited (E-05); the film-thickness part of E-06 could not be checked.
- Batch-variation cause is stated without data (E-09); the electrostatic explanation is confounded (E-10).
- The three-stage mechanism is offered as a proposal; lateral phase separation is inferred from dried-film texture and the freeing of area by relaxation is not observed (E-07).
- Cosmetic: "(551 words)" in a heading (p. 12); "Table 1" cited but absent (p. 15); Fig. 5 cited for the model of Fig. 6 (p. 17); size cut-off in pixels² (p. 27) and nm² (p. 69).

## 6. References

Ref. 34 supports its use in part and ref. 35 in part: both concern correlation functions of gels. Ref. 29 supports the surface-fractal rule and not the relaxation criterion [C-001]. Ref. 12 supports stretched relaxation and offers another origin for it. Ref. 38 concerns oil–water, not air–water [C-006]. Refs. 15 and 17 support "solid-like" in abstract; the thickness time course was not checked. Refs. 5 and 37 could not be read.

## 7. Methods

Sound: in-situ scattering, disclosed constraints and limitations, replicated raw adsorption data. Gaps: possibly unequal soluble-protein concentration and mixed extraction routes; no transfer ratios or film-level statistics; no GISAXS blank, repeat or damage test; regularized fits without model comparison; no mechanical measurement; no data or code availability statement.

## 8. What would settle the open questions

The first two form the smallest set that would resolve the Critical findings.

1. Interfacial shear and dilatational rheology on all six films during formation and at several ages, with a known gel former as comparison (I-1, I-2).
2. Film dynamics and structure under a salt series and surface modification of one protein, with a conformational probe (I-2, I-3).
3. Unregularized, per-temperature, per-replicate adsorption fits with model comparison (I-4, I-5).
4. Trough-area and adsorbed-amount records during holds (I-7).
5. GISAXS blanks, repeats and a damage test (I-6).
6. Matched protein concentration and one extraction route (I-8).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: plant proteins form glass-like interfaces | not established |
| E-02: vitrification governed by short-range interactions | not established |
| E-03: unfolding and 2D-gel assumption is incorrect | not established |
| E-04: the study reshapes the mechanistic understanding | not established |
| E-08: surface chemistry is the main target | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Common beans have similar composition | 1 | Supported |  | High |
| A-02 | Common beans have lower charge | 1 | Partially Supported | Minor | High |
| B-01 | Distinct morphologies | 1 | Supported |  | High |
| B-02 | Compression trends in common beans | 2 | Supported |  | Medium |
| B-03 | LG, MBG, PPG dense and nearly unchanged | 1 | Partially Supported | Minor | Medium |
| B-04 | Textures resemble phase separation | 1 | Supported |  | Medium |
| B-05 | Rearrangement at constant pressure | 2 | Partially Supported | Major | Medium |
| B-06 | Particle sizes unchanged | 1 | Supported |  | Medium |
| B-07 | No extensive unfolding | 2 | Partially Supported | Minor | Medium |
| C-01 | Small scales static, large scales grow | 2 | Partially Supported | Major | Medium |
| C-02 | Onset below 3 mN/m | 1 | Supported |  | Low |
| C-03 | Two power-law regimes | 2 | Supported |  | Medium |
| C-04 | Two structural levels from exponents | 2 | Unsupported | Major | Medium |
| C-05 | Anisotropy falls in all proteins | 1 | Contradicted | Minor | High |
| C-06 | Small units arrested early | 2 | Unsupported | Major | Medium |
| D-01 | Diffusion-controlled start | 2 | Unsupported | Major | Medium |
| D-02 | Model describes all curves | 2 | Cannot Evaluate | Major | High |
| D-03 | Two time scales | 2 | Partially Supported | Minor | Medium |
| D-04 | Arrhenius β and VFT-like α | 3 | Partially Supported | Major | Medium |
| D-05 | Exponents mostly below 1 | 1 | Supported |  | High |
| D-06 | Only PPG exceeds 1 | 1 | Contradicted | Minor | High |
| D-07 | Stretched means glass, not gel | 3 | Unsupported | Critical | High |
| D-08 | Heating shortens both times | 2 | Unsupported | Major | High |
| D-09 | Heating raises α share | 2 | Partially Supported | Minor | Medium |
| E-01 | Glass-like interfaces | 3 | Unsupported | Critical | High |
| E-02 | Short-range interactions govern | 3 | Unsupported | Critical | High |
| E-03 | Unfolding/gel assumption is wrong | 3 | Unsupported | Critical | High |
| E-04 | Paradigm shift | 3 | Unsupported | Critical | Medium |
| E-05 | Gelation rarely questioned | 2 | Partially Supported | Minor | Medium |
| E-06 | Prior solid-like layers | 1 | Cannot Evaluate | Minor | Medium |
| E-07 | Three-stage mechanism | 3 | Unsupported | Minor | Medium |
| E-08 | Surface chemistry is the main target | 3 | Partially Supported | Major | Medium |
| E-09 | Patch variation causes batch variation | 2 | Unsupported | Minor | Medium |
| E-10 | Electrostatics explain morphology | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Vu et al. (doi:10.1107/S1600576724006794) | full_text | confirmed |
| C-002 | Cipelletti et al. (doi:10.1103/PhysRevLett.84.2275) | abstract | confirmed |
| C-003 | Bouchaud and Pitard (doi:10.1140/epje/i2002-10075-3) | full_text | confirmed |
| C-004 | Sagis et al. (doi:10.1038/s41598-019-39761-7) | abstract | confirmed |
| C-005 | Cicuta (doi:10.1103/PhysRevLett.90.236101) | full_text | confirmed |
| C-006 | Holderer et al. (doi:10.1002/admi.202500368) | abstract | confirmed |
| C-007 | Shen et al. (doi:10.1016/j.foodhyd.2024.110313) | abstract | confirmed |
| C-008 | Ma et al. (doi:10.1016/j.foodhyd.2024.110783) | abstract | confirmed |
| C-009 | Shen et al. (doi:10.1016/j.foodhyd.2024.110792) | abstract | confirmed |
| C-010 | Cangialosi (doi:10.1002/pol.20230850) | abstract | confirmed |
| C-011 | Johari and Goldstein (doi:10.1063/1.1674335) | abstract | confirmed |
| C-012 | Winter and Chambon (doi:10.1122/1.549853) | abstract | confirmed |
| C-013 | Ward and Tordai (doi:10.1063/1.1724167) | abstract | corrected |
| C-014 | Renaud (doi:10.1016/j.surfrep.2009.07.002) | metadata | unverified |
| C-015 | Graham and Phillips (doi:10.1016/0021-9797(79)90048-1) | none | unverified |
| C-016 | Wierenga and Gruppen (doi:10.1016/j.cocis.2010.05.017) | none | unverified |

## Appendix C: Limits of this review

- Refs. 5 and 37 were not opened; publisher, OpenAlex and arXiv routes gave nothing.
- Several repository hosts (edepot.wur.nl, DORA, Utrecht) were blocked by the session's network settings, so refs. 15, 16, 17 and 38 rest on abstracts.
- Sources read only as preprints: refs. 35 and the 2003 soft-glass paper. No Critical finding rests on either alone.
- Ref. 29 and ref. 12 were read through a fetch sub-agent.
- The GISAXS benchmark item (C-014) is unverified judgement, as are the AFM and fitting checklist items.
- "Source Data Fig. 4", raw data and code were not available.
- Figure values were read by eye from rendered pages; Fig. 4 at 300 dpi.
- AFM panels were not compared pixel by pixel.
