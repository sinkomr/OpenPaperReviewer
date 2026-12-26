# Review of "Determination of the Phase Boundary between Hexagonal and Cubic Diamond"

| | |
|---|---|
| Paper | arXiv:2612.36768v1 |
| Notices on the paper | none found (arXiv landing page) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper heats nanoflake graphite in a diamond anvil cell to about 2300 K at five pressures from 25 to 50 GPa, recovers the products, and fits their X-ray patterns with cubic (CD) plus hexagonal diamond (HD). It reports an HD mass fraction rising from 18.9 to 68.4 % and says this determines the HD–CD phase boundary. The data indicate that the recovered product becomes more hexagonal, or more stacking-disordered, at higher pressure. They do not determine a phase boundary: there is one nominal temperature, one quench product per pressure as far as stated, no uncertainty on any fraction, and nothing fixes the position or shape of the boundary line in Fig. 5(a) away from its crossing of 2300 K. The paper's own peak fit (Fig. 4b) also disagrees with its table: three of its 50 GPa components sit 0.02–0.055 Å from the positions the tabulated cells require, and its areas imply about 40 and 86 % HD at 25 and 50 GPa instead of 18.9 and 68.4 %.

**In plain language.** The experiment squeezes and heats carbon and looks at which kind of diamond comes out. More of the unusual hexagonal kind seems to form at higher pressure. The measurements are not enough to say exactly how much, or to draw a border between the two kinds on a pressure–temperature map.

## 2. What the paper establishes

- A precursor of thin graphite flakes was loaded to five pressures, laser heated to a nominal 2300 K and recovered (A-02, A-03 in part), giving polycrystalline diamond (C-01).
- On compression the graphite G band shifts up and then flattens and broadens, and the interlayer spacing falls to 2.63 Å at 40 GPa (B-01, B-04, B-07).
- The recovered products change systematically: the X-ray profile broadens strongly by 50 GPa and the sharp cubic Raman line disappears (C-08). Rings and refinement curves are shown directly (Fig. 3).
- Raman spectra of the products were taken outside the cell, which avoids the anvil signal.

## 3. Main problems

### 3.1 Critical

#### I-1: No phase boundary is determined, and the drawn line is not fixed by the data (D-01, D-03)

All new data sit at one nominal temperature (Sec. 2). HD is metastable, so what is mapped is a formation outcome for one precursor, loading path and 15-minute dwell. The abstract gives no boundary pressure. The blue dashed line of Fig. 5(a) is flat at about 2230 K from 27 to 40 GPa and crosses 2300 K near 47 GPa (read from the figure, ±30 K). It is consistent with Table 1: the CD-dominated samples (71–81 % CD at 25–42 GPa) are drawn just above it and the 50 GPa sample, 68 % HD, below it. But those offsets are inside the stated ±100 K, and data at one temperature fix neither the level of the line, its slope nor its shape. The line has no legend entry and continues a curve attributed to Irifune et al., which could not be opened [C-020]. The shaded HD field below it contains no data of this work, and the literature points come from different precursors, for example graphite/hBN stacks [C-021].

What would resolve it: runs bracketing a stated criterion (say 50 % HD) in both pressure and temperature, with replicates and dwell-time checks. Otherwise the result should be presented as a trend in formation along one isotherm.

### 3.2 Major

#### I-2: The phase fractions are model dependent and the paper's two analyses disagree (C-02, C-05, C-06)

Table 1 comes from a model of two ordered phases. Hexagonal stacking in diamond is usually interstratified with cubic stacking and needs a stacking-probability model [C-016] [C-017]. In Fig. 4(b) at 50 GPa the fitted centres read from the figure's vector paths are:

| Reflection | Fig. 4(b), Å | Required by Table 1, Å |
|---|---|---|
| HD (101) | 1.972 | 1.930 |
| CD (111) | 2.052 | 2.074 |
| HD (002) | 2.084 | 2.078 |
| HD (100) | 2.124 | 2.179 |

![Fig. 4(b), top panel, with the peak positions required by Table 1 overlaid](figures/fig4b_overlay.png)

*Dashed black lines mark the Table 1 positions (left to right: HD 101, CD 111, HD 002, HD 100). From Fig. 4(b) of Wang et al., arXiv:2612.36768v1; cropped and overlaid.*

Converting the component areas with powder structure factors (ideal z = 1/16, random orientation) gives about 86 % HD at 50 GPa and 40 % at 25 GPa, against 68.4 and 18.9 % in Table 1. This calculation assumes that each component is the reflection it is labelled as; texture would change it. The uncorrected area shares (85 and 39 %) are almost the same. In Fig. 4(a) what grows with pressure is breadth and shoulders, not resolved HD peaks. The data support "more hexagonal character at 50 than at 25 GPa", not the percentages.

What would resolve it: a stacking-disorder refinement of all five patterns, with background, texture treatment, parameters and uncertainties, and the integrated data.

#### I-3: Monotonic trend and crossover lack uncertainties and replicates (C-03, D-02)

The steps among 25–42 GPa are 1.4–6 points, no uncertainty is given, and each pressure appears to be one run and one 5 µm spot. A change of majority phase between 25 and 50 GPa is indicated; linear interpolation of Table 1 would put it near 46 GPa, but that rests on the single 50 GPa sample and on the model questioned in I-2. What would resolve it: replicate runs, several spots per run and points between 42 and 50 GPa.

## 4. Minor and cosmetic points

- C-09: the spectra at 42 and 50 GPa are a broad continuum with no resolved band at the marked E2g, E1g or A1g positions, so the HD mode assignment is not established. The arXiv version of the cited ref. [29] quotes ideal-HD frequencies near 1207–1221 (E2g), 1280–1310 (A1g) and 1329–1338 cm⁻¹ (E1g) [C-004], whereas the figure puts A1g near 1375 and E1g near 1320 cm⁻¹. Stacking disorder without a discrete HD phase also gives Raman weight near 1250 cm⁻¹ [C-017]. No conclusion rests on the assignment.
- A-03: the ±100 K is shown only as a label on a smooth curve; gradients, dwell history and pressure after heating are not reported.
- B-02, B-03: the G band has one low point near 28 GPa and then rises; it does not follow Chen's continuing downshift.
- B-05: assigning the broadening to basal slip is not separated from a phase transformation, which room-temperature studies report from 14–17 GPa [C-018] [C-022].
- B-06: the spacing lies about 2 % below Yagi's values where they overlap, and there is no overlap with Zhao.
- C-07: the steep rise above 42 GPa rests on one sample.
- C-11: c = 4.155 Å is compared with older values; recent bulk values quoted in [C-004] are about 4.18 Å. The Table 2 row for Yagi should be checked, since that work's room-temperature HD is reported as not quenchable [C-018]. The uncertainty on c is (2) in the text and (3) in the tables.
- C-12: CD a = 3.593(7) Å at ambient pressure after the 50 GPa run, against 3.568(5) Å at 25 GPa, is not discussed.
- D-04: 50 GPa had already been reached at another temperature, as Fig. 5(a) shows.
- D-05, D-06: the Xu comparison concerns simulations at 900 K under uniaxial stress [C-011]; the stacking mechanism is a hypothesis not tested here.
- C-10, E-02, E-03, E-05, E-07, E-08, E-09: statements taken from other work that could not be checked from the text accessible.
- Ref. [30] has no venue or year. The data are declared confidential with no reason.

## 5. Concerns raised at intake

None: standard review.

## 6. References

Records that were looked up match. [18] and [12] support their use. [29] (preprint), [10], [20], [32] and [15] support it in part. The numerical conditions taken from [7], [8], [9] and [16] are not in the accessible abstracts. [13] was reached only as a record, and [19] only as an abstract describing a different regime. No retraction or correction notice was found among the records checked. Two works on quantifying stacking disorder in diamond [C-016] [C-017] bear directly on the method and are not cited.

## 7. Methods

XRD quantification: fits and rings are shown, but the model and its uncertainties are not adequate for the headline numbers. Heating: a described double-sided set-up with insulation, without temperature history or pressure after heating. Raman: well placed outside the cell, qualitative only. Design: one isotherm without replicates. Consistency: Table 1, Fig. 4(d) and Fig. 5(a) pies agree; Fig. 4(b) does not; the Fig. 5(a) line agrees with them at 2300 K but is not constrained elsewhere. Data: not available.

## 8. What would settle the open questions

1. A stacking-disorder refinement of the existing five patterns, with uncertainties (part of the smallest set for I-1).
2. Runs at two or more further temperatures bracketing a stated fraction criterion, with replicates (with item 1, the smallest set that would resolve the Critical findings).
3. Replicates and intermediate pressures between 42 and 50 GPa.
4. Temperature maps and pressures after heating.
5. Release of integrated patterns and refinement files.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: the phase boundary has been determined | not established |
| D-03: the blue line in Fig. 5(a) marks the boundary | not established |
| C-02: HD fraction rises from 18.9 to 68.4 % | established in part |
| C-03: the fraction increases monotonically | established in part |
| D-02: the HD/CD-dominated boundary is quantitatively defined | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Precursor route from ref. 21 | 1 | Supported | none | Medium |
| A-02 | Flake dimensions | 1 | Supported | none | Medium |
| A-03 | Heated at ~2300 K at five pressures | 2 | Partially Supported | Minor | Medium |
| B-01 | G band blue shift | 1 | Supported | none | High |
| B-02 | Downshift above 25 GPa | 1 | Partially Supported | Minor | High |
| B-03 | Agrees with Chen Raman | 1 | Partially Supported | Minor | Medium |
| B-04 | d002 2.63 Å at 40 GPa | 1 | Supported | none | Medium |
| B-05 | Slip and stacking disorder | 2 | Partially Supported | Minor | Medium |
| B-06 | Agrees with Zhao, Yagi | 1 | Partially Supported | Minor | High |
| B-07 | Different compression states | 1 | Supported | none | High |
| C-01 | Debye–Scherrer rings | 1 | Supported | none | High |
| C-02 | HD 18.9 → 68.4 % | 2 | Partially Supported | Major | Medium |
| C-03 | Monotonic increase | 2 | Partially Supported | Major | Medium |
| C-04 | R factors | 1 | Supported | none | Medium |
| C-05 | HD peaks grow | 2 | Partially Supported | Major | Medium |
| C-06 | Peak-fit dominance | 2 | Partially Supported | Major | High |
| C-07 | Steeper above 42 GPa | 2 | Partially Supported | Minor | Medium |
| C-08 | Cubic Raman line weakens | 1 | Supported | none | High |
| C-09 | HD Raman modes | 2 | Unsupported | Minor | Medium |
| C-10 | Broadening like Chen | 1 | Cannot Evaluate | Minor | Low |
| C-11 | Lattice parameters agree | 1 | Partially Supported | Minor | Medium |
| C-12 | Table of fractions and cells | 2 | Partially Supported | Minor | Medium |
| D-01 | Phase boundary determined | 2 | Unsupported | Critical | High |
| D-02 | Dominance boundary defined | 2 | Partially Supported | Major | Medium |
| D-03 | Blue line is the boundary | 2 | Unsupported | Critical | High |
| D-04 | Coverage to 50 GPa | 1 | Partially Supported | Minor | Medium |
| D-05 | Consistent with Xu | 2 | Unsupported | Minor | Medium |
| D-06 | AB stacking mechanism | 2 | Unsupported | Minor | Medium |
| D-07 | Trend consistent with proposal | 1 | Supported | none | Medium |
| E-01 | Boundary poorly constrained | 1 | Supported | none | Medium |
| E-02 | Chen 50 GPa, 1800 K | 1 | Cannot Evaluate | Minor | Low |
| E-03 | Yang and Lai conditions | 1 | Cannot Evaluate | Minor | Low |
| E-04 | Bundy 13 GPa, 1000 °C | 1 | Supported | none | Medium |
| E-05 | Bundy low-T preference | 1 | Cannot Evaluate | Minor | Low |
| E-06 | Yoshiasa ratios | 1 | Supported | none | Medium |
| E-07 | Temperature favours CD | 1 | Cannot Evaluate | Minor | Low |
| E-08 | Chen 1800 K series | 1 | Cannot Evaluate | Minor | Low |
| E-09 | Yuan pressures | 1 | Cannot Evaluate | Minor | Low |
| E-10 | Curved graphite | 1 | Supported | none | High |
| E-11 | Transient interlayer bonds | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | D. Chen et al. (2025) | abstract | confirmed |
| C-002 | L. Yang et al. (2025) | abstract | confirmed |
| C-003 | S. Lai et al. (2026) | abstract | confirmed |
| C-004 | L. Zhu (2026) | full_text | confirmed |
| C-005 | A. Yoshiasa et al. (2003) | abstract | confirmed |
| C-006 | F. P. Bundy and J. S. Kasper (1967) | abstract | confirmed |
| C-007 | K. Luo et al. (2022) | full_text | confirmed |
| C-008 | F. Isobe et al. (2013) | abstract | confirmed |
| C-009 | X. Yuan et al. (2025) | abstract | confirmed |
| C-010 | X. Ma et al. (2025) | full_text | confirmed |
| C-011 | C. Xu et al. (2026) | abstract | confirmed |
| C-012 | S.-C. Zhu et al. (2025) | abstract | confirmed |
| C-013 | D. Wang et al. (2026) | full_text | confirmed |
| C-014 | L. Lei et al. (2013) | abstract | confirmed |
| C-015 | P. Németh et al. (2014) | abstract | confirmed |
| C-016 | C. G. Salzmann (2015) | full_text | confirmed |
| C-017 | M. Murri et al. (2019) | full_text | confirmed |
| C-018 | T. Yagi et al. (1992) | abstract | confirmed |
| C-019 | Y. X. Zhao and I. L. Spain (1989) | abstract | confirmed |
| C-020 | T. Irifune et al. (2004) | metadata | unverified |
| C-021 | L. Bai et al. (2026) | full_text | confirmed |
| C-022 | W. L. Mao et al. (2003) | abstract | confirmed |
| C-023 | B. H. Toby (2006) | abstract | confirmed |
| C-024 | L. R. Benedetti and P. Loubeyre (2004) | abstract | confirmed |
| C-025 | Y. Akahama and H. Kawamura (2004) | abstract | confirmed |

## Appendix C: Limits of this review

- Chen, Yang, Lai, Yuan, Xu, S.-C. Zhu, Yoshiasa, Bundy, Yagi and others were read only as abstracts; publisher pages were refused or paywalled and no open copy was found.
- Irifune et al. was reached only as a bibliographic record.
- Ref. [29] was read as an arXiv preprint; the published version may differ.
- The paper's diffraction data are not available, so no refinement was repeated. Values from Fig. 4(b) come from its vector paths; other plot values were read from raster images with the stated uncertainties.
- The structure-factor conversion assumes random orientation and ideal atomic positions.
- No supplementary material exists or was referred to.
