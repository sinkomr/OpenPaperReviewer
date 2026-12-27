# Review of "Tuning Charge Density Wave transitions through lattice strain in NbSe3"

| | |
|---|---|
| Paper | arXiv:2609.09375, v1 |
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

The paper pulls one NbSe3 flake on a polyimide cross along b or c, measures lattice parameters at 300 K and resistance down to low temperature, and reports unusual Poisson ratios, a fivefold elastic anisotropy, linear coupling of the two CDW temperatures to b and c/a, and a non-BCS link between resistance increments and Tc. The transport observation stands: both transitions fall under b load and rise under c load, the lower one by more than 10 %. The interpretive results do not stand as written. The most important reason is that the c-load lattice changes carry no uncertainty on the derived ratios and depend on angles known only to 0.1°, and the structure–Tc plots pair fitted room-temperature values with Tc, which makes them straight by construction.

**In plain language.** The researchers stretched a very thin crystal and watched two electronic ordering temperatures move. That movement is clearly seen. The claims that the crystal deforms in a very unusual way, and about why the temperatures move, need more evidence than the paper gives.

## 2. What the paper establishes

- B-03, B-04, B-05: opposite, monotonic shifts of both transitions for b and c loading; Tc2 up by more than 10 % at 20 N along c; a single slope for Tc1 and two for Tc2. These are visible directly in the R(T) curves, and the c-axis behaviour is the paper's most useful new result.
- A-03: the b-load strains (b about +0.75 %, a about −0.15 %) agree between the fitted parameters and an independent reading of the diffraction peak shifts.
- E-04: the literature stress slope is quoted correctly.

## 3. Main problems

### 3.1 Critical

#### I-1: Unusual Poisson ratios and fivefold anisotropy (A-05, A-06)

No uncertainty is given for νca, νcb or Ec/Eb. In a calculation from the monoclinic d-spacing, b and c are only weakly fixed by the peak magnitudes, and a γ error of 0.1° is equivalent to about 0.5 % in b, against a claimed change of 0.75 %. In Fig. 3 the peaks hardly move under c load. With the fitted angle drifts of Fig. 4 the remaining mismatch is modest (0.015–0.025°, a 2–3σ tension in the implied b strain, about −0.4 % against −0.75 %, on this review's reading of the rendered figure); with constant angles, as the text assumes, the quoted a change disagrees clearly. Separately, the paper's own relations give Ec/Eb = 1.67 σc/σb, so the value 5 needs a threefold difference in unmeasured stresses. A flake bonded to a substrate is also not under free uniaxial stress. Large ratios are not forbidden in anisotropic solids [C-005]. Resolution: better-conditioned reflections, covariances, load cycling, a stress calibration.

#### I-2: Specific coupling to b and c/a (C-02)

The choice of b and c/a rests on matching the shape against load. The two-slope form of c/a is about 1σ on a refit of the digitised Fig. 4 points, and with two loading paths no parameter is varied independently. Resolution: biaxial loading that separates b from c/a.

#### I-3: Gap behaviour and mechanism (D-03, D-04)

α is assumed to measure the gap, which the paper also says it may not. The BCS statement is conditional on α ∝ Δ in the text (p.7) but not in the conclusion; the cited model ties the increment to electron velocity, not to lost states [C-003]. α2 does fall as Tc2 rises, which matters only if that proportionality holds. For CDW1 the BCS expectation is a change of about 0.02 in α1, well inside the ±0.07 bars. No curvature or nesting quantity is measured or shown under strain; the abstract words this as a suggestion, the conclusion does not. Resolution: a direct gap and Fermi-surface measurement under strain.

### 3.2 Major

#### I-4: Fig. 8 linear coupling (C-01)

The lattice values in Fig. 8 lie on the fitted lines of Fig. 4 at loads where lattice data were not taken. Plotting them against a load-linear Tc gives straight lines regardless of physics. What holds is that both vary monotonically with load. The lattice data are also at 300 K.

#### I-5: Agreement with the literature (E-01)

Literature force axes are rescaled so Tc1 slopes coincide. On a strain basis, direct measurement gives 10 K/% [C-002] against about 5–6 K/% here. For c-axis Tc2 the only earlier data differ by an order of magnitude; one of the two reasons offered (α2 two to three times too small there) is contradicted by the paper's Fig. 9d. Resolution: comparison on a measured strain axis.

#### I-6: Transport analysis premise (D-01)

The cited theory [C-003] has scattering time and density of states both changing and cancelling, not staying fixed; a single increment then does not measure carrier loss. Resolution: an analysis that keeps τ, or an independent measurement of carrier density.

#### I-7: Theory not shown (C-03, C-04)

The sign argument for Tc1 depends on supplementary material that is not available, and the DFT and Lindhard calculations are not shown.

## 4. Minor and cosmetic points

- A-01: peaks broaden by about 7–23 % under c load, contrary to "no change in width".
- A-02: shear is bounded only to about 0.1°.
- A-04: 300 K lattice data do not fix the strain at Tc.
- A-07: ratios above one are not exclusive to foams in principle.
- B-06: Fig. 9d shows α2 of Ref. [24] overlapping this work, not two to three times smaller; the other explanation offered (strain transfer) remains.
- B-07: Fig. 5 gives α2 ≈ 0.72 for the pristine state, Fig. 7d 0.57; digitised Fig. 6 curves agree with Fig. 5. The trend under c load is the same either way.
- D-02: one increment cannot separate carrier loss, mass and scattering; the paper words its reading as a possibility.
- B-01: RRR uses a 4.2 K value that is not shown.
- B-02: Figs. 7a,b and 8a,d sit about 1.5 K above Figs. 5, 6 and 8c.
- E-02: 5.3 % maximum b strain conflicts with about 3 % from the data's source.
- E-03: the domes or maxima in the source abstracts are superconducting.
- Wording and labels: panel references ("Fig.7 a)" for Tc2; "Fig.9 b" for Tc1); "Young's modulus νcb" in the conclusion should be Poisson's coefficient; "TaSe3" in Ref. [9]; Fig. 10 mentions two samples.

## 6. References

[9] supports the slope quoted. [11] supports linearity and the fermiology change but not the strain scale implied by Fig. 9. [32] does not support the statement attributed to it (preprint read). [13] supports the device description. [3] supports CDW suppression, not a CDW dome. [24] and [26] could not be judged: abstract and record only.

## 7. Methods

The transport measurement is clear and the b-load XRD is consistent. Gaps: conditioning of the lattice refinement; no unloading or low-temperature strain check; unstated background fits and inconsistent values between figures; fitted-value correlation plots and rescaled literature axes; one sample, no data statement, absent supplement.

## 8. What would settle the open questions

1. c-load XRD on reflections sensitive to b and c, with covariances and load cycling (smallest set for I-1, together with 2).
2. Stress or strain calibration of both loadings, at Tc.
3. Lattice and transport at the same loads, with biaxial paths that separate b from c/a (I-2).
4. Gap and Fermi-surface measurement under strain (I-3).
5. A table of Tc, α and fit ranges; the supplement and calculations.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-05: unusual Poisson ratios | not established |
| A-06: Ec ≈ 5 Eb | not established |
| B-03: signs of Tc shifts | established |
| B-04: Tc2 up more than 10 % | established |
| C-01: linear structure–Tc coupling | established in part |
| C-02: coupling specifically to b and c/a | not established |
| D-03: non-BCS α–Tc link | not established |
| D-04: band-curvature mechanism | not established |
| E-01: agreement with literature | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | widths unchanged | 1 | Partially Supported | Minor | Medium |
| A-02 | shear negligible | 1 | Partially Supported | Minor | High |
| A-03 | b-load strain signs | 1 | Supported | none | High |
| A-04 | 300 K data suffice | 2 | Partially Supported | Minor | Medium |
| A-05 | νca < 0, νcb > 1 | 3 | Unsupported | Critical | Medium |
| A-06 | Ec = 5 Eb | 3 | Unsupported | Critical | Medium |
| A-07 | only foams exceed one | 1 | Unsupported | Minor | Medium |
| B-01 | RRR = 100 | 1 | Cannot Evaluate | Minor | High |
| B-02 | Tc from minima | 1 | Partially Supported | Minor | High |
| B-03 | signs of Tc shifts | 2 | Supported | none | High |
| B-04 | Tc2 up > 10 % | 2 | Supported | none | High |
| B-05 | one slope vs two | 2 | Supported | none | High |
| B-06 | Ref. 24 α2 too small | 2 | Contradicted | Minor | High |
| B-07 | α ranges | 1 | Partially Supported | Minor | High |
| C-01 | linear coupling | 2 | Partially Supported | Major | Medium |
| C-02 | b and c/a specifically | 2 | Unsupported | Critical | Medium |
| C-03 | Tc1 sign from χ | 2 | Cannot Evaluate | Major | Medium |
| C-04 | DFT support | 2 | Cannot Evaluate | Major | High |
| D-01 | ne,F, τ unchanged | 2 | Contradicted | Major | Medium |
| D-02 | α2 and Δn | 2 | Unsupported | Minor | Medium |
| D-03 | non-BCS | 3 | Unsupported | Critical | High |
| D-04 | band curvature | 2 | Unsupported | Critical | Medium |
| E-01 | in line with literature | 1 | Partially Supported | Major | High |
| E-02 | 5.3 % strain | 2 | Contradicted | Minor | Medium |
| E-03 | pressure domes | 1 | Partially Supported | Minor | Medium |
| E-04 | stress slope | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lear et al. 1984 | abstract | confirmed |
| C-002 | Kuh et al. 1998 | full_text | confirmed |
| C-003 | Tsvetkova et al. 2024 (arXiv; journal 2025) | full_text | corrected |
| C-004 | Gallo–Frantz et al. 2024 | full_text | corrected |
| C-005 | Ting and Chen 2005 | abstract | confirmed |
| C-006 | Núñez Regueiro et al. 1992 | abstract | confirmed |
| C-007 | Ido et al. 1990 | abstract | confirmed |
| C-008 | Kowada et al. 2007 | abstract | confirmed |
| C-010 | Lee and Lakes 1997 | metadata | unverified |

## Appendix C: Limits of this review

- The supplementary material and calculations referred to were not available.
- Values from figures were digitised from rendered pages; Fig. 3 peak positions have about ±0.01° reading uncertainty and are projections of 3D data.
- Refs. [9], [3], [30], [24] and Ting and Chen were read as abstracts; the erratum to Ref. [11] and the full journal version of Ref. [32] (abstract only) were not read; Ref. [26] was not opened.
- Remarks on the usual b⁻² hopping scaling are recollection and support no negative verdict.
- References without identifiers in the paper were not record-checked.
