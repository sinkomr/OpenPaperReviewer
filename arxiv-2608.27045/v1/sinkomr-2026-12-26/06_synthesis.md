# Review of "A Superconducting Phase Transition Single-Electron Transistor"

| | |
|---|---|
| Paper | arXiv:2608.27045, v1 |
| Notices on the paper | none found (arXiv abstract page, 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper routes the dc current of a silicon SET through a thin TiN inductor whose critical current is lowered to about 33 nA by a 0.6 T field, so that a charge-induced current change switches the film and changes the reflected rf signal. The switching mechanism is shown convincingly: the reflected voltage steps where the current crosses the critical current, and the inferred minimum integration time falls at the same bias. A transition-enhanced SET charge sensor is thereby demonstrated as a static proof of concept. The headline "one and two orders of magnitude over conventional rfSETs" holds only against the same, undercoupled circuit operated below threshold at 0.6 T; the small-signal figure is for a static 467 µV step placed across the threshold. Absolute times are extrapolated, no time-resolved detection or reset is shown, and the simulation does not describe the measured operating point. No finding is rated Critical.

**In plain language.** The authors built a charge detector with a built-in superconducting "switch" that trips when the current gets large enough. The trip is real and makes the signal much bigger than in the same circuit run without tripping. It has not been shown to beat a well-adjusted ordinary detector, to reset itself, or to work fast.

## 2. What the paper establishes

- The series topology works as intended (A-05, B-07): the field-lowered switching current is visible in the I-V curve (B-01), the SET can exceed it (B-03), and the rf response changes more strongly above it (B-05).
- The reflected signal jumps where the drain current reaches the critical current, while the sub-threshold trace is smooth (C-01, C-02). This is the paper's strongest result.
- t_min inferred at 637 µs falls abruptly at the threshold bias, by more than the smooth bias trend predicts, then saturates (C-03, C-04, C-08). The IQ separations are consistent with this (C-09).
- The elementary circuit formulae (A-06, D-03, D-08) are correct.
- Speed, switching and recovery are stated in Sec. VI to be unexplored.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The improvement is measured against the same circuit below threshold, not a tuned rfSET (C-06, E-06)

The comparator is the device at |V_DS| < 6 mV in 0.6 T, where Sec. III says the resonator is substantially undercoupled; Sec. V says an rfSET is best near critical coupling. The authors' earlier zero-field rfSET with the same capacitors reports t_min of about 2 ns at -100 dBm input and lower at higher power [C-001, arXiv v4, Fig. 4(c)], against about 200 ns for the best PTSET point here. That is a different cooldown and film state, so it sets a scale and is not a controlled test. The established statement is: about one and two orders of magnitude over the same device operated below threshold at 0.6 T. A route to *ultrasensitive* sensors is not yet shown. A benchmark of this device as an optimised zero-field rfSET beside the PTSET optimum would resolve it.

A related point for the authors to explain (it does not undo the step within one sweep): the SET-off IQ point sits near (2.34, 2.48) V in the -4.5 mV insets and (3.35, 1.11) V in the -7.5 mV insets, about 1.7 V apart against signals of about 0.1 V. A demodulation phase change would explain it and leave SNR unchanged, but settings are not stated.

![Figure 3 panels a-d](figures/fig3_comparison.png)

*What to look at: the two small-signal points in (b) sit on either side of the step; the SET-off blobs in the blue and red insets of (c, d) are at different IQ positions. From Fig. 3 of Aizpurua-Iraola et al., arXiv:2608.27045v1; cropped.*

#### I-2: The simulation does not describe the measured circuit and omits the film's drive limit (D-02, D-05, E-08)

The model uses L_K = 122 nH, the zero-field value. With C + C_C = 278 fF (plus about 6 fF) that resonates near 855 MHz, not the 334 MHz measured at 0.6 T, which needs about 800 nH or about 1.6 pF more capacitance (calculation). The SNR comparison assumes both sensors can be driven to the same dissipated power. The rf voltage on the inductor drives v/(ωL) through the film, which must stay below I_C minus the dc current: with 800 nH, v is limited to roughly 55 µV even at zero dc current (order-of-magnitude estimate that depends on the inferred L). The factor "more than 350" is therefore not established at usable drive. The model might be meant for a future zero-field device with a separate bias line (App. A), but Sec. V does not say so, and the margin below the critical current would still need modelling. Fitting the model to the 0.6 T resonance, adding the current limit, and measuring SNR against power would resolve it.

## 4. Minor and cosmetic points

- C-05, E-01 (Supported, with a caveat): the small-signal gain is for a static 467 µV step placed across the threshold; other offsets and signal sizes are not measured, and no time-resolved detection or reset is shown (Sec. VI says the dynamics are unexplored). Appendix B gives retrapping at about 22 nA against switching at 33 nA, yet both edges in Fig. 3(b) sit near 32 nA (E-03); sweep direction is not given.
- C-11: t_min comes from one integration time, 637 µs, via t_min = t_int/SNR; the PTSET values (0.2-0.6 µs) lie about 1000-3000 times below it. The ratios between modes are measured SNR ratios; the absolute times are extrapolations.
- A-02: the paper attributes a 3 nm film thickness to [20]; that work assumes 6 nm (v1 and v4) [C-001, C-003].
- A-01: 122 nH is not shown; [20] gives 131 nH for this film type.
- B-08: with 200 kΩ filters in series, 27 nA at 4.5 mV and 38 nA at 7.5 mV would need 5.4 and 7.6 mV across the filters alone. Define V_DS and show the wiring.
- D-04: |ΔΓ| for the rfSET at critical coupling is about 0.09, not 0.167; this makes the model ratio larger, not smaller, before I-2.
- D-07: by Eq. 7 the ratio cannot tend to 1.
- A-07, D-09: a sign error in Γmin, and the 0°/180° labels are swapped. D-05: P_r is written as v²R instead of v²/R.
- B-02: the polysilicon origin of R_n is not tested. B-04: the cut in Fig. 2(b) is near -11 mV, text says -12 mV. Fig. 2(d) axis "|ΔΓ|² (dB)" reads as a dB difference.
- C-10, E-04, E-05, E-07: the normal-regime explanation, picosecond switching time (node RC is about 12-28 ns), 10-100 ns recovery by analogy, and photon detection are not supported by analysis or data.
- D-01, E-03: the zero-field fit and the retrapping current are not shown.
- Appendix A calls T_c that of the "semiconductor" (superconductor is meant).
- No data or code availability statement.

## 5. Concerns raised at intake

None: standard review (the run was automated).

## 6. References

[20] (read as arXiv v4 and v1) supports T_c and the zero-field switching current, not the 3 nm thickness. [17] (arXiv) supports the t_min definition. [35] (arXiv) supports the field-induced inductance rise. [30] and [31], the recovery-time references, could not be read. Other references were not checked.

## 7. Methods

The fixed-device, fixed-field bias sweep is a sensible first comparison and the switching step is plain in the raw-looking traces. Gaps: the reference measurement (I-1), unstated rf settings and V_DS definition, a single integration time with no repeats (C-11), no hysteresis or time-resolved data (C-05, E-01), a model not fitted at the operating point (I-2), and no data statement.

## 8. What would settle the open questions

Smallest set for the Major issues (there are no Critical ones): items 1-2.

1. t_min of an optimised zero-field rfSET and of the PTSET on this device, with rf power, frequency and demodulation stated (I-1).
2. A model fitted to the 0.6 T S11 with the film's critical current included, and SNR against rf power (I-2).

Also useful, for the Minor points: SNR against integration time; pulsed gate steps with recovery, against offset from threshold; up/down current and gate sweeps; the zero-field fit; wiring and V_DS definition.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: a PTSET charge sensor enhanced by the transition | established |
| A-05, B-07: transition engineered through the series current path | established |
| C-06: one and two orders over conventional rfSETs | established in part |
| C-01, C-04: step at I_D = I_C, attributed to the transition | established |
| C-03: large-signal gain of about an order of magnitude | established |
| C-05: small-signal gain of nearly two orders | established, for a step across the threshold |
| E-06: route to ultrasensitive sensors | established in part |
| D-02, D-05, E-08: model limits and predicted gain | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Film parameters | 1 | Partially Supported | Minor | Medium |
| A-02 | Film thickness | 1 | Contradicted | Cosmetic | High |
| A-03 | Zero-field critical current | 1 | Supported |  | Medium |
| A-04 | SET operation | 1 | Supported |  | High |
| A-05 | Circuit topology | 2 | Supported |  | High |
| A-06 | Contrast formula | 1 | Supported |  | High |
| A-07 | Minimum reflection formula | 1 | Contradicted | Cosmetic | High |
| B-01 | I_C tuned by field | 2 | Supported |  | High |
| B-02 | Normal resistance origin | 1 | Partially Supported | Minor | Medium |
| B-03 | Current exceeds I_C | 1 | Supported |  | High |
| B-04 | Example trace | 1 | Partially Supported | Cosmetic | Medium |
| B-05 | Enhanced change above I_C | 2 | Supported |  | Medium |
| B-06 | Undercoupling at 0.6 T | 2 | Supported |  | Medium |
| B-07 | Conditions met | 2 | Supported |  | High |
| B-08 | Series resistances | 1 | Cannot Evaluate | Minor | Medium |
| C-01 | Jump at I_C | 2 | Supported |  | High |
| C-02 | Sub-threshold tracking | 1 | Supported |  | High |
| C-03 | Large-signal step | 2 | Supported |  | Medium |
| C-04 | Attribution to the transition | 2 | Supported |  | Medium |
| C-05 | Small-signal gain | 2 | Supported |  | Medium |
| C-06 | Headline improvement | 2 | Partially Supported | Major | High |
| C-07 | Gradual decrease | 1 | Supported |  | Medium |
| C-08 | Saturation above threshold | 1 | Supported |  | High |
| C-09 | IQ separation | 1 | Supported |  | Medium |
| C-10 | Normal-regime rate | 1 | Unsupported | Minor | Medium |
| C-11 | Sensitivity metric | 2 | Partially Supported | Minor | Medium |
| D-01 | Parasitic resistance fit | 1 | Cannot Evaluate | Minor | High |
| D-02 | Model inputs | 2 | Partially Supported | Major | Medium |
| D-03 | Contrast saturation | 1 | Supported |  | High |
| D-04 | rfSET reference contrast | 1 | Contradicted | Minor | High |
| D-05 | Theoretical SNR gain | 2 | Partially Supported | Major | Medium |
| D-06 | Benefit of overcoupling | 2 | Supported |  | Medium |
| D-07 | Limit of the ratio | 1 | Contradicted | Minor | High |
| D-08 | SNR scaling with C_C | 1 | Supported |  | High |
| D-09 | Phase at large β | 1 | Contradicted | Cosmetic | High |
| E-01 | The demonstrated sensor | 2 | Supported |  | Medium |
| E-02 | Novelty | 2 | Supported |  | Low |
| E-03 | Retrapping current | 1 | Cannot Evaluate | Minor | Medium |
| E-04 | Switching time | 2 | Unsupported | Minor | Medium |
| E-05 | Recovery time | 2 | Unsupported | Minor | Low |
| E-06 | Route to ultrasensitive sensors | 2 | Partially Supported | Major | Medium |
| E-07 | Broader applications | 2 | Unsupported | Minor | High |
| E-08 | Model establishes limits | 2 | Partially Supported | Major | Medium |
| E-09 | Inductance rises with field | 1 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Swift et al., arXiv:2507.13202 (v4) | full_text | confirmed |
| C-002 | Vigneau et al., Appl. Phys. Rev. 10, 021305 (2023), read as arXiv v1 | full_text | confirmed |
| C-003 | Swift et al., arXiv:2507.13202 (v1) | full_text | confirmed |
| C-004 | Samkharadze et al., Phys. Rev. Appl. 5, 044004 (2016), read as arXiv v1 | full_text | confirmed |
| C-005 | Yang et al., IEEE Trans. Appl. Supercond. 28, 1 (2018) | metadata | unverified |
| C-006 | Miki et al., Appl. Phys. Express 2, 075002 (2009) | metadata | unverified |

## Appendix C: Limits of this review

- [30] and [31] were not read (no open copy found); E-05 does not rest on them. Most other references were not looked up.
- [17], [20], [35] were read as arXiv copies.
- The zero-field comparison in I-1 comes from the authors' preprint and was read from a log plot.
- Plot readings carry about ±15% on t_min and ±1 nA on currents; they were made from the PDF figures, without raw data.
- The prior-art search for E-02 was brief.
- No supplementary material is referred to or was supplied.
- Phase 7 was done by a separate agent on the same model (log: 07_verification.md). [30] and [31] could not be opened.
