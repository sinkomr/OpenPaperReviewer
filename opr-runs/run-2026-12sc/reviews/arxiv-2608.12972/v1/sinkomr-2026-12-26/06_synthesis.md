# Review of "Always-on, highly efficient microwave photon detector based on a superconducting artificial molecule"

| | |
|---|---|
| Paper | arXiv:2608.12972v1 |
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

The paper reports a superconducting artificial molecule used as a microwave photon detector, run cyclically (efficiency 0.73) and continuously (efficiency 0.47, dark rate 1.3 kHz). The central demonstration holds: clicks appear as quantum jumps and their rate grows linearly with the input photon flux. Several statements around it go further than the evidence. The claim to be the first continuous single-photon-resolving microwave detector, and the statement that existing detectors operate cyclically, are contradicted by earlier work (Basset et al., 2025; Haldar et al., 2024). The 5 MHz bandwidth was measured only cyclically, the 1 µs resolution is the storage bin size, and the backaction model matches the data only near the peak. The most important reason for caution is that the abstract's performance list mixes numbers from different operating modes and settings.

**In plain language.** The researchers built a device that signals when a single microwave photon arrives and can stay switched on. It catches about half of the photons. Some advertised figures, such as its timing precision and frequency range in always-on mode, were not directly measured, and it is not the first always-on device of its kind in the broad sense.

## 2. What the paper establishes

- A long-lived antisymmetric state and a strongly coupled symmetric state with the reported parameters (A-01 to A-05).
- A cyclic efficiency of 0.73 from a slope fit, with 1.38 kHz dark rate, a 5.4 MHz cyclic bandwidth and decay of stored clicks at 1/T1 (B-01, B-02, B-08, B-09).
- Continuous detection: jumps follow the photon flux, with slope 0.47 and intercept 1.3 kHz (C-01, C-02), a dwell time of 15 µs (C-05) and an efficiency maximum at Γm/2π = 0.10 MHz (C-06).
- No scheduled blind window in continuous mode (D-04), and, within the model, no capture penalty from monitoring if only |a⟩ is read out (D-06).

Methods done well: in-situ power calibration from the nonlinear reflection; slopes that separate efficiency from dark counts; a model with no fitted parameters whose curve this review reproduced from the paper's Table I.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Priority claim (D-03)

Sec. III says this is, to the authors' knowledge, the first continuously operated microwave photodetector that resolves single photons. Basset et al. (arXiv:2511.17470, v1 November 2025) report continuous, time-resolved detection of single microwave photons with 10% efficiency and about 1 µs dead time, with a much higher dark count rate of about 112 kHz [C-001]. Haldar et al. report a continuous counter with real-time events, at very low efficiency [C-002], and the paper cites it (Ref. [21]). What may stand is narrower: a first continuous detector based on superconducting qubits with efficiency near 0.5; this review's searches found no earlier one, which does not establish it. Restating the claim and comparing numbers would resolve this.

#### I-2: Bandwidth in continuous mode (C-03)

The abstract attaches "over a 5 MHz instantaneous bandwidth" to the continuous efficiency. The only bandwidth measurement (Fig. 7) is of the cyclic efficiency, with no readout tone during capture. The continuous readout broadens |s⟩ and, by the slope in App. I, shifts it by about 1 MHz at the operating point (calculation). 0.47 is also a centre-frequency value. A frequency sweep in continuous mode would settle it; the true width may well be similar or larger.

#### I-3: Temporal resolution (C-04)

1 µs is the bin width of the stored record. Clicks are found with a matched filter and the model uses a 5 µs window (25 taps at the two lowest rates). No timing measurement is shown. A click-time histogram for timed pulses would settle it.

#### I-4: Model agreement (C-08)

"Agrees well" holds from about 0.1 to 0.4 MHz. From Fig. 3d, data/model is about 0.57, 0.75, 0.93, 0.92, 1.0, 1.2 and 1.4 across the seven points. Eq. (7) also gives |s⟩ a quarter of the dephasing that App. I implies, while treating dephasing as loss. A Lindblad estimate by this review gives a similar maximum (0.41) and fall-off, so the proposed mechanism remains plausible, but the model as written is not a quantitative test of it (Sec. 7, Topic 4).

#### I-5: Readiness for applications (D-05)

The abstract says the approach establishes continuous detection for sensing, thermodynamics and fundamental physics. No application is shown and no sensitivity is quoted. From 0.47 and 1.3 kHz, NEP is about 3×10⁻²² W/√Hz (calculation, ħω√Γ/η); cyclic transmon detectors report 1×10⁻²² [C-003] and 3×10⁻²³ with 30 s⁻¹ dark rate [C-007]. Continuous operation has value for photons of unknown arrival time, but the comparison should be made.

## 4. Minor and cosmetic points

- D-01: "Existing detectors operate cyclically" (abstract) is contradicted by continuous detectors [C-001, C-002] and by Sec. I itself; restricted to superconducting-qubit detectors it can stand, and no result rests on it.
- B-03: the "80% thermal photons" attribution does not exclude pump-induced excitation; a detuned-pump control would.
- B-04: 33 mK uses all dark counts; 80% gives 32 mK.
- B-05: the model does not approach unity; Eq. (9) with Table I gives 0.894.
- B-06: efficiency at 500 ns reads about 0.79 (Fig. 2e) and 0.82 (Fig. 2f) against 0.727 (Fig. 2b) and 0.70 (Fig. 7 peak). A linear-fit bias would explain part (hypothesis; refitting Fig. 2b with 1 − exp(−ηn̄) would test it). The short-pulse data-theory gap is not discussed.
- B-07: no trade-off is shown at 500 ns.
- C-05 (note, verdict Supported): the dead time was measured at Γm/2π = 0.8 MHz, not at the 0.10 MHz operating point.
- C-07: the ac-Stark shift of |s⟩ (about 17 MHz at the highest power) is not addressed; retuning is not reported.
- C-09: η comes from the continuous records, not the ac-Stark measurement (cosmetic).
- D-02: quantum-dot detectors have resolved individual events.
- D-07: no budget for a sub-µs dead time.

## 6. References

[28] and [34] support their use; [40] supports it; [41] supports Eq. (6) but not the extension to other levels; [21] reports the opposite of what the sentence citing it says about resolving individual events. Uncited but relevant: Basset et al. [C-001] and the 2015 proposal by Koshino et al. [C-008].

## 7. Methods

Power calibration and slope extraction are sound but carry no uncertainties (Topic 1). The record processing is shown but threshold dependence and timing are not (Topic 2). Two dark-count methods agree, without a pump control (Topic 3). The backaction model reproduces the peak with measured inputs, with assumed terms for the unmonitored levels (Topic 4). There is no data or code statement (Topic 5).

## 8. What would settle the open questions

No finding is Critical. In order of weight:
1. Restate the priority claim against [C-001] and [C-002].
2. Sweep photon frequency in continuous mode.
3. Measure click-time jitter with timed pulses.
4. Replace the model with a master equation, report drive frequencies against readout power, and add error bars.
5. Add a detuned-pump dark-count control, an NEP comparison and a data deposit.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: cyclic efficiency 0.73 | established |
| C-01: clicks as quantum jumps | established |
| C-02: η_cont 0.47, dark 1.3 kHz | established |
| C-03: over 5 MHz bandwidth | established in part |
| C-04: 1 µs temporal resolution | established in part |
| C-05: 15 µs dead time | established |
| D-04: duty-cycle trade-off overcome | established |
| D-05: establishes detection for applications | established in part |

The priority statement D-03 (not counted as headline) is contradicted.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | symmetry-selective couplings shown before | 1 | Supported | none | High |
| A-02 | anti-symmetric mode long-lived | 1 | Supported | none | Medium |
| A-03 | readout efficiency 0.11 | 1 | Supported | none | Medium |
| A-04 | coupling rate and attenuation from fit | 1 | Supported | none | Medium |
| A-05 | reflection dip over 25 dB | 1 | Supported | none | High |
| B-01 | cyclic efficiency 0.727 | 2 | Supported | none | Medium |
| B-02 | cyclic dark count 1.38 kHz | 1 | Supported | none | High |
| B-03 | 80% of dark counts are thermal photons | 2 | Unsupported | Minor | Medium |
| B-04 | waveguide temperature 33 mK | 1 | Partially Supported | Minor | High |
| B-05 | model efficiency approaches unity | 1 | Contradicted | Minor | High |
| B-06 | T1 explains theory-data gap | 2 | Partially Supported | Minor | Medium |
| B-07 | 500 ns optimal trade-off | 1 | Unsupported | Minor | Medium |
| B-08 | efficiency decays at 1/T1 | 1 | Supported | none | High |
| B-09 | cyclic bandwidth 5.37 MHz | 1 | Supported | none | High |
| C-01 | photon clicks seen as jumps | 2 | Supported | none | High |
| C-02 | continuous efficiency 0.47, dark 1.3 kHz | 2 | Supported | none | Medium |
| C-03 | 0.47 over 5 MHz bandwidth | 2 | Partially Supported | Major | High |
| C-04 | 1 µs temporal resolution | 2 | Partially Supported | Major | High |
| C-05 | dead time 15 µs | 2 | Supported | none | Medium |
| C-06 | efficiency peaks at 0.10 MHz | 2 | Supported | none | High |
| C-07 | decrease caused by dephasing | 2 | Partially Supported | Minor | Medium |
| C-08 | model agrees without fit parameters | 2 | Partially Supported | Major | High |
| C-09 | η and Γφ from ac-Stark shift | 1 | Partially Supported | Cosmetic | High |
| D-01 | existing detectors are cyclic | 1 | Contradicted | Minor | High |
| D-02 | junction and dot detectors lack single-shot readout | 1 | Contradicted | Minor | Medium |
| D-03 | first continuous single-photon-resolving detector | 3 | Contradicted | Major | High |
| D-04 | overcomes efficiency-duty trade-off | 2 | Supported | none | Medium |
| D-05 | establishes detection for applications | 2 | Partially Supported | Major | Medium |
| D-06 | mode-selective readout removes capture dephasing | 2 | Supported | none | Medium |
| D-07 | dead time below 1 µs | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Basset et al., arXiv:2511.17470 | full_text | confirmed |
| C-002 | Haldar et al., PRL 133, 217001 | full_text | confirmed |
| C-003 | Balembois et al., PRApplied 21, 014043 | full_text | confirmed |
| C-004 | Aamir et al., PRL 129, 123604 | full_text | confirmed |
| C-005 | Gambetta et al., PRA 74, 042318 | full_text | confirmed |
| C-006 | Schuster et al., PRL 94, 123602 | full_text | confirmed |
| C-007 | Pallegoix et al., PRApplied 25, 044064 | full_text | confirmed |
| C-008 | Koshino et al., arXiv:1509.05858 | full_text | confirmed |

## Appendix C: Limits of this review

- All outside sources were read as arXiv versions, not the published ones; "full text" means the preprint was opened and the relevant passages read, not every page.
- Raw data are not available; plot values were read from rendered figures.
- The Lindblad estimate is the review's own simplified model.
- The literature search was not exhaustive.
- No sensitivity or lifetime measurement was independently checkable.
