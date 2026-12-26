# Review of "Simplified Silicon Nitride Nanomembrane Circuits for van der Waals Integration"

| | |
|---|---|
| Paper | arXiv:2608.14158v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper describes a top-down way to make transferable SiNx membrane circuits and uses one to contact a thin La-substituted Bi2201 flake. The simpler process is well supported, and the flake does superconduct: resistance has its inflection near 32 K and reaches zero near 27.5 K. The statement that the material is preserved is stronger than the data. The 32 K inflection is compared with a 34 K susceptibility onset of the parent crystals. For this compound, zero resistance and magnetic onset have been reported to coincide in bulk crystals, so the matching pair is 27.5 K against 34 K. Only one flake of one thickness was measured, no contact resistance is reported, and the roughness comparison across processing steps uses different surfaces and scan sizes.

**In plain language.** The authors found an easier way to make tiny stick-on circuits, and one of them worked on a very thin superconducting crystal. The crystal still superconducts, but it reaches zero resistance at a noticeably lower temperature than the headline comparison suggests. One sample cannot show that the method works broadly or leaves the material unchanged.

## 2. What the paper establishes

- The top-down flow drops several tools and steps of the earlier bottom-up flow: DRIE, XeF2 etching, protective capping and critical-point drying (A-01, A-02, B-01, B-02), at the cost of layout flexibility (B-05), which the paper states itself.
- The etch geometry is self-consistent (A-03) and the sputtered vias conduct (A-04).
- SEM cross-sections show that corner trenching seen at 0.07 mbar is absent at 0.3 mbar (C-01).
- A contacted Bi2201 flake shows a resistive superconducting transition, inflection near 32 K and zero resistance near 27.5 K, with no lithography or etching performed on the flake (D-01, D-03, D-06, D-09, C-08).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The Tc comparison mixes criteria, so preservation is overstated (D-05, D-08)

The device value is the inflection of R(T); the reference value is a susceptibility onset (abstract; p. 6; Fig. 4b). Ono and Ando report that zero-resistance and Meissner-onset Tc of their La-Bi2201 crystals agree within ±0.5 K [C-002]. If the parent crystals behave the same way, the like-for-like values are 27.5 K for the flake and 34 K for the crystals, about 6.5 K (19%) lower. A resistive onset above 34 K would not be the counterpart, because it includes fluctuation rounding. Part of the gap may reflect a broadened transition in a thin flake; thinning, oxygen loss or disorder could also contribute, and nothing separates them. No normal-state or doping comparison is given. What would resolve it: R(T) of a thick flake or crystal from the same batch, analysed with the same criteria.

#### I-2: One flake does not show an ultrathin limit, a general platform or preserved performance (D-07, E-01, E-02, E-03)

"Down to the ultrathin limit" rests on one thickness, not a series; four unit cells hold about eight CuO2 layers on the usual crystallography (recalled, not checked against a source). The abstract's platform for moiré and hybrid architectures rests on one device with no heterostructure; the Discussion hedges this (p. 7–8), the abstract and conclusion do not. No contact resistance, I-V curve, critical current, time stability or measurement configuration is reported, while the earlier bottom-up work reported contact resistance and its stability [C-001]. The narrower statement established is that one thin cuprate flake was contacted without processing it and still superconducts. The simpler tool set (A-01) is not affected.

## 4. Minor and cosmetic points

- The flake thickness rests on Supplementary Figure S1, which was not available (D-02). This is a limit of the material supplied, not evidence that the value is wrong.
- The 1.6 nm (etched Si, field about 5 µm, Fig. 3b) and 1.2 nm (Au after Ar etching, about 1 µm, Fig. 3d) roughness values are not comparable, so preserved morphology is not shown (C-07).
- The quoted 5×5 µm² Si field does not fit: the via in Fig. 3b is about 3.9 µm wide and the dashed box about 3.8 µm, while the zoom is about 5 µm (C-04).
- La content is not given, and "optimally doped" rests on an unsupplied figure. Reported La-Bi2201 values are up to 38 K near x = 0.4 [C-002] and 33 K for an as-grown x = 0.4 crystal [C-003] (D-04).
- Refs. 47 and 48 concern La2CuO4+y, not Bi2201 (D-11). Of the two works cited for the stiffening role of the middle Cr layer, ref. 44 concerns etch undercut and ref. 43 could not be opened (A-05).
- Room-temperature pickup, reliability and reproducible tether fracture have no data; the device was transferred at -40 °C (B-03, B-04, A-06).
- Rapid integration has no timing (B-06).
- The charging mechanism for trenching, roughness control by gas mix, Cr delamination and selective Cr removal are not tested (C-02, C-03, C-05, C-06).
- The passivation effect of the membrane is not tested, and one end of the flake lies outside it in the Fig. 4a inset (D-10).
- Wording: "materialS", "heterostrcutures", "prove" for "proves", "nanomebrane" (Fig. 1). The stated ~10 ppb water level would benefit from naming the sensor.

## 6. References

- Ref. 43 could not be opened; it may support the stiffening statement (A-05).
- Ref. 34 supports the description of the earlier process (read as arXiv:2311.00602v1; it gives 500 nm SiNx where this paper says 400 nm, which may have changed on publication).
- Refs. 51 and 52 are cited for crystal growth; their Tc statements bear on D-04, D-05.
- Refs. 47, 48 do not support the Bi2201 statement; ref. 44 does not support the stiffening statement (abstract only).
- Ref. 45 was read only as an abstract; ref. 46 was read as abstract and concerns SiO2 etching in fluorocarbon gas; ref. 54 is a review of mechanical contact and does not address electrical transparency (abstract).

## 7. Methods

Transport: terminal configuration, current and sweep rate are not stated, and flake geometry is missing, so resistivity cannot be compared with crystals. Tc criteria differ between device and reference. AFM: field sizes differ, and no number of scans or spread is given. Sample size: one device, with no membrane or device yield. Data are on request only. Sound elements: the whole R(T) from 3 to 300 K is shown with its derivative, and the process trade-offs are stated.

## 8. What would settle the open questions

No finding is Critical. Items 1 and 2 matter most.

1. Reference R(T) from the same crystal, same criteria (I-1).
2. Contact resistance, I-V and terminal configuration on several devices (I-2).
3. Several flakes, including thinner ones, and a yield count (I-2).
4. Equal-field AFM and surface composition of one contact before and after Ar etching (C-07, C-06).
5. SI figures S1 and S2 and the La content (D-02, D-04).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: simpler process | established |
| D-01: flake integrated | established |
| D-02: four unit cells | not established (evidence not supplied) |
| D-03: transition near 32 K | established |
| D-05: close to parent Tc | established in part |
| D-06: fragile layered material integrated | established |
| D-07: down to the ultrathin limit | established in part |
| D-08: properties preserved | established in part |
| D-09: no cleanroom exposure | established |
| E-01: versatile platform | established in part |
| E-02: functionality preserved | established in part |
| E-03: accessible, interface-preserving route | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Fewer steps and tools than the bottom-up process | 2 | Supported | none | High |
| A-02 | Pre-existing SiNx layer removes deposition | 1 | Supported | none | High |
| A-03 | Backside KOH geometry, ~1100 µm windows | 1 | Supported | none | High |
| A-04 | Vias connect top and bottom | 2 | Supported | none | Medium |
| A-05 | Middle Cr layer stiffens vias | 1 | Cannot Evaluate | Minor | Low |
| A-06 | Tethers give reproducible detachment | 2 | Unsupported | Minor | High |
| B-01 | No DRIE, XeF2 or capping | 1 | Supported | none | High |
| B-02 | No critical-point drying | 1 | Supported | none | Medium |
| B-03 | Room-temperature pickup | 2 | Unsupported | Minor | High |
| B-04 | Higher process reliability | 2 | Unsupported | Minor | High |
| B-05 | Bottom-up is more flexible | 1 | Supported | none | High |
| B-06 | Late tailoring, rapid integration | 2 | Partially Supported | Minor | Medium |
| C-01 | Pressure removes microtrenching | 1 | Supported | none | Medium |
| C-02 | Charging causes microtrenching | 2 | Unsupported | Minor | Medium |
| C-03 | Gas mix controls roughness | 2 | Unsupported | Minor | High |
| C-04 | 1.6 nm RMS over 5×5 µm² | 1 | Partially Supported | Minor | Medium |
| C-05 | KOH over-etch delaminates Au | 2 | Partially Supported | Minor | Medium |
| C-06 | Ar selectively removes 1 nm Cr | 2 | Unsupported | Minor | Medium |
| C-07 | Ar etching preserves morphology | 2 | Unsupported | Minor | High |
| C-08 | Roughness does not block contact | 1 | Supported | none | High |
| D-01 | Bi2201 flake integrated | 2 | Supported | none | High |
| D-02 | Flake is four unit cells | 1 | Cannot Evaluate | Minor | High |
| D-03 | Transition at ~32 K | 2 | Supported | none | High |
| D-04 | Crystals are optimally doped | 1 | Cannot Evaluate | Minor | Medium |
| D-05 | Close to parent 34 K | 2 | Partially Supported | Major | High |
| D-06 | Fragile layered material integrated | 2 | Supported | none | Medium |
| D-07 | Superconducting down to ultrathin limit | 2 | Partially Supported | Major | Medium |
| D-08 | Superconducting properties preserved | 2 | Partially Supported | Major | High |
| D-09 | No direct cleanroom exposure | 1 | Supported | none | High |
| D-10 | Membrane passivates flake | 2 | Partially Supported | Minor | Medium |
| D-11 | Bi2201 linked to oxygen order [47,48] | 1 | Unsupported | Minor | Medium |
| E-01 | Versatile platform for complex structures | 2 | Partially Supported | Major | High |
| E-02 | Earlier functionality preserved | 2 | Partially Supported | Major | Medium |
| E-03 | Accessible, interface-preserving route | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Saggau et al. 2023 (ref. 34), read as arXiv:2311.00602v1 | full_text | confirmed |
| C-002 | Ono and Ando 2003 (ref. 52), read as arXiv:cond-mat/0205305v2 | full_text | confirmed |
| C-003 | Eisaki et al. 2004 (ref. 51), read as arXiv:cond-mat/0312570v1 | full_text | confirmed |
| C-004 | Fratini et al. 2010 (ref. 47), read as arXiv:1008.2015v2 | abstract | confirmed |
| C-005 | Poccia et al. 2011 (ref. 48), read as arXiv:1108.4120v1 | abstract | confirmed |
| C-006 | Nemirovsky et al. 1978 (ref. 44) | abstract | confirmed |
| C-007 | Li et al. 2025 (ref. 54) | abstract | confirmed |
| C-009 | Seta et al. 2002 (ref. 46) | abstract | confirmed |
| C-008 | Mulloni et al. 2009 (ref. 43) | metadata | unverified |
| C-010 | Donnelly and Kornblit 2013 (ref. 45) | abstract | confirmed |
| C-011 | Confalone et al. 2025 (ref. 14) | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary information (fabrication details, Figs. S1 to S4) was not supplied and no copy was found on the arXiv listing.
- Ref. 34 was read as a preprint. Refs. 47, 48 at abstract or opening level. Ref. 43 was not read (the publisher page refused access, and www.researchgate.net is outside the session's network), so A-05 is left open. Ref. 45 was read only as an abstract, and nothing rests on it.
- Ref. 14 was read only as an abstract; the background references were not read.
- Values read from figures carry the stated reading uncertainties. No raw data were available.
- The c-axis and layer count of Bi2201 are recalled, not checked against a source.
