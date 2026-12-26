# Review of "Resetting a Superconducting Qubit with a Compact Colder Resistive Dissipator below the Qubit Frequency"

| | |
|---|---|
| Paper | arXiv:2611.06216v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper adds a two-transmon, thin-film-resistor dissipator to a tunable transmon and resets the qubit by swapping its excitation into the lossy mode. The device works, and the data show that it lowers the ground-state-preparation signal P(1|0) and that the mode holds less excitation than the idle qubit. The quantitative headlines are weaker than stated. The main reason concerns the process error of 0.0028: the readout correction was calibrated after the same reset, which subtracts the reset's own residual population, so the number is an excess over the reference reset and not an absolute error. The 49 → 35 mK figure rests on noisy, uncorrected counts (the histogram shown gives 41 mK), robustness was tested at a single offset, of one sign, in each pulse parameter, and the T1 comparison is too small to show "negligible" impact.

**In plain language.** The authors built a small on-chip "drain" that empties leftover energy from a quantum bit. It does remove energy, without measuring the qubit or adding wiring. How completely it does so is less certain than the paper's numbers suggest, mostly because the yardstick was calibrated using the drain itself.

## 2. What the paper establishes

- A compact two-mode resistive dissipator gives a measurement-free reset with no line of its own (A-01, A-02).
- Spectroscopy and swap dynamics give a consistent picture of the coupling, with the expected √2 scaling, and decay rates that behave as expected (A-03, A-04). Frequencies, couplings and the static decay rate agree with the circuit design (A-05); an independent linear-circuit solve in this review reproduces both simulated mode frequencies, after a charging-energy correction, though not both simulated decay rates (A-06).
- P(1|0) falls from 1.60 % to 0.66 % with one reset round (C-02).
- The mode's excitation is below the idle qubit's even allowing for readout error (D-01), so a lower-frequency element can serve as a colder sink.
- Repeated rounds settle to a low error relative to the reference reset, with larger oscillations for short waits (C-08).
- The simulated Purcell limit of more than 300 µs is of the expected size (B-03); the measured T1 groups do not differ significantly (B-02); the control-line concern is supported by cited work (D-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The process error is measured relative to the reset itself (C-05, C-06)

The SM (p.13) states that the same reset precedes both the readout-correction calibration and the tomography. For the ideal reset, F reduces to the average output ground-state probability (05_methods.md, Topic 1). If the calibration "|0⟩" carries a residual excited population p_ref, the corrected result is (p_out − p_ref)/(1 − 2p_ref). A residual common to both drops out, so ε = 0.0028 cannot certify an error of 0.0028, and the SM's statement of no systematic bias does not hold. The paper's own reference [9] describes this bias from initialization errors [C-004]. With P(1|0) = 0.66 % as a rough upper bound on p_ref, the absolute error is probably below about 1 %, if comparable settings were used for the reference. No uncertainty is given for ε, and the quoted setting lies at the low end of a scan. Resolve with an independently calibrated population measurement.

#### I-2: The temperatures 49 and 35 mK are not pinned down (C-01)

Eq. (3) applied to the paper's Fig. 3(c) values gives 50 mK without reset and 41 mK with it. The 35 mK value is the median of nine points taken with unstated mixed settings, from raw counts that include readout error; the bootstrap bars reach from a few mK to about 46 mK. The text says the measurement error is included as an offset, while the caption says it is neglected. A reduction is shown; its size in mK is not established.

![Nine repeated effective-temperature points with wide bootstrap bars](figures/fig3d.png)

*What to look at: the spread of the points and bars around the 35 mK median line, and the single no-reset dotted line. From Fig. 3(d) of Tian et al., arXiv:2611.06216v1; cropped and rescaled.*

#### I-3: Robustness is tested at one offset per parameter (C-10)

Fig. 4(c) covers ΔA = +0.001 (about 6.6 MHz of qubit detuning, estimated from the 177 MHz between A = −0.227 and −0.2; comparable to g/2π) and Δt = −2 ns (3.5 % of 57 ns). For the latter, ε exceeds 0.01 up to about n = 9, and two different values are plotted at n = 6. The errors are also relative ones (I-1). What is shown: at these two offsets, many rounds recover a low relative error. A two-dimensional scan would give the tolerance.

#### I-4: "Negligible impact on T1" is not resolved by the data (B-01)

Six qubits with dissipators (18–73 µs) are compared with two without (48 µs each). The 95 % interval on the six-qubit mean is about ±22 µs, so a loss of a third would go unseen. On the measured qubit T1 drops 28 % near the mode, and a 300 µs Purcell limit is about a fifth of the decay rate at T1 = 68 µs. The paper's own Fig. S1 puts the Purcell limit above 10³ µs at the 177 MHz point, so the measured drop there cannot be assigned to the dissipator from these data; the outlook (p.5) also lists mitigating the dissipator's "impact on transmon decoherence" as open. A frequency-resolved T1 comparison, or many more reference qubits, would settle it.

#### I-5: Suitability for large processors is an outlook, not a result (D-05)

Everything about the reset comes from one qubit. Leakage, crosstalk, footprint and multi-qubit operation are not measured; the 0.0028 setting uses 10 rounds (about 3.1 µs), although errors near 0.004 appear with 5 rounds at T = 200 ns (about 1.3 µs, Fig. 4(b)); and published unconditional resets report 0.08–0.2 % residual in tens to hundreds of ns [C-007, C-008, C-009] (different metrics, so this is context and not a ranking). The paper itself lists shorter reset, the thermal environment and decoherence as open challenges (p.5), but the abstract still states a practical solution.

## 4. Minor and cosmetic points

- The selected swap time, 57 ns, is about twice the 29.6 ns implied by g/2π = 8.46 MHz, not "slightly longer"; the data suggest a turn-on delay of about 27 ns (C-04).
- Two Fig. 3(d) points (about 21 and 25 mK) cannot arise from counting 1024 shots; state the estimator (C-03).
- F ∈ [0,1] is not true for every target with a zero eigenvalue: amplitude damping (γ = 0.1) against the identity gives 1.049. It is true for the reset target (C-07).
- A penalty for long T is within the scatter (C-09).
- The duration behind the 35 mK points is not stated, so "no more than 2 µs" cannot be checked (C-11); the 10-round tomography, a separate measurement, takes 3.1 µs.
- The dissipator temperature of 30 mK is at best an upper bound of about 35 mK (D-02).
- Table S1 omits Cr; Γ1 and Γ2 of Table S2 could not both be reproduced (A-06).
- Ref. [28] uses an acoustic resonator, not a readout resonator (D-04).
- Table S3 gives Q0105 as 45 µs and Fig. S2 as 44 µs (B-02).
- Work a reader would expect: a transmon reset to about 22 mK with a quantum refrigerator [C-011], and a reset through a mode below the maximum qubit frequency whose dissipator sat at 49 mK [C-012].

## 6. References

Refs. [33] and [17] support the formulae used. Ref. [30] (abstract only) and [29] (theory) support the control-line statement. Ref. [9] describes the readout-correction bias that applies to this paper's own procedure. Ref. [28] does not support its placement. Ref. [35] chose its 1 THz cut-off arbitrarily, which has no effect on the rates here. Refs. [21], [24], [26] and the background references were not read; [27] was read as a preprint.

## 7. Methods

Spectroscopy, swap calibration and the circuit model are mostly sound, with Cr missing and a pulse delay unexplained. The tomography calibration depends on the operation under test. The temperature points have too few counts. The robustness and T1 comparisons are too small for the breadth of the claims. No data or code are provided.

## 8. What would settle the open questions

1. Calibrate readout independently of the reset and report the absolute residual population with uncertainty, against n, T and no reset (resolves I-1 and I-2). This is the smallest set for the two most consequential findings; no Critical findings arose.
2. Interleaved, high-shot population measurements in place of 1024-shot points.
3. A grid scan in (A, t).
4. T1 against frequency with and without the dissipator.
5. |2⟩ leakage and simultaneous operation on several qubits.
6. Give Cr and the measured flux step response.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: compact dissipator, unconditional reset | established |
| A-02: no additional control lines | established |
| B-01: negligible impact on T1 | established in part |
| C-01: 49 → 35 mK | established in part |
| C-05: process error 0.0028 | established in part |
| C-10: robust to pulse deviations | established in part |
| D-01: dissipator colder than qubit | established |
| D-05: practical for large processors | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Dissipator and reset | 2 | Supported | none | High |
| A-02 | No extra lines | 1 | Supported | none | High |
| A-03 | Couplings and √2 | 1 | Supported | none | Medium |
| A-04 | Passive decay faster | 1 | Supported | none | High |
| A-05 | Design matches measurement | 1 | Supported | none | High |
| A-06 | Design parameters listed | 1 | Partially Supported | Minor | Medium |
| B-01 | Negligible T1 impact | 2 | Partially Supported | Major | High |
| B-02 | No significant difference | 1 | Supported | none | High |
| B-03 | Purcell limit > 300 µs | 1 | Supported | none | Medium |
| C-01 | 49 → 35 mK | 2 | Partially Supported | Major | High |
| C-02 | 1.60 → 0.66 % | 1 | Supported | none | Medium |
| C-03 | 1024-shot points | 1 | Unsupported | Minor | Medium |
| C-04 | Swap time slightly longer | 1 | Contradicted | Minor | High |
| C-05 | Process error 0.0028 | 2 | Partially Supported | Major | High |
| C-06 | No correction bias | 2 | Contradicted | Major | High |
| C-07 | F in [0,1] | 1 | Contradicted | Minor | High |
| C-08 | Trends with n and T | 1 | Supported | none | High |
| C-09 | Long T degrades | 2 | Unsupported | Minor | Medium |
| C-10 | Robust protocol | 2 | Partially Supported | Major | Medium |
| C-11 | Within 2 µs | 2 | Cannot Evaluate | Minor | High |
| D-01 | Colder dissipator | 2 | Supported | none | Medium |
| D-02 | Td about 30 mK | 2 | Partially Supported | Minor | Medium |
| D-03 | Control lines matter | 1 | Supported | none | Medium |
| D-04 | Readout resonator citations | 1 | Partially Supported | Cosmetic | High |
| D-05 | Practical at scale | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Cattaneo and Paraoanu 2021 | full_text | confirmed |
| C-002 | Reed et al. 2010 | full_text | confirmed |
| C-003 | Simbierowicz et al. 2024 | abstract | confirmed |
| C-004 | Guo et al. 2025 | full_text | confirmed |
| C-005 | Omahen et al. 2026 | full_text | confirmed |
| C-006 | Chen et al. 2026 | full_text | confirmed |
| C-007 | Magnard et al. 2018 | full_text | confirmed |
| C-008 | Zhou et al. 2021 | full_text | confirmed |
| C-009 | Kim et al. 2025 | full_text | confirmed |
| C-011 | Aamir et al. 2023 (arXiv) | full_text | corrected |
| C-012 | Ding et al. 2024 | full_text | confirmed |
| C-013 | Vaaranta et al. 2022 | full_text | confirmed |
| C-014 | Koral et al. 2025 | full_text | confirmed |

The checklist cards' benchmark sources and McEwen et al. (P-15) and Refs. [21], [24], [26] are listed with their status (not opened) in `citations.json`.

## Appendix C: Limits of this review

- Read as preprints only, published versions not opened: C-001, C-002, C-005 to C-009, C-011, C-013.
- [30]: abstract only (publisher returned HTTP 403; no arXiv copy found).
- The checklist benchmark sources were not opened in this run, so citation verification is partial. No finding rests on them.
- Refs. [21], [24], [26] were not opened; D-04 rests on [28].
- The leakage checklist item (P-15) is unverified judgement.
- Plot values were read from rendered figures; no raw data were available.
- The circuit solve is a linearised model with an assumed resistor connection.
- Phases 0–6 were done by one model in one context.
