# Review of "In situ replaceable matching circuits for quantitative microwave readout of the scanning tunneling junction"

| | |
|---|---|
| Paper | arXiv:2611.39713v1 |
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

The paper puts a bias tee and matching network on an exchangeable chip behind an STM tip and reads the junction by microwave reflection on Au(111). The core demonstration holds: three chips work on one microscope, the fitted stray capacitance is about 0.5 pF, capacitance acts on the phase, junction resistance acts on the dip depth, and the constant-height step contrast follows the circuit prediction to about 10 % while vanishing in constant current. The quantitative statements built on this are looser than written: the model fits magnitude to about 0.3 dB rms, the 100 nm tip radius depends on the assumed stray term, and the plotted microwave and topography traces do not agree point by point. The largest gap is the outlook: at the powers used the RF swing at the tip is of order 0.1 V, and the superconducting sample impedance the paper proposes to map is many orders below what is shown to be detectable.

**In plain language.** The authors built a way to "listen" to a microscope tip with radio waves, and it clearly responds to how easily current crosses the tiny gap. Some of the precision claims (how fine a height difference it sees, how sharp the tip is) are not pinned down as firmly as stated. Using it to study superconductors is a proposal that still needs a demonstration, and simple estimates suggest it will be very hard.

## 2. What the paper establishes

- A replaceable matching chip that keeps fitted stray capacitance near 0.5 pF, with three circuits on one microscope (A-01, F-02).
- Capacitance shows mainly in the phase, with model slopes matching the plotted lines; two chips give the same approach curve (B-01, B-03, B-04).
- In tunneling, the change of Cts is negligible, the dip saturates above a few MOhm, and bias choice does not matter (C-03, C-04, C-05).
- Herringbone stripes are visible in a microwave map with the DC line disconnected (D-01). Microwave-only Au(111) imaging has precedent (Lee et al.).
- The step contrast is a junction-resistance effect: it follows the prediction at two setpoints and disappears in constant current (D-05, D-07, D-08). This is the strongest result, with a good null.
- Cdyn = ħ/(2RJΔ) and the 3D kinetic-inductance estimate check out (E-01, E-02); the cited resistivity factor and atomic-resolution precedent are supported (A-04, F-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: "One model describes all circuits" and "as predicted" hold to about 0.3 dB, not closely (A-02, C-01)

Phase is reproduced well. In magnitude (read from the vector curves of Fig. 2b) data minus model is about 0.26-0.29 dB rms and up to about 1 dB, against dips of 1.7-2.9 dB. Near the resonances it is 0.66-0.77 dB rms, against 0.16-0.28 dB elsewhere, so the standing-wave ripple the paper mentions does not account for all of it; the 220 nH + CM chip shows two minima where the model has one. In Fig. 3a, offsets are 0.15-0.3 dB and the 180 nH span is 2.58 dB measured against 2.07 dB predicted; an error in the uncalibrated reference level would not change a span. The trend, sign and saturation are predicted with no extra parameters. Resolve with a calibrated measurement, residual plots and the parameter table.

#### I-2: The 100 nm tip radius depends on the stray-capacitance term (B-02)

Refitting the markers of Fig. 2d with the paper's A and L reproduces r = 96-102 nm. Letting the linear (stray) slope float fits slightly better (3.6 against 4.2 aF rms at 220 nH, 4.1 against 4.3 at 180 nH) and gives 160-190 nm, with about 95-350 nm within 1.2 times the best rms. No uncertainty or independent radius is given. State it as an effective radius of order 100 nm, or constrain it.

#### I-3: The 20 pm height sensitivity is not shown quantitatively (D-02)

Fig. 4d shows a periodic signal well above its point-to-point scatter, so corrugations of a few tens of pm are seen. The figure of 20 pm has no noise floor or repeat scan behind it, and the map has row jumps comparable to the stripe contrast. The microwave and topography traces have r of about 0.0 at the plotted alignment; a shift of about 0.75-1 nm is needed to reach r ≈ -0.5 (the expected sign), and even the best shift and scale leave 0.009 dB rms, about 12 pm. Drift is the likely cause of the mismatch (D-03, minor) but the paper does not mention it. The observed slope (0.009-0.016 dB per 20 pm) is also several times smaller than the circuit response implied by the step data at about 1 MOhm (about 0.1 dB): either the junction resistance during the map was higher than set, or the circuit responds differently with the bias line disconnected. The stripes themselves are real enough to see (D-01).

![Fig. 4d line traces](figures/fig4d.png)

*Compare the positions of extrema: they drift apart along x. From Fig. 4d of Mozes et al., arXiv:2611.39713v1; cropped.*

#### I-4: The superconducting outlook is not supported at the stated or demonstrated operating point (E-05, E-06, F-01)

Estimate (mine): with C ≈ 0.52 pF and about 9 Ω loss resistance, I = 2V⁺/(59 Ω) and V = I/(ωC) give about 0.22 V peak at the tip per 1 µW incident on the chip. Fig. 4a used up to that power (-30 dBm, no attenuator); cable loss is not stated, but even 20 dB leaves about 20 mV, far above a gap of about 1 meV. So Fig. 4a is not a linear-response configuration for a superconductor (E-05 is contradicted on this basis). Lower power is available: Fig. 3b goes to about 0.4 mV peak before cable loss, but its error bars there exceed the whole junction signal. The sample terms are also tiny: Cdyn ≈ 0.33 aF (about 1 GΩ at 433 MHz) for RJ = 1 MΩ and Δ = 1 meV, a few pH of kinetic inductance, and tens of aF of geometric Cts bypassing the junction over the tip-radius scale. The series-sample correction to the admittance, about (ωC)²Zs, is many orders below the roughly 1e-7 S that 0.015 dB represents. Resolving superconducting properties on the scale of ξ is therefore not shown and, by this estimate, not reachable with this readout. The platform remains a route to mapping junction conductance, and possibly very resistive samples.

## 4. Minor and cosmetic points

- A-03: the no-circuit trace showing the 510 MHz feature is not displayed; the 180 nH data carry a deep spur there.
- A-05: "1 to 10 pF usually quoted" is high against about 1 pF (Barber) and 0.5-1 pF (Marbey).
- A-06: quoted f0 values span 1 MHz (a few fF), against remount shifts of "tens of aF".
- B-05: the origin of the capacitance axis of Fig. 2e is not stated.
- C-02: "small biases" is not the relevant scale when the RF swing is far larger; power independence is what justifies the DC RJ on Au.
- C-06: below about -40 dBm the error bars are as large as the RJ effect.
- C-07: quantitative interpretation is good to about 10 % for step changes, less for absolute values.
- D-03: the microwave map and topography show the same stripes, but the line traces drift apart along x; state the drift or correct it.
- D-04: the Fig. 4a caption says "atomic resolution"; no atomic lattice is shown.
- D-06: "more than three orders of magnitude" is about 1400 at 0.9 MΩ but 410 at 3.1 MΩ.
- E-03: A27, A41 and Table I give different 3D resistance prefactors.
- E-04: A51 and A52 are dimensionally incomplete; Table II applies for r ≪ ξ.
- F-03: Reznik (cited) and Wit et al. (not cited) separated capacitive and junction terms with models.

## 6. References

Reznik (abstract), Lee, Patra, Barber and Marbey support their use, Barber only in part for the capacitance range. de Voogd et al. and Kemiktarak et al. could not be read, so the capacitance formula is taken as the paper writes it and the stray-capacitance comparison is only partly checked. Relevant uncited work: Wit, Gramse and Müllegger, arXiv:2304.08331.

## 7. Methods

Sound: off-sample circuit determination followed by parameter-free prediction; DC-line removal; constant-current null; power sweep with repeats. Gaps: uncalibrated magnitude, unlisted model parameters, unstated RF amplitude, no noise or drift analysis of the map, few uncertainties, no data or code statement.

## 8. What would settle the open questions

1. State the loss to the chip and the RF amplitude at the tip; give a signal-to-noise budget for Zs (smallest set for I-4).
2. Repeat constant-height maps, drift-correct, report noise and 2D correlation with topography (I-3).
3. Fit Fig. 2d with A/L² and z offset free and compare with SEM (I-2).
4. Tabulate all 18 parameters, show residuals, calibrate at the chip (I-1).
5. Demonstrate on a sample of known local impedance.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: stray capacitance 0.5 pF | established |
| A-02: one model describes all circuits | established in part |
| B-02: effective tip radius 100 nm | established in part |
| B-03: capacitance shows in phase | established |
| C-01: dip depth as predicted | established in part |
| D-01: microwave-only herringbone image | established |
| D-02: 20 pm height changes resolved | established in part |
| D-05: step contrast beyond capacitive | established |
| D-07: setpoint dependence as predicted | established |
| F-01: route to local sample impedance | established in part |
| F-02: flexible matched microwave STM | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Stray capacitance 0.5 pF | 2 | Supported | none | Medium |
| A-02 | One model describes all circuits | 2 | Partially Supported | Major | High |
| A-03 | Stray resonance unrelated to circuits | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | Cryogenic resistivity factor | 1 | Supported | none | Medium |
| A-05 | Stray capacitance against usual values | 2 | Partially Supported | Minor | Medium |
| A-06 | Remount frequency shift | 1 | Unsupported | Minor | Medium |
| B-01 | Same capacitance curve for two chips | 2 | Supported | none | High |
| B-02 | Effective tip radius 100 nm | 2 | Partially Supported | Major | Medium |
| B-03 | Capacitance appears in phase | 1 | Supported | none | High |
| B-04 | Model phase slopes | 1 | Supported | none | High |
| B-05 | Measured slopes agree with model | 2 | Partially Supported | Minor | Medium |
| C-01 | Dip depth as predicted from setpoint | 2 | Partially Supported | Major | Medium |
| C-02 | Microwave resistance equals DC value | 2 | Partially Supported | Minor | Medium |
| C-03 | Cts change negligible in tunneling | 2 | Supported | none | High |
| C-04 | Saturation at high RJ | 1 | Supported | none | High |
| C-05 | Independent of bias/current choice | 1 | Supported | none | Medium |
| C-06 | Independent of input power | 2 | Partially Supported | Minor | High |
| C-07 | Quantitative interpretation of S11 | 2 | Partially Supported | Minor | Medium |
| D-01 | Microwave-only herringbone image | 2 | Supported | none | Medium |
| D-02 | 20 pm height sensitivity | 2 | Partially Supported | Major | Medium |
| D-03 | Map matches DC topography | 2 | Partially Supported | Minor | Medium |
| D-04 | Atomic resolution caption | 2 | Unsupported | Minor | High |
| D-05 | Step contrast above capacitive | 2 | Supported | none | High |
| D-06 | Factor of a thousand at both setpoints | 2 | Partially Supported | Minor | High |
| D-07 | Setpoint dependence as predicted | 2 | Supported | none | High |
| D-08 | Contrast vanishes in constant current | 2 | Supported | none | High |
| E-01 | Junction becomes capacitance | 2 | Supported | none | High |
| E-02 | Kinetic inductance set by coherence length | 2 | Supported | none | Medium |
| E-03 | Series resistance from conversion | 2 | Partially Supported | Minor | Low |
| E-04 | Both terms sensitive close to tip | 2 | Partially Supported | Minor | Medium |
| E-05 | Same linear-response configuration as Fig. 4a | 2 | Contradicted | Major | Medium |
| E-06 | Superconducting response resolved on scale xi | 3 | Unsupported | Major | Medium |
| F-01 | Route to local sample impedance | 3 | Partially Supported | Major | Medium |
| F-02 | Flexible impedance-matched microwave STM | 2 | Supported | none | Medium |
| F-03 | Contributions not yet separated | 2 | Partially Supported | Minor | Medium |
| F-04 | Atomic resolution in tunneling regime | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Reznik 2014 | abstract | confirmed |
| C-002 | Lee et al. 2010 | full_text | confirmed |
| C-003 | Patra et al. 2020 | full_text | confirmed |
| C-004 | Barber et al. 2022 | full_text | confirmed |
| C-005 | Marbey et al. 2026 | full_text | confirmed |
| C-006 | de Voogd et al. 2017 | metadata | unverified |
| C-007 | Kemiktarak et al. 2007 | metadata | unverified |
| C-008 | Annunziata et al. 2010 | full_text | confirmed |
| C-009 | Wit et al. 2023 | full_text | confirmed |

## Appendix C: Limits of this review

- de Voogd et al. and Kemiktarak et al. were not read; Reznik only as abstract; Lee, Patra, Marbey, Annunziata only as preprints.
- Numbers from Figs 2b, 2d, 4d, 4f come from the PDF's vector paths with axis mapping set from tick positions; Fig. 3a values were read by eye.
- The RF-amplitude and signal estimates are my own lumped-element calculations: they omit inductor parasitics and the microstrip, and the cable loss is unknown.
- Raw data, model code and parameter values were not available.
- References outside the reading list were checked for their records only.
