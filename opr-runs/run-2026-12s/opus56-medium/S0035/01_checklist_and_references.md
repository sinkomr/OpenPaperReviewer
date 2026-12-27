# Checklist and reference triage

## Part A: Checklist

Techniques in the paper: CVD growth, HAADF-STEM, KPFM, scanning photocurrent, current-driven transport, pulsed transport. Ad hoc items were written for avalanche multiplication, junction electrostatics, thyristor switching tests and back-gated 2D transport.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind each statement shown or available, including supplementary material? | C-AVAILABILITY 1, 2 | groups A, F, G |
| P-2 | Do panels presented as separate measurements show different data, with their own settings and processing stated? | C-CONSISTENCY 4; C-PROCESSING 1, 2 | Figs 2a, 2f, 2h, 3a |
| P-3 | Do key quantities carry uncertainties, propagated inputs and calibration? | C-UNCERTAINTY 1-3 | B-01, B-02, A-05 |
| P-4 | Do numbers and figures agree across abstract, text, captions and panels? | C-CONSISTENCY 1-3 | all groups |
| P-5 | Is the number of devices stated, and is it said how examples were chosen? | C-STATISTICS 1, 3 | Figs 1d, 2, 3, 4 |
| P-6 | Is multiplication extracted against a stated reference current, on the named curve, within the range where the empirical formula holds? | ad hoc; benchmark C-001 | C-01, C-02, C-04, F-02 |
| P-7 | Is there a control in which thyristor action should be absent, and are other sources of S-type switching tested? | C-CONTROLS 1, 3; ad hoc, benchmarks C-002, C-003 | C-06, D-06, G-01 |
| P-8 | Is the depletion width taken at the bias where it is used, given 2D electrostatics? | ad hoc; benchmark C-004 | A-05, B-02 |
| P-9 | Are latching, speed and pulsed-current claims backed by time-resolved tests with settings stated? | ad hoc; unverified judgement | D-03 to D-08, F-02, G-03, G-05 |
| P-10 | Is the substrate potential stated, and is the polarity of each domain known under bias? | ad hoc; unverified judgement | A-03, C-06 |
| P-11 | Do conclusions go no further than the results, and are values beyond earlier reports discussed? | C-EVIDENCE 1-4 | group G, C-01 |

Dropped: C-CONTROLS 2 (blinding and randomization) and C-STATISTICS 2 (significance thresholds), because no hypothesis test is used; C-STATISTICS 4 is covered by P-2; C-PROCESSING 3 is covered by P-6.

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 36 | basis of the ln(1-1/M) method; support for the reading of n | p. 5 | matches | none found | high |
| 33 | basis of the growth method | p. 2 | matches | none found | high |
| 37 | one of two supports for why n is large | p. 5 | matches | none found | high |
| 38 | sole support for space-charge-limited conduction | p. 8 | matches | none found | high |
| 34 | support for the built-in potential enabling gating | p. 3 | mismatch: arXiv:2509.24465 is now titled "Dipolar excitonic quantum wires at atomically sharp lateral interfaces" (updated February 2026); the cited title may be that of an earlier version | none found | medium |
| 35 | role of J2 in a thyristor | p. 3 | matches | none found | medium |
| 39-45 | probably sources for a comparison table; not cited in the text | list only | match | none found | medium (45: nearest WSe2 work) |

Background, low priority: 1-32. Records checked and matching, except: 15 and 16 not checked (lookup refused); 28 not checked (no identifier confirmed); 10 (record gives the online year 2023, the issue is 2024) and 17 and 19 (book; no year or a reprint year in the citation) differ only in year. Correction notices exist on 12 and 13; no claim leans on either. Reference 22, cited with Si, GaAs and SiC thyristors, is on an organic thyristor.

**Incomplete or placeholder citations.** References 39-45 appear in the list and nowhere in the main text.

**Relevant work not cited.**

- M. Wang et al., S-type negative differential resistance in semiconducting TMDs, arXiv:1901.07161 (C-002). It reports S-type curves in MoS2, WS2 and WSe2 without a p-n junction, which is the alternative a reader would raise first.
- A. K. Kapoor and H. T. Henderson, IEEE Trans. Electron Devices 28, 275 (1981) (C-003). It describes double-injection diodes with S-type switching like that of a thyristor.
- H. Ilatikhameneh et al., arXiv:1611.08784 (C-004), on depletion widths in 2D junctions.
