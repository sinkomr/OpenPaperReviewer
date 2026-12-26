# Review of "Influence of Deposition Parameters on the Properties of Gd2O3 Thin Films Deposited by Ion-Assisted Electron-Beam Evaporation"

| | |
|---|---|
| Paper | arXiv:2612.12772v1 |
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

The paper maps how O2 flow, deposition rate and plasma-source bias change e-beam evaporated Gd2O3 films. The central observations hold: films made at bias settings of 100 and 120 V are denser, have a higher refractive index, show no detectable volume carbonate or hydroxyl, and absorb more near 257 nm than porous films. Several readings built on them need narrowing. Oxygen flow does matter at 60 V, by the paper's own numbers. Bias is changed together with discharge power, so "ion energy" is not isolated. The stress sequence rests on one deposition per condition, and neither matching to SiO2 nor mechanical stability was tested. The most important single reason is that each condition was deposited once while co-varying settings were not separated.

**In plain language.** The authors coated thin films with and without help from a beam of charged particles. The stronger beam settings clearly made the films denser and stopped them soaking up carbon dioxide and moisture, but also made them absorb more ultraviolet light. Some of the finer conclusions about why, and about how durable the films would be, go beyond what one film per setting can show.

## 2. What the paper establishes

- Densification and higher index at 100 and 120 V (F-01), with the index of unassisted films rising with deposition rate (F-02, G-04).
- No detectable volume hydroxycarbonate in the six dense films, and strong bands in the porous ones, spread beyond the surface (C-02, C-03, C-04). The comparison of FTIR with XPS is done well.
- Lattice oxygen is the majority component in the etched dense films (B-02) and tracks refractive index (B-05).
- The absorption edge at α = 10⁴ cm⁻¹ is lower in dense films (F-03), losses at 257 nm are far higher (F-04), and surface roughness cannot explain this (F-05).
- A larger ageing shift in one unassisted film than in one 100 V film (C-05), and broad diffraction from the 120 V film (D-04).
- Stress measurement with two orientations on Stoney-compliant stripes is sound (A-08).
- The paper's modest statement that Gd2O3 is comparatively little studied as an optical material (A-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Oxygen flow has an effect at 60 V (B-03, G-02)

The paper says the O2 flow has no systematic effect at any bias and little effect on composition. At 60 V, going from 10 to 15 to 20 sccm, the etched lattice-oxygen fraction goes 0.35, 0.38, 0.43 (Fig. 1b, ±0.01), the carbonate band area goes 3.3, 2.9, 1.9 cm⁻¹ per 100 nm (Fig. 2c), and n at 550 nm goes 1.85, 1.89, 1.92 (Table 2). The paper reports the carbonate and index trends itself (§3.2, §3.6). The dense films show no steady trend. With one film each, the 60 V trend may be scatter or a discharge-voltage effect; in either case its absence is not shown, and using the flow-to-flow spread as the noise estimate assumes the answer. Repeats at 60 V would settle it.

![Lattice oxygen fraction against bias voltage for three O2 flows](figures/fig1b.png)

*What to look at: the three yellow points at 60 V rise in order of O2 flow (square 10, circle 15, triangle 20 sccm), both after etching (solid) and as received (pale). From Fig. 1b of Pribyl et al., arXiv:2612.12772v1; cropped.*

#### I-2: Bias is not separated from discharge power, and no step is resolved (G-01, B-04)

The source runs at constant 50 A, so discharge power is 50 A × U_D: 2.75–3.3 kW at 60 V and 5.0–6.5 kW at 100 and 120 V (Table 1, §3.5). The paper states that power sets the ion flux. Flux and energy therefore change together across the step that is called a threshold, and there is no film between 60 and 100 V. For the refractive index, the deposition-rate effect (1.79 to 1.90) is also not much smaller than the ion effect at matched rate (1.89 to 2.02). The data support "the ion-source setting matters most for density, carbonate uptake and UV loss", not "ion energy" or a sharp threshold. Films at fixed power and varied bias, and at 70–90 V, would decide it.

#### I-3: The stress values are single runs, and the mechanism for compression is not supported (E-03, E-02)

The signs and sizes come from one deposition per condition, with the two-stripe repeatability (within 2.6 %) as the only stated uncertainty, and for nine films only as ranges. The low-tensile window is two films (+73 and +141 MPa). For the porous films, compression is attributed to water and hydroxycarbonate swelling after deposition. The source cited for water shifting stress toward compression reports in its abstract that water vapour leaves MgF2 films under large **tensile** stress [C-013]. The source for oxide films usually growing tensile does not state this in its abstract, and the full text was not read [C-014]. No stress was measured before air exposure. The swelling idea remains a reasonable hypothesis. A stress table for all films, repeats, and curvature followed from venting onward would resolve this.

#### I-4: SiO2 matching and mechanical stability are not tested (E-07, G-03)

No SiO2 film, multilayer or fused-silica stress measurement is reported, and there are no adhesion, cycling or long-term stress tests. A tensile Gd2O3 layer on Si can in principle offset compressive SiO2, but the value on fused silica will differ. A review estimate (speculative; film biaxial modulus 100–200 GPa assumed, linear in the modulus; substrate expansion values from recollection) gives about 60–125 MPa more tensile stress on fused silica than on Si. The paper itself says neither group of films is satisfactory at 248 and 257 nm. The established window is: dense, carbonate-free within FTIR sensitivity, low residual stress on Si, usable to about 300 nm. A stack on fused silica and environmental tests would close this.

## 4. Minor and cosmetic points

- A-02: the quoted 5.3–5.8 eV gap is above the measured Eg of 4.86–5.21 eV, without discussion.
- A-03: tooling 110 and 116 differ by 5.5 %, not at most 3 %.
- A-04, A-05, A-06: fit-range and fixed-parameter tests are not shown; the announced transmittance check of n and k is not reported.
- A-07, B-06, B-07: the quantification reference is carbonated; the hydroxyl cap needs unshown areas, and Gd(OH)CO3 stoichiometry implies about 13 % hydroxyl oxygen against "at most 10 %".
- B-01, B-08, B-09: depth of etch, Gd spectra and Ar spectra are not given.
- E-01: the source cited for water shifting stress toward compression reports tensile stress on MgF2 [C-013]; the citation needs correcting. The hydroxycarbonate route in the conclusions does not rest on it.
- C-01: band positions of Gd(OH)CO3 could not be checked [C-007]; O–H areas are not reported.
- C-06: water uptake is inferred; no 60 V film was aged.
- D-01: weak reflections appear near 42–51° in Fig. 3a; only six films are shown.
- D-02, D-03: the monoclinic assignment is plausible, but the measured 29.6–29.7° peak is 0.4–0.5° below the calculated (-402) position [C-009]; the unassisted films already show the same phase.
- D-05, D-06: S1 (1.10 nm) is smoother than dense S7 (1.15 nm); S3 exceeds the silicon EMA relation by only 1.0 nm. The attribution of that relation could not be checked [C-012].
- E-04, E-05, E-06: discharge voltage, atomic peening and "10 sccm most robust" rest on few films with co-varying settings.
- F-06, F-07: edge broadening is not quantified; only the 15 sccm film is shown at 300 nm.
- MSE values are cited to Table 2, which has no MSE column. Reference [7] has a published correction, which does not bear on this paper's claims.

## 6. References

Ten references were examined in files under `04_references/`. [33], [20] and [34] support their use in part, from abstracts. [57], from its abstract, reports the opposite sign of water-induced stress to that cited. [27] and [51] were not read; [50], [55], [56] and [62] were read only as abstracts that do not settle the cited point. The records of all references with a DOI match, apart from the year of [6] (listed 2018; Crossref gives a December 2017 issue date, so this may be the print year).

## 7. Methods

The FTIR and XPS comparison, the common optical model across films, the substrate control in XRD and the two-orientation stress measurement are sound. The gaps are no replicate depositions, bias varying with discharge power, a supplement that is missing from the preprint, no uncertainties on most optical and chemical values, and stress measured only on Si. See `05_methods.md`.

## 8. What would settle the open questions

1. Repeat depositions (at least three) at 60 and 100 V for two O2 flows. No Critical finding exists; items 1–3 address all Major ones.
2. Vary bias at fixed discharge power, with ion current density measured, including 70–90 V.
3. Tabulate stress for all films with times; follow it from venting; measure on fused silica and on a Gd2O3/SiO2 stack, with adhesion and environmental tests.
4. Upload the supplement and data.
5. Joint ellipsometry and transmittance fit with sub-gap parameters.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| G-01: properties controlled mainly by ion energy | established in part |
| G-02: O2 flow has little effect on composition | established in part |
| F-01: 100 V and above densifies and raises n | established |
| C-04: 100 V and above removes volume hydroxycarbonate | established |
| E-03: stress goes compressive, low tensile, compressive | established in part |
| E-07: can be matched to compressive SiO2 | established in part |
| F-03: densification lowers the absorption edge | established |
| F-04: losses at 257 nm rise to 3.7–8.0 % | established |
| G-03: process window for dense, carbonate-free, stable UV films | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Little studied as an optical material | 1 | Supported | none | Medium |
| A-02 | Literature gap and index | 1 | Cannot Evaluate | Minor | Medium |
| A-03 | Tooling-factor effect on mass | 1 | Contradicted | Cosmetic | High |
| A-04 | Fit range does not matter | 1 | Cannot Evaluate | Minor | Low |
| A-05 | Eg systematic of ±0.05 eV | 1 | Cannot Evaluate | Minor | Low |
| A-06 | Transmittance check of n and k | 1 | Cannot Evaluate | Minor | High |
| A-07 | Quantification referenced to the powder | 1 | Cannot Evaluate | Minor | Medium |
| A-08 | Two stripes per film | 1 | Supported | none | Medium |
| B-01 | Non-lattice oxygen is not only adsorbate | 1 | Partially Supported | Minor | Medium |
| B-02 | Lattice oxygen majority at 100 and 120 V | 1 | Supported | none | Medium |
| B-03 | No systematic effect of O2 flow | 2 | Contradicted | Major | Medium |
| B-04 | Threshold rather than gradual change | 2 | Partially Supported | Major | High |
| B-05 | Lattice fraction tracks refractive index | 2 | Supported | none | Medium |
| B-06 | Oxygen budget | 2 | Cannot Evaluate | Minor | Medium |
| B-07 | Stoichiometry explains little hydroxyl | 2 | Partially Supported | Minor | Medium |
| B-08 | No reduced Gd seen | 1 | Cannot Evaluate | Minor | Low |
| B-09 | Argon incorporation | 1 | Cannot Evaluate | Minor | Low |
| C-01 | Hydroxycarbonate identification | 2 | Partially Supported | Minor | Medium |
| C-02 | Carbonate area tracks lattice fraction | 1 | Supported | none | High |
| C-03 | Carbonate through the whole porous film | 2 | Supported | none | Medium |
| C-04 | Ion assistance removes volume hydroxycarbonate | 2 | Supported | none | Medium |
| C-05 | Ageing shifts of 1.1 % and 0.3 % | 1 | Supported | none | Medium |
| C-06 | Porous films take up water | 2 | Partially Supported | Minor | Medium |
| D-01 | Diffraction only between 26 and 33 degrees | 1 | Contradicted | Cosmetic | Medium |
| D-02 | Monoclinic B-type indexing | 2 | Partially Supported | Minor | Medium |
| D-03 | Sharp transition and monoclinic crystallization | 2 | Partially Supported | Minor | Medium |
| D-04 | Disorder at 120 V | 1 | Supported | none | Medium |
| D-05 | Porous films clearly rougher | 1 | Partially Supported | Cosmetic | High |
| D-06 | EMA thickness against the silicon relation | 1 | Partially Supported | Cosmetic | High |
| E-01 | Water shifts stress toward compression | 1 | Unsupported | Minor | Medium |
| E-02 | Compression from expansion after deposition | 2 | Unsupported | Major | Medium |
| E-03 | Stress sequence with ion assistance | 2 | Partially Supported | Major | Medium |
| E-04 | Sign follows discharge voltage | 2 | Partially Supported | Minor | High |
| E-05 | Atomic peening above 115 V discharge | 2 | Unsupported | Minor | Medium |
| E-06 | 10 sccm is the most robust flow | 2 | Unsupported | Minor | High |
| E-07 | Matching to compressive SiO2 | 2 | Partially Supported | Major | High |
| F-01 | Densification raises the index | 1 | Supported | none | High |
| F-02 | Unassisted index set mainly by rate | 1 | Supported | none | High |
| F-03 | Edge moves to lower energy | 2 | Supported | none | Medium |
| F-04 | Losses at 257 nm rise with densification | 2 | Supported | none | High |
| F-05 | Extra loss is absorption | 2 | Supported | none | Medium |
| F-06 | Edge broadening and bombardment defects | 2 | Partially Supported | Minor | Medium |
| F-07 | Low loss near 300 nm | 2 | Partially Supported | Minor | Medium |
| G-01 | Ion energy is the controlling variable | 2 | Partially Supported | Major | Medium |
| G-02 | O2 flow has little effect on composition | 2 | Partially Supported | Major | Medium |
| G-03 | Process window for stable UV films | 2 | Partially Supported | Major | High |
| G-04 | Rate raises density only moderately | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Sahoo et al. (doi:10.1016/S0040-6090(03)00678-3) | metadata | unverified |
| C-002 | Senthilkumar et al. (doi:10.1016/j.apsusc.2004.09.121) | metadata | unverified |
| C-003 | Mishra et al. (doi:10.1016/j.surfcoat.2014.12.012) | metadata | unverified |
| C-004 | Major et al. (doi:10.1116/6.0000377) | abstract | confirmed |
| C-005 | Wandelt (doi:10.1016/0039-6028(85)90641-7) | metadata | unverified |
| C-006 | Barreca et al. (doi:10.1116/11.20080703) | abstract | confirmed |
| C-007 | Di et al. (doi:10.1039/C2JM34508K) | abstract | unverified |
| C-008 | Macleod (doi:10.1116/1.573894) | metadata | unverified |
| C-009 | Zatsepin et al. (arXiv:1712.04115) | full_text | confirmed |
| C-010 | Grave et al. (doi:10.1016/j.surfcoat.2011.12.031) | metadata | unverified |
| C-011 | Grave et al. (doi:10.1016/j.surfcoat.2014.01.020) | metadata | unverified |
| C-012 | Fujiwara et al. (doi:10.1103/PhysRevB.61.10832) | abstract | unverified |
| C-013 | Hirsch (doi:10.1088/0022-3727/13/11/018) | abstract | confirmed |
| C-014 | Ennos (doi:10.1364/AO.5.000051) | abstract | unverified |
| C-015 | Davis (doi:10.1016/0040-6090(93)90201-Y) | metadata | unverified |
| C-016 | Thielsch (doi:10.1364/AO.41.003211) | abstract | unverified |
| C-017 | Stenzel et al. (doi:10.1016/j.tsf.2009.05.009) | metadata | unverified |
| C-018 | Yuan et al. (doi:10.1364/OL.583479) | abstract | confirmed |
| C-019 | Ramana et al. (doi:10.1021/am201021m) | abstract | confirmed |
| C-020 | Hilfiker et al. (doi:10.1016/j.tsf.2008.04.060) | metadata | unverified |
| C-021 | Janssen et al. (doi:10.1016/j.tsf.2008.07.014) | metadata | unverified |
| C-022 | Holder and Schaak (doi:10.1021/acsnano.9b05157) | metadata | unverified |
| C-023 | Windischmann (doi:10.1080/10408439208244586) | abstract | confirmed |
| C-024 | Macleod, Thin-Film Optical Filters (doi:10.1201/b21960) | metadata | unverified |
| C-025 | Granata et al., corrigendum (doi:10.1088/1361-6382/ae85a5) | abstract | confirmed |
| C-026 | Fujiwara, Spectroscopic Ellipsometry (doi:10.1002/9780470060193) | metadata | unverified |

## Appendix C: Limits of this review

- The Supplementary file (XPS constraints, spectra and fits, AFM scans, ellipsometry parameters, substrate XRD, curvatures) is not with the preprint and no published version was found.
- No open copy was found for the main cited sources ([24]–[27], [35], [50], [51], [56], [57], [62]); findings that use them rest on abstracts or records. The open-copy search did not cover every repository; one institutional copy of [55] was refused by the session proxy.
- Values read from figures carry the reading uncertainties stated.
- The monoclinic peak positions were calculated from a cell taken from a powder study; strain was not modelled.
- Raw data were not available; no spectrum was refitted.
- Benchmarks for ellipsometry, stress and XRD checklist items were not opened and are unverified judgement.
