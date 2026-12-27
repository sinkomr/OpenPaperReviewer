# Review of "Multiscale magnetometry reveals ferrimagnetism in single-crystalline flakes of a two-dimensional metal-organic framework"

| | |
|---|---|
| Paper | arXiv:2612.15430, version v1 (submitted 9 December 2026) |
| Notices on the paper | none found (arXiv listing opened 2026-12-19; no correction, retraction or ancillary file) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high (phases 0 to 6). Phase 7 by a separate sub-agent, Claude Sonnet 5.5 (claude-sonnet-5-5); effort: none exposed |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

**Limits stated first.** The Supporting Information (Figs. S1 to S8, Table S1) was not available, so five claims are Cannot Evaluate. Outside sources were read at abstract level at most (one at record level), because the publishers' pages and open-access hosts were not reachable from this environment; no verdict of Contradicted or Critical rests on an outside source.

## 1. Summary

The paper studies the layered iron-chloranilate framework [N(CH3)4]2[Fe2CA3] with three magnetic probes: SQUID magnetometry of an oriented assembly of crystals, reflective magnetic circular dichroism (RMCD) of one 58 nm flake, and scanning NV microscopy of a 55 nm flake. It reports a c-axis easy axis, magnetic hysteresis in the flake up to about 70 K (against 25 K for powder and 52 K for the ensemble), and edge-versus-interior contrast in the NV images that it reads as an enhanced edge coercivity. The easy axis and the existence of hysteresis in the flake hold. The title claim of ferrimagnetism is assumed from earlier work and not tested; the "higher ordering temperature" compares three different criteria on different samples, with the flake's value at the top of the measured range; the SQUID coercive field (about 0.55 T) is five to eight times the RMCD one (0.07 to 0.10 T) without comment, so the three scales are not connected; and the NV images are not shown to be local reversal. The most important reason is that the three measurements are on different samples, with different protection and unreported solvent content, and are not compared like for like.

**In plain language.** The authors measured the magnetism of a layered crystal built from iron and organic molecules at three scales, from a bundle of crystals down to the edge of one thin flake. The results show that the material is magnetically ordered with a preferred axis perpendicular to its layers. The claims that it is a ferrimagnet, that thin flakes order at a higher temperature than the bulk, and that the edges of the flake switch differently from the middle go further than the data allow, mainly because the three measurements were not made under comparable conditions and disagree on how strong a field is needed to reverse the magnetization.

## 2. What the paper establishes

- **A c-axis easy axis in the oriented ensemble (B-03, B-04, B-07, B-08, B-09).** Three independent features agree: a 180°-periodic angle scan with its maximum along c, a square c-axis loop with remanence about 0.9 of the moment at 15 kOe, and ZFC moments three to five times larger along c. The effect is far above the substrate background (B-03). The coercive field, near 5.5 kOe at 2 K, is the same at all three angles (B-09).
- **Hysteresis in one h-BN-encapsulated flake from 2 K to at least 66 K (C-01, C-03, C-05, C-09, C-10).** The coercive field first rises to about 0.10 T near 14 K and then falls smoothly by a factor of two per 16.5 K (recomputed from Fig. 3d: 16.6 K). This shows a net-moment magnetic state in the flake (C-03), without separating long-range order from a blocked state.
- **A field-dependent iso-B pattern in one flake in which rim and interior differ between 0.1 and 0.5 T (D-04 to D-06).** As an observation of the images this holds (D-07 covers what it means).
- **Sample handling.** The authors state and show that the material degrades on cycling (A-10) and handle the flakes under h-BN in a solvent- and oxygen-free transfer; the iso-B limitation (images are not a field map) is stated (D-02). These are described as what the paper reports, not as a judgement of the authors.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form its evidence supports.

### 3.2 Major

#### I-1: Ferrimagnetism is assumed, not tested (E-01)

The title and abstract say "we establish ferrimagnetism". The data (Figs. 2 and 3) show a net moment, hysteresis and a c-axis easy axis; they do not distinguish a ferrimagnet from a ferromagnet or a canted antiferromagnet. The assignment comes from a schematic (Fig. 1a) and from earlier work on powder (A-05), whose source (ref. 37) could be read only as an abstract that gives no magnetic data [C-002]; ref. 36's abstract calls the compound a "candidate for 2D magnetic order" and says nothing about the type of order [C-001]. A test is possible with the paper's own numbers if the mass were known: with Fe(III) S = 5/2 and two radical ligands S = 1/2 per formula unit, antiparallel alignment gives 8 μB per formula unit and parallel 12 μB (a factor of 1.5; about 130 µg against 90 µg for the 0.0066 emu measured). The paper gives no mass or moment per formula unit. The two XMCD papers cited as showing ferrimagnetic order in monolayer MOFs describe ferromagnets in their abstracts [C-003, C-008] (A-02, Minor). *Resolved by* a mass-normalised saturation moment or an element-specific probe (XMCD).

#### I-2: The "higher ordering temperature" compares unlike quantities on unlike samples (E-02, C-07)

TRMCD ≈ 70 K is the temperature at which RMCD hysteresis can no longer be resolved. It is the highest temperature measured, and Fig. 3d shows HC ≈ 0.009 T at 70 K on a smooth exponential that never reaches zero (C-06, C-07). It is compared with Tord ≈ 52 K (a derivative minimum at low field, visible at 10 and 100 Oe only, B-11) and Tc ≈ 25 K (a χT maximum from a source that could not be read, A-05); the paper says the criteria differ (p. 4). The ensemble was a PPC-covered assembly cooled many times (A-12); the flake was h-BN-capped and cooled once. In the related frameworks of refs. 38 and 39, solvation changes Tc by a factor of three (26 K and 80 K) and reduction raises it to 105 K [C-006, C-007]; the paper does not state the solvent content of its crystals, although the authors' own earlier paper names the compound as a DMF solvate [C-002]. Surface reduction, offered as the explanation (E-04), is untested. What stands: hysteresis persists to about 66 K in this flake, above the ensemble's ZFC maximum (about 30 K) and dM/dT feature (52 K). *Resolved by* one criterion (for example the temperature at which hysteresis vanishes) on the ensemble and on flakes, loops above 70 K, a stated laser power and the sample's solvent content.

#### I-3: The ensemble and the local measurements are not connected (E-05)

"These findings connect ensemble magnetic properties with local magnetization reversal." The coercive field of the oriented ensemble is about 5.5 kOe (0.55 T) at 2 K at all angles (Fig. 2c); that of the flake is about 0.068 T at 2 K and at most about 0.10 T (Fig. 3d), five to eight times smaller (0.55/0.068 = 8.1; 0.55/0.10 = 5.5). The c-axis loop of the ensemble is square (remanence about 0.9); the RMCD loop at 2 K is slanted, not saturated at 0.8 T and has a remanence of about one sixth of its 0.8 T value (Fig. 3a: about 0.056 % of 0.34 %). Read directly from the loop, its zero crossings lie at about ±0.043 T (the paper's 0.068 T comes from an extraction in Fig. S7, not supplied), which would make the ensemble value about 13 times larger. The SNVM interior switches near 0.1 T on the paper's reading (D-08). The paper does not mention the difference. The samples differ in thickness (58 nm against crystals above 100 μm), protection, probe depth (C-08 is asserted) and thermal history. *Resolved by* measuring the same loops on the same kind of sample by SQUID and RMCD, with flakes of several thicknesses.

#### I-4: The NV images are not shown to be local reversal or edge coercivity (D-07, D-08)

The iso-B images (Fig. 4d) show one flake in one sweep direction, with a bright rim and dimmer interior at 0.1 to 0.5 T. Iso-B contrast is not a field map (D-02, as the authors say); a uniformly magnetized flake has stray field concentrated at its edges; no stray-field model is shown; the microwave frequency per image is not given although the NV resonance moves by up to about 28 GHz per tesla (field along the NV axis) over the 2 T range; the images show a drift of about 1 μm; and the features are micron-sized, not nanoscale. Without a mapping from brightness to magnetization the same images could also be read as edge regions switching first. The supporting citation for the method (refs. 50, 51) could not be matched to iso-B imaging from the abstracts [C-013, C-014]. *Resolved by* a stray-field forward model, the frequency per image, the reverse sweep and a second flake.

## 4. Minor and cosmetic points

- A-02: the abstracts of refs. 19 and 32 describe ferromagnets, where the paper says ferrimagnetic [C-003, C-008].
- A-07: ref. 39 reports a solvent-induced Tc switch, not an enhancement on ligand reduction [C-007].
- A-12: one cryogenic cycle per sample does not fit the SQUID assembly's nine ZFC curves and several loops.
- B-02, B-05, B-06, B-11, B-12: alignment spread not quantified; the fourfold term has no fit statistic; the fit residual is attributed to an ensemble effect without a test; "52 K" is visible at low field only; the peak shift is explained without a test.
- C-04, C-06, C-08, C-11: the 1 T RMCD map disagrees with Fig. 3a in sign and size and has off-flake artefacts as large as the flake signal; HC is nonzero at 70 K in Fig. 3d where the text says no hysteresis is resolved; the probe depth is asserted; the 2–10 K anomaly is a speculation.
- D-01, D-03, D-09: the resolution is stated without a measurement; the image cited for 0.1 T contrast (Fig. 4c) is a noisy PL map; the edge mechanisms are untested.
- E-03, E-04, E-06, E-07, E-08: the explanation of the definitions, the surface-reduction proposal, the priority claim, the "multiscale approach" claim and the outlook go further than the data.
- Cannot Evaluate for lack of the Supporting Information: A-05, A-06, A-09, A-11, A-13.
- The equation of the Hc(T) fit and several symbols are garbled in the PDF's text layer (not in the figure).
- No data or code availability statement.
- The paper's compound is named without solvent; ref. 37's title includes ·7DMF.

## 5. Concerns raised at intake

Not applicable: standard review; no concerns were given.

## 6. References

Read at abstract level (full texts were not reachable): ref. 36 supports the easy axis (Supports); ref. 37 could not be checked for the 25 K value (Could not access); refs. 38 and 39 support the reduction and solvent dependence of Tc in related frameworks but not in the way the paper uses them together (Supports in part), and also report a solvation effect that the paper omits; refs. 47 and 48 support an exponential domain-wall coercive field in garnets (Supports in part); ref. 52 supports NV imaging of 2D magnets (Supports); refs. 50 and 51, cited for the iso-B mode, could not be matched from their abstracts (Could not access); refs. 19 and 32, cited for ferrimagnetic order by XMCD, describe ferromagnets in their abstracts (Does not support; Contradicts). The record check (Phase 7, repeated on all 16 sources of the table) found 15 matching and one first-author difference (ref. 32: the paper prints "Neziri, E. I.", the record lists "Isufi Neziri"), which is a name-form difference and was corrected in the table. Ref. 21 (C-016), the source for the antiferromagnetic flakes in A-02, was checked at record level only (unverified); the abstract read for A-02 and A-03 is that of ref. 25 (C-015). Ref. 5 (Huang et al., C-010) was read in its arXiv abstract: Kerr-effect microscopy of CrI3, not RMCD as such. Where the full text could change a verdict, the claim block says so.

## 7. Methods

Nine topics (05_methods.md). Sound: the design of the ensemble angle scan and loops for the easy axis (the background is about 2 % and isotropic, so the effect is robust), the h-BN encapsulation and dry-transfer approach for an air-sensitive material, and the authors' statement that iso-B contrast is not quantitative. Gaps: no mass normalisation or background statement for the SQUID sample, no laser power or noise floor for RMCD, no stray-field model or frequency per image for SNVM, no solvent content, no repeat flakes, no uncertainties, and the missing Supporting Information.

## 8. What would settle the open questions

Smallest set that would resolve the Major findings is marked ★.

1. ★ A mass-normalised saturation magnetization (8 versus 12 μB per formula unit), or XMCD, for the ferrimagnetic arrangement (I-1).
2. ★ SQUID and RMCD loops on the same kind of sample, with one definition of the ordering temperature, loops above 70 K and a stated laser power (I-2, I-3).
3. ★ Solvent content (thermogravimetric analysis) and Raman of both sample types before and after each run (I-2).
4. A stray-field forward model of the NV images with the microwave frequency per image, a reverse sweep and a second flake (I-4).
5. Fit statistics for the fourfold term, dM/dT plots with the field and orientation stated, and the alignment spread (B-02, B-05, B-11).
6. The Supporting Information and the raw data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: SQUID of oriented crystals reveals pronounced easy-axis anisotropy | established |
| C-03: RMCD confirms magnetic ordering in an individual flake | established |
| D-07: SNVM resolves inhomogeneous magnetization reversal at the nanoscale | established in part |
| D-08: SNVM suggests enhanced coercivity near the flake edges | established in part |
| E-01: ferrimagnetism established in the flakes | established in part |
| E-02: higher ordering temperature in the flake than in the ensemble | established in part |
| E-05: ensemble properties connected with local reversal | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | existing 2D magnets are primarily inorganic materials,10–14 whose compositions and structures … | 1 | Supported | none | Medium |
| A-02 | antiferromagnetic order has been observed in thin flakes of Fe(5-chlorobenzimidazole)2,21 and … | 1 | Partially Supported | Minor | Medium |
| A-03 | Their spin centers, magnetic exchange pathways, and magnetic anisotropy can be … | 1 | Supported | none | Medium |
| A-04 | within the 2D anionic planes, iron centers are arranged in a … | 1 | Supported | none | Low |
| A-05 | Antiferromagnetic coupling between Fe 3+ centers (S = 5/2) and partially … | 2 | Cannot Evaluate | Minor | Low |
| A-06 | Full reduction of the ligand improves Curie temperature to approximately 87 … | 2 | Cannot Evaluate | Minor | Low |
| A-07 | Related iron-quinoid frameworks exhibit similar enhancement of the magnetic ordering temperature … | 2 | Partially Supported | Minor | Medium |
| A-08 | Such a wide spacing, together with the counter-cations, limits the interlayer … | 1 | Supported | none | Medium |
| A-09 | The resulting hexagonal crystals (Figure 1d) showed a powder X-ray diffraction … | 1 | Cannot Evaluate | Minor | Low |
| A-10 | Despite the h-BN capping, the flakes remained susceptible to degradation after … | 1 | Supported | none | Medium |
| A-11 | the Raman band near 1600 cm −1, assigned to the quinone … | 2 | Cannot Evaluate | Minor | Low |
| A-12 | air exposure was minimized and each sample underwent only one complete … | 1 | Partially Supported | Minor | Medium |
| A-13 | The flake was approximately 5 μm across (Figure 3a, inset) and … | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | Previous studies established a pronounced magnetization easy axis perpendicular to the … | 1 | Supported | none | Medium |
| B-02 | we aligned several tens of FeCA single crystals (each with lateral … | 1 | Partially Supported | Minor | Medium |
| B-03 | Superconducting quantum interference device (SQUID) magnetometry of an ensemble of oriented … | 2 | Supported | none | High |
| B-04 | The angle dependence is dominated by the twofold component, consistent with … | 1 | Supported | none | High |
| B-05 | Although small, the fourfold component improves the fit (Figure 2a,b) and … | 1 | Unsupported | Minor | Medium |
| B-06 | the observed fitting discrepancy is likely a manifestation of this ensemble … | 1 | Unsupported | Minor | Medium |
| B-07 | The fitted magnetic moments are M(H ∥ c) ≈ 0.0066 emu … | 1 | Supported | none | High |
| B-08 | When θ = 0° (H ∥ c), the hysteresis is relatively … | 1 | Supported | none | High |
| B-09 | The apparent coercive fields extracted from these hysteresis are consistently HC … | 1 | Supported | none | High |
| B-10 | the ZFC curves exhibit a broad maximum near 31.7 K at … | 1 | Supported | none | Medium |
| B-11 | A separate, more rapid decrease in magnetic moment occurs at approximately … | 2 | Partially Supported | Minor | Medium |
| B-12 | The shift of peak temperature (Tpeak) to lower temperatures with increasing … | 1 | Unsupported | Minor | Medium |
| C-01 | at 2 K the FeCA flake exhibits a distinct RMCD hysteresis … | 1 | Supported | none | Medium |
| C-02 | The sign of ΔRMCD signal reverses when the field orientation is … | 1 | Supported | none | High |
| C-03 | Reflective magnetic circular dichroism (RMCD) microscopy confirms magnetic ordering in an … | 2 | Supported | none | Medium |
| C-04 | The RMCD map acquired at 1 T shows a relatively uniform … | 1 | Partially Supported | Minor | Medium |
| C-05 | As temperature increases, the hysteresis gradually narrows and the coercive field … | 1 | Supported | none | Medium |
| C-06 | At 70 K, the ΔRMCD response becomes nearly linear to the … | 2 | Partially Supported | Minor | Medium |
| C-07 | The disappearance of RMCD hysteresis near 70 K marks the vanishment … | 3 | Partially Supported | Major | Medium |
| C-08 | Due to intense absorption of the incident laser by FeCA, RMCD … | 2 | Unsupported | Minor | Medium |
| C-09 | Below 14 K, HC varies nonmonotonically and reaches a maximum near … | 1 | Supported | none | Medium |
| C-10 | The data from 14 K to 70 K can be described … | 1 | Supported | none | Medium |
| C-11 | Thermal activation could facilitate domain wall motion at higher temperatures, whereas … | 1 | Unsupported | Minor | Medium |
| D-01 | With a spatial resolution better than 100 nm, SNVM could examine … | 2 | Unsupported | Minor | Medium |
| D-02 | In iso-B mode, the fluorescence contrast traces contours of the local … | 1 | Supported | none | Medium |
| D-03 | At 10 K under a perpendicular field of 0.1 T, the … | 1 | Unsupported | Minor | Medium |
| D-04 | At −1 T, the external field far exceeds the saturation field … | 1 | Supported | none | Medium |
| D-05 | When the field reaches +0.1 T, the magnetization distribution exhibits a … | 1 | Supported | none | Medium |
| D-06 | This inhomogeneous distribution persists until the field reaches +1 T, at … | 1 | Supported | none | Medium |
| D-07 | Scanning nitrogen-vacancy microscopy (SNVM) further resolves spatially inhomogeneous magnetization reversal at … | 2 | Partially Supported | Major | Medium |
| D-08 | suggesting enhanced coercivity near the flake edges | 2 | Partially Supported | Major | Medium |
| D-09 | which may be attributed to enhanced domain wall pinning caused by … | 1 | Unsupported | Minor | Medium |
| E-01 | we establish ferrimagnetism in single-crystalline flakes of a layered MOF | 3 | Partially Supported | Major | Medium |
| E-02 | identifies a higher magnetic ordering temperature than that observed for the … | 3 | Partially Supported | Major | Medium |
| E-03 | this structural characteristic temperature Tord is naturally higher than the fully … | 1 | Partially Supported | Minor | Medium |
| E-04 | the higher TRMCD may indicate higher degree of reduction of the … | 2 | Unsupported | Minor | Medium |
| E-05 | These findings connect ensemble magnetic properties with local magnetization reversal in … | 2 | Partially Supported | Major | Medium |
| E-06 | To the best of our knowledge, this work provides the first … | 2 | Unsupported | Minor | Low |
| E-07 | Together, these measurements establish a multiscale approach to probing magnetic order … | 2 | Partially Supported | Minor | Medium |
| E-08 | highlighting the potential of 2D MOFs as a chemically tunable platform … | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Wang et al. 2021 (doi:10.1021/acs.chemmater.1c02670) | abstract | confirmed |
| C-002 | Sun et al. 2026 (doi:10.1021/acsmaterialslett.6c00096) | abstract | confirmed |
| C-003 | Lobo-Checa et al. 2024 (doi:10.1038/s41467-024-46115-z) | abstract | confirmed |
| C-004 | Vértesy et al. 1992 (doi:10.1063/1.350946) | abstract | confirmed |
| C-005 | Vértesy et al. 2002 (doi:10.1088/0022-3727/35/7/310) | abstract | confirmed |
| C-006 | DeGayner et al. 2017 (doi:10.1021/jacs.7b00705) | abstract | confirmed |
| C-007 | Jeon et al. 2015 (doi:10.1021/jacs.5b10382) | abstract | confirmed |
| C-008 | Isufi Neziri et al. 2025 (doi:10.1002/advs.202415266) | abstract | corrected |
| C-009 | Buchner et al., J. Appl. Phys. 124, 161101 (2018) | abstract | confirmed |
| C-010 | Huang et al., Nature 546, 270 (2017) (abstract of the arXiv version) | abstract | corrected |
| C-011 | Rondin et al., Rep. Prog. Phys. 77, 056503 (2014) | abstract | confirmed |
| C-012 | Thiel et al. 2019 (doi:10.1126/science.aav6926) | abstract | confirmed |
| C-013 | Wu et al. 2019 (doi:10.1126/science.aaw8205) | abstract | confirmed |
| C-014 | Gao et al. 2024 (doi:10.1038/s41467-024-51941-2) | abstract | confirmed |
| C-015 | López-Cabrelles et al., J. Am. Chem. Soc. 143, 18502 (2021) (ref. 25) | abstract | confirmed |
| C-016 | López-Cabrelles et al., Nat. Chem. 10, 1001 (2018) (ref. 21; doi:10.1038/s41557-018-0113-9) | metadata | unverified |

## Appendix C: Limits of this review

- The Supporting Information (Figs. S1 to S8, Table S1) was not supplied and could not be found (no ancillary files on arXiv; no published version found). Five claims are Cannot Evaluate for that reason and others rest partly on it.
- Outside sources were read at abstract level only; the publishers' pages and open-access hosts were not reachable from the review environment. Judgements that turn on full texts are marked in the claim blocks (refs. 19, 32, 37, 50, 51 in particular).
- The published record of Huang et al. (C-010) had no abstract; the abstract of its arXiv version was read in Phase 7. It reports Kerr-effect (MOKE) microscopy, not RMCD as such, so the statement in C-03 was narrowed to magneto-optical microscopy of flakes.
- Values read from plots carry the reading uncertainty stated where they are used (about ±0.0001 to 0.0004 emu in Fig. 2, ±0.03 % in Fig. 3a and ±0.003 T in Fig. 3d); the colour-scale values in Fig. 3b are ±0.15 %.
- The priority claim (E-06) was checked by one web search only.
- No sample mass was available, so the ferrimagnetic moment test could not be applied.
- This is an AI-assisted draft for a qualified person to check.
