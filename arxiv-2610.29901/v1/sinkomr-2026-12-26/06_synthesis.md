# Review of "Superconducting parametric amplifiers based on arrays of unequal Josephson junction elements"

| | |
|---|---|
| Paper | arXiv:2610.29901v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper proposes that an array of unequal flux-biased SNAILs can match its own impedance: some SNAILs amplify while others act as tunable matching inductors. It reports measured resonance-versus-flux curves that the circuit model fits well, gain windows that appear where predicted, and pump-off-referenced gain curves with about 105-200 MHz at or near 17 dB at selected bias points. The central interpretation is not established: there is no identical-array control, the coupling rate is never reported, the line shows ripples on a comparable frequency scale, and the matching model uses element values that are not derived from the device. The abstract also places the 200 MHz band at about 5.4 GHz, while Fig. 6c shows it near 5.04 GHz (a correction of one number).

**In plain language.** The authors built a very sensitive microwave amplifier and measured that it works over a wider range of frequencies than some simpler ones. They explain this by saying parts of the circuit help the rest to connect efficiently. The data do not yet show that this is why, and other ordinary causes have not been ruled out. One headline number is attached to the wrong frequency.

## 2. What the paper establishes

- The resonance of both unequal-SNAIL devices is not periodic in flux over the measured range and is followed closely by the fitted circuit model (B-01, B-02, B-04).
- Flux-dependent SNAIL areas imply non-periodic frequency and gain modulation, and the stated periods of the two designs follow from the R values (A-01, A-07).
- The noise visibility ratio at one operating point is of the same order as in a published matched SNAIL amplifier (C-07).
- The largest fractional bandwidth, about 4%, is correctly placed below purpose-built matched amplifiers (C-09).
- Using unequal array elements for matching appears to be a new proposal, within a limited search (E-03).

## 3. Main problems

### 3.1 Critical

#### I-1: The self-matching mechanism is not demonstrated (D-01, D-02)

The evidence is broad, structured gain that resembles a two-mode calculation. Nothing measures the second mode or separates it from other sources.

- No array of identical SNAILs on the same resonator was measured, and the coupling rate κ is not reported for any device.
- The paper's strongest points in reply (a Lorentzian single-SNAIL response, the fitted flux dependence, widths above published identical arrays) do not isolate the mechanism: the first is not shown, the second concerns frequency, the third compares different couplings.
- Fig. 4 shows horizontal fringes spaced about 100-130 MHz (reviewer's reading of Fig. 4a, ±20 MHz). Gain maxima in Fig. 6 are about 55-160 MHz apart: the same order, not a one-to-one match. A frequency-dependent line impedance can broaden and split a gain curve [C-001], and ripples in line impedance are a known effect on κ in SNAIL amplifiers [C-002].
- The three SNAILs sit micrometres apart in one series path (Fig. 1c); unless node capacitance is large (no value is given) they act as one inductance. The series capacitor CM of the model circuit (Fig. 3a inset) is not identified in the device.
- The paper assigns LM = 15 nH to the middle SNAIL and calls Cp = 8.9 pF the array's shunting capacitance. A 5.4 GHz mode on 8.9 pF has about 98 pH in total, which cannot include a 15 nH series element. The model of Ref. [36] puts its series LC elsewhere, between source and amplifier [C-001].

The authors' best reply is that single-SNAIL devices in their laboratory give Lorentzian, narrow gain. That result is stated without data, frequency or κ (C-04). A like-for-like R = 1 control, with κ for both, and a re-cabled repeat of the unequal device would decide it.

### 3.2 Major

#### I-2: The headline bandwidths depend on an unshown gain reference, and the tuning claim rests on five points (C-01, C-02)

![Fig. 6c of the paper](figures/fig6c_crop.png)

*What to look at: the green curve, labelled 200 MHz, is centred near 5.04 GHz; the curve at 5.4 GHz is the blue one, labelled 180. From Fig. 6c of Chesca et al., arXiv:2610.29901v1; cropped and resized.*

The >100 MHz claim across >1.2 GHz is shown at five separated bias points (about 5.04 to 6.31 GHz) with no flux bias or pump settings. Gain is referenced to pump-off, and Fig. 4 shows pump-off absorption of order 1-3 dB; the 200 MHz curve spans about 190 MHz between its outer 17 dB crossings and dips to about 16.5 dB between them, so this reference needs to be shown.

#### I-3: The model broadens gain by assumption, and agreement in width does not test it (A-02, D-03)

The broadening comes from an assumed series LC mode, built as in Ref. [36] [C-001]. LM, CM, Cp and Zopt are not derived from the SNAIL array. The calculated maxima sit at about ±50 MHz and the measured ones at about ±70 MHz, and the data have a central maximum where theory has a dip.

#### I-4: The comparison baselines are missing (C-04, E-01)

The single-SNAIL data are not shown, and no identical-element array was measured. The reported widths do exceed two published identical-array amplifiers without matching networks (up to 28 MHz [C-004], about 30-40 MHz [C-002]), at different couplings.

## 4. Minor and cosmetic points

- C-11: the abstract and introduction give the 200 MHz band at about 5.4 GHz; in Fig. 6c it is near 5.04 GHz, and 5.4 GHz is the 180 MHz curve.
- A-03: the pump factor Larray/LJ of Eq. 8 is not derived, also differs from 1 for identical arrays and varies about five-fold over flux (Fig. A1b); it shapes the arbitrary-unit theory curves but not the fitted flux dependence.
- A-04: Eq. 9c has numerator 4R0 where Ref. [36] and a direct calculation give R0. As printed, the no-matching curve would be 137 MHz wide, not about 32 MHz; the figure was evidently computed correctly.
- A-05: The flat-top curve of Fig. 3a reads about 140 MHz, below the quoted 145-160 MHz, and about 4 rather than 5 times the no-LC curve.
- A-06: βS cannot be computed because L is not reported.
- B-03: In device (3,1,1) the measured outer doublet is split about 4 times more than calculated, and theory is plotted in arbitrary units.
- C-03: The range is given as >1 GHz, >1.2 GHz and 1.5 GHz; the data span 1.27 GHz between centres.
- C-05: Ref. [30]'s 30-40 MHz figure is for multi-SNAIL devices.
- C-06: The 3-6 times ratio rests on the unshown baseline; NVR is not shown at the 200 MHz point.
- C-08, C-10: NVR for the other curves and the −88 dBm calculation are not shown.
- D-04: Agreement of the roll-off is qualitative.
- D-05: One curve from the five-SNAIL device does not show robustness of the mechanism.
- E-02: No counterexample was found, but the authors' comparison data are not given.

## 6. References

Ref. [36] supports the matching formalism but not Eq. 9c as printed. Ref. [30] supports a sub-33 MHz bound only indirectly. Refs. [4], [16] and [28] support their uses. All were read as arXiv versions. Other references were checked for their bibliographic records only, or not at all (see Appendix C).

## 7. Methods

Spectroscopy and the circuit fit are the strongest part, although fitted L, CJPA, Ic and uncertainties are missing. The gain measurement lacks a shown reference, κ and a control. Fringes in the spectroscopy point to a non-flat microwave environment that is not discussed. No data or code statement is given.

## 8. What would settle the open questions

The first three are the smallest set that would resolve the Critical findings.

1. An identical-SNAIL (R = 1) array with the same resonator, coupling and package.
2. Measured κ against flux for every device, and pump-off traces against a detuned reference.
3. The unequal device re-measured with a changed line length or an attenuator at its port.
4. A circuit or electromagnetic model of the chain that yields the auxiliary mode from layout values.
5. A derivation of Eq. 8, corrected Eq. 9c, and code.
6. Flux bias and pump settings for each curve of Fig. 6c, and a corrected frequency in the abstract.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: non-periodic frequency and gain modulation predicted | established |
| A-02: theory predicts broadened bandwidth | established in part |
| B-04: model captures flux dependence | established |
| C-01: 200 MHz above 17 dB (the stated 5.4 GHz centre, C-11, is contradicted) | established in part |
| C-02: >100 MHz across >1.2 GHz | established in part |
| D-01: SNAILs act as matching inductors or amplifiers | not established |
| D-02: concept demonstrated | not established |
| D-03: model reproduces gain-bandwidths | established in part |
| E-01: improvement over identical arrays | established in part |
| E-03: new approach (as a proposal) | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Non-periodic frequency and gain modulation predicted | 1 | Supported |  | High |
| A-02 | Theory predicts broadened gain bandwidth | 2 | Partially Supported | Major | Medium |
| A-03 | Effective pump amplitude ansatz | 2 | Unsupported | Minor | Medium |
| A-04 | Self-energy expressions of Eqs. 9b and 9c | 1 | Contradicted | Minor | High |
| A-05 | Predicted flat-top bandwidth | 1 | Partially Supported | Minor | Medium |
| A-06 | Screening parameter negligible | 1 | Unsupported | Minor | Medium |
| A-07 | Periodicity of the two designs | 1 | Supported |  | High |
| B-01 | No periodicity in measured resonance | 1 | Supported |  | High |
| B-02 | Parameters from spectroscopy fit | 1 | Supported |  | Medium |
| B-03 | Gain-flux agreement without further fitting | 2 | Partially Supported | Minor | Medium |
| B-04 | Model captures flux dependence | 2 | Supported |  | Medium |
| C-01 | 200 MHz bandwidth above 17 dB | 2 | Partially Supported | Major | Medium |
| C-11 | Centre frequency of the 200 MHz band | 1 | Contradicted | Minor | High |
| C-02 | >100 MHz across >1.2 GHz of tuning | 2 | Partially Supported | Major | Medium |
| C-03 | 1.5 GHz tuning range | 1 | Partially Supported | Minor | High |
| C-04 | Single-SNAIL baseline | 1 | Unsupported | Major | High |
| C-05 | Baseline consistent with Ref. [30] | 1 | Partially Supported | Minor | Medium |
| C-06 | Factor 3–6 improvement | 2 | Partially Supported | Minor | Medium |
| C-07 | NVR comparable to Ref. [4] | 1 | Supported |  | Medium |
| C-08 | NVR rules out over-driving at all points | 1 | Unsupported | Minor | High |
| C-09 | Fractional bandwidth against state of the art | 1 | Supported |  | High |
| C-10 | Pump power at the device | 1 | Unsupported | Minor | High |
| D-01 | SNAILs act as matching inductors or amplifiers | 3 | Unsupported | Critical | Medium |
| D-02 | Concept demonstrated experimentally | 3 | Unsupported | Critical | Medium |
| D-03 | Model reproduces gain-bandwidths | 2 | Partially Supported | Major | Medium |
| D-04 | Roll-off matches | 1 | Partially Supported | Minor | Medium |
| D-05 | Effect robust to implementation | 2 | Unsupported | Minor | Medium |
| E-01 | Improvement over identical-element arrays | 2 | Partially Supported | Major | Medium |
| E-02 | Exceeds unmatched JPAs generally | 2 | Partially Supported | Minor | Medium |
| E-03 | New approach to matching | 2 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | T. Roy et al., Broadband parametric amplification with impedance engineering: Beyond the gain-bandwidth product, Applied Physics Letters 107, 262601 (2015) | full_text | confirmed |
| C-002 | N. E. Frattini et al., Optimizing the nonlinearity and dissipation of a SNAIL parametric amplifier for dynamic range, Physical Review Applied 10, 054020 (2018) | full_text | confirmed |
| C-003 | V. R. Joshi et al., Lumped-element broadband SNAIL parametric amplifier with on-chip pump filter for multiplexed readout, Physical Review Applied 24, 044003 (2025) | full_text | confirmed |
| C-004 | R. Kaufman et al., Simple high-saturation-power quantum-limited rf-SQUID-array-based Josephson parametric amplifiers, Physical Review Applied 24, 014052 (2025) | full_text | confirmed |
| C-005 | D. Moskaleva et al., Lumped-element SNAIL parametric amplifier with two-pole matching network, Applied Physics Letters 125, 164003 (2024) | full_text | confirmed |
| C-006 | J. Y. Mutus et al., Strong environmental coupling in a Josephson parametric amplifier, Applied Physics Letters 104, 263513 (2014) | full_text | confirmed |

## Appendix C: Limits of this review

- No raw data or code were available. Values from figures were read from renderings of 300-600 dpi.
- The gain recalculation assumed zero pump detuning and used the parameters stated with Fig. 3; LM was varied to match the plotted shapes.
- Refs. [36], [30], [4], [15], [28], [16] were read as arXiv versions, not as published.
- Citation verification (all) covers the six sources this review relies on (Appendix B). The paper's background references were checked for records only; Refs. [19-26], [32], [33], [37-40] print no identifier and [35] was not checked.
- The search for prior proposals and for broader unmatched amplifiers was brief.
