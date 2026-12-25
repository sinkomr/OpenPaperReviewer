# Review of "Coherent Control of High-Order Lightwave Currents in Gate-Tunable Bilayer Graphene"

| | |
|---|---|
| Paper | arXiv:2611.11616v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures the DC photocurrent of a dual-gated bilayer graphene device driven by two THz pulses and reports field- and gate-controlled phase flips, a comb of harmonics up to 13th order, and a crossover from interband to intraband transport. The measurements show a strongly nonlinear, field-dependent photocurrent that changes sign with field and depends on the gates. They do not show quantum interference between high-order currents. The main reason: no control or analysis separates coherent from ordinary incoherent nonlinearity. In addition, the plotted modulation ratio is divided by a separated-pulse current that passes near zero, the upper harmonic orders have no noise floor, and the doping comparison also changes the displacement field.

**In plain language.** Shining two very short terahertz pulses on a graphene sandwich produces a small electric current that depends in a complicated way on how strong the pulses are and on the voltages applied. That observation looks real. The stronger explanation offered, that electrons are being steered coherently within a single light wave, is not yet demonstrated, and simpler causes such as heating have not been ruled out.

## 2. What the paper establishes

- A dual-gated device with a mapped neutrality ridge (A-01, D-01).
- A two-pulse photocurrent correlation whose shape depends strongly on field setting, with sub-picosecond structure well above the noise (B-04).
- A rectified current that is negative between about 0.3 and 0.4 of the maximum field and positive and large above 0.47 (narrowed B-01).
- At one larger displacement field, no sign change of the ratio in the sampled points (D-07).
- Within the two-band model as plotted, intraband current dominates at high field (E-03).

## 3. Main problems

### 3.1 Critical

#### I-1: Nonlinearity is read as quantum interference (B-06, B-08, B-02)

Departure from the linear autocorrelation, and a sign change with field, show that the response is nonlinear and has competing contributions. They do not show coherence. Overlapping pulses add fields, so a saturating or sign-changing heating or rectification response also changes I(τ). Two-pulse graphene photocurrent shows such dips and, at some gates, polarity reversal [C-004, C-005]. In the paper's own low-field data the ratio is near 1, not 2 (Fig. 1e). At zero delay the pair is one stronger waveform for any mechanism, yet the overlap current implied by Figs. 1c and 1e does not match the single-pulse current near twice the field (assuming the separated-pulse baseline is twice the single-pulse current), so the two arms need to be characterized. The 75 THz control is in the missing supplement and probes another regime; the simulation shows that a coherent model can give a sign change, not that other causes cannot. Resolution: show both arms, predict I(0) from single-pulse data, use cross-polarized pulses, and vary temperature.

### 3.2 Major

#### I-2: Sign control and the crossover are read from a ratio with a near-zero baseline (B-11, B-12)

The plotted ratio is I(0) divided by the separated-pulse current at τ = −6.5 ps. The single-pulse current passes through zero twice (Fig. 1c), and the large values of −7 and +3.6 sit next to one of these (Fig. 1e). Between 0.25 and 0.31 the ratio and the single-pulse current change sign together, so the overlap current does not change sign there (assuming the baseline is twice the single-pulse current). At 0.31–0.39 overlap and separated-pulse currents have opposite signs, so delay does switch the sign. Field, delay and gate control of a nonlinear current stands; control of high-order currents and the assignment of the sign changes to an interband–intraband crossover do not follow from these data. Raw I(τ) in pA with uncertainties would resolve it.

#### I-3: The Keldysh regimes do not follow from γ (B-10)

γ ∝ 1/E at fixed gates. The "γ ≫ 1" and "γ ≪ 1" regions are separated by a factor 1.9 in field. A reviewer estimate with the cited definition [C-002] gives γ ≪ 1 (0.003–0.02) already at 2 mV/nm, assuming that field reaches the graphene and a velocity of 1.8×10⁵ to 1×10⁶ m/s.

#### I-4: The harmonic comb and its interpretation (C-02, C-03, C-04, C-05)

No noise floor is shown. Above about 4.5 THz the peaks are not spaced by 2ω0 and also occur between the marked orders. Fig. 2f appears to plot power. Waveform changes with field and recurring minima are not addressed. A single delay axis cannot identify multi-quantum pathways. Broad bumps near 1.5 and 3 THz are what the data support.

#### I-5: Signal and line shape across the gap (D-03, D-04)

A weak, mainly low-frequency response remains at 128.36 mV/nm, but no structure above about 1.2 THz is visible there (Fig. 3c). High-frequency bumps fade and then disappear with increasing D, against the claimed invariant line shape; no normalized comparison is shown. Spectra normalized to their integrals, with a noise floor, would resolve it.

#### I-6: Doping shift and its cause (D-05, D-06)

The value 0.25 is the first sign change at light doping; 0.48 is the second at heavy doping. The heavy-doping onset lies at or below about 0.39 and was not sampled. The like-for-like comparison is about 0.40 to 0.48. By the paper's formula for D (§4 p.9), the marker positions in Fig. 3a put the heavily doped state near 104 mV/nm and the lightly doped one near 36 mV/nm, not "a slightly different bandgap setting". Doping and gap therefore change together and Pauli blocking is not isolated. Several dopings at fixed D would resolve it.

#### I-7: What the simulations show (E-01, E-05, E-06)

The model gives a negative window, at 2.5–3.5 times lower fields than measured and with about two to three times larger extremes (Fig. 4c against Fig. 1e); no parameters or rescaling are stated. No gate-dependent or ballistic-transport test is shown. Simulations at the measured doping and D settings, with stated parameters, would resolve it.

## 4. Minor and cosmetic points

- A-02: field calibration deferred to missing supplement.
- A-03: the linear-response profile is invariant to field scale, not waveform.
- A-04: 75 THz control not available.
- B-01: growth to 0.25 is not monotonic (peak at 0.15).
- B-05: at 0.39 it is the sign of the overlap current relative to the separated-pulse current that reverses; raw traces in pA would show it.
- B-07: the value −7 is as plotted, but reflects a small baseline; its uncertainty and the baseline in pA are not given (the single-pulse current there is −12±5 pA).
- B-03: the 1000-fold threshold comparison is not like for like.
- B-09: the ratio ends at 1.5, not at an asymptote of 2.
- C-01: broadening does not by itself show coherent multiphoton origin.
- D-02: conductance unit reads mS; µS would fit.
- D-08: quoted D values differ from the Fig. 3a markers in sign and somewhat in size; D and Δ pairs are not proportional.
- D-09: gate "switch" shown on two settings, and the heavily doped state at larger D still changes sign.
- E-02: at the second simulated sign change the ratio diverges (the separated-pulse current compensates) rather than vanishes.
- E-04: simulated harmonics reach about the 7th order.
- F-01: prior gate control of THz nonlinearity [C-003] is not cited.
- F-02: priority claim cannot be established.
- F-03: device and petahertz outlook is untested.
- Affiliations contain the placeholder word "Street".

## 6. References

[39] [C-001] supports a current reversal in part (different observable; preprint read). [40] defines γ but the regime assignment does not follow. [17] supports its use. [13] could not be judged from the preprint abstract. Records [9] and [22] have correction notices [C-008, C-009], confirmed as records only; neither bears on a judged claim.

## 7. Methods

The delay scan resolves clear sub-ps structure and the gate map is informative. Gaps: normalization by a current that crosses zero; no field calibration at the device; changing waveform; no noise floor or processing description; D values that do not match the gate map; no simulation parameters; no temperature, device count, error-bar definition or data statement.

## 8. What would settle the open questions

1. Raw I(τ) in pA with uncertainties, and comparison of I(0) with the single-pulse current at 2E (smallest set for the Critical finding, with 2).
2. Cross-polarized pulses, temperature dependence, and low-field power-law scaling.
3. Fixed-waveform amplitude scan and blocked-arm noise floor for the spectra.
4. Calibration table for n, D, Δ; doped-state points between 0.05 and 0.39.
5. Gate-dependent simulations with signed currents and stated parameters.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: Interferogram shape varies with field | established |
| B-06: Definitive evidence of quantum interference | not established |
| B-11: Response governed by interband-to-intraband crossover | established in part |
| B-12: Control of amplitude, flips and zero-crossings | established in part |
| C-03: Comb up to the 13th order | established in part |
| D-05: Doping shifts the zero-crossing | established in part |
| E-06: Simulations show ballistic transport underpins functionality | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Dual-gate control | 1 | Supported |  | High |
| A-02 | Phase-locked pulse pairs at 80 kV/cm | 2 | Cannot Evaluate | Minor | Medium |
| A-03 | Linear-response invariance | 1 | Partially Supported | Minor | High |
| A-04 | Mid-infrared control | 2 | Cannot Evaluate | Minor | High |
| B-01 | Sign change of rectified current | 2 | Partially Supported | Minor | High |
| B-02 | Sign flip as hallmark of strong field | 3 | Unsupported | Major | Medium |
| B-03 | Threshold 1000 times below optical | 2 | Partially Supported | Minor | Medium |
| B-04 | Interferogram shape varies with field | 2 | Supported |  | High |
| B-05 | Phase flip of interferogram at 0.39 | 2 | Partially Supported | Minor | Medium |
| B-06 | Definitive evidence of quantum interference | 3 | Unsupported | Critical | Medium |
| B-07 | Ratio exceeds six times background | 2 | Partially Supported | Minor | Medium |
| B-08 | Deviation from 2 shows high-order currents | 3 | Unsupported | Major | High |
| B-09 | Return towards 2 with plateau line shape | 1 | Partially Supported | Minor | High |
| B-10 | Three Keldysh regimes | 3 | Contradicted | Major | High |
| B-11 | Response governed by interband-to-intraband crossover | 3 | Partially Supported | Major | Medium |
| B-12 | Control of amplitude, flips and zero-crossings | 2 | Partially Supported | Major | High |
| C-01 | Broadening at low field | 2 | Partially Supported | Minor | Medium |
| C-02 | Weight accumulates at odd harmonics | 3 | Unsupported | Major | Medium |
| C-03 | Comb up to the 13th order | 3 | Partially Supported | Major | High |
| C-04 | Comb requires very high-order conductivities | 3 | Unsupported | Major | Medium |
| C-05 | Multi-quantum coherences along τ | 3 | Unsupported | Major | Medium |
| D-01 | Resistance ridge reflects gap | 1 | Supported |  | Medium |
| D-02 | Lorentzian THz response against D | 1 | Partially Supported | Minor | High |
| D-03 | Response up to a 15 meV gap | 2 | Partially Supported | Major | Medium |
| D-04 | Line shape invariant across bandgap | 3 | Unsupported | Major | High |
| D-05 | Doping shifts the zero-crossing | 2 | Partially Supported | Major | High |
| D-06 | Shift caused by Pauli blocking | 2 | Unsupported | Major | Medium |
| D-07 | Larger D removes zero-crossing | 2 | Supported |  | Medium |
| D-08 | D and gap values | 1 | Partially Supported | Minor | Medium |
| D-09 | Gate switch | 2 | Partially Supported | Minor | Medium |
| E-01 | Simulation captures Fig. 1e | 2 | Partially Supported | Major | High |
| E-02 | Zero-crossings where channels compensate | 2 | Partially Supported | Minor | High |
| E-03 | Intraband dominates at high field | 2 | Supported |  | Medium |
| E-04 | Simulated odd harmonics mirror experiment | 2 | Partially Supported | Minor | Medium |
| E-05 | Theory explains gate tuning | 2 | Unsupported | Major | High |
| E-06 | Simulations show ballistic transport underpins functionality | 3 | Partially Supported | Major | Medium |
| F-01 | Gate-tunable high-order control was elusive | 2 | Partially Supported | Minor | Medium |
| F-02 | Never observed in BLG | 2 | Cannot Evaluate | Minor | Low |
| F-03 | Logic, memory, petahertz | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Higuchi, Heide, Ullmann, Weber, Hommelhoff, Light-field-driven currents in graphene, arXiv:1607.04198 (2016); published Nature 550, 224 (2017) | full_text | confirmed |
| C-002 | Heide, Boolakee, Higuchi, Hommelhoff, Adiabaticity parameters for the categorization of light-matter interaction, Phys. Rev. A 104, 023103 (2021) | full_text | confirmed |
| C-003 | Kovalev et al., Electrical tunability of terahertz nonlinearity in graphene, Sci. Adv. 7, eabf9809 (2021) | abstract | confirmed |
| C-004 | Sun, Aivazian, Jones, Yao, Cobden, Xu, New aspects of photocurrent generation at graphene pn junctions revealed by ultrafast optical measurements, arXiv:1108.3360 (2011) | full_text | confirmed |
| C-005 | Tielrooij et al., Generation of photovoltage in graphene on a femtosecond time scale through efficient carrier heating, arXiv:1504.06487 (2015) | full_text | confirmed |
| C-006 | McGouran and Dignam, Nonlinear response of biased bilayer graphene at terahertz frequencies, Phys. Rev. B 96, 045439 (2017) | abstract | confirmed |
| C-007 | Huang, Mootz, Luo, Perakis, Wang, Unlocking quantum control and multi-order correlations via terahertz two-dimensional coherent spectroscopy, arXiv:2507.02116 (2025); ref. [13] | abstract | confirmed |
| C-008 | Author Correction to ref. [9], Nature Physics (2024) | metadata | unverified |
| C-009 | Author Correction to ref. [22], Nature Materials (2025) | metadata | unverified |

## Appendix C: Limits of this review

The Supplementary Information was not available (field calibration, 75 THz control, model equations). No raw data. Values read from plots carry reading error. Published versions of [39] and [40] were not read; [13] only as a preprint abstract. The γ estimate depends on an assumed velocity and on-device field. The novelty search was short. References without identifiers were not record-checked. The text of the two correction notices was not read. Values of D for the Fig. 3a markers are read from marker positions.
