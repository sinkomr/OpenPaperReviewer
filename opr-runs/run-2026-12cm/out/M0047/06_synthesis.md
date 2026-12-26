# Review of "Measurement of elastohydrodynamic adhesion in normal lubrication"

| | |
|---|---|
| Paper | arXiv:2612.37401, v1 |
| Notices on the paper | none found (arXiv listing, 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures the force on a sphere approaching and leaving three PDMS gels in silicone oil and isolates the part due to the gel deforming. On approach the results hold up well: agreement with the small-deformation formula over a window, a slower rise closer in, and an approximate collapse against one softness parameter. One headline statement holds only in a narrower form: the agreement with small-deformation theory is shown on approach, but on retraction the data cross the formula in the paper's Fig. 4b and share only its order of magnitude near the maximum. The approach results do not depend on the retraction comparison. The reviewer's own numerical solution of the full elastic lubrication problem reproduces both the approach collapse and the retraction maximum, so the data can support a stronger paper than the one written.

**In plain language.** When a tiny ball moves toward or away from a soft surface in a thick liquid, the surface bends and the force changes. The paper's measurements of this look sound on the way in. On the way out, the simple formula the paper compares with gives only the rough size of the force, not how it changes with distance, although the paper reports reasonable agreement. A more complete calculation of the same physics comes much closer near the peak.

## 2. What the paper establishes

- Softness reduces the repulsion on approach and increases the attraction on retraction over an intermediate range, against a mica control (C-01, C-02, C-03, C-04, A-04).
- The theory expressions are correct: both coefficients of eq. (3.2) and the factor 2.2235 reproduce independently (B-02, B-03, B-04, B-01).
- On approach, parameter-free agreement with eq. (3.6) over about 0.4-1 µm, and a slower rise below (D-01, D-03, D-06).
- A retraction maximum at 0.27-0.48 µm, with negative F_EHA closer in (D-04, D-05).
- An approximate master curve over a factor of 1100 in modulus, extending to kappa_n = 10, roughly linear at small and flattening at large values (E-01 to E-06).
- The same-setup drainage calibration on mica is a good design choice that cancels much of the error from radius and viscosity.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Retraction agreement is only one of order of magnitude (D-02)

The abstract and conclusions state reasonable quantitative agreement with weak-deformation theory for both directions. In Fig. 4b the data rise through the curve, reach up to 3.9 times it (1.6-2.6 times at the data maxima), fall well below it between about 0.6 and 1.5 µm and mostly rise above it again farther out. Points within a factor of 1.5 occur only in short runs at the crossings. This happens partly at kappa_n below 0.1, where the formula would be expected to work better. What stands is agreement on approach, and on retraction the order of magnitude near the maximum (within a factor of 4 in all four sets at about 0.32-0.54 µm). The finding is therefore Major: the statement must be narrowed, and the approach results are untouched.

The likely reason is that eq. (3.6) has no memory of the deformation left by the approach (calculation, not proof). A full cycle simulation gives the maxima within 6-26 % in height (9-27 % in a second solver) and 0.04-0.10 µm in position, without contact, adhesion forces or viscoelasticity (right panel below, 1 Hz). It does not match the fall that follows: from about 0.4-0.65 µm the data lie more than a factor of 2 below it. What would falsify this reading: retraction maxima that do not scale with speed and modulus as a cycle solution predicts. The predicted maximum depends only weakly on turnaround depth (1.30 against 1.21 µN for −2 and −1 µm, PDMS20 at 1 Hz).

To resolve: restrict the quantitative-agreement statement to approach, or compare retraction with a time-dependent solution.

![Reviewer's comparison of the data with fuller theory](figures/theory_comparison.png)

*(a) Points of Fig. 5 with the reviewer's constant-speed solution and the linear law. (b) Points and dashed curves of Fig. 4b (1 Hz) with the reviewer's cycle solution. Data from Cao, Maali and Zhang, arXiv:2612.37401v1; coordinates read from the figures and replotted, with added curves.*

## 4. Minor and cosmetic points

- A-02: k_c = 0.11 ± 0.05 N/m. Taken as independent, 45 % would mean ±0.25 in F_EHA/|F0| at kappa_n = 1; the tight collapse suggests the real error is much smaller. Show the calibration.
- A-03: give the far-field window, shifts and uncertainty; near kappa_n = 0.01 a 20 nm origin error is larger than the signal.
- B-07: full nonlinear models and comparisons with experiment exist (Davis et al. 1986; Wang et al. 2015; Kaveh et al. 2014).
- E-05 (note): the plateau is F_EHA/|F0| → 1, which follows because F0 grows as 1/d while the measured force stays finite. Saying so would help, as would showing data beyond kappa_n = 10.
- E-02 (note): PDMS20 lies above PDMS10 (about 15 % at kappa_n = 1) and 5-14 % above the full theory at kappa_n of 1-9; PDMS70 at 0.01 Hz is high.
- E-01 (note): modulus and speed are not varied independently.
- Cosmetic: the flat top of the PDMS10 force at 37.7 µN in Fig. 2 looks like a detector limit and is not mentioned.
- Replicate counts, bin widths and deposited data are missing.

## 6. References

Bertin et al. 2022 supports the theory as used. Wang et al. 2015 and Kaveh et al. 2014 (abstract only) support what they are cited for. Zhang et al. 2022 supports the modulus method in part and also reports viscoelasticity of the 70:1 gel, which is small at the present rates by extrapolation. The DOIs that the reviewer found for the paper's journal references and the one arXiv entry match their records; most were not opened.

## 7. Methods

Calibration on mica and a rigid control are sound. Gaps: origin and force-scale uncertainty, processing detail, replication, data deposition. The comparison with theory stops at the linear limit; the full solution (table in the methods file) is F_EHA/|F0| = 0.14, 0.44, 0.72 at kappa_n = 0.1, 1, 10, close to the data.

## 8. What would settle the open questions

1. (Resolves the Major finding) Data divided by eq. (3.6) against d on retraction, or a cycle solution on Fig. 4b.
2. Retraction maxima at further speeds and moduli against cycle solutions, to test the memory explanation.
3. The full constant-speed solution on Fig. 5, with data beyond kappa_n = 10.
4. k_c calibration data and an error budget including the origin.
5. Replicate counts and deposited force curves.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: less repulsion, more attraction | established |
| D-01: agreement with weak theory, approach | established |
| D-02: agreement with weak theory, retraction | narrower form only: order of magnitude near the maximum |
| D-03: slower rise on approach | established |
| D-04: maximum on retraction | established |
| E-01: range covered | established |
| E-02: master curve | established |
| E-03: collapse beyond weak deformation | established |
| E-04: linear at small softness | established |
| E-05: plateau at large softness | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Young's moduli of the three gels | 1 | Supported | none | Medium |
| A-02 | spring constant of the second probe | 1 | Cannot Evaluate | Minor | Medium |
| A-03 | distance origin from far-field alignment | 1 | Partially Supported | Minor | High |
| A-04 | mica follows the Taylor law | 1 | Supported | none | High |
| B-01 | sign and symmetry of the elastic correction | 1 | Supported | none | High |
| B-02 | equation (3.2) | 1 | Supported | none | High |
| B-03 | F_EHA/|F0| = 2.2235 kappa_n | 1 | Supported | none | High |
| B-04 | kappa_n as deformation over gap | 1 | Supported | none | High |
| B-05 | what Kaveh et al. observed | 1 | Supported | none | Medium |
| B-06 | what Wang et al. showed | 1 | Supported | none | High |
| B-07 | range of validity "less clear" | 2 | Partially Supported | Minor | Medium |
| C-01 | elasticity reduces repulsion and enhances attraction | 1 | Supported | none | High |
| C-02 | larger reduction at 2 Hz | 1 | Supported | none | High |
| C-03 | plateau of gamma on retraction at small d | 1 | Supported | none | High |
| C-04 | ordering of the two gels reverses | 1 | Supported | none | High |
| D-01 | agreement with weak-deformation theory on approach | 2 | Supported | none | High |
| D-02 | agreement with weak-deformation theory on retraction | 2 | Partially Supported | Major | Medium |
| D-03 | slower increase than predicted on approach | 1 | Supported | none | High |
| D-04 | maximum on retraction | 1 | Supported | none | High |
| D-05 | F_EHA can become negative | 1 | Supported | none | Medium |
| D-06 | acceleration term small at large separations | 1 | Supported | none | Medium |
| E-01 | range of modulus and speed | 1 | Supported | none | High |
| E-02 | single master curve | 2 | Supported | none | High |
| E-03 | collapse beyond weak deformation | 2 | Supported | none | High |
| E-04 | nearly linear at small softness | 1 | Supported | none | Medium |
| E-05 | plateau at large softness | 2 | Supported | none | High |
| E-06 | kappa_n accounts for speed and stiffness | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Bertin et al. 2022 | full_text | confirmed |
| C-002 | Zhang et al. 2022 | full_text | confirmed |
| C-003 | Kaveh et al. 2014 | abstract | confirmed |
| C-004 | Wang et al. 2015 | full_text | confirmed |
| C-010 | Davis et al. 1986 | abstract | confirmed |
| C-011 | Vinogradova & Yakubov 2003 (checklist benchmark only) | metadata | unverified |
| C-012 | Craig & Neto 2001 | abstract | confirmed |

## Appendix C: Limits of this review

- Kaveh et al., Davis et al. and Craig & Neto were read only as abstracts; Bertin, Zhang and Wang as arXiv versions.
- Other references were checked for existence only; Bertin 2025, Rizzo 2026, Shao 2023, Liu 2022, Wu 2023 and Leroy 2012 were not assessed for content.
- Raw data are not available; values were read from vector figures.
- The reviewer's simulations assume a thick, linearly elastic, incompressible substrate, constant stage speed with sharp reversal, and turnaround depths read from the 1 Hz curves. They are not part of the paper. A second solver written in Phase 7 reproduced the constant-speed table and the cycle maxima (heights within about 5 % of the first); neither has been checked by a person.
