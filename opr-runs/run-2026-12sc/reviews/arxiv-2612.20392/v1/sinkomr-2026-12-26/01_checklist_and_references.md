# Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: digital frequency-multiplexed heterodyne readout; MKID resonator characterization and optical response. Ad hoc items written for both.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do quantities carry uncertainties and calibration (phase, amplitude, laser power)? | C-UNCERTAINTY | Secs. III, IV |
| P-3 | Is there a control where the effect should be absent (off-resonance tone, laser off or blocked, unused channel)? | C-CONTROLS | Sec. IV |
| P-4 | Are the alternatives to each interpretation tested (heating, crosstalk)? | C-CONTROLS | Sec. IV |
| P-5 | Are processing steps (notch filters, phase rotation, normalisation) described and their effect shown? | C-PROCESSING | Sec. III-D, Fig. 8 |
| P-6 | Is each conclusion no stronger than a result shown? | C-EVIDENCE | Abstract, Sec. V |
| P-7 | Are the same samples and values used throughout, and do figures show what the text says? | C-CONSISTENCY | whole paper |
| P-8 | Can derived numbers be recomputed? | C-CONSISTENCY | Secs. III, IV |
| P-9 | Is the number of pixels, acquisitions and pulses behind each result stated? | C-STATISTICS | Sec. IV |
| P-10 | Is the readout noise spectrum measured and compared with the chain or with another readout? Benchmark: van Rantwijk et al. 2016 [C-007] | ad hoc | Fig. 8 |
| P-11 | Is the I/Q image sideband level shown? Benchmark: Fruitwala et al. 2020 [C-005] | ad hoc | Sec. III-C |
| P-12 | Is channel-to-channel crosstalk measured? Unverified judgement | ad hoc | Sec. IV-C |
| P-13 | Are resonator f0, Qr, Qc, Qi fitted for the array? Benchmark for the quantities: Noguchi et al. 2017 [C-001] | ad hoc | Figs. 3, 6, 7 |
| P-14 | Is operation shown at the channel count and bandwidth claimed (16 tones, 15 pixels)? Unverified judgement | ad hoc | Secs. III, IV |

C-EVIDENCE item 1 (tier-3 claims) and item 4 (values beyond limits) have no target: there is no tier-3 claim.

## Part B: Reference triage

Record checks by verify_citations.py (DOI).

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [9] | one of several supports: custom hardware and cost | p. 1 | matches | none found | medium |
| [11] | same | p. 1 | matches | none found | medium |
| [12] | same | p. 1 | matches | none found | medium |
| [15] | platform specification and characterization | p. 3 | matches | none found | medium |
| [16] | platform characterization (thesis) | p. 3 | not checked | not checked | low |

Background, low priority: [1]-[8], [10], [13], [14], [17]. Records [1], [4]-[7], [10] match (for [10] the script did not match the title string automatically because the record holds markup; authors and year agree). [2], [3], [8] (theses), [13], [14] (web pages) and [17] (book) have no DOI or arXiv identifier and were not checked.

Incomplete or placeholder citations: none. Numbering and list agree.

Relevant work not cited:
- Tomita et al., J. Low Temp. Phys. 184, 443 (2016) [C-003], whose title describes a Red Pitaya readout for kinetic inductance detectors. A reader would expect it for a paper on the same platform. Only the record was reached.
- Yamada et al., J. Low Temp. Phys. (2018) [C-004]: reports 15 resonators read simultaneously with a commercial FPGA board.
