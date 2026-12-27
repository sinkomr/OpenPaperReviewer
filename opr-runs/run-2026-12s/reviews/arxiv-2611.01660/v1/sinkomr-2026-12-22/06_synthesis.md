# Review of "Structural and Optical Properties of PVP-Modified ZnS Nanoparticles for Photocatalytic Dye Degradation"

| | |
|---|---|
| Paper | arXiv:2611.01660, v1 |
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

The paper compares ZnS powders precipitated with 0, 0.5, 1.5 and 2.5 g of PVP. The cubic ZnS phase, the presence of PVP, the Raman softening and the much larger methylene blue decolorization of the PVP samples hold up; the Raman slopes and dye ratios were reproduced from the plotted vector data. Several quantitative results do not: the XRD peaks are wider than the tabulated crystallite sizes allow, the Tauc plots do not follow from the absorbance spectra, the S1 EDS spectrum shows carbon and oxygen that its quantification omits, and the PL spectra carry an apparently instrumental step. The most important reason for caution is that the headline sizes and gaps cannot be recovered from the plotted data, and the processing is not described.

**In plain language.** The authors made a zinc sulfide powder with and without a polymer and tested how well each fades a blue dye under ultraviolet light. The powders made with the polymer fade much more dye. Some of the measured sizes and energies are less secure than the text suggests, and the dye test was not repeated or checked for full destruction of the dye.

## 2. What the paper establishes

- The main crystalline phase of all four powders is consistent with cubic ZnS (B-01), and lattice fringes and diffraction rings appear in S1 and S4 (B-04). The powders are agglomerated (A-05).
- PVP or PVP-derived material is in S2–S4 (A-01). The FTIR comparison against the PVP-free sample does this well.
- Absorption extends further to long wavelength as more PVP is used (C-01).
- The main Raman band softens by about 2–3 cm-1 from 100 to 300 K (D-01), most steeply in S1 (D-02), with no sign of a transition (D-03). S1 holds some elemental sulfur (D-04).
- All samples emit broadly in the visible with a blue component (E-01).
- The PVP samples decolorize much more dye than S1 (supported within F-01). The paper rightly says this is not mineralization (F-03) and that gap differences do not explain it (F-04). Publishing full spectra at every time point and a catalyst-free control made checking possible.
- Overall, optical and dye responses change while the cubic phase remains (G-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Crystallite sizes do not follow from the plotted peaks (B-02)

Table 2's (220) and (311) values need widths of about 2.8–3.4 degrees. Fig. 3a, read from its vector curves with straight baselines, gives about 4.1–5.0 degrees for all reflections, or 21–26 Å; profile fits give similar or larger widths. The difference is small for (111) and large for (220) and (311). It depends on the background, which is not stated, so confidence is medium. Sizes of about 2–3 nm are supported; 3.10–3.31 nm and the reflection-dependent trends (B-03, minor) are not. Fitted profiles over the raw data would settle it.

#### I-2: The Tauc gaps are not traceable to the spectra (C-03)

Fig. 6b should be (A hν)^2 of Fig. 6a, but implies an absorbance at 340 nm of 0.30–0.48 of the 310 nm value, where Fig. 6a shows 0.68–0.83 (zero taken at the long-wavelength plateau; no constant offset reconciles the panels). Direct fits to Fig. 6a gave about 3.1–3.5 eV for windows reaching 340 nm or beyond. An undescribed baseline step could be responsible; it would need to be shown. The red-shifted tail stands; the 0.11 eV gap decrease does not yet. Raw spectra and processing would settle it.

#### I-3: Photoluminescence conclusions rest on uncorrected and uncontrolled spectra (E-04, E-05)

A step near 465 nm appears in nearly all of the 44 spectra, which points to an uncorrected instrument response (E-02, minor). Panel intensities differ by almost 100-fold (about 70-fold between S1 and S3) without explanation and vary non-monotonically with temperature. The fitted G and Y centres move more than B, but the intensity in the blue changes about as much as in the green. Response-corrected spectra under recorded settings, with repeat cycles, would settle these.

#### I-4: Dye-loss values lack baseline correction and replicates (F-01)

The abstract's numbers reproduce as raw ratios. The baseline at 750–800 nm moves during the S1 and S3 runs. Subtracting it gives 10.8, 59.8, 69.6 and 95.0% (control 5.9%), so S1's 19% is mostly not dye loss above the control level. Every value is from one run. The large advantage of the PVP samples remains. Triplicate, baseline-corrected runs would settle it.

## 4. Minor and cosmetic points

- A-03: the text says C and O appear with PVP, but Fig. 2e shows unlabelled peaks at both positions in PVP-free S1, with a C peak higher than in S2 and S3; S1 is quantified as Zn and S only. PVP retention still rests on FTIR (A-01).
- A-04: the carbon weight fractions therefore cannot be read as PVP loading (no nitrogen is listed); CHN or thermogravimetric analysis would settle it. The paper already says EDS does not measure loading.
- E-02: the shoulders and undulations recur at fixed wavelengths, as an instrument response would, so they are not shown to be localized states.
- A-02: the N–Zn assignment of the 1428 cm-1 band lacks a neat-PVP spectrum; the cited source could not be checked beyond its abstract.
- A-06: PVP's effect on morphology rests on one field per sample at different magnifications.
- B-03: reflection-dependent size trends are not resolved in the plotted data.
- B-05: the quoted log-normal σ values (0.46, 0.14) do not match the plotted curves or counts (about 0.05–0.15).
- B-06: the TEM size comparison rests on about 20 selected regions each.
- C-02: all curves peak at 310 nm; "edges" of 310 and 320 nm are not defined.
- C-04: levelling of the gap trend is not resolved.
- E-03: component fits are not shown.
- F-02: S1 is hardly distinguishable from the control before 210 min.
- F-05: agreement with earlier work is in direction only, under different conditions.
- Some citations appear, from their titles alone, not to bear on the sentence they follow ([29], [32]–[36], [38], [39]).

## 6. References

[12], [51], [61], [67], [13] and [55] support the uses checked. [22], the only support for the 1428 cm-1 assignment, was read at abstract level and could not be judged. [42], basis of the Tauc method, was not read. All 73 records resolve; no notices were reported.

## 7. Methods

Phase identification, the FTIR comparison, the Raman series and the dye-test design with dark step and control are sound. Gaps: undescribed XRD fitting; EDS without consistent elements; Tauc processing; PL response and settings; no replicates or baseline correction in the dye test; no data statement (P-1, P-2).

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Raw UV-Vis data and the Tauc processing.
2. Raw XRD data with fitted profiles.
3. Triplicate dye runs with baseline correction, a PVP-only blank and total organic carbon.
4. CHN or thermogravimetric analysis, and neat-PVP FTIR.
5. Response-corrected PL with recorded settings and repeat cycles.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: cubic ZnS in all samples | established |
| B-02: sizes 3.10–3.31 nm | established in part |
| A-05: agglomeration | established |
| B-04: local crystallinity in S1, S4 | established |
| A-01: PVP retained in S2–S4 | established |
| C-03: Tauc gap 3.69 to 3.58 eV | established in part |
| D-01: Raman softening | established |
| E-04: PL changes mainly green–yellow | established in part |
| F-01: MB-band losses | established in part |
| G-01: responses altered, phase preserved | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | PVP retained in S2-S4 | 1 | Supported | none | High |
| A-02 | 1428 cm-1 as N-Zn coordination | 2 | Unsupported | Minor | Medium |
| A-03 | C and O appear with PVP addition | 1 | Contradicted | Minor | High |
| A-04 | EDS carbon follows PVP loading | 2 | Unsupported | Minor | High |
| A-05 | Agglomerated morphology | 1 | Supported | none | High |
| A-06 | PVP changes morphology | 2 | Partially Supported | Minor | Medium |
| B-01 | Cubic ZnS in all samples | 1 | Supported | none | High |
| B-02 | Scherrer sizes 3.10-3.31 nm | 1 | Partially Supported | Major | Medium |
| B-03 | Reflection-dependent size trends | 2 | Unsupported | Minor | Medium |
| B-04 | Local crystallinity in S1 and S4 | 1 | Supported | none | High |
| B-05 | Log-normal fit parameters | 1 | Contradicted | Minor | High |
| B-06 | Smaller TEM size in S4 | 2 | Partially Supported | Minor | Medium |
| C-01 | Red shift of absorption | 1 | Supported | none | High |
| C-02 | Edge at 310 and 320 nm | 1 | Unsupported | Minor | High |
| C-03 | Tauc gap 3.69 to 3.58 eV | 2 | Partially Supported | Major | Medium |
| C-04 | Gap trend levels off | 2 | Unsupported | Minor | High |
| D-01 | TO-like band softens on heating | 1 | Supported | none | High |
| D-02 | Largest temperature coefficient in S1 | 2 | Supported | none | Medium |
| D-03 | No structural transition | 1 | Supported | none | High |
| D-04 | Residual sulfur in S1 | 1 | Supported | none | High |
| E-01 | Broad visible emission, blue maximum | 1 | Supported | none | High |
| E-02 | Shoulders from localized states | 2 | Unsupported | Minor | Medium |
| E-03 | Fitted B, G, Y centres | 2 | Cannot Evaluate | Minor | Medium |
| E-04 | PL changes mainly green-yellow | 2 | Partially Supported | Major | Medium |
| E-05 | PVP alters localized states | 2 | Unsupported | Major | Medium |
| F-01 | MB-band losses at 210 min | 2 | Partially Supported | Major | High |
| F-02 | All suspensions exceed the control | 1 | Partially Supported | Minor | High |
| F-03 | Attenuation is not mineralization | 1 | Supported | none | High |
| F-04 | Gap differences do not explain activity | 1 | Supported | none | Medium |
| F-05 | Agreement with earlier work | 1 | Partially Supported | Minor | Medium |
| G-01 | PVP alters responses, phase preserved | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Soltani et al. 2012 | full_text | confirmed |
| C-002 | Ankinapalli et al. 2024 | abstract | confirmed |
| C-003 | Nims et al. 2019 | full_text | confirmed |
| C-004 | Karim et al. | full_text | confirmed |
| C-005 | Kaur et al. 2024 | abstract | confirmed |
| C-006 | Kumar et al. 2022 | abstract | confirmed |
| C-007 | Denzler et al. 1998 | abstract | confirmed |
| C-008 | Rochkind et al. 2015 | full_text | confirmed |
| C-009 | Makuła et al. 2018 | metadata | unverified |
| C-010 | Langford and Wilson 1978 | metadata | unverified |
| C-011 | Ye et al. 2006 | abstract | confirmed |
| C-012 | Manzoor et al. 2004 | metadata | unverified |

## Appendix C: Limits of this review

- [42] (C-009), Langford and Wilson (C-010) and [45] (C-012) were not opened. Statements about free-PVP modes near 1420 cm-1 are recollection.
- Most other references were checked only as records.
- Values "from vector data" come from the plotted curves, not from raw data; plots may include processing the paper does not describe. Profile and baseline choices were mine.
- No supplementary material or data were available. Ring radii in SAED and FTIR positions were not re-measured. PL component fits were not repeated.
