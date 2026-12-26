# Review of "Wideband Kinetic Inductance Squeezer"

| | |
|---|---|
| Paper | arXiv:2612.39872v1 |
| Notices on the paper | none found in the version reviewed; the listing page was not separately checked |
| Review | standard; 2026-12-25 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper studies phase-sensitive amplification in NbTiN kinetic-inductance traveling-wave amplifiers, first with a weak probe tone and then with vacuum input. The coherent-tone results are shown in detail and largely stand: deep deamplification over wide bands at a phase optimized for each frequency. The vacuum data show slightly less noise than with the pump off in one port over most of a 1 GHz span, which is consistent with two-mode squeezing. The quoted source level of -4.8 dB is not established. The detected amplified-quadrature levels are far above what the measured gain and calibrated noise allow, the averaging rule and uncertainty are not given, and the model offered as a cross-check does not follow the data.

**In plain language.** The device is meant to make microwave noise quieter than empty space in one respect. With a test signal the quietening effect is clearly seen. With no signal, the measured drop is tiny and the step that converts it into the headline number has not been shown to be right.

## 2. What the paper establishes

- Coherent-tone deamplification reaches beyond 25 dB locally and beyond 10 dB over long bands at per-frequency phase (C-01, C-02), and it exceeds the ideal lossless value, which the paper correctly says is not equivalent to vacuum squeezing (C-08).
- The distributed-loss theory, critical-gain scaling and receiver algebra check out (B-01 to B-04).
- Sub-vacuum noise is still present at the 1 GHz digitizer limit, though weaker than at 200-600 MHz and broken by ripple peaks above vacuum (E-04). This rests on the same detected noise as E-01.
- A wideband coherent and vacuum study of this kind was not found elsewhere (F-03).
- Methods done well: two gain-extraction techniques compared (Fig. S.4), a self-calibrating noise source, a described smoothing procedure, and a model whose exclusions are stated.

## 3. Main problems

### 3.1 Critical

#### I-1: The -4.8 dB squeezing level is not established (E-02, D-02, F-04)

The source level follows from the detected ratio through R_src = 1 + 41.8 (R_det - 1). Three things stand in the way.

- **Amplified port.** Fig. 8f gives detected amplified levels of 2.9 and 3.5 dB at median gains of about 4.3 and 5.1 dB. With N_sys = 20.4 these mean source levels of about 16 and 17 dB, while a lossless amplifier at those gains gives at most about 9.4 and 10.4 dB. If the source level were at that maximum, N_sys would be near 3.5 and the low-gain squeezed-port data would correspond to about -0.5 dB. Excess noise from the pumped device could also explain the mismatch; the paper addresses neither.
- **Averaging and omission.** Points below the physical floor are omitted. A linear band average of the plotted data is -3.8 dB; no rule giving -4.8 dB is stated, and no uncertainty. A 0.01 dB change in the detected ratio moves the result by about 1 dB.
- **Calibration.** The noise-source measurement was made in another cooldown and has no systematic budget.

![Detected squeezed-port ratio with floor, and gain with detected amplified levels](figures/fig8a_8f.png)

*What to look at: in (a) the grey data cross below the red floor; in (f) the markers are the detected amplified levels to compare with the gain curve. From Fig. 8 of Howe et al., arXiv:2612.39872; panels a and f cropped and placed side by side.*

The claim of the broadest calibrated and competitive squeezing rests on this level, and earlier broadband work (Qiu et al., average -6.71 dB measured over 373 MHz and inferred to 1.5 GHz; Perelshtein et al., calibration over 4-8 GHz) is not set against it. Resolving it needs the amplified-quadrature consistency check, a stated average and an uncertainty budget.

### 3.2 Major

#### I-2: Sub-vacuum noise lacks controls (E-01, E-03, C-04)

The detected effect averages about 0.06 dB. No interleaving, receiver-stability trace or sweep of the LO phase on the vacuum noise is shown, and values below the floor point to other effects of a few hundredths of a dB. The large rise in the other port makes squeezing the leading reading, so the narrower statement stands. Vacuum spectra are shown only against pump power, not phase or pump frequency. That the coherent-tone optimum is also the vacuum optimum is not tested.

#### I-3: The model does not validate the data or explain the high-gain case (E-05, E-06)

Model curves sit near -6 to -7 dB for both settings. The high-gain data are on average above vacuum. The comparison therefore does not cross-validate the reconstruction, and the idler-leak term in that model does not predict the loss of squeezing that is attributed to it.

#### I-4: Breakdown and its cause are stated more firmly than shown (C-03, F-01)

Vacuum breakdown rests on two pump powers 0.5 dB apart, so no critical setting is located for it. The abstract attributes breakdown jointly to asymmetric loss and intermodulation, while App. E calls the asymmetry leak the most likely culprit among several mechanisms and none is isolated.

#### I-5: Application promise exceeds what is measured (F-02)

Dynamic range and field tolerance come from other work; the squeezer's level is not established and neither property was tested with it.

## 4. Minor and cosmetic points

- Kinetic-inductance TWPA vacuum squeezing was reported before, at a single frequency (arXiv:2306.11028), contrary to "only in JTWPAs" (A-01).
- Earlier gigahertz-scale squeezing and entanglement studies deserve mention (A-02).
- Ref. [37] states three orders of magnitude of dynamic range advantage, not four (A-03).
- Fig. 3a shows about -4 dB below breakdown gain, not -2 to -3 dB above it (B-06).
- The statistics estimate is counting noise only (B-05).
- Ripple and gain-ratio explanations are not shown by measured gains (C-05, C-06); breakdown sweeps at larger separations are not shown (C-07).
- Excess deamplification in [31] is not stated explicitly there (C-09); [46] does not concern two-level systems (C-10).
- Independence from the second stage is asserted (C-11).
- Thickness as the cause of lower loss is not shown (D-01).
- Extrapolation beyond 1 GHz rests on a model that does not follow the data (E-07).

## 6. References

[44] supports its use. [37] supports the device background but not the four-orders figure. [31] supports the squeezing comparison; no explicit excess-deamplification statement was found. [50] supports only part of the two-level-system sentence, and [46] does not address it. [5] could not be looked up; [51] and [52] were not opened.

## 7. Methods

The coherent-tone method is sound. The receiver calibration lacks a systematic budget and fails a consistency check on the amplified port. The vacuum measurement lacks stated interleaving and a phase control. Smoothing is described; the averaging behind the headline value is not. No data statement or device table is given.

## 8. What would settle the open questions

Smallest set resolving the Critical finding (1-3):

1. Compare both quadratures, mode by mode, with the levels allowed by measured gain and loss, and reconcile N_sys.
2. State the band average (linear, all points) with a full uncertainty budget.
3. Interleave pump-on and pump-off records and sweep θ on the vacuum noise.

Further: vacuum maps against pump power and frequency; measurement beyond 1 GHz; a model with ripple and excess noise; isolation of intermodulation and loss asymmetry.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: coherent deamplification depth and bands | established |
| C-03: breakdown in each modality | established in part |
| C-04: coherent tuneup finds the squeezing point | established in part |
| E-01: two-mode squeezed vacuum generated | established in part |
| E-02: mean -4.8 dB | not established |
| E-03: spectra depend on four settings | established in part |
| E-04: bandwidth limited by digitizer | established |
| F-01: breakdown from asymmetric loss and intermodulation | established in part |
| F-02: promising high-range squeezers | established in part |
| F-03: first wideband study | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | TWPA squeezing only in JTWPAs | 2 | Contradicted | Minor | High |
| A-02 | Wideband assessment not yet done | 2 | Partially Supported | Minor | Medium |
| A-03 | Dynamic range advantage | 1 | Contradicted | Minor | High |
| B-01 | Ideal collective-quadrature squeezing | 1 | Supported | none | High |
| B-02 | Distributed asymmetric loss leaks amplified noise | 1 | Supported | none | High |
| B-03 | Critical gain scales with loss asymmetry | 1 | Supported | none | High |
| B-04 | Receiver floor and reconstruction | 1 | Supported | none | High |
| B-05 | Statistical precision near the floor | 1 | Partially Supported | Minor | Medium |
| B-06 | Model levels for the lossy devices | 1 | Contradicted | Minor | Medium |
| C-01 | Coherent deamplification depth and bands | 2 | Supported | none | Medium |
| C-02 | Probe sweep gives independent control | 1 | Supported | none | Medium |
| C-03 | Sharp breakdown in both modalities | 2 | Partially Supported | Major | High |
| C-04 | Coherent tuneup finds the squeezing point | 2 | Partially Supported | Major | Medium |
| C-05 | Ripple causes the oscillations | 2 | Partially Supported | Minor | Medium |
| C-06 | Gain ratio decides deamplification | 2 | Unsupported | Minor | Medium |
| C-07 | Breakdown at lower power for larger separations | 1 | Unsupported | Minor | Medium |
| C-08 | Excess coherent deamplification | 2 | Supported | none | High |
| C-09 | Excess also seen in Josephson TWPAs | 1 | Unsupported | Minor | Medium |
| C-10 | Two-level-system origin of excess nonlinearity | 1 | Partially Supported | Minor | Medium |
| C-11 | Independence from the second stage | 1 | Unsupported | Minor | Medium |
| D-01 | Thicker dielectric lowers loss | 2 | Partially Supported | Minor | Medium |
| D-02 | Receiver efficiency calibration | 2 | Partially Supported | Major | Medium |
| E-01 | Broadband squeezed vacuum generated | 2 | Partially Supported | Major | Medium |
| E-02 | Mean squeezing level of -4.8 dB | 3 | Unsupported | Critical | Medium |
| E-03 | Squeezing spectra depend on four settings | 2 | Partially Supported | Major | High |
| E-04 | Bandwidth set by the digitizer | 2 | Supported | none | Medium |
| E-05 | Model cross-validates the reconstruction | 2 | Contradicted | Major | High |
| E-06 | Data demonstrate idler-leak breakdown | 2 | Contradicted | Major | High |
| E-07 | Squeezing expected beyond the measured band | 2 | Unsupported | Minor | Medium |
| F-01 | Breakdown due to asymmetric loss and intermodulation | 2 | Partially Supported | Major | High |
| F-02 | KTWPAs as promising high-range squeezers | 2 | Partially Supported | Major | Medium |
| F-03 | First wideband phase-sensitive KTWPA study | 2 | Supported | none | Medium |
| F-04 | Broadest calibrated and competitive | 3 | Unsupported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Qiu et al., arXiv:2201.11261 | full_text | confirmed |
| C-002 | Perelshtein et al., arXiv:2111.06145 | full_text | corrected |
| C-003 | Esposito et al., arXiv:2111.03696 | full_text | confirmed |
| C-004 | Klimovich et al., arXiv:2306.11028 | full_text | confirmed |
| C-005 | Howe et al., arXiv:2507.07706 | full_text | confirmed |
| C-006 | Howe et al., arXiv:2607.07614 | full_text | confirmed |
| C-007 | Houde et al., arXiv:1809.07418 | full_text | confirmed |
| C-008 | Kaufman et al., arXiv:2305.17816 | full_text | confirmed |
| C-009 | Wang et al., arXiv:2503.11812 | full_text | confirmed |
| C-010 | GUM (checklist benchmark) | none | unverified |
| C-011 | Peng et al., IEEE QCE 2022 (paper's [51]) | none | unverified |
| C-012 | Peng et al., PRX Quantum 3, 020306 (paper's [52]) | none | unverified |

Checklist benchmarks listed on the method's cards (for example the GUM) were not opened.

## Appendix C: Limits of this review

- Raw spectra and code are not available. Band averages and fractions come from the vector traces of Fig. 8a-b as plotted (smoothed), resampled uniformly in separation.
- Levels in Fig. 8f and gains in Figs. 3 and 8 were read from the plots.
- Long sources were read in the parts bearing on the cited statements. [51], [52] and most background references were not opened.
- Priority searches cannot exclude unfound work.
