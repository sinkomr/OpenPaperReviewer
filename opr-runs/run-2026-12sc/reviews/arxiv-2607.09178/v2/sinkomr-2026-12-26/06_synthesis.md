# Review of "Tunable responsivity and bandwidth in microwave kinetic inductance detectors via readout current nonlinearity"

| | |
|---|---|
| Paper | arXiv:2607.09178v2 |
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

The paper treats the readout-current nonlinearity of a kinetic inductance detector as a chosen operating state: with the tone below resonance, feedback raises the response to a signal and slows the detector. The mechanism, the theory of the critical point, and the order-of-magnitude gain with a matching loss of bandwidth stand. The main weakness is that the measured numbers (16 ± 4 and 17 ± 4) come with no description of how they were obtained (I-1). The calculation is compared with the noise data only qualitatively (I-2). The states are selected with the tone settings as the paper says; how well a high-gain setting holds is not tested. One sentence about dissipative resonators has the wrong sign.

**In plain language.** These detectors are read out with a radio-frequency tone. Turning the tone up and tuning it just below the detector's resonance makes the detector respond about ten times more strongly to light, but more slowly. The data show this effect, though the paper does not explain how its exact figures were measured or how stable the setting is.

## 2. What the paper establishes

- Power sweeps of a resonator show hysteresis where the Kerr model puts it, with jump powers that agree with the model (A-04, A-05).
- The linearised theory of gain and slowing is correct and matches earlier work (B-01, B-02, B-03, B-05, B-07).
- Positive feedback raises responsivity (E-01), by about an order of magnitude near the critical point (E-02), with a matching fall in bandwidth (E-03, D-01, C-01).
- The strength of the effect is chosen with tone frequency and power, and the operating states are mapped, in calculation and for five detectors (E-04).
- The 37 Hz LED line used as an internal reference is a good piece of method: signal and noise floor scale together across a factor of about 200 in power spectral density (D-04), and the high-frequency floor falls with tone power as expected (D-06).
- The gain could help when additive system noise dominates (E-05); no noise-equivalent power is measured.
- A rough check made here supports the model beyond what the paper shows: for the first two spectra of Fig. 8 the predicted gain ratio is 5.0 and the fitted one 5.2 (D-01).

The mechanism and an improvement in this regime were reported earlier for a TiN resonator [C-001]; what this paper adds is the operating-state description, time-constant data and maps in driven-state coordinates.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The measured gain and slowing cannot be traced to a method (C-02)

The values 16 ± 4 and 17 ± 4 appear only in the Fig. 7 caption, which states upward sweeps and an inverse-variance weighted mean over five resonators. The paper does not give the estimator for Rx or τr, the conversion from transmission to frequency in the driven state, the reference state, the meaning of ±, the stability criterion or how the five detectors were chosen. The quoted value is the largest among grid cells passing a stability cut, so it is biased upward by an unknown amount. The order of magnitude is supported independently by Fig. 8 (E-02), and the two numbers are mutually consistent with the model; the specific values and uncertainties are not checkable. A methods paragraph with per-detector values would resolve it.

#### I-2: "Laboratory verification" is qualitative (E-06)

No predicted spectrum or time constant is placed on Fig. 8, and Fig. 7 shows model and data side by side without residuals. The dashed lines on Fig. 8 are fits. The gap is in the test shown, not a disagreement: the estimate made here for two of the spectra agrees (D-01). Overlaying the model, with measured f0, Qr and K, would turn the qualitative agreement into a test.

## 4. Minor and cosmetic points

- Robustness of high gain is not tested (E-04; a note, not a fault in the claim). From the paper's equations, at a gain of 16 and fixed Qr x = -0.4, a 1 % change in the stored-energy shift changes the gain by about 15 % (calculated here). No drift or load-step measurement is given; the paper states that stability margin is traded for gain (Sec. IV).
- After Eq. 19, smaller β is said to give enhanced responsivity at x = 0; with the paper's definitions β is positive and Eq. 19 gives suppression (B-04). Earlier work measures a positive ratio of about 10 [C-001].
- Appendix B: B9 does not follow from B4 and B7 by a factor of 2; the final equations are right (B-06).
- No data for the "primarily reactive" response (A-02) or for consistency across other devices (A-03).
- The single-pole fit does not describe the highest-drive spectrum; time constants carry no uncertainty (D-02). Attributing the deviation to a second pole is untested (D-07).
- The statement that the low-power time constant is the quasiparticle lifetime cannot be checked without f0 and Qr (D-03). A rough estimate from the fitted times and gains gives a ring time of about 50 µs, not much shorter than the 0.08 ms of the lowest trace; this bears on what τr,0 means in the 17 ± 4.
- The origin of the noise floor as quasiparticle noise is not separated from TLS or photon noise (D-05).
- The Fig. 8 caption gives x0,c < x0 < 0, while Qr x ≃ -0.4 with Qr xr = -0.51 implies Qr x0 ≈ -0.91, slightly beyond -0.87; the "≃" may cover this.
- The sentence on improvements reported in this regime has no citation (E-07).
- Electrothermal feedback from readout-power heating [C-003] is not discussed as a competing contribution.

## 6. References

Sources read support their use: Swenson et al. [C-001], Gao et al. [C-002], Eichler and Wallraff [C-005], Yurke and Buks [C-006], Goldie and Withington [C-007], Thomas et al. [C-008], Rouble et al. [C-009]. Anferov et al. [C-004] supports the formalism; as support for a reactive response it concerns another material. All were read as preprints. The Zmuidzinas review [C-010] and Pippard's paper [C-011] were checked as records only; no finding rests on them.

## 7. Methods

The model is sound apart from the two slips. The LED reference and the hysteresis comparison are well done. Gaps: no extraction method for the Fig. 7 values, no device parameters (f0, Qr, powers), fits without uncertainties, noise sources not separated, no data or code statement.

## 8. What would settle the open questions

No finding is Critical, so no minimal set for Critical findings is marked. In order of weight:

1. Describe the Fig. 7 analysis and give per-detector values at the quoted cell (I-1).
2. Give f0, Qr, Qc and tone powers, and overlay the model on Fig. 8 (I-2, D-03).
3. Measure gain stability against time and optical-load steps over many detectors (E-04).
4. Fit two poles plus a floor, and take dark and temperature-swept spectra (D-02, D-05, D-07).
5. Measure noise-equivalent power against frequency for the conventional and feedback bias points.
6. Correct the β sentence and the appendix prefactor.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: positive feedback can raise responsivity | established |
| E-02: order-of-magnitude optical enhancement | established |
| E-03: bandwidth falls | established |
| E-04: strength easily selected; map of states | established |
| E-05: could improve sensitivity | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | sign of current feedback | 1 | Supported | none | High |
| A-02 | response primarily reactive | 1 | Unsupported | Minor | High |
| A-03 | consistent across devices | 2 | Unsupported | Minor | High |
| A-04 | hysteresis beyond critical point | 1 | Supported | none | High |
| A-05 | critical point formulas | 1 | Supported | none | High |
| B-01 | common feedback denominator | 1 | Supported | none | High |
| B-02 | peak away from x = 0 | 1 | Supported | none | High |
| B-03 | large β: ratio near 1 | 1 | Supported | none | High |
| B-04 | small β: enhanced | 1 | Contradicted | Minor | High |
| B-05 | critical eigenvectors | 1 | Supported | none | High |
| B-06 | appendix derivation | 1 | Partially Supported | Minor | High |
| B-07 | gain and slowing linked | 1 | Supported | none | High |
| C-01 | region of raised gain and τ | 2 | Supported | none | High |
| C-02 | 16 ± 4 and 17 ± 4 | 2 | Partially Supported | Major | High |
| C-03 | conventional point unchanged | 1 | Supported | none | Medium |
| D-01 | white level up, roll-off down | 2 | Supported | none | High |
| D-02 | single-pole time constants | 1 | Partially Supported | Minor | Medium |
| D-03 | low-power τ is qp lifetime | 2 | Cannot Evaluate | Minor | Medium |
| D-04 | no added noise from tone | 2 | Supported | none | Medium |
| D-05 | floor is quasiparticle noise | 2 | Partially Supported | Minor | Medium |
| D-06 | system noise suppressed | 1 | Supported | none | High |
| D-07 | deviation from second pole | 2 | Partially Supported | Minor | Medium |
| E-01 | feedback raises responsivity | 1 | Supported | none | High |
| E-02 | order-of-magnitude gain | 2 | Supported | none | Medium |
| E-03 | bandwidth falls | 1 | Supported | none | High |
| E-04 | easily selected; map | 2 | Supported | none | Medium |
| E-05 | could improve sensitivity | 2 | Supported | none | Medium |
| E-06 | spectra verify calculation | 2 | Partially Supported | Major | Medium |
| E-07 | earlier improvements | 1 | Supported | none | High |
| E-08 | TLS noise saturates | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Swenson et al. 2013 | full_text | confirmed |
| C-002 | Gao et al. 2007 | full_text | confirmed |
| C-003 | Guruswamy et al. 2017 | full_text | confirmed |
| C-004 | Anferov et al. 2020 | full_text | confirmed |
| C-005 | Eichler and Wallraff 2014 | full_text | confirmed |
| C-006 | Yurke and Buks 2006 | full_text | confirmed |
| C-007 | Goldie and Withington 2012 | abstract | confirmed |
| C-008 | Thomas et al. 2020 | abstract | confirmed |
| C-009 | Rouble et al. 2024 | full_text | confirmed |
| C-010 | Zmuidzinas 2012 | metadata | unverified |
| C-011 | Pippard 1950 | metadata | unverified |

## Appendix C: Limits of this review

- No raw data or device parameters; all values from figures are read by eye from renderings, with errors of roughly 30 % in spectral density.
- Sources were read as preprints, several only in the relevant passages.
- The Zmuidzinas review [C-010] (basis of Eq. 1 and I*), Pippard's paper [C-011], references [5], [8], [15], [18] and background references were not opened.
- The model estimates (D-01, D-03, E-04) use Qr x = -0.4 from the Fig. 8 caption and the paper's reactive model; they are sensitive to that value near the fold.
- No search for later follow-up work beyond what turned up in two web searches.
