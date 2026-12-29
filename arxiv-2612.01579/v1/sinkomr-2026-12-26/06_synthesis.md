# Review of "Influence of the reduction temperature of TiO2/rGO nanotubes on the structural defects studied by Raman spectroscopy"

| | |
|---|---|
| Paper | arXiv:2612.01579v1 (the listing names a journal version, DOI 10.1007/s13538-025-01781-2, which was not opened) |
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

The paper anneals graphene-oxide-coated TiO2 nanotube films at 400, 420, 450 and 500 °C and concludes, mainly from Raman spectroscopy, that 420 °C is optimal. The TiO2 crystallizes to anatase and the carbon bands narrow sharply from 420 °C up, with less defect-related intensity: that much holds. The stronger statements do not. The FTIR traces labelled 400 and 420 °C are the same data shifted vertically; the printed ID/IG values do not follow from the fitted curves in the same figure; the plotted defect distance is a rescaled 1/(ID/IG), not a point-defect distance; and the band-gap reduction is not in the paper's own Tauc plot. No finding is rated Critical, because a narrower form of each headline claim survives.

**In plain language.** The authors heated a coated material to several temperatures and say 420 °C is best. Heating does change the material, but the figures do not show clearly that 420 °C is better than 450 or 500 °C. Two curves presented as different samples are identical. Nothing about how well the material actually works (for light-driven cleaning, electricity or CO2) was measured.

## 2. What the paper establishes

- GO powder decomposes in three thermal steps (A-01, A-02, A-03).
- The anodized tubes are amorphous before annealing (A-05), about 57 nm across and 1.75 µm long (B-01); annealed films show anatase (C-01, apart from one quoted line position).
- The carbon G band is much narrower and the D/G height much lower at 420, 450 and 500 °C than in the untreated and 400 °C samples (established in part: D-02, D-03).
- Sheets lie over parts of the nanotube array (I-01, in the narrower sense).
- Showing fitted components on the Raman data, and pore histograms with standard deviations, lets a reader check much of this.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Two FTIR traces are one dataset (G-03, G-04)

In Fig. 8, which is stored as vector paths, the curves labelled 400 °C and 420 °C agree to within 0.003 pt over the whole range after a constant vertical shift, noise included, on traces about 30 pt high; the closest other pair differs by 5 pt or more. Separate measurements do not share noise. The paper therefore shows no FTIR evidence distinguishing 400 from 420 °C, and it cannot be told which sample the curve belongs to. A reduction between the untreated and the 450/500 °C samples remains visible. The raw files would resolve it.

![Fig. 8 and an overlay of its 400 and 420 °C traces](figures/fig8_400_420.png)

*Lower panel: red dashes (420 °C) lie on the black trace (400 °C). From Fig. 8 of Pinheiro et al., arXiv:2612.01579v1; upper panel cropped, lower panel redrawn from the figure's vector paths and overlaid with a vertical shift only.*

#### I-2: Raman ratios do not follow from the plotted fits (D-03, D-04)

Printed ID/IG for untreated to 500 °C is 1.32, 1.26, 0.51, 0.73, 0.83. The fitted curves in Fig. 5b give height ratios 1.40, 1.09, 0.44, 0.50, 0.46 and height × width ratios of about 2.3, 2.3, 1.1, 0.8, 1.05. Neither reproduces the printed set, and by height 420, 450 and 500 °C are nearly level. The fall in D/G from untreated to 420 °C survives, shown in single spectra. The text also says the G width rises at 400 °C and cites Table 1; Table 1 has no widths, and the fitted widths are 68, 60, 31, 36, 33 cm-1, a fall at 400 °C (D-02, Minor). Fit output and the ratio definition would settle it.

#### I-3: The larger defect distance at 420 °C rests on those ratios (F-01)

Every plotted LD equals 4.8 nm divided by the printed ID/IG. That inverse-linear form is the Tuinstra-Koenig crystallite-size law. For point defects the standard relation is LD² = (1.8±0.5)×10⁻⁹ λ⁴/(ID/IG) for LD ≥ 10 nm [C-001]; at 532 nm the printed ratios would give 10.5, 10.7, 16.8, 14.1 and 13.2 nm (about ±14 %), if that relation and branch apply. The formula changes the values, not their order (F-05, Minor). The margin of 420 °C over 450 and 500 °C rests on ratios that the plotted fits do not reproduce.

#### I-4: 420 °C is not shown to be an optimum (F-03, F-02)

The evidence is one displayed spectrum per temperature. G position does not separate 420 from 500 °C, G widths at 420 to 500 °C differ by a few cm-1, and no performance is measured. The step-by-step account of functional groups being removed, re-formed at 450 °C and removed again has no measurement that counts them. Established instead: the 420 °C spectrum shown has the lowest D/G and narrowest G, by small margins over 450 and 500 °C. Replicate films with Raman statistics and a functional test would settle it.

#### I-5: Band gap (H-03, H-04)

The Tauc fits sit at 660 to 750 nm, outside the spectra shown, where absorbance is near 0.001 or less; the measurement geometry for a film on titanium foil is not described. In Fig. 9b the untreated sample has the same intercept (about 1.755 eV) as 400, 420 and 450 °C, so the conclusion's "corresponding reduction in band gap energy" is contradicted by the figure; the 500 °C value is only about 0.015 eV lower. For the same reasons the absorbance data do not confirm the Raman results (H-01, Minor). Diffuse-reflectance spectra with blank and fit ranges would settle it.

#### I-6: Electrical properties were not measured (F-04)

No electrical measurement is reported, yet a change in electrical properties is attributed to reduction, and the conclusion says 420 °C enhances conductivity. Sheet resistance against annealing temperature would settle it.

#### I-7: Morphology statements (B-04, I-01)

Pore means differ (55.0, 45.2, 52.24, 63.8 nm; SD 8 to 11) between single imaged films, so temperature as cause is not isolated; there is no annealed bare-tube control, the 25 °C point in Fig. 7 is the bare-tube value, and Fig. 7 plots about 55 nm at 450 °C where Fig. 4c gives 52.24. The images show sheets over parts of the array, not uniform TiO2/rGO nanotubes.

#### I-8: Edge defects are not isolated (I-02)

ID/IG and band widths do not say which kind of defect changed. Less Raman disorder is shown; fewer edge defects is not.

## 4. Minor and cosmetic points

- A-04 (Minor): No quality measure or reference criterion is stated.
- B-02 (Minor): Fig. 4d shows a large wrinkled sheet over the 500 °C sample.
- B-03 (Minor): Its observational premise fails and TGA of free GO does not transfer directly.
- C-01 (Minor): Anatase is established, but the B1g value disagrees with the plotted peak.
- C-02 (Minor): Broad humps in unannealed samples do not by themselves show a phase change.
- D-01 (Minor): The decomposition is shown, but some components do not look Lorentzian and fit settings are absent.
- D-02 (Minor): The fitted G width falls, not rises, at 400 °C, and no widths are tabulated.
- D-05 (Minor): Raman disorder changes fit partial reduction but do not measure sp3 fraction.
- D-06 (Minor): No sp2/sp3 ratio is measured and the printed ID/IG trend points the other way.
- D-07 (Minor): The downshift at 420 °C and above holds, but the 400 °C entry disagrees with Fig. 5b.
- E-01 (Minor): G' position is not monotonic and returns to its untreated value at 500 °C.
- E-02 (Minor): The band vanishes from the fits, but it is only one disorder indicator and the 400 °C sample stays disordered.
- E-03 (Minor): D+D' reappears in single spectra, but a quality loss is weakly shown.
- E-04 (Minor): The band's use as a stacking and edge-defect marker is asserted without a checked basis.
- E-05 (Minor): No layer-number or spacing measurement is shown.
- F-05 (Minor): LD follows the crystallite-size form, not the point-defect relation; the ordering is unchanged.
- G-01 (Minor): Features exist in that region, but per-sample assignments cannot be checked from the figure.
- G-02 (Minor): An O-H stretch envelope cannot by itself show GO-TiO2 bonding.
- G-05 (Minor): The percentage cannot be derived from an unlabelled axis and no method is given.
- G-06 (Minor): No test links a 2350 cm-1 dip to D* positions.
- H-01 (Minor): Very small absorbances from an undescribed sample geometry cannot confirm reduction.
- H-02 (Minor): An exponent of one half belongs to the indirect-allowed plot, not the direct one.
- I-03 (Minor): Partial reduction with narrower bands holds; integration into a matrix is not shown.
- I-04 (Minor): Photocatalytic activity and CO2 uptake were not measured. The CO2 argument is a dip near 2350 cm-1, where atmospheric CO2 also absorbs (from recollection; no source was opened), and which is absent from the untreated trace.
- I-05 (Cosmetic): The cited work reports Se doping, not noble-metal deposition.

## 6. References

[15] does not support the statement it is cited for (I-05). [35] supports CO2 capture by GO foams only; its DOI as printed is wrong and it carries a correction that does not affect this use. [27], [34] and [36] could be confirmed only as records. [28] and [37] were read in part or as abstract and do not settle the point they are cited for. References not on the reading list had their records checked but were not read; two mismatch on year only ([12], [16]).

## 7. Methods

TGA is adequate for its purpose. SEM histograms show within-image spread but lack replicates and controls. Raman decomposition is shown but fit settings, power at the sample and replication are not. FTIR has no ordinate and one duplicated trace. The UV-Vis procedure does not describe how films were measured. No data availability statement is given.

## 8. What would settle the open questions

1. Raw FTIR files for the 400 and 420 °C samples.
2. Raman spectra and fit output with the ID/IG definition and G widths.
3. Maps on at least three films per temperature at low laser power.
4. LD from a point-defect relation with a branch check.
5. Diffuse-reflectance UV-Vis; XPS C/O; a photodegradation and a conductivity test.

Items 1 to 3 would resolve most of the Major findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: diameter tuned by temperature | established in part |
| D-03: ID/IG falls up to 420 °C | established in part |
| F-01: larger LD at 420 °C | established in part |
| F-03: 420 °C optimum | established in part |
| G-04: reduction of functional groups | established in part |
| I-01: uniform TiO2/rGO nanotubes | established in part |
| I-02: fewer edge defects | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | three TGA events | 1 | Supported | none | High |
| A-02 | second event and its assignment | 1 | Supported | none | Medium |
| A-03 | DTG maxima | 1 | Supported | none | High |
| A-04 | TGA shows GO quality | 1 | Unsupported | Minor | Medium |
| A-05 | amorphous as-anodized tubes | 1 | Supported | none | High |
| B-01 | bare tube dimensions | 1 | Supported | none | Medium |
| B-02 | GO dispersion absent at 500 °C | 1 | Contradicted | Minor | Medium |
| B-03 | film degradation at 500 °C | 1 | Unsupported | Minor | Medium |
| B-04 | diameter tuned by temperature | 2 | Partially Supported | Major | Medium |
| C-01 | anatase after annealing | 1 | Partially Supported | Minor | High |
| C-02 | broad humps show phase change | 1 | Unsupported | Minor | Medium |
| D-01 | Lorentzian decomposition | 1 | Partially Supported | Minor | Medium |
| D-02 | G width rises then falls | 2 | Contradicted | Minor | Medium |
| D-03 | ID/IG falls up to 420 °C | 2 | Partially Supported | Major | Medium |
| D-04 | printed ID/IG values | 2 | Contradicted | Major | Medium |
| D-05 | sp3 to sp2 conversion | 2 | Partially Supported | Minor | Medium |
| D-06 | sp2/sp3 increase at 450 and 500 °C | 2 | Unsupported | Minor | Medium |
| D-07 | G position shift | 2 | Partially Supported | Minor | Medium |
| E-01 | G' shift shows reduction | 2 | Unsupported | Minor | Medium |
| E-02 | D+D' and defects up to 420 °C | 2 | Partially Supported | Minor | Medium |
| E-03 | defects form above 420 °C | 2 | Partially Supported | Minor | Medium |
| E-04 | D+D'' as edge-defect marker | 2 | Unsupported | Minor | Low |
| E-05 | exfoliation | 2 | Unsupported | Minor | Medium |
| F-01 | larger LD at 420 °C | 2 | Partially Supported | Major | Medium |
| F-05 | LD values and formula | 2 | Contradicted | Minor | High |
| F-02 | reduction sequence | 2 | Unsupported | Major | Medium |
| F-03 | 420 °C optimum | 2 | Partially Supported | Major | Medium |
| F-04 | electrical change from reduction | 2 | Unsupported | Major | High |
| G-01 | FTIR band assignments | 1 | Partially Supported | Minor | Medium |
| G-02 | Ti-OH shows GO-TiO2 interaction | 2 | Unsupported | Minor | Medium |
| G-03 | separate FTIR spectra per temperature | 1 | Contradicted | Major | High |
| G-04 | reduction of functional groups | 2 | Partially Supported | Major | Medium |
| G-05 | OH decrease of 25 points | 2 | Unsupported | Minor | Medium |
| G-06 | CO2 explains D* anomaly | 3 | Unsupported | Minor | Medium |
| H-01 | UV-Vis confirms Raman | 2 | Unsupported | Minor | Medium |
| H-02 | Tauc exponent and transition type | 1 | Contradicted | Minor | High |
| H-03 | gap of 1.7 to 1.8 eV | 2 | Unsupported | Major | Medium |
| H-04 | band gap reduced by treatment | 2 | Contradicted | Major | Medium |
| I-01 | uniform TiO2/rGO nanotubes | 2 | Partially Supported | Major | Medium |
| I-02 | fewer edge defects | 2 | Partially Supported | Major | Medium |
| I-03 | successful reduction with better crystallinity | 2 | Partially Supported | Minor | Medium |
| I-04 | promise for photocatalysis and CO2 storage | 2 | Unsupported | Minor | High |
| I-05 | noble metal deposition citation | 1 | Unsupported | Cosmetic | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | L. G. Cançado et al. (doi:10.1021/nl201432g) | full_text | confirmed |
| C-002 | A. C. Ferrari and J. Robertson et al. (doi:10.1103/PhysRevB.61.14095) | abstract | confirmed |
| C-003 | S. Patil and S. D. Kaushik et al. (arXiv:2508.16219) | full_text | confirmed |
| C-004 | M. Stiller et al. (arXiv:1702.07586) | full_text | confirmed |
| C-005 | A. Y. Lee et al. (doi:10.1016/j.apsusc.2020.147990) | abstract | confirmed |
| C-006 | Abid et al. (doi:10.1038/s41598-018-21686-2) | abstract | confirmed |
| C-007 | B. E. Arango Hoyos et al. (doi:10.1038/s41598-023-41683-4) | abstract | confirmed |
| C-008 | P. Mallet-Ladeira et al. (doi:10.1016/j.carbon.2014.09.006) | metadata | unverified |
| C-009 | A. E. F. Oliveira et al. (doi:10.1007/s10853-018-2473-3) | metadata | unverified |
| C-010 | W. Xie et al. (doi:10.1038/s41598-018-27135-4) | abstract | confirmed |
| C-011 | G. Habibi Jetani et al. (doi:10.1140/epjp/s13360-020-00739-4) | metadata | unverified |
| C-012 | K. F. Albertin et al. (doi:10.1016/J.DIAMOND.2023.110086) | metadata | unverified |
| C-013 | T. F. Emiru and D. W. Ayele (doi:10.1016/j.ejbas.2016.11.002) | metadata | unverified |

## Appendix C: Limits of this review

- The journal version was not opened; it may differ.
- [1], [27], [34], [36], [38] reached only as records; [28], [35], [37] not read in full. No Major finding or Contradicted verdict rests on them.
- The atmospheric origin of the 2350 cm-1 dip and the behaviour of the D+D'' band are from recollection and carry no verdict alone.
- Values read from figures carry the stated reading uncertainties; the raw data were not available.
