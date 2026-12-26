# Phase 1: Checklist and reference triage

## A. Checklist
| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code for the main results available? | C-AVAILABILITY | whole paper |
| P-2 | Do measured values carry uncertainties and calibration? | C-UNCERTAINTY | Tables 2, 4; Sec. 5 |
| P-3 | Is there a null or control in which each effect should vanish? | C-CONTROLS | Sec. 5.1-5.3 |
| P-4 | Are ordinary alternatives tested for each headline interpretation? | C-CONTROLS | Sec. 5.2 |
| P-5 | Are processing steps (PCA, Welch, medians) described and robust? | C-PROCESSING | Figs. 6, 8, 9 |
| P-6 | Does the evidence match the strength of the conclusion? | C-EVIDENCE | abstract, Sec. 6 |
| P-7 | Do values and statements agree across text, tables and figures, and recompute? | C-CONSISTENCY | whole paper |
| P-8 | Are sample sizes, exclusions and scatter stated? | C-STATISTICS | Sec. 5 |
| P-9 | Is on/off-resonance noise compared as absolute noise power or in frequency/dissipation quadratures, so that carrier suppression on resonance does not bias it? | ad hoc (noise measurement); benchmark Sinclair et al. 2024, arXiv:2406.14892 | Sec. 5.2 |
| P-10 | Is the FFT-bin response (leakage, scalloping) quantified for tones at arbitrary offsets, including pairs that alias onto each other? | ad hoc (channelizer); benchmark Price 2016 (v2 2018), arXiv:1607.03579 | Sec. 3.3 |
| P-11 | Is crosstalk measured at the offsets and tone densities where the channelizer response predicts the worst case? | ad hoc (channelizer); benchmark Price 2016 (v2 2018); own derivation | Sec. 5.3 |
| P-12 | Does the loopback comparison have a configuration able to reveal the artefact it is meant to exclude? | ad hoc (loopback); own judgement, unverified | Sec. 5.1 |
| P-13 | Are capacity figures demonstrated at the stated tone count? | ad hoc (FPGA readout); own judgement, unverified | Sec. 4 |

Techniques with ad hoc items: digital channelizer, KID noise measurement, loopback testing, FPGA capacity. None for the synthesis filter bank design itself, which is carried from earlier work. No core card was dropped; randomization and blinding (C-CONTROLS 2) do not apply.

## B. Reference triage
| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 18 Sinclair 2024, detector-noise-limited | basis of the on/off method; comparison; linewidth | Sec. 5.2, 5.3 | matches (arXiv:2406.14892, found by search; not in the reference list) | none seen on arXiv copy | high |
| 4 Xie 2024, OC-PSB | basis of the transmitter | Sec. 1, 3.1 | matches (arXiv:2502.00231) | none seen | high |
| 3 Sinclair 2022, Gen1 | baseline; channelizer design | throughout | matches (arXiv:2208.07465) | none seen | medium |
| 17 Sinclair, 10 mW/pixel | source of Gen1 power figure | Sec. 4 | mismatch: identifier arXiv:2510.06491 belongs to ref 19; the work is arXiv:2305.00928 | none seen | medium |
| 19 Patel 2025 | procedures; phase-noise method contrast | Sec. 2, 5.2 | matches (arXiv:2510.06491) | none seen | medium |
| 2 Vaskuri 2025 | linewidth ~10 kHz; KID background | Sec. 1, 5.2, 5.3 | not checked (no identifier in the list) | not checked | medium |
| 5 Xie thesis 2024 | one tone per channel | Sec. 3 | not checked | not checked | low |

Background, low priority, not checked (no DOI or arXiv identifier in the list): 1, 6-16. Refs. 12, 14, 15, 16 are stated as "submitted for publication".

Incomplete or placeholder citations: none. Ref. 14-16 give authors as "et al." only. Uncited relevant work: none that the review relies on beyond Price 2016 (v2 2018) (channelizer scalloping and leakage), a tutorial a reader might expect in Sec. 3.3.
