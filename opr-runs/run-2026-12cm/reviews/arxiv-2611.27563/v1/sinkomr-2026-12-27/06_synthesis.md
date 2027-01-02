# Review of "Saddle Buckling of a Multicellular Alga Driven by Differential Growth"

| | |
|---|---|
| Paper | arXiv:2611.27563v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that 16-cell *Gonium pectorale* colonies buckle from flat to saddle-shaped as they grow, that the 12 outer cells grow faster than the 4 inner ones, and that a two-region elastic disk explains the shape and yields a mechanical property of the colony. The observations and the mechanism hold up well: every colony shows excess peripheral growth and a dominant saddle mode, and the model's thresholds and coefficients reproduce exactly in an independent calculation. The main problem is quantitative: the quoted growth mismatch at onset, Δg = 0.065, is not what the paper's own curves show at the onset size (about 0.047); it matches their value at the end of the plotted range. Unless it was measured from an earlier reference that no figure shows, the stiffness ratio and effective thickness built on it need recomputing; they also depend on an arbitrary starting size.

**In plain language.** These small algae really do bend into a saddle shape while their cells grow, and the outer cells growing faster is a convincing reason. The numbers describing how floppy the colony is do not match the paper's own graph at the point where bending starts. The broad conclusion that the colony bends more easily than a solid slab of its thickness survives.

## 2. What the paper establishes

- Flat colonies buckle during growth (A-01), with a continuous onset consistent with a square-root law (B-02, B-04) at a measured size (B-01).
- Peripheral cells grow faster than central ones in all six colonies (A-03).
- The m = 2 saddle mode dominates the 3D shapes of all six colonies (C-01).
- The elastic analysis is correct as a calculation (D-01 to D-05): an independent finite-element solution gives ηc = 9.16, 19.4, 33.7, c3 = 0.630 and Cg = 1.08.
- The amplitude predicted from a separate cohort's growth agrees in scale and trend with the measured one (E-01), and hoop compression from differential growth is the most economical explanation (F-01).

Done well: differences are taken within each colony; growth and shape come from independent cohorts, which makes the amplitude comparison a real test; individual records are shown in the supplement.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The mismatch at onset does not match the figures, and the stiffness values inherit it (A-04, E-03, E-05)

The text gives Δg = 0.065 ± 0.028 at the mean critical size. In Fig. 2(c) the value at the dashed line is about 0.045. The six curves of Fig. S2, recovered from the PDF's vector graphics, give 0.047 ± 0.020 there and 0.065 ± 0.025 at ξ = 0.38, the end of the common range.

![Fig. 2(c): the inset reaches 0.065 only at its right edge](figures/fig2c.png)

*Compare the inset's Δg at the dashed line's ξ ≈ 0.23 with its right end. From Fig. 2(c) of Wang et al., arXiv:2611.27563v1; cropped, otherwise unchanged.*

With the figures' value, Γc is about 2.6 × 10⁻³ instead of 3.5 × 10⁻³, the factor below the homogeneous sheet about 7.4 instead of 5.4 (E-04), and h about 0.36 H instead of 0.42 H. The stated uncertainties also leave out the spread of the onset size: one standard error in Lc moves Γc between about 1.7 and 3.1 × 10⁻³. Both corrected values lie within the quoted between-colony spreads, and the statement that h is well below H survives. The model text names an earlier reference, L0 (I-2); if 0.065 was measured from it, the values may stand, but the figures do not show it. **Resolution:** state the reference used, recompute from per-colony Δg at Lc and propagate Lc, λ and ν.

#### I-2: Growth is referenced to a common size, not to the flat starting state (D-06)

The model text says strains are referenced to the first recorded planar state L0. The analysis (Eq. 2, SM I C) references them to L* ≈ 38 µm, the smallest size shared by all face-on records, while edge-on records show flat colonies down to about half of Lc. Mismatch built up before L* is missing from Δgc, so Γc is tied to an arbitrary origin; the true value could be higher (the size of the effect is unknown). The amplitude comparison, which uses only the slope of Δg, is unaffected. **Resolution:** follow colonies from hatching and measure Δg from that state.

#### I-3: The information about the matrix is an effective property of the whole colony (F-02)

The onset constrains one bending-to-stretching ratio for cells plus matrix. Assigning it to thin intercellular matrix rests on images of other colonies, partly at later stages, and a microtubule analogy. The paper words the mechanism as a possibility in its discussion, but the abstract says the model yields information on the ECM. **Resolution:** map matrix thickness at onset, or perturb the matrix and see the onset move.

## 4. Minor and cosmetic points

- A-02: free-swimming saddles are asserted without images or counts, though they are the check against a holding artefact.
- B-02: β = 0.52 is a fit over the whole record; data within ε ≤ 0.1 give about 0.48 with a spread of 0.13 at fixed onset.
- B-03: the collapse uses one fitted factor per colony, ranging from 0.42 to 1.05.
- D-05 (note): q ≃ |A| takes the deforming disk to reach the colony outline.
- E-02: the fit to the growth curves used for the prediction, and the band in Fig. 3(c), are not defined.
- E-04: factor 5.4 becomes about 7.4; H is never stated.
- F-03: priority could not be checked; Harper 1912 was not reachable.
- F-04, F-05: central daughters are not shown reorienting, and the crowding principle has no mechanical test at division.
- F-06: two routes of control are a property of the model, not yet tested in the organism.
- F-07: the data DOI did not resolve on 2026-12-27.
- Reference [23] has a placeholder URL.

## 6. References

Dervaux & Ben Amar [6] supports the equations and already shows a saddle for excess circumferential growth [C-001]. The microtubule [25], Chlamydomonas [27] and Volvox [28] statements are supported [C-003, C-004, C-005]; the last two from abstracts. Höhn et al. [17] supports its sentence only in part [C-009]. Harper [21] could not be opened [C-002], and the Zenodo record [29] does not resolve [C-006]. Relevant uncited work: a disk with a swelling outer annulus was shown to bend into a saddle by Pezzulla et al., Soft Matter 11, 5812 (2015) [C-007].

## 7. Methods

Shape fits reproduce from the plotted points. Growth is measured consistently within colonies, but the reference state and the quoted onset value need attention. The 3D mode ranking is robust; the frames analysed and any axial refractive-index correction [C-008] are not stated. The model is correct, without sensitivity analysis. Selection of colonies is not described.

## 8. What would settle the open questions

1. A per-colony table of Lc, Δg(Lc), C and Δg slope, from the deposited data (smallest step for I-1).
2. Δg measured from the flat juvenile, with side and face views of the same colonies (I-2).
3. Propagated Γc with sensitivity to λ and ν.
4. Matrix imaging or perturbation at onset, or an independent mechanical measurement (I-3).
5. Shape counts in free-swimming colonies.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: flat-to-buckled without division | established |
| A-03: peripheral cells grow faster | established |
| B-04: continuous square-root onset | established |
| C-01: m = 2 saddle | established |
| E-01: model reproduces the amplitude | established |
| F-01: hoop stress selects the saddle | established |
| E-03: Γc = (3.5 ± 1.5) × 10⁻³ | established in part |
| E-05: h = (0.42 ± 0.10) H | established in part |
| F-02: information on the ECM | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | buckling without division | 1 | Supported | none | Medium |
| A-02 | free-swimming saddles | 1 | Unsupported | Minor | High |
| A-03 | peripheral growth faster | 2 | Supported | none | High |
| A-04 | Δg = 0.065 at Lc | 2 | Contradicted | Major | Medium |
| B-01 | Lc = 46.7 µm | 1 | Supported | none | Medium |
| B-02 | continuous, β = 0.52 | 2 | Supported | none | High |
| B-03 | collapse of data | 1 | Partially Supported | Minor | High |
| B-04 | square-root singularity | 2 | Supported | none | Medium |
| C-01 | m = 2 dominant | 1 | Supported | none | High |
| D-01 | base stresses | 1 | Supported | none | High |
| D-02 | thresholds | 1 | Supported | none | High |
| D-03 | axisymmetric for Δg < 0 | 1 | Supported | none | High |
| D-04 | supercritical pitchfork | 1 | Supported | none | High |
| D-05 | Cg = 1.08 | 1 | Supported | none | High |
| D-06 | strains referenced to L0 | 2 | Contradicted | Major | Medium |
| E-01 | amplitude reproduced | 2 | Supported | none | Medium |
| E-02 | no fitting | 2 | Partially Supported | Minor | High |
| E-03 | Γc value | 2 | Partially Supported | Major | Medium |
| E-04 | factor 5.4 | 2 | Contradicted | Minor | Medium |
| E-05 | h = 0.42 H | 2 | Partially Supported | Major | Medium |
| F-01 | hoop stress selects saddle | 2 | Supported | none | Medium |
| F-02 | ECM information | 2 | Partially Supported | Major | Medium |
| F-03 | not previously quantified | 2 | Cannot Evaluate | Minor | Low |
| F-04 | daughter reorientation | 1 | Partially Supported | Minor | Medium |
| F-05 | common principle | 2 | Unsupported | Minor | Medium |
| F-06 | two routes of control | 2 | Partially Supported | Minor | High |
| F-07 | data openly available | 1 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Dervaux & Ben Amar 2008 | full_text | confirmed |
| C-002 | Harper 1912 | metadata | unverified |
| C-003 | Memet et al. 2018 | full_text | confirmed |
| C-004 | Kubo et al. 2009 | abstract | confirmed |
| C-005 | Ueki & Nishii 2009 | abstract | confirmed |
| C-006 | Zenodo dataset | none | unverified |
| C-007 | Pezzulla et al. 2015 | full_text | confirmed |
| C-008 | Hell et al. 1993 | abstract | confirmed |
| C-009 | Höhn et al. 2015 | full_text | confirmed |
| C-010 | Rodriguez et al. 1994 | metadata | unverified |
| C-011 | Mora & Boudaoud, correction (2025) | metadata | unverified |

## Appendix C: Limits of this review

- Movies 1–3 and the deposited data were not available.
- Harper 1912 was not reachable (host blocked). Rodriguez et al. 1994, the benchmark for one checklist item, was not opened, so that item rests on unverified judgement.
- Dervaux, Memet, Pezzulla and Höhn were read as arXiv preprints.
- Curves and points were recovered from the paper's vector figures, not from raw data. Refits and the finite-element recomputation were run for this review; their scripts are not part of this folder.
- The novelty search was a single web query.
- The correction notice on reference [10] was confirmed as a record only [C-011]; no claim leans on it.
- The finite-element recomputation of the model was not repeated in the verification step.
