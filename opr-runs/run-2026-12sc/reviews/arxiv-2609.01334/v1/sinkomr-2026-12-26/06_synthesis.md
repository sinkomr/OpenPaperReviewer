# Review of "Fast Microwave-free State Preparation and Measurement of Superconducting Qubits"

| | |
|---|---|
| Paper | arXiv:2609.01334v1 |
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

The paper reports preparing and reading a high-coherence qubit with flux ramps on a coupled flux qubit, and amplifying the result with two quantum flux parametrons (QFPs). The core mechanism is shown: a model that matches spectroscopy, high-fidelity |0⟩ and |1⟩ signals on example devices, a per-state error distribution over 282 devices, Ramsey fringes prepared and read with flux ramps, and QFP errors near 10⁻⁵. The headline numbers are narrower than written. The single most important point: the abstract's ">99% fidelity" describes good devices, while the median |1⟩ error over the 282 devices is about 2.4% (read from Fig. 2D). In addition, "10 ns" is the duration of one flux ramp, "15 ns" is a sum of stage times with no end-to-end measurement, and the "order of magnitude" speed advantage is not shown: against published dispersive readout windows the ratio is about three to six. No finding is rated Critical: each headline claim survives in a narrower form.

**In plain language.** The team shows a new way to set and read a superconducting qubit without the usual microwave pulses, and it works well on their better chips. A typical chip is less accurate than the summary suggests. Some of the speed figures describe parts of the process rather than a measured whole.

## 2. What the paper establishes

- **A working flux-ramp mechanism.** The circuit model reproduces the measured spectrum (A-02), shows the adiabatic path from a qubit excitation to a circulating current (A-01), and, simulated in time, follows the measured Δ scan and a 130 mK transition curve (C-02, F-06). A Boltzmann estimate agrees with the shoulder height in that curve.
- **High fidelity on the best devices.** The example device and the best of the 282 reach about 99.7% state-averaged SPAM fidelity (B-05, C-02).
- **The expected ramp-time trade-off**, with errors falling steeply for ramps up to about 10 ns (B-06).
- **Device statistics shown openly.** The error distribution for each prepared state over six fabrication lots is given (Fig. 2D), which is more informative than a single best value.
- **A QFP chain with about 10⁻⁵ assignment error** above 2 ns anneal time, tested with an emulated input as the paper says (E-03).
- **Coherence times for an example qubit**: T1 ≈ 50 µs (D-07).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The quoted fidelity is not typical of the devices (B-01, B-03)

The abstract says preparation and readout reach ">99% fidelity"; the introduction says "consistent fidelities approaching 99%". Fig. 2D, digitised here (about ±5% in error and ±0.02 in CDF), gives median errors of 5.3×10⁻³ for |0⟩ and 2.4×10⁻² for |1⟩, plotted means of about 1.3×10⁻² and 4.0×10⁻², and |1⟩ error below 1% for only about 15% of devices. The errors span nearly three decades. The device used for Fig. 2C (|1⟩ error about 4×10⁻³) lies in the best few percent. What is established: selected devices exceed 99%, and the average of the two states' median fidelities is about 98.5%. To resolve: state median, quartiles, yield, exclusions, the anneal duration used for Fig. 2D and the rule for choosing the shown device, and word the abstract to match.

![Cumulative distributions of SPAM error for prepared |0⟩ and |1⟩ over 282 devices](figures/fig2d_spam_cdf.png)

*What to look at: the |1⟩ curve (orange) is at only about 0.15 at an error of 10⁻². From Fig. 2D of R. Abraham et al., arXiv:2609.01334v1; cropped, otherwise unchanged.*

#### I-2: The stated durations are not measured operation times (B-02, C-01, E-04)

About 10 ns is the optimum α anneal duration (Fig. 2C caption). Preparation is four legs, anneal, Δ pulse, unanneal and Δ return (Fig. 2A), so with 10 ns ramps it takes more than 10 ns unless the legs are overlapped, which is not said; the reciprocity argument covers only one leg. No preparation or reset of |0⟩ is described. The 15 ns conversion adds 10, 2.5, 2.5 and under 1 ns from Fig. 4A. The flux qubit and the QFPs were characterised separately, the QFPs with the flux qubit unannealed, and no ADC output or timing data are shown. The text also uses a second readout path through a tunable resonator, and does not say which path produced Figs. 2, 3 and S2; the earlier design of that path reported 98.6% with 80 ns of integration [C-004]. What is established: each ramp can be about 10 ns, each QFP about 2.5 ns, and a 15 ns budget is plausible. To resolve: a timing diagram and ADC statistics for the full 15 ns sequence.

#### I-3: "An order of magnitude faster" is not shown; published windows give three to six times (G-02)

Published dispersive readouts reach 98.25% in 48 ns and 99.2% in 88 ns [C-001], 99.77% average over four qubits in 56 ns [C-002], and 99.1% with a 40 ns pulse [C-003]. Against 15 ns these are factors of about 3.2, 5.9, 3.7 and 2.7. Those are pulse or integration windows, while 15 ns is a quantum-to-digital time. Adding resonator ring-down and processing would raise the ratio (the 40 ns pulse is followed by about 60 ns of resonator decay [C-003]); the paper gives no like-for-like latency and its 15 ns is unmeasured (I-2), so a tenfold gap is neither shown nor ruled out. The narrower statement that the proposed chain could be several times faster stands. To resolve: end-to-end latency for both methods, defined the same way.

#### I-4: "Maintaining qubit coherence" has no comparison (D-06)

The evidence is one Ramsey decay (T2* ≈ 24 µs) and one T1 = 50 µs, not said to be the same device, with no reference qubit without the flux qubit and no statistics over the 282 devices. A two-mode estimate made here, assuming the flux qubit's Q of about 2×10⁵ holds at idle, gives a Purcell limit of about 110-420 µs, so the flux qubit could supply a noticeable part of the decay. What is established: a coupled qubit can have these coherence times. To resolve: T1 and T2 distributions with and without the flux qubit.

#### I-5: SFQ compatibility is argued, not shown (G-03)

The methods use flux ramps and pulses, which superconducting digital circuits can in principle supply, and the wide Δ and duration margins (Figs. 2B, 2C) make that plausible. No SFQ-generated waveform is used and no tolerance on amplitude, bandwidth or noise is set against a DAC. What is established: the control signals are of a suitable type. To resolve: drive the sequence from on-chip SFQ DACs or publish the required waveform tolerances.

#### I-6: Independence of qubit frequency is not measured (B-11)

The discussion says preparation and readout are robust to qubit-frequency changes and need no recalibration. No figure gives SPAM error against qubit frequency; Fig. 3B spans about 1.5 MHz at 6.766 GHz and shows Ramsey spectra. Design reasoning makes some insensitivity plausible, but the swap point and the two-level systems crossed both move with frequency. G-06 (simpler, longer-lived calibration) rests on this. To resolve: SPAM error against frequency over hundreds of MHz with fixed waveforms.

## 4. Minor and cosmetic points

- A-03: Fig. 1D shows a swap splitting near 3 GHz; the text says 1-2 GHz (they agree only if the text means half the splitting).
- A-04: the Δ window with about 1% error for both states is near 5 mΦ0 (Fig. 2B), not 10.
- A-05: detuning reduces, but is not shown to remove, loss through the flux qubit.
- B-04: no per-device optimum duration is shown for the 282 devices.
- B-12: preparation and state projection are microwave-free; the ADC path is stated without data, and the chain behind each figure (ADC or microwave-read resonator) should be given.
- B-07: Fig. 2C suggests τLZ ≈ 1.1-1.2 ns; 1.5 ns is quoted with no fit.
- B-08, B-10, F-01, F-05: the causes assigned to the errors and decay peaks are not separated by measurement. The |0⟩ errors cannot be photon loss.
- B-09: the thermalisation beyond 10 µs is not shown (data end at 1 µs).
- C-03, C-04: margins are shown for Δ amplitude and ramp duration only; |3⟩ preparation is not shown.
- D-01: the superposition's fidelity and total preparation time are not quantified.
- D-02, D-05: T2* is 24.0(6) µs in the text and 23.7(6) µs in Fig. 3C; the text swaps the panel letters 3B and 3C; no model curve for the frequency arch.
- D-03, D-04: the Ramsey signal is aliased; the delay step and unfolding are not given, so the absolute frequency match cannot be checked.
- E-01, E-02: the QFP test used an emulated input (stated); per-stage current gain is not shown.
- F-02, F-03, F-04: quality-factor data are not shown; the Landau-Zener expression π²g²/ν is right only if g is the full splitting; the quoted TLS density is 2.3 times below the value in [C-008] and several times below a conversion of the fits in [C-009].
- G-01, G-05: "∼100 ns" and "requires quantum-limited amplifiers" are stronger than the literature supports [C-001, C-002, C-003, C-010].
- G-07: the data repository is not identified.
- Cosmetic: "teh" (p. 3); Fig. 2B's axis is labelled "Visibility" for what look like state probabilities; the Fig. S2 caption cites [26-28] where [28, 29] are meant.

## 6. References

- [4] Walter and [5] Spring: support fast dispersive readout; neither supports a tenfold gap to 15 ns.
- [11] Jordan: supports the statement that the SFQ control demonstrated used an RF clock at millikelvin.
- [12] Grover: supports QFP amplification and isolation; its resonator readout used 80 ns of microwave integration. The DOI registry lists a "correction" entry, for which no notice text was found.
- [13] patent: describes the ADC design; no timing measurement found.
- [30] Martinis: same order of TLS density, 2.3 times higher.
- [31] Zanuz: defect density scales with junction area; its fitted slopes, converted, are several times the paper's value (processes and counting differ).
- Not cited and worth citing: a 40 ns dispersive readout [C-003], readout without a quantum-limited amplifier [C-010], and flux-pulse single-qubit gates, with microwave reset and readout [C-011].

## 7. Methods

Sound: the fitted circuit model checked against three data sets; per-state error statistics over many devices; shot-noise bars on the QFP data; the QFP test design that separates chain error from qubit error. Gaps: no shots, uncertainties, exclusions or pre-selection statement for the SPAM data; no timing diagram or end-to-end run; no coherence control; no frequency or drift sweep; no parameter table for the model; no quantitative loss budget; no repository identifier. Cryostat base temperature is not stated.

## 8. What would settle the open questions

No finding is Critical. The first four items would resolve most Major findings; I-5 needs an SFQ-driven demonstration or waveform tolerances.

1. Median, quartiles, yield and exclusions for the 282 devices at a stated duration (I-1).
2. An end-to-end run through the ADC with a timing diagram, preparation and reset included (I-2, I-3).
3. T1 and T2 with and without the flux qubit over several devices (I-4).
4. SPAM error against qubit frequency and over time with fixed waveforms (I-6).
5. The delay step and alias unfolding for the Ramsey data; an error budget from Γ1(α).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: >99% fidelity preparation and readout | established in part |
| B-02: 10 ns for either operation | established in part |
| B-03: consistent fidelities approaching 99% | established in part |
| B-05: top devices reach 99.7% | established |
| D-06: coherence maintained | established in part |
| E-04: quantum-to-digital conversion in 15 ns | established in part |
| G-02: an order of magnitude faster | established in part |
| G-03: compatible with SFQ digital control | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Adiabatic path in the model | 1 | Supported | none | High |
| A-02 | Model matches spectroscopy | 1 | Supported | none | High |
| A-03 | Swap anticrossing size | 1 | Partially Supported | Minor | Medium |
| A-04 | Width of the Δ window and flux-drift robustness | 2 | Partially Supported | Minor | Medium |
| A-05 | Idle hybridization is harmless | 2 | Partially Supported | Minor | Medium |
| B-01 | Fidelity above 99% | 2 | Partially Supported | Major | High |
| B-02 | 10 ns for either operation | 3 | Partially Supported | Major | High |
| B-03 | Consistent fidelities approaching 99% across devices | 2 | Partially Supported | Major | High |
| B-04 | Optimal 10 ns across 282 qubits | 2 | Unsupported | Minor | High |
| B-05 | Top devices reach 99.7% | 2 | Supported | none | High |
| B-06 | Landau-Zener errors at short ramps | 1 | Supported | none | Medium |
| B-07 | Value of τLZ | 1 | Partially Supported | Minor | Medium |
| B-08 | Origin of the long-ramp error | 2 | Partially Supported | Minor | Medium |
| B-09 | Thermalization beyond 10 µs | 1 | Cannot Evaluate | Minor | High |
| B-10 | Why |1⟩ errors are larger | 2 | Partially Supported | Minor | Medium |
| B-11 | Independent of CQ frequency, no recalibration | 2 | Unsupported | Major | Medium |
| B-12 | No microwave coupling to quantum circuits needed | 2 | Partially Supported | Minor | Medium |
| C-01 | Preparation is the reciprocal of readout, so 10 ns | 2 | Partially Supported | Major | High |
| C-02 | |1⟩ prepared and read with high fidelity | 2 | Supported | none | High |
| C-03 | Wide margins in all pulse parameters | 2 | Partially Supported | Minor | High |
| C-04 | Higher excited states | 2 | Partially Supported | Minor | High |
| D-01 | Superposition preparation in 10 ns | 2 | Partially Supported | Minor | Medium |
| D-02 | Ramsey decay time | 1 | Partially Supported | Minor | High |
| D-03 | Ramsey frequency matches f01 | 1 | Cannot Evaluate | Minor | High |
| D-04 | Microwave-free spectroscopy | 2 | Partially Supported | Minor | Medium |
| D-05 | Frequency varies with idle flux as expected | 1 | Partially Supported | Minor | Medium |
| D-06 | Coherence maintained | 2 | Partially Supported | Major | High |
| D-07 | T1 = 50 µs | 1 | Supported | none | High |
| E-01 | QFP stages add 5 ns and about 1E-5 error | 2 | Partially Supported | Minor | High |
| E-02 | Tenfold gain per stage | 2 | Cannot Evaluate | Minor | High |
| E-03 | QFP1 error down to 1E-5 | 1 | Supported | none | High |
| E-04 | Full quantum-to-digital conversion in 15 ns | 3 | Partially Supported | Major | High |
| F-01 | Photon loss dominates SPAM infidelity | 2 | Unsupported | Minor | Medium |
| F-02 | Dielectric-loss floor of 1E-3 | 1 | Cannot Evaluate | Minor | High |
| F-03 | TLS infidelity estimate | 1 | Partially Supported | Minor | Medium |
| F-04 | TLS density in line with literature | 1 | Partially Supported | Minor | Medium |
| F-05 | Decay peaks are strongly coupled TLS | 2 | Unsupported | Minor | Medium |
| F-06 | Simulated S-curve without fitting | 1 | Supported | none | High |
| G-01 | State of the art needs about 100 ns | 1 | Partially Supported | Minor | High |
| G-02 | An order of magnitude faster than state of the art | 3 | Partially Supported | Major | Medium |
| G-03 | Compatible with scalable superconducting digital control | 2 | Partially Supported | Major | Medium |
| G-04 | SFQ control still needs a microwave tone | 1 | Supported | none | Medium |
| G-05 | Readout requires quantum-limited amplifiers | 1 | Partially Supported | Minor | Medium |
| G-06 | Calibration simpler and longer-lived | 2 | Unsupported | Minor | High |
| G-07 | Data and code in a public repository | 1 | Cannot Evaluate | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Walter et al. 2017 (arXiv:1701.06933v2) | full_text | confirmed |
| C-002 | Spring et al. 2025 (arXiv:2409.04967v2) | full_text | confirmed |
| C-003 | Sunada et al. 2022 (arXiv:2202.06202v2) | full_text | confirmed |
| C-004 | Grover et al. 2020 (arXiv:2006.10817v2) | full_text | confirmed |
| C-005 | Ballard et al., US 11,486,910 B1 | full_text | confirmed |
| C-006 | Jordan et al. 2026 (arXiv:2503.09879v3) | full_text | confirmed |
| C-007 | Liu et al. 2023 (arXiv:2301.05696v1) | full_text | confirmed |
| C-008 | Martinis et al. 2005 (arXiv:cond-mat/0507622v1) | full_text | confirmed |
| C-009 | Zanuz et al. 2025 (arXiv:2407.18746v1) | full_text | confirmed |
| C-010 | Chen et al. 2022 (arXiv:2208.05879v1) | full_text | confirmed |
| C-011 | Zhang et al. 2020 (arXiv:2002.10653v1) | full_text | corrected |
| C-012 | Wei et al. 2008 (arXiv:0801.4417v1) | full_text | confirmed |
| C-013 | Wolff et al. 2026 (arXiv:2602.11469v1) | full_text | confirmed |
| C-014 | Zener 1932 | metadata | unverified |

## Appendix C: Limits of this review

- Verification changed one attribution: [C-011] uses flux pulses for gates only, not for reset.
- No finding rests on the unverified source (Zener); the Landau-Zener expression used for F-03 is derived in the claim block.
- Preprints were read in place of the published versions for C-001 to C-004, C-006 to C-009, C-012; open copies only, and only the passages that bear on the findings.
- Reference records [16], [18], [20], [22], [26] were not checked; [7, 8] and [26] were not opened, so statements resting on them are not verified.
- Values read from Figs. 1D, 2B, 2C and 2D carry the reading uncertainties given; the underlying data are not available.
- The speed comparison is not an exhaustive search for the fastest published readout.
- The review did not rebuild the circuit simulation (parameters are not listed).
