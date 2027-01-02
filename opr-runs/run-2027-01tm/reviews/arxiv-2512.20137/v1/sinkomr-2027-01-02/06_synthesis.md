# Review of "Low temperature magneto-transport and magnetic properties of MnSb2Te4 single crystals"

| | |
|---|---|
| Paper | arXiv:2512.20137v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports structure, Raman, transport, Hall and magnetization data on MnSb2Te4 crystals with transition temperatures of 22 to 45 K. The core measurements hold up: the crystals carry a spontaneous moment, their resistivity maxima and susceptibility features move together from crystal to crystal, and hysteresis is narrow on a tesla scale, with coercivity falling as the resistive transition rises. Several interpretations and numbers do not. The paper's coercive fields (64-209 Oe) are one to two orders of magnitude above those of permalloy, with which the conclusion compares them. Its own 50 K Hall trace implies at least 3.5e20 holes per cm3, not (1-5)e19. No composition was measured, so the statements about defect concentration and stoichiometry are untested. The Raman bands used to argue for Mn/Sb disorder coincide with those of tellurium.

**In plain language.** The authors grew a magnetic material and showed it stays magnetic up to different temperatures in different pieces. It is much harder to demagnetize than the standard soft magnet they compare it with. Some reported numbers do not match their own graphs. Their explanation, atoms sitting on the wrong sites, is reasonable from other work but was not measured here.

## 2. What the paper establishes

- A spontaneous moment and hysteresis in the crystals studied magnetically or by Hall effect (F-02, D-01, D-05), with S.3 saturating near 2 muB per formula unit (E-06) and Hc = 64 Oe (E-05).
- Resistivity maxima that shift up and broaden with field (C-01, C-06).
- Coercivity that falls with rising resistive Tc over four crystals (D-07).
- A 5 T Curie-Weiss analysis giving moments near the Mn2+ value (E-01, E-04), and S.3 features at about 40 K and 19.5 K (D-11).
- p-type conduction (C-08), a calculated phonon spectrum that cannot account for the 263 cm-1 band (B-01, B-03, B-04), and polarization-independent Raman spectra as observed (B-06).
- The background statements checked against sources (A-03, A-04, A-05, A-06).

Comparing transport and magnetometry on the same numbered crystals, and showing polarized Raman spectra against a reference compound, are useful features of the data presented.

## 3. Main problems

### 3.1 Critical

#### I-1: The softness claim and permalloy comparison do not match the measured coercivity (F-06, F-05)

Table 1 gives Hc = 64 to 209 Oe. Fig. 12b shows Hc as the half width, so measured loops are 128 to about 420 Oe wide, which also exceeds the "not exceeding 200 Oe" stated for lower-Tc crystals. Permalloy films have Hc of about 1 to 2.7 Oe [C-005]. The loops are narrow compared with hard magnets, and other work finds weak domain pinning in this compound [C-007], but "comparable to permalloy" does not stand. Resolution: remove the comparison, quote the widths, and give permeability or losses if an application is meant.

### 3.2 Major

#### I-2: Raman evidence does not identify lattice modes or Mn/Sb disorder (A-02, B-02, B-05, B-07, B-08)

The bands at 90, 118, 139 cm-1 coincide with trigonal Te (about 92, 121, 140 cm-1, with second-order features above 260 cm-1) [C-004]. Another group reports similar MnSb2Te4 bands near 125 and 140 cm-1 without testing for Te [C-006]. The line assigned A1g at 139 cm-1 survives crossed polarization (Fig. 4d). Defective Sb2Te3, which holds no Mn, shows the same bands (Fig. 4b). No power series supports the statement that 6-8 mW caused no damage. Tellurium is a hypothesis here, not a demonstrated fact. It would be ruled out if the spectrum were unchanged at below 1 mW on a fresh cleave and differed from a Te reference.

#### I-3: Defect concentration is never measured (C-04, D-04, F-07)

No composition, occupancy or defect density is reported for any crystal, yet trends in Tc, rho(T), the 19.5 K feature and M(H) shape are attributed to it. Published work makes the direction plausible [C-001]. EDS/WDS with refined occupancies on the same crystals would test it.

#### I-4: Carrier density and mobility conflict with the Hall data shown (C-09, C-10)

Calculation: Fig. 7 at 50 K gives rho_xy(1 T) = 1.8 microOhm cm, so n = B/(e rho_xy) = 3.5e20 cm-3 if the slope is ordinary. The paper quotes (1-5)e19. An anomalous contribution of the sign seen at low temperature would raise n further [C-011]. Published crystals give 2.8-6e20 cm-3 at 250 K [C-001] and about 5e20 cm-3 at room temperature [C-003]. A mislabelled axis or two-carrier compensation would change this; raw R_xy with thickness would decide. Mobility follows n. Figs. 5a and 6, both labelled 45 K, also differ tenfold in resistivity (C-02, minor).

#### I-5: The Tc range and record rest on a resistivity maximum and unmeasured composition (F-03, F-04)

The 45 K crystal (Im7) has no magnetometry shown, and no crystal has a composition, so "stoichiometric" is not established. Narrower statement: resistivity maxima range from 22 to 45 K over seven crystals.

#### I-6: "AFM in all samples" is broader than the data (D-03)

Table 1 gives no TN for S.4, and S.5, Im4 and Im7 have no susceptibility data. The feature is shown for S.1 to S.3, clearly for S.1.

## 4. Minor and cosmetic points

- (A-01) A (00l) pattern does not confirm space group or phase purity; no lattice parameters are listed.
- (C-02) Resistivity scales of Figs. 5a and 6 differ by 9.8.
- (C-03) The 19 K break is attributed to AFM order without susceptibility on S.5.
- (C-05, C-07, D-08, D-10) Weak localization, anisotropy-assisted shift, domain size and spin glass are untested suggestions; Hc above the 50 Oe measuring field already splits ZFC and FC.
- (C-11) The 50 Oe loop width cannot be read from Fig. 7.
- (D-06) "Fewer defects" in S.1 is a hedged inference from the shape of M(H), with no composition.
- (D-02) Transport and magnetic Tc agree only within a few kelvin, and S.4 has three features.
- (C-12) The stated loop width of at most 200 Oe is exceeded: Table 1 implies up to about 420 Oe.
- (E-03) The negative Weiss temperature at 5 mT is not a valid paramagnetic result: at 300 K, 1/chi is 65 at 5 mT and 78 at 5 T, and C = 5.16 gives 6.4 muB, above 5.92 muB for spin 5/2 (magnet remanence, a high-Tc impurity or background are candidates). The paper notes the fit is difficult.
- (F-01) The series is not the first: Liu et al. reported MnSb2Te4 crystals from 19 K antiferromagnetism to 24-50 K ferrimagnetism in 2021 [C-001].
- (E-02) A positive Weiss temperature is a paramagnetic-state quantity, not ordering "in high fields".
- (A-07) The 58 K figure could not be checked.
- Cosmetic: Fig. 11 caption swaps the 5 T and 5 mT panels; Fig. 8a prints 10^3 for 10^-3; "Hcrc", "SQUEED", "XRDD2", "0¡x¡2"; [10] repeats [6] and [24] repeats [12]; "R3m" for R-3m; "paramagnetic Mn" named as the internal field in the Hall section.

## 5. Concerns raised at intake

None: standard review; the run was not interactive.

## 6. References

[12], [14] and [6] support the statements checked against them, read as arXiv versions [C-001, C-002, C-003]. [18] could not be opened. [13], [22], [23] and [16] were not opened and no verdict rests on them.

## 7. Methods

Layer stacking is supported by XRD; composition is absent. Raman lacks a power series. Hall analysis does not separate anomalous and ordinary terms. Magnetometry M(H) and the 5 T fit are sound; the 5 mT fit is not. Transition temperatures lack a stated criterion and uncertainty. No data statement.

## 8. What would settle the open questions

1. Cited permalloy value or removal of the comparison (resolves the Critical finding, together with quoting full widths).
2. Raw Hall sweeps, thickness and per-sample rho, n, mu.
3. EDS/WDS and site refinement on all seven crystals.
4. Low-power Raman series with a Te reference.
5. Magnetometry and Arrott analysis on Im7 and the other unmeasured crystals.
6. Degaussed low-field and 300 K M(H) measurements.

The smallest set for the Critical finding is item 1.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-02: crystals are ferromagnetic | established |
| F-03: Tc 22 to 45 K | established in part |
| F-04: 45 K record for stoichiometric bulk | established in part |
| F-05: soft ferromagnet of practical interest | established in part |
| F-06: coercivity comparable to permalloy | contradicted |
| D-03: AFM signs in all samples | established in part |
| F-07: AFM due to phases of differing defect content | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | structure from XRD | 1 | Partially Supported | Minor | High |
| A-02 | no laser damage | 2 | Unsupported | Major | Medium |
| A-03 | prior AFM report | 1 | Supported | none | High |
| A-04 | n-p crossover | 1 | Supported | none | High |
| A-05 | defect ferromagnetism | 1 | Supported | none | High |
| A-06 | 50 K film | 1 | Supported | none | High |
| A-07 | 58 K crystals | 1 | Cannot Evaluate | Minor | Low |
| B-01 | calculated modes | 1 | Supported | none | Medium |
| B-02 | mode assignment | 2 | Unsupported | Major | Medium |
| B-03 | 263 cm-1 mode | 1 | Supported | none | High |
| B-04 | Mn at high frequency | 1 | Supported | none | Medium |
| B-05 | Mn-replaced areas | 2 | Unsupported | Major | High |
| B-06 | no polarization dependence | 1 | Supported | none | High |
| B-07 | disorder from polarization | 2 | Unsupported | Major | Medium |
| B-08 | Raman confirms defects | 2 | Unsupported | Major | Medium |
| C-01 | resistance maximum | 1 | Supported | none | Medium |
| C-02 | resistivity of the 45 K sample | 1 | Contradicted | Minor | High |
| C-03 | 19 K break and AFM phase | 2 | Partially Supported | Minor | Medium |
| C-04 | upturn confirms defect link | 2 | Unsupported | Major | High |
| C-05 | weak localization | 2 | Unsupported | Minor | Medium |
| C-06 | field shifts maximum | 1 | Supported | none | High |
| C-07 | mechanism of the shift | 2 | Unsupported | Minor | Medium |
| C-08 | p-type | 1 | Supported | none | Medium |
| C-09 | hole concentration | 2 | Contradicted | Major | High |
| C-10 | mobility | 2 | Unsupported | Major | Medium |
| C-11 | narrow Hall loop, Im4 | 1 | Cannot Evaluate | Minor | Medium |
| C-12 | loop width of lower-Tc samples | 2 | Contradicted | Minor | High |
| D-01 | S.3 highest Tc | 1 | Supported | none | High |
| D-02 | transport and magnetic Tc agree | 2 | Partially Supported | Minor | High |
| D-03 | AFM signs in all samples | 2 | Partially Supported | Major | High |
| D-04 | AFM weight and defect concentration | 2 | Unsupported | Major | Medium |
| D-05 | only S.1 deviates | 1 | Supported | none | High |
| D-06 | S.1 has fewer defects | 2 | Unsupported | Minor | Medium |
| D-07 | coercivity against Tc | 1 | Supported | none | High |
| D-08 | larger domains | 2 | Unsupported | Minor | Medium |
| D-09 | ZFC and FC coincide | 1 | Supported | none | Medium |
| D-10 | spin-glass-like phases | 2 | Unsupported | Minor | Medium |
| D-11 | S.3 transition temperatures | 1 | Supported | none | High |
| E-01 | high-field Curie-Weiss parameters | 1 | Supported | none | Medium |
| E-02 | positive theta | 2 | Partially Supported | Minor | Medium |
| E-03 | negative theta means weak-field AFM | 2 | Contradicted | Minor | High |
| E-04 | effective moment | 1 | Supported | none | Medium |
| E-05 | coercivity of S.3 | 1 | Supported | none | Medium |
| E-06 | saturation moment | 1 | Supported | none | High |
| F-01 | first wide-Tc series | 3 | Contradicted | Minor | High |
| F-02 | crystals are ferromagnetic | 2 | Supported | none | Medium |
| F-03 | Tc range | 2 | Partially Supported | Major | High |
| F-04 | record for stoichiometric bulk | 3 | Partially Supported | Major | High |
| F-05 | soft ferromagnet | 2 | Partially Supported | Major | Medium |
| F-06 | comparable with permalloy | 3 | Contradicted | Critical | High |
| F-07 | AFM due to phases | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Liu et al., PRX 11, 021033 | full_text (arXiv) | corrected |
| C-002 | Wimmer et al., Adv. Mater. 33, 2102935 | full_text (arXiv) | confirmed |
| C-003 | Yan et al., PRB 100, 104409 | full_text (arXiv) | confirmed |
| C-004 | Manjón et al., J. Mater. Chem. C 9, 6277 | full_text (arXiv) | confirmed |
| C-005 | Kateb et al., arXiv:1903.00105 | full_text | corrected |
| C-006 | Li et al., arXiv:2104.00898 | full_text | corrected |
| C-007 | Ge et al., arXiv:2101.07892 | full_text | confirmed |
| C-008 | Sahoo et al., Mater. Today Phys. 38, 101265 | metadata | unverified |
| C-009 | Webb et al., arXiv:2308.16806 | full_text | confirmed |
| C-011 | Nagaosa et al., Rev. Mod. Phys. 82, 1539 | full_text (arXiv) | confirmed |
| C-012 | Mugiraneza and Hallas, tutorial, arXiv:2205.07107 | full_text | confirmed |

## Appendix C: Limits of this review

- No supplementary material exists or was referred to; no raw data.
- [18], [23], [13], [16], [22] were not read; some hosts were refused by the session's network policy.
- Journal versions of preprints read on arXiv were not opened.
- The journal version of the paper under review was not compared; this review is of arXiv v1.
- The permalloy benchmark is thin-film data; bulk permalloy values were not opened.
- Values read from plots carry the stated reading uncertainties.
