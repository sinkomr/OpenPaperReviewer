# 01 Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: SNAIL Josephson TWPAs; cryogenic noise calibration (heated load, Y-factor, SNR improvement); gain and compression measurement. Ad hoc items are written for these.

| # | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis code available or described well enough to repeat? | C-AVAILABILITY | whole paper |
| P-2 | Does each quoted quantity carry an uncertainty, propagated and explained? | C-UNCERTAINTY | Figs. 2–3 |
| P-3 | Is absolute power at the device and the noise calibration described? | C-UNCERTAINTY | p. 6, Figs. 2c, 3a |
| P-4 | Is there a comparison in which the claimed benefit of cascading can be seen (single long or short TWPA under the same conditions)? | C-CONTROLS | Results |
| P-5 | Are alternative explanations (compression, residual pumps, TLS) tested? | C-CONTROLS | p. 7–9 |
| P-6 | Are processing steps (averaging, smoothing, formulas) stated? | C-PROCESSING | Figs. 2, 3 |
| P-7 | Do abstract and conclusion match specific results in scope and strength? | C-EVIDENCE | p. 1, 11 |
| P-8 | Does any value lie beyond established limits or far beyond others, without comment? | C-EVIDENCE | p. 3 |
| P-9 | Do values agree between sections and figures, and can derived numbers be recomputed? | C-CONSISTENCY | whole paper |
| P-10 | How many devices and cooldowns do the results rest on? | C-STATISTICS | whole paper |
| P-11 | Is the insertion loss of the unpumped first-stage TWPA accounted for in the SNR-improvement noise? (benchmarks: Simbierowicz et al. 2021, doi:10.1063/5.0028951; Malnou et al. 2024, doi:10.1063/5.0193591) | ad hoc | Eq. 2, Fig. 3 |
| P-12 | Is the idler input of each stage accounted for in filtering and noise? (Malnou et al. 2024) | ad hoc | p. 4, 11 |
| P-13 | Is the noise reference plane the input of the whole amplifier under test? (Simbierowicz et al. 2021) | ad hoc | p. 6 |
| P-14 | Is compression quoted with an input-referred calibration and consistent with the level at each stage input? (Le Gal et al. 2025, doi:10.1103/tq8k-m3dr) | ad hoc | p. 3, 8 |

Dropped: blinding and randomisation (C-CONTROLS 2), not applicable to an instrument characterisation.

## Part B: Reference triage

All records with a DOI were checked with `verify_citations.py` (40 entries): 39 match; [14] is flagged only for how the first author's name "Byeong Ho Eom" is split. [20] carries a correction notice (doi:10.1103/yg71-j2dn); it is cited only in a background list. No retraction was reported for any record.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [8] | prior work on the same type of device; gain ripple value; performance | p. 2, 7, 11 | matches | none | high |
| [12] | benchmark for compression and "best" performance | p. 3 | matches | none | high |
| [29] | benchmark for compression range and "best" performance | p. 3 | matches | none | high |
| [7] | sole support: shorter arrays add less noise | p. 2 | matches | none | medium |
| [32] | filtering the idler input of the second stage | p. 4 | matches | none | medium |
| [43] | basis of Eq. (2) | p. 9 | matches | none | medium |
| [36] | noise source method | p. 6 | matches | none | medium |
| [40] | comparison: gain rise with probe power | p. 8 | matches | none | medium |
| [25] | propagation loss in Josephson metamaterials | p. 2 | matches | none | low |
| [26] | "superior performance" of the short array | p. 2 | placeholder "TBD" | not checked | medium (cannot be opened) |

Background, low priority (record matches unless noted): [1]–[6], [9]–[11], [13]–[23] ([14] name split, [20] correction), [27], [30], [31], [33]–[35], [38], [39], [41], [42], [44]. No identifier, not checked: [24] (US patent), [37] (textbook).

Incomplete citations: [26], [28], [45] are listed as "TBD, 2026" with "et al."; [26] carries a performance claim.

Relevant uncited work: none named. The key comparison, the compression point and noise of the single 1632-SNAIL device, is in the cited [8].
