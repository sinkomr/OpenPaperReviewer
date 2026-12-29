# Review of "High-Harmonic Electrically Driven Spin Resonance by Quantum Spin Torques"

| | |
|---|---|
| Paper | arXiv:2612.34505v1 (listed as Phys. Rev. Lett. 137, 246703, published version not opened) |
| Notices on the paper | none found on the arXiv listing; publisher page not reachable |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports resonances of a pentacene spin in an ESR-STM when the rf drive is at one half, and one third, of the Larmor frequency, and attributes them to nonlinear spin torque from a modulated tunnel junction. The second-harmonic resonance is well shown: it tracks the field at five frequencies and has its own spatial map and bias dependence. The third harmonic is a weak feature at a single drive frequency. The mechanism is plausible but not isolated: the main text reports no measurement or filtering of harmonics in the applied rf signal (though the bias data make these unlikely to dominate the second harmonic), and the supporting model is qualitative and gives no third harmonic. Several statements on bias dependence and model agreement are stronger than the plotted data.

**In plain language.** A single molecule's spin responds when shaken at half its natural frequency, which the data show clearly. A response at one third is seen only faintly. The paper says the tunneling current itself creates these extra frequencies. It does not measure whether the signal generator supplied some of them, although the voltage dependence suggests this is not the main source of the half-frequency response.

## 2. What the paper establishes

- A second-harmonic resonance at half the Larmor frequency, with two linear field-frequency lines (A-01, A-03).
- A 2f bias dependence that does not follow 1f (Fig. 4b,c), which makes a harmonic in the drive an unlikely main source of the 2f signal (our inference; assumes linear response).
- A 2f resonance at 2.59 T from 36.3 GHz drive, above the stated first-harmonic reach of the setup (A-05).
- Matching 1f and 2f spatial resonant slices (C-02), and a sign reversal of the symmetric component with bias (D-04), consistent for 1f with earlier work on this system (D-05).
- Algebraically and in the model, a squared modulated coupling drives both torques at 1f and 2f, without motion (E-01, E-03), with a stated tip-angle dependence as a prediction (E-07).
- Done well: the resonance condition is tested over several frequencies, raw spectra are shown, and a mechanical origin is examined with constant-height maps.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The mechanism is stated more firmly than shown (C-04, C-06, F-01)

The model supplies 2f through a modulation amplitude whose value is in the unread supplement, and it does not produce 3f (p. 5). No measurement separates the proposed picture from the alternatives, and no quantum dot was measured. The main text also reports no spectral-purity measurement or filter. The authors can answer much of this last point for 2f from their own data: a generator or line harmonic would drive ordinary spin resonance with the 1f bias dependence, whereas the 2f/1f ratio varies several-fold with bias and ΔIs differs in sign at -250 mV (Fig. 4b,c; assumes linear response to a weak tone). The paper does not make this argument, and it is weak for the noisy 3f data. The 72.6 GHz resonance also lies above the stated 40 GHz bandwidth, where attenuation is not reported. So "explained by" holds for 2f as a viable qualitative account; 3f and the extension to quantum dots remain open. Resolution: low-pass filtering after the source, a bound on harmonics at the junction, and a model that gives 3f.

#### I-2: The third harmonic is shown at one drive frequency, and its source is assigned by default (A-02, E-04)

The 3f signal is about 5 % of 1f, at one drive frequency (6.00 GHz). It is seen across several biases (Fig. 4b,c, scattered), but with no frequency or power dependence. A source harmonic of a few percent could be of this order (judgement, not a measurement of this setup), although the 3f ΔIs does not follow the 1f bias dependence, which counts against that being all of it. That the model lacks a 3f peak does not show that higher junction nonlinearities cause it. Resolution: 3f at several frequencies and powers, with filtering.

#### I-3: The common-mechanism reading of the bias data outruns them for 3f (D-02, D-06)

3f was measured only within ±300 mV, so it has no data near the SUMO. The 2f and 3f maxima sit at low bias where the dI/dV of Fig. 1e, at another setpoint, is small. 1f and 2f share sign changes, so the two-torque reading is reasonable for them. The 3f ΔIs also changes sign, but from scattered points, and the modulated-hopping model offered for both torques gives no 3f. Resolution: constant-height bias series for all three harmonics over the full range.

#### I-4: The model comparison omits visible disagreements (E-05)

Measured 1f ΔIa is about four times larger at negative than positive bias (6.35 against 1.65 pA) while the simulation is symmetric; measured ΔIa turns negative at high bias and the simulation does not; the large simulated positive-bias ΔIs lobe (+12 to +16 %) is not seen. The model reproduces onset-related maxima and the negative-bias sign change. Resolution: overlay at matched conditions with parameters fixed from 1f.

## 4. Minor and cosmetic points

- A-04: the 16 mT tip field for 2f largely follows from the free slope; with the slope fixed at 14.15 GHz/T it is about -3 mT (±2 from scatter, about ±5 from the 1f slope).
- C-03: the maps do not exclude a drive harmonic; the bias data largely do for 2f, and the paper should say so or bound it.
- D-03: retraction as the cause of the shift is stated without height data.
- E-02: linear field-frequency lines follow from the resonance condition; the simulation is at -900 mV, the data at -450 mV.
- F-03: "isolate" needs a harmonic bound.
- B-01: one 2f point near 45 mV lies above the 1f point, against "larger for all Vrf".
- B-02: no exponent is fitted; the ratio saturates.
- B-03: "up to 20 %" is the maximum of one sweep. Fig. 4b,c give 0.44 at -150 mV and 0.56 at -100 mV, and the Fig. 3d,e maps (fixed-field pixel values) give 0.6-0.9 at 650 mV where Fig. 3b has about 17 %. Conditions differ and the paper does not reconcile them.
- B-04: the quantum-dot comparison is between different quantities.
- C-01: the displacement estimate is in the supplement (not evaluated).
- C-05: quantum-dot harmonics are not all multiphoton.
- E-06: the sign reversal is shared at negative bias only.
- The y-axis of Fig. 3b reads "2ff".
- No counts of molecules or tips, no amplitude uncertainties, no data statement.

## 6. References

[33] supports the 1f regime assignment. [26] supports the theoretical possibility of transport harmonics. [21] supports a sizeable 2f response in a quantum dot but not the comparison as worded. [23] supports its use. [25] supports the model basis; the preprint read does not discuss harmonics. [24] is general time-dependent transport. [35] gives adatom displacements, not pentacene. [38] supports the 1-40 GHz range. The supplement [36] could not be read.

## 7. Methods

Frequency-field tests, lineshape fitting with visible raw features and constant-height maps are sound. The gaps are drive spectral purity and per-frequency calibration, no tip-height record in the bias series, a qualitative model, and no sample counts or data statement.

## 8. What would settle the open questions

1. Low-pass filters after the source, with 2f and 3f remeasured (smallest step for I-1 and I-2).
2. 3f at several frequencies and powers.
3. z(Vdc) or constant-height bias series over ±750 mV for all harmonics.
4. Model with parameters fixed from 1f, overlaid on 2f data.
5. Calibrated Vrf per frequency and a table of molecules and tips.

No finding is rated Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: second-harmonic driving | established |
| A-02: third-harmonic driving | established in part |
| C-04: explained by modulated barrier and spin-dependent tunneling | established in part |
| D-06: first and higher harmonics driven by both torques | established in part |
| F-01: novel mechanism for molecules and quantum dots | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Second-harmonic resonance | 2 | Supported | none | Medium |
| A-02 | Third-harmonic resonance | 2 | Partially Supported | Major | Medium |
| A-03 | Slopes of the two resonance lines | 1 | Supported | none | High |
| A-04 | Cause of the different tip fields | 2 | Unsupported | Minor | Medium |
| A-05 | Second harmonic beyond the setup bandwidth | 2 | Supported | none | Medium |
| B-01 | Ordering and growth of the two amplitudes | 1 | Partially Supported | Minor | High |
| B-02 | Power-law argument for nonlinearity | 1 | Partially Supported | Minor | Medium |
| B-03 | Size of the second-harmonic response | 2 | Partially Supported | Minor | Medium |
| B-04 | Comparison with quantum dots | 2 | Partially Supported | Minor | High |
| C-01 | Size of motion needed to mimic the signal | 2 | Cannot Evaluate | Minor | Medium |
| C-02 | Similar spatial maps | 1 | Supported | none | Medium |
| C-03 | Electron transport as the source of the nonlinearity | 2 | Partially Supported | Minor | Medium |
| C-04 | Explanation by barrier modulation and spin-dependent tunneling | 2 | Partially Supported | Major | Medium |
| C-05 | Contrast with quantum-dot harmonics | 2 | Partially Supported | Minor | High |
| C-06 | Not higher-order photon excitation | 2 | Partially Supported | Major | Medium |
| D-01 | Common field window | 1 | Supported | none | High |
| D-02 | Similar trend peaking at the orbital onsets | 2 | Partially Supported | Major | High |
| D-03 | Cause of the shift to lower bias | 2 | Unsupported | Minor | Medium |
| D-04 | Sign reversal of the symmetric component | 1 | Supported | none | Medium |
| D-05 | Sign reversal marks field-like to damping-like crossover | 2 | Supported | none | Medium |
| D-06 | All harmonics driven by both torques | 2 | Partially Supported | Major | Medium |
| E-01 | Both torques can drive 1f and 2f in the model | 1 | Supported | none | High |
| E-02 | Agreement with measured spectra | 2 | Partially Supported | Minor | Medium |
| E-03 | Spin-polarized transport alone suffices | 1 | Supported | none | Medium |
| E-04 | Third harmonic from higher junction nonlinearities | 2 | Unsupported | Major | Medium |
| E-05 | Simulated bias dependence captures the trend | 2 | Partially Supported | Major | High |
| E-06 | Sign change reproduced on approaching both orbitals | 2 | Partially Supported | Minor | Medium |
| E-07 | Predicted tip-angle dependence | 1 | Supported | none | Medium |
| F-01 | A novel, broadly applicable mechanism | 3 | Partially Supported | Major | Medium |
| F-02 | Current-driven harmonics not shown before | 2 | Supported | none | Low |
| F-03 | Single-spin junctions isolate the tunneling nonlinearity | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kovarik et al., Science 2024 [33] | full_text (preprint) | confirmed |
| C-002 | Scarlino et al., PRL 2015 [21] | full_text (preprint) | confirmed |
| C-003 | Seifert et al., Sci. Adv. 2020 [35] | full_text (preprint) | confirmed |
| C-004 | Ruckert et al., PRR 2026 [26] | full_text (preprint) | confirmed |
| C-005 | Stehlik et al., PRL 2014 [23] | full_text (preprint) | confirmed |
| C-006 | Reina-Gálvez et al., PRB 2023 [25] | full_text (preprint) | confirmed |
| C-007 | Jauho et al., PRB 1994 [24] | full_text (preprint) | confirmed |
| C-008 | Seifert et al., PRResearch 2020 [38] | full_text (preprint) | confirmed |
| C-009 | Supplementary material [36] | none | unverified |

## Appendix C: Limits of this review

- The supplement [36] was not obtained (publisher HTTP 403; no arXiv ancillary files). Methods, raw bias spectra, field maps, the displacement estimate and simulation parameters were not seen; it may answer points raised here, including drive harmonics.
- The published journal version was not opened.
- All sources were read as arXiv preprints, several only in the relevant passages.
- Values read from figures carry the stated reading uncertainties; map values come from colour-bar inversion of a rendered page.
- References not listed above were not checked. No data were available for reanalysis.
