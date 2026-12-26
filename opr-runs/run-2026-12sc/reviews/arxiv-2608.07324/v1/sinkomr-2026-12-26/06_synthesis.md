# Review of "Onset of the transitional flux-avalanche regime in bulk NbTi controlled by the thermal boundary conductance"

| | |
|---|---|
| Paper | arXiv:2608.07324v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that adding silver powder to the nonadecane layer under a NbTi disk changes the avalanche threshold field Hth(T) from a steady fall to a non-monotonic curve, and reads this as the onset of a transitional regime set by the thermal boundary conductance h. A clear effect stands: with silver-filled layers, in three mountings, Hth stays near 50 mT to about 6.5 K, while the single pure-layer series falls to about 33 mT, and avalanches broaden with temperature in the two series analysed. A rising stretch of Hth(T) is clear in the 10 wt.% series and much less secure in the 25 wt.% series. The interpretation does not stand as written: h is never measured, the quoted h/hc ≈ 0.1 follows from an assumed density of silver bridges, and the arguments excluding other explanations have gaps, including a monotonicity statement that does not follow from the equations given.

**In plain language.** The authors glued a superconducting disk down with wax, with and without silver powder mixed in, and measured at what magnetic field sudden bursts of flux begin. Silver clearly changes the result. Whether it does so by carrying heat away better has not been measured, so the claim of a new physical regime is still a hypothesis.

## 2. What the paper establishes

- The pure-layer series falls with temperature at −24 mT/K (B-01).
- Silver-filled mountings lie about 1.6 times higher than this paper's pure series at 6.2–6.5 K (about 1.3 against the earlier pure series on the same disk) (B-06), and the 50 wt.% series is flat from 5.0 to 6.3 K, then falls (B-04); the fitted slopes reproduce from the plotted points.
- Avalanches go from narrow channels to broad fronts with rising temperature (C-01, C-02).
- At these silver fractions a homogeneous composite would barely change the layer conductance (D-01), and even ideal silver columns would not exceed hc at 25 wt.% (D-04).
- The quasi-static interpolation, for decreasing adiabatic baselines, does not produce the observed shape at weak coupling (E-02).
- Individual events are plotted, and the equivalence of the two field protocols is checked (A-01).

## 3. Main problems

### 3.1 Critical

#### I-1: The transitional regime is inferred, not established (E-08, D-03, E-09, F-01)

The regime is defined by h approaching hc, and h is not measured. The paper's effective-medium value is about 100 times below hc. The higher figure, h/hc ≈ 0.1, comes from choosing the bridge density that would give h ≈ 10⁴ W/(m²K) (Sec. IV.A); the conclusion then calls it an estimate. The earlier study offered non-monotonic behaviour near hc as something that "could" happen [C-001], so agreement with it does not show that h was raised. The predicted sweep-rate dependence is listed as planned. What would resolve it: h(T) measured for each mounted layer, and Hth against sweep rate.

### 3.2 Major

#### I-2: The non-monotonic shape is secure in one series only (B-02, B-03, A-03, E-07)

Refitting points digitized from Fig. 1: 10 wt.% rises at +37 ± 3 mT/K over 5.75–6.10 K; 25 wt.% gives +6 ± 3 mT/K over its quoted extrema (5.75–6.35 K) but +2 ± 3 mT/K over 5.85–6.35 K, so its rise is mainly a recovery from a dip at 5.65–5.80 K; neither series has a significantly positive straight-line slope over the shaded band. The "flat" 50 wt.% series shows a smoothed rise similar to that of 25 wt.%. Each composition was mounted once, and first-avalanche values in the earlier work on this disk differ by up to about 10 mT at neighbouring temperatures (more between ramp directions) [C-001]. So the departure from the control is reproduced, the minimum–maximum shape less so, and a turnover temperature independent of silver content is unresolved rather than shown. Repeats per temperature and remountings would settle it.

#### I-3: A single control, unlike the earlier series on the same disk (E-05)

The pure-layer series here falls at −24 mT/K. The earlier preprint's pure-layer data on the same disk fall at roughly half that rate (read from its Fig. 8; published version not opened) [C-001]. The paper does not say when its 0% data were taken; they are not the points of that figure. The earlier series is also monotonic, and silver-filled series still lie above it at 6.2–6.5 K, but the two pure slopes differ by about 13 mT/K, comparable to the slope change attributed to 25 wt.% silver (about 15 mT/K below 6.3 K; about 26 for 50 wt.%). A remounted control and a statement of provenance are needed.

#### I-4: The theoretical exclusion of static explanations has gaps (E-03, E-04)

(a) Appendix B states both linear-stability branches are monotonic and so cannot give a minimum then a maximum. This is not shown: Eq. (B1) can be non-monotonic, and with illustrative parameters (strong stabilization, falling Had) min(B1, B2) gives a minimum at 5.8 K and a maximum at 6.2–6.5 K, with rises of 1.5–9%. At the estimated coupling the paper's first-order form, Eq. (3), is monotonic (E-02). (b) Nucleation below the fingering threshold is well argued, but with the paper's own n, d, jc and ramp field Eq. (B1) gives no uniform instability for h above about 125–500 W/(m²K) (perhaps 1000 with other conventions), far below the composite value of 10⁴, while hc ≈ 10⁵ uses a different electric field. The paper says slab forms apply but evaluates none. Both points need a numerical evaluation with measured material properties.

#### I-5: Broader implications outrun the data (F-03, F-04)

A single-parameter sequence of regimes spanning bulk and films, and use of the curve shape as a diagnostic of thermal coupling, both need a measured relation between h and Hth(T), which the paper does not have.

#### I-6: The morphology change does not coincide with the onset in both series (C-03)

For 25 wt.% the width steps up at the Hth minimum, about 5.7 K. For 10 wt.% Hth rises from about 5.75 K while the width grows only from about 5.9 K, after more than half of the rise. Sec. III itself says both onsets fall within the interval, and that narrower statement stands; the abstract's "onset ... coincides" does not. No widths are shown for the pure or 50 wt.% layers.

## 4. Minor and cosmetic points

- dHad/dT < 0 is taken as general although Had scales as √(C T*) with C rising steeply [C-002, C-003], and a rising first-jump field occurs in another bulk superconductor [C-004]; for this disk the falling pure-layer series anchors the sign empirically (E-01).
- τav is "three orders of magnitude longer" than a time that is 50–100 times shorter (D-05); against the pure layer it is 5–10 times, so heat removal during an avalanche would matter in the control too.
- C ≈ 10³ J/(m³K) is below the lattice contribution implied by published NbTi coefficients; probably 3–10 times low [C-005] (D-06).
- Ref. [33] reports no nonadecane value (D-02).
- The 10–20% rise depends on unstated smoothing (B-05).
- The instrumental argument covers the field ramp, not mounting effects (A-02).
- Priority in bulk superconductors could not be established (F-02).

## 6. References

[15] supports its use in part (tentative prediction; different control slope). [7] supports the expressions; it does not establish monotonicity for this disk. [37] supports its use. [33] does not give a nonadecane value. [28] supports its use. [3] and [30] could not be opened. All 45 references with DOIs match their records; [26] carries a published correction (doi:10.1038/s41598-020-60498-1), not opened; no finding rests on [26].

## 7. Methods

Magneto-optical threshold detection with individual events shown, and a protocol-equivalence check, are sound practice. The gaps are unmeasured h and layer thickness, one mounting per composition, a single control, unstated smoothing and binarization, no temperature uncertainty, and data on request only.

## 8. What would settle the open questions

1. Measure h(T) of each mounted layer at 5–7 K. (With item 2, this resolves the Critical finding.)
2. Measure Hth against sweep rate for silver and pure mountings.
3. Remount the pure and at least one silver layer; repeat events at about 5.7, 6.1 and 6.5 K.
4. Width analysis for the pure and 50 wt.% series.
5. Evaluate Had, Eqs. (B1) and (B2) numerically with measured C(T), jc(T), κ(T), n(T).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: positive-slope interval with silver | established in part |
| B-03: reproduced for two compositions | established in part |
| B-04: 50 wt.% flat up to T* | established |
| C-03: onset coincides with morphology change | established in part |
| E-07: T* set by NbTi, independent of silver | established in part |
| E-08: direct signature of the transitional regime | not established |
| E-09: h is the control parameter | established in part |
| F-01: central prediction of Ref. [15] verified | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Field-cooled protocol equivalence | 1 | Supported |  | Medium |
| A-02 | Instrumental origin excluded | 1 | Partially Supported | Minor | Medium |
| A-03 | Non-monotonic variation exceeds scatter | 2 | Partially Supported | Major | Medium |
| B-01 | Pure interface: monotonic decrease | 1 | Supported |  | Medium |
| B-02 | Positive-slope interval with silver | 2 | Partially Supported | Major | Medium |
| B-03 | Reproduced for two compositions | 2 | Partially Supported | Major | Medium |
| B-04 | 50 wt.%: flat up to T* | 2 | Supported |  | High |
| B-05 | Rise of 10–20% | 2 | Partially Supported | Minor | High |
| B-06 | Factor 1.6 at 6.2–6.5 K | 2 | Supported |  | High |
| C-01 | Narrow fingers to broad fronts | 1 | Supported |  | Medium |
| C-02 | Mean widths and growth factor | 2 | Supported |  | Medium |
| C-03 | Morphology change coincides with positive slope | 2 | Partially Supported | Major | Medium |
| D-01 | Effective-medium h is unchanged | 1 | Supported |  | High |
| D-02 | Nonadecane conductivity from Ref. [33] | 1 | Partially Supported | Minor | High |
| D-03 | h/hc ≈ 0.1 from thermal bridges | 2 | Unsupported | Major | High |
| D-04 | Upper bound on coupling | 1 | Supported |  | High |
| D-05 | “Three orders of magnitude longer” | 1 | Contradicted | Minor | Medium |
| D-06 | Specific heat of NbTi | 1 | Contradicted | Minor | Medium |
| E-01 | Adiabatic threshold falls with T | 2 | Partially Supported | Minor | Medium |
| E-02 | Eq. (3) predicts no structure at h/hc ≈ 0.1 | 1 | Supported |  | High |
| E-03 | Linear-stability branches give at most one extremum | 2 | Unsupported | Major | Medium |
| E-04 | Nucleation in the cooling-sensitive uniform branch | 2 | Partially Supported | Major | Medium |
| E-05 | Control excludes intrinsic origins; mechanism is in the interface | 2 | Partially Supported | Major | Medium |
| E-06 | Electromagnetic braking is ineffective | 1 | Supported |  | Medium |
| E-07 | T* set by NbTi, independent of silver | 2 | Partially Supported | Major | Medium |
| E-08 | Direct signature of the transitional regime | 3 | Unsupported | Critical | High |
| E-09 | h_eff is the control parameter | 2 | Partially Supported | Major | High |
| F-01 | Prediction of Ref. [15] verified | 2 | Partially Supported | Major | High |
| F-02 | Not previously realized in bulk | 2 | Cannot Evaluate | Minor | Low |
| F-03 | Completes a sequence of regimes on one parameter | 3 | Unsupported | Major | High |
| F-04 | Non-invasive diagnostic of thermal coupling | 2 | Unsupported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Abaloszewa et al., Ref. [15], read as arXiv:2511.22397v1 | full_text | confirmed |
| C-002 | Denisov et al. 2006 | full_text | confirmed |
| C-003 | Rakhmanov et al. 2004 | full_text | confirmed |
| C-004 | Nabialek et al., arXiv:1112.2111 | full_text | confirmed |
| C-005 | arXiv:2508.19584, Table II | full_text | confirmed |
| C-006 | Rastgarkafshgarkolaei et al. 2016 | full_text | confirmed |
| C-007 | Rudnev et al. 2005 | full_text | confirmed |
| C-008 | Forero-Sandoval et al. 2021, Ref. [30] | none | unverified |
| C-009 | Mints and Rakhmanov 1981, Ref. [3] | none | unverified |
| C-010 | Correction notice to Ref. [26] | none | unverified |

## Appendix C: Limits of this review

- [15] was read only as its v1 preprint; the control-slope comparison (I-3) could change in the published version.
- [3] (no open copy found) and [30] (repository host not reachable) were not read; no finding rests on them.
- Fig. 1 was digitized from the embedded image (about ±0.01 K, ±0.2 mT; three hidden 10 wt.% markers placed by eye); Fig. 2b and the Ref. [15] Fig. 8 values were read by eye.
- The NbTi specific-heat coefficients come from a secondary tabulation, and the molar volume is assumed.
- The raw data are not public.
