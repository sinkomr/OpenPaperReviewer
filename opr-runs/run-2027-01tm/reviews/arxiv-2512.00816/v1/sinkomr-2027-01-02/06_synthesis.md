# Review of "Helical Edge Transport in the ν = 0 Quantum Hall Ferromagnetic State of an Organic Dirac Fermion System"

| | |
|---|---|
| Paper | arXiv:2512.00816v1 |
| Notices on the paper | none on the arXiv page or DOI record; publisher page not checked |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial (only reference [1], on which nothing rests, was not opened) |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that high-field interlayer resistance in α-(ET)2I3 saturates, depends on field direction, persists to 31 T, and that in-plane resistance has an angular minimum in a bar but not in a Corbino sample. These observations largely stand. The conclusion that they confirm a ν = 0 quantum Hall ferromagnet with helical edge transport is established only in the weaker form that this is a candidate explanation. The most important reason: in the two-size comparison the saturated resistances are equal within about 5%, so they follow neither the cross-section (bulk) nor the perimeter (surface). No finding is rated Critical; the headline claims survive in narrower form.

**In plain language.** The authors look for electric current running along the sides of a layered crystal in a strong magnetic field. Their measurements show that something besides the crystal's interior limits the resistance. They do not yet show that it is the sides, or that the current is of the special spin-sorted kind proposed.

## 2. What the paper establishes

- The interlayer magnetoresistance falls, rises steeply, then rises slowly (B-01, B-02), up to 31 T (D-01, D-02, D-03).
- Between two pieces of one crystal, RzzS differs by a factor of about 3 at saturation (B-03, B-05). Uniform bulk conduction does not explain that.
- The resistance rises with field at most angles (C-01), more slowly over a broad window around the dashed direction (C-02).
- A bar sample has a sharp in-plane minimum near 22° that a Corbino sample lacks (E-01, E-02, E-03, E-07). Using a Corbino control, and cutting paired samples from one crystal, are sound design choices.
- The surface-tunneling model predicts a resonance for field parallel to a face (A-05), and the 3D crossover background is fairly reported (F-01, A-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The size dependence does not show surface conduction (B-06, G-01, G-02)

From Fig. 2b, Rzz = RzzS/S is 16.7 and 16.1 kΩ at 1.0 K and 13.2 and 13.8 kΩ at 1.7 K for samples #1 and #2 (13 T, ±3%). Conduction along the faces at equal thickness would make sample #2 about 1.67 times more resistive (L1/L2 = 1.89/1.13), giving an RzzS ratio of 1.94, not the observed 3.1 to 3.4. The cited model has surface conductance proportional to edge length [C-003]. The authors' earlier preprint says the scaling is not clearly seen and suggests jagged faces [C-004]; the present paper does not say so. Rough faces, local paths through defects, or a bulk level crossing [C-002] are not excluded. The headline "confirmation" therefore rests on compatibility: no measurement is specific to helical edges. Resolution: perimeter scaling over several crystals, and non-local or fixed-Bz Zeeman-dependence tests.

#### I-2: The resonance angle is not tied to a measured side surface (C-03, C-05)

No face orientation is reported, so "along the side surface" is inferred from the feature it is meant to explain. The dip is about 20% in resistance (3700 Ω at 0°, 2900 Ω near 15-22°, 9.8 T, ±150 Ω), and the window of slow field rise is broad, 0° included. Resolution: measured face angles, line cuts, two azimuths.

#### I-3: The bar and Corbino samples are not a clean control (E-04, G-03)

At ±90° there is no quantum Hall state, yet at 10 T the bar reads about 20 h/e² or less and the Corbino about 120 h/e². At 2 T they also differ by a factor of 4 or more. Near −45° the bar is no more conducting than the Corbino. Geometric factors are not given. The 20° minimum in the bar is real, but its assignment to edge channels is untested. Resolution: conversion formula, agreement of the two geometries where edges are absent, non-local measurement.

#### I-4: The high-field argument does not follow from the cited theory (D-04, D-05)

In [3] the valley anisotropies grow with the perpendicular field just as the Zeeman energy does; it is tilting that favours the ferromagnet [C-001], and at laboratory fields it says the field magnitude does not induce the transition. Persistence of a slow rise to 31 T is also expected of other weakly field-dependent channels, including the one proposed in [4] [C-002]. Resolution: tilted-field study at fixed Bz, or drop the argument.

#### I-5: The exclusion of the chiral magnetic effect rests on the wrong ground (F-05)

In the Fig. 5a geometry B is perpendicular to the current at every angle, so a longitudinal anomaly is not expected; that is a better reason than the Corbino comparison. The interlayer data, where B has a component along the current, are not tested. Resolution: restrict the statement to the in-plane dip and give the geometric reason.

## 4. Minor and cosmetic points

- A-02: the condition for the ferromagnet is spin splitting versus broadening and valley splitting, not the Landau-level spacing.
- A-03: helical edge transport in graphene's ν = 0 state has been reported [C-006; C-007].
- A-04: "our previous theoretical work [4]" is an experimental paper that proposes a different cause of the saturation; [5] appears to be meant [C-002; C-003].
- B-04: "nearly coincide" holds only within tens of percent outside a limited range.
- C-04: no simulation for this sample's faces.
- E-05, E-06: a sheet conductance is not the edge conductance; the micrometre relaxation length has no shown calculation.
- E-08: interlayer bypass of edge scattering is offered as a suggestion, without a model or test.
- E-09: Corbino temperature dependence is asserted, not shown.
- F-02: the cited prediction is a type-II Dirac, not Weyl, semimetal [C-010].
- F-03: [10] gives a critical angle about the tilt direction, not a window about the stacking axis; [9] gives a narrow window about the tunneling direction [C-011; C-010].
- F-04: "negative longitudinal MR" applies to the interlayer data, not to the Fig. 5a dip, where B is perpendicular to the current.

## 6. References

[5], [2], [7] and [8] support their use. [6] and [4] support it in part: [6] carries a caveat on perimeter scaling that is omitted, and [4] does not contain the interpretation attributed to it. [9] supports it in part (Dirac, not Weyl), and so does [10] (an angle about the tilt direction, not about the stacking axis). [3] does not support the high-field statement attached to it. [1] was not opened; no finding rests on it.

## 7. Methods

Size scaling uses one pair of crystals and no perimeter test. The angle map has no line cuts, interpolation description or face orientation. The Corbino control is a good idea whose normalization is not shown. The high-field data are sound as a record of persistence. No uncertainties, sample counts or data statement are given.

## 8. What would settle the open questions

1. Perimeter scaling over several crystals of equal thickness and well-defined faces.
2. Non-local transport, or Zeeman variation at fixed Bz.
3. Bar and Corbino comparison with stated geometric factors that agree where edges are absent.
4. Measured face angles against resonance angles on two azimuths.
5. Corbino temperature dependence and the relaxation-length calculation.

There are no Critical findings; items 1 to 3 would resolve the main Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-05: Saturated values do not scale with area | established |
| B-06: Saturation assigned to helical edge conduction | established in part |
| C-02: Saturation along the dashed line | established |
| C-03: Direction identified with the side surface | established in part |
| E-02: No such minimum in the Corbino sample | established |
| E-04: Geometry difference as evidence for edge transport | established in part |
| F-05: Chiral magnetic effect ruled out | established in part |
| G-01: Results consistent with helical edge transport | established in part |
| G-02: Experimental confirmation of the QHF | established in part |
| G-03: In-plane transport dominated by helical edges | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Dirac system under pressure | 1: established material property | Supported | none | Medium |
| A-02 | QHF has helical edge states | 1 | Partially Supported | Minor | Medium |
| A-03 | Graphene QHF said to be unrealized | 2 | Contradicted | Minor | High |
| A-04 | Reference [4] described as the authors' theory | 1 | Contradicted | Minor | High |
| A-05 | Resonance predicted when B is parallel to the side surface | 2 | Supported | none | High |
| B-01 | Shape of the interlayer MR | 1 | Supported | none | High |
| B-02 | Attribution to degeneracy and Zeeman splitting | 1 | Supported | none | Medium |
| B-03 | Two samples of equal thickness | 1 | Supported | none | High |
| B-04 | Curves coincide below saturation | 1 | Partially Supported | Minor | High |
| B-05 | Saturated values do not scale with area | 2 | Supported | none | High |
| B-06 | Saturation assigned to helical edge conduction | 3 | Partially Supported | Major | High |
| C-01 | MR rises with field at most angles | 1 | Supported | none | High |
| C-02 | Saturation along the dashed line | 2 | Supported | none | Medium |
| C-03 | Direction identified with the side surface | 2 | Partially Supported | Major | High |
| C-04 | Agreement with the simulation | 2 | Partially Supported | Minor | Medium |
| C-05 | Dip explained by edge transport | 3 | Partially Supported | Major | Medium |
| D-01 | Measurement to 31 T | 1 | Supported | none | High |
| D-02 | Saturation persists to 31 T | 2 | Supported | none | High |
| D-03 | Zeeman energy scale | 1 | Supported | none | High |
| D-04 | Theory that high field favours the QHF | 2 | Contradicted | Major | High |
| D-05 | Persistence taken to indicate the QHF | 3 | Unsupported | Major | High |
| E-01 | Local minimum in the bar sample | 2 | Supported | none | High |
| E-02 | No such minimum in the Corbino sample | 2 | Supported | none | High |
| E-03 | No edge channel links Corbino electrodes | 1 | Supported | none | High |
| E-04 | Geometry difference as evidence for edge transport | 3 | Partially Supported | Major | Medium |
| E-05 | Small conductance taken as diffusive spin-flip transport | 2 | Partially Supported | Minor | Medium |
| E-06 | Spin relaxation length | 2 | Unsupported | Minor | High |
| E-07 | In-plane saturation at the minimum angle | 2 | Supported | none | High |
| E-08 | Minimum assigned to resonant interlayer tunneling | 3 | Unsupported | Minor | Medium |
| E-09 | Corbino resistance is thermally activated | 1 | Unsupported | Minor | High |
| F-01 | Dimensional crossover reported, state not identified | 2 | Supported | none | High |
| F-02 | Type-II Weyl prediction | 2 | Partially Supported | Minor | High |
| F-03 | Narrow angular range for the chiral magnetic effect | 2 | Partially Supported | Minor | High |
| F-04 | Chiral magnetic effect would give the dip | 2 | Partially Supported | Minor | Medium |
| F-05 | Chiral magnetic effect ruled out | 2 | Partially Supported | Major | High |
| G-01 | Results consistent with helical edge transport | 3 | Partially Supported | Major | Medium |
| G-02 | Experimental confirmation of the QHF | 3 | Partially Supported | Major | Medium |
| G-03 | In-plane transport dominated by helical edges | 3 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kharitonov 2012 | full_text | confirmed |
| C-002 | Tajima et al. 2010 | full_text | confirmed |
| C-003 | Osada 2015 | full_text | confirmed |
| C-004 | Sato et al. 2019 | full_text | confirmed |
| C-005 | Abanin et al. 2007 | full_text | confirmed |
| C-006 | Young et al. 2014 | full_text | confirmed |
| C-007 | Veyrat et al. 2020 | full_text | confirmed |
| C-008 | Tajima et al. 2023 | full_text | confirmed |
| C-009 | Osada 2024 | full_text | confirmed |
| C-010 | Morinari 2020 | full_text | confirmed |
| C-011 | Yu et al. 2016 | full_text | corrected |
| C-012 | Morinari 2024 | full_text | confirmed |
| C-013 | Osada 2025 | full_text | confirmed |
| C-014 | Kajita et al. 2014 | metadata | unverified |

## Appendix C: Limits of this review

- Values from figures were read from low-resolution rasters. Figs. 2 and 3 were read from the same figures in arXiv:1909.07006. Readings carry the stated uncertainties.
- The publisher version (JJAP Conf. Proc.) was not opened: the host was not reachable. Differences from arXiv v1 were not checked.
- All sources except [6] were read as arXiv versions. [1] was not opened.
- No raw data are available.
