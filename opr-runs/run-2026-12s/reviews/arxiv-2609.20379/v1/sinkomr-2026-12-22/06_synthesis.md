# Review of "Predictive Structure-to-Thermal Conductivity Modeling Framework for BEOL Interconnect Stacks in Advanced Technology Nodes Enabled by Extensive Layer-Resolved Thermal Measurements"

| | |
|---|---|
| Paper | arXiv:2609.20379 v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures the thermal conductivity of five delayered interconnect layers (M1-M5) of a 22 nm chip by TDTR, fits an empirical formula in linewidth w and Cu fraction f to more than 40 values, builds layout-based κ maps and runs a finite-element study. The measurements showing κ of order 1 W/m-K are a useful result, with an absolute level that depends on an unstated dielectric heat capacity. The central model does not stand: in the paper's own Fig. 9(a) the fitted contours differ from the plotted data by factors of several to about ten in several regions. The map validation and the simulation conclusion are also weaker than stated.

**In plain language.** The paper measures how poorly heat passes through the wiring layers on top of a chip, and those measurements look reasonable. The formula offered to predict this for other wiring does not match the paper's own data, so it should not yet be used for design.

## 2. What the paper establishes

- Five wiring layers were each exposed and measured with two spot sizes, giving 0.7-1.6 W/m-K with overlapping error bars (A-05, A-07 in part), far below bulk Cu.
- Cu volume fractions from SEM and TEM, with the M5 value reproducible from the figure (A-03).
- TDTR mapping shows low-κ stripes about 20 µm apart in M1, and the layout-based map reproduces that spacing (part of D-03).
- The compiled plot shows that wide, Cu-rich structures conduct far better than narrow, Cu-poor ones (narrower reading of C-02).
- No opened source already gives a structure-to-κ law from layer-resolved data (E-05, low confidence).

## 3. Main problems

### 3.1 Critical

#### I-1: The fitted structure-to-κ law does not describe the data shown (C-02, C-03, C-05, C-07, E-04)

At f near 0.3 the model gives 0.16-0.41 W/m-K at w = 23-40 nm, where the markers read about 1.1-1.6; about 5 at 170-180 nm, against about 1; and above 100 at 10 µm, against about 16. Fifteen of 28 sampled markers differ by more than a factor 2. Measured values change little from 23 to 180 nm. These readings decode marker colours (about ±20%) using the colour bar's ×4, which the contour colours confirm; marker sizes, which the text says encode κ, agree on the large-w mismatch. The expression also tends to zero at small w and gives about 0.6 W/m-K at f = 1, where there is no Cu/dielectric interface. B, κ_die and κ_Cu are not printed. The statements drawn from the fit (Cu fraction lowering κ, interface dominance, transfer to future nodes) depend on it. To resolve: a data table, a parity plot, a held-out test, and a form with correct f = 1 and small-w limits.

### 3.2 Major

#### I-2: Interface resistance is not shown to be the main cause (A-08, B-03)

The effective-medium fit draws three unknowns (seven with per-layer TBR) from five similar values, with one κ_die at its bound and no equation given. The dielectric κ of Fig. 8(d) with zero interface resistance gives 1.1-1.5 W/m-K for M2-M5, near the measured values, so κ_die and TBR trade off. A study of another chip reaches a dielectric-dominated picture [C-009], while abstracts on other chips attribute low κ to interfaces [C-005], [C-007].

#### I-3: Dataset and measurement inputs are undocumented (A-02, A-04, C-01)

No point of the compiled set has a stated source. The heat capacities imply one dielectric value, 1.66 J/cm^3-K, for all layers including porous low-k; κ scales roughly as 1/C. The ~100 nm depth resolution of the abstract cannot be checked without the modulation frequency.

#### I-4: Map validation is weaker than stated (D-02, D-03, D-04, E-06)

Predicted M1 values span about 1.53-1.59 W/m-K while the measured map goes from about 1.4 to 1.1 at the stripes. The 20x and 5x maps differ by 11-31% for M1-M4 and over 50% for M5 (0.62 against 0.97; predicted 1.06). Predicted M2-M4 levels fall between the two lenses, so the levels there are compatible within that spread. Only M1 is shown compared in detail. Predictive and general use is therefore not demonstrated.

#### I-5: The simulation does not isolate κ (E-02, E-03)

Heat-source pattern and κ resolution change together. The predicted κ variation is small, so the fall from 145 to 85 K most plausibly comes from the source (hypothesis; a fixed-source run would test it).

## 4. Minor and cosmetic points

- A-01: surface quality asserted. A-06: sensitivity shown for one layer only. A-07: values conditional on C.
- C-04: w0 is a parameter of an assumed form, with no uncertainty or independent test.
- B-01: some cross-sections exceed 100 nm. B-02: a wire curve ends above bulk 401 W/m-K; model unstated. B-04: Fig. 8(d) has no axis.
- C-06: the 2.5-fold figure should be about 3.2-fold.
- D-01: the text cites Fig. 7 where Fig. 8 is meant; cell-level formula absent. E-01: FEA set-up absent.

## 6. References

[3], [6] and [7] support their use (abstracts). [2], [4], [5] and [9] support it in part; [4] concerns Ru/SiO2 films. [8] could not be checked for the TBR comparison. [1] was checked as a record only; [10]-[12] were not checked. Shen et al. (arXiv:2508.07740) is relevant and not cited.

## 7. Methods

Delayering with two spot sizes and layer mapping are sound approaches, and the Cu-fraction route is reproducible for M5. Gaps: TDTR settings and error budget, dielectric heat capacity, model definitions and parameters, dataset, mapping inversion, FEA set-up, and no data or code statement.

## 8. What would settle the open questions

1. Data table, fit parameters and parity plot for the empirical fit, with a held-out chip (the smallest set that resolves I-1).
2. A measured C, or a joint κ and C fit, for the dielectric.
3. The EMT equation with a κ_die-TBR confidence region.
4. Co-registered predicted and measured maps; a 5x/20x repeat on one region.
5. FEA runs with a fixed heat source.
6. Modulation frequency, spot sizes and Al thickness.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: TDTR with ~100 nm depth resolution | established in part |
| C-01: over 40 compiled values | established in part |
| C-02: generalizable structure-to-κ relationship | contradicted |
| D-02: intra-layer κ distribution model | established in part |
| E-06: predictive, generalizable framework | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Surfaces suitable for TDTR | 1 | Partially Supported | Minor | Medium |
| A-02 | ~100 nm depth resolution | 1 | Partially Supported | Major | Medium |
| A-03 | Cu volume fractions | 1 | Supported | none | Medium |
| A-04 | Heat capacities | 2 | Partially Supported | Major | Medium |
| A-05 | 5x and 20x point values agree | 1 | Supported | none | Medium |
| A-06 | Sensitivity confirms reliability | 1 | Partially Supported | Minor | High |
| A-07 | Layer κ near 1 W/m-K | 2 | Partially Supported | Minor | Medium |
| A-08 | Low κ mainly from TBR | 2 | Unsupported | Major | Medium |
| B-01 | Sub-100 nm Cu lines | 1 | Partially Supported | Minor | Medium |
| B-02 | Calculated wire κ | 1 | Partially Supported | Minor | Medium |
| B-03 | κ_die and TBR from EMT fit | 2 | Unsupported | Major | Medium |
| B-04 | TBR consistent with [8] | 1 | Cannot Evaluate | Minor | Medium |
| C-01 | Over 40 compiled values | 2 | Partially Supported | Major | High |
| C-02 | Generalizable structure-to-κ law | 2 | Contradicted | Critical | Medium |
| C-03 | Model agrees with data | 2 | Contradicted | Critical | Medium |
| C-04 | Meaning of w0 | 2 | Unsupported | Minor | Medium |
| C-05 | More Cu can lower κ | 2 | Partially Supported | Major | Medium |
| C-06 | 30% B gives 2.5-fold | 1 | Contradicted | Minor | Medium |
| C-07 | Interfaces dominate | 2 | Unsupported | Major | Medium |
| D-01 | Layout discretisation | 1 | Partially Supported | Minor | High |
| D-02 | Intra-layer κ model | 2 | Partially Supported | Major | Medium |
| D-03 | Predicted maps agree with TDTR | 2 | Partially Supported | Major | Medium |
| D-04 | Mapping as validation | 2 | Partially Supported | Major | Medium |
| E-01 | Peak temperature rises with resolution | 1 | Partially Supported | Minor | Medium |
| E-02 | Averaged κ underestimates hotspots | 2 | Unsupported | Major | High |
| E-03 | Realistic κ matters | 2 | Unsupported | Major | High |
| E-04 | Extends to future nodes | 2 | Unsupported | Major | Medium |
| E-05 | No prior structure-κ law | 1 | Supported | none | Low |
| E-06 | Predictive, generalizable framework | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | D. G. Cahill, Analysis of heat flow in layered structures for time-domain thermoreflectance, Rev. Sci. Instrum. 75, 5119-5122 (2004) | abstract | confirmed |
| C-002 | C.-W. Nan et al., Effective thermal conductivity of particulate composites with interfacial thermal resistance, J. Appl. Phys. 81, 6692-6699 (1997) | abstract | confirmed |
| C-003 | T. Zhan et al., Modification and characterization of interfacial bonding for thermal management of ruthenium interconnects in next-generation very-large-scale integration circuits, ACS Appl. Mater. Interfaces 14, 7392-7404 (2022) | abstract | confirmed |
| C-004 | T. Zhan et al., Effect of thermal boundary resistance between the interconnect metal and dielectric interlayer on temperature increase of interconnects in deeply scaled VLSI, ACS Appl. Mater. Interfaces 12, 22347-22356 (2020) | abstract | confirmed |
| C-005 | Y. He et al., Thermal conductivity mapping of interconnects and active layers of logic chips, IEEE EDTM (2026) | abstract | confirmed |
| C-006 | A. Wang and H. Bao, Size-dependent thermal transport properties of advanced metallic nanowire interconnects, Appl. Phys. Lett. 124, 212202 (2024) | abstract | confirmed |
| C-007 | Z. Huang et al., First demonstration of three-dimensional thermal conductivity distribution measurements of interconnect stacks down to 3nm process nodes, IEEE IEDM (2025) | abstract | confirmed |
| C-008 | B. Vermeersch et al., Multiscale thermal impact of BSPDN: SoC hotspot challenges and partial mitigation, IEEE IEDM (2024) | abstract | confirmed |
| C-009 | Y. Shen et al., Mechanistic insight into BEOL thermal transport via optical metrology and multiphysics simulation, arXiv:2508.07740 (2025) | full_text | corrected |
| C-010 | P. Jiang, X. Qian, R. Yang, Tutorial: Time-domain thermoreflectance (TDTR) for thermal property characterization of bulk and thin film materials, J. Appl. Phys. 124, 161103 (2018) | full_text | corrected |
| C-011 | W.-Y. Woon et al., Thermal management materials for 3D-stacked integrated circuits, Nat. Rev. Electr. Eng. 2, 598-613 (2025) | metadata | unverified |

## Appendix C: Limits of this review

Most outside sources were read as abstracts only, and [C-011] as a record only. Values read from colour-coded figures carry about ±0.1 W/m-K (maps) or ±20% (Fig. 9a markers) and were not checked by a person. Phase 7 re-read them by pixel sampling; Fig. 11(a,b) is assumed to share the colour bar drawn beside Fig. 11(c). Data, fit code and simulation files were not available. The literature search was not exhaustive.
