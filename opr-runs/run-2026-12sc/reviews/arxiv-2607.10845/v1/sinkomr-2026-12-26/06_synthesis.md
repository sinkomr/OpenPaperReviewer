# Review of "GroundBIRD: First On-Sky Responsivity Calibration at the Teide Observatory"

| | |
|---|---|
| Paper | arXiv:2607.10845v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper derives a relation between the responsivity of 12 GroundBIRD kinetic inductance detectors and precipitable water vapour (PWV) from eight Jupiter scans in February 2024, then compares it with Moon-derived responsivities. The Jupiter part largely holds: the roughly 30% fall with PWV and the fit parameters reproduce from the plotted points. Its validity limit at 4.4 mm is not supported (one line fits all eight points), and the "better than 20%" precision holds as a statistical fit precision, without a systematic budget or independent test. The Moon part is the weak one. The Moon values in Fig. 6 differ from those in Fig. 5, the Moon antenna temperatures exceed what a 30 arcmin beam allows, and for the brighter scans the Moon responsivities read with Eq. 1 imply phase amplitudes a resonator cannot produce. The conclusion that total optical load governs responsivity is therefore a hypothesis.

**In plain language.** The authors calibrated some of their telescope's detectors by looking at Jupiter and found the detectors respond less on humid days. That result looks sound, though how accurate the calibration is has not been tested. Their comparison with the Moon has numerical inconsistencies that need fixing before its conclusions can be relied on.

## 2. What the paper establishes

- The instrument description and fixed-tone readout rationale (A-01, A-03, A-04).
- Jupiter is a suitable, weakly loading, point-like calibrator (A-05, A-08, D-01, D-02).
- The maps have mean SNR 15.5, and the relative responses of the 12 KIDs are stable to better than 20% over a month (A-07, A-10).
- The beam is stable at 30.1 ± 0.5 arcmin, too stable to cause the trend (A-12).
- Array responsivity falls by about 30% with PWV and a straight line describes it (B-03, B-04, B-05); the operating point is the likely mechanism (B-10).
- The fitted relation has a statistical precision better than 20% (B-07).
- The campaign PWV statistics match the cited work (B-08). This is the first such on-sky model found, with the thesis behind the earlier Moon work unread (B-01).
- The low-illumination Moon fit reproduces from the plotted points (C-01), and the procedure can be carried to other arrays (D-04).

The flat-field step is clear and reproducible from Table 1, and the text states that the statistical sample is small.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Moon antenna temperatures and responsivities are not physically consistent as described (C-03, C-05)

A Gaussian beam of 30.1 arcmin over a lunar disk of 29.6–32.1 arcmin couples 0.49–0.55 of the disk brightness temperature. With the 150 GHz lunar model tabulated in Ref. 30 (208 ± 80 K over a lunation) and about 0.92 transmission, the Moon's antenna temperature is about 61–138 K. The paper quotes a median of 163.8 K, plots totals to 242 K, and states a Moon/atmosphere ratio above 5; the geometry gives about 2–5. Separately, Eq. 1 makes the phase amplitude R × T_A. At the paper's own source temperatures this is 3–18 rad, and about 2–10 rad with the geometric coupling, while a phase about a resonance circle spans at most 2π. The Moon numbers must be defined or computed differently from Jupiter's; the paper does not say how (they come from a thesis that could not be obtained). This does not remove the fact that the Moon loads the detectors far more than the sky. **To resolve:** show a Moon signal with its fitted amplitude, the KIDs used, and T_B and coupling per observation.

#### I-2: The interpretation in terms of two regimes and total load outruns the evidence (C-08, C-09, C-10, C-11)

Moon points at 208 and 212 K give 37.4 ± 2.1 and 62.7 ± 3.6 mrad/K, so responsivity is not a function of total load in these data. The 208 K point has no counterpart in Fig. 5, but the scatter remains without it. The Moon branches follow illumination, which an error in the lunar phase model would also produce; two different lunar models are used (Refs. 29 and 30). This alternative is a hypothesis: it fails if a single model applied throughout keeps the split. The "simple resonator model" is not shown, and a rise of fixed-tone phase responsivity with load needs particular tone placement. Beam width and focal-plane temperature are fairly excluded; lunar model, extended-source coupling, detector set and signal definition are not addressed. The narrower statement that stands: Moon scans load the KIDs much more heavily, and their derived values do not follow the Jupiter PWV relation. **To resolve:** plot R against measured detuning for both sources.

#### I-3: The 4.4 mm break and validity limit are not established (B-06)

Against the extrapolated five-point fit the three wetter points deviate by 1.2, 1.2 and 1.8 sigma. All eight fit one line (−1.95 ± 0.37 mrad/K/mm, reduced chi-square 0.69; added-points test F(3,3) = 3.1, p = 0.19), which is in effect the Jupiter line drawn in Fig. 6. The two choices differ by 12% at 4.3 mm, the campaign's typical PWV. **To resolve:** more epochs above 4.4 mm and a stated criterion.

#### I-4: The methodology is not validated beyond the fit (B-09)

The same epochs are used to fit and to argue validation; a trend larger than the detector scatter shows that a dependence is detected, not that the calibration recovers the right answer on new data. The paper names Venus, Saturn and skydips as further checks. The "better than 20%" figure (B-07) holds as a statistical fit precision, not as a demonstrated accuracy. **To resolve:** held-out scans or a second planet, with a systematic budget.

## 4. Minor and cosmetic points

**Fig. 6 does not plot the Moon values of Fig. 5 (C-06, C-07).**

![Fig. 5 (left) and Fig. 6 (right)](figures/fig5_fig6_moon.png)

*Compare the Moon ordinates: for example 94 mrad/K in Fig. 5 has no counterpart in Fig. 6, whose maximum is 80. From Figs. 5 and 6 of Fasano et al., arXiv:2607.10845v1; cropped and placed side by side.*

Matching points by their relative error bars, 14 Moon values in Fig. 6 equal Fig. 5 values multiplied by 0.94 at 0 mm PWV falling to 0.85 at 5 mm, which is the atmospheric transmission implied by the paper's own loading model. Fig. 5 is stated to be opacity corrected, so Fig. 6 appears to set uncorrected Moon values beside corrected Jupiter values. Two points are missing and one has no counterpart. Restoring the factor widens the Moon–Jupiter offset and leaves the Moon slope positive (0.21 mrad/K², reduced chi-square near 8, against the quoted 0.3 ± 0.1), so the conclusions survive the correction. Regenerate Fig. 6 from the same table and refit.

- A-02 (contradicted): the sky coverage is about 40% of the full sky, not of the Northern Hemisphere.
- A-06: the 12 KIDs were selected by repeated detection, not by stability.
- A-09 (cosmetic): 0.29 in Fig. 2 is the standard deviation, not the MAD (0.19).
- A-11: absolute per-KID responsivity scatters up to 22%; the 20% bound holds for relative response.
- B-02: an earlier thesis had already examined Moon responsivity against PWV.
- B-11: the 1.2 K ten-minute figure assumes square-root-of-time scaling.
- B-12: the Venus prediction needs an epoch.
- C-02: the high-illumination line (slope −4.2 ± 0.9) is not the least-squares line of its points (about −9 ± 3).
- C-04: the 10σ and 2.5σ offsets compare intercepts at 0 mm only.
- D-03: atmospheric fluctuations are not shown to be the fundamental limit.

## 5. Concerns raised at intake

None; the run was not interactive.

## 6. References

Refs. 16, 30, 14, 10 and 7 support the uses checked, within the limits noted; Ref. 18 supports the Jupiter temperature after a Rayleigh-Jeans conversion the paper does not state. Ref. 30 is used for a model that the paper's Moon antenna temperatures are not consistent with. Ref. 28, the sole source of the Moon responsivities, could not be read. Background references were not checked.

## 7. Methods

The Jupiter map fitting and flat-fielding are sound. The main gaps are the error treatment and post-hoc fit range, unstated radiometer correction, an under-described Moon pipeline, inconsistency between Figs. 5 and 6, and no independent validation or data statement.

## 8. What would settle the open questions

1. One table of per-observation Moon amplitude, T_B, coupling, PWV and KIDs, with Figs. 5 and 6 regenerated from it (smallest set for I-1 and the Fig. 6 mismatch).
2. A single lunar model used for both axes.
3. Detuning and quality factor from the tuning sweeps for Moon and Jupiter scans (I-2).
4. Held-out Jupiter scans or a second planet, with a systematic budget (I-4).
5. More epochs above 4.4 mm (I-3).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-10: relative stability better than 20% over a month | established |
| B-01: first on-sky responsivity calibration model | established |
| B-03: ~30% decrease with PWV | established |
| B-04: linear PWV-dependent model | established |
| B-07: precision better than 20% | established |
| B-09: methodology developed and validated | established in part |
| C-08: distinct operating regimes from Moon comparison | established in part |
| C-10: total optical load governs responsivity | established in part |
| D-02: Jupiter is a suitable calibrator | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Instrument description | 1 | Supported | none | High |
| A-02 | Sky coverage | 1 | Contradicted | Minor | High |
| A-03 | Intrinsic KID linearity | 1 | Supported | none | High |
| A-04 | Fixed-tone readout needs on-sky calibration | 1 | Supported | none | High |
| A-05 | Jupiter as point-like reference | 1 | Supported | none | High |
| A-06 | Most stable KIDs | 1 | Partially Supported | Minor | High |
| A-07 | Map signal-to-noise | 1 | Supported | none | Medium |
| A-08 | Jupiter brightness temperature | 1 | Supported | none | Medium |
| A-09 | Spread of relative responses | 1 | Partially Supported | Cosmetic | High |
| A-10 | Relative stability over one month | 1 | Supported | none | High |
| A-11 | Per-KID responsivity stability | 1 | Partially Supported | Minor | High |
| A-12 | Beam stability | 1 | Supported | none | High |
| B-01 | First on-sky calibration model | 2 | Supported | none | Medium |
| B-02 | First characterization against PWV | 2 | Partially Supported | Minor | Medium |
| B-03 | 30% decrease with PWV | 2 | Supported | none | High |
| B-04 | Linear PWV model | 2 | Supported | none | High |
| B-05 | Fit parameters and correlation | 2 | Supported | none | High |
| B-06 | Break above 4.4 mm | 2 | Unsupported | Major | High |
| B-07 | Precision better than 20% | 2 | Supported | none | Medium |
| B-08 | Campaign PWV | 1 | Supported | none | High |
| B-09 | Methodology validated | 2 | Partially Supported | Major | High |
| B-10 | Change of operating point | 2 | Supported | none | Medium |
| B-11 | Ten-minute loading variation | 1 | Partially Supported | Minor | Medium |
| B-12 | Venus and Saturn predictions | 1 | Unsupported | Minor | High |
| C-01 | Low-illumination Moon fit | 1 | Supported | none | Medium |
| C-02 | High-illumination Moon fit | 1 | Unsupported | Minor | Medium |
| C-03 | Moon above Jupiter | 2 | Cannot Evaluate | Major | Medium |
| C-04 | Sigma offsets | 1 | Partially Supported | Minor | Medium |
| C-05 | Moon loading against atmosphere | 2 | Contradicted | Major | High |
| C-06 | Common scale in Fig. 6 | 2 | Contradicted | Minor | High |
| C-07 | Opposite slopes | 2 | Partially Supported | Minor | High |
| C-08 | Two operating regimes | 2 | Partially Supported | Major | Medium |
| C-09 | Resonator model | 2 | Unsupported | Major | High |
| C-10 | Total load governs responsivity | 2 | Partially Supported | Major | High |
| C-11 | Alternatives excluded | 2 | Partially Supported | Major | High |
| D-01 | Jupiter does not load the detectors | 1 | Supported | none | High |
| D-02 | Jupiter as primary calibrator | 2 | Supported | none | Medium |
| D-03 | Precision limit | 2 | Unsupported | Minor | Medium |
| D-04 | Foundation for full focal plane | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Jo et al., GroundBIRD systematics | full_text | confirmed |
| C-002 | Hafez et al., New Moon | full_text | confirmed |
| C-003 | Planck LII | full_text | confirmed |
| C-004 | Fasano et al., KID reconstruction | full_text | confirmed |
| C-005 | Monfardini et al., NIKA | full_text | confirmed |
| C-006 | Tsujii et al., commissioning | full_text | confirmed |
| C-007 | Lee et al., forecast | full_text | confirmed |
| C-008 | Tanaka, PhD thesis | none | unverified |
| C-009 | Nakai et al., radio astronomy textbook | none | unverified |

## Appendix C: Limits of this review

- Ref. 28 (thesis) was not found, so the origin of the Moon responsivities is unchecked. Ref. 29 (book) was not read.
- Sources were read as arXiv versions; published versions were not opened.
- Point values were read from the embedded figure rasters; the pairing of Fig. 5 and Fig. 6 points is by error-bar ratios, an inference.
- No raw data are available. Background references were not checked.
