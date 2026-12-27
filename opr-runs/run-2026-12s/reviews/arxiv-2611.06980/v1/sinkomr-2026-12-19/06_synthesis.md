# Review of "Energy-Based Anisotropic Hysteresis Modeling for Permanent Magnets"

| | |
|---|---|
| Paper | arXiv:2611.06980, version v1 (4 Nov 2026) |
| Notices on the paper | none found (the arXiv abstract page showed no correction or retraction notice on 2026-12-19) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high (Phases 0 to 6). Phase 7 sub-agent: Claude Sonnet 5.5 (claude-sonnet-5-5); effort: none exposed |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification is partial: of the outside sources the review relies on, Prigozhin et al. [16] (opened in full) is confirmed, and one more ([3], at abstract level, for one narrow statement); the other sources the paper cites could not be opened in full and are marked unverified (for several only the abstract was read, and it did not settle the statement). Every statement that rests on an unverified source says so, and there is no Critical finding and no Contradicted verdict. Phase 7 was done by a separate agent; its defence pass lowered all six claims first rated Major, three to Supported and three to Minor (see 07_verification.md, sections 5 and 6).

## 1. Summary

The paper extends the energy-based vector play model by giving each pinning particle an ellipsoidal region, derives an explicit update (Eq. 13) that keeps the reversible field on the line of the irreversible field, adds an angle-dependent anhysteresis function, and fits the model to pulsed-field loops of one NdFeB magnet at seven field inclinations. As worded, its five headline claims are established: the ellipsoid is defined, (13) is the unique update that meets the two requirements the paper states, the anhysteresis has an angular dependence, the fitted model's loops are close to the measured ones up to 30°, and a formulation that is three-dimensional by construction is presented. The algebra of the update is correct, and the direct replacement it argues against (Eq. 8) is clearly wrong in the test shown. What the paper does not show, and a reader should not assume, is that (13) is a good approximation of the energy-based (variational) update for an ellipsoid (the source the paper cites for the direct rule treats the radial rule as a different assumption and contains Eq. 13 as a starting value, and the sentence "the VPM is exact" for unidirectional excitation is not established for a tilted excitation of an ellipsoid); that the agreement with the NdFeB loops says anything about the new ingredients (it is a 14-parameter in-sample fit, with a fitted pinning ratio of 0.91, no isotropic-pinning comparison and no noise level); or that the model works in three dimensions (every demonstration is a fixed-direction excitation in one plane). None of these changes a claim as worded, so none is rated above Minor; they are the first things to test.

**In plain language.** Permanent magnets respond differently to a magnetic field depending on the direction it points. The authors improve a computer model of this behaviour and show that a naive way of adding direction dependence goes wrong while theirs does not. Their model then matches measured curves of a magnet when the field is close to the magnet's preferred axis (up to 30°) and misses them at larger angles. The match is a fitted one, and the tests do not show yet whether the new part of the model is what makes it work, whether it is a good stand-in for the full energy-based model, or whether it can handle fields changing direction in three dimensions.

## 2. What the paper establishes

- The ellipsoidal pinning region is defined as stated (B-01), and the derivation of Eq. (13) is correct: it is the unique rule that places the reversible field on the ellipsoid along the line of the irreversible field, and it reduces to the isotropic rule (B-02, B-11; I re-derived it). "Geometrically consistent" is relative to the vector play model's direction requirement, as the paper says.
- The direct replacement of κ by a matrix (Eq. 8) breaks the direction requirement and gives results that depend on the number of steps; in the test the polarization drifts to the wrong side of the excitation (B-06, B-08; my own simulation reproduces it).
- The anhysteresis function with an angle dependence reproduces the plotted anhysteresis curves from Table I (C-01).
- The fit describes the J–H loops of this magnet at 0°, 15° and 30° with an RMSE of 0.04 to 0.07 T (3–5% of Js), and the paper reports, honestly, that it is a fit and that the model fails above 45° (D-01, C-07, D-02).
- A formulation that is three-dimensional by construction is presented (E-01), and recoil lines of the single-cell model are straight by construction (D-06).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

None. Six claims first rated Major (B-02, B-04, B-05 on the update rule; D-01, D-05 on the comparison with measurement; E-01 on the three-dimensional claim) were lowered in the Phase 7 defence pass, B-02, D-01 and E-01 to Supported and the other three to Minor, because the claims as the paper wrote them are established and what is missing is a caveat or a control the paper does not claim to have; the three clusters are kept below as the Minor findings that matter most.

### 3.3 Minor findings that matter most for how the paper is read

#### I-1: The update (13) is not shown to approximate the energy-based update for an ellipsoid, and "the VPM is exact" is not established for a tilted excitation (B-04, B-05; B-02 Supported)

The paper calls (13) "the geometrically consistent generalization" because it satisfies requirement (ii), that the new reversible field lies on the line through the old one along the irreversible field (Sec. III-A, p. 2), and judges the direct rule (8) by the same requirement ("not physical", p. 3). As written this is established: (ii) is "required by the VPM" (the isotropic update, Eq. 3, satisfies it), Sec. II says that the VPM "is an approximation of the energy-based model", and (13) is the unique rule meeting (i) and (ii) (re-derived). Two things sit around it. First, the source I opened for the numerical scheme, Prigozhin et al. [16], gives for the anisotropic energy-based model a flow rule in which "k ṁ has the direction of k⁻¹h_i", which for an ellipsoid is not along h_irr, and concludes that the radial rule "is not a possible version of the dry friction law ... but a replacement by an alternative assumption", "determining a different direction of the system's evolution in the vectorial case"; its own scheme starts from the direction of k⁻¹(ȟr − h), which gives exactly Eq. (13). The paper does not mention this and does not compare (13) with the variational update, so how good an approximation of the energy-based model (13) is for an ellipsoid is not shown. Second, the sentence "In this case, the VPM is exact, not an approximation of the energy-based model [15]" (p. 2) is cited to an isotropic thesis that I could not open. My calculation, with an illustrative anhysteresis function and not the paper's, finds that the exact variational h_rev leaves the excitation line by 11° for a 20° tilt at ratio 0.1 and by 2° at ratio 0.91 (and by about 1° and 0.1° for the 1° tilt of Figs. 3–5), so for a tilted excitation of an ellipsoid the exactness is not established and probably does not hold; the rule (13) is much closer to the variational result than (8), so the paper's rejection of (8) stands. Neither point changes a claim as worded: the sentence on exactness needs narrowing (exact for isotropic pinning and for excitation along a principal axis), and the paper should say that (13) is an approximation whose accuracy for ellipsoids is untested. The demonstration parameters of Figs. 2–5 are not stated and the time-step independence is shown only for unidirectional excitation (B-09). Would resolve: compare (13), (8) and the variational update on the same ellipsoid for tilted unidirectional and rotating excitation.

#### I-2: The comparison with measurement is a fit and does not isolate the new ingredients (D-05; D-01 Supported)

The abstract says the model "reproduces the measured loops" up to 30°, which is accurate as a statement of representation: Fig. 8 gives an RMSE of 0.039, 0.040 and 0.070 T at 0°, 15° and 30° (3.0%, 3.0% and 5.3% of the easy-axis Js of 1.314 T), and Fig. 7 shows the curves close to the measured ones. Sec. IV says that "The model shows how well it can represent the measured behavior, not how well it can predict conditions it has not encountered before"; the abstract and the Conclusion do not repeat it. Fourteen parameters (twelve for the anhysteresis, two for the pinning) are fitted to seven loops, the interpolated saturation polarization is 1.42 T at 15° against 1.314 T on the easy axis (Table I, n = 0.2000), and no measurement uncertainty or repeat is given to set the RMSE against. The fitted pinning ratio is 0.9127, so the pinning ellipsoid changes the effective pinning by 2.4% between 0° and 30°; no fit with isotropic pinning is shown, so the data say nothing about whether the ellipsoid (or the new update) is needed, and the claim that angle-dependent switching is "incorporated" (D-05) is true of the construction and not shown to matter for these data. The measured loops show a larger and non-monotonic angular dependence than the model: the J = 0 crossing at 90° is about ±0.47 MA/m (±0.05) against ±0.90 MA/m in the model (κy = 903 kA/m), and the steep switching at 60°–90° occurs at |h| of about 1.2–1.9 MA/m against about 0.9–1.0 MA/m in the model (Fig. 7, read at 400–800 dpi); the paper reports the deviation above 45° (Fig. 8, Conclusion). Would resolve: a fit with κx = κy, the measurement noise, and a test on an angle or excitation not used in the fit.

#### I-3: The three-dimensional character is not demonstrated (E-02; E-01 Supported as a formulation)

The conclusion states "A geometrically consistent, three-dimensional anisotropic extension of the VPM was presented". As a formulation this holds: κ is 3 × 3 (Eq. 6) and (13) holds in any dimension. But Fig. 2 and Figs. 3–5 use two components, and all measured and modelled loops are fixed-direction excitations in one plane, for which h_rev, j and h are parallel and the ellipsoid acts as a scalar pinning κ_d(φ). The non-proportional (rotating) excitations for which the pinning shape and the update rule matter are neither measured nor computed for the magnet, and κz = κy is assumed; the expectation that the model "should also be usable" in finite element formulations (E-02) has no test. Would resolve: a rotating or two-component excitation, measured and simulated.

## 4. Minor and cosmetic points

- A-02, A-03, A-05, A-06, A-07, D-07: statements attributed to cited sources could not be checked because the full texts could not be opened (Cannot Evaluate, Minor); the abstracts read in Phase 7 do not settle them.
- A-04: the novelty claim ("no anisotropic EB model has been reported for hard magnetic materials") is hedged and no search is shown; my short title search found no counterexample, which is weak evidence. The ellipsoidal dissipation set for the energy-based model is itself already in [16] (opened); the paper credits [14] for the ellipsoid, and the abstract of [14] (the only part I read) describes an effective-field model for electrical steel without mentioning an ellipsoid.
- A-08: "often computationally expensive" is untestable as written.
- B-03: [16] reports that the explicit rule is less accurate for anisotropy but does not print Eq. (8); its first iterate equals (13), which the paper does not acknowledge.
- B-07, B-09, B-10: the demonstration of (13) rests on one unidirectional case, with unstated parameters (Fig. 4 reaches 1.2 T at about 1 MA/m at 89°, which Table I's hard-axis anhysteresis does not); time-step independence is shown for that case only (for a rotating field at the fitted κ, |h_rev| changes by 5% between 20 and 2500 steps in my calculation); the constancy in Fig. 5 equals Js·sin 1° and checks direction only.
- C-02: Eq. (17) is a geometric (log-convex) interpolation, not a "convex combination" (Cosmetic). C-03: four exponents are fitted, not "the exponent n".
- C-09: the ratio 0.9127 reflects a fit dominated by 0°–45° loops, not isotropy of the material.
- D-03: the explanation for the deviation above 45° is untested, and alternatives are not considered (monotonic κ_d(φ) cannot follow a switching field that rises beyond 45°; j is taken parallel to h_rev; field corrections).
- Wording: "above 45°" for deviations that are already 0.113 T at 45°; "isotropic materal" (typo); Eq. (8) is described as "not rate independent" where the example shows time-step dependence; reference [17] has no volume or pages and gives 2025, the online-first year, where its print record (vol. 62(7), 2026) says 2026; [13] lacks the book title.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

- [16] Prigozhin et al.: opened in full. Supports in part: it reports that the explicit rule is less accurate for anisotropic pinning, and it contains the anisotropic variational model, the ellipsoidal set and (13) as a starting value, none of which the paper discusses (ref_16.md).
- [15] Jacques (thesis): could not be opened (host refused); no identifier. [14] Chen et al., [4] Westerberg et al., [10], [12], [1], [2], [5], [17], [18]: abstracts only, and the abstracts do not settle the statements the paper cites them for (for [14] the abstract describes an electrical-steel model and does not mention an ellipsoid); [11], [7], [9]: records only. [3] Ibrayeva and Eriksson: abstract read, and it supports a two-dimensional anisotropic Alnico model. Statements that rest on the unconfirmed sources are marked unverified (ref_15.md, ref_14.md, ref_04.md, citations.json).
- Record checks on 16 references with an identifier (14 in the paper's list, plus [8] and [13] found by a title search in Phase 7): 15 match; [17] differs in the year only (2025 online-first against 2026 print); [3], whose lookup failed with HTTP 429 in Phase 1, matches. [15], [6] and the IEC standard have no identifier. No correction or retraction notice was returned for any of them.

## 7. Methods

- Measurement and sample: not described (no grade, shape, size, temperature, pulse length, field correction, calibration or uncertainty), so the data cannot be assessed or reproduced.
- Processing: the anhysteresis extraction by the mean of the branches is consistent with a single-cell model; the loop range and the RMSE definition are missing.
- Fit: 14 parameters for seven loops, no uncertainty or simpler baseline; acknowledged as not a prediction.
- Update rule: algebra and the check against (8) sound; no check against the variational update, only one unidirectional excitation.
- Physical plausibility: different Js on the two axes, Js interpolated to 1.42 T at 15°, hard-axis Js extrapolated from an unsaturated curve.
- Consistency: the numbers recompute (ratio 0.9127; Table I against Fig. 6; Eq. 13 from Eqs. 9–10); minor wording inconsistencies.
- Availability: no statement on data or code.

## 8. What would settle the open questions

Most decisive first; the first three are the smallest set that would settle the points of 3.3.

1. Fit the same loops with κx = κy (and with one Js), report RMSE for both with the measurement noise, and test the fit on an angle or excitation not used (I-2).
2. Compare (13), (8) and the variational update of [16] on the same ellipsoid for tilted unidirectional and rotating excitation, at ratio 0.91 and 0.1, with the parameters of Figs. 2–5 stated (I-1).
3. Measure and simulate a rotating or two-component excitation on the magnet, or at least a 3D simulation with distinct semi-axes (I-3).
4. Report the sample, the pulse length, the field correction and the repeatability, and tabulate the coercive and switching fields by angle with the model values.
5. Read [15], [14], [4] and check the statements cited to them.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: the pinning region is replaced by an ellipsoid | established |
| B-02: (13) is the geometrically consistent generalization | established as worded (geometric, relative to the VPM requirement); its accuracy as an approximation of the energy-based update is not shown (I-1) |
| C-01: the anhysteresis is given an angular dependency | established |
| D-01: the model reproduces the measured loops up to 30° | established as a statement of representation (an in-sample fit; I-2) |
| E-01: a geometrically consistent three-dimensional extension was presented | established as a formulation; no three-dimensional or rotating case is shown (I-3) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Derived from an energy balance, the EB model is… | 1 | Supported | none | Medium |
| A-02 | Its constitutive law leads to well-posed FE formulations that… | 1 | Cannot Evaluate | Minor | Low |
| A-03 | Although anisotropic extensions of the EB model exist [11],… | 1 | Cannot Evaluate | Minor | Low |
| A-04 | To the best of the authors’ knowledge, no anisotropic… | 2 | Partially Supported | Minor | Low |
| A-05 | Most of these nonlinear models, however, are scalar along… | 1 | Cannot Evaluate | Minor | Low |
| A-06 | Even the most comprehensive anisotropic nonlinear models developed for… | 1 | Cannot Evaluate | Minor | Low |
| A-07 | Both Preisach-type and Jiles–Atherton-based approaches have been applied to… | 1 | Cannot Evaluate | Minor | Low |
| A-08 | These approaches are often computationally expensive. | 1 | Unsupported | Minor | Medium |
| A-09 | Capturing these effects consistently requires a 3D vector description. | 1 | Supported | none | Medium |
| B-01 | This work extends the energy-based vector play model to… | 2 | Supported | none | High |
| B-02 | For anisotropic materials, only (13) satisfies both the boundary… | 2 | Supported | none | Medium |
| B-03 | By just replacing κ by κ in (3), as… | 1 | Partially Supported | Minor | Medium |
| B-04 | (ii) hrev,new lies on the line defined by h… | 2 | Partially Supported | Minor | Medium |
| B-05 | In this case, the VPM is exact, not an… | 2 | Unsupported | Minor | Medium |
| B-06 | The misalignment introduces an error that accumulates with every… | 1 | Supported | none | Medium |
| B-07 | Only the proposed formula yields a unidirectional locus. The… | 2 | Partially Supported | Minor | Medium |
| B-08 | Furthermore, the direct update formula (8) depends on the… | 1 | Supported | none | Medium |
| B-09 | In contrast, the results of the proposed update formula… | 2 | Partially Supported | Minor | Medium |
| B-10 | The proposed update (13) thus remains consistent for all… | 2 | Partially Supported | Minor | Medium |
| B-11 | For isotropic materials, κ = κI, both formulas reduce… | 1 | Supported | none | High |
| C-01 | The anhysteretic part of the model is also given… | 1 | Supported | none | High |
| C-02 | each anhysteresis parameter p ∈ {Js , a, b,… | 1 | Partially Supported | Cosmetic | High |
| C-03 | The only additional fitting parameter is the exponent n… | 1 | Partially Supported | Minor | High |
| C-04 | The proposed model is fitted to pulsed-field measurements of… | 1 | Supported | none | Medium |
| C-05 | A single pinning cell is used because the measurements… | 1 | Supported | none | High |
| C-06 | J meas is the anhysteresis extracted from the measured… | 1 | Supported | none | Medium |
| C-07 | The model shows how well it can represent the… | 1 | Supported | none | High |
| C-08 | It can be observed that the ratio κhard /κeasy… | 1 | Supported | none | High |
| C-09 | is near 1 (isotropic materal), because the coercivity is… | 1 | Partially Supported | Minor | Medium |
| D-01 | The model is compared to measurements taken from an… | 2 | Supported | none | Medium |
| D-02 | For angles above 45◦ , however, it deviates from… | 1 | Supported | none | High |
| D-03 | A possible explanation is that the model does not… | 1 | Unsupported | Minor | Medium |
| D-04 | These J–H deviations are less visible when the loops… | 1 | Supported | none | High |
| D-05 | Uniaxial anisotropy and angle-dependent switching are incorporated via the… | 2 | Partially Supported | Minor | Medium |
| D-06 | Recoil lines are obtained inherently from the single-cell model | 1 | Supported | none | High |
| D-07 | whereas many existing PM models must switch between a… | 1 | Cannot Evaluate | Minor | Low |
| E-01 | A geometrically consistent, three-dimensional anisotropic extension of the VPM… | 2 | Supported | none | Medium |
| E-02 | The model is by design three-dimensional, and since the… | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Prigozhin, Sokolovsky, Barrett, Zirka, On the energy-based variational model for vector magnetic hysteresis, IEEE Trans. Magn. 52(12) (2016); arXiv:1605.08748 [16] | full_text | confirmed |
| C-002 | [15] Jacques, thesis, Université de Liège (2018) | none | unverified |
| C-003 | [14] Chen et al., IEEE Trans. Ind. Electron. 71(6) (2024) | abstract | unverified |
| C-004 | [4] Westerberg et al., J. Magn. Magn. Mater. 611, 172597 (2024) | abstract | unverified |
| C-005 | [10] Domenig, Roppert, Kaltenbacher, IEEE Trans. Magn. 60(6) (2024) | abstract | unverified |
| C-006 | [11] Steentjes, Henrotte, Hameyer, J. Magn. Magn. Mater. 425 (2017) | metadata | unverified |
| C-007 | [12] Upadhaya et al., IEEE Trans. Magn. 56(4) (2020) | abstract | unverified |
| C-008 | [1] Ruoho, Dlala, Arkkio, IEEE Trans. Magn. 43(11) (2007) | abstract | unverified |
| C-009 | [2] Mörée, Sjölund, Leijon, IEEE Trans. Magn. 58(11) (2022) | abstract | unverified |
| C-010 | [3] Ibrayeva, Eriksson, IEEE Trans. Magn. 59(9) (2023) | abstract | confirmed |
| C-011 | [5] Mörée, Leijon, Energies 16(9), 3908 (2023) | abstract | unverified |
| C-012 | [7] Bergqvist, Physica B 233(4) (1997) | metadata | unverified |
| C-013 | [9] François-Lavet et al., J. Comput. Appl. Math. 246 (2013) | metadata | unverified |
| C-014 | [17] Sauseng, Roppert, Kaltenbacher, IEEE Trans. Magn. (2025; print 2026) | abstract | unverified |
| C-015 | IEC 60404-5, measurement of magnetic properties of hard magnetic materials (named as a benchmark in Phase 1) | none | unverified |
| C-016 | [6] Mayergoyz, Mathematical Models of Hysteresis and their Applications, 2nd ed. (2003) | none | unverified |
| C-017 | [8] Henrotte, Nicolet, Hameyer, COMPEL 25 (2006) | metadata | unverified |
| C-018 | [13] Kaltenbacher, Roppert, book chapter, Springer (2026) | metadata | unverified |
| C-019 | [18] Campbell, Al-Murshid, IEEE Trans. Magn. 18(3) (1982) | abstract | unverified |

## Appendix C: Limits of this review

- The full texts of [15], [14], [4], [10], [11], [12], [1], [2], [3], [5], [7], [9], [17], [18], [6], [8], [13] and the IEC standard could not be opened (the hosts that serve them were refused by the network proxy, or there is no open copy or identifier). For [14], [4], [10], [12], [1], [2], [3], [5], [17] and [18] the abstract was read in Phase 7 (via the OpenAlex record); statements resting on these sources are marked Cannot Evaluate or unverified, except one narrow statement about [3].
- The journal version of [16] was not opened; the arXiv v1 text was read.
- No supplementary material or data were supplied; the measured loops were read from the plots, with the reading uncertainties stated in 00_extraction.md.
- My calculations (update-rule checks, rotating-field and variational comparisons) use illustrative anhysteresis functions and unit choices and are meant to test the logic of the paper's claims, not to replace the comparison the paper should contain; their sensitivity to the anhysteresis is high for the variational comparison (I-1). Phase 7 recomputed them with an independent implementation; the small differences are listed in 07_verification.md.
- A search for earlier work on anisotropic energy-based models of hard magnets was a short title search only.
- This is an AI-assisted draft for a qualified person to check.
