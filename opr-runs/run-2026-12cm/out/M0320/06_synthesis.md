# Review of "Activated Cellulose-Enabled Multilayer Fluorinated Polyimide Film for High-Temperature Energy Storage"

| | |
|---|---|
| Paper | arXiv:2612.05456v1 (journal DOI doi:10.1016/j.est.2026.125457, not read) |
| Notices on the paper | none found (arXiv listing and Crossref, 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports polyimide films filled with activated cellulose, and a trilayer with a KNbO3-filled core, for capacitive energy storage at high temperature. The data support a large rise in breakdown field when cellulose is added to the polyimide (425 to 629 MV/m at 200 °C) and higher stored energy than the pristine film. They do not support the headline value of 4.53 J/cm3 at 200 °C with efficiency of at least 90 %: in the paper's own Fig. 5c the trilayer's efficiency is about 88 % where it stores that much, and about 3 J/cm3 where it holds 90 %. On that criterion the bilayer, not the trilayer, comes out ahead at 200 °C, while the trilayer remains far above the pristine film and leads at 150 °C. The permittivity of 6.83 is also inconsistent with the paper's energy-storage loops and with the arithmetic of layers in series.

**In plain language.** The work makes thin plastic films that store electrical energy while hot. Adding a little cellulose clearly lets the film withstand a stronger electric field. The advertised best number at 200 °C, however, was apparently taken where the film loses more energy than the stated limit allows. Several explanations offered for the behaviour have not been tested.

## 2. What the paper establishes

- Cellulose-containing films break down at much higher fields than the pristine polyimide at 150 and 200 °C (C-02), with Weibull slopes above 15 (C-01); 0.5 wt% is the best of three loadings at maximum field (E-01).
- The trilayer's breakdown field is retained at 94 % over an 81-fold increase in electrode area, as area scaling predicts (F-04); one film cycles 10^5 times at 400 MV/m without visible change (F-03); six spots agree within a few percent (F-01).
- Film thicknesses and intact interfaces in the images shown (A-05, A-06), preserved imide bands (A-09), higher Tg (A-12), stable permittivity and loss with temperature (B-05), efficiencies at 600 MV/m (E-03).
- A calculated cellulose-polyimide attraction (A-17) and a deflected channel in the simulated trilayer (D-03), as model outputs.
- One imported result matches its source's abstract (G-05).

## 3. Main problems

### 3.1 Critical

#### I-1: The 200 °C headline value does not meet its own efficiency criterion (E-08; Major consequences E-10, G-01)

Read from Fig. 5c for the trilayer (±0.1 J/cm3, ±0.7 % in efficiency):

| Field (MV/m) | Efficiency (%) | Discharged energy (J/cm3) |
|---|---|---|
| 400 | 90.1 | 3.0 |
| 500 | 87.8 | 4.4 |
| 600 | 86.0 | 6.7 |

The text gives 86 % at 600 MV/m, and Fig. 6b places "This work" at 500 MV/m and about 4.55 J/cm3. The 4.53 J/cm3 therefore belongs to about 88 %, not to 90 % or more. Cycling data at 400 MV/m (η about 91 %) allow the crossing to lie somewhat above 400 MV/m, giving 3.0 to 3.6 J/cm3.

The film does reach 4.4 to 4.5 J/cm3, at about 88 %; the paper states the value only at 90 % or more, and ranks films on that criterion (Figs. 5d, 6).

Two consequences follow, each rated Major. The bilayer film holds about 90 % to about 500 MV/m, where it stores 4.1 to 4.5 J/cm3, so the trilayer is not the best film at 200 °C on this criterion (it is at 150 °C, and it beats pristine FPI at both). And the statement that the film outperforms most reported films holds at 150 °C but is not shown at 200 °C: with 3.0 J/cm3 it is above 4 of the 11 comparison points of Fig. 6b (7 at the upper bound of 3.6), and abstracts of works the paper itself cites report 9.40 (C-004), 5.51 (C-005) and 5.8 J/cm3 (C-006) at 200 °C at or above 90 %. Those three were read as abstracts only and their frequencies were not all checked.

![Fig. 5c with the two fields marked](figures/fig5c_eta90.png)

*The efficiency curve of the trilayer (orange, top) meets the 90 % line near 400 MV/m; 4.4 J/cm3 is reached near 500 MV/m. From Fig. 5c of Su et al., arXiv:2612.05456v1; cropped, with two dashed lines and labels added.*

Resolution: tabulate field, efficiency and energy for each film, state the interpolation rule, and correct the value, the abstract, Fig. 5d and Fig. 6b if confirmed.

### 3.2 Major

#### I-2: The permittivity of 6.83 is inconsistent with the paper's other data (B-01, B-02)

For a low-loss film, permittivity follows from the energy loops: εr = 2Ud/(ε0E²). The trilayer gives about 4.2 (200 °C), 4.9 (150 °C and room temperature) and, from the loops of Fig. 5e, 4.7. A film of permittivity 6.83 would store 12.5 J/cm3 at 644 MV/m, against 7.76 measured. Layers in series also bound the value: with outer layers of 4.1 and a core fraction of about 0.31 (from the dashed lines of Fig. 2c) the effective permittivity cannot exceed 5.9, however large the core's. The pristine film disagrees the other way (2.05 by impedance, 3.1 to 4.5 from loops).

The attribution of the rise to cellulose hydroxyl groups (B-02, rated Minor because no conclusion rests on it) also fails on size: at 0.5 wt% they can supply a change of order 0.02 to 0.1, against about 2 measured. Resolution: impedance and low-field loops on the same electrodes with measured area and thickness.

#### I-3: The largest energy values are single points at the characteristic breakdown field (E-09; E-02, Minor)

Every film's highest loop sits exactly at its Weibull Eb, the field at which about 63 % of breakdown specimens have failed. No specimen count, survival fraction or scatter is given, so 9.93 J/cm3 at 150 °C and 7.76 J/cm3 at 200 °C are not shown to be repeatable.

#### I-4: The leakage data are missing, and the breakdown mechanism rests on them (E-06, C-05; E-07, Minor)

The caption and text describe a current-density panel (Fig. 5c). The figure has none; its panel (c) is the 200 °C energy plot. The lower leakage, the 0.86 nm hopping distance and the account of suppressed injection and transport therefore have no visible support.

#### I-5: The roles of activation, KNbO3 and layering are not isolated (A-18, B-07, C-07, G-02)

No film uses non-activated cellulose, no single KNbO3-polyimide layer is measured, and the KNbO3 content is never stated. Most of the gain in breakdown field over the pristine film comes with the single cellulose layer (629 MV/m against 644 for the trilayer, a difference of about two standard errors). The loops show a moderate gain in effective permittivity in the multilayers, which is the part of "improved polarization" that stands.

#### I-6: Hydrogen bonding and its consequences are inferred, not shown (A-10, A-11, G-03)

The 19F CF3 line of the filled film is shifted as a whole by about 3 to 4 ppm (the side features appear to be spinning sidebands and add no evidence). At most about 2 % of the polyimide carbonyls could be bonded to the cellulose present, so a shift of the whole line is not explained by bonding; a referencing offset has not been excluded. Films with cellulose do have higher Tg and modulus in single measurements. No result links that stiffness to lower interfacial loss or slower trees. Resolution: referenced NMR or temperature-dependent infrared, and a non-bonding filler control.

#### I-7: Field redistribution and tree retardation are simulated only (D-04)

Fig. 4 shows delayed and deflected channels in idealized geometries. No field map, parameters, time scale or experimental check is given. The claim holds as a statement about that model.

## 4. Minor and cosmetic points

- "Breakdown failure rate" of 8.8 % and 28.9 % is the drop in Eb from room temperature to 200 °C (C-04).
- "0.94 J cm-3" should be about 0.75; 0.94 is the displacement-axis reading (F-02).
- Fig. 5h: the legend's 329 MV/m does not match the plotted line (about 420), and the two trilayer legend values appear swapped (F-05).
- Fig. 5 caption does not match its panels; Fig. 3b labels the multilayers 0.25 2L and 3L (B-05).
- Ref. 29's abstract describes BaTiO3@PVP in PVDF (18.39 J/cm3, 79.8 %), not PVDF-xylitol with 23.64 J/cm3 (G-04; C-001).
- FPI and cellulose are listed with the same calculated HOMO, -5.93 eV (A-16). The bandgap rise of 0.48 eV rests on a fit choice (A-15).
- Ref. 23's page numbers are those of another article; the record gives 2055-2061.
- Pristine FPI tanδ at 1 kHz reads slightly above 0.005 (B-03).
- Unsupported side explanations: two Tg features (A-13), interfacial loss (B-04), low loss from bonding (B-06), aligned platelets (B-08), trilayer efficiency (E-04), 10 Hz degradation (E-12).
- Differences in Eb, ageing and moisture lack uncertainties (C-03, F-06); the pristine modulus is low (C-06).
- Simulation descriptions need parameters (D-01, D-02).

## 6. References

Ref. 29 does not support its sentence. Ref. 21 supports the energy density and efficiency; its 510 MV/m was not visible. Refs. 30 and 47, cited in the comparison, and ref. 34, cited for Weibull analysis, report values at 200 °C above this film's. Refs. 32 and 33 are consistent with being below it at 150 °C. Refs. 28 and 53 could not be judged. Ref. 1 carries a published correction (C-013); nothing here rests on it. 49 records were checked by DOI lookup (one year mismatch, ref. 4); references 2, 35, 41 and 48 were not checked.

## 7. Methods

Weibull analysis with raw points shown, a loading series and an area-scaling test are sound. Missing: an experimental section, confidence bounds, specimen numbers for loops, the interpolation rule behind the 90 % values, agreement between impedance and loop permittivity, control films, leakage data, model parameters and the supplement.

## 8. What would settle the open questions

1. Field, efficiency and energy tables for 2L and 3L at 400 to 550 MV/m, 200 °C, with replicates (with item 2, the smallest set for the Critical finding).
2. The interpolation and data behind Fig. 5d and Fig. 6, with the selection rule for compared works.
3. Impedance and low-field loops on the same electrodes with measured geometry, plus a KNbO3-polyimide single layer.
4. Specimen numbers and survival at the maximum fields.
5. The leakage panel and fits.
6. Controls: non-activated and non-bonding cellulose, matched thickness, KNbO3 loading.
7. The supplement, experimental section and model parameters.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-11: hydrogen bonding improves thermomechanical stability | established in part |
| A-18: activated cellulose enables the film | established in part |
| B-07: KNbO3 platelets enhance polarization | established in part |
| C-07: polarization and insulation improved together | established in part |
| D-04: interfaces redistribute field and retard trees | established in part |
| E-08: 4.53 J/cm3 at 200 °C, efficiency at least 90 % | contradicted |
| E-09: 9.93 J/cm3 at 150 °C | established in part |
| E-10: trilayer highest at 90 % efficiency | established in part |
| G-02: permittivity-breakdown trade-off decoupled | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | KNbO3 is orthorhombic | 1 | Cannot Evaluate | Minor | High |
| A-02 | Morphology of KNbO3 and cellulose | 1 | Cannot Evaluate | Minor | High |
| A-03 | ECH activation | 2 | Cannot Evaluate | Minor | High |
| A-04 | Thermal stability of activated cellulose | 1 | Cannot Evaluate | Minor | High |
| A-05 | Film thicknesses | 1 | Supported | none | Medium |
| A-06 | Interfaces without delamination | 1 | Supported | none | Medium |
| A-07 | Dense surfaces | 1 | Cannot Evaluate | Minor | High |
| A-08 | Uniform KNbO3 | 1 | Cannot Evaluate | Minor | High |
| A-09 | Imide bands preserved | 1 | Supported | none | High |
| A-10 | 19F NMR as evidence of hydrogen bonding | 2 | Unsupported | Major | Medium |
| A-11 | Hydrogen bonding improves thermomechanical stability | 2 | Partially Supported | Major | Medium |
| A-12 | Higher Tg | 1 | Supported | none | Medium |
| A-13 | Two Tg features assigned to the layers | 2 | Unsupported | Minor | Medium |
| A-14 | Film TGA | 1 | Cannot Evaluate | Minor | High |
| A-15 | Optical bandgap | 2 | Partially Supported | Minor | Low |
| A-16 | DFT injection barriers | 2 | Partially Supported | Minor | Medium |
| A-17 | DFT binding energy | 1 | Supported | none | Medium |
| A-18 | Activated cellulose enables the film | 2 | Partially Supported | Major | Medium |
| B-01 | Trilayer permittivity 6.83 | 3 | Contradicted | Major | High |
| B-02 | Permittivity rise attributed to hydroxyl orientation | 2 | Unsupported | Minor | Medium |
| B-03 | Low loss of single layers | 1 | Partially Supported | Cosmetic | Medium |
| B-04 | Multilayer loss from interfacial relaxation | 2 | Unsupported | Minor | Medium |
| B-05 | Thermal stability of permittivity and loss | 2 | Supported | none | Medium |
| B-06 | Low loss attributed to hydrogen bonds | 2 | Unsupported | Minor | Medium |
| B-07 | KNbO3 enhances polarization | 2 | Partially Supported | Major | Medium |
| B-08 | Platelets aligned | 2 | Unsupported | Minor | Medium |
| C-01 | Weibull shape parameter | 1 | Supported | none | Medium |
| C-02 | Single-layer breakdown fields | 2 | Supported | none | Medium |
| C-03 | Trilayer has higher Eb than L and 2L | 2 | Partially Supported | Minor | Medium |
| C-04 | Breakdown failure rate | 1 | Contradicted | Minor | High |
| C-05 | Mechanism of higher breakdown field | 2 | Unsupported | Major | Medium |
| C-06 | Young's modulus | 2 | Partially Supported | Minor | Medium |
| C-07 | Polarization and insulation improved together | 2 | Partially Supported | Major | Medium |
| D-01 | Simulated tree in single layers | 2 | Partially Supported | Minor | Medium |
| D-02 | Interface and platelets in the simulation | 2 | Partially Supported | Minor | Medium |
| D-03 | More tortuous path in 3L | 1 | Supported | none | Medium |
| D-04 | Interfaces redistribute field and retard trees | 2 | Partially Supported | Major | Medium |
| E-01 | 0.5 L is the best single layer | 2 | Supported | none | Medium |
| E-02 | Maximum energy density of the trilayer | 2 | Partially Supported | Minor | Medium |
| E-03 | Efficiency at 600 MV/m | 2 | Supported | none | High |
| E-04 | Trilayer efficiency loss from interfaces | 2 | Unsupported | Minor | Medium |
| E-05 | Narrower loop and lower remanence | 1 | Cannot Evaluate | Minor | High |
| E-06 | Lower leakage current | 2 | Cannot Evaluate | Major | High |
| E-07 | Hopping distance | 2 | Cannot Evaluate | Minor | High |
| E-08 | 4.53 J/cm3 at 200 °C with η of at least 90 % | 3 | Contradicted | Critical | High |
| E-09 | 9.93 J/cm3 at 150 °C | 3 | Partially Supported | Major | Medium |
| E-10 | Trilayer highest at η of at least 90 % | 2 | Partially Supported | Major | Medium |
| E-11 | 10 Hz performance | 2 | Cannot Evaluate | Minor | High |
| E-12 | Cause of low-frequency degradation | 2 | Unsupported | Minor | Medium |
| F-01 | Spatial uniformity | 1 | Supported | none | High |
| F-02 | 0.94 J/cm3 | 1 | Contradicted | Minor | High |
| F-03 | Cycling stability | 2 | Supported | none | Medium |
| F-04 | Electrode-area scaling | 2 | Supported | none | Medium |
| F-05 | Moisture tolerance | 2 | Partially Supported | Minor | Medium |
| F-06 | Aging retention | 2 | Partially Supported | Minor | Medium |
| G-01 | Outperforms most reported films | 3 | Partially Supported | Major | Medium |
| G-02 | Trade-off decoupled | 2 | Partially Supported | Major | Medium |
| G-03 | Conclusion on mechanism of reduced loss and trees | 2 | Unsupported | Major | Medium |
| G-04 | PVDF-xylitol result attributed to ref. 29 | 2 | Contradicted | Minor | Medium |
| G-05 | Gradient-layer energy density from ref. 21 | 1 | Supported | none | Medium |
| G-06 | Breakdown field of ref. 21 | 1 | Cannot Evaluate | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Y. Su et al., High energy storage under the regulation of polymer phase structure, Small 21, 2410354 (2025) | abstract | confirmed |
| C-002 | Y. Wang et al., Gradient-layered polymer nanocomposites with significantly improved insulation performance for dielectric energy storage, Energy Storage Mater. 24, 626-634 (2020) | abstract | confirmed |
| C-003 | J.-J. He et al., Dielectric properties of fluorinated aromatic polyimide films with rigid polymer backbones, Polymers 14, 649 (2022) | full_text | confirmed |
| C-004 | Z. Chang et al., Remarkably boosted high-temperature energy storage of a polymer dielectric induced by polymethylsesquioxane microspheres, Mater. Horiz. 12, 284-292 (2025) | abstract | confirmed |
| C-005 | M. Li et al., A bi-gradient dielectric polymer/high-κ nanoparticle/molecular semiconductor ternary composite for high-temperature capacitive energy storage, Adv. Sci. 10, 2302949 (2023) | abstract | confirmed |
| C-006 | T. Zeng et al., Scalable hybrid films of polyimide-animated quantum dots for high-temperature capacitive energy storage utilizing quantum confinement effect, Adv. Funct. Mater. 35, 2419278 (2025) | abstract | confirmed |
| C-007 | Z. Xie et al., Interfacial engineering using covalent organic frameworks in polymer composites for high-temperature electrostatic energy storage, Adv. Funct. Mater. 34, 2314910 (2024) | abstract | confirmed |
| C-008 | Z. Pei et al., Wide-bandgap heterostructured dielectric polymers by rapid photo-crosslinking for high-temperature capacitive energy storage, Adv. Funct. Mater. 34, 2307639 (2024) | abstract | confirmed |
| C-009 | Y. Su et al., Fluorinated polyimides incorporated with heterogeneous ZrO2@KNbO3 as multiple carrier transport barriers for ultra-high energy storage, Chem. Eng. J. 500, 157559 (2024) | metadata | unverified |
| C-010 | R. Wang et al., Designing tailored combinations of structural units in polymer dielectrics for high-temperature capacitive energy storage, Nat. Commun. 14, 2406 (2023) | abstract | confirmed |
| C-011 | IEEE Guide for the Statistical Analysis of Electrical Insulation Voltage Endurance Data, IEEE Std 930-1987 | abstract | confirmed |
| C-012 | Q. Li et al., Dielectric polymers for high-temperature capacitive energy storage, Chem. Soc. Rev. 50, 6369 (2021) | abstract | confirmed |
| C-013 | Li et al., Correction to ref. 1 of the paper, Nature (2016) | metadata | unverified |

## Appendix C: Limits of this review

- The supplement (Figs. S2 to S25, Table S1) was not available; claims resting on it are Cannot Evaluate.
- The journal version was not read; values may differ there.
- Except C-003, outside sources were read as abstracts only; ref. 28 (C-009) was not read, and only the record of the correction to ref. 1 (C-013) was checked.
- Plot values were read from embedded images of about 200 ppi; the 90 % crossing depends on differences of about 1 % in efficiency.
- The layer fraction used in the series bound comes from lines drawn on one SEM image. The hydroxyl estimate assumes a density of 1.45 g/cm3 and a 1.7 D dipole.
- No raw data were available.
