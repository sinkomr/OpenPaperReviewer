# Review of "Experimental Bias-tunable Thermal Rectification in an Al/Mo/n-Si Schottky Heterostructure"

| | |
|---|---|
| Paper | arXiv:2612.16164, v1 (10 Dec 2026) |
| Notices on the paper | none found (arXiv landing page checked 2026-12-12; the listed journal DOI 10.1007/s00339-026-10611-4 did not yet resolve and has no Crossref record) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da) |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper cuts chips from a commercial Schottky rectifier, shows they are an Al/Mo layer on single-crystal Si, measures a two-terminal resistance about four times higher in reverse polarity, and reports that, when the chip is clamped between a heated and an unheated Cu plate, the plate-to-plate temperature difference and the rear-plate rise time are about 15% larger with the Al face on the hot plate. It calls this partial thermal rectification of the heterostructure, adds a single forward-biased run (rise time 7% shorter) as evidence that bias tunes it, and reports an effective Seebeck coefficient of about -12 μV/K. The measurements themselves are reproducible over remounts and the arithmetic checks out. What does not hold is the attribution to the heterostructure. The single most important reason: the specimen is 0.46 mm of Si with a thermal resistance of only ≈ 0.15-0.20 K/W and a diffusion time of ≈ 3 ms, while the measured temperature drops (36-43 K) and rise times (70-90 s) are those of the plates and the dry contacts; no control or heat-flow measurement separates the specimen from them. The bias claim rests on one run-set with an unstated current and no control.

**In plain language.** The authors heated a small silicon chip with a metal coating from one side and then the other, and found that heat seemed to pass about 15% more easily in one direction. But the chip itself conducts heat so well that almost all of the measured temperature drop must be at the places where it touches the metal plates, so the difference most likely comes from those contacts rather than from the chip. Passing an electric current made only a small change that could have other causes. The paper's measurements are repeatable, but they do not yet show that this chip is a thermal diode or that electricity can tune one.

## 2. What the paper establishes

- **Specimen.** The chips are an Al layer (~3-4 μm) over a thin Mo-containing layer on single-crystal Si(111), compositionally distinct and asymmetric through the thickness (A-03, A-05, A-06, A-07, A-08; A-02 in part: the ~300 nm Mo thickness and the doping are not measured).
- **Electrical asymmetry.** The device conducts more easily in the forward polarity, as a Schottky rectifier should; reverse two-terminal resistance is ≈ 4× forward (B-01, B-03, B-04).
- **Reproducible direction dependence of the apparatus response.** With remounting between trials, the steady plate-to-plate ΔT (42.6 vs 36.3 °C) and the rear-plate rise time (90.1 vs 77.0 s) differ by ~15% between orientations, beyond the trial-to-trial scatter, and the same sign recurs at a higher temperature (Fig. S2, ratio ≈ 0.8) (C-04, C-06, C-08, C-09). Remounting between trials is good measurement design: it puts contact variability into the error bars.
- **Fits and arithmetic.** The fitted parameters reproduce the plotted curves; the ratios 0.85, 0.80 and 4.1 and the Seebeck fit (-12.4 μV/K, intercept 538 μV) recompute (C-04, C-06, D-01, E-01, D-04).
- **Hedging.** The paper itself states that the asymmetry "may reflect contributions from ... the external thermal contacts" and that the voltage decrease under bias "cannot be attributed exclusively to the Schottky junction" (D-05).
- **Literature values** quoted for other rectifiers (1.43, 1.21, ~50%) are as in their sources (F-06).

## 3. Main problems

### 3.1 Critical

**Thermal rectification is not attributed to the heterostructure (F-01, C-02; also C-05, C-07, C-10).** The thermocouples are on the Cu plates and the contacts are dry, so the measured resistance is contact + specimen + contact. From Si's conductivity (101-132 W m⁻¹ K⁻¹ [C-001]) and the paper's geometry (0.46 mm, 22.8 mm², Table 1), the specimen's own resistance is ≈ 0.15-0.20 K/W; a 36-43 K drop across it would need ~180-290 W. The drop must therefore be almost entirely across the contacts, consistent with the paper's own finding that grease amount changed the response (p. 7). Likewise the specimen's heat-diffusion time is ≈ 3 ms against fitted τ of 70-90 s, so Eq. (2)'s D ∝ L²/τ does not describe the specimen (C-02, Contradicted). A 15% change in the total cannot plausibly come from a component that is ~1% of it, and the established two-segment mechanism needs segments of comparable resistance with different κ(T) [C-003, C-004], while here Si is > 99% of the specimen's resistance and interfaces contribute < 1% [C-002]. What would resolve it: the same protocol on a symmetric control specimen (bare Si of the same size), and thermometry on the specimen faces or a measured heat flow.

**Bias tunability is not shown (F-02; D-02, D-03).** One forward current of unstated size, one heating direction, no reverse bias and no biased run in the other direction: the rectification was never measured under bias. The bias-only change is τ = 71.7 vs 77.0 s (7%), with no uncertainty, between separate run-sets whose plateaus differ by 11 °C; the biased rear plate is in fact cooler at every time (56.0 vs 65.7 °C at 200 s from the printed fits). The headline "20%" (D-03) compares unbiased Al-to-Si with biased Si-to-Al, mixing direction and bias. A current-induced change of interfacial conductance of the size reported for Ti/n-Si (40% [C-002]) would alter this specimen's resistance by < 0.2%. What would resolve it: bias on/off within one mounting, several currents, both polarities and directions, Joule power stated, and a non-rectifying control.

**Coupling between rectification, thermopower and directional heat transport (F-04).** The three are separate observations; no measurement links the electrical state to the thermal asymmetry. Resolved by the experiments above.

### 3.2 Major

- **Equal heat flow assumed (C-03).** Eq. (4) needs the same Q in both directions; Q is not measured, the heater power is not stated, the set-up loses heat to air and insulation, and the printed fits imply hot-side temperatures differing by ~14 °C at 200 s between directions.
- **Directional ratios as specimen properties (C-05, C-07, D-03).** Each holds as a ratio of the apparatus response; none is a diffusivity or conductivity of the heterostructure.
- **Seebeck measurement (E-02, E-03, E-04).** The intercept (538 μV) is larger than the whole signal (~490 μV) and is not shown to be constant; the points are visibly non-linear; voltage and temperature are taken at the plates; the sign convention is not stated. Measured n-type Si Seebeck magnitudes at 300 K are ~400-1250 μV/K up to ~10¹⁹ cm⁻³, and calculated ~200 μV/K at 10²⁰ cm⁻³ [C-001], 15-100 times the reported value, so "consistent with heavily doped n-Si" holds at most for the sign (E-04, Partially Supported). (A plate-referenced value of ~-12 μV/K is what one would expect if the Si carries only a few per cent of the plate ΔT, which agrees with the contact-dominated picture above.) [25], cited for the sign, concerns lightly doped nanowire arrays (abstract only, C-008).
- **Junction coupling and outlook (F-03, F-05)** rest on D-02, F-01 and F-02.

## 4. Minor and cosmetic points

- A-02: the ~300 nm Mo thickness is not measured; the band labelled "Mo" in the BSE image (Fig. 3) is ~1.3 μm wide and dark; the Si is 0.46 mm (Table 1), not 0.5 mm; doping not measured.
- A-04: the Si(111) peak in Fig. 2a is not visible at the plotted scale.
- B-02: "resistivities" of 95 and 390 Ω m are geometry-normalized device resistances, about six orders above the resistivity of n-Si at 7 × 10¹⁸ cm⁻³ [C-001].
- B-03 (note): no I(V) curve; the "strong" asymmetry (≈ 4×, n = 4, t ≈ 2.4) is not quantified.
- C-10: agreement of the D and κ ratios is not independent (same runs).
- E-05: flattening of ΔV vs ΔT is non-linearity, not approach to steady state.
- Specimen counts differ: "3-5" (methods), "four" (Table 1), "Five" (XRF); thermal specimens not counted; excluded runs not counted.
- Fig. 5 error bars are SDs, Fig. S2 SEs; Fig. S2's ΔT values (~15-20 °C) at a hotter hot side are less than half those of Fig. 5, unexplained.
- The text (p. 13) cites Fig. S1 for the cross-sectional layer sequence; Fig. S1 shows surface maps.
- "Initial value of about 12.3 °C" (p. 16) is the fit's lower asymptote; the measured start is ~22-24 °C.
- Citation form (Cosmetic): [25] lists twelve authors, the record has two (Krali, Durrani); [22] gives article number 14462 and co-authors that differ from the record (11352; Horny, Hua, Zhu, Robillard, Fleming, Ban, Chirtoc); [21]'s title ends "in silicon", not "in molybdenum/silicon diodes"; [8] omits G. Zhang; [10] lacks its article number (4346). No reference gives a DOI.
- F-07: the review [4] could be read only as an abstract.

## 5. Concerns raised at intake

Not applicable: standard review, no concerns given.

## 6. References

- [24] Pompidou et al. (full text, C-002): supports in part. It shows current-induced modulation of a metal/n-Si interface conductance (+40%), at the interface scale; in this paper's geometry such a change is negligible.
- [25] Krali & Durrani (abstract, C-008): supports in part (negative thermopower of n-Si) but in lightly doped nanowire arrays; no support for the magnitude or "heavily doped". Author list mismatched in the citation.
- [17] Martin, Tritt & Uher (metadata only, C-007): could not access; no verdict rests on it.
- [4] Malik & Fobelets (abstract, C-009): could not access the values; F-07 Cannot Evaluate.
- [7], [8], [10] (full text, C-003, C-004, C-005): the quoted numbers are confirmed.
- Reference records: 25 of 26 found with matching first author, title and year; four have author/title/number mismatches (above); [23] carries a publisher's note and [25] an erratum, neither bearing on the paper's use.

## 7. Methods

- Topic 1, thermal measurement: gap; ΔT falls across the contacts; remounting between trials is sound practice.
- Topic 2, rise time as diffusivity: gap; τ is 10⁴ times the specimen's diffusion time.
- Topic 3, bias design: gap; one current, unstated; no controls.
- Topic 4, Seebeck: gap; offset > signal, plate-referenced, convention not stated.
- Topic 5, electrical: qualitative asymmetry sound; no I(V); "resistivity" is a device quantity.
- Topic 6, structure: sound for the layer stack; Mo thickness not measured.
- Topic 7, replication and data: repeatability over remounts shown for one specimen; specimen and exclusion counts, fit uncertainties and data deposit missing.

## 8. What would settle the open questions

1. **(Smallest set for the Critical findings.)** Run the identical flip protocol on a symmetric control specimen (bare Si chip of the same size and surface finish), and measure the heat flow (reference bar or heat-flux sensor) with thermometers on the specimen faces; this shows whether any asymmetry belongs to the heterostructure (F-01, C-02, C-03, C-07).
2. **(Also in the smallest set.)** Bias on/off cycling within one mounting, at several stated currents, both polarities and both heating directions, with Joule power stated, plus the same on a non-rectifying control (F-02, D-02, F-03, F-04).
3. Measure τ for specimens of different thickness or a Cu blank, to show what τ depends on (C-02).
4. Seebeck with specimen-face thermocouples as voltage leads, gradient reversal and ΔV at ΔT = 0; state the sign convention and the Si doping (E-02 to E-04).
5. An I(V) curve of the device and a separate Si resistivity measurement (B-02, B-03).
6. Report specimen counts, excluded runs, per-trial fit parameters with spread, and deposit the data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: Rectifying electrical behaviour | established |
| B-04: Reverse resistivity ≈ 4× forward | established |
| C-05: Apparent D ~15% lower for Al-to-Si | established in part |
| C-07: Apparent κ ~15% lower for Al-to-Si | established in part |
| D-03: Unbiased Al-to-Si D ~20% below forward-biased Si-to-Al | established in part |
| E-03: Effective Seebeck ≈ -12 μV/K | established in part |
| E-04: Consistent with heavily doped n-Si | established in part (sign only) |
| F-01: Heterostructure shows partial thermal rectification | not established |
| F-02: Bias modulates the behaviour (bias-tunable) | not established |
| F-04: Coupling of rectification, thermopower and heat transport | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Commercial Vishay device | 1 | Supported | none | Medium |
| A-02 | ~3 μm Al / ~300 nm Mo / 0.5 mm n-Si stack | 1 | Partially Supported | Minor | Medium |
| A-03 | Al and Mo XRD peaks, metal side | 1 | Supported | none | High |
| A-04 | Weak Si(111) peak visible in Fig. 2a | 1 | Unsupported | Minor | Medium |
| A-05 | Single-crystal Si(111) wafer | 1 | Supported | none | High |
| A-06 | No secondary crystalline phases | 1 | Supported | none | Medium |
| A-07 | Mo confined to interface band | 1 | Supported | none | Medium |
| A-08 | XRF consistent with SEM/EDS | 1 | Supported | none | Medium |
| B-01 | R = 2.0 and 7.9 kΩ | 1 | Supported | none | Medium |
| B-02 | ρ = 95 and 390 Ω m | 1 | Partially Supported | Minor | High |
| B-03 | Rectifying behaviour | 1 | Supported | none | Medium |
| B-04 | Reverse ≈ 4× forward | 1 | Supported | none | Medium |
| C-01 | No-specimen calibration check | 1 | Supported | none | Medium |
| C-02 | D ∝ L²/τ (τ measures specimen) | 2 | Contradicted | Critical | High |
| C-03 | Equal heat flow, Eq. (4) | 2 | Unsupported | Major | High |
| C-04 | τ = 77.0 and 90.1 s | 1 | Supported | none | Medium |
| C-05 | Apparent D 15% lower Al-to-Si | 2 | Partially Supported | Major | High |
| C-06 | ΔT∞ = 42.6 and 36.3 °C | 1 | Supported | none | High |
| C-07 | Apparent κ 15% lower Al-to-Si | 2 | Partially Supported | Major | High |
| C-08 | Same trend in Fig. S2 | 1 | Supported | none | Medium |
| C-09 | Reproducible over trials | 1 | Supported | none | Medium |
| C-10 | 15% in D and κ consistent with D = κ/ρC | 1 | Unsupported | Minor | High |
| D-01 | Biased τ = 71.7 s | 1 | Supported | none | High |
| D-02 | Forward bias speeds the response | 2 | Unsupported | Major | High |
| D-03 | Unbiased Al-to-Si D 20% below biased Si-to-Al | 2 | Partially Supported | Major | High |
| D-04 | Voltage 280 → 150 mV | 1 | Supported | none | High |
| D-05 | Voltage drop not only the junction | 1 | Supported | none | Medium |
| E-01 | Linear fit, -12.4 μV/K | 1 | Supported | none | High |
| E-02 | Intercept is a small constant offset | 1 | Unsupported | Major | High |
| E-03 | Effective Seebeck ≈ -12 μV/K | 2 | Partially Supported | Major | Medium |
| E-04 | Consistent with heavily doped n-Si | 2 | Partially Supported | Major | Medium |
| E-05 | Flattening = approach to steady state | 1 | Unsupported | Minor | High |
| F-01 | Heterostructure shows partial thermal rectification | 2 | Unsupported | Critical | High |
| F-02 | Bias modulates it (bias-tunable) | 2 | Unsupported | Critical | High |
| F-03 | Bias sensitivity = coupling to the junction | 2 | Unsupported | Major | High |
| F-04 | Coupling of rectification, thermopower, heat transport | 2 | Unsupported | Critical | High |
| F-05 | Practical bias-tunable platforms | 1 | Unsupported | Major | High |
| F-06 | Literature values 1.43, 1.21, ~50% | 1 | Supported | none | High |
| F-07 | Reviews include comparable values | 1 | Cannot Evaluate | Minor | Low |
| F-08 | Demonstrations in Schottky stacks scarce | 1 | Supported | none | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Hase et al., Sci. Rep. 13, 13463 (2023), doi:10.1038/s41598-023-40685-6 | full_text | confirmed |
| C-002 | Pompidou et al., J. Appl. Phys. 139, 025302 (2026) [24], arXiv:2602.16725 | full_text | confirmed |
| C-003 | Kobayashi, Teraoka, Terasaki, Appl. Phys. Lett. 95, 171905 (2009) [7], arXiv:0910.1153 | full_text | confirmed |
| C-004 | Tian et al., Sci. Rep. 2, 523 (2012) [8] | full_text | confirmed |
| C-005 | Shrestha et al., Nat. Commun. 11, 4346 (2020) [10] | full_text | confirmed |
| C-006 | Patel & Pandey, Automated Instrumentation for High-Temperature Seebeck Coefficient Measurements, arXiv:1607.03362 | full_text | confirmed |
| C-007 | Martin, Tritt, Uher, J. Appl. Phys. 108, 121101 (2010) [17] | metadata | unverified |
| C-008 | Krali & Durrani, Appl. Phys. Lett. 102, 143102 (2013) [25] | abstract | confirmed |
| C-009 | Malik & Fobelets, J. Semicond. 43, 103101 (2022) [4] | abstract | confirmed |

## Appendix C: Limits of this review

- Single-agent run: no sub-agent tool was available, so all phases, including Phase 7 verification, were done by one agent in one context (not a fresh context).
- [17] could not be opened (publisher 403, no open copy reachable); [25] and [4] were read only as abstracts; APS, AIP, OSTI, NIST and the Imperial College repository were not reachable from this session.
- No raw data: the paper's data are "available ... upon request"; values were read from figures and from the printed fit parameters.
- The journal version (DOI 10.1007/s00339-026-10611-4) could not be seen; it may differ from arXiv v1.
- The order-of-magnitude estimates use literature Si properties [C-001] because the paper reports neither heater power nor doping.
- Background references other than those in Appendix B were checked only at the record level.
