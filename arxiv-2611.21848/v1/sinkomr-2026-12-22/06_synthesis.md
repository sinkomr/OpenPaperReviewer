# Review of "High-resolution top-down nanopatterning of NbN thin films for superconducting metamaterials"

| | |
|---|---|
| Paper | arXiv:2611.21848v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports two electron-beam processes that perforate 5–6.5 nm NbN films: dense 70 nm-pitch grids in 500 nm strips, and 100 nm-pitch hole arrays over millimetre areas, with transport and THz measurements. The fabrication and the periodic resistance minima at Φ0/a² are well shown. The weaker points are interpretive or unshown: no data for the silicon-cap adhesion improvement, switching-current data whose phase does not match the pinning reading given to them, a mechanism for the resistance minima that is not separated from Little-Parks interference, and a "robust platform" without yield statistics. The most consequential gap is the adhesion claim, which is in the abstract with no evidence shown.

**In plain language.** The authors carved very fine grids of holes into a thin superconductor. The pictures and electrical tests show the grids were made and still superconduct. Some statements about why things behave as they do, and about one processing trick, are not yet backed by the data presented.

## 2. What the paper establishes

- 70 nm-pitch grids were fabricated and transferred into NbN, and the strips superconduct (A-01, A-07); normal resistance rises and switching current falls about as the reduced cross section predicts (D-02, D-03).
- Millimetre-scale 100 nm arrays with regular resist holes in write-field interiors, with a disclosed defect at field boundaries (B-01, B-02).
- TEM dimensions consistent with the pitch (C-01); H0 = 4220 Oe (D-04).
- Resistance minima at integer matching fields, within 0.03 H0 in the plotted data, and a lattice-set field scale (D-05, D-10); a weak reproducible Isw modulation with period near H0 (D-07, D-09).
- Both THz regions superconduct near 14 K with similar gap scale (E-01, E-02, E-03); the patterned region has lower superfluid stiffness (E-04), from an estimator that is flat in frequency (E-07).
- Epitaxial growth and Si-interlayer statements agree with the cited work (A-08, A-09).
- Done well: PEC strategies written on one chip; chips named per measurement; offset-wire TEM preparation; AFM limits stated; error bars on Isw with both polarities.

## 3. Main problems

### 3.1 Critical

#### I-1: Silicon-cap adhesion improvement is not shown (A-02)

Sec. II.A describes a half-masked comparison chip; Sec. III.A states the result, with no micrograph, count or figure; the Introduction says the HSQ process employs the Si layer, but no chip or device is named as capped or uncapped. Radtke et al. [C-002] make the effect plausible (25 nm Si on diamond) but do not show it for 2 nm Si on NbN. SEM of both halves with survival counts would resolve it. The finding is Critical by the rubric because an abstract result has no evidence in the paper; it is not evidence that the effect is absent. No other claim or conclusion depends on this statement.

### 3.2 Major

#### I-2: Switching-current oscillations do not show enhanced pinning at matching (D-08)

In Fig. 6(b) Isw has a local minimum at H = 0 (about 50.5 µA against about 52.2 µA at ±0.5 H0), and the folded data for |H/H0| ≤ 3 are lowest near integer matching fields, though away from H = 0 the dips are shallow. Pinning enhanced at matching would give maxima there [C-004]. The period near H0 stands; the pinning reading must come from elsewhere or an explanation of the phase is needed (the self-field, of order 1 Oe, is too small to do this).

#### I-3: Pinning is not separated from Little-Parks interference (D-06)

The minima are measured within about 1.2 K of TC in 22 nm subwires. A rough estimate (ring radius a/√π, ξ0 = 4–6 nm, both assumed) gives a TC oscillation of 30–70 mK, against an observed equivalent shift of about 0.08–0.2 K. Kumar et al. [C-004] tested both in NbN hole arrays and found pinning dominant, which favours the authors, but the paper's data do not make that test. Critical current or dynamic response well below TC would settle it.

#### I-4: "Robust" platform is not quantified (F-01)

No yield or cross-chip dimension statistics; identically designed devices differ 1.5× in Isw; field, TEM and THz results each rest on one device or region; no metamaterial or device function is measured. The narrower statement, a demonstrated process with superconducting and matching behaviour, stands.

## 4. Minor and cosmetic points

- No data for the 30 nm-pitch salty-developer result, the denser-pitch failure or the 50 °C test (A-03, A-04).
- PEC ranking rests on one device each without spread; shape-PEC width attribution untested (A-05, A-06).
- The NbN hole diameter (about 30 nm, 40% below the resist) rests on a charging image: the apparent spot diameter runs from about 26 to 56 nm with the threshold, no measurement procedure is given, and SEM and THz chips are listed differently (ZEP4, ZEP6). The array's transfer is not in doubt (B-03).
- TEM contrast does not separate NbN from Au (C-02); 6–11 nm HSQ is an upper bound (C-03); no dimension is cross-measured (C-04).
- TC comparison is against a co-processed strip, so it tests patterning, not fabrication (D-01).
- 62% in text against 0.645 in Fig. 7(e); recomputation gives 0.65–0.72 (E-05).
- "Far larger than area reduction": a dilute 2D estimate, (1 − f)/(1 + f), gives 0.87 for 30 nm holes and 0.70 for 47 nm (E-06).
- THz processing undescribed; frequency spacing differs between regions.
- "Fig. 2(c)" and "Fig. 4" cross-references in Sec. II.A and III.B should point to Fig. 3; "A/B chips" undefined; Fig. 1(c,d) reuse Fig. 3(c,d) micrographs unannounced.
- Typos: "pattering", "characterrization", "with a with a", "unsder-size".

## 6. References

[11], [32], [24], [7], [8], [13], [28], [29] support their uses (some on abstract only); [30] in part. [33] and [34] were read in abstract only and do not settle the specific formula or peak statements. [31] was not read. A relevant uncited study of the matching mechanism in NbN hole arrays is [C-004].

## 7. Methods

Lithography comparison is well designed but lacks spread. Adhesion and development studies show no data. Metrology lacks uncertainties and uses a charging image for one size. Magneto-transport is clean in resistance but does not separate mechanisms. THz analysis is a same-film comparison with a flat estimator, with undisclosed processing. Data are available on request only.

## 8. What would settle the open questions

1. Capped versus uncapped micrographs and survival counts (the smallest set resolving the Critical finding).
2. Isw(H) with fine steps on more than one device; critical current versus field well below TC.
3. AFM, coated SEM or TEM of etched ZEP holes, then a 2D current-flow estimate for ρs.
4. THz time traces, windows, G_N, n and uncertainties.
5. Yield and dimension statistics.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: 70 nm-pitch grids | established |
| A-02: Si cap improves HSQ adhesion | not established |
| A-07: transfer into NbN by RIE | established |
| B-01: mm² 100 nm arrays with high fidelity | established |
| D-05: resistance minima at matching fields | established |
| D-06: minima are evidence of commensurate pinning | established in part |
| D-10: lattice sets the field dependence | established |
| E-04: reduced superfluid density | established |
| F-01: robust fabrication platform | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 70 nm grids | 2 | Supported | none | High |
| A-02 | Si cap and adhesion | 1 | Unsupported | Critical | High |
| A-03 | Salty development to 30 nm | 2 | Unsupported | Minor | High |
| A-04 | Density limit of TMAH process | 1 | Unsupported | Minor | High |
| A-05 | ODUS gives sharpest corners | 2 | Partially Supported | Minor | Medium |
| A-06 | Shape-PEC subwire width | 2 | Unsupported | Minor | Medium |
| A-07 | Transfer into NbN | 2 | Supported | none | Medium |
| A-08 | Epitaxial film | 1 | Supported | none | Medium |
| A-09 | Si interlayer literature | 1 | Supported | none | High |
| B-01 | Millimetre-square hole arrays | 2 | Supported | none | Medium |
| B-02 | Field-boundary nonuniformity | 1 | Supported | none | Medium |
| B-03 | NbN hole diameter | 2 | Unsupported | Minor | Medium |
| C-01 | TEM dimensions | 1 | Supported | none | Medium |
| C-02 | TEM shows NbN removed | 2 | Partially Supported | Minor | Medium |
| C-03 | HSQ remaining from AFM | 2 | Partially Supported | Minor | Medium |
| C-04 | Cross-validation | 2 | Partially Supported | Minor | High |
| D-01 | TC barely changed | 2 | Partially Supported | Minor | Medium |
| D-02 | Higher normal resistance | 1 | Supported | none | High |
| D-03 | Reduced switching current | 1 | Supported | none | High |
| D-04 | Matching field value | 1 | Supported | none | High |
| D-05 | Resistance minima at matching fields | 1 | Supported | none | High |
| D-06 | Pinning as the cause of the minima | 2 | Partially Supported | Major | Medium |
| D-07 | Isw oscillates with period H0 | 2 | Supported | none | Medium |
| D-08 | Isw oscillations and pinning | 2 | Contradicted | Major | Medium |
| D-09 | Isw at 3H0 | 1 | Supported | none | High |
| D-10 | Lattice controls field dependence | 1 | Supported | none | High |
| E-01 | Spectroscopic TC near 14 K | 1 | Supported | none | High |
| E-02 | Gap consistent with BCS | 1 | Supported | none | Medium |
| E-03 | Gap scale little changed | 1 | Supported | none | Medium |
| E-04 | Reduced superfluid density | 2 | Supported | none | Medium |
| E-05 | Stiffness at 62% | 2 | Partially Supported | Minor | Medium |
| E-06 | Larger than area reduction | 2 | Partially Supported | Minor | Medium |
| E-07 | Frequency-independent estimator | 1 | Supported | none | Medium |
| F-01 | Robust platform | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Thakur et al., Vortex matching effect in engineered thin films of NbN, Appl. Phys. Lett. 94, 262501 (2009) | full_text | confirmed |
| C-002 | Radtke et al., Reliable nanofabrication of single-crystal diamond photonic nanostructures for nanoscale sensing, Micromachines 10, 718 (2019) | full_text | confirmed |
| C-003 | Incalza et al., Fast-recovery epitaxial NbN superconducting nanowire single-photon detectors with saturated efficiency at 1550 nm in liquid helium, Nano Letters 26, 6848 (2026) | full_text | confirmed |
| C-004 | Kumar et al., Origin of matching effect in anti-dot array of superconducting NbN thin films, arXiv:1410.6255 (2014) | full_text | confirmed |
| C-005 | Yang and Berggren, Using high-contrast salty development of hydrogen silsesquioxane for sub-10-nm half-pitch lithography, J. Vac. Sci. Technol. B 25, 2025 (2007) | abstract | confirmed |
| C-006 | Nam et al., Contrast enhancement behavior of hydrogen silsesquioxane in a salty developer, J. Vac. Sci. Technol. B 27, 2635 (2009) | abstract | confirmed |
| C-007 | Ocola, Nanoscale geometry assisted proximity effect correction for electron beam direct write nanolithography, J. Vac. Sci. Technol. B 27, 2569 (2009) | abstract | confirmed |
| C-008 | Gorelick et al., Direct e-beam writing of dense and high aspect ratio nanostructures in thick layers of PMMA for electroplating, Nanotechnology 21, 295303 (2010) | abstract | confirmed |
| C-009 | Xu et al., Achieving the theoretical depairing current limit in superconducting nanomesh films, Nano Letters 10, 4206 (2010) | abstract | confirmed |
| C-010 | Glover and Tinkham, Conductivity of superconducting films for photon energies between 0.3 and 40 kTc, Phys. Rev. 108, 243 (1957) | abstract | confirmed |
| C-011 | Nuss et al., Dynamic conductivity and coherence peak in YBa2Cu3O7 superconductors, Phys. Rev. Lett. 66, 3305 (1991) | abstract | confirmed |
| C-012 | Colletta et al., Gap engineered superconducting multilayer nanobridge Josephson junctions, arXiv:2603.20757 (2026) | full_text | confirmed |

## Appendix C: Limits of this review

No supplementary material exists. Raw data are not available. Values from Figs. 5–7 were extracted from vector graphics and depend on the reviewer's axis calibration. [C-005] to [C-011] were read in abstract only; [31] and [10] were not read. The rule that the transmission maximum marks 2Δ (E-02), which the paper takes from [33], was not verified. The Little-Parks and effective-medium estimates are order-of-magnitude, with assumed inputs.
