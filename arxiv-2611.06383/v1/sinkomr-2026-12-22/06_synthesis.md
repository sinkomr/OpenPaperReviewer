# Review of "Complex Martensitic Microstructures in Ti76Nb22Al2"

| | |
|---|---|
| Paper | arXiv:2611.06383v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper analyses a Ti76Nb22Al2 microstructure made of 12 habit-plane martensite variants that are not rank-one connected to each other, and shows mathematically that, if γ = 1 and αβ = 1, a zero-energy gradient Young measure on these variants can leave the grain boundary undeformed although no exact deformation can. The mathematics that was checked holds, the excess of junctions between nearly compatible variants is clear, and the hedged claim of an approximate realization stands. The main weakness is that the identity-average prediction is not confirmed in a discriminating way: almost any roughly even mixture of the 12 variants would pass. One grain is analysed, and the lattice-parameter extrapolation the appendix describes does not give the values used (a small effect).

**In plain language.** When this alloy cools, its crystals change shape into 12 possible orientations that do not fit together exactly. The paper's theory shows how a very fine mixture of them could still leave each grain's outline unchanged. The microscope images agree with this in a general way, but the check used cannot tell this specific theory apart from a simply even mixture.

## 2. What the paper establishes

- The 12 variants are pairwise incompatible, the sum identity and nullspace hold, and the near-compatibility angles in Table 2 reproduce (C-01 to C-05).
- Under γ = 1 and αβ = 1: a gradient Young measure with identity average exists, can use 8 variants, and no exact gradient does the same (D-01 to D-05). D-06 follows from a quoted theorem (Müller and Šverák [C-004], not opened in this review).
- In the mapped grain all 66 variant pairs meet, and the two most compatible classes carry 74 % of 5253 junctions, about twice chance (B-01, B-03).
- One grain holds a fine arrangement of the 12 incompatible variants with a near-identity area average, as an approximate realization in the abstract's hedged sense (E-01).
- γ is close to 1 within the measurement accuracy, so untwinned habit planes are expected from crystallographic theory (A-05, E-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The identity-average test does not discriminate (E-03)

Fig. 5 compares the area-weighted average of theoretical gradients with the identity. The value 0.0046 is small against 0.058 for one variant, but this review's estimate from Fig. 3 shows that reassigning the same area fractions at random among the variants gives a median D of 0.0044 to 0.0049. The test therefore mostly shows that the fractions are roughly even: the data are consistent with the prediction, not a confirmation of it over any other even mixture. It uses one surface of one grain and gives no null value or uncertainty. On the same estimate λ1+λ4 is 20 % to 23 % against 10 % to 12 % for λ5+λ7, although eq. (39) predicts equality. The paper says relations (39)-(41) cannot be checked on one slice; its own eqs. (49)-(51) seem to imply they hold for local fractions on almost every slice, a point an expert should check. Would resolve: the 12 area fractions, three-dimensional orientation and strain mapping, several grains, a null distribution for D.

## 4. Minor and cosmetic points

- The stated lattice-parameter extrapolation does not reproduce (A-03, Contradicted). A least-squares line through Table 3 gives α = 0.9697, β = 1.0291, γ = 0.9995 at 408 K, not 0.9712, 1.0296, 1.0003, and no subset of rows gives the stated values; αβγ becomes 0.9974. The differences lie within ±0.003 and the ordering of junction angles is unchanged. The actual fit should be stated.
- The plate-length power law, θ ≈ 2.6, is given with no data or source (B-06). Nothing else rests on it.
- Transformation temperatures are given without method (A-02).
- αβγ = 1.0002 and |γ − 1| < 4e-4 are quoted far more precisely than ±0.003 allows (A-04, A-06).
- Orientation spread is shown for one variant only (A-07); absence of twins is not shown directly (A-08); the dislocation citation could not be checked (A-09).
- Trace agreement is consistency, not an independent gradient measurement (A-10); a smooth boundary is weak evidence of no deformation (A-11).
- Fig. 4 caption: 15 % should be 14 % (B-02).
- "Fractal" is not quantified (B-05); eight-variant regions are not identified (E-06).
- Ref. [8], an in-preparation theory paper, is cited as "the previous study" (B-07).
- "Nearly parallel" describes angles of 15° to 18° (C-06).
- The factors offered for the non-zero D are not sized, and volume change alone explains little of it (E-05).
- θc is never given (E-08); colony formation rests on a source not opened (E-09).
- p. 13 says Figure 4 where Fig. 5 is meant; Sec. 6.4 names Zn45A30Cu25 where Au is meant; eq. (2) has "1=1" as a lower limit.

## 6. References

[18] supports the moving-mask statement. [25] was read as an abstract only: it reports incompatibility-governed morphology in a β-Ti alloy but says nothing there about dislocations. [26] could not be opened.

## 7. Methods

The variant map and junction statistics are informative, and the proofs checked are sound with their idealizations stated. Gaps: EBSD settings, junction definition, area fractions, number of grains, data availability, and uncertainty propagation.

## 8. What would settle the open questions

1. Release of the variant map data and the 12 area fractions, with a null distribution for D (smallest step for I-1).
2. Maps of further grains or serial sections, and elastic-strain mapping.
3. The lattice-parameter fit and θc.
4. The plate-length data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: approximate experimental realization | established |
| A-05: γ very close to 1 | established |
| E-02: exact austenite-martensite interfaces | established |
| C-02: variants mutually incompatible | established |
| D-01: Young measure with undeformed boundary | established |
| D-02: supported on 8 variants | established |
| D-03: no exact deformation | established |
| E-03: identity average confirmed | established in part |
| B-03: compatible pairs more frequent | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | alloy composition | 1 | Supported | none | Medium |
| A-02 | transformation temperatures | 1 | Unsupported | Minor | Medium |
| A-03 | extrapolation of lattice parameters | 1 | Contradicted | Minor | High |
| A-04 | volume change near one | 2 | Partially Supported | Minor | Medium |
| A-05 | middle eigenvalue close to one | 1 | Supported | none | Medium |
| A-06 | bound on |γ − 1| | 2 | Partially Supported | Minor | High |
| A-07 | orientation spread within variants | 1 | Partially Supported | Minor | Medium |
| A-08 | no internal twins | 2 | Partially Supported | Minor | Medium |
| A-09 | no dislocations (cited) | 2 | Cannot Evaluate | Minor | Low |
| A-10 | plates share gradient 1 + a1⊗n1 | 2 | Partially Supported | Minor | Medium |
| A-11 | grain boundary undeformed | 2 | Partially Supported | Minor | Medium |
| B-01 | all pairs connect | 1 | Supported | none | Medium |
| B-02 | junction percentages | 1 | Partially Supported | Cosmetic | High |
| B-03 | compatible pairs meet more often | 2 | Supported | none | Medium |
| B-04 | plate width and inclination | 1 | Supported | none | Medium |
| B-05 | fractal character | 2 | Unsupported | Minor | Medium |
| B-06 | plate-length power law | 2 | Unsupported | Minor | High |
| B-07 | cited previous study | 1 | Unsupported | Cosmetic | Medium |
| C-01 | twelve rank-one connections | 1 | Supported | none | High |
| C-02 | mutual incompatibility | 1 | Supported | none | High |
| C-03 | sum of the rank-one matrices | 1 | Supported | none | High |
| C-04 | four-dimensional nullspace | 1 | Supported | none | High |
| C-05 | near-compatibility angles | 1 | Supported | none | High |
| C-06 | origin of near compatibility | 1 | Partially Supported | Minor | High |
| D-01 | gradient Young measure with identity average | 2 | Supported | none | High |
| D-02 | support on eight variants | 2 | Supported | none | High |
| D-03 | no exact gradient | 2 | Supported | none | Medium |
| D-04 | TN configurations | 2 | Supported | none | Medium |
| D-05 | no zero-energy state when αβ differs from one | 2 | Supported | none | High |
| D-06 | approximate solutions | 2 | Supported | none | Medium |
| E-01 | experimental realization of incompatible gradients | 3 | Supported | none | Medium |
| E-02 | exact austenite-martensite interfaces | 2 | Supported | none | Medium |
| E-03 | identity average confirmed experimentally | 2 | Partially Supported | Major | Medium |
| E-04 | radius dependence of D | 2 | Supported | none | Medium |
| E-05 | reasons for the residual | 2 | Partially Supported | Minor | Medium |
| E-06 | regions dominated by eight variants | 2 | Unsupported | Minor | Medium |
| E-07 | stress from exact interfaces | 2 | Supported | none | Medium |
| E-08 | consistency with As below θc | 2 | Cannot Evaluate | Minor | High |
| E-09 | colonies of three variants | 2 | Cannot Evaluate | Minor | Low |
| E-10 | moving mask consequence | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Inamura, Hosoda, Miyazaki, Incompatibility and preferred morphology in the self-accommodation microstructure of β-titanium shape memory alloy, Philos. Mag. 93, 618 (2013) | abstract | confirmed |
| C-002 | Inamura, Ii, Tahara, Hosoda, Formation process of the incompatible martensite microstructure in a beta-titanium shape memory alloy, Acta Mater. 124, 351 (2017) | metadata | unverified |
| C-003 | Della Porta, Analysis of a moving mask hypothesis for martensitic transformations, J. Nonlinear Sci. 29, 2341 (2019) | full_text | confirmed |
| C-004 | Müller and Šverák, Convex integration with constraints and applications to phase transitions and partial differential equations, J. Eur. Math. Soc. 1, 393 (1999) | metadata | unverified |
| C-005 | Ball and James, Varying volume fractions of gradient Young measures (in preparation) | none | unverified |
| C-006 | ISO 24173, Microbeam analysis: guidelines for orientation measurement using electron backscatter diffraction | none | unverified |

## Appendix C: Limits of this review

The EBSD data, raw XRD patterns and analysis code were not available. Area fractions used here were estimated from a figure image and depend on the colour-matching threshold. [26], [28], [34], [9] and the EBSD standard were not opened. Non-degenerate TN (Prop. 5.2) and the rigidity proofs were read, not independently derived. No person has checked this review.
