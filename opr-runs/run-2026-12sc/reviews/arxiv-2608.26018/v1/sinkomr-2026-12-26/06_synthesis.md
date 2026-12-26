# Review of "The Gain-Engineered Transmon"

| | |
|---|---|
| Paper | arXiv:2608.26018, v1 (main text and Supplementary Information) |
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

The paper encodes a qubit in the |g⟩ and |f⟩ levels of a transmon and adds one pump that returns population from |e⟩ to |f⟩, using the readout cavity as the lossy mode. The central result holds. On one device, at ggain/2π = 133 kHz, relaxation times are 2.22 ms and 1.67 ms against 133.6 µs for the g-e qubit, the echo time is 65 µs against 138 µs, and a randomized-benchmarking figure near 99.6 % is kept (A-01, C-01, E-05, F-01, F-02). No finding is Critical. One Major finding concerns a secondary conclusion. The statement that thermal excitation limits the measured relaxation is not shown, because the measured long-time population is far from what the paper's own thermal model gives (I-1). Among the Minor points, two of the ancilla advantages reported in the Supplementary Information do not come from the gain, although the suppression of backaction does.

**In plain language.** The authors built a quantum bit that repairs its most common error by itself, using one extra microwave signal. It keeps its stored value more than ten times longer, while losing about half of one other kind of stability. The paper's explanation of what still limits it does not match one of its own measurements. Part of its argument for a future use also compares unlike cases, though the main point there holds.

## 2. What the paper establishes

- A gain pump on an ordinary transmon-cavity device gives a qubit with relaxation times about 26 to 34 times its echo time (A-01, F-03).
- The gain is resonant, depends on the pump strength, and counteracts loss: T1f rises from 0.077 ms without gain to about 2.2 ms (C-01, C-02, C-05).
- Relaxation is enhanced more than tenfold over the g-e encoding for both starting states, at a 2.1-fold cost in echo time (F-01, F-02). Ramsey time falls 14-fold in the four-day average; per-run fits give a median of 22.9 µs (D-05).
- The gain strength is calibrated from a Stark shift and tested against time-domain traces over about two decades (A-04, B-03).
- Averaged and per-run coherence results are both reported, which exposes slow drift (D-03).
- The reviewer solved the paper's master equation and reproduced its simulated T1 values (C-06) and, approximately, the simulated turnover at large gain (F-06).
- The single-shot backaction on a logical mode falls with gain in the loss-only simulations (part of G-01 and G-06).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The measured steady state does not fit the thermal-excitation explanation (C-07)

The paper says thermal excitation constrains the measured relaxation times (p.3), names it a significant limitation (p.5) and, in the SI (p.32), the dominant one. The evidence is that a simulation with nth = 0.025 gives a decay time near the measured one.

The same simulation also fixes where the population ends up. Solved at 133 kHz (Eqs. S80-S81, Table S2 values, four transmon and two cavity levels), it ends with 0.54 in |f⟩ and 0.44 in |g⟩. In Fig. 3d both traces end at −1.90 mV, with |g⟩ at −2.37 mV and |f⟩ at +1.2 mV, which is an |f⟩ population of about 0.12 ± 0.03. The echo trace of Fig. 3f ends midway between the |g⟩ and |f⟩ levels, as a linear readout should. In two-level terms the data imply an upward rate near 55 s⁻¹, against about 190 s⁻¹ assumed, and a downward rate near 400 s⁻¹, against about 120 s⁻¹ in the model. The estimate assumes a linear readout with the same references after the long pump.

![Fig. 3d of the paper with the reviewer's model level](figures/fig3d_steady_state.png)

*What to look at: both measured traces settle far below the dashed line. From Fig. 3d of Yang et al., arXiv:2608.26018v1; cropped (time ticks are at 0, 8 and 16 ms), with a dashed line and label added by the reviewer.*

The measured thermal population makes some contribution from thermal excitation likely; its share is what is not shown. Pump-induced extra decay or leakage above |f⟩ could produce the low level; the SI (p.32-33) suggests excitations out of the g-f states for the remaining gap, without measuring them. The measured relaxation times themselves are unaffected. Level-resolved populations against pump duration would settle it.

## 4. Minor and cosmetic points

- SI VI compares three majority-voted measurements with a gain-engineered ancilla against one with an undriven ancilla (G-05, G-06). The lower backaction B3 at large gain is a real advantage in the model. The lower infidelity E3 is not evidence for the gain: it is already there at zero gain (Fig. S12b), and by Eq. (S98) an undriven ancilla repeated three times would give 0.00024 %, against 0.00025 % with the largest simulated gain (reviewer calculation from Fig. S11b). For the GKP case the reduction of the target variance Vp is 50.7 % without gain and 50.05 % with large gain (Fig. S14b). Equal-repetition and zero-gain references would show this.
- Two pump photons make the gain resonance κb/2 wide in pump frequency, not κb as in Eq. (S79) (B-05). The width match offered as evidence is therefore not the right test, although the full model roughly reproduces the measured 858 kHz (reviewer: 830 kHz) (B-06).
- Table S3 shows exponential and 1/e times differing by up to 38 % (T1f) and 56 % (T1g), not "only a small difference" (C-10).
- SI VI.B.4 attributes the excess infidelity to Ramsey time; the model has no dephasing and SI VI.B.1 attributes it to leakage (G-07).
- A turnover of T1 at large gain is not clearly shown (C-04); Eq. (3) agrees only at intermediate gain (C-03).
- The causes offered for the simulation gap, for T1f ≠ T1g and for the longer times in Fig. S7 are untested (C-08, C-09, C-11).
- Calibration fits use three free contrasts per trace, not one (B-01); the leakage explanation of Fig. 2 is untested (B-02); a Floquet comparison is not shown (B-04).
- Randomized benchmarking has no decay curves or protocol (E-03), and the coherence limit is not computed (E-04).
- The pump shifts the g-f transition by about 7 MHz at 133 kHz; how the drive was retuned is not stated (E-02).
- 2/α is a frequency scale, not a demonstrated gate-time limit (A-06).
- "Multiple days" of noise is not separated from any timescale longer than a run (D-04); per-run medians exceed the average at low gain (D-06); one no-difference statement has no data (D-07).
- The ancilla use needs gain far above that reached (G-01); doubling the interaction rate does not offset the shorter coherence (G-02).
- The cited no-go paper expects its result to extend to finite qudits, so the multilevel bias-preserving gate is not enabled by the absence of a theorem (G-03).
- Cosmetic: references [47] and [61] are the same work; [50] lacks its identifier; the SI echo-fit description omits Af from the free parameters of the no-gain case.

## 6. References

References [32]-[34], [45], [47], [50] and [51] support their use. [53] supports the two-level statement but expects its no-go to extend to finite qudits (while noting that bias could be approximately preserved in large dimensions). [35], [36], [40] and [41] support related methods rather than the specific statement: [40] concerns a fluxonium and [41] a three-photon drive. [39] and [37] were also read and support their use. All cited works were read as arXiv versions; published versions were not opened.

## 7. Methods

- **Gain calibration:** sound, with an independent time-domain test; Eq. (S79) needs correction.
- **Relaxation:** time constants are compared with simulation; steady state and leakage are not (I-1).
- **Coherence:** interleaving and per-run analysis are sound; no drift time series.
- **Gates:** benchmarking protocol and drive settings are missing.
- **Ancilla simulations:** loss-only, and compared at unequal repetitions (G-05).
- **Data:** one device; data and code on request only.

## 8. What would settle the open questions

No finding is Critical. In order of value:

1. State-resolved populations (g, e, f, h) against pump duration at 133 kHz, and T1 against a varied thermal population.
2. Undriven three-repetition and zero-gain reference curves in SI VI, with measured dephasing and thermal excitation included.
3. Full-simulation T1f against pump frequency on Fig. S7, with Eq. (S79) corrected.
4. RB decay curves, protocol and drive frequencies.
5. Qubit frequency and pump power recorded per run.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: noise-biased qubit by adding one tone | established |
| C-01: gain counteracts single-photon loss | established |
| F-01: order-of-magnitude longer relaxation | established |
| F-02: factor-two cost in echo time | established |
| E-05: compatible with fast, high-fidelity operations | established |
| G-08: path to an error-correction building block | established |

"Established" for G-08 means that the forward-looking statement is backed by the device data and backaction simulations, not that error correction was demonstrated.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | noise-biased qubit by adding one tone | 2 | Supported | none | High |
| A-02 | earlier qubits used specialized elements | 1 | Supported | none | High |
| A-03 | four-wave mixing process | 1 | Supported | none | High |
| A-04 | adiabatic-elimination gain rate | 1 | Supported | none | High |
| A-05 | frequency selectivity | 1 | Supported | none | High |
| A-06 | speed limit of the two-photon gate | 2 | Partially Supported | Minor | Medium |
| B-01 | calibration traces match simulation | 2 | Partially Supported | Minor | High |
| B-02 | saturation above f attributed to leakage | 2 | Unsupported | Minor | Medium |
| B-03 | Stark-shift calibration of ggain | 1 | Supported | none | Medium |
| B-04 | g-e shift closer to Floquet value | 1 | Unsupported | Minor | High |
| B-05 | width of the gain resonance in pump frequency | 1 | Contradicted | Minor | High |
| B-06 | width agreement as evidence for adiabatic elimination | 2 | Partially Supported | Minor | Medium |
| C-01 | gain counteracts loss errors | 2 | Supported | none | High |
| C-02 | T1 rises with gain | 2 | Supported | none | High |
| C-03 | agreement with Eq. (3) | 1 | Partially Supported | Minor | High |
| C-04 | maximum and decrease at large gain | 2 | Partially Supported | Minor | Medium |
| C-05 | relaxation times at 133 kHz | 2 | Supported | none | High |
| C-06 | simulated T1 limited by thermal excitation | 1 | Supported | none | High |
| C-07 | thermal excitation limits the experiment | 2 | Unsupported | Major | Medium |
| C-08 | discrepancy attributed to unmodelled processes | 2 | Partially Supported | Minor | Medium |
| C-09 | multi-photon transitions explain T1f ≠ T1g | 2 | Unsupported | Minor | Medium |
| C-10 | exponential and 1/e times differ little | 1 | Contradicted | Minor | High |
| C-11 | why Fig. S7 times differ | 2 | Unsupported | Minor | Medium |
| D-01 | Ramsey falls faster than echo | 2 | Supported | none | High |
| D-02 | gain should not degrade coherence | 1 | Supported | none | High |
| D-03 | low-frequency noise affects Ramsey | 2 | Supported | none | Medium |
| D-04 | noise over multiple days | 2 | Partially Supported | Minor | High |
| D-05 | averaged T2 likely underestimates | 2 | Supported | none | Medium |
| D-06 | individual dephasing rates below average | 1 | Partially Supported | Minor | Medium |
| D-07 | other quantities show no difference | 1 | Unsupported | Minor | High |
| E-01 | Rabi oscillation form | 1 | Supported | none | High |
| E-02 | gain does not affect the g-f transition | 2 | Partially Supported | Minor | Medium |
| E-03 | gate fidelity at 133 kHz | 2 | Partially Supported | Minor | Medium |
| E-04 | lower bound on coherence-limited fidelity | 2 | Unsupported | Minor | Medium |
| E-05 | compatible with high-fidelity operations | 2 | Supported | none | Medium |
| F-01 | order-of-magnitude relaxation enhancement | 2 | Supported | none | High |
| F-02 | factor-two echo cost | 2 | Supported | none | High |
| F-03 | noise bias | 2 | Supported | none | High |
| F-04 | tunability | 1 | Supported | none | High |
| F-05 | 0.1 % thermal population reported | 1 | Supported | none | High |
| F-06 | off-resonant drive at large gain | 2 | Supported | none | High |
| G-01 | ancilla use | 2 | Partially Supported | Minor | Medium |
| G-02 | doubled interaction reduces decoherence impact | 2 | Partially Supported | Minor | Medium |
| G-03 | no no-go theorem for multilevel bias-preserving CX | 2 | Unsupported | Minor | High |
| G-04 | predicted exponential suppression | 2 | Supported | none | High |
| G-05 | three repetitions show an ancilla advantage | 2 | Partially Supported | Minor | High |
| G-06 | gain is the mechanism of all improvements | 2 | Partially Supported | Minor | High |
| G-07 | why E stays above the undriven value | 1 | Contradicted | Minor | High |
| G-08 | path to a building block | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Grimm et al., Nature 584, 205 (2020) | full text (arXiv) | confirmed |
| C-002 | Lescanne et al., Nat. Phys. 16, 509 (2020) | full text (arXiv) | confirmed |
| C-003 | Marquet et al., PRX 14, 021019 (2024) | full text (arXiv) | confirmed |
| C-004 | Jin et al., PRL 114, 240501 (2015) | full text (arXiv) | confirmed |
| C-005 | Guillaud and Mirrahimi, PRX 9, 041053 (2019) | full text (arXiv) | confirmed |
| C-006 | Magesan et al., PRL 106, 180504 (2011) | full text (arXiv) | confirmed |
| C-007 | Direkci et al., arXiv:2608.25959 | full text | confirmed |
| C-008 | Puri et al., PRX 9, 041009 (2019) | full text (arXiv) | confirmed |
| C-009 | Xia et al., Nat. Commun. 17, 1024 (2025) | full text (arXiv) | confirmed |
| C-010 | Schirk et al., PRX Quantum 6, 030315 (2025) | full text (arXiv) | confirmed |
| C-011 | Bylander et al., Nat. Phys. 7, 565 (2011) | full text (arXiv) | confirmed |
| C-012 | Dai et al., PRX 16, 011011 (2026) | full text (arXiv) | confirmed |
| C-013 | Li et al., Nat. Commun. 15, 1681 (2024) | full text (arXiv) | confirmed |
| C-014 | Gertler et al., Nature 590, 243 (2021) | full text (arXiv) | confirmed |

## Appendix C: Limits of this review

- Cited works were read as arXiv versions, and passages were located by text search.
- The checklist-card benchmark sources were not opened and no finding rests on them.
- Raw data and simulation code were not available. The reviewer's simulation is its own implementation of Eqs. (S80)-(S81); the script is not part of this folder.
- Values from figures were read from rendered pages; uncertainties are reading estimates.
- The ancilla simulations of SI VI were not rerun. The GKP values are read from Fig. S14.
- No exhaustive search for prior work was made.
