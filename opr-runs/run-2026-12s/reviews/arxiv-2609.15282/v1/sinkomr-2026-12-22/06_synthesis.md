# Review of "Growth of superconducting boron doped diamond on 4inch silicon wafers"

| | |
|---|---|
| Paper | arXiv:2609.15282, v1 |
| Notices on the paper | none found (arXiv page; Crossref record of the published version, doi:10.1016/j.cartre.2026.100712, which was not compared) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports boron-doped diamond grown on 4-inch silicon at six gas-phase B/C ratios, with resistive transitions, critical fields, Raman boron estimates and a three-point radial study. The central demonstration holds: films at 12k and above superconduct, Tc rises to about 4 K, and on the 24k wafer superconductivity extends to 4.2 cm from the centre. The exact location of the optimum, the central 2-inch uniformity and the comparison with 2-inch growth are stated more strongly than the data allow. The main reason is that each condition is a single film of unreported thickness, and the 2-inch baseline rests on references that are either unreachable here or do not show what is cited.

**In plain language.** The team made superconducting diamond coatings on large silicon discs, and the measurements show that it works. How much boron is "best", how even the coating is, and whether large discs take up boron less well than small ones are less certain than the text says.

## 2. What the paper establishes

- Resistive superconductivity above 2 K in all films but 6k, and a rise of Tc from 12k to 24k (C-01, C-02).
- Critical fields at 2 K, consistent with the table (C-05, C-06, C-07, D-04); the field values and four of five Tc values reproduce from the plotted curves.
- Superconductivity across the measured radius of one wafer, with Tc highest at 2.3 cm and lower at 4.2 cm (D-01, D-06).
- No gross change of surface morphology or apparent grain size with doping (B-05, B-08).
- Raman boron estimates that order the radial positions as Tc does (E-08), with published relations applied and their limits for absolute values stated (E-04, E-07).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The location of the optimum is not resolved (C-03)

The maximum at 24k beats 30k by 0.05 K and 36k by about 0.2 K, with one film per ratio and transition widths of about 0.5 K. On the 24k wafer the mid piece (4.19 K) exceeds the quoted maximum, and films grown at one ratio span about 2.4–4.6 K in a compilation [C-005] (various thicknesses, wafer size not stated). Established: Tc rises to 24k and does not rise further, which is enough for the conclusion that more boron does not necessarily help (C-08, Minor). Resolve with replicate growths of matched thickness at 24k–36k.

#### I-2: Uniformity over 2 inches is inferred from two radii (D-05)

Only 0 and 2.3 cm (a 4.6 cm diameter) on one radius carry high Tc; the next point, 4.2 cm, is at 3.3 K. The paper says its measurements "indicate" this along one radial direction, but still extends it to a 2-inch diameter. A map at more radii and azimuths would settle it.

#### I-3: The Raman trend depends on the method chosen (E-06)

The rise to 30303 ppm and fall at 36421 ppm comes from the two low-wavenumber analyses; the zone-centre method gives its lowest superconducting-film value at 30k. The top steps are 6–9% (the last is about 2 cm⁻¹ of peak position) with no uncertainties. SIMS or fitted uncertainties would decide it.

#### I-4: The 2-inch comparison and its interpretation are weakly based (F-02, F-03, F-05, F-06)

[18] is a contact-resistance paper on one film. It states no wafer size and no optimum; its compilation figure is loosely consistent with a peak at 12k, but has only one or two uncontrolled films at each higher ratio [C-005]. The boron comparison uses three values from [17], which could be read only as an abstract, against films of unreported thickness grown under different pressure and power. The 4-inch 18k film (3.35e21, 3.75 K) already nearly matches two of the three [17] points, so the ratios said to be required are overstated. By the paper's own Bernard values, the 12k film holds 1.18 times the unity-efficiency amount. Lower incorporation at 4-inch may well be true; it is not yet shown. Matched 2- and 4-inch growths with SIMS would resolve it.

## 4. Minor and cosmetic points

- Table 1 gives Tc = 2.90 K for 12k; Fig. 2a gives 2.95 K (C-04).
- Radial Tc values are 0.03–0.04 K above Fig. 3b (D-02).
- Five gas ratios follow 10–50% dilution of the premix exactly; 60% would give 35714, not 36421 ppm (B-02). Check the flows.
- The Fig. 5 "24kcent" spectrum coincides with the Fig. 4a "24k" spectrum, although they are described as different pieces (E-09). Extracted from raster figures; confirm with raw files.
- The introduction's "above 4 T" holds in [3] only for the transition onset; [3] quotes at least 3.5 T (A-02).
- "Optimum" and "non-monotonic" rest on one growth per ratio (C-08).
- The 30k Raman trace has an unmentioned band near 1580 cm⁻¹ (E-01).
- The data-catalogue address is missing (B-09).
- Grain-size means lack method details; the stated direction of segmentation bias is not shown (B-04, B-06).
- Zone-centre broadening saturates above about 18k (E-02); the low-boron reading of 6k sits against the paper's own 4.9e21 ZCP value (E-03).
- The choice of the Bernard method is made by agreement with superconductivity (E-05); the power-density explanation is untested (F-07).
- Unsourced or unreachable background and comparison statements: A-05, F-01, F-04, F-08.

## 6. References

[3] supports Tc; the 4 T figure holds only on an onset criterion. [18] does not support the use made of it. [17] was read only as an abstract. [19] and the Mortet papers were not read; the Bernard relation was checked against a secondary source [C-006]. [8] was read as an abstract, which gives no 11 K value; the value agrees with a primary source [C-002].

## 7. Methods

Transport extraction is clearly defined and largely reproducible from the figures. Replication, film thickness and uncertainties are the main gaps. Raman boron values are appropriately labelled as relative, but carry no uncertainties or independent anchor. SEM supports a no-gross-change statement. No data address is given.

## 8. What would settle the open questions

1. Replicate growths at 24k, 30k, 36k with thickness reported.
2. Matched 2- and 4-inch growths, with SIMS.
3. Radial and azimuthal map of one wafer.
4. Raw R(T), R(H) and Raman files with fit uncertainties, and the flow log.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-05: No grain-size trend | established |
| C-01: Superconductivity above 2 K | established |
| C-02: Tc rises to 24k | established |
| C-03: Maximum at 24k | established in part |
| C-06: Critical field of 24k | established |
| D-01: Radial pattern | established |
| D-05: Central two inches | established in part |
| D-06: Feasibility | established |
| E-06: Raman trend | established in part |
| E-08: Radial Raman variation | established |
| F-05: Higher B/C needed on 4-inch | established in part |
| F-06: Reduced incorporation efficiency | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Ekimov Tc | 1 | Supported | none | High |
| A-02 | Ekimov critical field | 1 | Partially Supported | Minor | High |
| A-03 | 11 K films | 1 | Supported | none | Medium |
| A-04 | Devices | 1 | Supported | none | Medium |
| A-05 | Devices from 2-inch | 1 | Cannot Evaluate | Minor | Low |
| A-06 | Edge inhomogeneity | 1 | Supported | none | Medium |
| B-01 | Growth conditions | 1 | Supported | none | Medium |
| B-02 | 36k gas ratio | 1 | Cannot Evaluate | Minor | Medium |
| B-03 | Nominal concentrations | 1 | Supported | none | High |
| B-04 | Mean grain sizes | 1 | Cannot Evaluate | Minor | Medium |
| B-05 | No grain-size trend | 1 | Supported | none | Medium |
| B-06 | Segmentation bias | 1 | Unsupported | Minor | Medium |
| B-07 | Tc not from grain size | 1 | Supported | none | Medium |
| B-08 | Morphology not degraded | 1 | Supported | none | High |
| B-09 | Raw data location | 1 | Cannot Evaluate | Minor | High |
| C-01 | Superconductivity above 2 K | 2 | Supported | none | High |
| C-02 | Tc rises to 24k | 1 | Supported | none | High |
| C-03 | Maximum at 24k | 2 | Partially Supported | Major | Medium |
| C-04 | 12k Tc value | 1 | Contradicted | Minor | High |
| C-05 | Widths and fields table | 1 | Supported | none | High |
| C-06 | Critical field of 24k | 1 | Supported | none | High |
| C-07 | Field pairs | 1 | Supported | none | High |
| C-08 | Optimum doping | 2 | Partially Supported | Minor | Medium |
| D-01 | Radial pattern | 2 | Supported | none | High |
| D-02 | Radial Tc numbers | 1 | Partially Supported | Minor | Medium |
| D-03 | Centre repeat | 1 | Supported | none | High |
| D-04 | Radial critical fields | 1 | Supported | none | High |
| D-05 | Central two inches | 2 | Partially Supported | Major | Medium |
| D-06 | Feasibility | 2 | Supported | none | Medium |
| E-01 | Spectral features | 1 | Supported | none | High |
| E-02 | Zone-centre phonon broadening | 1 | Partially Supported | Minor | Medium |
| E-03 | 6k low boron | 1 | Partially Supported | Minor | Medium |
| E-04 | Bernard values | 1 | Supported | none | Medium |
| E-05 | Bernard most plausible | 1 | Partially Supported | Minor | Medium |
| E-06 | Raman trend | 2 | Partially Supported | Major | Medium |
| E-07 | Conclusion on methods | 1 | Supported | none | High |
| E-08 | Radial Raman variation | 2 | Supported | none | Medium |
| E-09 | Three separate Raman pieces | 1 | Unsupported | Minor | Medium |
| F-01 | 2-inch 6k superconductivity | 2 | Cannot Evaluate | Minor | Medium |
| F-02 | 2-inch optimum at 12k | 2 | Unsupported | Major | Medium |
| F-03 | Optimum shifts with diameter | 2 | Unsupported | Major | Medium |
| F-04 | Bennett values | 2 | Cannot Evaluate | Minor | Low |
| F-05 | Higher B/C needed on 4-inch | 2 | Partially Supported | Major | Medium |
| F-06 | Reduced incorporation efficiency | 2 | Partially Supported | Major | Medium |
| F-07 | Plasma power density | 2 | Unsupported | Minor | Medium |
| F-08 | 2-inch radial behaviour | 1 | Cannot Evaluate | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | E. A. Ekimov et al. (doi:10.1038/nature02449) | full_text | corrected |
| C-002 | H. Umezawa et al. (arXiv:cond-mat/0503303) | full_text | confirmed |
| C-003 | Y. Takano (doi:10.1088/0953-8984/21/25/253201) | abstract | unverified |
| C-004 | J. J. Bennett et al. (doi:10.1016/j.cartre.2024.100353) | abstract | confirmed |
| C-005 | S. A. Manifold et al. (doi:10.1016/j.carbon.2021.02.079) | full_text | corrected |
| C-006 | P. Szirmai et al. (arXiv:1305.2366) | full_text | confirmed |
| C-007 | M. Bernard (doi:10.1016/j.diamond.2003.10.051) | metadata | unverified |
| C-008 | V. Mortet et al. (doi:10.1016/j.carbon.2017.01.022) | metadata | unverified |
| C-009 | S. Mandal et al. (doi:10.1021/nn2018396) | abstract | confirmed |
| C-010 | T. Bautze et al. (doi:10.1016/j.carbon.2014.01.060) | metadata | unverified |
| C-011 | J. A. Cuenca et al. (doi:10.1016/j.carbon.2022.08.084) | abstract | confirmed |
| C-012 | V. Mortet et al. (doi:10.1016/j.diamond.2019.01.028) | metadata | unverified |
| C-013 | V. Mortet et al. (doi:10.1016/j.carbon.2020.06.075) | metadata | unverified |

## Appendix C: Limits of this review

Full text of [17], [19], [20]–[22] not read; publisher and repository hosts for several were blocked. An open copy of [17] is listed at orca.cardiff.ac.uk, which this session's network settings do not allow; reading it would test F-01, F-04, F-05, F-06 and F-08. The published version was not compared with v1. No raw data: plotted values come from colour extraction of embedded figure rasters (about ±0.01 K, ±0.01 T). No supplementary material exists for v1.
