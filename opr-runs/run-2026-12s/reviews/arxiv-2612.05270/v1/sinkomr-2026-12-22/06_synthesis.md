# Review of "Fabrication of NbTiN Thin Films by DC Magnetron Sputtering: Influence of Deposition Pressure on Microstructure, Defects, and Superconductivity"

| | |
|---|---|
| Paper | arXiv:2612.05270v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports NbTiN films sputtered at six pressures (5 to 18 × 10-3 mbar) and finds that, as pressure rises, texture changes from (200) to (111), positron lifetime and S-parameter rise and Tc falls from about 14.4 to 11.8 K. These trends are clearly shown. What is not shown is that the vacancy-type defects are what moves Tc: all six points come from one pressure series, film composition is not measured, and between 15 and 18 × 10-3 mbar Tc drops by about 1 K while the average lifetime barely changes. Stress, defect concentration, reproducibility across processes and the "essential" role of defect control are each stated more strongly than the evidence allows.

**In plain language.** The authors made superconducting films at different gas pressures. Higher pressure gave films with more tiny holes and a lower superconducting temperature. Both clearly happen together, but the study does not test whether the holes cause the drop, or whether something else that also changes with pressure, such as the film's chemical makeup, does.

## 2. What the paper establishes

- A morphology and texture change with pressure (C-01, C-02, D-01, D-02) and a fall of the out-of-plane lattice parameter from 4.40 to 4.34 Å (D-03), recomputed here from Fig. 3.
- Positron signals of open volume rise with pressure: τav 0.191 to 0.322 ns and S 0.519 to 0.541 (E-01, E-02), with a growing share of the long-lifetime component (E-06) and larger τ1 (E-05). Larger, or possibly more numerous, open-volume defects are a fair reading (E-03).
- Tc falls monotonically (F-01) and co-varies with the positron signals (F-02).
- Good practice worth noting: two positron techniques, depth-resolved profiles that separate film from substrate, and lifetime components whose weighted sum reproduces τav (B-03).
- The series varies one set parameter (B-01); elements Nb, Ti and N are present (C-05); roughness values are consistent between text and figure (C-07); the mean-free-path picture of dense growth is standard (C-04); the summary of the earlier HiPIMS study carries the needed "generally" (A-02, abstract only); the gap the study addresses is modestly stated (A-04); sputtered-film properties depend on conditions (A-01).

## 3. Main problems

### 3.1 Critical

None. Each headline claim survives in at least a narrower form.

### 3.2 Major

#### I-1: A one-variable series does not isolate defects as the cause of the Tc fall (F-03, F-05)

Pressure changes several things at once. Composition (N/metal, Nb/Ti, O) is not measured, and N content is reported to change NbTiN structure and Tc [C-002]. Recomputed from Fig. 5, pressure tracks Tc more closely (r ≈ -0.985) than τav does (r ≈ -0.93). The short component τ1 tracks Tc about as closely as any variable (r ≈ -0.99), but it also rises steadily with pressure, so the two cannot be separated. From 15 to 18 × 10-3 mbar, Tc drops 1.0 K while τav moves 0.002 ns and S 0.002. "Average size" of defects is not a measured quantity; τav mixes size and intensity, as p. 2 of the paper says. "Essential" is further weakened by the abstract of the authors' cited HiPIMS study, which reports Tc improving despite higher defect concentration in dense films [C-001]. The established statement is that Tc falls as open-volume signals rise across this pressure series. Resolution: measure composition of all six films; vary defect content at matched composition.

#### I-2: Reproducibility across sputtering processes is asserted, not shown (F-04)

No HiPIMS value or plot appears. Only the abstract of [12] could be read; it supports a typical association and notes exceptions [C-001]. Resolution: plot Tc against τav for both processes on one graph.

#### I-3: Higher defect concentration is not determined (E-10)

The conclusion states "higher open-volume defect concentration"; the abstract says "possibly more concentrated". Nearly all intensity is in two defect-range components, and when positrons all trap, sensitivity to concentration is restricted or lost [C-003]. The rise in I2 and S can come from a shift to larger traps. Resolution: a trapping-model analysis with a defect-free reference lifetime.

#### I-4: Stress relief is inferred from peak shifts without a stress-free reference (D-05)

The shift is real. No stress was measured, no stress-free parameter is given, and the reference lines in Fig. 3 (a ≈ 4.36 Å) have no stated source. Composition changes would also move the peaks [C-002]. Resolution: sin²ψ or curvature measurements.

## 4. Minor and cosmetic points

- B-04: methods give a 2.5 × 2.5 µm2 AFM area; Fig. 2 axes show 2 × 2 µm2.
- B-02: the transition width is said to be evaluated but is not reported; the meaning of the Tc bars is not given.
- E-04: S against W bends (slope about -0.24 below 10 × 10-3 mbar, -0.44 above), so anticorrelation alone does not show unchanged defect chemistry.
- E-07: the location of the clusters at grain boundaries is assumed.
- E-09: the grain-boundary and connectivity route to lower Tc has no measurement behind it (boundary density, connectivity, resistivity), and crystallite size from XRD roughly doubles with pressure. No conclusion rests on it.
- E-08: τ2 supplies about 29 % of the τav rise, as much as τ1, and is omitted from the explanation.
- C-03: thickness (835, 930, 863 nm) is not monotonic, and no rate or deposition time is given.
- C-06: surface origin of O and C is not tested.
- D-04: crystallite sizes come with no widths, reflection or instrumental correction.
- A-03: whether [26]-[29] support the electron-phonon mechanism could not be judged.
- Error bars in Figs. 4 and 5 are undefined; some in Fig. 4a reach about ±0.055 ns without explanation.
- Question for the authors (not verified in this run): is "Halcyonics XE-100" the correct instrument name? My recollection is that Halcyonics is a vibration-isolation maker.
- References: [18] year (1989 cited, 1990 on record); [7] year differs from arXiv; [33] lacks venue and year; [37] describes a CERN stand (abstract), cited for the principle of the method.
- "Editon" [16] and the incomplete entries [9] and [15] need correction.

## 6. References

[12] supports a typical, not universal, defect-Tc association (abstract only) [C-001]. [26]-[29] could not be judged for the electron-phonon mechanism [C-007] [C-008] [C-009] [C-010]. [41] is a ZnO study whose abstract states no S-W relation; its full text was not read [C-006]. The abstract of [37] supports an inductive Tc method [C-012]. [13]'s abstract supports the sensitivity statement [C-013]. [11] is, by its title, about mechanical properties of another alloy [C-011]. Abstracts of [24] and [39] support the use made of them here [C-002] [C-005].

## 7. Methods

Positron work is the strongest part, with two techniques and depth profiles. The gaps are composition (Topic 1), trapping and S-W analysis (Topic 2), stress reference and line-width details (Topic 3), transition curves (Topic 4), the confounded correlation (Topic 5) and data available only on request (Topic 6).

## 8. What would settle the open questions

Smallest set for the Major findings:

1. Composition of all six films (I-1, I-4).
2. Tc against τav for DCMS and HiPIMS on one plot with uncertainties (I-1, I-2).
3. Trapping analysis with a reference lifetime (I-3).
4. sin²ψ or curvature stress (I-4).

Then: resistivity and lateral grain size (E-09), transition curves, an S-W plot, XRD widths, deposition times.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-02: morphology becomes more columnar | established |
| D-02: texture from (200) to (111) | established |
| D-05: compressive stress reduced | established in part |
| E-01: τav rises with pressure | established |
| E-02: S rises with pressure | established |
| E-03: larger or possibly more concentrated defects | established |
| E-10: higher defect concentration | established in part |
| F-01: Tc falls | established |
| F-02: defect signals correlate with Tc | established |
| F-03: inverse relationship with defect size confirmed | established in part |
| F-04: reproducible across processes | established in part |
| F-05: defect control essential | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Sensitivity to sputtering conditions | 1 | Supported | none | Medium |
| A-02 | Summary of the earlier HiPIMS study | 2 | Supported | none | Medium |
| A-03 | Defects weaken electron-phonon coupling | 2 | Cannot Evaluate | Minor | Low |
| A-04 | Gap in DCMS knowledge | 2 | Supported | none | Low |
| B-01 | Single-variable pressure series | 1 | Supported | none | Medium |
| B-02 | Transition width | 1 | Partially Supported | Minor | High |
| B-03 | Two dominant lifetime components | 1 | Supported | none | High |
| B-04 | AFM scan area | 1 | Contradicted | Minor | High |
| C-01 | Compact columns at low pressure | 1 | Supported | none | Medium |
| C-02 | Morphology becomes more columnar | 1 | Supported | none | Medium |
| C-03 | Thickness and gas scattering | 2 | Unsupported | Minor | Medium |
| C-04 | Mean free path and dense growth | 1 | Supported | none | Medium |
| C-05 | EDX shows Nb, Ti, N | 1 | Supported | none | High |
| C-06 | Origin of O and C | 2 | Unsupported | Minor | Medium |
| C-07 | Roughness values | 1 | Supported | none | Medium |
| D-01 | Cubic NbTiN phase | 1 | Supported | none | Medium |
| D-02 | Texture change | 1 | Supported | none | High |
| D-03 | Lattice parameter | 1 | Supported | none | High |
| D-04 | Crystallite size | 1 | Partially Supported | Minor | Low |
| D-05 | Stress relief | 2 | Partially Supported | Major | Medium |
| E-01 | τav rises with pressure | 2 | Supported | none | High |
| E-02 | S rises with pressure | 2 | Supported | none | High |
| E-03 | Larger or more concentrated defects | 2 | Supported | none | Medium |
| E-04 | Unchanged defect chemistry | 2 | Unsupported | Minor | Medium |
| E-05 | τ1 crosses the monovacancy range | 2 | Supported | none | Medium |
| E-06 | I2 rises | 2 | Supported | none | High |
| E-07 | Clusters at grain boundaries | 2 | Unsupported | Minor | Medium |
| E-08 | What raises τav | 1 | Partially Supported | Minor | High |
| E-09 | Grain-boundary volume, connectivity and Tc | 2 | Unsupported | Minor | Medium |
| E-10 | Higher defect concentration | 2 | Partially Supported | Major | Medium |
| F-01 | Tc falls with pressure | 1 | Supported | none | High |
| F-02 | Defect signals and Tc move together | 2 | Supported | none | High |
| F-03 | Inverse relationship confirmed | 2 | Partially Supported | Major | Medium |
| F-04 | Reproducible across processes | 2 | Partially Supported | Major | Medium |
| F-05 | Defect control is essential | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lakki Reddy Venkata et al., Microstructure, defects, and superconductivity of high-power impulse magnetron sputtered NbTiN thin films, Materials & Design 268, 116504 (2026) | abstract | confirmed |
| C-002 | Zhang et al., Effect of nitrogen content on the structure and superconductivity of reactive sputtered NbTiN thin films, Supercond. Sci. Technol. 37, 095010 (2024) | abstract | confirmed |
| C-003 | Mackie, Singh, Laverock, Dugdale, Keeble, Vacancy defect positron lifetimes in strontium titanate, arXiv:0810.4264 (2008) | full_text | confirmed |
| C-004 | Rauch, Makkonen, Tuomisto, Identifying vacancy complexes in compound semiconductors with positron annihilation spectroscopy: a case study of InN, arXiv:1104.2498 (2011) | full_text | confirmed |
| C-005 | Windischmann, Intrinsic stress in sputter-deposited thin films, Crit. Rev. Solid State Mater. Sci. 17, 547 (1992) | abstract | confirmed |
| C-006 | Wang et al., Vacancy cluster in ZnO films grown by pulsed laser deposition, Sci. Rep. 9, 3534 (2019) | abstract | unverified |
| C-007 | Chudy et al., Point defects in YBa2Cu3O7-x studied using positron annihilation, Supercond. Sci. Technol. 25, 075017 (2012) | abstract | unverified |
| C-008 | Alloul et al., Defects in correlated metals and superconductors, Rev. Mod. Phys. 81, 45 (2009) | abstract | unverified |
| C-009 | Obaidat et al., Point and extended defects in superconductors, Cryst. Res. Technol. 43, 837 (2008) | abstract | unverified |
| C-010 | Quéré and Rullier, Point defects in superconductors, J. Nucl. Mater. 169, 19 (1989) | metadata | unverified |
| C-011 | Bandla et al., Influence of deposition pressure on the microstructure and mechanical properties of sputter-deposited MoNbTaW refractory multi-principal element alloy thin films, Surf. Coat. Technol. 481, 130672 (2024) | metadata | unverified |
| C-012 | Fonnesu et al., CERN based Tc measurement station for thin-film coated copper samples and results on related studies, SRF2021 | abstract | corrected |
| C-013 | Lakki Reddy Venkata, Zubtsovskii, Jiang, Sputter-deposited superconducting thin films for use in SRF cavities, Nanomaterials 15, 1522 (2025) | abstract | confirmed |
| C-014 | Uvarov and Popov, Metrological characterization of XRD methods for crystallite size, Mater. Charact. 58, 883 (2007) | metadata | unverified |
| C-015 | Hoffman, Perspective on stresses in magnetron-sputtered thin films, J. Vac. Sci. Technol. A 12, 953 (1994) | abstract | confirmed |
| C-016 | Di Leo et al., Niobium-titanium nitride thin films for superconducting rf accelerator cavities, J. Low Temp. Phys. 78, 41 (1990) | metadata | unverified |
| C-017 | Ruhtinas and Maasilta, Highly tunable NbTiN Josephson junctions, arXiv:2303.17348 (2023) | metadata | unverified |
| C-018 | Wagner et al., PALS and Doppler broadening at the ELBE facility, AIP Conf. Proc. 1970, 040003 (2018) | abstract | confirmed |

## Appendix C: Limits of this review

- Full text of [12] was not reachable (network policy), so the cross-process comparison and the defect-size scale are unchecked.
- [26] was not read and [37] only as an abstract; [1]-[10] and [14]-[25] were checked at record level or, for some, abstract level only; [8], [9], [14]-[17], [19], [22] were not checked.
- Values in Figs. 3-5 were read from the figures; no raw data are available.
- Ad hoc checklist items on stress, line width and transition curves rest on unverified judgement.
- The XE-100 remark is recollection.
