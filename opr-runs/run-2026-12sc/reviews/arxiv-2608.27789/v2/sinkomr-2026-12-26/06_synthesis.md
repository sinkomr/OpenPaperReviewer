# Review of "Scaling Alternating-Bias-Assisted Annealing for Precision Transmon Frequency Targeting on Superconducting Quantum Processors"

| | |
|---|---|
| Paper | arXiv:2608.27789v2 |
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

The paper reports room-temperature alternating-bias annealing (ABAA) of Josephson junctions on 150 mm wafers, parallel tuning, the dependence of yield and speed on breakdown voltage, and one 36-qubit, four-chiplet processor. The wafer-scale resistance results and the breakdown-voltage trends are well shown, and the processor numbers reproduce from the 36 printed values. The one major point is the closing statement that the results confirm efficacy and scalability for high-precision Hamiltonian targeting: it holds for resistance and for neighbour detunings, but the measured qubit frequencies sit 132 MHz from design on the single device cooled. The tuned frequency prediction also disagrees with the paper's own resistances and model, and needs checking (D-02).

**In plain language.** The authors can adjust the electrical resistance of the key circuit elements very evenly across a whole wafer. On the one processor they tested cold, the qubits' frequencies relative to each other came out close to plan, but all of them were shifted upward by a similar amount. The paper says so, and its causes are not yet measured.

## 2. What the paper establishes

- A resistance spread of about 0.50% just after tuning across 14 parallel-tuned wafers, matching 0.53% for 10 serial ones (A-01, B-03).
- 738 of 747 screened junctions surviving on one wafer (A-02, A-04), and the arithmetic of the projection to more chiplets (A-03).
- Aging of one wafer over 14 weeks, decomposed into within-chiplet and between-chiplet parts (A-06, A-08).
- A throughput gain measured up to 27 channels (B-01).
- A strong dependence of short probability, and a weaker one of tuning time, on wafer breakdown voltage (C-01, C-02, C-03).
- On the processor: a measured error of 132 ± 30 MHz, a within-chiplet spread of 20 MHz comparable to the earlier chip-scale result, no per-qubit correlation between predicted and measured error, small detuning errors, and couplers left undisturbed (D-01, D-03, D-04, D-05, D-07, D-09).
- A working device with 99.5% median best-per-edge CZ fidelity and stated coherence times (E-01, E-05).

Printing all 36 predicted and measured values (Fig. S1) is a method done well: every summary statistic checked from it reproduced. Untuned couplers give a useful internal comparison.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: "High-precision Hamiltonian targeting" is wider than the processor result (E-03)

The abstract says the results confirm efficacy and scalability. What is shown is resistance precision at wafer scale (A-01) and, on one processor, detunings within 32 MHz of design with 1 MHz mean error (D-07). The absolute frequencies are 132 ± 30 MHz from design against a prediction of 9 ± 12 MHz (Table III), predicted and measured errors are uncorrelated (D-05), and no untuned processor was cooled. Section V and Appendix A state the offset and attribute it to charging energy and the Ambegaokar–Baratoff coefficient, neither measured for this device (D-06). The strongest form supported: ABAA holds resistance to about 0.5% and, on one device, gave relative frequencies close to design; absolute frequency targeting is not yet at that level. The paper does report the offset in the abstract, and the neighbour detunings on which its design is built are met on average; but its closing statements do not limit the result to relative frequencies. A second processor with measured α_AB and E_C would settle it.

## 4. Minor and cosmetic points

- D-02: Eq. (S2) with a tuned resistance 0.39% above target gives about −9 MHz; the paper states +9 ± 12 MHz. The as-fabricated and coupler rows agree with the model. Per qubit, the predictions rise with resistance excess where they should fall; qubits 5 and 11 are above target in both. An unstated step or a processing error could explain it; a sign flip alone does not reproduce every qubit.
- A-07: Aging is called a major error source. That fits storage of weeks to months; for the processor, with about a week before cooldown, it adds at most about 5 MHz in quadrature (reviewer's estimate).
- A-09: "Reasonable temporal stability" cites the spread only; the mean drifted 2.2% (about 50 MHz).
- A-05: Independence of the pulse-level short rate from tuning distance is not shown.
- B-02: The 30-fold gain is an extrapolated annealing-time ratio without overheads; the method of extrapolation and the count of 108 channels need explanation.
- C-04: The exponential form of tuning time against breakdown voltage is not singled out by the data.
- C-05: Oxidation-parameter trends are stated without data.
- C-06: Neither [36] nor [37], in the versions read, reports a breakdown-voltage correlation.
- C-07: A fixed 0.82 V would probably also have met the short-rate target (reviewer's estimate from Fig. 3a), so the value of adapting the voltage is not isolated.
- D-06: The cause of the offset is proposed, not measured; anharmonicity data would test the charging-energy part.
- D-08: Chiplet offsets differ by up to 55 MHz, contrary to the reason given for equal TC and IMC errors; IMC errors are about 1.6 times larger, with no test reported.
- D-10: No coupler frequency tolerance is given, and [13] states none.
- E-02: The detuning–fidelity association is weak and not significant per edge.
- E-07: Ref. [32] is a spectroscopy study of minerals and glasses, not of junctions or qubits.
- Cosmetic, no claim: Sec. III points to "Fig. 3(a)" for the y = x/2 line of Fig. 2(a); Appendix B points to "Figure S1(a)" for the flow chart of Fig. S2(a); Table S2 labels a row "ABAA, parallel" that includes serial wafers.

## 6. References

[28] supports the values taken from it. [13] does not give the coupler tolerance it is cited for. [32] does not support the sentence it is attached to. [36] and [37] concern barrier structure; in the versions read neither reports breakdown voltage, and the published forms could not be read in full. [33] supports the fast-then-slow relaxation description. [20] and [27] were consulted for the values and coherence statements. Other references were checked only as records, where they carry an identifier.

## 7. Methods

Resistance statistics across wafers are solid; yield rests on one wafer and ± is undefined. The frequency model lacks its constant and measured inputs and has the inconsistency above. Cryogenic validation is one device. The breakdown-voltage study lacks the test protocol and fit statistics. Gate benchmarking reports p-values candidly but has no per-edge uncertainties. There is no data or code statement.

## 8. What would settle the open questions

1. A second processor with α_AB from witness junctions and measured anharmonicities (E-03, D-06). This alone would resolve the major point.
2. Per-qubit resistances, targets and model inputs, to resolve the predicted values (D-02).
3. Per-wafer yield and short-rate tables, with the breakdown test protocol (A-02, C-02).
4. A fixed 0.82 V comparison (C-07) and a controlled detuning sweep (E-02).
5. Corrected references [32], [36], [37] and a stated coupler tolerance.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: 0.50% wafer-scale resistance precision | established |
| A-02: 98.8% short-free component yield (one wafer) | established |
| C-01: yield and speed correlate with breakdown voltage | established |
| C-02: breakdown voltage as process control parameter | established |
| D-01: 132 ± 30 MHz measured targeting error | established |
| E-01: processor with high median gate fidelity | established |
| E-03: efficacy and scalability for Hamiltonian targeting | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Wafer-scale resistance precision | 2 | Supported | none | High |
| A-02 | Short-free component yield | 2 | Supported | none | Medium |
| A-03 | Projected short-free chiplet count | 2 | Supported | none | Medium |
| A-04 | Short probability per pulse | 1 | Supported | none | High |
| A-05 | Pulse-level short ratio independent of distance | 2 | Unsupported | Minor | High |
| A-06 | Aging of the tuned distribution | 1 | Supported | none | High |
| A-07 | Aging as a major error source | 2 | Partially Supported | Minor | Medium |
| A-08 | Wafer spread dominated by chip-to-chip offsets | 1 | Supported | none | High |
| A-09 | Temporal stability of tuned wafer | 1 | Partially Supported | Minor | High |
| B-01 | Throughput gain at 9 channels | 1 | Supported | none | High |
| B-02 | Thirty-fold gain at 108 channels | 2 | Partially Supported | Minor | High |
| B-03 | Serial and parallel precision equivalent | 2 | Supported | none | Medium |
| C-01 | Yield and speed correlate with BDV | 2 | Supported | none | High |
| C-02 | BDV as a process control parameter | 2 | Supported | none | Medium |
| C-03 | Exponential fall of short probability | 2 | Supported | none | High |
| C-04 | Exponential growth of tuning time | 2 | Partially Supported | Minor | High |
| C-05 | Oxidation-parameter trends | 2 | Unsupported | Minor | High |
| C-06 | BDV–RA correlation as established | 1 | Unsupported | Minor | Medium |
| C-07 | Adaptive voltage control demonstration | 2 | Partially Supported | Minor | Medium |
| D-01 | Measured targeting error on the processor | 1 | Supported | none | High |
| D-02 | Tuned predicted error of 9 MHz | 1 | Contradicted | Minor | Medium |
| D-03 | Ninefold reduction in predicted spread | 1 | Supported | none | High |
| D-04 | Within-chiplet spread matches chip-scale ABAA | 2 | Supported | none | High |
| D-05 | No per-qubit predicted–measured correlation | 1 | Supported | none | High |
| D-06 | Cause of the systematic offset | 2 | Partially Supported | Minor | High |
| D-07 | Detunings insensitive to the common offset | 2 | Supported | none | High |
| D-08 | No TC–IMC difference in detuning error | 2 | Partially Supported | Minor | High |
| D-09 | Couplers preserved through qubit ABAA | 1 | Supported | none | High |
| D-10 | Coupler error within design tolerance | 2 | Unsupported | Minor | High |
| E-01 | Processor with high gate fidelity | 2 | Supported | none | Medium |
| E-02 | Detuning accuracy and gate ceiling | 2 | Partially Supported | Minor | High |
| E-03 | Efficacy and scalability for Hamiltonian targeting | 2 | Partially Supported | Major | Medium |
| E-04 | About 30 MHz precision in frequencies and detunings | 1 | Supported | none | High |
| E-05 | Qubit coherence on the processor | 1 | Supported | none | High |
| E-06 | First wafer-flow and chiplet implementation | 2 | Supported | none | Low |
| E-07 | Cited advance in mechanisms | 1 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | X. Wang et al., Precision frequency tuning of tunable transmon qubits using alternating-bias assisted annealing, IEEE QCE (2024) | full_text | confirmed |
| C-002 | D. P. Pappas et al., Alternating-bias assisted annealing of amorphous oxide tunnel junctions, Communications Materials 5, 150 (2024) | full_text | confirmed |
| C-003 | E. J. Zhang et al., High-performance superconducting quantum processors via laser annealing of transmon qubits, Science Advances 8, eabi6690 (2022) | full_text | confirmed |
| C-004 | L. J. Zeng et al., Direct observation of the thickness distribution of ultra thin AlOx barriers in Al/AlOx/Al Josephson junctions, J. Phys. D: Appl. Phys. 48, 395308 (2015) | full_text | confirmed |
| C-005 | S. Fritz et al., Structural and nanochemical properties of AlOx layers in Al/AlOx/Al-layer systems for Josephson junctions, Phys. Rev. Materials 3, 114805 (2019) | full_text | confirmed |
| C-006 | A. Q. Chen et al., Unlocking a fast adiabatic CZ gate and exact residual ZZ cancellation between fixed-frequency transmons using a floating tunable coupler (2026) | full_text | confirmed |
| C-007 | E. Magesan et al., Efficient measurement of quantum gate error by interleaved randomized benchmarking, Phys. Rev. Lett. 109, 080505 (2012) | full_text | confirmed |
| C-008 | C. Weigel et al., High-resolution Al L2,3-edge x-ray absorption near edge structure spectra of Al-containing crystals and glasses, J. Phys.: Condens. Matter 20, 135219 (2008) | abstract | confirmed |
| C-009 | J. R. Nesbitt, A. F. Hebard, Time-dependent glassy behavior of interface states in Al-AlOx-Al tunnel junctions, Phys. Rev. B 75, 195441 (2007) | full_text | confirmed |

## Appendix C: Limits of this review

- No raw wafer data; values from Figs. 1–4 and S2 were read from plots. Marker positions read from Fig. 4(b) are approximate; D-02 rests on the printed percentages and equations, with the per-qubit reading as support.
- Several sources were read as arXiv preprints: [20], [27], [28], [33], [36], [37] and the iRB paper. [32] was read as an abstract only. The published [37] returned HTTP 403, and [36] was only partly retrieved.
- References [2], [29], [31], [34] and most background references were not opened.
- No novelty search (E-06). No gate-calibration records were available.
