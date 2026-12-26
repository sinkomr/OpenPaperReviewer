# Review of "Dual-Trigger of Series Nanowire Detector for Event-Based Photon Number Assignment"

| | |
|---|---|
| Paper | arXiv:2609.08811v1 |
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
The paper reads a three-pixel series SNSPD by time-stamping both edges of each pulse, so that the edge-to-edge interval Δt labels how many pixels fired, and compares jitter for edge and CFD timing. The separation into three Δt groups is shown convincingly, the quoted decision boundaries can be reproduced from the plotted fits, and CFD timing on this setup gives much lower single-photon jitter and a nearly constant mean delay. The headline statements need narrowing: the 99 % figure is a fitted-model posterior for click number, not a validated photon-number assignment of every event; jitter does not fall monotonically with n in the CFD data and has no uncertainties; "robust, low-latency" was not tested; and the dual-edge readout itself had been demonstrated before, including on a series-connected array. The most consequential single point is that last one, together with the click-versus-photon distinction.

**In plain language.** The detector's electrical pulse gets taller when more of its three parts fire, and a taller pulse takes longer to fall back, so timing the fall tells how many fired. That works well here. It counts fired parts, which can be fewer than the number of light particles that arrived. Some stated advantages over earlier methods, and some explanations of the timing results, are not shown.

## 2. What the paper establishes
- Pulse amplitude rises linearly with the number of fired pixels and rise time stays about constant (A-01); the undershoot does not prevent separation at 8 MHz (A-06).
- Dual-edge timing keeps the arrival time and gives three separated Δt groups (B-01, B-04); the difference removes sync offset (B-02).
- Boundaries of 6.48 and 9.53 ns follow from the fits, barely move with the prior (C-05, C-06), and pooled leakage at T = 0.99 is below 10^-4 under the fitted model (C-07).
- All plotted jitter values for n ≥ 2 are at or below 41 ps (D-02); CFD gives about 60 ps against 161 ps for single clicks in this setup (D-03) and keeps the mean delay within 0.11 ns (D-05).

## 3. Main problems

### 3.1 Critical
None.

### 3.2 Major

#### I-1: The 99 % assignment is a model posterior for click number (C-08)
The abstract says each event is assigned to 1, 2 or 3 photons with 99 % confidence in all three classes. The paper's own Fig. 5 shows a nonzero fraction below that level. The posterior comes from EMG fits whose valleys hold about 1.5 times more counts than the model, and no independent check of the labels is made. The 3-click class is about 4×10^-4 of events (from Fig. 4a areas), so a pooled leakage near 10^-4 does not show its confidence; in a refit of the plotted curves 4–7 % of events assigned to 3 clicks have a posterior below 0.99, although the class average is above 0.99. A three-pixel detector counts fired pixels, not incident photons [C-001]. Established: in this data set, all but about 10^-4 of detected pulses have a fitted-model posterior of at least 0.99 for a click number. Resolution: per-class confusion fractions, validated against click statistics at several intensities.

#### I-2: Jitter trend with n (D-01)
Fig. 6a shows CFD jitter of 34.5 ps at n = 2 and 39.6 ps at n = 3 (read ±1 ps), with no uncertainties. The edge-trigger values do fall at each step (163, 41.0, 38.4 ps), the last by less than 3 ps. What holds is that n ≥ 2 has lower jitter than n = 1.

#### I-3: Relation to earlier dual-edge readout (B-06)
The conclusion says that, compared with previously shown techniques, n is now obtained event by event rather than as a distribution. Reference [19], which the paper cites for time above threshold, reads a series-connected SNSPD array with rising and falling edges and bins each event's time difference [C-001]. Later single-wire work assigns individual events from both edges [C-003]. What the paper adds is a demonstration on this device with a timing study. Both sources were read as arXiv versions.

#### I-4: "Robust, low-latency" (E-02)
One device, bias, rate and intensity, analysed offline; no latency or stability measurement. Established: clean click-number separation in this run.

## 4. Minor and cosmetic points
- Why the edge trigger does worse at n = 1 (D-04, Contradicted): the 15 mV level is 43 % of the 35 mV single-photon pulse, near the 50 % the paper calls optimal and the 40 % found in [C-007], and lower than all multi-click amplitudes, so nothing forces a poor single-photon level. The paper does say the level was not optimized; the measured 60 against 161 ps stands, but its cause is open, since the two channels also use different amplifier and filter chains.
- Fall times are 14.1, 13.5 and 15.4 ns (Fig. 7c), not equal within the stated scatter (A-02, A-03); the circuit explanation holds only approximately (A-04).
- The traces have not fully returned to baseline at 140 ns (A-05).
- The area ratios of Fig. 4a do not give μ = 0.12 under either model tried; the three-pixel binomial model gives 0.105 and 0.109 from the two ratios (C-03), so the illumination explanation is untested (C-04). Eq. (3) does not say clearly how the weights were computed; area weights reproduce the quoted boundaries.
- r_count, event numbers, bin width, fit parameters and system jitter are not given (C-02).
- Lower μ would lower, not raise, the posterior of rare classes under Eq. (4) (C-09).
- EMG agreement is good in the cores only (C-01).
- Claims about CFD invariance, removal of threshold dependence, time walk, causes of the single-click spread and preference for CFD are untested or hold in weaker form (B-03, D-06, D-07, D-08, D-09). A faint second ridge near 1.8 ns in Fig. 3a is not discussed.
- "Higher certainty" than [18] has no common metric (B-05); the statement about two levels on the rising edge could not be checked against the published [17] (B-07).
- Motivation sentence is too broad (E-01); the demonstration itself splits the line four ways (E-03); real-time use and further metrics are not shown (E-04).
- Cosmetic: the text gives a 20 mV level while Fig. 1 also draws about 25 mV; "factor of four" is about 3.7; Δt windows in the text (6 ns) differ from b12 (6.48 ns); the Fig. 5 caption begins "Te"; reference [7] lacks a journal name; the DOI linked for reference [3] resolves to a record with a different first author and year [C-014].

## 5. Concerns raised at intake
None: standard review.

## 6. References
[19] supports its use and also predates the central technique. [18] supports its use in part (it also uses both edges). [17]: the preprint shows one trigger level; the published text was not opened. [16] supports the time-walk statement. [14], [15], [20], [23], [24] support their uses in part. [11] and [13] were read as abstracts. Sauer et al. [C-003] is relevant and not cited.

## 7. Methods
The readout is simple and the click groups are clearly resolved; pulse properties are reported with scatter. Gaps: no independent validation of the assignment model, no uncertainties on jitter or delay, one edge threshold, unequal analogue chains for the two timing modes, and no data or code statement. The PicoHarp CFD behaviour could not be checked against the vendor manual.

## 8. What would settle the open questions
1. Per-class leakage and click-class fractions at several intensities against a three-pixel click model (I-1).
2. Jitter with uncertainties and event counts per n (I-2).
3. Edge-trigger jitter against threshold on the same chain as the CFD (D-04).
4. A statement of what differs from [19] and later dual-edge work (I-3).
5. An online implementation with measured latency and stability (I-4).

No finding is Critical.

## 9. Assessment of the headline claims
| Headline claim | Assessment |
|---|---|
| B-01: dual trigger keeps arrival time and maps n onto Δt | established |
| C-08: every event assigned with 99 % confidence | established in part |
| D-01: jitter decreases with n | established in part |
| D-02: below 41 ps for n ≥ 2 | established |
| D-03: CFD lower single-photon jitter | established |
| D-05: CFD mean arrival nearly constant | established |
| E-02: robust, low-latency readout | established in part |

## Appendix A: Verdict for every claim
| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Amplitude linear in n | 1 | Supported | none | High |
| A-02 | Rise time independent of n | 1 | Partially Supported | Minor | High |
| A-03 | Fall time constant within uncertainty | 1 | Contradicted | Minor | High |
| A-04 | Decay set by total inductance | 1 | Partially Supported | Minor | Medium |
| A-05 | Undershoot and recovery | 1 | Partially Supported | Minor | Medium |
| A-06 | PNR not compromised at 8 MHz | 1 | Supported | none | Medium |
| B-01 | Dual trigger maps n onto Δt | 1 | Supported | none | High |
| B-02 | Sync jitter cancels in Δt | 1 | Supported | none | High |
| B-03 | CFD time stamp invariant to amplitude | 1 | Cannot Evaluate | Minor | Low |
| B-04 | Three islands and Δt windows | 1 | Supported | none | High |
| B-05 | Higher certainty than earlier work | 2 | Unsupported | Minor | High |
| B-06 | Event-by-event n versus earlier techniques | 2 | Contradicted | Major | High |
| B-07 | Two levels on the rising edge in earlier work | 1 | Cannot Evaluate | Minor | Medium |
| C-01 | EMG mixture describes the data | 1 | Partially Supported | Minor | High |
| C-02 | Detected mean photon number | 1 | Cannot Evaluate | Minor | High |
| C-03 | Area ratios give μ = 0.12 | 2 | Unsupported | Minor | Medium |
| C-04 | Non-ideal click distribution explains the gap | 2 | Unsupported | Minor | Medium |
| C-05 | Decision boundaries | 1 | Supported | none | High |
| C-06 | Boundaries insensitive to the prior | 1 | Supported | none | High |
| C-07 | Leakage below 0.01 % at T = 0.99 | 2 | Supported | none | Medium |
| C-08 | 99 % confidence for every event and class | 2 | Partially Supported | Major | High |
| C-09 | Confidence rises at lower μ | 2 | Unsupported | Minor | Medium |
| D-01 | Jitter decreases with n | 2 | Partially Supported | Major | High |
| D-02 | Below 41 ps for n ≥ 2 | 2 | Supported | none | Medium |
| D-03 | CFD lower single-photon jitter | 2 | Supported | none | Medium |
| D-04 | Edge jitter from an unoptimized threshold | 2 | Contradicted | Minor | Medium |
| D-05 | CFD mean arrival nearly constant | 1 | Supported | none | High |
| D-06 | CFD removes threshold and amplitude effects | 2 | Partially Supported | Minor | Medium |
| D-07 | Time walk from undershoot | 2 | Unsupported | Minor | Medium |
| D-08 | Causes of the broad single-photon peak | 2 | Unsupported | Minor | Medium |
| D-09 | CFD preferred for quantum applications | 2 | Partially Supported | Minor | Medium |
| E-01 | Limits of conventional readout | 1 | Partially Supported | Minor | Medium |
| E-02 | Robust, low-latency scheme | 2 | Partially Supported | Major | High |
| E-03 | No splitting into many channels | 1 | Partially Supported | Minor | High |
| E-04 | Real-time use and further metrics | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources
| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. Tiedau et al., Single-channel electronic readout of a multipixel superconducting nanowire single photon detector, Optics Express 28, 5528 (2020) | full_text | confirmed |
| C-002 | T. Schapeler et al., Phys. Rev. Applied 22, 014024 (2024) | full_text | confirmed |
| C-003 | G. Sauer et al., Resolving photon numbers using ultra-high-resolution timing of a single low-jitter superconducting nanowire detector (2023) | full_text | confirmed |
| C-004 | J. W. N. Los et al., APL Photonics 9, 066101 (2024) | full_text | confirmed |
| C-005 | T. Schapeler et al., Practical considerations for assignment of photon numbers with SNSPDs, arXiv:2510.00714 (2025) | full_text | confirmed |
| C-006 | M. Sidorova et al., APL Photonics 10, 086113 (2025) | full_text | confirmed |
| C-007 | A. Mueller et al., Appl. Phys. Lett. 122, 044001 (2023) | full_text | confirmed |
| C-008 | R. Flaschmann et al., Nanoscale 15, 1086 (2023) | full_text | confirmed |
| C-009 | C. Cahall et al., Multi-photon detection using a conventional superconducting nanowire single-photon detector, Optica 4, 1534 (2017) | abstract | confirmed |
| C-010 | H. Hao et al., Light: Science & Applications 13, 25 (2024) | full_text | confirmed |
| C-011 | S. Jahanmirinejad and A. Fiore, Proposal for a superconducting photon number resolving detector with large dynamic range, Optics Express 20, 5017 (2012) | abstract | confirmed |
| C-012 | M. Sidorova et al., Phys. Rev. B 96, 184504 (2017) | full_text | confirmed |
| C-014 | Dongyang Wang et al., Optical quantum computing, ICNC 2015 | abstract | confirmed |

## Appendix C: Limits of this review
- The data are not available; checks use values read and curves digitized from the figures. The refit tests consistency of the plotted curves, not the raw events.
- [11], [13] and the record behind [3]'s linked DOI were read as abstracts. [17], [18], [19], [15], [16], [20], [23], [24] were read as arXiv versions.
- The PicoQuant manual and the DLR repository copy were refused by the network settings.
- Background references were checked as records only.
