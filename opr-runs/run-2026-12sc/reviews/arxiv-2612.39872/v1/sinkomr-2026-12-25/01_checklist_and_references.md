# Checklist and references

## Part A: Checklist

Techniques: coherent-probe phase-sensitive gain; vacuum-noise squeezing with calibrated receiver; distributed-loss modelling. Ad hoc items written for the first two.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry uncertainties, propagated through calibration? | C-UNCERTAINTY | Figs. 7, 8; -4.8 dB |
| P-3 | Is the receiver calibration described and its uncertainty given? | C-UNCERTAINTY | App. A |
| P-4 | Is there a control in which squeezing should be absent? | C-CONTROLS | Sec. VI E |
| P-5 | Are processing steps (smoothing, omission, averaging) stated and harmless? | C-PROCESSING | Fig. 8, App. C |
| P-6 | Is evidence proportionate to the priority and performance claims? | C-EVIDENCE | abstract, conclusion |
| P-7 | Are values consistent between text, figures and captions, and within known limits? | C-CONSISTENCY, C-EVIDENCE | all |
| P-8 | Are numbers of devices and repeats stated? | C-STATISTICS | Sec. VI |
| P-9 | Are pump-on and pump-off records interleaved to suppress drift? | ad hoc; benchmark C-001 | Sec. VI E |
| P-10 | Does the vacuum noise oscillate above and below the pump-off level as the LO phase is swept? | ad hoc; benchmark C-001 | Fig. 8 |
| P-11 | Are squeezed and anti-squeezed levels both consistent with the measured gain and loss? | ad hoc; benchmark C-007 | Fig. 8 |
| P-12 | Is coherent deamplification shown at one fixed phase across a band, or per frequency? | ad hoc; unverified judgement | Figs. 6, 7 |

No core card was dropped.

## Part B: Reference triage

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [31] Qiu 2023 | benchmark for squeezing; support for excess deamplification; prior work | pp. 1, 2, 10 | matches | none found by the lookup | high |
| [37] Howe 2025 | source of dynamic range, loss, breakdown comparison | pp. 2, 3, 8, 11 | matches | none found | high |
| [44] Houde 2019 | theoretical basis of loss model | pp. 3-10 | matches | none found | high |
| [47] Howe 2026 | noise source and chain performance | pp. 7, 11 | matches | none found | medium |
| [50] Kaufman 2023 | TLS explanation | p. 11 | matches | none found | medium |
| [46] Wang 2025 | efficiency definition; frequency conversion | pp. 6, 11 | matches | none found | medium |
| [30] Esposito 2022 | prior JTWPA squeezing | p. 2 | matches | none found | medium |

Background, low priority: [5] (lookup failed, HTTP 429: not checked); [32], [33], [36], [38], [52] match; all other references have no identifier in the paper's list and were not checked.

Incomplete citations in the text: none seen.

Relevant work not cited: N. Klimovich et al., arXiv:2306.11028 (vacuum squeezing in a NbTiN kinetic-inductance TWPA) [C-004]; M. Perelshtein et al., arXiv:2111.06145 (broadband two-mode squeezing and entanglement in a SNAIL TWPA) [C-002].

## Sources

| Id | Source | Access | Status | Quotation | URL |
|---|---|---|---|---|---|
| C-001 | J. Y. Qiu et al., Nature Physics 19, 706 (2023); arXiv:2201.11261 | full_text | confirmed | "We interleave the squeezer-on and squeezer-off acquisitions to reduce sensitivity to experimental drift" | https://arxiv.org/pdf/2201.11261 |
| C-002 | M. R. Perelshtein et al., arXiv:2111.06145 (2021) | full_text | corrected (Phase 7) | "The internal losses and the system gain is measured and calibrated over the whole 4−8 GHz bandwidth." | https://arxiv.org/pdf/2111.06145 |
| C-003 | M. Esposito et al., Phys. Rev. Lett. 128, 153603 (2022); arXiv:2111.03696 | full_text | confirmed | "collective quadrature squeezing below the vacuum limit between 1.5 and 2.1 dB" | https://arxiv.org/pdf/2111.03696 |
| C-004 | N. Klimovich et al., arXiv:2306.11028 (2023) | full_text | confirmed | "At the single frequency where the amplifier is phase sensitive, we further demonstrate 8dB of vacuum noise squeezing." | https://arxiv.org/pdf/2306.11028 |
| C-005 | L. Howe et al., arXiv:2507.07706 (2025) | full_text | confirmed | "three orders of magnitude higher dynamic range (IIP1 = −68 dBm, IIP3 = −55 dBm)" | https://arxiv.org/pdf/2507.07706 |
| C-006 | L. Howe et al., arXiv:2607.07614 (2026) | full_text | confirmed | "adding noise of less than 2 quanta over a 1 GHz bandwidth" | https://arxiv.org/pdf/2607.07614 |
| C-007 | M. Houde, L. Govia, A. Clerk, Phys. Rev. Appl. 12, 034054 (2019); arXiv:1809.07418 | full_text | confirmed | "even small levels of loss asymmetry can completely destroy any quantum squeezing of symmetric collective output quadratures" | https://arxiv.org/pdf/1809.07418 |
| C-008 | R. Kaufman et al., Phys. Rev. Applied 20, 054058 (2023); arXiv:2305.17816 | full_text | confirmed | "the power-dependent loss tangent of the dielectrics due to a bath of two-level systems" | https://arxiv.org/pdf/2305.17816 |
| C-009 | J. Wang et al., arXiv:2503.11812 (2025) | full_text | confirmed | "to eliminate sideband leakage from parasitic nonlinear processes" | https://arxiv.org/pdf/2503.11812 |

For long sources the sections bearing on the cited statements were read, located by text search.
