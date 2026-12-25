# Review of "Strongly anisotropic non-Kramers electron spin as a quantum coherence probe of angular fluctuations"

| | |
|---|---|
| Paper | arXiv:2609.03989v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures Hahn-echo coherence of Tb3+ in a CaWO4 crystal and finds T2 far shorter at low temperature than a spin-bath model allows. It adds dephasing from fluctuations of the crystal's orientation, shows that running a nearby pump and loosening the insert shorten T2, and proposes the spin as an angle-noise probe. The excess dephasing over the bath model and its sensitivity to mechanical disturbance are well shown. The quantitative account is weaker than stated: the echo formula lacks a factor of one half, the decay-time convention conflicts with a figure, several fitted angular amplitudes are smaller than the phonon term they should contain, and the model has more than two parameters and misses one data series by about three. The angular-jitter picture remains a plausible leading explanation, not an established quantitative one.

**In plain language.** A very direction-sensitive atom in a crystal loses its quantum "memory" faster than known magnetic disturbances would explain. Shaking the equipment makes it worse, so vibration is part of the story. The numbers given for how much the crystal shakes are rough, and some do not agree with each other.

## 2. What the paper establishes

- Echo coherence of Tb3+:CaWO4 measured over about 2.5-9.8 K and 1-12 kG (A-01, A-02).
- A described spin Hamiltonian, linewidth model and concentrations that fit the CW and field-sweep data (A-03, A-04, A-05, A-07, A-08).
- A plateau near 100-180 us far below 2T1 at low temperature, and T2 below 2T1 at high temperature (B-04, B-05).
- A spin-bath model built from measured and literature inputs exceeds the data by about 4-9 times below 5 K and has the wrong high-field behaviour (B-07, B-08, B-09, B-10, B-12). This is a careful and useful baseline.
- Switching on a pump shortens T2 reversibly, and tightening the insert changes it (C-01, C-04).
- The geometric argument that anisotropy turns orientation noise into dephasing, and its suppression at the clock transition (F-05, F-06); NV precedent for phonon-limited T2 (D-09).

## 3. Main problems

### 3.1 Critical

None. Every headline claim has a narrower form that stands.

### 3.2 Major

#### I-1: The echo formula and time convention leave the angular amplitudes uncertain (D-01, D-02, E-01)

Eq. (8) omits the 1/2 of Gaussian dephasing. Converting the cited result [C-001] to the paper's one-sided spectral density (the one its own rms-amplitude formula uses) gives an exponent half as large, so the fitted amplitude and the noise density are sqrt(2) larger than printed (about 2.5 microdegrees and 51 n deg per root Hz). Separately, the stated fit exp(-(2 tau/T2)^beta) reaches 1/e at tau = T2/2, while the curves of Fig. 4b reach it near tau = T2. The formulae elsewhere use 2 tau, so the axis may simply be mislabelled, which would be harmless; if the fit used tau, T2 and the amplitude change by another factor of two. The paper does not allow the two to be told apart. The quoted lower bound of 10 n deg per root Hz also comes from a total amplitude, not an external one. Resolution: restate the formulae and fit variable and refit.

#### I-2: The model's quantitative reach is overstated (D-04, D-05, D-06)

"Two free parameters" is followed by a second external amplitude below 4 K, two tightness-dependent values and per-setup values. In Fig. 19a the model is about three times above the data near 1-2 kG. With the stated alpha_ph and T1 law, the phonon term alone is 0.86 and 2.6 microdegrees at 6.35 and 7 K, above fitted totals of 0.5 and 1.4 (tightened), so several quoted external parts cannot be obtained by quadrature subtraction. At 7.5 K it is 5.4 against 3.8 in the text (about 4.8 in Fig. 19d). Resolution: a single joint fit with declared parameters, residuals and uncertainties.

#### I-3: The field dependence is not monotonic (B-06)

T2 does not fall monotonically: several series are flat and the 6.5 K series jumps by more than its plotted error bars. Sec. III B says "mostly", but the abstract and conclusion do not. A downward trend in some series survives, and the contrast with the rising bath model stands. Resolution: a slope of 1/T2 against field, with uncertainty, for each series.

#### I-4: The spectrum is assumed (D-03)

The quoted beta = 1.8 +/- 0.3 is not plotted, and Fig. 15 shows mostly 1.1-1.7 below 6 K. No multi-pulse measurement tests 1/f. Resolution: dynamical-decoupling noise spectroscopy.

#### I-5: Dominance and sensing performance are inferred, not tested (C-02, F-01)

The pump and tightness tests show that mechanical changes move T2 by tens of percent. They do not remove the baseline rate, and no independent motion measurement exists. The quoted "resolution" is the noise inferred to be present; no known angular signal was applied. Resolution: an isolation run that lifts the plateau, and a calibrated vibration or rotation input.

## 4. Minor and cosmetic points

- The high-temperature Orbach amplitude rises with field, but its three points extrapolate to a negative intercept rather than showing the proportionality Eq. (10) assumes (D-07).
- The statement that this field growth selects an angular phonon pathway does not follow: a quasi-static 1/f form does not describe fluctuations on a phonon or excited-state time scale [C-004, C-005]. The paper itself calls the origin assumed and in need of a first-principles derivation (D-08).
- T1 follows the published law only within about a factor of two (B-01); orientation scatter exceeds the 0.05 K band (B-03).
- The rocking-curve comparison was not checkable (A-06); flip-angle data are not shown (B-11).
- Equal signal-to-noise does not exclude pump-induced phase or field noise (C-03).
- Field-noise argument ignores transverse components, though its conclusion holds (E-02). The bound borrowed from ref. 30 does not follow (E-03, [C-003]). Shot-by-shot magnitude averaging is not stated (E-04, [C-002]).
- Unmodelled baths are dismissed without numbers (E-05); "always" dominant needs unlimited field (F-03).
- The 5 n deg floor and the laboratory vibration floor have no derivation or source (F-02, F-04).
- Fig. 4b traces are offset horizontally by 50 us, not stated in the caption.

## 6. References

Ref. 51 supports the form but not the prefactor of the noise formula. Ref. 30 does not supply a field-noise bound. Refs. 22, 52 and 53 support narrower statements. Refs. 5 and 40 support their use. Ref. 28 reports accelerometer and Hahn-echo checks of pulse-tube vibration [C-010]. Ref. 47 (T1 coefficients) could not be read; refs. 10 and 48 were not opened.

## 7. Methods

Bath characterization with uncertainties and the modulation cut-off are sound. Gaps: fit procedure and residuals, spectral convention and time variable, independent vibration measurement, and no data or code statement.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. State the fit variable, correct Eq. (8), and refit (I-1).
2. Release T2(T, Br, setup) data and code; fit jointly with residuals (I-2).
3. Dynamical-decoupling spectroscopy (I-4).
4. Isolation and calibrated-excitation runs with accelerometer data (I-5).
5. A fitted field slope for each series (I-3), and the Orbach amplitude at more fields.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: first coherence measurements | established |
| A-02: T2 mapped over T and Br | established |
| B-05: low-temperature plateau | established |
| B-06: monotonic fall with field | established in part |
| B-07: bath model overestimates T2 | established |
| B-08: bath model wrong with field | established |
| C-01: pump changes T2 | established |
| C-02: mechanical origin of dominant part | established in part |
| D-04: two-parameter model reproduces all | established in part |
| E-01: 36 n deg per root Hz | established in part |
| F-01: angular probe resolution | established in part |
| F-05: applies to anisotropic spins | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | First coherence measurements | 1 | Supported | none | Low |
| A-02 | T2 mapped over T and Br | 1 | Supported | none | High |
| A-03 | Axial g-tensor by symmetry | 1 | Supported | none | Medium |
| A-04 | Resonance positions | 1 | Supported | none | High |
| A-05 | Inhomogeneous linewidth model | 1 | Supported | none | Medium |
| A-06 | Mosaicity against X-ray rocking curves | 1 | Cannot Evaluate | Minor | Low |
| A-07 | Static spread versus dynamic jitter | 1 | Supported | none | High |
| A-08 | Terbium concentration | 1 | Supported | none | Medium |
| B-01 | Agreement of T1 with the published law | 1 | Partially Supported | Minor | Medium |
| B-02 | First pulsed T1 | 1 | Supported | none | Low |
| B-03 | T1 independent of orientation | 1 | Partially Supported | Minor | High |
| B-04 | T2 below 2T1 at high temperature | 1 | Supported | none | High |
| B-05 | Low-temperature plateau | 1 | Supported | none | High |
| B-06 | Monotonic fall of T2 with field | 2 | Partially Supported | Major | High |
| B-07 | Standard model overestimates T2 | 2 | Supported | none | Medium |
| B-08 | Model has the wrong field dependence | 2 | Supported | none | High |
| B-09 | No spin-bath adjustment gives the field trend | 2 | Supported | none | Medium |
| B-10 | Instantaneous-diffusion limit | 1 | Supported | none | Medium |
| B-11 | Flip-angle test | 1 | Cannot Evaluate | Minor | High |
| B-12 | Direct flip-flops negligible | 1 | Supported | none | Medium |
| C-01 | Pump on and off | 2 | Supported | none | Medium |
| C-02 | Mechanical origin of the dominant contribution | 2 | Partially Supported | Major | Medium |
| C-03 | SNR excludes instrumental artefacts | 2 | Partially Supported | Minor | Medium |
| C-04 | About twice the noise when loosened | 2 | Supported | none | Medium |
| D-01 | Echo attenuation for 1/f angular noise | 2 | Contradicted | Major | High |
| D-02 | Stretched-exponential convention | 1 | Partially Supported | Major | Medium |
| D-03 | Exponent justifies 1/f noise | 2 | Unsupported | Major | Medium |
| D-04 | Two-parameter model reproduces everything | 2 | Partially Supported | Major | High |
| D-05 | Only two free parameters | 2 | Partially Supported | Major | High |
| D-06 | Per-setup split into external and phonon parts | 2 | Contradicted | Major | High |
| D-07 | Orbach amplitude linear in sensitivity | 2 | Partially Supported | Minor | Medium |
| D-08 | Field growth selects the angular phonon pathway | 3 | Unsupported | Minor | Medium |
| D-09 | NV precedent | 1 | Supported | none | Medium |
| E-01 | 36 n deg per root Hz | 2 | Partially Supported | Major | Medium |
| E-02 | Field noise would fall with Br | 2 | Partially Supported | Minor | High |
| E-03 | Field-noise bound from ref. 30 | 1 | Unsupported | Minor | High |
| E-04 | Phase noise excluded by magnitude detection | 1 | Unsupported | Minor | Medium |
| E-05 | Unmodelled bath improbable | 2 | Partially Supported | Minor | Medium |
| F-01 | Angular probe with tens of n deg per root Hz | 2 | Partially Supported | Major | Medium |
| F-02 | Floor near 5 n deg per root Hz | 2 | Unsupported | Minor | Medium |
| F-03 | Angular noise can always be made dominant | 2 | Partially Supported | Minor | High |
| F-04 | 0.06 nm below lab floors | 2 | Unsupported | Minor | Medium |
| F-05 | Applies to any anisotropic spin | 1 | Supported | none | High |
| F-06 | Clock transition protects | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ithier et al. 2005 | full_text | confirmed |
| C-002 | Tyryshkin et al. 2006 | full_text | confirmed |
| C-003 | Ross et al. 2019 | full_text | confirmed |
| C-004 | Bar-Gill et al. 2013 | full_text | confirmed |
| C-005 | Mondal and Lunghi 2023 | abstract | confirmed |
| C-006 | Le Dantec et al. 2021 | full_text | confirmed |
| C-007 | Louchet-Chauvet and Chaneliere 2022 | full_text | confirmed |
| C-009 | Breen and Copland 1968 | metadata | unverified |
| C-010 | Kalra et al. 2016 | full_text | confirmed |

## Appendix C: Limits of this review

- Refs. 47, 48, 10 and 12 were not read; the T1 coefficients and g-values are unchecked.
- No raw data or code is available; the model was not re-run. Checks are recomputations and readings from figures.
- Priority claims rest on limited web searches.
- Full-text reading of C-004 and C-006 was of selected passages.
