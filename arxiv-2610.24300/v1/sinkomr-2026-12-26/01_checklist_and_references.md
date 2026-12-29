# Phase 1: Checklist and reference triage

## Part A: Checklist

All seven core cards apply. Techniques: µmux readout (noise, resonator Q), TES DC characterization and power inference, microwave loading measurement, filter transmission. Ad hoc items were written for the first three and the filter.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available or described well enough to redo? | C-AVAILABILITY | whole paper |
| P-2 | Are uncertainties stated, carried through and calibrated? | C-UNCERTAINTY | Secs. III, IV; Figs. 3-5 |
| P-3 | Is there a null or control measurement, and are alternatives tested? | C-CONTROLS | Figs. 4, 5 |
| P-4 | Are processing steps (baseline, pulse rejection, phase correction) described? | C-PROCESSING | Sec. IV |
| P-5 | Does the evidence match the breadth of each conclusion? | C-EVIDENCE | abstract, Sec. V |
| P-6 | Do values agree across text, captions and figures, and can derived numbers be recomputed? | C-CONSISTENCY | whole paper |
| P-7 | Are numbers of devices, channels and events stated? | C-STATISTICS | Secs. III, IV |
| P-8 | Is the TES power-to-current responsivity valid for the operating point (loop gain, load resistance, DC limit)? | ad hoc; benchmark Watkins thesis, arXiv:2301.08699, Sec. 2.2 | Fig. 5 |
| P-9 | Is the readout noise measured with a stated method, and compared with published µmux values at matching input coupling? | ad hoc; benchmark Dober et al., arXiv:2010.07998 | Sec. III |
| P-10 | Do channel-count projections respect resonator bandwidth and spacing? | ad hoc; benchmarks Szypryt et al., arXiv:2212.12073; Groh et al., arXiv:2507.10929 | Sec. V |
| P-11 | Is filter rejection measured in the impedance environment in which it would be used? | ad hoc; unverified judgement (no benchmark source opened) | Fig. 2 |
| P-12 | Is a noise-penalty estimate made against a stated detector noise spectrum and frequency? | ad hoc; benchmark Anthony-Petersen et al., arXiv:2410.16510 | Sec. V |

## Part B: Reference triage

Record checks were run with `verify_citations.py`. References 10, 14 and 15 carry no identifier in the paper; the DOIs tried for them were the reviewer's guesses and are not evidence of any mismatch.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [2] | source of the resolution number; sensor example | Sec. I | matches | none found | medium |
| [5] | basis of the multiplexer; noise comparison | Secs. II, III | matches | none found | medium |
| [6] | multiplexing factor near 2000 | Sec. I | matches | none found | medium |
| [7] | noise comparison; higher-bandwidth chips | Secs. III, V | matches | none found | high |
| [9] | basis of the chip; optimum probe power | Sec. II | matches | none found | medium |
| [11] | anticipated saturation powers | Sec. II | matches | none found | medium |
| [12] | sole support for the fW-scale leakage estimate; bias chaining | Secs. II, IV | not checked (no identifier for a thesis) | none found | high |
| [14] | Qi requirement | Sec. III | not checked (no identifier given) | none found | medium |
| [16] | pulses from shared absorber; detector used for the 15% estimate | Secs. IV, V | matches | none found | high |
| [18] | noise-reduction options | Sec. V | matches | none found | high |

Background, low priority (records match or not checked; no notices found): [1], [3], [4], [8], [13], [17] match; [10], [15] not checked.

Incomplete or placeholder citations: none.

Relevant work not cited: none that the review can name from a source opened in this run.
