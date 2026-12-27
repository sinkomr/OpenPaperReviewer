# Review of "XUV Transmission Spectroscopy Using a Tabletop High-Harmonic Source"

| | |
|---|---|
| Paper | arXiv:2609.00511v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports an Ar high-harmonic source reaching 70.6 eV and uses it to measure the transmission of a Si3N4 membrane and a Mg/Parylene-N film, with XPS of the Mg surface and layered optical calculations. The source spectrum, the XPS identification of a reacted surface over metallic Mg, and the calculated curves hold up; the calculations were reproduced independently. The quantitative transmission results do not hold as written. The Si3N4 fit leaves structured residuals that an additive offset at the nominal 50 nm explains better than a 41 nm film, and the Mg transmittances plotted in Fig. 5b are 1.3-1.6 times lower than the spectra in Fig. 5a give. The single most important reason is that normalization, background and repeatability of the transmittance are not established.

**In plain language.** The team built a small laboratory source of very short-wavelength light and showed that thin films block part of it. The overall behaviour is as expected. The exact numbers for how much gets through cannot yet be relied on, because there are no repeat measurements or reference samples and one figure does not match another.

## 2. What the paper establishes

- Harmonics are observed up to the order assigned as 59th, about 70 eV (A-02), with a 340 um beam at the sample (A-06).
- Both films attenuate every harmonic (C-01, E-01), and the Mg film shows a sharp drop at the Mg L edge.
- Metallic Mg lies under a reacted layer containing oxide, hydroxide and carbonate species, of order 4-8 nm (D-01, D-02, D-04, D-05, D-06).
- The layered calculations are correct and use no fitted parameters (E-03, E-04, E-08), and the reacted layer cannot explain the low measured Mg transmission (E-05). The paper says this itself, which is a clear and useful negative result.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Mg transmittances do not follow from the plotted spectra (E-01, E-02)

Baseline-removed peak-height ratios of the Fig. 5a traces at H33-H41 are 0.017, 0.025, 0.036, 0.046, 0.060 against plotted points of 0.012, 0.019, 0.026, 0.033, 0.039 (area ratios over several windows are also higher from 34.7 to 46.8 eV). The same method reproduces Fig. 3b from Fig. 3a within about 10% over 30-49 eV. The integration window is not stated. Raw integrated counts per harmonic would resolve it. The qualitative gap to the calculation survives, so the single value quoted at 49.2 eV (E-02) is rated Minor.

#### I-2: The Si3N4 thickness and agreement are not established (C-02, C-03)

The fit is reproducible (41.2 nm from the plotted points), but the measured/calculated ratio runs from 1.84 to 0.92 to 1.13, point-wise thickness from 33 to 45 nm, and other fit windows give 37.6-43.2 nm. Calculated transmittance at 49.7 nm plus a constant 0.059 fits better (RMSE 0.021 vs 0.026). The quoted +/-0.9 nm therefore does not describe the uncertainty of a thickness. Repeats, a blocked-beam level and an independent thickness would resolve it.

#### I-3: Demonstration and validation statements exceed the data (F-01, F-02)

Spectra with and without films show that transmission can be recorded; they do not show accuracy. No repeat, support-only or known-standard measurement is reported, the Mg result is 3-11 times below every model for unknown reasons, and no measured deviation is shown to arise from chemistry. A narrower statement stands: spectra with attenuation and the Mg edge can be recorded, and the layered model bounds what the surface layer could contribute.

## 4. Minor and cosmetic points

- B-01: harmonic peaks in Figs. 2b, 3a, 5a miss n x 1.197 eV by up to 1 eV.
- A-04: the strongest peak in Fig. 2b is at the 27th order, not the 29th.
- A-03: the source rolls off before the Al edge; the filter is not the only reason H61 is absent.
- C-05: the fit range was varied at the high end only. Table S1 has 15 points from 25.2 eV; Fig. 3b shows 14 from 27.6 eV.
- D-03: the differential-charging reading conflicts with the cited source's point that adventitious carbon on MgO/Mg(OH)2 sits unusually high.
- E-02: the value quoted at 49.2 eV matches Fig. 5b, not Fig. 5a (see I-1).
- E-07: XPS shows surface chemistry, not its optical effect.
- Cosmetic: the Fig. S1 caption describes a derivative curve that is not plotted; "95statistical" in supp. IV; emission angle listed as a source of spread though fixed.

## 5. Concerns raised at intake

None: standard review.

## 6. References

All 32 main-text records match; [23] has a published erratum (record only), on which nothing depends. [28] and [29] support the surface composition. [32] supports the Mg 2p overlap statement and, read from its abstract, weakens the 284.8 eV referencing. [30] and [26] could be judged only from abstracts; [31] and [27] only from records. The Henke tables [25] reproduce the paper's curves.

## 7. Methods

Sound: per-harmonic ratio definition with gas-off background, edge anchoring of the energy scale, a parameter-free layered model, and stated limits of the XPS analysis. Gaps: integration window, repeats and drift, zero level, beam against aperture, support-only reference, calibration residuals, charge reference, data deposit.

## 8. What would settle the open questions

The first two resolve the main problems.

1. Tabulate or deposit raw and background counts, exposures and windows per harmonic for both films.
2. Repeat reference-sample-reference cycles with a blocked-beam level, giving per-point error bars.
3. Measure bare Parylene-N and a standard filter; measure film thicknesses independently.
4. Re-fit Si3N4 with a measured zero level.
5. Report calibration residuals; test XPS charging or use the Mg Auger parameter.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: harmonics to 70.6 eV | established |
| C-02: d_eff = 41.1 +/- 0.9 nm | established in part |
| C-03: Si3N4 well reproduced by CXRO model | established in part |
| E-01: Mg transmission measured as spectrum ratio | established in part |
| F-01: applicability to thin-film characterization | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | HHG as a source | 1 | Supported | none | Medium |
| A-02 | Harmonics to 70.6 eV | 1 | Supported | none | Medium |
| A-03 | Why H61 is absent | 1 | Partially Supported | Minor | Medium |
| A-04 | Strongest harmonic | 1 | Contradicted | Minor | Medium |
| A-05 | Second-order features | 1 | Supported | none | Medium |
| A-06 | Beam size | 1 | Supported | none | High |
| B-01 | Energy calibration | 1 | Partially Supported | Minor | Medium |
| C-01 | Membrane attenuates | 1 | Supported | none | High |
| C-02 | Effective thickness 41.1 nm | 2 | Partially Supported | Major | Medium |
| C-03 | Si3N4 well reproduced | 2 | Partially Supported | Major | Medium |
| C-04 | Causes of thickness difference | 1 | Supported | none | Medium |
| C-05 | Fit-range robustness | 1 | Partially Supported | Minor | Medium |
| D-01 | Metallic Mg present | 1 | Supported | none | High |
| D-02 | Surface species | 1 | Supported | none | Medium |
| D-03 | Differential charging | 1 | Unsupported | Minor | Medium |
| D-04 | 4-8 nm reacted layer | 1 | Supported | none | Medium |
| D-05 | Volume fractions | 1 | Supported | none | High |
| D-06 | Phases not separable | 1 | Supported | none | High |
| E-01 | Mg transmittance from the two spectra | 2 | Partially Supported | Major | Medium |
| E-02 | T = 0.0389 at 49.2 eV | 2 | Partially Supported | Minor | Medium |
| E-03 | Calculated values | 1 | Supported | none | High |
| E-04 | 13-24% reduction | 1 | Supported | none | High |
| E-05 | Layer cannot explain discrepancy | 2 | Supported | none | High |
| E-06 | Other contributors | 1 | Supported | none | Medium |
| E-07 | Response not ideal-Mg | 1 | Partially Supported | Minor | Medium |
| E-08 | No adjusted parameters | 1 | Supported | none | High |
| F-01 | Source applicable to thin films | 2 | Partially Supported | Major | Medium |
| F-02 | Procedure for validating and identifying chemical deviations | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Henke f1,f2 tables in periodictable 2.1.0 | full_text | confirmed |
| C-002 | Skaanvik et al. 2025 | abstract | confirmed |
| C-003 | Fotea et al. 2006 | abstract | confirmed |
| C-004 | Burke et al. 2012 | abstract | confirmed |
| C-005 | Vidal-Dasilva et al. 2010 | abstract | corrected |
| C-006 | Burcklen et al. 2024 | abstract | confirmed |
| C-007 | Henke et al. 1993 (article) | metadata | unverified |
| C-008 | Hanson et al. 1972 | metadata | unverified |
| C-009 | Windt et al. 1988 | metadata | unverified |
| C-010 | Jablonski and Powell 2020 | metadata | unverified |
| C-011 | Johnsen et al. erratum 2024 | metadata | unverified |

## Appendix C: Limits of this review

- Values from figures were read from the PDF vector paths, not from raw data, which are not public.
- The CXRO web site was not reachable; Henke tables came from the periodictable 2.1.0 package. Parylene-N density 1.11 g/cm3 is the reviewer's assumption.
- Full texts of the cited papers were not reached; five were judged from abstracts, others from records only.
- The background references [1]-[22] and [24] were checked for record only.
