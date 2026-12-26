# Review of "Doping dependence of local moments in infinite layer nickelates"

| | |
|---|---|
| Paper | arXiv:2609.03388v1 |
| Notices on the paper | none found on the arXiv abstract page (2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports low-energy µSR on (La,Sr)NiO2 film mosaics at x = 0, 5, 10, 15, 20 and 25%. The central observation holds: every composition develops slowing and static local fields on cooling, in non-superconducting and superconducting films alike, with a large part of the total muon signal affected at 5 K. Several stronger statements hold only in narrower form. All 36 registered claims were judged; no headline claim fails outright, but all six headline claims need narrowing. The most important reason is that the data do not resolve the finer structure the text draws from them: the freezing scale differs by several-fold between compositions, the doping trend rests on one weak peak and one rate that stands apart by about 1.2 standard errors, and only one temperature below Tc was measured. Some supporting statements disagree with the paper's own figures, tables or cited source (for example, the cited Kerr work reports an onset near 80 K, not 40 K).

**In plain language.** The films become magnetic in a frozen, disordered way when cooled, whatever the amount of strontium, including those that superconduct. That part is supported. The paper's further points, that doping gently weakens this magnetism and that it has nothing to do with superconductivity, are suggested but not yet shown.

## 2. What the paper establishes

- The six compositions were characterised by XRD (A-01).
- Zero-field relaxation increases on cooling in every sample (B-01); the raw spectra show it directly.
- Longitudinal-field spectra at x = 10, 15 and 25% keep relaxing, so fluctuating moments are present (E-02); the fitted fluctuation rate is lower at 5 K than near 40 K (E-03) and about equal across the three compositions at 5 K (E-06). The ratio r is below 1 and lower at 5 K, though the fitted static width itself does not grow (E-04, in narrower form).
- The NMR comparison and the Nd optical result are reported as cited (G-01, G-07).
- A doping series of this kind with muons was not found in earlier work (H-04). The x = 0 and 20% data are reused from ref. [23], as the captions say.
- In narrower form: a large frozen magnetic fraction at 5 K in all six mosaics (C-01), and coexistence with superconductivity (F-05).

Listing run numbers for all spectra (SI D) lets others retrieve the data.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: "Fully magnetic" rests on reference levels that are not demonstrated (A-03, C-01)

The measured fraction is compared with a TRIM.SP level per sample, given without inputs or uncertainty. The x = 10% and 25% mosaics have the same caps and thicknesses of 6.6 and 7.3 nm, yet levels of 0.61 and 0.47 (Table I; Fig. 2c,f). Some data exceed their level. What stands: at 5 K, 0.49-0.68 of the total signal is lost from precession in every mosaic. Resolve with per-sample stopping fractions, uncertainties and energy scans, as ref. [23] did at 15 K [C-001].

#### I-2: Intrinsic origin is not shown, and the defect argument does not hold (F-01, F-02)

The paper says defects would need to be almost one per unit cell. No calculation is given. For random 1 µB moments the field width is of order 87 mT times the site fraction c (estimate: 5 (µ0/4π) µB c/V, V = 5.3e-29 m3). The fitted widths, 2.2-3.3 mT, correspond to c of about 3%, uncertain by a factor of a few. Dilute alloys near 1 at.% do show static fields at muon sites [C-006, abstract]. Bulk LaNiO2 glassiness has been attributed to oxygen non-stoichiometry [C-005]. Intrinsic magnetism may well be right; this paper does not separate it from dilute disorder.

#### I-3: The freezing scale and its glassy character are stated too uniformly (C-03)

Half of the reference fraction is reached near 20 K at x = 15 and 25%, near 45-60 K at 5 and 10%, and near 75-125 K at 0 and 20% (read from Fig. 2). "A few tens of kelvin regardless of the doping level" holds only loosely. Frequency dependence, the paper's own glass test, was measured at x = 5% alone.

#### I-4: The frequency-shift argument ignores a large field-proportional width (D-02)

At 300 K the depolarization rate is 0.80 per µs at 125 mT and 0.14 at 10 mT (Fig. 3b). Field-induced broadening is therefore large and temperature dependent, and can move an apparent maximum. A monotonically growing susceptibility term alone would move it down, not up, but the excess of 125 mT over 10 mT is itself non-monotonic (largest near 75 K). The 125 mT maximum is also poorly located.

#### I-5: The doping trend is not resolved (D-03, E-05, H-01, H-02)

Clear rate peaks exist at x = 5 and 10% only (40 K). The 25% feature is 0.17 against 0.14-0.15 per µs. x = 20% has a bump at 30-40 K, and x = 0 and 15% none. Of the 40 K fluctuation rates, 1.43, 1.52 ± 0.26 and 2.33 ± 0.62 per µs, only the 25% value stands apart, by about 1.2-1.5 standard errors, and the x = 10% value was taken at 45 K. What stands: the x = 25% mosaic freezes lower than the x = 5 and 10% mosaics, in line with NMR on powders [C-002]. The step to weaker RKKY coupling (H-02) does not follow.

![Fitted LF parameters against Sr doping at 40 K and 5 K](figures/fig5_lf_parameters.png)

*What to look at: panel (a), the size of the 40 K error bars at 15 and 25% and the missing bar at 10%. Fig. 5 of Gonzalez et al., arXiv:2609.03388v1; cropped.*

#### I-6: Coupling to superconductivity is not tested (F-04, F-05)

Each superconducting mosaic has one temperature below Tc,0 (5 K or 4.5-5 K; Tc,0 = 6.6 and 7.4 K), with the next at 7.5 K and 15 K. "No anomaly at Tc" cannot be read from that. Coexistence is established; decoupling is not.

#### I-7: The Kerr study does not make the comparison claimed (G-04)

The paper says that in both experiments the onset is unaffected by whether there is a superconducting transition. All films in ref. [24] (preprint v1) superconduct. Its table does list non-superconducting polycrystalline LaNiO2 with a similar onset (85 K, AC susceptibility from other work), but that crosses technique and sample form. It also finds the onset moving from about 70 K to 14 K with substrate in superconducting Nd films [C-003]. Kerr data on non-superconducting films would resolve this. The published version was not opened.

## 4. Minor and cosmetic points

- LF static width: r falls from 40 K to 5 K because the fluctuation rate falls; the fitted width goes from 2.29 to 1.90 per µs at x = 15% and from 2.59 to 1.85 at 25%, rising only at 10% (E-04).
- Kerr onset: ref. [24] (preprint v1) gives an onset near 80 K and a cusp near 20 K for La0.8Sr0.2NiO2, not about 40 K. Both methods still see magnetism far above Tc (G-03).
- Fig. 2d has points at 7.5 and 12.5 K for x = 15% with no matching run in Table IV.
- LF samples: the text says x = 5%; Figs. 4, 5 and Table VI show 10%, at 45 K (E-01).
- "All experiments use 3 keV" (SI), but the run log lists 2.25 and 2.75 keV (A-02).
- "Quasi-static" moments up to 300 K conflicts with the paramagnetic reference state and β ≈ 2 at x = 0 (B-02).
- "For all ZF curves β < 2": β = 2 within error at x = 0 (250, 320 K) and x = 25% (60 K) (B-03); β rises on cooling in part of the range at x = 5 and 25% (B-04).
- The steepest rise of F_M is at 10-25 K, not 40 K, for x = 15 and 25% (C-02).
- The 25% peak is marginal and near 12.5 K (D-01).
- Ref. [68] shows a Hall sign change only at higher doping, so the coincidence with freezing is loose (G-05).
- Ref. [76] is on Ca-doped films (G-06).
- Ref. [39] supports few extended defects in similar films only (F-03).
- Ref. [64] could be read only as an abstract (G-02).
- The high-spin preference has no supporting step (H-03).
- Refs. [57, 58] are pnictide studies; no cuprate source (F-06, cosmetic).
- Table IV gives 0 mT for the x = 10% runs listed as weak-field, and Table V 100 mT at 300 K; these look like typos.

## 6. References

Supports: [23], [39] (in part), [57], [58], [62], [68] (in part), [70], [75], [76] (in part). Contradicts or does not support the paper's use: [24] (preprint; G-03, G-04). Could not access: [64]. For x = 0 and 20% the earlier muon data of [23] are the same data as used here, so they are not an independent check.

## 7. Methods

Low-energy µSR with three field geometries suits thin films, and the temperature dependence of the wTF asymmetry is a direct observation. Gaps: stopping and background fractions are not documented; ZF and LF fit parameters, constraints and fit quality are largely not reported; there is one mosaic per composition with differing caps; temperature coverage below Tc is one point; no data or code statement.

## 8. What would settle the open questions

1. Dense temperature scans from 2 to 15 K on the x = 15 and 20% mosaics (I-6).
2. Implantation-energy scans and per-sample stopping fractions for all six (I-1).
3. A two-component LF analysis with the magnetic fraction fixed from wTF, with parameters tabulated (I-5).
4. Replicate mosaics at x = 5 and 25% (I-5).
5. Frequency- or history-dependent measurements on each composition, after separating static width (I-3, I-4).
6. Samples of different oxygen content or crystal quality at fixed x, and a muon-site field simulation (I-2).

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: fully magnetic at 5-15 K at all dopings | established in part |
| C-03: glassy freezing at a few tens of kelvin regardless of doping | established in part |
| F-01: magnetism intrinsic and independent of hole concentration | established in part |
| F-04: moments insensitive to superconductivity; no anomaly at Tc | established in part |
| F-05: magnetism and superconductivity largely decoupled | established in part |
| H-01: subtle destabilization with hole doping | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 2θ-ω symmetric scan fitting was used to confirm a complete… | 1 | Supported | none | Medium |
| A-02 | Hence all experiments use a 3 keV muon incident beam… | 1 | Contradicted | Minor | High |
| A-03 | The horizontal dashed line represents the threshold FM value corresponding… | 2 | Partially Supported | Major | Medium |
| B-01 | For all doping levels, the ZF spectra exhibit an increasingly… | 1 | Supported | none | High |
| B-02 | The ZF spectra provide evidence for the presence of local… | 2 | Contradicted | Minor | Medium |
| B-03 | For all ZF curves we find β < 2, indicating… | 2 | Contradicted | Minor | High |
| B-04 | β also tends to decrease gradually towards lower temperature, indicating… | 2 | Partially Supported | Minor | High |
| C-01 | We find that the nickelate samples reach a fully magnetic… | 2 | Partially Supported | Major | Medium |
| C-02 | The steepest increase in FM towards a fully magnetic state… | 1 | Contradicted | Minor | High |
| C-03 | We find that local moments experience spin freezing into a… | 2 | Partially Supported | Major | Medium |
| D-01 | We see a broad peak at 40 K in the… | 2 | Partially Supported | Minor | High |
| D-02 | However, static inhomogeneous broadening does not exhibit an intrinsic frequency-dependent… | 2 | Partially Supported | Major | Medium |
| D-03 | The temperature of the peak, when present, is lowered with… | 2 | Partially Supported | Major | High |
| E-01 | we measured the LF spectra of films representative of the… | 1 | Contradicted | Minor | High |
| E-02 | For all doping levels, the LF spectra measured at 40… | 1 | Supported | none | Medium |
| E-03 | The fluctuation rate, as extracted from the global fit curves,… | 2 | Supported | none | Medium |
| E-04 | we note that r, which is already less than 1,… | 2 | Partially Supported | Minor | Medium |
| E-05 | In contrast, the fluctuation rate increases with doping when measured… | 2 | Unsupported | Major | Medium |
| E-06 | we see that the low-temperature fluctuation rate is relatively constant… | 2 | Supported | none | Medium |
| F-01 | The persistence of a fully magnetic state across all samples… | 2 | Partially Supported | Major | Medium |
| F-02 | the defect density would have to be almost one defect… | 2 | Contradicted | Major | Medium |
| F-03 | Atomic resolution imaging of similar samples show limited defects, meaning… | 2 | Partially Supported | Minor | Medium |
| F-04 | By extension, the local moments are insensitive to superconductivity, as… | 2 | Partially Supported | Major | High |
| F-05 | These observations suggest that magnetism and superconductivity are largely decoupled… | 2 | Partially Supported | Major | Medium |
| F-06 | The persistence of a fully magnetic state stands in contrast… | 1 | Partially Supported | Cosmetic | Medium |
| G-01 | The observation of dynamical peaks in the µSR depolarization rate… | 1 | Supported | none | High |
| G-02 | A similar frequency-dependent shift in relaxation rate has been observed… | 1 | Cannot Evaluate | Minor | Low |
| G-03 | Based on the magnetic volume fraction, spin freezing appears to… | 2 | Contradicted | Minor | Medium |
| G-04 | In both experiments, the onset temperature of the glassy behavior… | 2 | Unsupported | Major | Medium |
| G-05 | We also note that the onset temperature for glassy behavior… | 2 | Partially Supported | Minor | Medium |
| G-06 | recent x-ray absorption spectroscopy experiments on the La compounds, analogous… | 2 | Partially Supported | Minor | High |
| G-07 | Recent optical conductivity measurements have probed the doping-dependent electronic structure… | 2 | Supported | none | High |
| H-01 | We also observe a subtle destabilization of the glassy state… | 2 | Partially Supported | Major | Medium |
| H-02 | The subtle trend we observe with hole doping - that… | 3 | Unsupported | Major | Medium |
| H-03 | our overall observation of a decoupling of local moments and… | 3 | Unsupported | Minor | Medium |
| H-04 | the systematic doping-dependent magnetic behavior is not yet fully resolved… | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. Fowlie et al. (doi:10.1038/s41567-022-01684-y) | full_text | confirmed |
| C-002 | Y. Zhou et al. (arXiv:2505.09476) | full_text | confirmed |
| C-003 | D. R. Saykin et al. (arXiv:2506.03262) | full_text | confirmed |
| C-004 | H. Lin et al. (doi:10.1088/1367-2630/ac465e) | full_text | confirmed |
| C-005 | R. A. Ortiz et al. (doi:10.1103/PhysRevResearch.4.023093) | full_text | confirmed |
| C-006 | Y. J. Uemura et al. (doi:10.1103/PhysRevB.31.546) | abstract | confirmed |
| C-007 | M. Osada et al. (doi:10.1002/adma.202104083) | full_text | confirmed |
| C-008 | C. Bernhard et al. (doi:10.1103/PhysRevB.86.184509) | full_text | confirmed |
| C-009 | S. Takeshita and R. Kadono (doi:10.1088/1367-2630/11/3/035006) | full_text | confirmed |
| C-010 | F. Borsa et al. (doi:10.1103/PhysRevB.52.7334) | abstract | unverified |
| C-011 | M. Osada et al. (doi:10.1126/sciadv.adv6488) | full_text | confirmed |
| C-012 | C. S. Tang et al. (arXiv:2605.30752) | full_text | confirmed |
| C-013 | W. J. Kim et al. (arXiv:2602.09567) | full_text | confirmed |
| C-014 | M. Rossi et al. (doi:10.1103/PhysRevB.104.L220505) | full_text | confirmed |

## Appendix C: Limits of this review

- Refs. [23], [24], [39], [68], [70], [75], [76] and others were read as arXiv versions; findings on [24] and [68] rest on preprints. Longer papers were read in the relevant passages.
- Ref. [64] and the Uemura benchmark were read as abstracts only.
- Refs. [21] and [67] and most background references were not checked.
- Values from figures were read by eye from 300-900 dpi renders; no raw histograms were reanalysed, though run numbers are listed.
- The field-width estimate in I-2 is an order of magnitude; no muon-site simulation or TRIM calculation was run.
- The search for earlier doping series was one web search and is not exhaustive.
