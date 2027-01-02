# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards applied: C-AVAILABILITY, C-CONSISTENCY, C-CONTROLS, C-EVIDENCE, C-PROCESSING, C-STATISTICS, C-UNCERTAINTY. No user concerns. Dropped: C-CONTROLS item on blinding and randomization (not applicable to single-device transport), C-PROCESSING image items.

Techniques that carry the headline: anomalous Hall transport, and anomalous Hall field-sensor noise measurement. Ad hoc items were written for both. NV stray-field thermometry of TC is secondary and has no ad hoc items.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and is it said where? | C-AVAILABILITY | p. 8 |
| P-2 | Is the analysis (model bands, sensitivity, detectability) described enough to repeat? | C-AVAILABILITY, C-PROCESSING | Figs. 3, 4; p. 8 |
| P-3 | Are samples and values the same in abstract, text, captions and figures? | C-CONSISTENCY | all |
| P-4 | Do derived numbers follow from the quoted inputs? | C-CONSISTENCY | Fig. 3e, 4b,c |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1, 3, 4 |
| P-6 | Is there a control in which the claimed effect should be absent (a low-angle sensor; a pristine flake of equal thickness)? | C-CONTROLS | Figs. 3e, 4 |
| P-7 | Is each ordinary alternative for a headline interpretation tested by measurement? | C-CONTROLS | Figs. 3e, 4 |
| P-8 | Do headline claims have independent support, and are conclusions no stronger than results? | C-EVIDENCE | abstract, p. 6 |
| P-9 | Does any value exceed established limits or prior records, and is that acknowledged accurately? | C-EVIDENCE | Figs. 3f, 4a,c |
| P-10 | Are the number of devices and the unit of replication stated? | C-STATISTICS | Figs. 3, 4 |
| P-11 | Is the scatter consistent with the method, and are calculated curves marked? | C-STATISTICS | Figs. 3e inset, 3c,d |
| P-12 | Does each quantity carry an uncertainty with its origin, including geometry? | C-UNCERTAINTY | Figs. 3, 4 |
| P-13 | Is the agreement of tanθ with ρxxσAH a test, or an identity of how σAH is computed? | ad hoc (AHE transport); benchmark: none needed, a matter of algebra (tensor inversion) | Fig. 3e inset |
| P-14 | Is the intrinsic/extrinsic separation done with a stated scaling analysis within its range of validity? | ad hoc (AHE transport); benchmark: Tian, Ye, Jin, PRL 103, 087206 (2009) | p. 5 |
| P-15 | Are thickness, doping level and geometry given for each device compared? | ad hoc (AHE transport); unverified judgement | Figs. 3d,e |
| P-16 | Are sensor figures given with temperature, bias field, linear range and stability? | ad hoc (AH sensors); benchmark: Wang, Zhang, Xiao, PRApplied 13, 064009 (2020) | Fig. 4 |
| P-17 | Are comparisons with other sensors made at comparable conditions and against the best reported? | ad hoc (AH sensors); benchmark: X. Liu et al., AIP Adv. 14, 105210 (2024) | Fig. 4c |

## Part B: Reference triage

Record check: all 41 references with DOIs (DOIs taken from the publisher's Crossref reference list) matched Crossref records with `verify_citations.py`. Notices: corrections on [10] (doi:10.1038/s41467-020-18687-z) and [31] (doi:10.1038/s41467-018-06643-x); no retraction or expression of concern found.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [6] | source of tanθ for CoFeB and FePt; sensor comparison | p. 2 | matches | medium |
| [7] | sensor comparison | p. 2 | matches | medium |
| [9] | pristine Co3Sn2S2 values; comparison | pp. 2, 4, Fig. 3f | matches | high |
| [14] | Fe-doping basis; case III | pp. 2, 5 | matches | high |
| [15] | Sb-doped data in Fig. 3d inset | p. 5 | matches | high |
| [16] | TYJ scaling | pp. 2-5 | matches | high |
| [22] | σAH ∝ σxx^1.6 hopping law of the model | p. 3 | matches | high |
| [31] | intrinsic σAH of Co3Sn2S2 | p. 5 | matches (correction) | medium |
| [32], [33] | σAH independent of T below 90 K | p. 5 | matches | medium |
| [34], [35] | electron-magnon fit agreement | p. 5 | matches | medium |
| [19] | prior proposal to raise tanθ by extrapolation | p. 3 | matches | medium |

Background, low priority (records match): [1], [2], [3], [4], [5], [8], [10] (correction), [11], [12], [13], [17], [18], [20], [21], [23], [24], [25], [26], [27], [28], [29], [30], [36], [37], [38], [39], [40], [41].

Placeholders: none found. Missing work a reader would expect: a 2024 room-temperature anomalous Hall sensor with 4.6 nT/Hz^0.5 at 1 Hz (X. Liu et al., AIP Adv. 14, 105210), relevant to the sensor comparison. The published journal version lists two more references (on Fe-Pt and CoFeB sensor noise) that arXiv v1 does not.
