# Review of "Direct tracking finds no light-induced slowing of carbon nanotube diffusion in water"

| | |
|---|---|
| Paper | arXiv:2612.02339v1 |
| Notices on the paper | none found on the arXiv abstract page (2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper tracks carbon nanotubes from the product used by Kistwal et al. and reports that their diffusion does not slow with laser intensity, contrary to that study's fluorescence correlation spectroscopy (FCS). The tracking analysis is largely sound: the two-lag estimator is appropriate, the recomputed waist and slope arithmetic hold, and the flat trends are visible in the figures. The strength of the refutation is not yet shown in three ways. The stated passband of the emission filter for the shorter tubes does not include (6,5) fluorescence, so what was tracked is not identified. At the assumed 50% transmission, the quoted intensities are higher than those at the particles. The uncertainty treats every track as independent. With intensity and absorbance both corrected, the separation from the smallest predicted slope goes from the printed 3.6 to roughly 2.3-3.3 standard errors, so the data still disfavour that slope.

**In plain language.** Another study said that shining light on tiny carbon tubes in water makes them drift more slowly. This paper filmed such tubes and saw no slowing. That is useful evidence, but the paper needs to show what its camera was seeing and how strong the light really was where the tubes were.

## 2. What the paper establishes

- Within the tracked sets, average diffusion is flat: end-point means agree near 2.45 µm²/s and ensemble MSD curves coincide (C-01, C-02).
- The estimator removes static and blur offsets, and two lags are a good choice at σ²/DΔt = 0.06 (B-03, B-04).
- Restricting to a fixed number of tracks removes a trend that detection plausibly creates (C-04).
- For 13 longer tubes, no significant change is seen: translation means agree to about 1% (mean Dr rises about 6%), in either order of intensities (D-01, D-02, D-03, D-07). This is not an upper limit on a change of a few percent.
- The smallest-waist conversion of Kistwal et al.'s data recomputes and is the conservative choice within that convention (E-01). Their linear tracking data would extrapolate to zero near 0.26 kW/cm² (E-06).
- Anisotropy of 2.1 exceeds the bulk slender-rod limit (D-05; the limit is recalled and **unverified** against ref. 9); heating is small (B-07).

## 3. Main problems

### 3.1 Critical

None. No headline claim is shown to fail in every form.

### 3.2 Major

#### I-1: What the shorter-tube camera recorded is not identified (B-01, F-01)

Methods (p. 5) give a 605/70 nm bandpass for the shorter tubes, which passes about 570-640 nm. These dispersions emit near 985 nm (Extended Data Fig. 1b of Kistwal et al.), and that study tracked through a 900 nm long pass. The filters may be misreported or swapped, or the signal may be Raman light, leakage or impurities; the paper does not say and I could not open the filter's datasheet. The main quantitative result rests on this sample. The title claim therefore holds only as: in this deoxycholate sample, tracking did not resolve a slowing. A spectrum of the tracked objects, or the corrected filter list and a blank, would settle it.

#### I-2: The intensity scale and the margin of exclusion (B-05, E-05)

The quoted intensity is transmitted power over a disc whose diameter is the beam FWHM. For a Gaussian beam that is 1.45 times the peak and about 2.2 times the average over a 50 µm square; the 50% transmission is assumed. The FCS conversion uses P/(πw²), a different kind of average. Separately, the cited absorbance ratio "∼1" reads as about 1.3 (E-02), which works in the paper's favour.

With k the factor by which intensity is overstated and p the smallest predicted slope (% per kW/cm²), the separation is (0.2k + p)/(0.5k) standard errors:

| k | p = 1.6 | p = 2.1 | p = 2.4 |
|---|---|---|---|
| 1.0 | 3.6 | 4.6 | 5.2 |
| 1.45 | 2.6 | 3.3 | 3.7 |
| 2.2 | 1.9 | 2.3 | 2.6 |

The authors can reply that their inputs are cautious: with the waist that Table ST9 implies (0.315 µm, p = 2.3) the separation is 3.6 at k = 1.45 and 2.5 at k = 2.2. So the data still disfavour the FCS slope, less decisively than corrected inputs at nominal intensity would suggest, and the standard error has no replicate-level check (I-3). Measured sample-plane power, local intensity at each track and a measured absorbance ratio would fix k and p. A transmission well above 50% would strengthen the exclusion.

#### I-3: The slope's standard error assumes independent tracks (C-03)

The paper says tracks are treated as independent. The quoted 0.5% is no smaller than per-track scatter requires (about 0.33% from the Fig. 1a spread), but differences between videos or drops, and broken tracks, are not included, and the numbers of videos and preparations are not given. A larger error would leave the null but weaken the exclusion that rests on its size. The move from 1.3 ± 0.6 (all tracks) to 0.2 ± 0.5 (brightest 600) is explained by detection (C-04), so it also rests on that correction (C-05). A per-video table with a clustered or bootstrap error would settle it.

## 4. Minor and cosmetic points

- A-05: Kistwal et al.'s tables keep an 8% (deoxycholate) and 23% (SDBS) decrease with defects.
- B-06: noise alone removes 27% of 25-frame tracks and 10% of 50-frame tracks in a simulation, so "mislinked or immobile" is not shown.
- B-08: the data DOI did not resolve on 2026-12-26.
- C-05: the fixed-number correction assumes equal sampling per setting; show other cut-offs.
- D-06: Dvinsky and Popel solve a two-dimensional problem and give no axial drag.
- D-08: "two-fold" conflicts with 1.3-3.8 kW/cm² (2.9-fold); the Fig. 2a caption lists 2.5, 3.8, 5.1.
- E-02: the absorbance ratio is about 1.3, not 1.
- E-04, E-07, F-03: predicted decreases and range comparisons shift with the intensity definition.
- F-02: the fractional change is only approximately length-independent (rod drag scaling recalled, **unverified** against ref. 9).
- F-04: FCS data starting near 3 kW/cm² cannot show saturation below 0.25.
- F-05: much of the spread behind the 0.8-1.8 µm range could come from 25-50 frame statistics alone (simulated 27-21% after the cut, observed about 35%).
- Note on D-02 (verdict Supported): no test or uncertainty is given for the longer tubes; an unpaired comparison resolves only about 6% at one standard error.
- From Methods topic 6: Dr is labelled µm² s⁻¹; "D = 0.96 kW cm-2" has the wrong unit; one Methods paragraph says all tracks were averaged.
- Not discussed in the paper: its D (2.45 µm²/s, about 1 µm tubes) is well above Kistwal et al.'s (about 1 µm²/s, 600 nm), although longer tubes should diffuse more slowly, so the two may not observe the same population (E-05).

## 5. Concerns raised at intake

Standard review; none.

## 6. References

Kistwal et al. (full text) support the quoted power dependence and table values, not the absorbance ratio of 1, the complete removal by defects, or the absence of saturation at low intensity. Michalet supports the two-point rule. Dvinsky and Popel do not support the wall argument. Li and Tang support relating D to length, not the range read from the spread. Tirado et al. could not be read beyond the abstract, so the bulk anisotropy bound (D-05) and the rod drag scaling (F-02) are **unverified** against it and rest on recalled expressions. Widengren et al. was not opened and no finding rests on it.

## 7. Methods

Sound: localisation-error treatment, lag choice, order reversal, conservative waist choice. Gaps: identification of the signal, intensity calibration, replicate-level statistics, sensitivity to selection cuts, consistency of captions and units, and a resolving data deposit.

## 8. What would settle the open questions

1. Emission spectrum (or filter correction and blank) for the tracked shorter objects. Needed for I-1.
2. Sample-plane power, beam map and per-track local intensity; measured 561/485 absorbance. Needed for I-2.
3. Per-video and per-preparation slopes with a clustered error; video counts and order (I-3).
4. Per-tube slopes with a confidence interval for the 13 longer tubes (D-02).
5. A positive control: a known few-percent viscosity change detected by the same pipeline.
6. FCS and tracking on one sample and one calibrated setup.

There are no Critical findings; items 1 and 2 matter most.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: tracking finds no light-induced slowing | established in part |
| B-01: nanotubes of the same product tracked | established in part |
| C-03: slope 0.2 ± 0.5% per kW/cm² | established in part |
| E-05: excludes the decrease of at least 1.6% | established in part |
| D-02: longer tubes show no significant change | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Reported slowing | 1 | Supported | none | High |
| A-02 | Ref. 1 mainly used FCS | 1 | Supported | none | High |
| A-03 | Linear decrease over ninefold range | 1 | Supported | none | High |
| A-04 | Proposed mechanism | 1 | Supported | none | Medium |
| A-05 | Defects remove the slowing | 1 | Partially Supported | Minor | High |
| A-06 | Consequences if general | 1 | Supported | none | Medium |
| A-07 | Why tracking rather than FCS | 1 | Supported | none | Medium |
| A-08 | Range of ref. 1 tracking | 1 | Supported | none | Medium |
| B-01 | Same nanotubes tracked directly | 1 | Partially Supported | Major | Medium |
| B-02 | Two size classes | 1 | Supported | none | Medium |
| B-03 | Two-point slope | 1 | Supported | none | High |
| B-04 | Two points near optimal | 1 | Supported | none | High |
| B-05 | Excitation intensity scale | 2 | Partially Supported | Major | Medium |
| B-06 | Exclusion of tracks | 1 | Partially Supported | Minor | Medium |
| B-07 | Heating is small | 1 | Supported | none | Medium |
| B-08 | Data deposit | 1 | Contradicted | Minor | High |
| C-01 | Ensemble MSDs | 1 | Supported | none | High |
| C-02 | End points agree | 2 | Supported | none | Medium |
| C-03 | Slope of D against intensity | 2 | Partially Supported | Major | Medium |
| C-04 | Detection explains the all-track trend | 1 | Supported | none | Medium |
| C-05 | Fixed-number ranking removes the bias | 2 | Partially Supported | Minor | Medium |
| D-01 | Longer-tube curves overlap | 1 | Supported | none | High |
| D-02 | No change for longer tubes | 2 | Supported | none | Medium |
| D-03 | Mean coefficients | 1 | Supported | none | High |
| D-04 | Dr trend in some tubes | 1 | Supported | none | Medium |
| D-05 | Anisotropy above bulk rod | 1 | Supported | none | Medium |
| D-06 | Walls explain the excess | 1 | Unsupported | Minor | Medium |
| D-07 | Order control | 1 | Supported | none | Medium |
| D-08 | Intensity range of longer tubes | 1 | Contradicted | Minor | High |
| E-01 | Smallest prediction | 2 | Supported | none | High |
| E-02 | Absorbance ratio | 1 | Contradicted | Minor | Medium |
| E-03 | Upper prediction | 1 | Supported | none | Medium |
| E-04 | Predicted decreases over the range | 2 | Partially Supported | Minor | Medium |
| E-05 | Prediction excluded | 2 | Partially Supported | Major | Medium |
| E-06 | Ref. 1 tracking extrapolation | 1 | Supported | none | High |
| E-07 | Equivalent top intensity | 1 | Partially Supported | Minor | Medium |
| F-01 | Title: no slowing | 2 | Partially Supported | Major | Medium |
| F-02 | Length should not matter | 1 | Partially Supported | Minor | Medium |
| F-03 | Lowest intensity above ref. 1 tracking | 1 | Partially Supported | Minor | Medium |
| F-04 | FCS shows no saturation | 1 | Unsupported | Minor | High |
| F-05 | Lengths from spread of D | 1 | Unsupported | Minor | Medium |
| F-06 | Surfactant choice | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kistwal et al. | full_text | confirmed |
| C-002 | Kavokine et al. | abstract | confirmed |
| C-003 | Godin et al. | abstract | confirmed |
| C-005 | Gregor et al. | abstract | confirmed |
| C-006 | Doose et al. | abstract | confirmed |
| C-007 | Savin et al. | abstract | confirmed |
| C-008 | Michalet et al. | full_text | confirmed |
| C-009 | Tirado et al. | abstract | unverified |
| C-010 | Dvinsky et al. | abstract | confirmed |
| C-011 | Li et al. | abstract | confirmed |

## Appendix C: Limits of this review

- Raw data not available (DOI not registered); no code.
- The emission-filter datasheet could not be opened; its blocking near 985 nm is assumed from its stated function.
- Values from the reference spectrum and from figures are read by eye; the absorbance ratio is 1.2-1.5.
- The beam estimates assume a Gaussian of the stated FWHM and the stated 50% transmission; a higher real transmission would raise all intensities.
- The filter manufacturer's site and a public spectra database could not be reached from this environment.
- References 9, 10, 11 and 2, 3, 5, 6, 7 were read as abstracts only; reference 4 (Widengren et al.) was not opened and is not used.
- Two simulations or estimates in this review (track statistics, rod diffusion) are approximate.
