# Review of "Fabrication And Characterization Of High-Quality Nb/Al-AlO_x/Nb Cross-Type Josephson Tunnel Junctions Utilising CMP-based Planarisation Techniques"

| | |
|---|---|
| Paper | arXiv:2609.08569v1 |
| Notices on the paper | none found. A published version exists (Supercond. Sci. Technol. 39 115027, doi:10.1088/1361-6668/aec04c) with a revised abstract and open data; its full text was not opened and this review judges v1 |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper describes a CMP-planarised process for Nb/Al-AlOx/Nb cross-type junctions on 3-inch wafers and characterises two wafers at 4.2 K. It does establish that the process makes working, hysteretic junctions with gap voltages near 2.8 mV and subgap-to-normal resistance ratios mostly in the 30s. The broader statements are stronger than the evidence: yield above 90% is given without counts, the argument that CMP leaves barrier quality unchanged rests on a characteristic voltage that is constant by construction, and neither smooth surfaces nor multilayer integration is demonstrated in full. The main reason is that no controlled comparison or counting backs the process-level claims.

**In plain language.** The authors built tiny superconducting switches using a polishing step instead of an older, slower removal step. The switches clearly work. How often they work, and whether polishing does them no harm, has not been shown as firmly as the paper says.

## 2. What the paper establishes

- Working 1 µm junctions were made (B-05), and junctions of 1-4.2 µm can be fabricated by this route (G-02, G-03, G-05).
- Wafer A junctions of 2-4.2 µm have resistance ratios clustering near 38 (D-08); recomputing from the open data agrees. Gap voltages of wafer B are tightly grouped (F-05).
- The inner/outer size split of wafer A goes away with another resist under the same polishing (F-01), and RN and Ic scale with area on wafer B (F-02, F-03).
- The Fraunhofer pattern of a 3 µm junction is regular and is described by a rounded current profile (E-01).
- Methods done well: a filtered, shielded four-wire setup documented with component values (C-01), use of the conventional ratio figure of merit (C-03), disclosure of the resist problem and of the exclusion of 1 µm junctions from the wafer A fits, a compressive-stress map of the Nb (A-06), etch profiles (A-07).

## 3. Main problems

### 3.1 Critical

None. The headline results survive in narrower forms.

### 3.2 Major

#### I-1: Yield and 1 µm reliability lack counts (B-01, G-01, B-02)

No number of tested or working junctions, and no criterion for "high-quality", is given. The open data (which omit shorted junctions) allow at least about 92% of 36 positions only for wafer A at 2-4.2 µm; 3 of 6 deposited wafer A 1 µm curves are not working junctions; wafer B cannot be assessed (about 29 of 40 non-1 µm positions have curves, and absences may be wiring). No lift-off control supports the statement that CMP raises reliability. A yield table by wafer and width, and a split-wafer control, would resolve it.

#### I-2: CMP harmlessness rests on a built-in constancy (C-04, D-07, F-07)

Ic is κ times the gap-current step, so Vc = Ic·RN is κ times a quantity fixed by the gap voltage: with one κ per wafer it is nearly size-independent whatever the barrier does. The wafer A value, 1.39 mV, is 18% below the 1.7 mV of the group's CMP-free batch [C-001], which is not mentioned. The other comparisons with that batch (ratio spread, current profile) are consistent with no large effect but cross batches. An independently measured Ic and a same-trilayer control would settle it.

#### I-3: Planarisation quality shown thinly (A-01)

"Smooth and uniform surfaces" rests on one SEM image, which shows an edge groove and residue, and on radial thickness profiles. No roughness or step measurement is given.

#### I-4: Multilayer integration is not demonstrated (G-04)

Only one planarised level with one wiring layer is made. A two-level test chip would be needed.

## 4. Minor and cosmetic points

- C-02: κ, which scales every Ic, jc and Vc, is not stated and no switching-current data are shown. Comparison with [C-001] suggests about 0.5 here against 0.60 there (this review's estimate).
- D-01 to D-04: jc × ρN should equal Vc, but the wafer A values give 1.56 mV (inner), 1.91 mV (outer) and 1.63 mV (all) against 1.39 ± 0.02 mV; wafer B is consistent (1.48 against 1.47). The quoted errors do not carry the correlation with the fitted width offset Δw: a joint refit of the open RN data [C-004] gives 704 ± 83 Ω µm², and separate region fits 690 ± 48 and 725 ± 56, so no inner/outer difference is resolved. The inner offset (-407 nm) is not seen in the inner SEM image (1060 x 1023 nm for 1000 nm design). "489 ± 185 µm" should be -489 nm. Wafer B (no inner/outer split) still supports uniform polishing.
- F-04: 31.2 ± 0.8 is the peak of the main mode of Fig. 19; about a third of the junctions lie below 30, down to 22.
- A-02: no lift-off time to support "much faster".
- A-03: WIWNU undefined; removal rate in Fig. 7 varies by 16% over the stated region (about 5% from remaining thickness).
- A-04: Figs. 6-7 correspond to roughly 110-115 s of polishing, not the 70 s recipe.
- A-05, B-03, B-04: residue films, thickness-dependent yield and sub-µm yield are stated without data.
- B-06: "up to 500 nm" against a fitted -815 nm.
- C-05: the cited abstract does not address CMP damage (not evaluable).
- D-05: width cannot by itself change an area-normalised resistance.
- D-06: outer-region offsets from Ic and RN differ by 2.3 errors.
- D-09, F-06: proposed causes have no control.
- D-10: the ratio spread is comparable to the CMP-free data plotted in [C-001], but a comparison across batches cannot isolate CMP.
- D-11: 2.84 mV is within a few percent of bulk Nb values (about 2.9-3.0 mV at 4.2 K [C-002]); this does not show the proximity effect is negligible.
- E-02: one junction per process, fitted by hand (edges 0.8 against about 0.6 µm in [C-001]).
- E-03: λ = 84 nm uses a 3 µm width although the fitted profile is 2.2 µm wide at half maximum, and ignores finite electrode thickness [C-003]; both raise λ (to about 115 nm).
- F-02 note: the open data reproduce Fig. 18 for most wafer B files only with a sense resistor near 100 Ω, not the stated 1094 Ω.

## 6. References

All 25 records match Crossref. [10] was read as arXiv:2403.01806v2 and supports the method and the 44.3 mean; it shows its ratio spread in a figure without quoting a width. [24] supports λ near 80 nm for thick films (abstract only). [14], [22], [25] could not be judged from abstracts; [23] was not read.

## 7. Methods

The measurement circuit and recipe are documented well. The gaps are in analysis and design: unstated κ and Vgap definition, offset-to-origin fitting without covariance, Gaussian fits to the main peak, no yield denominators, no CMP-free control, and a λ extraction without the finite-thickness correction. The later open data deposit is valuable but lacks per-file calibration.

## 8. What would settle the open questions

The first two, with item 4, form the smallest set that addresses the Major issues about headline claims.

1. A yield table (fabricated, measured, passing) by wafer, chip and width, with the criterion.
2. One trilayer split into CMP and lift-off halves, measured with independent Ic from switching distributions.
3. κ per wafer with its data, and a joint Ic/RN fit with shared Δw, covariance and SEM widths.
4. AFM or profilometer traces across junctions after the 70 s polish.
5. A two-level planarised test structure.
6. λ from the finite-thickness formula with the measured width.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: smooth, uniform planarised surfaces | established in part |
| B-01: yield above 90% of high-quality junctions | established in part |
| B-05: functioning 1 µm junctions | established |
| G-01: reliable high-quality junctions down to 1 µm on 3 inch | established in part |
| G-02: no support structures or scrubbing needed | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Smooth, uniform planarised surfaces | 2 | Partially Supported | Major | Medium |
| A-02 | CMP is much faster than lift-off | 1 | Unsupported | Minor | High |
| A-03 | Non-uniformity values | 1 | Partially Supported | Minor | Medium |
| A-04 | Production polish recipe gives excellent uniformity | 1 | Unsupported | Minor | Medium |
| A-05 | Residual SiO2 films on wide structures | 1 | Unsupported | Minor | Medium |
| A-06 | Nb stress slightly compressive | 1 | Supported | none | High |
| A-07 | Vertical etch sidewalls | 1 | Supported | none | Medium |
| B-01 | Yield above 90% of high-quality junctions | 2 | Partially Supported | Major | Medium |
| B-02 | CMP improves reliability and so gives the yield | 2 | Unsupported | Major | High |
| B-03 | Top-electrode thickness governs yield | 2 | Unsupported | Minor | High |
| B-04 | Sub-micron yield drop and slurry residue | 1 | Unsupported | Minor | Medium |
| B-05 | Junctions down to 1 µm realised | 2 | Supported | none | High |
| B-06 | Edge junctions narrowed by up to 500 nm | 1 | Partially Supported | Minor | High |
| C-01 | Four-wire 4.2 K measurement | 1 | Supported | none | High |
| C-02 | Ic obtained as κ times the gap current | 2 | Cannot Evaluate | Minor | High |
| C-03 | Rsg/RN as area-independent quality measure | 1 | Supported | none | Medium |
| C-04 | IcRN as consistency test of the barrier | 2 | Unsupported | Major | High |
| C-05 | CMP pressure can damage the barrier | 1 | Cannot Evaluate | Minor | Low |
| D-01 | Ic scales with corrected area, jc = 220 ± 5 | 2 | Partially Supported | Minor | High |
| D-02 | Width corrections reflect smaller barriers | 2 | Partially Supported | Minor | Medium |
| D-03 | Equal jc inner and outer shows uniform pressure | 2 | Partially Supported | Minor | High |
| D-04 | Normal-state resistivity of wafer A | 2 | Partially Supported | Minor | High |
| D-05 | Edge resistivity higher because lines are narrower | 1 | Unsupported | Minor | High |
| D-06 | Width corrections from RN and Ic agree | 1 | Partially Supported | Minor | High |
| D-07 | Vc 1.39 mV shows CMP does not degrade homogeneity | 2 | Unsupported | Major | High |
| D-08 | Resistance ratio of wafer A | 2 | Supported | none | High |
| D-09 | Lower ratio than CMP-free may reflect strain | 2 | Unsupported | Minor | Medium |
| D-10 | CMP does not affect homogeneity (ratio spread) | 2 | Partially Supported | Minor | Medium |
| D-11 | Gap voltage matches bulk Nb; no proximity effect | 2 | Partially Supported | Minor | Medium |
| E-01 | Fraunhofer pattern described by rounded profile | 1 | Supported | none | Medium |
| E-02 | Profile similar to CMP-free junctions | 2 | Partially Supported | Minor | Medium |
| E-03 | Penetration depth 84 nm | 2 | Unsupported | Minor | High |
| F-01 | Wafer A inhomogeneity not caused by polishing | 2 | Supported | none | Medium |
| F-02 | Linear scaling on wafer B | 1 | Supported | none | Medium |
| F-03 | Width corrections of wafer B | 1 | Supported | none | Medium |
| F-04 | Resistance ratio of wafer B | 2 | Partially Supported | Minor | High |
| F-05 | Gap voltage of wafer B | 1 | Supported | none | Medium |
| F-06 | Reasons for lower wafer B quality | 2 | Unsupported | Minor | High |
| F-07 | Vc 1.47 mV shows barrier consistency down to 1 µm² | 2 | Unsupported | Major | High |
| G-01 | Reliable high-quality junctions down to 1 µm on 3 inch | 2 | Partially Supported | Major | Medium |
| G-02 | No lift-off, support structures or scrubbing needed | 2 | Supported | none | Medium |
| G-03 | Keeping resist solves SiO2 residue on Nb | 1 | Supported | none | Medium |
| G-04 | Enables multilayer integration | 2 | Unsupported | Major | High |
| G-05 | Cross geometry removes parasitic capacitance | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Adam, Enss, Kempf (2024), arXiv:2403.01806v2 | full_text | confirmed |
| C-002 | Zarea, Ueki, Sauls, arXiv:2201.07403v2 | full_text | confirmed |
| C-003 | Wild et al., arXiv:1008.3341v1 | full_text | confirmed |
| C-004 | Stoll et al., raw data deposit, Zenodo 22113590 | full_text | confirmed |
| C-005 | Gubin et al. (2005) | abstract | confirmed |
| C-006 | Anders et al. (2017) | abstract | unverified |
| C-007 | Hidaka and Nagasawa (2021) | abstract | confirmed |
| C-008 | Yamamori et al. (2008) | abstract | unverified |
| C-009 | Novotny and Meincke (1975) | metadata | unverified |
| C-010 | Publisher page of the published version | abstract | confirmed |
| C-011 | Tolpygo et al. (2013) | abstract | confirmed |
| C-012 | Du et al. (2007) | abstract | confirmed |

## Appendix C: Limits of this review

- The published full text and its supplementary file were not opened; v1 findings may be changed there.
- [23] not read; [14], [22], [24], [25] read as abstracts only (the open copies of [24] and [25] are on hosts this session may not reach); [13] not opened, so the WIWNU definition is recollection.
- The open data were analysed with this review's own definitions; the voltage gain was inferred from the curves, and the sense resistor of part of wafer B from agreement with Fig. 18. κ could not be reconstructed.
- Values read from plots carry about ±1 count (histograms) and ±5 nm or ±2 nm/min (Figs. 6, 7).
- [10] and C-003 were read as preprints. C-002 is a calculation that cites measured values; [23] itself was not read. No person has checked this review.
