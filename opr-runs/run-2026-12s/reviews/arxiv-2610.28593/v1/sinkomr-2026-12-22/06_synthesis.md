# Review of "Correcting topographic artifacts in three-dimensional ToF-SIMS: A practical guide from data-only reconstruction to correlative AFM"

| | |
|---|---|
| Paper | arXiv:2610.28593v1 |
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

The paper is a tutorial that applies data-only, two-surface AFM and ten-stage AFM corrections to one ToF-SIMS depth profile of one crossbar memristor. The main comparison holds: held-out AFM surfaces show that the two-surface correction misplaces the electrode lines by up to about 40 nm, and multi-stage interpolation predicts held-out surfaces to 2.1–3.3 nm in region interiors. The statement that the multi-stage volume reproduces the device structure holds for layer order, interface continuity and a level substrate, but not for all layer thicknesses: the TaOx/Ta film on the top-electrode line comes out about 12 nm thick against 30 nm nominal, and this is not reported (I-1). A few text values disagree with, or cannot be reproduced from, the figures.

**In plain language.** The paper shows how to straighten 3D chemical images of a small electronic device that are distorted because the surface is not flat. Measuring the surface shape several times during the analysis clearly helps. The straightened image still has a layer that is much thinner than designed, and the paper does not say so.

## 2. What the paper establishes

- Data preparation: AFM interruptions produce transients and jumps (A-01, A-02); unresolved masses put false platinum in the oxide, and linear unmixing removes it in held-out regions (A-03, A-04, F-08).
- Data-only correction restores relative surface height in sign and approximate size, and its depth scale rests on nominal thicknesses with no constraint below the last interface (B-03, B-06, B-07), and reduces the line error about threefold (E-01). The half-rise criterion gives a stable interface map where the steepest rise does not (B-01, B-02).
- Two-surface AFM correction is accurate to about 10 nm on the device and fails on the neighbouring lines (C-02, C-03, F-09).
- Multi-stage correction: pooled material rates (D-01), interface continuity (D-04) and leave-one-out surface errors of 2.1–3.3 nm (D-05).
- Method done well: the paper tests corrections against held-out AFM stages, marks tests that are satisfied by construction, and reports a corrected bottom-Pt thickness that disagrees with the design.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The multi-stage volume does not reproduce all layer thicknesses (D-06)

The paper reports 57/29/26/12 nm for the device column against 60/30/40/10 nominal. From Fig. 6e heights at the interface scans of Fig. S3b (reading uncertainty about ±4 nm), the TaOx/Ta on the top-electrode (TE) line is about 12 nm against 30 nm nominal; it shows as a thin band in Fig. 7m. The same procedure returns the paper's device values. Placing the lower interface 20 scans later changes the value by only about 3 nm. Bottom Pt on the bottom-electrode line is about 25 nm, like the 26 nm the paper reports for the device. These are calculations from figures, not from the data. The authors can answer that "structure" in Section IX means stack continuity and a level substrate, and Sections VIII-B and XI say that accurate surfaces do not guarantee accurate thicknesses. That narrower claim holds; the Abstract is not so limited. A thickness table for all regions and a cross-section of the device would settle it.

## 4. Minor and cosmetic points

- B-05 (Minor): the field surface error of 136 nm at the end of Tier 1 is not reproduced; the stated rule and the Fig. S7 field corners give about 90–105 nm. The conclusion that depth is unconstrained below the last interface holds.
- Field heights: Fig. 6e ends at about -183 nm "away from the device", while the field corners of Figs. 6c and S7 end near -241 nm, a difference larger than the trench of Fig. S2 (at most about 14 nm). This review could not reconcile them. It bears on the fitted rates and on field values; the data would settle it.
- A-05 (Minor): trench "≈20 nm" within 1 µm; Fig. S2 shows at most about 14 nm.
- D-02 (Minor): all regions slow at cycles 110–135, but the factor of two to five depends on the interval compared; the device stays slow to cycle 157.
- Table 2 prints 50 and 0 for Tier 1a+ in the model test although these are imposed by the nominal thicknesses; "—" would follow the caption (B-04).
- F-01 (Minor): ref. 27 does not say rates depend on stack position.
- F-02 (Minor): ref. 26 contains no steepest-rise criterion.
- F-04 (Minor): data-only topography from time-of-flight shifts is not listed.
- F-07 (Minor): "similar rates" alone does not guarantee a two-surface correction suffices; geometric and temporal rate changes occur here.
- F-05 (Minor): data and code could not be opened in this review.
- F-03 (Cosmetic): ref. 29 is listed for per-layer calibration but is a data-only z-correction.
- Ref. 14 is cited as unpublished; Crossref lists a 1983 publication (Mikrochimica Acta, Progress in Materials Analysis) [C-010], from the bibliographic record only.
- Fig. S3b: 48Ti+ peaks in TE-line and field profiles sit near the Ti scans of neighbouring regions; the caption places them in the substrate. Cross-talk between regions is worth excluding (speculation; the profiles are normalized, so the amplitude is unknown).

## 5. Questions for the authors

1. What thicknesses does the Tier 3 volume give on the TE line, BE line and field?
2. How is the 136 nm field error obtained, and why do the Fig. 6e field heights differ from the image corners?

## 6. References

Refs. 26 and 27 do not contain the specific statements noted above; both support their other uses, as does ref. 29 in part. Refs. 20, 24, 25 and 32 support their use on their abstracts. Ref. 19's abstract does not settle the point about fewer interruptions. Ref. 17, the basis cited for multi-stage correction, supports that use on its abstract [C-011]. Refs. 15, 16 and the data archive were not read.

## 7. Methods

Registration and unmixing are sound, with held-out checks. The AFM z calibration is not described. Interface detection is tested against binning and smoothing but not against the criterion. Validation uses two independent tests and leave-one-out, but neither covers layer thickness on the lines. The study is one device and one profile, as stated; Table 2 carries no uncertainties.

## 8. What would settle the open questions

1. Tier 3 layer thicknesses for all four regions, and a cross-section (FIB-TEM) across the device and lines (I-1). No Critical finding was made.
2. Release or check the field heights and the 136 nm calculation against the archived code.
3. Repeat the Table 2 model test with other interface criteria.
4. Table of subtracted trench depths and a check of the cycle-135 height datum.
5. A second device, ideally with similar sputter rates, to test the flowchart branch.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-06: data-only restores relative topography | established |
| B-07: data-only depth unconstrained below last interface | established |
| C-03: two-surface AFM fails next to the device | established |
| D-05: leave-one-out surface errors of 2.1–3.3 nm | established |
| D-06: multi-stage correction reproduces the device structure | established in part |
| F-06: all methods evaluated against geometry and surfaces | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Transients after AFM returns | 1 | Supported | none | High |
| A-02 | Registration residuals | 1 | Supported | none | Medium |
| A-03 | Unmixing removes false Pt | 2 | Supported | none | High |
| A-04 | Isobaric Pt signal in the oxide | 1 | Supported | none | High |
| A-05 | Trench depth next to the device | 1 | Contradicted | Minor | High |
| A-06 | Device survived imaging | 1 | Supported | none | Medium |
| B-01 | Steepest-rise fails at low counts | 1 | Supported | none | High |
| B-02 | Half-rise gives a stable map | 2 | Supported | none | High |
| B-03 | Tier 1a restores topography in sign and size | 2 | Supported | none | High |
| B-04 | Tier 1a+ steps support stack heights | 1 | Supported | none | High |
| B-05 | Field error of 136 nm from an unconstrained rate | 1 | Partially Supported | Minor | Medium |
| B-06 | Data-only restores relative topography | 2 | Supported | none | High |
| B-07 | Data-only depth unconstrained below last interface | 1 | Supported | none | High |
| C-01 | AFM and SIMS co-registration | 1 | Supported | none | High |
| C-02 | Tier 2 accurate on device, fails on lines | 2 | Supported | none | High |
| C-03 | Single-stage fails next to the device | 2 | Supported | none | High |
| D-01 | Material sputter rates | 2 | Supported | none | Medium |
| D-02 | Anomalous slow interval in all regions | 1 | Partially Supported | Minor | Medium |
| D-03 | Steps change during the profile | 1 | Supported | none | Medium |
| D-04 | Tier 3 satisfies the model interface test | 2 | Supported | none | Medium |
| D-05 | Leave-one-out surface prediction | 2 | Supported | none | Medium |
| D-06 | Tier 3 reproduces the device structure | 2 | Partially Supported | Major | Medium |
| E-01 | Tier 1 reduces line error threefold, field unconstrained | 2 | Supported | none | Medium |
| E-02 | Substrate level in all regions | 2 | Supported | none | Medium |
| E-03 | Device top insensitive to method | 1 | Supported | none | High |
| F-01 | Stack-position-dependent rates | 1 | Unsupported | Minor | High |
| F-02 | Steepest-rise criterion accurate with counts | 1 | Unsupported | Minor | High |
| F-03 | Per-layer calibration precedent | 1 | Partially Supported | Cosmetic | High |
| F-04 | Data-only approaches listed | 1 | Partially Supported | Minor | Medium |
| F-05 | Reproducible data and code | 1 | Cannot Evaluate | Minor | Low |
| F-06 | All methods evaluated and compared | 1 | Supported | none | High |
| F-07 | Flowchart: similar rates need only single-stage | 2 | Partially Supported | Minor | Medium |
| F-08 | Isobaric overlaps can change layer sequence | 1 | Supported | none | High |
| F-09 | Electrode-line structure of Tier 2 result | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Brunet, Gorman and Kraft, Depth Correction of TOF-SIMS Depth Profiling Images Using the Total Ion Count Images, Biomolecules 15, 1237 (2025) | full_text | confirmed |
| C-002 | Taylor, Graham and Castner, Reconstructing accurate ToF-SIMS depth profiles for organic materials with differential sputter rates, The Analyst 140, 6005 (2015) | full_text | confirmed |
| C-003 | Robinson, Graham and Castner, ToF-SIMS Depth Profiling of Cells: z-Correction, 3D Imaging, and Sputter Rate of Individual NIH/3T3 Fibroblasts, Analytical Chemistry 84, 4880 (2012) | full_text | confirmed |
| C-004 | Graham and Gamble, Dealing with image shifting in 3D ToF-SIMS depth profiles, Biointerphases 13, 06E402 (2018) | abstract | confirmed |
| C-005 | Terlier, Lee, Lee and Lee, Improvement of the Correlative AFM and ToF-SIMS Approach Using an Empirical Sputter Model for 3D Chemical Characterization, Analytical Chemistry 90, 1701 (2018) | abstract | confirmed |
| C-006 | Spampinato et al., A Correlative ToF-SIMS/SPM Methodology for Probing 3D Devices, Analytical Chemistry 92, 11413 (2020) | abstract | confirmed |
| C-007 | Gorman, Brunet and Kraft, Depth correction of 3D NanoSIMS images using secondary electron pixel intensities, Biointerphases 16, 041005 (2021) | abstract | confirmed |
| C-008 | Brunet, Gorman and Kraft, Depth Correction of 3D NanoSIMS Images Shows Intracellular Lipid and Cholesterol Distributions while Capturing the Effects of Differential Sputter Rate, ACS Nano 16, 16221 (2022) | abstract | confirmed |
| C-009 | Ievlev et al., Automated Interpretation and Extraction of Topographic Information from Time of Flight Secondary Ion Mass Spectrometry Data, Scientific Reports 7, 17099 (2017) | abstract | confirmed |
| C-010 | Pimminger and Grasserbauer, Surface Analysis of Metals with SIMS, Mikrochimica Acta / Progress in Materials Analysis (1983) | metadata | unverified |
| C-011 | Moreno et al., Combined ToF-SIMS and AFM protocol for accurate 3D chemical analysis and data visualization, J. Vac. Sci. Technol. B 36, 03F122 (2018) | abstract | confirmed |
| C-012 | Shusterman and Ievlev, Zenodo record (2026) | metadata | unverified |

## Appendix C: Limits of this review

The Zenodo archive (data and code) could not be opened, so nothing was rerun; all recalculations use values read from figures (300–600 dpi renderings, about ±4 nm for heights in Fig. 6e and ±5 nm for colour-scale readings). Ref. 17 was read as an abstract only; several background references were not read. Only Phase 1 record checks were made for background references, and ref. 10 was not checked. AFM and SIMS raw data were not inspected.
