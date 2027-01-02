# Review of "Spin–position locking in a reciprocal non-Hermitian system"

| | |
|---|---|
| Paper | arXiv:2612.06422v1 |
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

The paper builds a 32-node passive circuit in which two internal states of a unit cell, selected by the phase of a two-node drive, respond in opposite directions, and proposes multi-channel extensions in simulation. The central measurement holds up well: an independent circuit model with no fitted parameter reproduces every map in Fig. 4, and each far corner receives only its own sector. One headline reading needs narrowing: the driven signal does not accumulate at the corners. It is largest at the driven cell and weakens toward them, so what these maps show is one-way routing, not boundary accumulation. The other headline claims stand, some with caveats on wording and prior work.

**In plain language.** A circuit board sends a signal left-and-up or right-and-down depending on how its two input wires are timed. That part is convincing. The signal does not pile up in the corner, though: it is strongest where it is put in and fades outward. The image-recognition circuit exists only as a computer calculation.

## 2. What the paper establishes

- The model's sector velocities, reciprocity and generalization algebra (A-01, A-03, A-04, E-01, E-02, E-03), and its sector-to-corner correspondence under time evolution (A-05).
- The circuit realizes the reduced model (B-01), sectors can be injected by quadrature drive (B-02), the measured impedances agree with calculation to about 2% (B-03; recomputed from the figures), and corner-weighted eigenmodes are abundant (B-04, B-05).
- The two sectors respond in opposite directions, keep their relative phase, and a single-node input splits into both (C-01, C-02, C-03). The measured amplitudes agree with a parameter-free circuit model to 0.009–0.026 rms of the source amplitude.
- A reciprocal circuit demultiplexes two internal states to separate corners (D-03, F-01), consistent with the anomaly argument (D-01).
- The multi-channel design and the simulated pattern recognition work as described (E-04, E-05, E-06).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The driven response does not accumulate at corners (C-04)

In all six maps of Fig. 4 the largest amplitude is at the driven cell (1.00). The corner cell reads 0.16–0.50 for the sectors sent to it, and the driven cell holds 45–58% of the squared amplitude. This is what the circuit must do: at γ = 1 each (+,+) node voltage is the average of its two upstream neighbours, so V(n,m)/V(source) = C(n+m,n)/2^{n+m} for n cells left and m cells up. The same values would occur on an infinite lattice: in the ideal design the boundary plays no part in the driven response. Sec. I says boundary accumulation is observed "through impedance spectroscopy and phase-controlled local driving". The impedance-derived modes are corner-weighted and the model does accumulate under time evolution, but the driven maps show direction only. The claim should say that each sector is routed into its own quadrant, reaching a distinct corner with decaying amplitude.

## 4. Minor and cosmetic points

- A-06: an off-centre charge-like state evolves, after normalization, into one corner only; equal splitting needs an equidistant start.
- B-04: at the ideal γ = 1 point the designed matrix has only 8 independent eigenvectors (calculated here), so individual modes in Fig. 3(c) are very sensitive to component values; the corner-weighted count is robust (median 19, 95% range 14–30 over tolerances).
- D-01: no dipole, current or time dependence is extracted; "direct probes" (Sec. III) is stronger than the data.
- D-02: no dipole moment is computed.
- D-03: give crosstalk and attenuation for the corner outputs.
- E-05: a solve of the S4 router circuit, made here, sends each channel to its own edge (0.992 of the source value) but with no accumulation; Fig. 5(b) is a time-evolution picture and should not be read as the circuit's voltage profile.
- E-06: the abstract should say that pattern recognition is simulated, as the body does.
- F-02: relate the construction to the Z2 skin effect of Okuma et al. [18] (their Eq. (10)), a reciprocal model in which partner states localize at opposite ends. Phase-steered reciprocal skin responses in passive circuits were also reported [31], [33].
- E-07: "reliably" is not tested.
- F-03: [28] is a nonreciprocal experiment and [30] is nonreciprocal theory; [29] was not read.
- F-04: commuting degrees of freedom alone are not enough; sector-dependent couplings and momentum-dependent loss are needed.
- Two different impedance set-ups are described (Methods, p. 10; SM S3).
- Fig. 4 row labels run opposite to Fig. 3(c) and the SM convention.
- Sec. III does not warn that γ = 1 is an exceptional point; only γ = 1 is tested.
- Eq. (12) uses the full complement projector; the S5 circuit implements its uniform-mode part, equivalent only for line images. D− is never used as an input.
- No uncertainties, repeats, inductor series resistance, acquisition details or data statement.
- Sec. I repeats a sentence on the anomalous bulk current; SM S3 has a garbled sentence on zero eigenvalues.

## 6. References

[18], [22], [31], [33], [34] support their use (read as arXiv versions). [36] supports the general link between skin effect and multipoles only. [28] and [30] support their sentence only in part. [29] could not be read. [32] was read for a checklist benchmark.

## 7. Methods

The wiring is correct and the driven-response measurement is well controlled by phase reversal and a second source cell. Gaps: reconstruction not described, no uncertainties or comparison residuals, no circuit solve of the router, no data statement.

## 8. What would settle the open questions

1. Response against distance from the source on a larger lattice, or rewording of the accumulation claims (I-1).
2. The reconstruction algorithm and an error ensemble for the eigenmodes (B-04).
3. The router's circuit solve with losses (E-05).
4. A statement of what is new relative to the Z2 and reciprocal skin effects (F-02).

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: reciprocal system maps sectors to separate outputs | established |
| C-01: sectors go opposite ways | established |
| A-05: four sectors to four corners (model) | established |
| C-04: skin effect routes sectors to distinct corners | established in part |
| D-01: experimental manifestation of the mixed anomaly | established |
| D-03: demultiplexer | established |
| E-05: design principle for demultiplexers | established |
| E-06: pattern recognition with a passive circuit | established, as a simulation |
| F-02: route without non-reciprocal couplings | established; prior work to be related |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | sector velocities | 1 | Supported | | High |
| A-02 | mixed anomaly | 1 | Supported | | High |
| A-03 | imaginary mass isolates a patch | 1 | Supported | | High |
| A-04 | no nonreciprocal hopping needed | 1 | Supported | | High |
| A-05 | four sectors, four corners | 2 | Supported | | High |
| A-06 | charge-like state, spin dipole | 2 | Partially Supported | Minor | High |
| B-01 | γ = 1 circuit | 1 | Supported | | High |
| B-02 | phase-locked injection | 1 | Supported | | High |
| B-03 | impedance agrees | 1 | Supported | | High |
| B-04 | corner-localized eigenmodes | 2 | Supported | | Medium |
| B-05 | 19 of 32 modes | 1 | Supported | | Medium |
| C-01 | opposite directions | 2 | Supported | | High |
| C-02 | phase retained | 1 | Supported | | High |
| C-03 | splitting into two branches | 2 | Supported | | High |
| C-04 | routed to distinct corners | 2 | Partially Supported | Major | High |
| D-01 | manifestation of anomaly | 2 | Supported | | Medium |
| D-02 | charge dipole | 2 | Partially Supported | Minor | Medium |
| D-03 | demultiplexer | 2 | Supported | | Medium |
| E-01 | reciprocity | 1 | Supported | | High |
| E-02 | vector-sum drift | 1 | Supported | | High |
| E-03 | weights preserved | 1 | Supported | | High |
| E-04 | simulated line directions | 1 | Supported | | High |
| E-05 | design principle | 2 | Supported | | Medium |
| E-06 | pattern recognition, passive circuit | 2 | Supported | | Medium |
| E-07 | "reliably" | 2 | Unsupported | Minor | High |
| F-01 | sectors to outputs | 2 | Supported | | High |
| F-02 | route without nonreciprocity | 2 | Supported | | Medium |
| F-03 | experimental precedents | 1 | Partially Supported | Minor | Medium |
| F-04 | any platform | 2 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lee et al. 2018 | full_text | confirmed |
| C-002 | Okuma et al. 2020 | full_text | confirmed |
| C-003 | Lee, Ahn, Zhou, Vishwanath 2019 | full_text | confirmed |
| C-004 | Weidemann et al. 2020 | full_text | confirmed |
| C-005 | Schomerus 2020 | full_text | confirmed |
| C-006 | Hofmann et al. 2020 | full_text | corrected |
| C-007 | Zhu et al. 2023 | full_text | confirmed |
| C-008 | Hwang, Zhu, Hughes 2023 (arXiv) | full_text | confirmed |
| C-009 | Gliozzi et al. 2024 | full_text | confirmed |
| C-010 | Hu et al. 2021 | metadata | unverified |

## Appendix C: Limits of this review

- All sources read were arXiv versions; published versions were not opened.
- Ref. [29] was not read: the publisher copy is paywalled and the repository copy was blocked by the network policy. No Major finding rests on it.
- Background references without printed identifiers were not record-checked.
- No raw data are available. Values were read from the figure images (about ±0.02 in normalized amplitude; a few Ω in impedance).
- The circuit calculations use nominal components, ideal sources and uniform tolerance distributions chosen by the review; inductor series resistance is unknown.
- No person has checked this review.
