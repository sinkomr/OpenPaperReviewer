# Review of "Crystal Structure and Molecular Charge of Two Crystal Morphologies of κ-(ET)4Hg3−δX8 (X = Cl, Br)"

| | |
|---|---|
| Paper | arXiv:2612.03063v1 |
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

The paper compares two crystal habits (Type A, B) of the κ-HgBr and κ-HgCl organic conductors by X-ray diffraction and Raman spectroscopy. The lattice volumes, layer repeats and halide dependence are well shown. The main problem is the Type A bromide: its cell (β = 90.04°), its absences and the alternating layer tilt drawn in Fig. 1a match the orthorhombic Pmcn form of κ-HgBr reported in refs. [9] and [14], which the paper cites. That limits the "same ET packing" statement to the arrangement within a layer, makes twinning one explanation among several, and leaves a polymorph difference out of the discussion of weak shielding. The Raman charge difference for the bromide is marginal (1.6 cm⁻¹, about 2σ in fit error, no replicate scatter).

**In plain language.** Two shapes of the same crystal superconduct differently. The X-ray pictures suggest that for one compound the two shapes stack their molecular layers differently, which the paper does not treat as a possible cause. The proposed difference in electric charge between them is very small and not yet firmly measured.

## 2. What the paper establishes

- Within each compound, unit-cell volumes and interlayer repeats of Type A and B agree to 0.3 % (A-03); the chloride cells agree closely (A-06).
- Replacing Br by Cl shrinks the volume about 3 %, almost all across the layers (A-05).
- Lorentzian fits give the stated ν27 positions (B-02), with a daily Si calibration; the calibration offsets at ρ = 0.5 and its untested slope are laid out (B-03, B-07), and the agreement and disagreement with structural Hg content are reported (B-08, B-10).
- The mode assignment is offered as tentative (B-01); the chloride charge difference is reported as unresolved (B-05).
- The background statements D-01 and D-02 hold.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Type A bromide structure is not separated from the known orthorhombic form (A-01, A-02, A-04)

The paper refines Br Type A in P21/c and reads the orthogonal metric as suggestive of twinning, and states that both types share the ET packing. Fig. 1a shows ET layers tilted in alternating directions, unlike Fig. 1b. Ref. [14] reports κ-HgBr in Pmcn with a = 37.152, b = 8.705, c = 11.257 Å and this alternating tilt [C-001]; ref. [9] reports orthorhombic and monoclinic modifications [C-002]. A Pmcn crystal would show the reported primitive cell, 2₁ and c-glide absences and C-centring violations. In addition (calculation from Table I), the Type B cell re-set as a + c is itself near-orthogonal (β = 90.8°), so the metric alone is not evidence of twinning. This is a reading of the figure and cell constants, not a refinement: Pmcn and twin refinements of the same data would decide it.

#### I-2: The bromide charge difference is marginal (B-04)

Δν27 = 1.6 cm⁻¹ with ±0.78 cm⁻¹ from fit errors only. Crystals per type and between-crystal scatter are not given; the weaker ν2 band gives no independent support (+0.3 cm⁻¹ for Br, −1.6 cm⁻¹ for Cl; no fit error given). Δρ ≈ 0.011 is about a quarter of the ±0.045 e absolute reliability quoted in [13], which is why replicates are needed.

#### I-3: The two scenarios rest on an unshown premise and omit an alternative (C-03, C-04, C-05, C-07)

The statement that superconductivity in κ-HgBr depends sensitively on band filling is not shown by refs. [3–5], which vary pressure at fixed composition [C-006, C-007, C-008]. Neither twin boundaries nor connectivity is observed. The orthorhombic modification, reported in [9] as not superconducting (while [14] did see superconductivity in orthorhombic crystals), is not discussed as a cause of the weak Type A shielding.

## 4. Minor and cosmetic points

- A-07: state the indices used to test "C-centring of the Type B lattice"; in Type A axes the Type B condition is h + k + l even.
- A-08: the cause of R1 = 0.17–0.27 is asserted.
- B-06: differences in x do depend on the calibration slope (Δx = 2Δν27/slope); only sign and Δν27 do not.
- B-09: the infrared ν27 of κ-HgBr is set aside because it disagrees.
- B-11: XPS is mentioned without data.
- C-01: the charge ordering is of central values with marginal gaps.
- C-02, D-04: shielding and morphology data rest on a submitted, unavailable paper; ref. [7] does not describe two morphologies.
- C-06: chloride elemental values lack uncertainties.
- D-03, D-05: the susceptibility statement and coexisting domains could not be checked.
- Br Type A has no esds in Table I; no data statement or CIF numbers.

## 6. References

[11]–[14] support the calibration, assignment, scatter and Hg-content values (the 1454 cm⁻¹ infrared value was not confirmed in [11]). [3–5] support hole doping but not filling sensitivity. [7] does not report two morphologies. [9] supports two modifications and reports that only the monoclinic one superconducts, which the paper does not mention. [1] and [8] were not reached; [2], [6] abstract only; [10] record only.

## 7. Methods

Sound: daily Si calibration, stated resolution, stated calibration limits, clear lattice table. Gaps: space-group testing and twin refinement; replicate statistics and fit procedure for Raman; SCXRD on crystals other than those used elsewhere; no deposited data.

## 8. What would settle the open questions

1. Refine Br Type A in Pmcn, P21/c and twinned monoclinic models; deposit CIFs. (Smallest set for I-1.)
2. ν27 on several independent crystals per type with between-crystal errors. (I-2.)
3. Susceptibility, diffraction and composition on the same individual crystals. (I-3.)
4. Infrared and Raman ν27 on the same crystals.
5. Make Ref. [8] available.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Br Type A refines in P21/c | established in part |
| A-02: cell suggests twinning | established in part |
| A-03: volumes and repeats nearly identical | established |
| A-04: same ET packing | established in part |
| B-04: smaller charge in Br Type A | established in part |
| B-05: chloride tendency, unresolved | established |
| C-04: Scenario I | established in part |
| C-05: Scenario II | established in part |
| C-07: both may contribute | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Br A refines P21/c | 2 | Partially Supported | Major | Medium |
| A-02 | Suggestive of twinning | 2 | Partially Supported | Major | Medium |
| A-03 | Volumes, repeats | 1 | Supported | | High |
| A-04 | Same ET packing | 1 | Partially Supported | Major | Medium |
| A-05 | Halide dependence | 1 | Supported | | High |
| A-06 | Cl cells | 1 | Supported | | High |
| A-07 | Not a setting artefact | 2 | Partially Supported | Minor | Medium |
| A-08 | High R1 cause | 2 | Unsupported | Minor | Medium |
| B-01 | Tentative assignment | 2 | Supported | | Medium |
| B-02 | Fitted ν27 | 1 | Supported | | High |
| B-03 | Reference offsets | 2 | Supported | | High |
| B-04 | Br A smaller charge | 2 | Partially Supported | Major | Medium |
| B-05 | Cl tendency | 2 | Supported | | High |
| B-06 | Differences calibration-free | 1 | Partially Supported | Minor | High |
| B-07 | ±0.1 uncertainty | 2 | Supported | | Medium |
| B-08 | Agreement with structural x | 2 | Supported | | High |
| B-09 | IR value set aside | 2 | Unsupported | Minor | Medium |
| B-10 | Raman above elemental | 1 | Supported | | High |
| B-11 | XPS | 1 | Cannot Evaluate | Minor | High |
| C-01 | Charge ordering | 2 | Partially Supported | Minor | Medium |
| C-02 | Shielding from [8] | 2 | Cannot Evaluate | Minor | High |
| C-03 | Filling sensitivity | 2 | Unsupported | Major | High |
| C-04 | Scenario I | 2 | Partially Supported | Major | Medium |
| C-05 | Scenario II | 2 | Partially Supported | Major | Medium |
| C-06 | Cl difference not from twinning | 2 | Partially Supported | Minor | Medium |
| C-07 | Both contribute | 2 | Partially Supported | Major | Medium |
| D-01 | Tc | 1 | Supported | | Medium |
| D-02 | Hole doping | 1 | Supported | | High |
| D-03 | Cl deficiency, susceptibility | 1 | Cannot Evaluate | Minor | Medium |
| D-04 | Two morphologies | 1 | Cannot Evaluate | Minor | High |
| D-05 | Twinning reported | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Priya et al., arXiv:2610.12044 | full_text | confirmed |
| C-002 | Li et al. 1998 | abstract | confirmed |
| C-003 | Girlando 2024 | full_text | confirmed |
| C-004 | Yamamoto et al. 2005 | abstract | confirmed |
| C-005 | Priya et al., arXiv:2605.16012 | full_text | confirmed |
| C-006 | Oike et al. 2015 | full_text | confirmed |
| C-007 | Oike et al. 2017 | full_text | confirmed |
| C-008 | Oike et al. 2024 | full_text | confirmed |
| C-009 | Sari et al. 2023 (JPCS) | full_text | confirmed |
| C-010 | Sari et al. 2023 (SSP) | abstract | unverified |
| C-011 | Lyubovskii et al. 1996 | abstract | unverified |
| C-012 | Lyubovskaya et al. 1987 | none | unverified |
| C-013 | Sari et al. 2024 | metadata | unverified |
| C-014 | Tupe et al., submitted | none | unverified |
| C-015 | Herbst-Irmer and Sheldrick 1998 | abstract | confirmed |
| C-016 | Parsons 2003 | abstract | confirmed |

## Appendix C: Limits of this review

Refs. [1] and [8] were not reached; [2], [6], [9], [11] only as abstracts; [10] as a record. No CIFs, reflection data or spectra were available, so the Pmcn reading of Br Type A rests on Table I, Fig. 1a and the literature, not on a refinement. Fig. 1 was judged by eye from a 600 dpi rendering. The core-checklist benchmark papers are not relied on for any finding.
