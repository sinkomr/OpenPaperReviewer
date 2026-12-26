# Review of "A scalable edge-pass Purcell filter for high-fidelity readout of superconducting qubits"

| | |
|---|---|
| Paper | arXiv:2608.13627v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper builds two-section lumped-element high-pass and low-pass filters on a readout feedline and reports single-shot readout near 99.5% in 150 ns and 130 ns, single-qubit gates near 99.9%, T1 above a computed filter-free Purcell limit, and a filter mode usable for reset. The readout, gate and reset-channel observations stand as written. The lifetime and architecture claims hold in narrower form. The most important problem is that the measured rise of T1 with filter order is much larger than the paper's own simulations predict (25 us measured against at most about 9 us), so the model confirms only the direction of the trend, and the rise is not shown to be a Purcell effect. In addition, one low-pass qubit does not clearly exceed the paper's filter-free limit, that limit ignores higher resonator modes, and prior high-pass designs are closer to this one than the text indicates.

**In plain language.** The authors made on-chip filters meant to let a qubit be read quickly without letting it lose its energy through the readout wire. The reading and control of the qubits work well. The filters appear to help the qubits keep their energy, but the reason given for why larger filters do better is not borne out by the authors' own calculations. The idea of a complete, scalable system built from these filters is still a proposal.

## 2. What the paper establishes

- Both filter types were fabricated with transmission edges near their design values (A-01, A-07), from correctly computed prototype coefficients (A-02, A-03).
- Readout fidelities of 99.46(4)% and 99.49(3)% under the stated multilevel protocol (B-01, B-02), with well separated best-qubit histograms.
- Single-qubit gate fidelities near 99.9% on both (B-03, B-04).
- Mean T1 rises monotonically across the four order groups (C-05).
- A narrow filter-related mode that empties a low-pass qubit, and resonator-assisted reset in about 0.2 us (D-01, D-02, D-04).
- Simulations show deeper protection with higher order and with two sections rather than one (C-07, C-09, C-11, C-12).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The order dependence of T1 is not explained by the model (C-03, C-04, C-06)

Fig. 3b gives mean T1 of 35, 38, 47 and 60 us for orders 5 to 11. The paper says its predicted lifetimes confirm this; they agree in direction only. Add the simulated Purcell rate to a fixed internal lifetime of 60 us: from Fig. 3f at 4.9 GHz (Purcell limits about 1e3, 2e4 and 3e5 us for orders 5, 7, 9) the prediction is 56.6, 59.8 and 60.0 us; from the Fig. S4c entries (361, 8030, 1.14e5 us at 5 GHz) it is 51.5, 59.6 and 60.0 us. Explaining the data would need Purcell limits of about 84, 104 and 217 us, 4 to over 1000 times shorter than simulated. This is a calculation from the paper's numbers; the assumption is that internal loss is the same in all groups. That assumption is itself untested: all four groups are on one chip (pp. 2, 4), which removes chip-to-chip differences, but there is one group per order and no frequency table. Either the fabricated stopband is far leakier than simulated, or internal loss differs between groups, or the qubits sat at other frequencies. **To resolve:** T1 against frequency for each order with the model overlaid, qubit frequencies listed, and a replicate chip or switchable device.

#### I-2: The size of the gain over the filter-free limit is not established (C-01, C-02)

Fig. 3c: medians against Eq. (3) bars are 66/7, 60/9.5, 60/22, 30.5/7, 24/7.5 and 30/29 us (read to about 1 us). L3 does not clearly exceed its limit and its lower quartile is below it. The bars carry no uncertainty, g is not given, and no filter-free device was measured. Eq. (3) keeps one resonator mode. The authors could answer that higher modes lower the true limit for a qubit above its resonator, as in the low-pass device [C-005], so L3 too may be protected; this is not computed for L3. The same source implies longer true limits for a qubit below its resonator, so the high-pass ratios (about 2.7 to 9) may be overstated. **To resolve:** inputs per qubit and a multimode filter-free calculation.

#### I-3: Novelty, bandwidth freedom and the unified architecture are stated too broadly (E-01, E-02, E-06)

Ref. [39] already uses interdigital capacitors and spiral inductors with a 6.50 GHz high-pass cutoff, readout resonators in the passband above the qubits, and a standing-wave mode between filters for reset [C-001]. Ref. [40] demonstrates an on-chip lumped high-pass Purcell filter over 7.05-7.82 GHz, run below its cutoff [C-002]. What is new here is a single high-pass or low-pass feedline filter serving both roles. Readout resonators spanned only 0.2 GHz, and their linewidths varied 2.7 times (high-pass) and 4.2 times (low-pass). Readout and lifetime for the high-pass case come from different chips; reset was shown only on the low-pass chip; the filter-mode reset takes 8.5 us against 100 ns in Ref. [39]. **To resolve:** a comparison with [39] and [40], a wide-band multiplexed test, and one device showing all three functions.

## 4. Minor and cosmetic points

- The low-pass dissipation mode (5.76 GHz) is detuned from the sweet spot (about 6.1 GHz, T1 about 30 us there) and is used for reset, but unlike the high-pass mode it lies inside the tuning range; the usable band should be stated (A-08).
- Compactness follows qualitatively from lumped elements (a broadband CPW filter is 37.5 mm long [C-003]), but no area is given (A-06). The footprint and wiring saving refers to an envisioned architecture (E-05).
- Eq. (2) has the impedance factor inverted; it should read C = g/(Z0 wc), L = g Z0/wc (A-04).
- Fig. S4 does not support "grows with m + n": the weaker section sets the limit (C-10).
- S21 traces are not normalized, so insertion loss and deep rejection are untested (A-05, B-05).
- The benefit of multilevel classification is not shown (B-06).
- No residual reset populations; cause of the timescale difference untested (D-03, D-06).
- The substrate-loss value in the model is not given (C-08).
- Readout F = 1/2[P(0|g)+P(1|e)]; in the F = 1 - P(e|g) - P(g|e) convention [C-006] 99.46% reads as 98.9%. State shots, qubit number, and what (4) means. State gate length and error convention for benchmarking.
- The high-pass cutoff is 6.5 GHz in the design text and 6.3 GHz in the simulations. Fig. 2c,f axes read "IQ protection", presumably "projection". Ref. [43] lacks the book title. The text says qubits are "directionally coupled", presumably "directly".

## 6. References

The four sources read for Phase 4 are in order as records. Refs. [22] and [26] support their use. Ref. [39] supports its use, but the text does not say how close it is to the present design. Ref. [40] is cited as part of a diplexer scheme, while it is itself a high-pass Purcell filter. Other references were checked for record only where they carry an identifier; Ref. [15] has a published correction, not examined here, and no verdict rests on it.

## 7. Methods

Sound: prototype synthesis, building both filter types, histogram and benchmarking data shown. Gaps: no S21 normalization; readout and benchmarking details missing; the Purcell comparison lacks inputs and a filter-free control, and the model is never overlaid on the data; reset has no numbers; data only on request.

## 8. What would settle the open questions

1. T1 against frequency per filter order, with model overlay, listed frequencies and a replicate chip (resolves I-1, the most decisive).
2. g, detuning and a multimode filter-free limit for each qubit (I-2).
3. A comparison with Refs. [39] and [40], with areas (I-3).
4. Multiplexed readout over at least 1 GHz with measured linewidths (I-3).
5. A statement of the low-pass operating band.
6. Residual population against time for both reset channels.

There is no Critical finding.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: Scalable edge-pass filter introduced | established in part |
| E-02: Resonators freed from bandwidth limits | established in part |
| B-01: HPF readout 99.46(4)% in 150 ns | established |
| B-02: LPF readout 99.49(3)% in 130 ns | established |
| B-03: Gates 99.94% and 99.93% | established |
| C-01: T1 well above filter-free limit | established in part |
| C-03: Protection deepens with order | established in part |
| D-01: Dissipation mode offers reset | established |
| E-06: Unified compact architecture | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Two filter variants | 1 | Supported | none | High |
| A-02 | Prototype coefficients | 1 | Supported | none | High |
| A-03 | High-pass element values | 1 | Supported | none | High |
| A-04 | Low-pass element values | 1 | Contradicted | Minor | High |
| A-05 | Simulation against measurement | 1 | Partially Supported | Minor | Medium |
| A-06 | Compactness | 2 | Partially Supported | Minor | Medium |
| A-07 | HPF mode placement | 1 | Supported | none | Medium |
| A-08 | LPF mode placement | 2 | Partially Supported | Minor | Medium |
| B-01 | HPF readout fidelity | 2 | Supported | none | Medium |
| B-02 | LPF readout fidelity | 2 | Supported | none | Medium |
| B-03 | Gate fidelities | 1 | Supported | none | Medium |
| B-04 | Compatibility with gates | 1 | Supported | none | Medium |
| B-05 | Passband loss | 1 | Partially Supported | Minor | Medium |
| B-06 | Multilevel classification | 1 | Unsupported | Minor | Medium |
| C-01 | Lifetime above filter-free limit | 2 | Partially Supported | Major | Medium |
| C-02 | All qubits exceed the limit | 2 | Contradicted | Major | Medium |
| C-03 | Protection against order | 2 | Partially Supported | Major | Medium |
| C-04 | Order as sole variable | 2 | Partially Supported | Major | Medium |
| C-05 | Measured T1 trend | 1 | Supported | none | Medium |
| C-06 | Model against measured trend | 2 | Partially Supported | Major | Medium |
| C-07 | Expected order dependence | 1 | Supported | none | High |
| C-08 | Floor of simulated T1 | 1 | Cannot Evaluate | Minor | Medium |
| C-09 | Two sections against one | 1 | Supported | none | High |
| C-10 | Asymmetric filter limits | 2 | Contradicted | Minor | High |
| C-11 | Position dependence | 1 | Supported | none | High |
| C-12 | Voltage node | 1 | Supported | none | High |
| D-01 | Reset channel | 2 | Supported | none | Medium |
| D-02 | Resonator reset | 1 | Supported | none | Medium |
| D-03 | Dissipation-mode reset time | 2 | Partially Supported | Minor | Medium |
| D-04 | Two dips | 1 | Supported | none | High |
| D-05 | Linewidth and order | 1 | Supported | none | Medium |
| D-06 | Cause of timescale | 1 | Unsupported | Minor | Medium |
| E-01 | Introduction of the edge-pass filter | 2 | Partially Supported | Major | Medium |
| E-02 | Bandwidth freedom | 2 | Partially Supported | Major | Medium |
| E-03 | Limit of bandpass filters | 1 | Supported | none | Medium |
| E-04 | Integration compatibility | 1 | Supported | none | Medium |
| E-05 | Footprint and wiring | 2 | Unsupported | Minor | Medium |
| E-06 | Unified architecture | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ding et al., arXiv:2407.21332 | full_text | confirmed |
| C-002 | Smitham et al., arXiv:2503.10750 | full_text | confirmed |
| C-003 | Bronn et al., APL 107, 172601 (preprint read) | full_text | confirmed |
| C-004 | Sete et al., PRA 92, 012325 (preprint read) | full_text | confirmed |
| C-005 | Houck et al., PRL 101, 080502 (preprint read) | full_text | confirmed |
| C-006 | Walter et al., PR Applied 7, 054020 (preprint read) | full_text | confirmed |
| C-007 | Magesan et al., PRA 85, 042311 (preprint read) | full_text | confirmed |

## Appendix C: Limits of this review

- Journal versions were not opened; preprints were read, several only in the relevant passages.
- Plot values were read from 300 dpi renders; the uncertainties given are reading uncertainties.
- Raw data and simulation files are not available. Qubit frequencies during T1 and readout, and g, are not stated.
- Pozar (Ref. [43]) and references without identifiers were not checked.
- Prior-work search was brief (two web searches and the paper's own list); it is not a novelty search.
