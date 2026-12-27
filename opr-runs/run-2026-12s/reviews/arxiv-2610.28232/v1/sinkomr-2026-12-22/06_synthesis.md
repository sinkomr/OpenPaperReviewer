# Review of "High-throughput Down-selection of Fusion Candidate Materials"

| | |
|---|---|
| Paper | arXiv:2610.28232v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The paper's data repository was not opened.

## 1. Summary

The paper co-sputters a Cu–Cr–Ta composition wafer, measures 76 positions for composition, resistivity and thermal diffusivity, irradiates them in situ while watching the surface-acoustic-wave (SAW) frequency, filters them by activation rating and Cr/Ta ratio, and names Cu–4.8Cr–2.2Ta as the best candidate. The workflow and the coarse property maps hold up. The final ordering is weaker than stated. The ranking adds differences in unlike units with what the paper calls equal weights, so resistivity dominates and the radiation measurement does not affect the choice; the named winner has the largest SAW drop of the ten finalists; other reasonable scalings put spot 19 first; and no mapped quantity has an uncertainty. Spot 11 remains a leading candidate, not a demonstrated best one.

**In plain language.** The authors built a fast way to test many copper alloys at once, and the maps of how properties change with composition look sensible. The step that picks one winner adds different measurements in whatever units they happen to be written in, and other sensible ways of adding them pick another. The winner should be treated as one of a few good options until it is re-measured.

## 2. What the paper establishes

- A two-dimensional Cu–Cr–Ta gradient film was made and mapped (A-01, A-04).
- Resistivity varies smoothly from about 2 to 10 ×10⁻⁵ Ω cm (C-02), and agrees in size with the TGS diffusivity through a Wiedemann–Franz estimate (reviewer's derivation). DC values are a fair first proxy for RF (C-03).
- Diffusivity and SAW frequency can be followed during irradiation (B-06), across a wafer without venting or re-aligning (F-05). The exclusion of two contaminated spots is disclosed (B-07).
- The example trace shows a beam-on softening well above its noise, and Ta-rich regions soften more than Cu-rich ones (B-01, B-05, in narrowed form).
- The equilibrium calculation shows what the text says (D-05).

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form.

### 3.2 Major

#### I-1: The ranking is set by unit choices, not by the radiation data (E-01, E-03, E-04, E-05)

The Table 2 caption states equal weights and allows that better ones could be built, but not that the order depends on units. The table sums a dimensionless Cr/Ta difference, a SAW drop in percentage points, a diffusivity in 10⁻⁵ m² s⁻¹ and a resistivity in 10⁻⁵ Ω cm. Column ranges are about 0.46, 0.07, 0.14 and 0.99. Removing the SAW column leaves the leading order unchanged. Spot 11 has the largest SAW drop of the ten (0.46% against 0.39%). With diffusivity in 10⁻⁶ units, relative differences, or range scaling, spot 19 ranks first and spot 11 second. Under random weights on range-scaled criteria, spot 19 wins 55% of draws and spot 11 14% (reviewer's calculation). Make the criteria dimensionless, state the weights, propagate errors, and re-measure the finalists.

#### I-2: The radiation proxy has no error bar and a narrow validation (B-01, B-02, B-05)

Only one trace is shown. Its pre-beam scatter is about 0.04%, and the drop is taken from a single minimum point. Fig. 3b jumps between neighbours (1.44% at spot 27 beside 0.57% and 0.98%). The "established correlation" with swelling is, in the cited preprint [C-001], a trend in void density over three films at about 250 °C and higher flux; the preprint calls it strong, but its ratio agreement fails for one of the three pairs. The same group's preprint [C-002] does support a radiation rather than thermal origin of beam-on drops. So the map separates strong from weak softening, not finalists. Replicates, dose per spot and matched TEM would resolve this.

#### I-3: Microstructure and phases are assumed, not measured (B-08, B-09, C-04, D-06)

No grain size, diffraction or microscopy is reported. The argument that grains exceed the 5 nm cascade size is unmeasured and would not remove sink effects. Ranking transfer from film to bulk is not tested although the introduction says it must be. An equilibrium diagram is offered as support for high-temperature suitability. The cited preprint reports Cr2Ta dissolving under irradiation in such films, though it does not expect this in bulk [C-001]; the paper does not mention it.

#### I-4: The activation filter cannot be reproduced (D-03)

The paper names the Fetter upper-bound limits and their blanket and fluence basis, but no inventory code, nuclides, limit values or formula. Fig. 3d implies WDR = 1 near 3 at.% Ta, while the group's preprint quotes 6–8 at.% Ta from the same limit source [C-001]. This filter removes 60 of 76 positions. The limit source itself could not be opened.

#### I-5: The speed-up factor has no itemised baseline (F-01)

About 20 h for 76 positions is compared with "several months" for a route that delivers different information (TEM at higher dose). The paper's own "weeks to months" per alloy would make 100x conservative, but it is asserted. A time budget for both to the same deliverable would settle it.

## 4. Minor and cosmetic points

- The Cr/Ta window for Cr2Ta rests on stoichiometry and the group's earlier film, with no phase data here and no basis for its width (E-02).
- Substrate is called 1-inch and 4-inch (A-02).
- "78 new materials" against 76 positions, 74 analysed (F-02, F-03).
- Probe wavelength 577 nm in text, 671 nm in Table S1; intensity also disagrees (B-10).
- Ta range reaches 11.6 at.%, not 11 (A-03).
- Spot 19 diffusivity: 9.69e-6 (Fig. 3a) against 9.96e-6 (Table 2) (E-03).
- Saturation and SRIM depth lack dose and angle convention (B-03, B-04).
- Thickness borrowed from earlier depositions (C-01).
- the "HLW" label for WDR above 1 should be checked (D-01); upper-bound limits are not "conservative" (D-02); the GRCop ratio compares unmatched calculations (D-04).
- The 1,000,000x figure could not be traced (F-04); generality is a prospect (F-06); the repository was not inspected (F-07).

## 6. References

[24] supports its use only in part. [23] does not contain the speed-up figure and [22] was not read; [23] would support the non-thermal origin of the SAW drop better than anything the paper cites for it. [40] could not be opened. Reference records with a registry identifier match apart from an encoding fault in one author name ([27]) and no record for the Zenodo DOI in [29]; some references have no identifier to check. [32] has a published erratum [C-007], whose effect was not assessed. [1]–[21] and other background references were not read.

## 7. Methods

TGS gives a clear beam-on signal but no repeatability (Topic 1). Irradiation heating is expected to be small; dose and temperature are unstated (Topic 2). The gradient films are well described but not structurally characterised (Topic 3). Resistivity is consistent with diffusivity; thickness is assumed (Topic 4). The activation calculation is undescribed (Topic 5). The ranking inputs are printed, which is why it can be rechecked, but the sum is unit-dependent (Topic 6).

## 8. What would settle the open questions

1. Replicate TGS irradiations on the finalists (spots 11, 19, 5, 20, 29) with dose logged.
2. A dimensionless, weighted ranking with uncertainties.
3. The WDR inputs and limit table.
4. XRD/TEM at the finalists, before and after irradiation.
5. TEM swelling at matched conditions across the range of SAW drops.
6. A time budget against a defined baseline.

No finding is Critical; items 1–3 address the findings that bear on the choice of alloy.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: gradient wafer made and measured | established |
| B-01: SAW drop as proxy | established in part |
| B-05: map of radiation damage resistance | established in part |
| E-03: spot 11 most promising | established in part |
| E-04: optimal balance | established in part |
| F-01: more than 100x faster | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | gradient wafer made and measured | 1 | Supported | none | High |
| A-02 | substrate size | 1 | Contradicted | Minor | High |
| A-03 | composition range | 1 | Partially Supported | Cosmetic | High |
| A-04 | three-point EDS average | 1 | Supported | none | Medium |
| B-01 | SAW drop as a proxy for primary defect accumulation | 2 | Partially Supported | Major | Medium |
| B-02 | established correlation with void swelling | 2 | Partially Supported | Major | High |
| B-03 | minimum marks defect saturation | 2 | Partially Supported | Minor | Medium |
| B-04 | SRIM penetration depth | 1 | Cannot Evaluate | Minor | Medium |
| B-05 | map of primary radiation damage resistance | 2 | Partially Supported | Major | Medium |
| B-06 | diffusivity obtained during irradiation | 1 | Supported | none | High |
| B-07 | exclusion of spots 63 and 64 | 1 | Supported | none | Medium |
| B-08 | grains much larger than cascades | 2 | Unsupported | Major | High |
| B-09 | SAW evolution reflects composition | 2 | Partially Supported | Major | Medium |
| B-10 | probe laser settings | 1 | Contradicted | Minor | High |
| C-01 | thickness from earlier depositions | 1 | Partially Supported | Minor | Medium |
| C-02 | resistivity map | 1 | Supported | none | Medium |
| C-03 | DC as a proxy for RF | 1 | Supported | none | High |
| C-04 | identical processing makes trends transferable | 2 | Unsupported | Major | Medium |
| D-01 | WDR classes | 1 | Cannot Evaluate | Minor | Low |
| D-02 | upper-bound limits "conservative" | 1 | Partially Supported | Minor | Low |
| D-03 | WDR map | 2 | Cannot Evaluate | Major | Medium |
| D-04 | about a thousand times lower WDR than GRCop | 2 | Partially Supported | Minor | Medium |
| D-05 | equilibrium stability to 1084 °C | 1 | Supported | none | High |
| D-06 | suitability for high temperature | 2 | Partially Supported | Major | Medium |
| E-01 | ranking without arbitrary weights | 2 | Contradicted | Major | High |
| E-02 | Cr/Ta window for Cr2Ta | 2 | Partially Supported | Minor | Medium |
| E-03 | spot 11 as most promising | 2 | Partially Supported | Major | High |
| E-04 | optimal balance including radiation resistance | 2 | Partially Supported | Major | High |
| E-05 | SAW drop as the key insight | 2 | Partially Supported | Major | High |
| F-01 | more than 100 times faster | 2 | Partially Supported | Major | Medium |
| F-02 | 78 new materials | 1 | Contradicted | Minor | High |
| F-03 | 76 compositions under identical conditions | 1 | Partially Supported | Minor | High |
| F-04 | a million-fold speed-up in earlier work | 2 | Cannot Evaluate | Minor | Medium |
| F-05 | whole wafer without venting or re-alignment | 1 | Supported | none | Medium |
| F-06 | versatile platform | 2 | Partially Supported | Minor | Medium |
| F-07 | data and code available | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | arXiv:2602.21093 | full_text | confirmed |
| C-002 | arXiv:2602.18608 | full_text | confirmed |
| C-003 | Fetter et al. 1990 | metadata | unverified |
| C-004 | Dennett et al. 2019 | metadata | unverified |
| C-005 | ASTM F84-02 listing | metadata | unverified |
| C-006 | 10 CFR 61.55 | none | unverified |
| C-007 | Stoller et al. 2019, erratum to [32] | metadata | unverified |
| C-008 | ASTM E521-23 | none | unverified |
| C-009 | Kumar et al. 2000 ([34]) | none | unverified |
| C-010 | El-Guebaly 2023 ([36]) | none | unverified |
| C-011 | Was 2017 ([46]) | none | unverified |
| C-012 | Wanni et al. 2025 ([18]) | none | unverified |
| C-013 | Smith 2001 ([44]) | metadata | unverified |
| C-014 | Thorp 1954 ([45]) | none | unverified |

## Appendix C: Limits of this review

The data repository was not opened. References [18], [22], [33], [34], [36], [40], [44], [45], [46] and the erratum to [32] were not read; 10 CFR 61 and ASTM F84 were seen only as search listings. Values from figures were read from 300–400 dpi crops. The note on regulations in D-01 rests on recollection. No person has checked this review.
