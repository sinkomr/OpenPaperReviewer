# Review of "Low-temperature vibrational anomalies and thermal transport in polycyclic aromatic hydrocarbon crystals"

| | |
|---|---|
| Paper | arXiv:2611.16848v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports heat capacity, 300 K Raman spectra and thermal conductivity for pressed pellets of six polycyclic aromatic hydrocarbons. The measured differences between compounds are clear and useful: maxima in Cp/T³ for at least four, different Raman band patterns, and κ(T) running from modest maxima to plateaus. The interpretive layer is weaker. The common raised-cosine rise depends on a baseline whose uncertainty is not shown, the two calorimeter ranges disagree near 2 K, and the pellets' structure was not measured. The most important single point is that the small heat-capacity excess and its rising branch are differences from a background that has not been shown to be that well known.

**In plain language.** The authors measured how six flat or bowl-shaped carbon molecules, pressed into pellets, store and conduct heat. The raw differences between them look real. The claim that they share one mathematical shape, and the explanation of the extra heat conduction, are not yet firmly shown. The crystal structure of the actual pellets was not checked.

## 2. What the paper establishes

- Clear low-temperature maxima in Cp/T³ for corannulene, coronene, perylene and pyrene (B-01), with a visibly slower decay for corannulene (B-03); the amplitude ratios and temperature spread follow from Table 1 (B-05, B-06), and the T⁵ expansion is correct (B-11).
- Different numbers and widths of low-frequency Raman bands (C-01), with a correct warning about Bose-correcting a background (C-04).
- κ(T) ranging from maxima to plateaus (D-01). Eq. (3) with the tabulated parameters reproduces the curves (D-03), the activated fractions (D-04) and the compensation crossing (D-07).
- The excess size and simple molecular descriptors do not sort the transport behaviour (D-08, F-06).
- The paper tests its own E–Raman correlation and shows it is not robust (E-02, E-03).
- That such anomalies are not confined to amorphous solids agrees with earlier work (F-01).

## 3. Main problems

### 3.1 Critical

No claim is rated Critical: each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: The raised-cosine collapse is shown without the uncertainties that decide it (B-02, B-10)

The excess is Hmax − c3, a difference of two values each quoted to ±10% (for perylene 1.07 ± 0.85 mJ K⁻⁴ mol⁻¹ if the errors were independent; no covariance is given). Methods say the errors in c1 and c3 were propagated into the normalised curves, but no band appears on Fig. 4, and the supplement calls the ±10% estimates, not the result of full propagation. Above about half of Tmax the four compounds follow the curve. Lower down, PPMS points of perylene fall far below it (Δ* ≈ 0.05 against ≈0.35 at x = 0.4) and those of pyrene lie above it (≈0.55). The automated refit is reported to give a different c3 and d for pyrene. The cited precedent in ref. 42 uses a parabola (preprint), and no cosine was found in ref. 43. Residuals with error bands, against at least one rival shape, would settle it.

#### I-2: The two calorimeter ranges disagree near 2 K, and pentacene's maximum sits there (A-02, B-01)

In Fig. 3a the PPMS and dilution-insert points differ by about 3–10% near 1.9–2.5 K in five compounds. Cp/T³ (Fig. 2a) shows no clear maximum for pentacene; its adopted 2.0 K peak is at this junction, where tetracene's PPMS points show a small bump that its dilution points lack. The paper calls pentacene and tetracene weakly resolved, but the Conclusion still says all six show a maximum. It holds for five, one of them weakly.

#### I-3: Sample structure was not measured, but the conclusions speak of ordered crystals and packing (F-02, F-03)

No diffraction, density or porosity is reported for pellets pressed at 1 GPa; the paper says so in the Discussion. Plateaus in κ can come from grain boundaries, pores or strain. Raman data and the quoted space groups refer to 300 K, while pyrene (below about 110 K) and coronene (below about 150 K, single crystals) are reported to change phase above the heat-capacity range. No packing variable is shown to track any observable. Diffraction and density on the pellets, cold, would settle much of this.

#### I-4: The activated term is a fit component, and not all ordinary causes of the rise are excluded (D-05)

The rise of κ above 150–200 K is measured. Radiation shields (p.12) and the flat corannulene run argue against a common heat leak as the cause of the large rises in perylene, coronene and pyrene. No blank or radiation estimate quantifies what remains, which matters for the rises of about 10% or less in tetracene and pentacene. No parameter uncertainties are given, coronene crystals change phase near 150 K, and corannulene has no points between about 130 and 290 K (Fig. 6b). A reference sample of the same geometry measured to 320 K would decide it.

## 4. Minor and cosmetic points

- Supplementary Table 1, offered as the refit, is identical to Table 1 and has no standard errors; the refit outcome is given only in words (B-09).
- Pentacene's 2.0 K is an adopted fit value; the paper itself calls the peak weakly resolved (B-08).
- Two incompatible κ sample geometries (≤10 mm long, ≈3 mm diameter, against 15 mm × 5 mm) (A-01).
- d for coronene and perylene is consistent with π within ±10% (B-04).
- The Einstein-model comparison statistics are missing (B-07).
- Fig. 4a's corannulene axis corresponds to Tmax ≈ 6.4 K, Table 1 says 6.62 K (B-12).
- Perylene's spectrum is not denser than the Z = 2 acenes on the fitted count (C-02).
- The coronene predictions do not bracket the 86.4 cm⁻¹ band (C-03).
- The Raman "consistent with" statement and the "multi-parameter relationship" are too vague to test (C-05, F-05).
- Coronene's κ maximum is only about 13% above its minimum (D-02).
- κ0 for corannulene is not bounded by the data; only κC at a given temperature is (D-06).
- Whether the strongest Raman band has |r| < 0.5 with E depends on which pentacene band is taken: r = −0.02 with 32.0 cm⁻¹, −0.61 with 119.8 cm⁻¹ (E-01).
- "Fully ordered" is not shown for these samples; corannulene has reported orientational disorder at room temperature and above (F-04).
- Supplementary reference 12 still carries a placeholder note; no data availability statement.

## 6. References

Ref. 49 is read correctly for the lower coronene band only. Refs. 42 and 43 support a common scaled shape, not the raised-cosine form as far as read (ref. 42 as a preprint). Refs. 39 and 21 support their use. Ref. 71, the κ method paper (C-007), was not opened.

## 7. Methods

Calorimetry reaches low temperature with dense data, but the range overlap needs attention. The decomposition into linear, Debye and excess parts lacks its window, covariance and bands. κ has small repeat scatter but no radiation check and a geometry conflict. Raman processing limits are stated openly. Pellets are uncharacterised.

## 8. What would settle the open questions

No finding is Critical. In order of value for the Major ones:
1. Residuals of the rising branch with propagated c1, c3 bands, against a rival shape (I-1).
2. Overlap data for the two calorimeter ranges and a repeat of pentacene and perylene from 1 to 4 K (I-2, I-1).
3. Powder diffraction and density of the pellets, ideally cold (I-3).
4. A κ run on a reference material of the same geometry to 320 K (I-4).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: maximum in Cp/T³ in all six | established in part |
| B-02: raised-cosine rising side | established in part |
| B-03: compound-dependent decay | established |
| C-01: Raman bands vary | established |
| D-01: crystal-like to glass-like κ | established |
| D-05: activated term in five compounds | established in part |
| F-02: without amorphous disorder | established in part |
| F-03: association with structure and packing | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Thermal-conductivity sample size | 1 | Contradicted | Minor | High |
| A-02 | Heat-capacity uncertainty | 1 | Partially Supported | Major | Medium |
| B-01 | Maximum in all six | 2 | Partially Supported | Major | High |
| B-02 | Raised-cosine rising side | 2 | Partially Supported | Major | Medium |
| B-03 | Compound-dependent decay | 1 | Supported | none | High |
| B-04 | Values of d | 1 | Partially Supported | Minor | High |
| B-05 | Excess amplitudes | 1 | Supported | none | High |
| B-06 | Spread of Tmax and Hmax | 1 | Supported | none | High |
| B-07 | Einstein comparison reported | 1 | Contradicted | Minor | High |
| B-08 | Pentacene maximum | 2 | Partially Supported | Minor | Medium |
| B-09 | Refit fails for weak excesses | 1 | Contradicted | Minor | High |
| B-10 | Uncertainty propagation | 1 | Unsupported | Major | High |
| B-11 | T5 expansion | 1 | Supported | none | High |
| B-12 | Normalisation used in Fig. 4 | 1 | Contradicted | Minor | Medium |
| C-01 | Raman bands vary | 1 | Supported | none | High |
| C-02 | Dense Z = 4 spectra | 1 | Partially Supported | Minor | High |
| C-03 | Coronene calculations bracket bands | 1 | Contradicted | Minor | High |
| C-04 | Corannulene background | 1 | Supported | none | High |
| C-05 | Structural origin of Raman differences | 1 | Unsupported | Minor | Medium |
| D-01 | Range of conductivity behaviour | 1 | Supported | none | High |
| D-02 | Pronounced maxima | 1 | Partially Supported | Minor | High |
| D-03 | Model describes all data | 1 | Supported | none | High |
| D-04 | Activated fractions | 1 | Supported | none | High |
| D-05 | Activated contribution resolved | 2 | Partially Supported | Major | Medium |
| D-06 | Bound on corannulene kappa0 | 1 | Unsupported | Minor | High |
| D-07 | Compensation crossing | 1 | Supported | none | High |
| D-08 | No single descriptor | 1 | Supported | none | High |
| E-01 | Other descriptors uncorrelated | 1 | Partially Supported | Minor | Medium |
| E-02 | Centroid correlation | 1 | Supported | none | High |
| E-03 | Correlation not interpretable | 1 | Supported | none | High |
| F-01 | Not unique to amorphous materials | 2 | Supported | none | Medium |
| F-02 | Without amorphous disorder | 2 | Partially Supported | Major | Medium |
| F-03 | Association with structure and packing | 2 | Partially Supported | Major | Medium |
| F-04 | Crystals described as fully ordered | 1 | Unsupported | Minor | Medium |
| F-05 | Multi-parameter relationship | 2 | Unsupported | Minor | Medium |
| F-06 | Excess does not predict transport | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Bannister 2019 (preprint) | full_text | confirmed |
| C-002 | Gaboardi 2026 | full_text | confirmed |
| C-003 | Zhou 2024 | full_text | confirmed |
| C-004 | Miyazaki 2021 | full_text | confirmed |
| C-005 | Barabashko 2026 (preprint) | full_text | confirmed |
| C-006 | Krivchikov 2022 | full_text | confirmed |
| C-007 | Jeżowski 1987 (ref. 71) | metadata | unverified |
| C-008 | Gebbia 2017 | abstract | confirmed |

## Appendix C: Limits of this review

- Raw data were not available; figure values were read from the PDF (Fig. 6 is a low-resolution raster).
- Several sources were read through a fetch tool that returned only the first part of a long page verbatim.
- Refs. 46–48 (pentacene modes), 66 (polymer plateau) and 71 (cryostat) were not opened; the earlier reports of the pyrene transition cited by C-003 were not opened. Most background references were not checked.
- The radiation estimate uses an assumed emissivity and is an order-of-magnitude figure only.
