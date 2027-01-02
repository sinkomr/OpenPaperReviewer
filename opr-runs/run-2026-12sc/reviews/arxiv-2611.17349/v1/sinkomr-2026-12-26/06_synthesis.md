# Review of "High-Transmission Cryogenic Fiber-Optic U-Bench Filter for Ultra-Low-Background Single-Photon Detection in Superconducting Devices"

| | |
|---|---|
| Paper | arXiv:2611.17349v1 |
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

The paper describes a piezo-adjustable fiber U-bench holding a narrow 1065 nm filter, and reports that realigning it while cold keeps light coming through down to 40 K, ending at 38 % (4.2 dB). The central demonstration holds: without realignment the signal disappears during cooldown, and with it the signal is recovered (Fig. 4). Three things are weaker than written. The absolute 38 % cannot be traced to Fig. 4 and disagrees with two other numbers on the same page. The comparison with earlier cold filters uses whole-detector efficiencies; on filter loss alone this bench is comparable, not clearly better. The 1550 nm background and noise-equivalent-power projections assume a filter that is not in the bench. The most important single reason for caution is that the headline 38 % has no uncertainty or calibration and cannot be traced to the plotted data.

**In plain language.** The device is a small, motor-adjustable optical bench that keeps a light filter lined up as it is cooled to very low temperature. The test shows that the motors are needed and that they work. The final amount of light let through is given without error bars and does not quite add up against other figures in the paper. It is not clearly better than earlier cold filters: wider ones lost less light, and a similarly narrow one lost slightly more.

## 2. What the paper establishes

- In situ realignment with cryogenic piezo motors recovers transmission that is otherwise lost completely on cooling (B-01, C-01, B-04). The passive cooldown is a clear control.
- Room-temperature losses of 1.55–2.6 dB, stated as upper limits including couplers (B-06).
- Filter rotation restores power and is a valid way to tune the passband to shorter wavelengths (C-03); decentred lenses are a reasonable hypothesis for the remaining loss (C-05).
- The calculated in-band 300 K background behind an ideal 0.5–2 nm filter at 1064 nm is of order 10⁻⁸ Hz (A-02, D-01), and intrinsic rates of a few 10⁻⁶ Hz then dominate (D-04).
- A gain of a few in a background-limited search is plausible (D-05).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The absolute transmission at 40 K is not traceable (B-07)

Fig. 4 is relative to the run's initial value and ends near 0.75. An absolute 38 % then means the run started near 51 %, below the stated 55–70 %; a start within that range would give 41–53 %. The text also says 38 % is about 75 % of the maximum room-temperature transmission, but 38/70 = 54 % (B-08, Minor). No uncertainty, power-meter reference or calibration is given, and one cooldown is shown. The value may be right as a direct PM20 reading; the paper does not let a reader confirm it. Raw input and output readings for that run would resolve it.

#### I-2: The improvement over earlier cold filters is not shown (D-06, D-07)

Fig. 2 plots system detection efficiency of earlier detectors, nanowire included, and has no point for this bench. On filter loss the record is mixed. At 3 K, 20 nm filters lost 2.7 dB [C-002] and 3.9 dB [C-001], below the 4.2 dB here. The same bench as the second, with a 100 GHz filter added and no in situ alignment described, lost 4.5 dB [C-001], slightly more. An on-chip filter kept 52–56 % system efficiency [C-004]. The data support a loss comparable to an earlier cold fiber bench of similar selectivity (at 1545 nm and 3 K), not a clear improvement. The filter here, under 2 nm, is far more selective than the 20 nm ones. All these sources were read as arXiv versions. Related: the statement that filtering has always cost significant efficiency (A-03) and that in situ realignment is the only remedy (A-05), both Minor.

#### I-3: The 1550 nm projections are for hardware not described (D-02, D-03)

The bench has a 1065 nm filter with OD6 blocking and HI1060 fiber. The paper assumes a 0.5 nm linewidth at 1550 nm (Sec. II), for which Eq. (1) gives 3.3×10⁻³ Hz; at 2 nm it gives 1.3×10⁻² Hz of incident photons, about 5×10⁻³ Hz after a 38 % filter. The NEP further assumes that the 38 % measured at 1064 nm carries over: 2.7×10⁻²⁰ W Hz^-1/2 at 0.5 nm and 5.5×10⁻²⁰ at 2 nm with unit detector efficiency. These are in the 10⁻²⁰ decade; exactly 10⁻²⁰ at 10⁻³ Hz needs η ≈ 0.57, as the paper's own "η ≳ 50 %" indicates. What is missing is the 1550 nm configuration and its cold transmission. A measured narrow 1550 nm filter at 40 K would settle it.

## 4. Minor and cosmetic points

- A-01: Eq. (1) with n = 3 and Δλ = 137 nm gives 8×10⁻² Hz, not 10⁻⁴ Hz; a σ-based window (≈349 nm) gives 2×10⁻⁴ Hz.
- A-03, A-05: see I-2.
- A-04: the Yang point in Fig. 2 pairs 56 % (at 1 Hz) with 0.4 Hz (where the preprint gives 52 %).
- A-06: η also includes detector (≈0.86) and event-selection efficiencies.
- B-02: no vibration measurement; the averaged record could not show it.
- B-03: the focal shift from pumping is about 1 % by estimate; the filter edge is a likelier contributor.
- B-05: the signal fell by about a third between 55 and 42 K before realignment; long-term stability at base is not shown.
- C-02: defocus and passband shift are inferred from which motors helped, not measured.
- C-04: "fundamental" limitation is not distinguished from manual optimisation or other loss paths.

## 6. References

[19], [21], [22] support the use made of them only in part (see I-2); [20] supports its point. [15] and [10] support background and efficiency statements in part; [7] supports the intrinsic-rate order of magnitude. [14] (source of ΔE = 0.15 eV) and [23] could not be opened.

## 7. Methods

The passive-versus-active cooldown is a sound control and the black-body curves of Fig. 1 recompute. Gaps: no transmission uncertainty or calibration; no cold filter spectrum; no motor log or count of repeat values; averaging not specified; no data availability statement; comparison with earlier work not like for like.

## 8. What would settle the open questions

1. Input and output power, warm and cold, at a stated reference plane, for several cooldowns, with uncertainties (I-1).
2. A table of insertion loss, linewidth, wavelength and temperature against [19], [21] and [22] (I-2).
3. A cold transmission spectrum of the filter, and of a 1550 nm filter if 1550 nm projections are kept (I-3).
4. A background count with filter and TES in series.
5. A day-scale stability record at base temperature.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: in situ realignment while cold | established |
| C-03: window tuned by rotating the filter | established |
| B-07: 38 % at 40 K | established in part |
| D-01: background to 10⁻⁸ Hz range at 1064 nm (calculation) | established |
| D-02: 10⁻³ Hz range at 1550 nm | established in part |
| D-03: NEP to 10⁻²⁰ range at 1550 nm | established in part |
| D-05: potential for rare-event searches | established |
| D-07: "High-Transmission" | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Stated black-body rate | 1 | Contradicted | Minor | High |
| A-02 | Rates at 0.5 nm | 1 | Supported | none | High |
| A-03 | Earlier filters always cost efficiency | 2 | Contradicted | Minor | High |
| A-04 | Literature points in Fig. 2 | 1 | Partially Supported | Minor | Medium |
| A-05 | In situ realignment as the only remedy | 2 | Contradicted | Minor | Medium |
| A-06 | Efficiency set by the filter | 1 | Partially Supported | Minor | Medium |
| B-01 | In situ realignment | 1 | Supported | none | High |
| B-02 | Vibrations have no effect | 1 | Unsupported | Minor | High |
| B-03 | Cause of pump-down loss | 2 | Partially Supported | Minor | Medium |
| B-04 | Passive cooldown | 1 | Supported | none | Medium |
| B-05 | Stability below 80 K | 1 | Partially Supported | Minor | High |
| B-06 | Room-temperature losses | 1 | Supported | none | Medium |
| B-07 | 38 % at 40 K | 2 | Partially Supported | Major | Medium |
| B-08 | 75 % of room-temperature maximum | 1 | Contradicted | Minor | High |
| C-01 | Misalignment on cooling | 1 | Supported | none | Medium |
| C-02 | Main loss mechanisms | 2 | Partially Supported | Minor | Medium |
| C-03 | Tuning the window by rotation | 1 | Supported | none | Medium |
| C-04 | Fundamental limitation | 2 | Partially Supported | Minor | Medium |
| C-05 | Lens xy as cause | 2 | Supported | none | Medium |
| D-01 | 1064 nm projection | 2 | Supported | none | Medium |
| D-02 | 1550 nm projection | 2 | Partially Supported | Major | Medium |
| D-03 | NEP projection | 2 | Partially Supported | Major | Medium |
| D-04 | Intrinsic floor | 1 | Supported | none | Medium |
| D-05 | Potential for rare-event searches | 2 | Supported | none | Medium |
| D-06 | Improvement over earlier work | 2 | Unsupported | Major | Medium |
| D-07 | High transmission | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Shibata et al. 2015, Opt. Lett. | full_text (arXiv) | confirmed |
| C-002 | Shibata et al. 2013, APEX | full_text (arXiv) | confirmed |
| C-003 | Shibata et al. 2014, Opt. Lett. | full_text (arXiv) | confirmed |
| C-004 | Yang et al. 2014, Opt. Express | full_text (arXiv) | confirmed |
| C-005 | Rubiera Gimeno et al. 2025, PRD | full_text (arXiv) | confirmed |
| C-006 | Meyer et al. 2026, arXiv | full_text | confirmed |
| C-007 | Meyer et al. 2024, Ann. Phys. | full_text (arXiv) | confirmed |
| C-008 | Rubiera Gimeno et al., PoS 567 | metadata | unverified |
| C-009 | Shibata et al. 2017, IEEE TASC | metadata | unverified |
| C-010 | Rivasto et al. 2026, Sci. Rep. ([9]) | metadata | unverified |

## Appendix C: Limits of this review

- No supplementary material exists; no raw data were available.
- Sources C-001 to C-005 and C-007 were read as arXiv versions; findings in I-2 rest on them.
- [14] and [23] were not read (hosts blocked by the network policy; no arXiv copy found). [9] [C-010] and the background references were checked for record only, where at all; no finding rests on them.
- Calculations are the reviewer's: Eq. (1) integrated numerically with the paper's parameters; estimates of pressure-induced focal shift, leakage and search gain are order-of-magnitude.
- Recalled and not checked: pulse-tube frequency of order 1 Hz; the thin-film angle-tuning formula.
