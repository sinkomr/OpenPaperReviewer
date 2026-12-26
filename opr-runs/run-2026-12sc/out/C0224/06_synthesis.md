# Review of "Quantum environment afterglow from broadband excitation spectroscopy in superconducting qubits"

| | |
|---|---|
| Paper | arXiv:2609.31280v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all (most sources read as preprints) |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures excitation and relaxation of one flux-tunable transmon across several GHz and uses a pump–probe sequence to find resonances that hold energy far longer than the qubit does. The measurements of a structured excitation spectrum (A-03), of long-lived resonances (B-01), and of their 20 µs to 1 ms lifetimes (B-02) stand. No claim is rated Critical. The weaker parts are what is built on the data. The split into quantum and classical noise is a model with an unstated line loss, and its relaxation curves lie below the measured points. The attribution of the missing slow TLSs to a coupling–relaxation link, and the statements on gate performance, are not tested. Separately, a minor point: the statement that such TLSs had only been reported in fluxonium is contradicted by an earlier transmon study. The most important single reason for caution is that the classical-noise contribution is calculated and never varied in an experiment.

**In plain language.** The experiment shows that some tiny defects near a superconducting qubit can store energy for a long time and hand it back later, which is a real source of errors. The paper's explanation of where the background noise comes from, and why some slow defects are not seen, is less secure than the measurements. It does not measure any effect on quantum logic gates.

## 2. What the paper establishes

- Frequency-resolved excitation and relaxation rates of one transmon over about 2.5–5.5 GHz, with an effective temperature well above the 10 mK stage (A-03, A-05, A-11).
- A pump–probe method with a no-pump reference that reveals narrow resonances returning excitation to the qubit (B-01, B-03, B-04). The delayed probe shows retained energy directly.
- Lifetimes of about 20 µs to 1 ms, many times the gate time and up to about a thousand error-correction cycles (B-02, C-02, C-03, D-03, D-04).
- Such resonances occur in a transmon with no junction array (D-01), and a tunable qubit can in principle avoid them (D-06).
- The arithmetic of 44 counts per GHz from the histogram, and of about 9 % of the band from 2 MHz per resonance, reproduces (B-06, B-09). The 58 % figure agrees with a count of the plotted points (C-01).
- The analytic qubit–TLS solution agrees with a master-equation simulation (Fig. S4), and the simulations show a window of relaxation rates where detection works (C-11).
- Within that model, a longer qubit T1 raises the re-excitation from slow TLSs, as the paper predicts (C-09).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The noise decomposition is a model that the data do not test (A-01, A-02, A-07, A-09)

The "classical" curve is calculated; the "quantum" curve is a thermal bath fitted to what is left. No source is changed to test the split, so it is not a direct observation of classical-noise excitation (A-09), and comparing the partly fitted total with the data does not validate the classical term (A-07). Three further points, from my reading of the figures:

- 30 of 39 measured Γ↓ points lie above the "Total" curve, by a median factor of about 1.4.
- The "Quantum" Γ↓ curve corresponds to Q ≈ 2.7×10⁶, whereas the supplement states Q = 1.6×10⁶; the data themselves follow the stated value.
- The size of the instrument term depends on a cable loss that is mentioned but not given. The plotted curve implies about 17 dB beyond the 56 dB of attenuators at 5.5 GHz (my estimate). That is plausible for coaxial cable, but a reader cannot check it.

In the paper's favour, the classical curve does account for most of Γ↑ near 5–5.5 GHz, where the thermal fit is far below the data. So the model is consistent there (A-07, Partially Supported), though not independently validated.

A full power spectral density with uncertainties is also not shown, and readout error and postselection are not described (A-01). The measured rates themselves are not in question.

![Fig. 2c with an added line](figures/fig2c_overlay.png)

*Right half: the added blue line, ω/Q with the stated Q = 1.6×10⁶, runs through the data, above the paper's "Total" and "Quantum" curves. From Fig. 2c of Guimarães et al., arXiv:2609.31280v1; cropped, one line and label added.*

**What would resolve it:** Γ↑ with the XY source disconnected or with added attenuation; a table of losses; rates with error bars and fit residuals; the readout confusion matrix.

#### I-2: The reason slow TLSs go missing is not shown (C-05, C-06)

No coupling g is measured for any TLS. That g and Γ1,TLS both depend on Δ0 is established tunnelling-model physics (C-002, C-010), so the data do not uncover it; they are compatible with it (C-06). The paper's simulation, which includes the 10 µs pump, shows weak coupling reducing the signal of slow TLSs, so it is a credible contributor. The 50 % fit cut, the 1σ threshold and the sparse delay points could also remove slow cases, and these are not separated (C-05). The simulation plots a peak population, not counts (C-07, Minor). My re-run of it reproduces Fig. S5 approximately only with a coupling about a quarter of Eq. 3 as printed, so the paper should state the convention used. Separately, the printed Eq. 4 prefactor is smaller than that of the cited Ref. [32] by (2π)⁶ (C-08, Minor).

**What would resolve it:** g and Γ1,TLS extracted per TLS; the simulation code; simulated counts passed through the same analysis.

#### I-3: Agreement with the tunnelling model holds in a narrower form (B-08)

The counts are flat from 3 to about 4.75 GHz, as the model expects, and then fall; the paper reports the fall, but its explanation is not supported (B-05) and its summary says the statistics match without that limit. The density is not predicted by the model: D0 is obtained from the counts, and the "expected" line in Fig. 3f is the measured average. The one outside comparison does agree: 44 counts per GHz over the stated area is 0.44 GHz⁻¹µm⁻², close to the cited 0.4, although the paper quotes 0.2 (B-07, Minor). How D0 follows from the counts is not given.

#### I-4: No gate measurement supports the gate-performance statement (D-05)

The memory is shown; its effect on gate fidelity is inferred. Ref. [35] is a tunable-coupler scheme and Ref. [37] concerns leakage in fast gates (C-006, C-007; preprints read), and neither addresses history dependence. Refs. [36] and [38] are numerical studies with model reservoirs that support the general mechanism (C-008, C-011).

**What would resolve it:** benchmarking on and off a long-lived TLS with controlled prior excitation.

## 4. Minor and cosmetic points

- D-02 (Contradicted): Odeh et al. report TLS lifetimes of 34 µs against a qubit T1 of 0.42 µs in a tunable transmon on a phononic-bandgap membrane (C-001; preprint read). Also, two of the three cited works use granular-aluminium fluxonium, not junction arrays (C-003, C-004); the third associates the TLSs with its junction chain (C-005). Rewording this leaves the conclusions standing.
- A-04: TLS origin of the cold spots is not tested.
- A-06: 38 mK has no uncertainty or residuals.
- A-08: transfer of the explanation to other set-ups is a hypothesis.
- A-10: the in-situ spectrometer use is not demonstrated with a changed source.
- A-12: "within measurement uncertainty" with no uncertainties shown.
- B-05: the high-frequency deficit is put down to qubit decay, which changes too little to explain it on the paper's own simulations.
- B-06, B-09, B-10: counts and widths depend on a 1σ threshold; widths are shown for three peaks.
- B-07: two different surface densities are compared.
- C-01: about 109 TLSs are counted and roughly 70–75 have plotted rates; exclusions are not stated.
- C-07: the simulation shows reduced visibility near 1 ms⁻¹, not suppressed counts compared with data.
- C-04, C-10: high-rate cutoff and regime boundaries are not derived.
- C-08: Eq. 4 prefactor (Contradicted by the cited source).
- D-07: the bias of relaxation spectroscopy is not measured.
- D-08: Ref. [9] could not be checked for the Markovian assumption (Cannot Evaluate).
- Presentation: Fig. S5 caption labels (a)–(d) for panels (b)–(e); caption says T2,TLS where Table S1 says T_φ,TLS; Table S1 bath temperature 20 mK against the fitted 38 mK; Ref. [28] still has a URL placeholder.

## 6. References

All references with identifiers match their records. [1] and [30] carry published corrections; neither is used for a number this review disputes. Deep-dives: [32] contradicts the printed Eq. 4 prefactor; [20] and [21] support long-lived TLSs in fluxonium but not the junction-array association; [22] supports the association, and its density matches 0.44, not 0.2; [36], [38] support the gate statement in part; [35], [37] do not; [33] supports the model background; [9] could not be judged from the preprint.

## 7. Methods

Sound: broadband rate spectroscopy without π pulses; a no-pump reference and delayed probe; analytic solution checked numerically. Gaps: readout error and postselection unreported; noise budget incomplete and untested; no threshold study; exclusions not counted; the simulation parameters incomplete (coupling convention unclear); one device; no data or code statement.

## 8. What would settle the open questions

1. Γ↑(f) with the control source changed, plus measured line loss and error bars (I-1).
2. Per-TLS g and Γ1,TLS, and a released forward model with predicted counts (I-2, I-3).
3. Gate benchmarking at a long-lived TLS with varied history (I-4).
4. Peak counting on reference data at several thresholds, with numbers detected, fitted and excluded.
5. A statement of prior transmon observations (D-02).

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Full PSD reconstruction | established in part |
| A-02: Quantum–classical separation | established in part |
| A-03: Structured spectrum with cold regions | established |
| B-01: Long-lived TLSs exposed | established |
| B-02: Lifetimes of tens of µs to ms | established |
| B-08: Distribution and density match the STM | established in part |
| C-06: Intrinsic coupling–relaxation link uncovered | established in part |
| D-01: TLSs intrinsic to the qubit environment | established |
| D-03: Excitation lasts many operation cycles | established |
| D-05: Gate fidelity becomes protocol-dependent | established in part |
| D-06: Approach identifies and bypasses them | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Full PSD reconstruction | 2 | Partially Supported | Major | Medium |
| A-02 | Quantum–classical separation | 2 | Partially Supported | Major | Medium |
| A-03 | Structured spectrum | 1 | Supported |  | High |
| A-04 | Cold spots as TLSs | 2 | Partially Supported | Minor | Medium |
| A-05 | Temperature above mixing chamber | 1 | Supported |  | Medium |
| A-06 | 38 mK single bath | 2 | Partially Supported | Minor | Medium |
| A-07 | Classical model validated | 2 | Partially Supported | Major | Medium |
| A-08 | Explains excess excitation elsewhere | 2 | Partially Supported | Minor | Medium |
| A-09 | First observation of classical excitation | 2 | Unsupported | Major | Medium |
| A-10 | In-situ spectrometer | 2 | Partially Supported | Minor | Medium |
| A-11 | Frequency dependence of T_eff | 1 | Supported |  | High |
| A-12 | Model reproduces Γ↑ | 2 | Partially Supported | Minor | Medium |
| A-13 | Postselection removes reset | 1 | Supported |  | Medium |
| A-14 | Excitation underexplored | 1 | Supported |  | Medium |
| B-01 | Long-lived TLSs exposed | 2 | Supported |  | Medium |
| B-02 | Lifetime range | 2 | Supported |  | High |
| B-03 | Rise is back-flow | 1 | Supported |  | Medium |
| B-04 | Uniform in frequency | 1 | Supported |  | High |
| B-05 | High-frequency deficit | 2 | Unsupported | Minor | Medium |
| B-06 | Density 44/GHz | 2 | Partially Supported | Minor | High |
| B-07 | Surface density | 2 | Partially Supported | Minor | Medium |
| B-08 | Distribution and density match STM | 2 | Partially Supported | Major | Medium |
| B-09 | 9 % of band | 2 | Partially Supported | Minor | Medium |
| B-10 | Linewidth | 1 | Partially Supported | Minor | Medium |
| C-01 | 58 % outlive the qubit | 2 | Partially Supported | Minor | Medium |
| C-02 | Γ uniform in frequency | 1 | Supported |  | Medium |
| C-03 | Rates 1–50 per ms | 1 | Supported |  | High |
| C-04 | High-rate cutoff | 2 | Partially Supported | Minor | Medium |
| C-05 | Low-rate cutoff | 2 | Partially Supported | Major | Medium |
| C-06 | Coupling–relaxation link | 2 | Partially Supported | Major | High |
| C-07 | Model reproduces low-rate suppression | 2 | Partially Supported | Minor | Medium |
| C-08 | Relaxation formula | 1 | Contradicted | Minor | High |
| C-09 | Better T1 exposes more memory | 2 | Supported |  | Medium |
| C-10 | Three regimes | 1 | Partially Supported | Minor | Medium |
| C-11 | Optimal detection window | 1 | Supported |  | Medium |
| D-01 | TLSs are intrinsic | 2 | Supported |  | Medium |
| D-02 | Only fluxonium before | 2 | Contradicted | Minor | High |
| D-03 | Long-lasting excitation | 1 | Supported |  | High |
| D-04 | Hundreds of QEC cycles | 1 | Supported |  | High |
| D-05 | Gate fidelity protocol-dependent | 2 | Partially Supported | Major | High |
| D-06 | Identify and bypass | 1 | Supported |  | Medium |
| D-07 | Relaxation spectroscopy biased | 2 | Partially Supported | Minor | Medium |
| D-08 | Contrast with calibration | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Odeh, K. Godeneli, E. Li, R. Tangirala, H. Zhou, X. Zhang, Z.-H. Zhang, A. Sipahigil, Non-Markovian dynamics of a superconducting qubit in a phononic bandgap, Nature Physics (2025) | full_text | confirmed |
| C-002 | C. C. Yu, Why study noise due to two level systems: a suggestion for experimentalists, J. Low Temp. Phys. 137, 251 (2004) | full_text | confirmed |
| C-003 | M. Spiecker et al., Two-level system hyperpolarization using a quantum Szilard engine, Nature Physics 19, 1320 (2023) | full_text | confirmed |
| C-004 | N. Gosling et al., Probing the memory of a superconducting qubit environment, arXiv:2603.11889 (2026) | full_text | confirmed |
| C-005 | Z.-T. Zhuang et al., Non-Markovian relaxation spectroscopy of fluxonium qubits, Nature Communications (2026) | full_text | confirmed |
| C-006 | F. Yan et al., Tunable coupling scheme for implementing high-fidelity two-qubit gates, Phys. Rev. Applied 10, 054062 (2018) | full_text | confirmed |
| C-007 | Y. Gao et al., Ultrafast single qubit gates through multi-photon transition removal, arXiv:2511.22365 (2025) | full_text | confirmed |
| C-008 | K. Nakamura and J. Ankerhold, Gate operations for superconducting qubits and non-Markovianity, Phys. Rev. Research 6, 033215 (2024) | full_text | confirmed |
| C-009 | P. V. Klimov et al., Fluctuations of energy-relaxation times in superconducting qubits, Phys. Rev. Lett. 121, 090502 (2018) | full_text | confirmed |
| C-010 | C. Müller, J. H. Cole, J. Lisenfeld, Towards understanding two-level-systems in amorphous solids: insights from quantum circuits, Rep. Prog. Phys. 82, 124501 (2019) | full_text | confirmed |
| C-011 | K. Nakamura and J. Ankerhold, Entanglement dynamics and performance of two-qubit gates for superconducting qubits under non-Markovian effects, Phys. Rev. Research 8, 013337 (2026) | full_text | confirmed |

## Appendix C: Limits of this review

- No raw data or code; all numbers from figures are my readings at 300 dpi.
- All sources the review relies on were opened, but as preprints (or, for some, an arXiv version of unknown relation to the published text), in the parts used; published versions were not opened. Findings on D-02, D-05 and C-08 rest on preprints.
- [22] published version could not be retrieved.
- [9] published text not opened; D-08 is Cannot Evaluate.
- Refs. [17]–[19], [25], [26], [29]–[31] and background references were checked at record level only; no verdict depends on their content.
- My re-run of Fig. S5 assumes f = 4.5 GHz, no qubit dephasing and a coupling scaled to match the figure.
