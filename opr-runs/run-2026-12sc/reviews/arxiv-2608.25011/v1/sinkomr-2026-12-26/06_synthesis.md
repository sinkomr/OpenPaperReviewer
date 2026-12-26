# Review of "Aliased noise characterization and mitigation in BICEP Array 150, 220 and 270 GHz time-division multiplexed detectors"

| | |
|---|---|
| Paper | arXiv:2608.25011v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper attributes excess noise in the BICEP Array 150 and 220/270 GHz receivers to high-frequency TES noise aliased by time-division multiplexing, attributes that noise to a transition much steeper than designed, and offers faster multiplexing and a warmer focal plane as remedies. The aliasing picture is supported for the detector shown, and raising the bath temperature lowers normalised receiver NET by 10.6% (150 GHz) and 6.9% (220 GHz). The mechanism is much weaker than worded, mainly because the paper shows no α measurement at all and nothing that pairs α with noise. A separate preprint by an overlapping group reports α about five times the design value on test devices, which makes the proposed cause plausible but does not establish it.

**In plain language.** These very cold light detectors are noisier than planned. The paper shows convincingly, for one detector, that fast noise is being folded into the slow signal by the way detectors take turns being read out. Its explanation of where the fast noise comes from may well be right, but the key measurement behind it is not shown. Warming the detectors helps by roughly 7 to 11 percent.

## 2. What the paper establishes

- **Excess high-frequency noise** (B-02): in the detector of Fig. 2a it grows toward low in-transition bias, with a peak near 15 kHz at 0.26 Rn.
- **Aliasing** (B-04, B-05, in part): a spectrum predicted from multiplexing-off data matches multiplexed data to within about 35% from a few hertz to a few hundred hertz (Fig. 2b). This review's own folding of the plotted curve gives about 334 pA/√Hz against the plotted prediction of about 310. This direct test is the best-made part of the paper.
- **Detector-to-detector variation** (B-07, B-08): the bias of maximum aliased noise differs among detectors (Fig. 3), and the bias dependence points to the TES circuit, not the readout alone.
- **Background relations** (A-01 to A-04): the loop-gain, time-constant and two-body stability expressions are used correctly in their limits.
- **Mitigation** (D-01, E-01): faster multiplexing folds less noise, as sampling theory requires and as earlier 150 GHz data show [C-001]; a warmer bath lowers the bias power and hence loop gain.

## 3. Main problems

### 3.1 Critical

#### I-1: No correlation between excess noise and α is shown (C-03)

The abstract says "We show that the excess high-frequency noise is correlated with anomalously large" α. No detector, module or wafer has both quantities reported: §4 shows no α value, and Figs. 2-3 carry no α. The companion preprint of ref. [8] [C-004] supplies no noise data. Plotting aliased noise against α for the same detectors, or across process variants, would settle it.

### 3.2 Major

#### I-2: The α result is not in the paper (C-01)

§4 gives the method (Eq. 9) and then only the statement that α exceeds design: no figure, value, design figure, count or uncertainty. The attached citation is a poster that could not be retrieved. A preprint with the same title [C-004] reports median α = 541 on 13 unreleased control devices of the current stack, against a target of about 100. That supports the direction and rough size of the statement, but not α across the transition in deployed BA2-150 or BA3-220/270 detectors.

#### I-3: The inverted process is not shown to be the reason (C-02)

No α for an earlier-process detector is given. Ref. [5] could not be found or opened [C-007]. The companion preprint [C-004] has non-inverse-stack test devices, but all are modified to soften α; two of them (medians 502 and 658) are about as steep as the inverted control (541), so it gives no support to the attribution and is not a like-for-like test of it. A like-for-like α comparison would decide it.

#### I-4: Loop gain as the origin is a leading hypothesis, not an established result (C-04, C-05, C-06)

The conclusion says the results "establish elevated loop gain as the primary physical origin". L and γ are not reported, and the α data are absent. An estimate by this review (assumptions: Tc ≈ 0.51 K, bath 0.3 K, conductance exponent 3-3.5, optical load 30-70% of bath power) gives L ≈ 40-100 for α = 540, comparable with published γ of about 60-170 [C-002, C-003], so the idea is physically reasonable. It scales linearly with α and with the bias power, and γ for these devices is unknown. Peaking is visible at 0.26 Rn (Fig. 2a) but not at 0.36-0.84 Rn, including the bias used for the aliasing test. Weak internal thermal coupling [C-002] and excess Johnson-like noise [C-005] are not excluded. The companion preprint itself calls high loop gain "the leading theory". Noise and complex impedance on devices that differ only in α would discriminate; the softened-α wafers in [C-004] offer that route.

#### I-5: Aliasing is shown for one detector's current noise, not for the receivers' NET (B-05, B-06)

Fig. 2b is one detector at 0.58 Rn. Its multiplexing-off noise near 3-10 Hz (about 155 pA/√Hz) is already about twice the photon-plus-phonon line (about 73). In power, aliasing then accounts for (310² − 155²)/(310² − 73²) ≈ 0.8 of the excess over that line (0.6-0.9 allowing 15% reading errors). No NET value or noise budget appears, and no 270 GHz data are identified. A budget for many detectors per receiver would settle how far "dominated" holds.

![Fig. 2b of the paper: multiplexing-off, predicted aliased and multiplexing-on spectra](figures/fig2b_prediction_vs_data.png)

*What to look at: the multiplexing-off trace sits well above the dash-dot photon-plus-phonon line in band, and the multiplexed trace leaves the predicted curve above about 500 Hz. From Fig. 2b of Fatigoni et al., arXiv:2608.25011; cropped.*

#### I-6: The multiplexing strategy and the combined result are not shown (D-04, E-06)

The conclusions say two strategies were demonstrated and that "together" they reduce NET by about 10%. Only the temperature scan appears. Ref. [4] shows about 9% from shorter rows at 150 GHz only [C-001], and is not cited for this. No measurement applies both, and the two gains act on the same noise, so they cannot simply be added.

#### I-7: Stability and scatter improvements are asserted (E-02)

§5 reports improved stability and reduced scatter at higher bath temperature; no such data appear. Stable-bias fractions and per-detector NET distributions at each temperature are needed.

#### I-8: The NET reduction has no uncertainty and differs between receivers (E-04)

Fig. 4 gives 10.6% and 6.9% from single points, without uncertainty, observing conditions or detector yield. Repeated, interleaved settings would show whether the few-percent scale of these numbers is secure.

![Fig. 4 of the paper: normalised receiver NET against focal-plane temperature](figures/fig4_net_vs_temperature.png)

*What to look at: the legend values differ (10.6% and 6.9%), there are no error bars and no point between 300 and 400 mK. From Fig. 4 of Fatigoni et al., arXiv:2608.25011; cropped.*

## 4. Minor and cosmetic points

- B-01: the motivating NET excess and scatter are never quantified.
- B-03: "where the TES transition is steepest" has no α-against-bias data behind it.
- B-04: the agreement should be stated with its frequency range; the signal band (about 0.1-1 Hz [C-005]) is below the plotted range.
- A-05: ref. [7] shows that transition engineering lowers α and loop gain, not that excess noise tracks sharpness [C-003]. A source that measured that relation should be cited.
- A-04: ref. [6] only mentions excess noise as future work [C-002].
- A-06: ref. [5] could not be checked.
- D-02: the abstract says faster multiplexing works "by shifting the multiplexing Nyquist frequency beyond the excess noise roll-off". The settling time in ref. [4] [C-001] limits Nyquist to about 9-12 kHz, while at 0.26 Rn the excess still peaks near 15 kHz (Fig. 2a). At 0.58 Rn folding the plotted curve gives about 334, 273, 214 and 165 pA/√Hz at 13.7, 18.8, 27.4 and 55 kHz sampling (calculation; about 15% reading uncertainty), so the gain is real but partial. The clause should be dropped; §5 and §6 already state the point without it.
- D-03: the settling-time measurements announced in §1 are not shown; ref. [4] has them for 150 GHz.
- E-03: the 400 mK optimum is coarsely sampled and no saturated fraction is shown.
- E-05: §5 says "approximately 10% for both"; Fig. 4 shows 6.9% for BA220.
- E-07: the photon-noise explanation comes without a budget.
- F-01: the fabrication route has no noise result yet.
- Cosmetic: Fig. 3's x axis says "%Rn" for values 0-1.
- A relevant precedent is not cited: Keck Array multiplexing-off spectra with excess low-bias noise and its aliasing [C-005].

## 6. References

- Ref. [4] [C-001]: supports its citation; also holds the settling-time and row-length data the manuscript describes but does not show.
- Ref. [5] [C-007]: could not be accessed.
- Ref. [6] [C-002]: supports the stability criterion; only mentions excess noise.
- Ref. [7] [C-003]: supports α reduction by transition engineering; not a noise correlation.
- Ref. [8]: poster not retrieved; companion preprint [C-004] supports α well above design on test devices.
- Ref. [3] [C-006]: not opened.

## 7. Methods

The high-rate spectrum folded and compared with multiplexed data is a sound, direct test. The NET scan uses the fielded receivers. Gaps: processing not described; no α, L or γ results; "representative" detectors without counts or selection; no uncertainties; no data or code statement; several announced results absent.

## 8. What would settle the open questions

1. Aliased noise against α on the same detectors, or across softened-α variants. This alone would resolve the Critical finding.
2. α(R/Rn), L and γ for deployed BA2-150 and BA3-220/270 detectors.
3. A noise budget per receiver (photon, phonon, in-band excess, aliased) over many detectors.
4. α for earlier-process and inverted-process devices measured identically.
5. NET against row length and bath temperature, including both changed together, with repeats, yield and uncertainty.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-05: excess originates from aliased high-frequency noise | established in part |
| B-06: NETs dominated by aliased noise | established in part |
| C-01: α substantially larger than expected | established in part |
| C-03: excess noise correlated with α | not established |
| C-04: elevated loop gain, near stability boundary | established in part |
| C-06: loop gain is the primary origin | established in part |
| D-01: faster multiplexing reduces aliasing | established |
| D-04: two strategies demonstrated | established in part |
| E-01: warmer bath lowers power and loop gain | established |
| E-04: NET reduced by about 10% | established in part |
| E-06: together about 10% | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | α, responsivity and loop gain | 1 | Supported | none | Medium |
| A-02 | Effective time constant | 1 | Supported | none | Medium |
| A-03 | Two-body stability criterion | 1 | Supported | none | High |
| A-04 | Excess noise is common | 1 | Supported | none | High |
| A-05 | Excess noise and transition sharpness | 1 | Partially Supported | Minor | Medium |
| A-06 | Purpose of the inverted process | 1 | Cannot Evaluate | Minor | Low |
| B-01 | NET excess and scatter | 1 | Cannot Evaluate | Minor | High |
| B-02 | High-frequency excess and bias dependence | 1 | Supported | none | High |
| B-03 | Transition steepest at low bias | 2 | Unsupported | Minor | High |
| B-04 | Aliasing prediction against multiplexed data | 2 | Partially Supported | Minor | High |
| B-05 | Excess comes from aliasing | 2 | Partially Supported | Major | Medium |
| B-06 | NETs dominated by aliased noise | 2 | Partially Supported | Major | Medium |
| B-07 | Peak bias differs between detectors | 1 | Supported | none | High |
| B-08 | Intrinsic TES origin | 1 | Supported | none | Medium |
| C-01 | α larger than expected | 2 | Partially Supported | Major | Medium |
| C-02 | Sharper transitions from the inverted process | 2 | Cannot Evaluate | Major | Medium |
| C-03 | Correlation of excess noise with α | 2 | Unsupported | Critical | High |
| C-04 | Elevated loop gain near the stability boundary | 2 | Partially Supported | Major | Medium |
| C-05 | Strong experimental support | 2 | Partially Supported | Major | High |
| C-06 | Loop gain as primary origin | 2 | Partially Supported | Major | High |
| D-01 | Faster multiplexing reduces aliasing | 1 | Supported | none | Medium |
| D-02 | Nyquist beyond the roll-off | 2 | Contradicted | Minor | Medium |
| D-03 | Settling-time measurements | 1 | Partially Supported | Minor | High |
| D-04 | Two strategies demonstrated | 2 | Partially Supported | Major | High |
| E-01 | Higher bath temperature lowers Pe and L | 1 | Supported | none | High |
| E-02 | Stability and scatter improve | 2 | Unsupported | Major | High |
| E-03 | Optimum near 400 mK and saturation | 1 | Partially Supported | Minor | High |
| E-04 | About 10% lower NET | 2 | Partially Supported | Major | Medium |
| E-05 | 10% for both receivers | 1 | Contradicted | Minor | High |
| E-06 | Combined strategies give 10% | 2 | Partially Supported | Major | High |
| E-07 | Photon noise explains the smaller 220 GHz gain | 1 | Unsupported | Minor | Medium |
| F-01 | Operational and fabrication pathways | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Fatigoni et al. 2024 (read as arXiv:2310.10849v2) | full_text | confirmed |
| C-002 | Sonka et al. (arXiv:1712.05496v1) | full_text | confirmed |
| C-003 | George et al. 2014 (read as arXiv:1311.2245v1) | full_text | confirmed |
| C-004 | Patel et al. (arXiv:2608.26202v1) | full_text | confirmed |
| C-005 | Kernasovskiy et al. 2012 (arXiv:1208.0857v1) | full_text | confirmed |
| C-006 | Irwin & Hilton 2005 | metadata | unverified |
| C-007 | Weber et al. 2024 | none | unverified |
| C-008 | BICEP2 Collaboration, experiment and three-year data set (arXiv:1403.4302v3) | full_text | confirmed |

## Appendix C: Limits of this review

- Ref. [5] was not found; the poster cited as ref. [8] was not seen. Refs. [4] and [7] were read as preprints, not as published.
- Ref. [3] was not opened; statements about standard TES expressions rest on knowledge of the field.
- The checklist benchmark sources of the core cards were not re-opened, and are not relied on by any finding.
- Plot values were read by eye from log-scale panels (about ±15% for Fig. 2).
- No raw data or code are available.
- The loop-gain estimate and the folding calculations use assumed or digitised inputs and are order-of-magnitude or ±15% checks.
