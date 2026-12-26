# Review of "Automating detection of Two-Level Systems in Superconducting Qubits"

| | |
|---|---|
| Paper | arXiv:2608.21983, v1 |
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

The paper presents two automated ways to find two-level-system (TLS) defects in swap-spectroscopy maps of 52 transmons, and uses them to compare 28 untreated with 24 ABAA-trimmed qubits. It reports that the defect count is unchanged, the integrated TLS loss is halved, and the strongest defects are selectively weakened. The pipelines are clearly specified and the sample means are as stated (6.9 and 3.1 kHz). The halving is not established as a treatment effect: on the per-qubit values read from Fig. 5 the medians are nearly equal (about 2.8 and 2.5–2.7 kHz) and the difference of means is not significant with or without the 76 kHz qubit. The check against junction geometry is only partly borne out: two of three matched designs in Fig. 11 show fewer strong fits after trimming, the third more. Mean defect counts agree between the pipelines, but the agreement in loss strength rests on a shared fit to the same spectrum.

**In plain language.** The study asks whether an electrical treatment makes superconducting quantum bits less affected by material defects. The treated group has a lower average loss, but the typical qubit in each group looks about the same, and a few lossy qubits could explain the gap. The new defect-finding program has not been tested against cases where the right answer is known.

## 2. What the paper establishes

- A deterministic, fit-free procedure for proposing defect frequencies from a full time–frequency map, specified in enough detail to reimplement (A-01), with a well-reasoned choice of a global threshold (A-03) and one fixed parameter set (A-06).
- Mean candidate counts of about 38–41 per qubit in both groups and both pipelines (C-01), and r = 0.88 for the fitted loss strengths of 597 paired candidates (B-02), read as a property of the shared fit.
- Sample mean span losses of 6.9 and 3.1 kHz (D-01).
- No linear relation between fitted loss strength and SQUID area over 0.052–0.065 µm² (E-06); the mean area difference between groups is consistent with the mix of designs (E-05).
- Median background T1 is not lower in the trimmed group (E-09).

Per-qubit points are plotted for the counts and the loss, which is what made the checks below possible.

## 3. Main problems

### 3.1 Critical

#### I-1: The factor-of-two loss reduction is not established (D-02, D-03)

The ratio 6.9/3.1 compares means of a skewed quantity across different devices. Values read from Fig. 5 give medians of about 2.8 kHz (untrimmed) and 2.5–2.7 kHz (trimmed). Welch p ≈ 0.17–0.20 with all qubits and ≈ 0.14–0.25 without the outlier; Mann–Whitney p ≈ 0.2–0.45; jitter of the readings by 0.3–0.5 kHz kept p above 0.05. These readings carry about ±0.3 kHz (untrimmed) and ±0.5 kHz (trimmed, overlapping markers). Footnote 1's "statistically significant loss reduction of over 30%" names no test; the printed means give about 28–31% and the plotted values no significance (D-03). Resolution: per-qubit values, a stated test and interval, and a paired before-and-after measurement.

#### I-3: Attribution to annealing and to selective weakening of defects (E-01, E-02, E-03, E-08)

No defect or qubit is followed through treatment. Chips, wafers, cooldowns and assignment are not stated. The attribution depends on I-1, and I-2 leaves junction geometry only partly excluded. An unchanged candidate count does not show that defects survive with smaller coupling, and no coupling v⊥ is extracted for comparison. The weak-coupling identity I ∝ v⊥² cannot exclude a different draw of defects or thermal rearrangement, which is known to change defect configurations [C-001]. The wording "we prove" is not supported.

#### I-5: Greater sensitivity of 2D-CV is not demonstrated (B-04)

Longer T1 at 2D-CV detections (78/83 µs against 63/71 µs) is what either weak defects or false positives would give. Fig. 9 does not isolate the 2D-only detections, and no injection or ground-truth test is reported. See also I-6.

### 3.2 Major

#### I-2: The junction-geometry check is only partly borne out (E-07)

Fig. 11's caption says the depletion above 10¹¹ Hz² is consistently reproduced in the three matched designs. Allowing for each design's overall balance of fits (top trace of Fig. 10), 0.0579 and 0.0588 µm² show a deficit of trimmed fits between 10¹¹ and 10¹² Hz² in both pipelines (small for 0.0579 in 1D), while 0.0545 µm² shows an excess, and Fig. 10 shows a higher trimmed median there. The sparse top bins often change sign. The other six designs hold one treatment only. The absence of a linear trend of loss strength with area (E-06) argues against geometry as the main cause, but the matched comparison does not exclude it. Resolution: per-design device numbers and per-qubit tail fractions with intervals.

#### I-4: The agreement in loss strength is largely built in (B-03, B-01, D-04)

Sec. III D fits both candidate lists on "the identical 1d-drf-derived" spectrum. Pairs that converge on one line give one number twice. Pairing within ±25 MHz happens by chance for most candidates at the observed densities (about 0.94 for 40 per 700 MHz, 0.71 for 17; uniform random frequencies assumed). The integrated loss of Fig. 5 is computed by 1D-DRF only, so "both methods independently reveal" the decoupling is not so. Group mean counts do agree, which is the part of the cross-validation that stands. Resolution: validation on synthetic maps, a shuffled-frequency control, and a 2D loss estimate that does not use the 1D fits.

#### I-6: Detection thresholds are not significance tests, and the unchanged count is weak evidence (A-04, A-05, C-02)

θ = P85 of the darkness map marks 15% of pixels by construction, so the mean column occupancy is 0.15 and the candidate threshold 0.14 lies just below it (A-04). Baseline (15th percentile) + 1.5 MAD is about 0.46σ above the median of Gaussian noise; about 33% of pure-noise channels pass (A-05; real traces are correlated, so the number of runs does not transfer). Thresholds set from each qubit's own data tend to hold counts steady. The counts show no significant change, with a 95% interval of about ±8–9 candidates (±22%) (C-02).

#### I-7: The high-loss tail result is weaker than stated (D-05)

Pooled Fig. 11 shows fewer trimmed fits per device between about 10¹¹ and 10¹² Hz². No test is given, peaks are not independent, and Fig. 4 and Fig. 11 show the 1D distribution of the same quantity about a decade apart, with different upper ends.

#### I-9: Framing claims that depend on the above (F-01, F-02)

The "first large-scale statistical evidence" of defect engineering rests on I-1; the framework and "statistical baseline" exist but lack any measured accuracy.

## 4. Minor and cosmetic points

- A factor of 2π is lost between Eq. A9 and A11; I = π²g² = v⊥²/4 for angular v⊥, not (π/2)g² or (π/2)v⊥² (A-07). The v⊥² scaling stands.
- Linewidth independence of I holds only for an isolated, weakly coupled, unthresholded line (A-08).
- Gain invariance comes from the percentile threshold, not from rectification (A-02).
- 2D-CV avoids fitting only in locating candidates; its lifetimes come from Eq. 3 and its losses from the 1D-derived spectrum, as Sec. III D states (A-09).
- Eq. 19 has units Hz²; the quoted kHz values are that sum divided by the span (D-01).
- The text cites Table I for p values; Table I holds hyperparameters. Fig. 3 prints paired 1D-versus-2D tests (p = 0.511, 0.414) under a caption about two-sample tests (C-01).
- Heterogeneity "dominating" the count variance is not tested (C-03).
- [12] supports approximate, not strict, conservation of strongly coupled modes (C-05); [14] is not an example of 1D reduction (A-11).
- [21] is cited as Appl. Phys. Lett. 117, 190501; the matching review is in Rev. Sci. Instrum. The report in [22] of no large avoided crossings on treated devices is not discussed (C-04).
- [20] (by its title a histogram threshold-selection method) is cited for projecting an activity mask along time; it was not opened.
- The activation-barrier statement is speculation presented as indicated by the data (E-04).
- 2D-CV median lifetimes are as stated; their reading as captured weak fluctuators is not shown (B-05).
- The code repository was not inspected (A-10).

## 6. References

[22] and [23] support their use. [29] supports the T1-based approach, not the threshold rule; its formula confirms the lost 2π. [12], [14], [21] and [26] support their use only in part. [15] and [16] are ML studies on simulated or proposed spectroscopy, consistent with the general mention. [20] was not opened. [5], [6], [18], [19] and other background items were not opened; [17], [25], [27] and [32] were not checked.

## 7. Methods

1D-DRF rests on an established rate spectrum with a permissive cut. 2D-CV is well specified but marks a fixed pixel fraction. Loss quantification shares one fit across methods. The treatment comparison states group sizes, plots per-qubit values and measures junction dimensions, but is between different devices with no interval on the main ratio. Figs. 4 and 11 need reconciling. The delay list is not stated; the raw map stays bright far beyond the quoted T1, which a non-uniform delay axis could explain. Data are not deposited.

## 8. What would settle the open questions

1. Swap spectroscopy on the same qubits before and after ABAA, with untreated controls in the same cooldowns; paired loss ratio with an interval. **(smallest set, with item 2)**
2. Release of per-qubit L, per-candidate fits, and chip, wafer, design and cooldown labels; per-qubit bootstrap of the mean and median ratio and of the tail fraction, within design. **(smallest set)**
3. Synthetic and injected-defect tests giving recovery and false-positive rates for both pipelines.
4. A shuffled-frequency control for matching and a 2D loss fit independent of the 1D spectrum.
5. Threshold scans; defect counts per GHz above a stated g.
6. Thermal-cycle-only controls to size the change expected with no annealing.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: deterministic 2D localization | established |
| B-01: pipelines agree on a global picture | established in part |
| B-03: cross-validation shows quantitative consistency and complementarity | established in part |
| B-04: 2D-CV more sensitive to weak defects | not established |
| C-02: defect density unchanged | established in part |
| D-02: loss halved by ABAA | not established |
| D-04: both methods independently show decoupling | established in part |
| E-01: selective suppression of strongest channels | not established |
| E-07: depletion reproduced within matched areas | established in part |
| E-08: annealing proven to drive the reduction | not established |
| F-02: framework and statistical baseline established | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 2D-CV localizes defects deterministically | 1 | Supported | none | High |
| A-02 | Rectification and scale invariance | 1 | Partially Supported | Minor | High |
| A-03 | Global rather than per-column threshold | 1 | Supported | none | High |
| A-04 | Occupancy threshold marks significant suppression | 2 | Unsupported | Major | High |
| A-05 | 1.5 sigma boundary as a significance test | 2 | Unsupported | Major | High |
| A-06 | Fixed hyperparameters | 1 | Supported | none | Medium |
| A-07 | Integrated loss strength and coupling | 1 | Contradicted | Minor | High |
| A-08 | Invariance to TLS linewidth | 2 | Partially Supported | Minor | High |
| A-09 | 2D-CV removes fitting failures and biases | 2 | Partially Supported | Minor | High |
| A-10 | Open-source implementation | 1 | Cannot Evaluate | Minor | Low |
| A-11 | Existing routines use 1D slices | 1 | Partially Supported | Minor | Medium |
| B-01 | Pipelines agree on a global characterization | 2 | Partially Supported | Major | High |
| B-02 | Correlation value for matched pairs | 2 | Supported | none | Medium |
| B-03 | Cross-validation establishes consistency of loss strengths | 2 | Partially Supported | Major | Medium |
| B-04 | 2D-CV is more sensitive to weak coherent defects | 2 | Unsupported | Critical | High |
| B-05 | Median lifetimes at detections | 1 | Partially Supported | Minor | High |
| C-01 | Mean counts per qubit | 1 | Supported | none | High |
| C-02 | Defect density unchanged by ABAA | 2 | Partially Supported | Major | High |
| C-03 | Heterogeneity dominates count variance | 2 | Unsupported | Minor | High |
| C-04 | Corroboration of constant tunneling-state density | 1 | Partially Supported | Minor | Medium |
| C-05 | Density strictly conserved under thermal cycling | 1 | Partially Supported | Minor | High |
| D-01 | Sample mean span loss by group | 2 | Supported | none | High |
| D-02 | ABAA halves the integrated TLS loss | 3 | Unsupported | Critical | High |
| D-03 | Significant reduction without the outlier | 2 | Contradicted | Major | Medium |
| D-04 | Both methods independently show count-loss decoupling | 2 | Partially Supported | Major | High |
| D-05 | High-loss tail depleted | 2 | Partially Supported | Major | Medium |
| E-01 | Selective suppression of the strongest channels | 3 | Unsupported | Critical | High |
| E-02 | Defects weakened rather than removed | 3 | Unsupported | Major | High |
| E-03 | Intrinsic attenuation of the coupling matrix element | 3 | Unsupported | Major | High |
| E-04 | Strong channels have lower activation barriers | 3 | Unsupported | Minor | High |
| E-05 | Area offsets come from device allocation | 1 | Supported | none | Medium |
| E-06 | Loss strength does not correlate with area | 1 | Supported | none | High |
| E-07 | Depletion reproduced within matched junction areas | 2 | Partially Supported | Major | Medium |
| E-08 | Loss reduction proven to be driven by annealing | 3 | Unsupported | Critical | High |
| E-09 | Background coherence not degraded | 1 | Supported | none | Medium |
| F-01 | First large-scale evidence of defect engineering | 2 | Unsupported | Major | Medium |
| F-02 | Framework and baseline established | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | D. Colao Zanuz et al., Mitigating losses of superconducting qubits strongly coupled to defect modes, Phys. Rev. Applied 23, 044054 (2025) | full_text | corrected |
| C-002 | D. P. Pappas et al., Alternating-bias assisted annealing of amorphous oxide tunnel junctions, Communications Materials 5, 166 (2024) | full_text | confirmed |
| C-003 | X. Wang et al., Precision frequency tuning of tunable transmon qubits using alternating-bias assisted annealing, arXiv:2407.06425 (2024) | full_text | confirmed |
| C-004 | J. Lisenfeld et al., Electric field spectroscopy of material defects in transmon qubits, npj Quantum Information 5, 105 (2019) | full_text | confirmed |
| C-005 | J. H. Béjanin et al., Resonant coupling parameter estimation with superconducting qubits, PRX Quantum 2, 040343 (2021) | full_text | confirmed |
| C-006 | O. Mansikkamäki et al., Two-tone spectroscopy for the detection of two-level systems in superconducting qubits, arXiv:2404.14039 (2024) | full_text | confirmed |
| C-007 | A. Pathapati et al., Accelerated characterization of two-level systems in superconducting qubits via machine learning, arXiv:2509.17723 (2025) | full_text | confirmed |
| C-008 | A. C. Tyner and A. V. Balatsky, Simulating alternating bias assisted annealing of amorphous oxide tunnel junctions, arXiv:2512.18420 (2025) | full_text | confirmed |
| C-009 | C. R. H. McRae et al., Materials loss measurements using superconducting microwave resonators, Review of Scientific Instruments (2020) | full_text | confirmed |
| C-010 | C. Müller, J. H. Cole and J. Lisenfeld, Towards understanding two-level-systems in amorphous solids, Reports on Progress in Physics 82, 124501 (2019) | full_text | confirmed |
| C-011 | C. Müller, A. Shnirman and Y. Makhlin, Relaxation of Josephson qubits due to strong coupling to two-level systems, Phys. Rev. B 80, 134517 (2009) | full_text | confirmed |
| C-012 | P. V. Klimov et al., Fluctuations of energy-relaxation times in superconducting qubits, Phys. Rev. Lett. 121, 090502 (2018) | full_text | confirmed |
| C-013 | N. Otsu, A threshold selection method from gray-level histograms, IEEE Trans. Syst. Man Cybern. 9, 62 (1979) | metadata | unverified |

## Appendix C: Limits of this review

- Per-qubit loss values were read by eye from the Fig. 5 image, twice (in one reading one marker was inferred from the printed mean); the two give the same conclusions. Fig. 11 ratios and Fig. 10 balances are also read by eye. No raw data were available.
- The code repository [32] was not opened.
- Cited works were read as arXiv versions, several only in the relevant sections; published versions were not opened. [20] and several background works were not opened.
- The noise and chance-matching estimates assume white Gaussian noise and uniformly random frequencies; real data are correlated.
- Priority claims were not searched systematically.
