# Review of "Magnetic control of reflectionless states and an intrinsic-mode exceptional point in a magnon-phonon coupling system"

| | |
|---|---|
| Paper | arXiv:2610.41851v1 |
| Notices on the paper | none found on the arXiv page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports one-port microwave reflection from a FeGaB film on a surface-acoustic-wave resonator. It claims two magnetic-field-tuned reflectionless states with a -2pi phase winding, and an exceptional point of the magnon-phonon eigenmodes reached by rotating the field. The near-zeros of reflection are measured and the winding and a phase-step reversal support a zero crossing the real axis near 190 Oe. The exceptional point is not shown: the eigenvalues are reconstructed from fits that are not supplied, the measured double minimum offered in support (0.9 MHz apart) is not the eigenmode splitting (12 to 15 MHz in the paper's own Fig. 4e), and the model as printed does not produce that double minimum.

**In plain language.** A small chip can be set with a magnet so that it reflects almost none of a microwave signal at particular frequencies, and the data show this. The paper also says that turning the magnet takes the device through a special point where two of its modes merge. That second statement rests on a model fit that readers cannot inspect, and the one small measured feature offered for it is not what the model predicts.

## 2. What the paper establishes

- Reflection minima below 0.001 in amplitude at 195 and 400 Oe (C-01), against about 0.013 without magnetic resonance.
- Zero contours, Argand loci and abrupt phase steps consistent with zeros on or near the real axis (C-05, C-06, C-07).
- A -2pi winding on one measured loop (C-10); unwrapped, the phase step also reverses between 185 and 195 Oe and exceeds pi at 185 Oe (C-08), an independent sign that the zero crosses the axis there.
- Parameters this review infers from Fig. 4 reproduce the measured reflectionless frequencies at the model's two detunings (methods, Topic 3).
- A shallow double minimum at ±330 Oe, absent at -500 Oe (E-01).
- The model's algebra and its three spectra (A-01, A-02), and within the model a zero that crosses the axis twice (D-01) and no reflection-zero exceptional point (D-03).

The use of complex data, not only dip depth, to identify the zeros is a sound method.

## 3. Main problems

### 3.1 Critical

#### I-1: The exceptional point is not demonstrated (E-10, E-02, E-07)

Fig. 4e-f are computed from fitted g and damping rates; the fits (S7) are absent and no uncertainties are given. The fitted g does sit on either side of 11.1 MHz between 10 and 15 degrees, but this cannot be checked. The measured feature, the loss of the double minimum, has a 0.9 MHz spacing and is not the eigenmode splitting. The fitted g (14.3 MHz) does exceed the paper's threshold, half the dissipation-rate difference (11.1 MHz), but the double minimum does not show it; the text's 'difference' should read half the difference. This verdict rests on the material supplied; S7 could change it. What would resolve it: per-angle fits of the measured complex S11 with residuals and uncertainties, showing g - |km - kp|/2 resolved from zero on both sides.

### 3.2 Major

#### I-2: The model is not shown to describe the data (B-03, E-06)

No data-model overlay or fit values are given. With km = 48.8 and kp = gamma/2 = 26.6 MHz, inferred by this review from Fig. 4d and 4f, Eq. (2) reproduces the reflectionless frequencies, but as printed gives -27 to -20 dB at resonance against -34 dB measured. An overall amplitude factor of about 0.45, not stated in the paper, would close most of that gap; it would not produce the 0.9 MHz double minimum. With damping fixed, the model also does not give the 7 dB difference between the 0 and 5 degree traces. The authors' unshown fit may differ, which is why the overlay is needed.

#### I-3: The field-to-detuning picture and the independence of the two controls (D-02, F-01)

The reflectionless states themselves are measured at both fields. The drawn magnon line, about 0.45 to 0.6 MHz/Oe, is about 4.7 to 6 times shallower than the 2.8 MHz/Oe lower bound for a saturated film with g near 2 (this review's derivation). No magnetization data are given. No phase reversal or winding is shown across the second zero at 400 Oe. The paper also says the reflectionless pair changes with angle, so the two controls are not shown to be independent.

#### I-4: Angle control of the coupling (E-09)

The spectra change strongly with angle. The fitted g(theta) falls far faster than the cos 2theta driving-field law of Ref. [46] suggests (12.4 MHz expected at 15 degrees if the magnetization follows the field, 8.5 plotted), and the fits are not shown.

#### I-5: Anticrossing (C-04)

The data show a 0.2 dB, 0.9 MHz double minimum, not a pronounced avoided crossing gap.

## 4. Minor and cosmetic points

- C-02: "<-70 dB" at 400 Oe; Fig. 2d shows about -63 dB.
- C-03: "-22.8 dB" at 330 Oe; Figs. 2d and 4a show -34 dB.
- C-09: saturation is asserted without a magnetization loop.
- D-04: model and data phases agree only qualitatively.
- E-04: the -15 degree trace still shows two features.
- E-05: the attribution of the angular anisotropy to film non-uniformity is not measured; no conclusion rests on it.
- E-08: plotted splittings need a threshold of 12.5 MHz, not 11.1; Fig. 4f is labelled GHz for MHz values.
- F-02: the Abstract says the results "establish" a sensing and wave-control platform; no such measurement is reported, and the Conclusion words it only as potential.
- B-02, C-11: Q and the angle dependence of the reflectionless states are in the missing supplement.
- Fig. 4d-f show only positive angles although -20 to 20 degrees were measured.

## 6. References

Refs. [46], [10], [36] and [35] support the statements they are cited for; [31] was checked from its abstract. Zero-reflection states tuned in a magnonic system were reported by Qian et al. (C-006), not cited.

## 7. Methods

Complex-S11 analysis of the zeros is sound. Calibration, noise floor and repeats are not reported; the bare resonator is already near critical coupling; fits, uncertainties and overlays are absent; the drawn magnon dispersion is unsupported; supplement and data are unavailable (see 05_methods.md).

## 8. What would settle the open questions

1. Per-angle complex fits with overlays, parameters, uncertainties and correlations (smallest set for the Critical finding, with item 2).
2. Field-swept data at every angle, with finer steps from 10 to 15 degrees.
3. Magnetization loop and FMR dispersion of the film.
4. Phase and winding at the second crossing near 400 Oe.
5. Calibration, noise floor, repeats, and the supplement.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: one model connects measured S11 to zeros and eigenmodes | established in part |
| C-01: near-zero reflection at two fields | established |
| C-10: -2pi winding | established |
| D-02: field drives a zero across the axis, two tunable RLs | established in part |
| E-09: rotation tunes g | established in part |
| E-10: intrinsic-mode exceptional point | not established |
| F-01: independent two-dimensional control | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Eq. (2) and three spectra | 1 | Supported | none | High |
| A-02 | EP thresholds | 1 | Supported | none | High |
| B-01 | SH-SAW resonance | 1 | Supported | none | Medium |
| B-02 | Quality factor | 1 | Cannot Evaluate | Minor | Low |
| B-03 | Model connects measured S11 | 2 | Partially Supported | Major | Medium |
| C-01 | Near-zero reflection | 2 | Supported | none | Medium |
| C-02 | Below -70 dB | 1 | Contradicted | Minor | Medium |
| C-03 | Gap dip depth | 1 | Contradicted | Minor | High |
| C-04 | Pronounced anticrossing | 2 | Contradicted | Major | High |
| C-05 | Zero contours | 2 | Supported | none | Medium |
| C-06 | Argand trajectories | 2 | Supported | none | Medium |
| C-07 | Sharp phase steps | 2 | Supported | none | Medium |
| C-08 | Phase change above pi | 1 | Supported | none | Medium |
| C-09 | Reversal not from magnetization | 2 | Unsupported | Minor | Medium |
| C-10 | Phase winding | 2 | Supported | none | Medium |
| C-11 | RL gap vs angle | 2 | Cannot Evaluate | Minor | Low |
| D-01 | Model zero trajectory | 1 | Supported | none | High |
| D-02 | Field drives zero across axis | 2 | Partially Supported | Major | Medium |
| D-03 | No zero EP at resonance | 1 | Supported | none | Medium |
| D-04 | Model phase matches data | 2 | Partially Supported | Minor | Medium |
| E-01 | Double minimum at 330 Oe | 1 | Supported | none | High |
| E-02 | g exceeds rate difference | 2 | Unsupported | Major | Medium |
| E-03 | g set by driving field | 1 | Supported | none | High |
| E-04 | Doublet disappears above 10 degrees | 2 | Partially Supported | Minor | Medium |
| E-05 | Anisotropy from non-uniform film | 2 | Unsupported | Minor | Medium |
| E-06 | Model reproduces data | 2 | Partially Supported | Major | Medium |
| E-07 | g crosses intrinsic threshold | 2 | Cannot Evaluate | Major | Medium |
| E-08 | Reconstructed eigenvalues | 1 | Partially Supported | Minor | Medium |
| E-09 | Rotation tunes g | 2 | Partially Supported | Major | Medium |
| E-10 | Intrinsic-mode EP | 2 | Unsupported | Critical | Medium |
| F-01 | Independent two-dimensional control | 2 | Partially Supported | Major | Medium |
| F-02 | Vector sensing platform | 2 | Unsupported | Minor | High |
| F-03 | Todaka prior work | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Dreher et al. 2012 | full_text | confirmed |
| C-002 | Sweeney, Hsu, Stone 2020 | full_text | confirmed |
| C-003 | Todaka et al. 2026 | full_text | confirmed |
| C-004 | Kunstle et al. 2025 | full_text | confirmed |
| C-005 | Chen et al. 2026 | abstract | confirmed |
| C-006 | Qian et al. 2023 | abstract | confirmed |

## Appendix C: Limits of this review

The supplement (S1-S7) was not available. No data files. Figure values were read from plots. Model parameters in I-2 are inferred, not the authors' fit, and the Kittel bound in I-3 assumes a saturated, uniform film with g near 2. The E-10 verdict could change with the supplement. Most background references were not checked. No human has checked this review.
