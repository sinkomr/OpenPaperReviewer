# Review of "Atomic-level structure and pressure-density response of Fe-O compounds at deep Earth and exoplanetary interior conditions"

| | |
|---|---|
| Paper | arXiv:2612.06592v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The paper's supplementary material was not available, and several findings are limited by that.

## 1. Summary

The paper reports 14 laser ramp-compression shots on Fe3O4 and Fe2O3 with in-situ x-ray diffraction, and uses the densities for Earth's inner core and exoplanet mantles. The Fe3O4 result holds as worded: two lines at 248–477 GPa are consistent with the Th3P4-type structure. The Fe2O3 data at 175–351 GPa are consistent with θ-Fe2O3, but the η alternative is not excluded in the available text, and the paper's own calculation does not support θ as metastable at these pressures. The disordered state above 468 GPa cannot be judged without the supplement. The 9.9 wt% oxygen figure depends on an unstated choice of interpolation: equally simple choices give about 7.5 to 14 wt%.

**In plain language.** Powerful lasers squeezed two iron oxides to several million atmospheres and x-rays recorded their atomic arrangement. One oxide shows a compact structure that the measurements fit. For the other, the structure is plausible but less secure, and the data showing it lost its order are not in the copy reviewed. The estimate of how much oxygen Earth's inner core holds is much less precise than a single number suggests.

## 2. What the paper establishes

- The shot set and its stresses (A-04), with a stated 3.5% systematic term to be added (A-03), and routine sample preparation (A-01).
- Two Fe3O4 sample lines whose positions fit a cubic cell (B-01), consistent with the Th3P4 type from 248 to 477 GPa (B-02). This extends a structure known statically at 60–115 GPa to more than four times that pressure, on nanosecond timescales, and supports its possible relevance to silicates (F-05).
- Fe2O3 densities that follow from the stated lines and fixed axis ratios (C-03).
- Endmember densities that do not mix linearly (E-02), and iron raising the density of the silicate phase (F-01).
- Ramp loading keeping the oxides crystalline well above the stresses at which shock disorders them (D-06).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Fe2O3 structure and its metastability (C-01, D-02, D-03)

The θ assignment (Fig. 6a) is reasonable: recomputed from the 67 GPa cell of the static study [C-003], the two lines at 264 GPa give scale factors agreeing to 0.7%. The main text shows no residual that rejects η-Fe2O3, which its own calculation finds lower in enthalpy; it says the d-spacings are most consistent with θ (Figs. 6, S11, not supplied) and argues that η is kinetically unlikely (Secs. 3.3, 4.1). Section 3.3 also says θ could not be optimized at 200 GPa because it transforms without an appreciable barrier. A structure with no barrier is not metastable, so as calculated this argues against, not for, metastable θ at 175–351 GPa. Finite temperature might restore it, but no calculation shows that; the stated proviso on temperature concerns the enthalpy order, computed only to 150 GPa. The claim of two metastable transformations also lacks a temperature and free energies; a disordered state that may be fluid need not be metastable. Resolution: fit each shot with θ and η; identify the 200 GPa product and compare it with the data; test θ at finite temperature.

#### I-2: Disorder above 468 GPa (C-04, C-06)

No diffraction data above 351 GPa are in the main text. All three shots above 450 GPa also use a different target design with a diamond window (Table 1), so signal loss has to be excluded; Fe3O4 keeping its lines at 477 GPa in a similar target counts in the authors' favour. The "progressive weakening and broadening" is not quantified, and the line count goes 4, 5, 2, 2, 4 from 175 to 351 GPa. The claim may well be right; it cannot be judged from the material supplied. Resolution: lineouts at 468 and 557 GPa with a detection limit, and intensity and width against stress.

#### I-3: Inner-core oxygen content (E-03, E-04)

Using densities read from Fig. 7 at 340 GPa (±0.05 g/cm3) against PREM:

| Interpolation | wt% O |
|---|---|
| wt% O quadratic in density | 10.0 |
| density quadratic in wt% O | 11.6 |
| density quadratic in O/Fe | 10.7 |
| density quadratic in atomic fraction | 14.2 |
| 1/density quadratic in wt% O | 13.3 |
| linear in density, Fe to Fe0.94O | 8.5 |
| volume additive, Fe and Fe0.94O | 7.5 |

The first row reproduces the paper's 9.9, but the text does not say what was fitted (its wording suggests the second or third row), and no uncertainty is given. The cited Fe0.94O diffraction starts at 357 GPa [C-006], above most of the range used. No endmember lies between 0 and 23 wt% O, where the answer is. The temperature argument for an upper bound is right in direction for a fixed model, but not across models. An independent calculation finds a mixture of about 9 wt% O matching PREM [C-008], so the order of magnitude is plausible. Resolution: state the function, propagate uncertainties and show the volume-additive result.

## 4. Minor and cosmetic points

- Fig. S10 and the surrogate-EOS simulations are cited but not shown (B-04, A-02, C-02).
- "Stable to at least 477 GPa" is observation on a nanosecond timescale (B-03).
- The one-line shot at 370 GPa has a density error (0.09) that cannot reflect the strain spread the Fig. 5 error bars are said to show (B-05).
- "002" at 370 GPa is forbidden in I-43d; the line plotted is (211) (B-06).
- The mixing sentence reads as averaging densities; volumes are what add (E-01).
- The ~8% density increase of the exoplanet mixture matches averaging densities (+5.9 to +7.9% for an assumed Fe3O4 density of 10.5–11.5 g/cm3); adding specific volumes gives +4.4 to +5.5% with the Mg2SiO4 density from [C-004]. The sign is secure; the 4000 K Fe3O4 density is in the missing supplement (F-02).
- The broad feature (2θ 51.9°, Q = 2.96 Å-1) is compared with a melt peak that, in the preprint read, nearly vanishes by 378–438 GPa; the main melt peak is at 3.97 Å-1 [C-001] (C-05).
- "More than a factor of 4" does not hold against shock data to 700 GPa [C-002] (D-05); Fe2O3 diffraction did not yield a feature at 721 GPa (D-04).
- No temperature constraint or melting curve is given for "below the melting line" (D-07).
- The 200 meV/atom value and the temperature estimate could not be checked (D-01, E-05).
- The exoplanet volume-fraction statement and the "first evidence" claim could not be judged (F-03, F-04).
- Input transition pressures of 70 and 480 GPa against 60 and 490 in the sources (F-06).
- Reference list: Monkhorst and Pack (1976) carries the DOI of a 1977 reply. Fig. 6 caption calls θ-Fe2O3 a post-perovskite structure.

## 5. Concerns raised at intake

None (standard review).

## 6. References

Bykova et al. supports the static θ structure [C-003]. The Hugoniot study supports the 700 GPa range [C-002]. The melt study supports the comparison only in part, read as a preprint [C-001]. Umemoto et al. supplies the silicate densities, with 490 rather than 480 GPa [C-004]. Coppari et al. 2021 supports the FeO endmember from 357 GPa upward [C-006]. Zurkowski et al. 2022 was read as an abstract [C-007]. Smith et al. 2018, which has a published correction [C-009], and Zurkowski et al. 2026 [C-010] were not read.

## 7. Methods

Stress analysis is standard, with systematics stated separately. Densities reproduce from the line positions. The gaps are in what is shown for the structure assignments and the loss of lines, the definition of the mixing fits, and the absence of the supplement from this version.

## 8. What would settle the open questions

1. Lineouts and images for all shots, with predicted lines for the competing structures and a detection limit (I-1, I-2).
2. The fitted mixing function with uncertainties and a volume-additive comparison (I-3, F-02).
3. Identification of the 200 GPa relaxation product and finite-temperature stability of θ (I-1).
4. A repeat shot above 450 GPa, or an intensity budget showing θ lines would have been seen (I-2).

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: Fe3O4 diffraction consistent with Th3P4 type | established |
| C-01: Fe2O3 adopts θ-Fe2O3 up to 351 GPa | established in part |
| C-04: Fe2O3 disordered above 468 GPa | not established |
| E-03: 9.9 wt% O in the inner core | established in part |
| F-01: iron raises the silicate phase's density | established |

"Not established" for C-04 means that the evidence was not available to this review (Cannot Evaluate).

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Sample foils | 1 | Supported | none | Medium |
| A-02 | Stress insensitive to sample EOS | 1 | Cannot Evaluate | Minor | Medium |
| A-03 | Systematic stress uncertainty | 1 | Supported | none | Medium |
| A-04 | Shot set | 1 | Supported | none | High |
| B-01 | Two sample lines | 1 | Supported | none | High |
| B-02 | Th3P4-type Fe3O4 | 2 | Supported | none | Medium |
| B-03 | Stability of the eight-fold phase | 2 | Partially Supported | Minor | Medium |
| B-04 | Alternatives excluded | 2 | Cannot Evaluate | Minor | High |
| B-05 | Fe3O4 densities | 2 | Partially Supported | Minor | High |
| B-06 | Index of the 370 GPa line | 1 | Contradicted | Cosmetic | High |
| C-01 | θ-Fe2O3 assignment | 2 | Partially Supported | Major | Medium |
| C-02 | Rejected candidates | 2 | Cannot Evaluate | Minor | Medium |
| C-03 | Fe2O3 densities | 2 | Supported | none | Medium |
| C-04 | Disordered Fe2O3 above 468 GPa | 2 | Cannot Evaluate | Major | Medium |
| C-05 | Comparison with shock melt | 2 | Partially Supported | Minor | Medium |
| C-06 | Progressive weakening | 2 | Cannot Evaluate | Major | Medium |
| D-01 | Enthalpy difference at 50 GPa | 1 | Cannot Evaluate | Minor | Medium |
| D-02 | Calculated support for metastable θ | 2 | Unsupported | Major | Medium |
| D-03 | Two metastable transformations | 2 | Unsupported | Major | Medium |
| D-04 | Range of diffraction | 2 | Partially Supported | Minor | Medium |
| D-05 | Factor-of-four extension | 2 | Contradicted | Minor | High |
| D-06 | Ramp avoids disorder | 1 | Supported | none | Medium |
| D-07 | Below melting | 1 | Cannot Evaluate | Minor | Medium |
| E-01 | Definition of the mixing rule | 1 | Partially Supported | Minor | Medium |
| E-02 | Non-linearity | 1 | Supported | none | Medium |
| E-03 | 9.9 wt% oxygen | 2 | Partially Supported | Major | Medium |
| E-04 | Upper bound | 2 | Partially Supported | Major | Medium |
| E-05 | Temperature estimate | 1 | Cannot Evaluate | Minor | Low |
| F-01 | Iron raises density | 1 | Supported | none | High |
| F-02 | About 8% denser | 2 | Partially Supported | Minor | Medium |
| F-03 | Volume fraction | 2 | Cannot Evaluate | Minor | Medium |
| F-04 | First evidence | 2 | Cannot Evaluate | Minor | Low |
| F-05 | Relevance to silicates | 2 | Supported | none | Medium |
| F-06 | Input transition pressures | 1 | Partially Supported | Cosmetic | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Crépisson et al. 2026 (read as arXiv:2511.20144v1) | full_text | confirmed |
| C-002 | Amouretti et al. 2024 (read as arXiv:2405.08350v1) | full_text | confirmed |
| C-003 | Bykova et al. 2016 | full_text | confirmed |
| C-004 | Umemoto et al. 2017 (read as arXiv:1708.04767v1) | full_text | confirmed |
| C-005 | Coppari et al. 2022 (repository manuscript) | full_text | corrected |
| C-006 | Coppari et al. 2021 (repository manuscript) | full_text | corrected |
| C-007 | Zurkowski et al. 2022 | abstract | confirmed |
| C-008 | Jiang et al. 2026 (read as arXiv:2512.03387v1) | full_text | confirmed |
| C-009 | Smith et al. 2018 | metadata | unverified |
| C-010 | Zurkowski et al. 2026 | metadata | unverified |
| C-011 | Pack and Monkhorst 1977 (record only) | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary Sections S2–S6, Figs. S1–S14 and Tables S1–S4 were not available.
- The Mendeley data set could not be reached.
- Publisher versions were not opened for C-001, C-002, C-004, C-005, C-006 and C-008; repository or preprint copies were read.
- Fig. 7 densities were read from the plot (±0.05 g/cm3); the oxygen estimates carry that reading uncertainty, about ±0.3–0.5 wt%.
- Priority claims were not searched systematically. No person has checked this review.
