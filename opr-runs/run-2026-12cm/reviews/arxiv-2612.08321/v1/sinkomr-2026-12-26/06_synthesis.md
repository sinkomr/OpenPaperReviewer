# Review of "Time-dependent electro-optic response in ferroelectric nematic liquid crystals"

| | |
|---|---|
| Paper | arXiv:2612.08321v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium. One source lookup by claude-haiku-5-5 (effort: none exposed) |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures the ω and 2ω components of the optical phase of planar cells of 5CB and of DIO in its nematic, SmZA and ferroelectric nematic (NF) phases under sinusoidal drive. The central observation holds: 2ω dominates in the apolar nematics and ω dominates in NF, by factors of about 40-70 at low frequency (about 10 in DIO nematic). The model comparison does not hold as written. No predicted amplitude or model curve is compared with data; the agreement shown is in scaling trends and the 5CB threshold. The NF amplitude spectrum (Fig. 4, ∝1/f) is incompatible with the voltage scans (Fig. 5, nearly flat to 2.5 kHz) and with the measured phase lag. The optical expression used (Eq. 8) is even in the tilt angle, so the polar model without static tilt predicts a signal at 2ω, not ω. The most important single reason for caution is the disagreement between Figs. 4 and 5.

**In plain language.** The experiment shows that a polar liquid crystal wobbles in step with an alternating voltage in a different way from an ordinary one. The explanation offered, and some of the numbers quoted, do not yet fit the paper's own graphs.

## 2. What the paper establishes

- The harmonic contrast between nematic and NF phases (D-02, C-05), with apolar reference materials as controls.
- A small but resolved ω signal in 5CB (C-03).
- φω linear in voltage in NF at three frequencies, 0.14-0.71 Vrms (D-08).
- The optical lag in NF rises from 0° to 90° between 40 Hz and 40 kHz (as measured; see I-2).
- In one DIO SmZA cell, the 2ω response after heating from NF is several-fold smaller than after cooling from N (part of E-05).
- The nematic-phase data are consistent with a field V/d (5CB threshold); for NF this is not established (B-02).
- The apolar linear-response model is correct in form (A-01), and the polar solution (A-03) is correct apart from a prefactor (A-02).

## 3. Main problems

No finding is rated Critical.

### 3.1 Major

#### I-1: The quantitative agreement is limited to trends (F-02)

The abstract claims quantitative agreement in some cases. No calculated curve, predicted amplitude or relaxation time is shown, and d, K, γ1 and Δε are not given. The straight lines in the Fig. 2-5 data are fits. What stands is narrower: the 5CB threshold matches literature constants (p. 6), 5CB φ2ω falls as 1/f at high frequency (Fig. 2), φω is linear in V in NF (Fig. 5) and the NF lag approaches 90° (Fig. 4). Resolution: state the parameters and overlay absolute predictions.

#### I-2: The NF frequency response is internally inconsistent (D-05, D-06, D-07, D-03)

Fig. 4 gives f·φω = 0.37-0.39 rad·Hz from 46 Hz to 1 kHz, i.e. exact 1/f. Over the same range the lag is only 0-20°. A causal linear response falling as 1/f should lag by about 90°. Fig. 5, at fixed voltage, gives relative responses 1 : 0.88 : 0.46 at 100 Hz, 2.5 kHz, 15 kHz; Fig. 4 gives 1 : 0.039 : 0.0031. Fig. 5 fits one relaxation near 6 kHz (predicted 0.93 and 0.37), and the phase inset agrees with it above about 3 kHz; below that the inset lags by about 10-20°, more than such a relaxation gives. Matching Fig. 4 to the Fig. 5 slopes would need 3.4 V at 100 Hz (above the stated 3 Vrms maximum) and 0.02 V at 15 kHz. The paper says frequency scans were made at constant voltage (p. 6, carried over to DIO on p. 7). (Values: Fig. 4 digitised from vector markers; Fig. 5 read from the image.)

One possible cause, offered as a hypothesis only, is an extra 1/f factor in the Fig. 4 amplitude. Releasing the raw lock-in signals would test it.

#### I-3: The optical model does not produce the ω signal it is used to explain (D-09, E-06, F-01, F-03, F-05)

Eq. 8 depends on θ only through sin²θ and cos²θ. With the zero-tilt solution of Eq. 6, θ ∝ E sin(ωt − δ), the optical phase follows θ² ∝ E², at 2ω. A signal at ω needs a static tilt, which the model omits. In SmZA the argument that sign-insensitivity allows a signal from oppositely tilting domains gives 2ω, and a uniform pretilt cancels between the two polarities. Hence the harmonics distinguish the phases empirically but do not by themselves identify a mechanism, and an ω signal is not by itself proof of polar order (5CB shows one). Rubbed substrates commonly leave a small pretilt, which would supply the ω term, and this is the likely reply; the paper neither includes nor measures it for NF (it mentions imperfect surfaces only for the ω signal of 5CB, p. 6). Resolution: include measured pretilt and dc bias in the model.

#### I-4: The field in the NF layer is assumed to be V/d (B-02)

Ref. [16], cited by the paper, reports screening of the applied field in NF cells by charging of the alignment layers (different NF material) [C-001]; Ref. [7] makes the same kind of correction [C-002]. With a uniform field and assumed d = 10 µm, P = 0.04 C/m², Eq. 6 predicts radian-scale tilts at 100 Hz and 0.14 V for γ1 ≤ 1 Pa·s (Topic 3), and τd of order 1 s, neither of which fits the data. A capacitance-limited rotation is a candidate explanation (hypothesis); it predicts a dependence on alignment-layer thickness.

#### I-5: The SmZA layer geometry is assigned, not measured (E-02, E-05)

"Bookshelf" and "parallel" are inferred from thermal history, stated as empirically established. Ref. [17] says it is difficult to ascertain which is which [C-004]; Ref. [9] concerns another compound [C-007]; Ref. [10] supports bookshelf on cooling [C-003]. A history dependence is shown; a dependence on layer orientation is not yet.

#### I-6: The "more than 100x" SmZA-NF comparison does not match the figures (E-07)

At the same 0.141 Vrms and 100 Hz, Fig. 5 (NF) is 1.6e-4 rad and Fig. 7 (SmZA bookshelf) 1.0e-4 rad, a ratio of about 1.6; about 30 at 2.5 kHz. Against Fig. 4 the ratio is about 30-50. At 15 kHz the SmZA signal is at the floor, so a ratio above 100 there is not excluded. The energy argument built on the factor (E-09) then lacks its starting point.

## 4. Minor and cosmetic points

- Eq. 5 prefactor should be 4/π, not π/2 (A-02).
- u0 ≃ 10^5 v depends on unstated Δε and E0 (A-04).
- Intensity formulas on p. 5-6 are wrong as printed: (1 − cos φ), not (1 − cos² φ) (B-01).
- "more than 1000x" (5CB) is 58-72 at low frequency (C-01); "roughly 1000x" (DIO N) is about 9-15 near 100 Hz (C-06); "at least 100x" (NF) is 43-63 at 61-101 Hz (D-04).
- 1/f in the nematics holds only at high frequency (C-02, C-07); its suggested causes are untested (C-04, C-08).
- No texture or dc data shown for NF (D-01).
- SmZA wave vector is normal, not parallel, to n (E-01).
- "About 10×" applies to bookshelf at low f (E-03); ω does not differ between histories at 45-60 Hz (E-04).
- Twist-energy explanation has no estimate (E-09); bent-core statement not checkable from what was read (E-10).
- Ions are dismissed without a test (F-04); "only the 2ω response" should read "dominates" (F-06).

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

[7] supports its use. [28] supports the polarisation figure. [16] supports the Δε bound in part and reports screening the paper does not carry over. [10] supports bookshelf on cooling but gives the wave vector normal to n. [17] and [9] do not establish the thermal-history rule as stated. [27] could not be read beyond its abstract. [30] abstract only; [29], [20] values and [21] not verified.

## 7. Methods

Sound: phase-sensitive detection of both harmonics over three decades; apolar reference materials; same-sample comparison of thermal histories. Gaps: conversion formula and noise floor; consistency of Figs. 4 and 5; tilt and screening in the model; SmZA geometry and repeats; no cell gap, uncertainties or data statement.

## 8. What would settle the open questions

1. Raw lock-in X, Y and Idc for Figs. 4 and 5, with voltage, temperature and cell for each (smallest set for I-2).
2. Parameters d, K, γ1, P and an absolute model overlay (smallest set for I-1).
3. Pretilt and controlled dc bias; check that φω follows them.
4. Two alignment-layer thicknesses and two gaps.
5. Independent determination of SmZA layer orientation, with repeated cycles.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-03: harmonics unambiguously distinguish mechanisms | established in part |
| F-01: qualitative agreement with torque balance | established in part |
| F-02: quantitative agreement | established in part |
| E-05: SmZA response depends on layer-normal orientation | established in part |
| D-02: ω dominates in NF | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Apolar harmonics | 1 | Supported | none | High |
| A-02 | Coefficient in Eq. 5 | 1 | Partially Supported | Minor | High |
| A-03 | Properties of the polar solution | 1 | Supported | none | High |
| A-04 | u0 ≃ 1e5 v | 1 | Partially Supported | Minor | High |
| A-05 | Field below which polar torque dominates | 1 | Supported | none | Medium |
| B-01 | Intensity formulas | 1 | Contradicted | Minor | High |
| B-02 | Uniform field V/d | 2 | Partially Supported | Major | Medium |
| B-03 | 5CB threshold | 1 | Supported | none | Low |
| C-01 | 2ω/ω above 1000 in 5CB | 1 | Contradicted | Minor | High |
| C-02 | 1/f decay of 2ω in 5CB | 1 | Partially Supported | Minor | High |
| C-03 | Non-zero ω in 5CB | 1 | Supported | none | High |
| C-04 | Flexoelectric or surface origin of ω | 2 | Unsupported | Minor | Medium |
| C-05 | DIO nematic behaves like 5CB | 1 | Supported | none | Medium |
| C-06 | ω 1000x below 2ω in DIO | 1 | Contradicted | Minor | High |
| C-07 | 1/f decay of 2ω in DIO | 1 | Partially Supported | Minor | Medium |
| C-08 | Cause of the weaker 1/f in DIO | 2 | Unsupported | Minor | Medium |
| D-01 | No texture change in NF below 3 Vrms | 1 | Cannot Evaluate | Minor | Medium |
| D-02 | ω dominates in NF | 2 | Supported | none | High |
| D-03 | Eq. 6 sufficient for NF | 2 | Partially Supported | Major | High |
| D-04 | 2ω at least 100x below ω | 1 | Contradicted | Minor | High |
| D-05 | φω decreases as 1/ω | 2 | Contradicted | Major | High |
| D-06 | High-frequency drop-off modelled by Eqs. 3 and 6 | 2 | Partially Supported | Major | High |
| D-07 | Phase lag as demonstration of Eq. 6 | 2 | Partially Supported | Major | High |
| D-08 | Linear voltage dependence in NF | 2 | Supported | none | High |
| D-09 | Eq. 6 predicts linear optical response | 2 | Contradicted | Major | High |
| E-01 | SmZA wave vector | 1 | Contradicted | Minor | High |
| E-02 | Thermal history selects geometry | 2 | Partially Supported | Major | High |
| E-03 | Dielectric about 10x polar | 1 | Partially Supported | Minor | Medium |
| E-04 | Reduced response in parallel state | 2 | Partially Supported | Minor | Medium |
| E-05 | Orientation of layer normal controls response | 2 | Partially Supported | Major | High |
| E-06 | Polar ω signal with zero mean P | 2 | Unsupported | Major | High |
| E-07 | SmZA polar response 100x below NF | 2 | Contradicted | Major | High |
| E-08 | SmZA polarisation about 50% below NF | 1 | Supported | none | Medium |
| E-09 | Twist cost explains small polar effect | 2 | Unsupported | Minor | Medium |
| E-10 | Weak linear response in SmC*A and SmCPA | 1 | Cannot Evaluate | Minor | Low |
| F-01 | Qualitative agreement with torque balance | 2 | Partially Supported | Major | High |
| F-02 | Quantitative agreement | 2 | Partially Supported | Major | Medium |
| F-03 | Harmonics distinguish mechanisms unambiguously | 2 | Partially Supported | Major | High |
| F-04 | Ions are not a major contributor | 2 | Unsupported | Minor | Medium |
| F-05 | Screening test for polar order | 2 | Partially Supported | Major | Medium |
| F-06 | Only 2ω in the paraelectric phase | 1 | Contradicted | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Adaka et al. 2024 [16] | full_text | confirmed |
| C-002 | Chen et al. 2021 [7] | full_text | confirmed |
| C-003 | Chen et al. 2023 [10] | full_text | confirmed |
| C-004 | Gleeson et al. 2025 [17] | full_text | confirmed |
| C-005 | Badu et al. 2026 [28] | full_text | confirmed |
| C-006 | Máthé et al. 2025 [27] | abstract | confirmed |
| C-007 | Paul et al. 2025 [9] | full_text | confirmed |
| C-008 | Heppke et al. 1999 [30] | abstract | confirmed |
| C-009 | Bogi and Faetti 2001 [20] | metadata | unverified |
| C-010 | BenchChem guide [21] | none | unverified |
| C-011 | Lagerwall 1999 [29] | none | unverified |

## Appendix C: Limits of this review

- Refs [7], [10], [16], [17], [28] were read as arXiv preprints; published versions not opened.
- [27] read as abstract only (publisher and repository unreachable). [29] (book), [20] full text, [21], [1], [14], [18] not opened.
- Figs. 3, 5, 7 were read from raster images; uncertainties as given in the extraction.
- No raw data; cell gap not given, so model magnitudes rest on assumed values.
- Textbook 5CB constants in B-03 are from recall and not verified, so its confidence is Low.
- The wrong-harmonic argument assumes the director stays in the x-z plane with Eq. 8 optics; a twisted or azimuthally rotating state would need a different optical calculation.
