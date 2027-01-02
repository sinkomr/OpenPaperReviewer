# Review of "Demountable microwave links between multiqubit superconducting processors"

| | |
|---|---|
| Paper | arXiv:2612.38188v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-25 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports push-on-connector cable links between two 60-qubit chips, characterises one of them (bus lifetime 140 ns), and compares three ways of passing an excitation through it. The link, its spectrum, its bus lifetime, the ordering of hybrid over double-swap transfer and the three-state description of the maps are shown. The main weakness is the explanation of the detuned protocol's gain (78.8% against 73.5%). Lower bus population is needed for it, but in the paper's own model it is not enough: with bus loss and qubit relaxation alone the gain is at most about 3%, and with any fixed qubit dephasing tried there is none. The fit matches the data because a separate dephasing rate is fitted at each detuning; these rates are not reported and, on the reviewer's reconstruction, change about sevenfold. The gain has no uncertainties, the cause of the loss is not isolated, and no cable was shown to work after reconnection.

**In plain language.** Two quantum chips were joined by cables that can be unplugged. Signals sent through one cable lose a good part of their strength. Tuning the qubits away from the cable's resonance helped a little in some cases, but the paper gives only part of the reason why. Nobody unplugged and replugged the cable to check it still works the same.

## 2. What the paper establishes

- A 52.5 cm Al cable with push-on normal-metal joints links one qubit on each of two 60-qubit chips and carries an excitation (A-01).
- The cable behaves as a multimode bus with about 213 MHz spacing (B-01), tunable coupling (B-02), a valid single-mode treatment (B-03), and T1 = 140 ns, T2* = 235 ns (B-04), shorter than an earlier NbTi link (B-05) and far shorter than the qubit T1 (B-07). The fits are shown with uncertainties and a fit-window check.
- Hybrid transfer reached about 66% against 53% for the double swap as implemented (C-01, C-02), and detuning produces a V-shaped transfer band with longer transfer times (C-04).
- A three-state model with a dephasing rate fitted at each detuning reproduces the main features of the maps (D-01). The fitted rates are not reported.
- The analytic results for the idealised three-state system are correct: bus population (C-07), phase-matching condition (D-04), and the relaxation-only boundary and onset, which this review reproduced (D-05).
- The prior-work statements checked are accurate (A-04, A-05).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Reduced bus participation explains only part of the detuning gain (C-06, D-02)

The text and abstract present a trade-off between less bus loss and more qubit relaxation. The reviewer integrated Eq. (2) with the SM S3 values (geff/2π = 5.913 MHz, T1,bus = 140 ns, qubit T1 = 8.9 μs, offset 0.032):

| Qubit dephasing held fixed | Max P_R at 0 MHz | Max P_R at +24 MHz |
|---|---|---|
| Tphi = 183.5 ns (paper's resonance fit) | 0.75 | 0.45 |
| Tphi = 953 ns (before offset) | 0.83 | 0.72 |
| none (before offset) | 0.86 | 0.87 |
| Measured (Fig. 3d) | 0.735 | 0.788 |

Without dephasing the best detuned value over all detunings is 1.03 times the resonant one, against a measured 1.07. Reproducing Fig. 3d needs Tphi near 0.18 μs at resonance, 1.2-1.3 μs at +18 to +27 MHz and 0.21-0.28 μs at -24 and -36 MHz. The lower bus loss is still a necessary part: with the bus made lossless and the fitted dephasing kept, the change from resonance to +24 MHz is -0.013 instead of +0.029. So the gain needs both, and the paper names only one. The model is symmetric in the sign of detuning; the data are not. A natural candidate, not tested here or in the paper, is that positive detuning moves the flux-tunable qubits toward a less flux-sensitive operating point (Qa idles at 4.313 GHz, above the 4.129 GHz bus) [C-009]. Resolving it needs T1 and T2 of both qubits against frequency, used in the model without per-detuning fitting. The model's description of the competition between bus loss and relaxation holds for the relaxation-only case (Fig. 4).

![Maximum receiver population against detuning](figures/fig3d.png)

*Points above the dotted resonant value occur only at positive detuning; neighbouring points scatter widely. From Fig. 3(d) of Hu et al., arXiv:2612.38188v1; cropped.*

#### I-2: The size and generality of the detuning gain are weakly shown (C-05)

Only some positive detunings beat resonance; all negative ones are worse, which the abstract does not say. There are no uncertainties or repeats, and neighbouring detunings differ by up to about 0.15. The resonant maximum was 66% in one scan and 73.5% in another; the SM notes the different sampling and compares only within each scan, but gives no scatter within a scan. Interleaved repeats with fine time steps would settle it.

#### I-3: The joints' loss penalty and the protocol guidance are not isolated or grounded for this device (E-02)

The total loss of the link is measured, not the share due to the joints. The Fig. 4 phase diagram has no dephasing; with constant Tphi values tried up to 3 μs the reviewer finds no detuned gain, so it does not by itself guide protocol choice on this device. The measured comparison of protocols stands.

#### I-4: The loss is not traced to the normal-metal joints (A-03)

The body says "possibly"; the abstract and summary do not. PCB and epoxy dielectric loss, wire bonds and the cable are not excluded. A joint-material comparison or a loss budget would decide it.

#### I-5: Demountability is not tested (E-01)

No disconnect and reconnect is reported, and data exist for one channel and excitation population only. An earlier detachable link, while calling its mount reliable, reported a wide parameter spread across 13 mounting cycles [C-003], so this matters.

## 4. Minor and cosmetic points

- A-02: hand reconnection is plausible from the design but not shown.
- B-06: the "similar" one-pass loss in Ref. [7] is not identifiable; the preprint lists 2.5%, 4.0%, 13% and 23% [C-007], against 1.6% here.
- B-08: bus relaxation dominates the excitation dissipated, but in the paper's fit at resonance removing qubit dephasing recovers 0.14 of receiver population and removing bus loss 0.12, so "dominates the transfer loss" needs that qualification.
- C-03: the "shorter gate" argument assumes matched couplings; the double swap as run (12.1/3.9 MHz, about 96 ns) was about as long as the hybrid gate.
- D-01: report the fitted dephasing rate at each detuning.
- D-03: the Lorentzian width of the unrecovered population is only a loose test of bus population.
- D-06: the device's relaxation rates lie in the relaxation-only gain region, as the paper says; with its measured dephasing the model predicts no gain.
- E-03: the data statement still reads "[repository name] at [DOI]".
- SM S2.2: the sentence on the bus population being "inferred from a fit to the data in Ref. [16]" appears misplaced.

## 6. References

Refs [9], [11], [14], [16] and [23] support their use [C-004, C-003, C-008, C-002, C-006]. Ref [7] supports the loss comparison only in part [C-007]. Preprint versions were read for [7], [9], [11], [12], [14] and [16]; the journal versions were not opened. All reference records with identifiers that were looked up matched. The checklist benchmark JCGM 100:2008 [C-011] could not be opened; the statement resting on it (Methods: uncertainties and readout correction are standard practice) is unverified.

## 7. Methods

Spectroscopy, coupling calibration and bus-lifetime fits are carefully described and sound. The model equations agree with a direct integration of the master equation. Gaps: no readout correction or uncertainties on transfer populations, a fitted, unreported rate per detuning, a phase diagram without dephasing, no remount or joint-material control, and no accessible data.

## 8. What would settle the open questions

1. **(Most decisive)** Measure T1 and T2 of both qubits at each operating frequency and model the maps without per-detuning fitting.
2. **(Most decisive)** Report the fitted gamma_phi(Delta) and repeat interleaved resonant and ±18/24 MHz transfers with uncertainties.
3. Disconnect and reconnect cables over several cooldowns, reporting T1,bus and transfer each time.
4. Compare normal-metal and superconducting joints.
5. Deposit the data and code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: links built | established |
| A-03: normal metal makes the channel lossy | established in part |
| C-05: detuning raises maximum transfer | established in part |
| C-06: gain arises from less bus participation | established in part |
| D-01: model reproduces maps | established |
| D-02: model explains the competition | established in part |
| D-05: relaxation-only boundary and onset | established |
| E-01: feasibility of demountable connectivity | established in part |
| E-02: loss penalty and protocol guidance | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Links built | 2 | Supported | none | Medium |
| A-02 | Each cable reconnectable by hand | 2 | Partially Supported | Minor | Medium |
| A-03 | Normal metal makes the channel lossy | 2 | Partially Supported | Major | Medium |
| A-04 | Multiqubit demountable links not previously shown | 2 | Supported | none | Low |
| A-05 | Prior demountable benchmarks | 1 | Supported | none | High |
| B-01 | Multimode spectrum | 1 | Supported | none | Medium |
| B-02 | Tunable coupling | 1 | Supported | none | Medium |
| B-03 | Single-mode approximation | 1 | Supported | none | Medium |
| B-04 | Bus lifetime and decoherence | 1 | Supported | none | High |
| B-05 | Shorter than Zhong et al. | 1 | Supported | none | High |
| B-06 | One-pass loss similar to Ref. 7 | 1 | Partially Supported | Minor | Medium |
| B-07 | Bus relaxes tens of times faster | 1 | Supported | none | High |
| B-08 | Bus relaxation dominates transfer loss | 2 | Partially Supported | Minor | High |
| C-01 | Double-swap efficiency | 1 | Supported | none | Medium |
| C-02 | Hybrid beats double swap | 2 | Supported | none | Medium |
| C-03 | Why hybrid wins | 1 | Partially Supported | Minor | Medium |
| C-04 | V-shaped band, longer gate | 1 | Supported | none | High |
| C-05 | Detuning raises the maximum | 2 | Partially Supported | Major | Medium |
| C-06 | Gain arises from less bus participation | 2 | Partially Supported | Major | Medium |
| C-07 | Cycle-averaged bus population | 1 | Supported | none | High |
| D-01 | Model reproduces maps | 2 | Supported | none | Medium |
| D-02 | Model explains the competition | 2 | Partially Supported | Major | High |
| D-03 | Lorentzian in the unrecovered population | 1 | Partially Supported | Minor | Medium |
| D-04 | Phase-matched gate and odd r | 1 | Supported | none | High |
| D-05 | Relaxation-only gain boundary and onset | 1 | Supported | none | High |
| D-06 | Device lies in the gain region | 2 | Partially Supported | Minor | High |
| E-01 | Feasibility of demountable connectivity | 2 | Partially Supported | Major | Medium |
| E-02 | Loss penalty and protocol guidance | 2 | Partially Supported | Major | Medium |
| E-03 | Data openly available | 1 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Niu et al., Nat. Electron. 6, 235 (2023), arXiv:2302.02751, https://arxiv.org/abs/2302.02751. "we report low-loss interconnects based on pure aluminium coaxial cables" | full_text (preprint) | confirmed |
| C-002 | Burkhart et al., PRX Quantum 2, 030321 (2021), arXiv:2004.06168 | full_text (preprint) | confirmed |
| C-003 | Mollenhauer et al., Nat. Electron. 8, 610 (2025), arXiv:2407.16743 | full_text (preprint) | confirmed |
| C-004 | Zhong et al., Nature 590, 571 (2021), arXiv:2011.13108 | full_text (preprint) | confirmed |
| C-005 | Huang et al., arXiv:2512.24926, https://arxiv.org/abs/2512.24926. "two modules connected by a 13.5 cm aluminum coaxial cable" | full_text | confirmed |
| C-006 | Sundaresan et al., arXiv:2610.29986 | full_text | confirmed |
| C-007 | Kurpiers et al., Nature 558, 264 (2018), arXiv:1712.08593 | full_text (preprint) | confirmed |
| C-008 | Wang and Clerk, New J. Phys. 14, 105010 (2012), arXiv:1205.5284 | full_text (preprint) | confirmed |
| C-009 | Hutchings et al., Tunable superconducting qubits with flux-independent coherence, arXiv:1702.02253, https://arxiv.org/abs/1702.02253. "For any flux-tunable qubit, this flux noise leads to significant dephasing whenever the qubit is biased at a point with a large gradient of the qubit energy with respect to flux." | full_text (preprint) | confirmed |
| C-010 | Wilkinson et al., Sci. Data 3, 160018 (2016), doi:10.1038/sdata.2016.18 (checklist benchmark) | full_text | confirmed |
| C-011 | JCGM 100:2008, doi:10.59161/JCGM100-2008E (checklist benchmark) | metadata | unverified |

The other benchmark sources named on the core checklist cards were not opened; no verdict rests on them.

## Appendix C: Limits of this review

- Raw data and fit code are not available, so fitted values, readout treatment and the per-detuning dephasing rates could not be checked.
- The reviewer's simulations use ideal square pulses, equal qubit parameters and the SM S3 values; they do not include pulse edges or multimode effects.
- Values read from figures carry about ±0.01 to ±0.02.
- Journal versions of several references were not reachable; preprints were read.
- The search for prior multiqubit demountable links was limited.
- JCGM 100:2008 [C-011] could not be opened (its host was not reachable), so citation verification is partial. No verdict or severity rests on it.
