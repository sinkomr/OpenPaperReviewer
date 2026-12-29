# Review of "Long-lived memory effects in the defect bath of superconducting qubits"

| | |
|---|---|
| Paper | arXiv:2608.10087v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification: | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that the resonance voltages of defects seen by a transmon depend on the direction and speed of an electric-field sweep, explains this by a slow two-state charge fluctuator coupled to the defect, and estimates its equilibration time. The observations are well shown: two defects shift with sweep direction while neighbouring features do not, one defect appears twice in one direction, and interleaved sweep rates show the switching becoming more frequent on slower ramps. A time of a few seconds follows. The specific value 5.4 ± 0.3 s is weaker than stated. The three probabilities it is fitted to sum to more than one (1.16 at the slowest rate), and the value scales with defect voltages that the fit does not state and that, as read from the paper's own maps, would give about 3 s.

**In plain language.** A tiny defect near a quantum bit "remembers" for a few seconds which way an applied voltage was last swept. The experiments show this memory clearly. The exact memory time given is less certain than the paper says, because some of the numbers behind it do not add up as described.

## 2. What the paper establishes

- Direction-dependent defect positions that persist for tens of hours, with unshifted neighbouring features as a built-in control (B-01, B-03).
- A second crossing of one defect in one direction, and a threshold-like trace (B-04, C-02).
- Sweep-rate dependence measured with interleaved rates, so drift does not explain it (B-05, C-03).
- A two-state field-polarised fluctuator accounts for these forms of hysteresis (C-01), consistent with joint jumps of two defects (B-07).
- An effective switching time of a few seconds, far longer than the qubit lifetime and reported defect lifetimes (D-02, D-03, D-04).
- A fast mapping method that resolves single sweeps at about millisecond resolution (A-01 to A-04, E-06), with a qualitative implication for correlated noise under field changes (E-05).
- Background statements on phonon rates and earlier attribution of hysteresis (E-03, E-04).

## 3. Main problems

No finding is Critical.

### 3.2 Major

#### I-1: Fitted probabilities and time constant are not consistent as presented (C-04, D-01)

**What is wrong.** Eq. (1) divides down sweeps into three exclusive outcomes, and the dashed curves in Fig. 4d sum to 1.000. The plotted points do not: left, right and both sum to 1.00, 1.02, 1.04, 1.04, 1.10 and 1.16 from the fastest to the slowest rate. At 0.5 V/s they are 0.24, 0.56 and 0.36. Reading left and right as "any appearance" fails too, since "both" (0.36) exceeds left (0.24). Counting left as "left only" and right as "any appearance" would suit panel d but not panel c. The totals are possible in both panels only if the branch the fluctuator starts in is counted as any appearance and the other as that branch only. The caption states no such rule, and the right points would then not match the quantity the dashed right curve shows.

![Fig. 4c and 4d of the paper](figures/fig4cd.png)

*Look at panel d at 1/v = 2 s/V: the three points (0.56, 0.36, 0.24) add to 1.16. From Fig. 4 of Agarwal et al., arXiv:2608.10087v1; cropped to panels c and d, reproduced for comment.*

**The time constant.** The dashed curves fix (Vr - Vl)/tau = 0.153 V/s, where Vr and Vl are the two defect voltages. So tau = 5.4 s needs a separation of 0.83 V. The text's positions (-4.7, -5.4 V) give 4.6 s; positions measured from the raw maps (-4.83, -5.33 V) give 3.3 s. The quoted ±0.3 s does not include this. The fit may have used other voltages, but the paper does not give them.

**What the authors could reply.** The paper calls the model approximate, speaks of "several seconds" and says the ±0.3 s excludes model uncertainty (p. 4). This protects the order of magnitude, not the plotted categories or the value 5.4 s.

**What still holds.** The rise of switching on slower ramps is visible in the raw maps (C-03). Switching on roughly 1 s ramp intervals in a sizeable fraction of slow sweeps implies seconds (about 1 to 5 s from the plotted values), so D-02 stands.

**Would resolve it.** The per-sweep classification (left only, right only, both, neither), the voltages used, and a refit; or a direct hold-at-fixed-voltage measurement.

## 4. Minor and cosmetic points

- E-01: the statement that such long charge relaxation had only been seen in platforms such as single-electron transistors conflicts with qubit-based measurements of fluctuators switching over minutes to hours [C-001, C-002] and with a description of field-sweep hysteresis from slow fluctuators [C-003], all cited by the paper.
- E-02: neither [16] (preprint v1) nor [26] states a 10-100 ms TLS lifetime; [26] reaches about 5 ms. [15] does report more than 50 ms.
- B-02, B-06: hysteresis is shown for two defects, and the reappearance and rate dependence for one.
- C-05: Vsym has no uncertainty and depends on the unstated fit voltages.
- E-07: the stabilization and error-correction use is an outlook, not tested.
- Unflagged details: Fig. 1b,c appear to be the 10 V/s record but are not labelled (A-04); temperature is not given; no data or code statement.

## 6. References

[22], [30], [5], [15], [24] and [11] support their uses, read as preprints. [25] supports the single-electron-transistor observation but not the "only" in the sentence. [26] does not reach the 10-100 ms range. [16] (v1, the only version listed) states no such value.

## 7. Methods

Sound: interleaved sweep rates; up and down ramps in every cycle; unshifted features as controls; raw maps shown. Gaps: sweep classification rule, fit inputs and uncertainty budget, temperature, offset calibration, data and code, single device and run.

## 8. What would settle the open questions

1. Release the per-sweep classification and fit inputs, then refit (resolves both Major findings).
2. Ramp to a voltage near Vsym, hold, and record switching times directly at several voltages.
3. Temperature dependence, to separate tunnelling from thermal activation.
4. Counts for all resolved resonances, and a second cooldown or device.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: direction-dependent response shows memory | established |
| B-04: one defect crosses twice in one direction | established |
| C-01: charge fluctuators can explain the observations | established |
| C-03: sweep-rate dependence in down sweeps | established |
| D-02: memory times of order seconds | established |
| E-06: method maps bath dynamics | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Qubit frequency insensitive to the gate field | 1 | Supported | none | Medium |
| A-02 | Millisecond time resolution | 1 | Supported | none | Medium |
| A-03 | 64-shot averages resolve strong defects | 1 | Supported | none | High |
| A-04 | Background step does not affect the comparison | 1 | Supported | none | High |
| B-01 | Sweep-direction differences show memory | 2 | Supported | none | High |
| B-02 | All strongly coupled TLS show history dependence | 2 | Partially Supported | Minor | High |
| B-03 | Hysteresis persists for hours | 1 | Supported | none | High |
| B-04 | Same TLS crosses twice in one direction | 2 | Supported | none | Medium |
| B-05 | Probabilistic switching depends on sweep rate | 2 | Supported | none | Medium |
| B-06 | Similar behaviour in TLS-2 and others | 2 | Partially Supported | Minor | High |
| B-07 | Joint jumps of TLS-1 and TLS-2 | 1 | Supported | none | Medium |
| C-01 | Charge-fluctuator model explains the observations | 2 | Supported | none | Medium |
| C-02 | Sharp threshold in Fig. 3b | 2 | Supported | none | Medium |
| C-03 | Sweep-rate dependence in one direction only | 2 | Supported | none | High |
| C-04 | Plotted left, right and both probabilities | 2 | Contradicted | Major | High |
| C-05 | Symmetry point near -4.6 V | 2 | Partially Supported | Minor | Medium |
| D-01 | Equilibration time 5.4 ± 0.3 s | 2 | Partially Supported | Major | High |
| D-02 | Memory timescales of order seconds | 2 | Supported | none | Medium |
| D-03 | Far longer than qubit and resonant TLS coherence | 1 | Supported | none | High |
| D-04 | Far beyond individual TLS lifetimes | 2 | Supported | none | Medium |
| E-01 | Long charge relaxation only seen elsewhere before | 2 | Contradicted | Minor | Medium |
| E-02 | Typical TLS timescales and the 10-100 ms works | 1 | Partially Supported | Minor | Medium |
| E-03 | TLS-phonon rates in the kHz range | 1 | Supported | none | High |
| E-04 | Hysteresis previously attributed to slow fluctuators | 1 | Supported | none | High |
| E-05 | Memory can introduce correlated noise | 2 | Supported | none | Medium |
| E-06 | Method maps bath dynamics in detail | 2 | Supported | none | Medium |
| E-07 | Use for stabilization and error correction | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Meißner, S. M. et al., Probing individual tunneling fluctuators with coherently controlled tunneling systems, Phys. Rev. B 97, 180505 (2018) | full_text | confirmed |
| C-002 | Klimov, P. V. et al., Fluctuations of Energy-Relaxation Times in Superconducting Qubits, Phys. Rev. Lett. 121, 090502 (2018) | full_text | confirmed |
| C-003 | Lisenfeld, J. et al., Enhancing the coherence of superconducting quantum bits with electric fields, npj Quantum Inf. 9, 8 (2023) | full_text | confirmed |
| C-004 | Pourkabirian, A. et al., Nonequilibrium Probing of Two-Level Charge Fluctuators Using the Step Response of a Single-Electron Transistor, Phys. Rev. Lett. 113, 256801 (2014) | full_text | confirmed |
| C-005 | Chen, M. et al., Phonon engineering of atomic-scale defects in superconducting quantum circuits, Sci. Adv. 10, eado6240 (2024) | full_text | confirmed |
| C-006 | Gosling, N. et al., Probing the memory of a superconducting qubit environment, arXiv:2603.11889 (2026) | full_text | confirmed |
| C-007 | Spiecker, M. et al., Two-level system hyperpolarization using a quantum Szilard engine, Nat. Phys. 19, 1320 (2023) | full_text | confirmed |
| C-008 | Faoro, L. and Ioffe, L. B., Interacting tunneling model for two-level systems in amorphous materials and its predictions for their dephasing and noise in superconducting microresonators, Phys. Rev. B 91, 014201 (2015) | full_text | confirmed |
| C-009 | Berritta, F. et al., Real-time adaptive tracking of fluctuating relaxation rates in superconducting qubits, arXiv:2506.09576 (2025); cited in the paper as Phys. Rev. X 16, 011025 (2026) | full_text | confirmed |

## Appendix C: Limits of this review

- [22], [25], [30], [5], [15], [24], [11] and [16] were read as arXiv preprints; published versions were not opened. [26] was read in part (PubMed Central main text through the lifetime results) and as arXiv v1.
- [17]-[21], [27]-[29], [31]-[33] and other background references were checked as records only and no verdict relies on their content.
- No data or code is available. Figure values were taken from the PDF's vector and raster content; the row classification in Topic 2 of the methods is a rough check, not a reanalysis.
- No search was made for earlier reviews of this paper or for information about its authors.
