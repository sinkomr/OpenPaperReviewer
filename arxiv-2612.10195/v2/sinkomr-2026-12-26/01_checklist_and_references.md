# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: gate-tunable reflectance spectroscopy (second-derivative analysis); helicity-resolved magneto-reflectance; exciton-model correction and extrapolation of binding energies. Ad hoc items were written for all three.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available or described well enough to redo? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry uncertainties that include calibration, correction and model terms? | C-UNCERTAINTY | Fig. 4, abstract |
| P-3 | Are field, density and energy calibrations described? | C-UNCERTAINTY | Figs. 2-4 |
| P-4 | Is each effect absent where it should be (n = 0; reversed B)? | C-CONTROLS | Figs. 2, 3 |
| P-5 | Are ordinary alternatives for each headline interpretation tested? | C-CONTROLS | pp. 4-7 |
| P-6 | Are processing steps stated and are features visible without them? | C-PROCESSING | Figs. 2, 3 |
| P-7 | Does the evidence match the size of the "tenfold" claim? | C-EVIDENCE | title, abstract |
| P-8 | Do abstract and conclusion match specific results? | C-EVIDENCE | abstract, conclusion |
| P-9 | Do values agree between text, figures and captions? | C-CONSISTENCY | whole paper |
| P-10 | Is the number of devices stated and replication shown? | C-STATISTICS | p. 3 |
| P-11 | Are fitted uncertainties and scatter consistent with the measurement? | C-STATISTICS | Fig. 4 |
| P-12 | Are resonance energies obtained by line-shape fits rather than read from second derivatives? Benchmark: the dispersive-Lorentzian fitting described in Gim et al., arXiv:2611.41021 (C-004). | ad hoc (reflectance) | Figs. 2, 4 |
| P-13 | Is the trion binding referred to the lowest dissociation channel? Benchmark: unverified judgement (energy conservation). | ad hoc (trion energetics) | p. 6 |
| P-14 | Is the trion fine structure consistent with known electron-hole exchange in MoS₂ trions? Benchmark: Klein et al., arXiv:2109.06281 (C-010). | ad hoc (magneto-optics) | pp. 4-5 |
| P-15 | Is the helicity contrast consistent with the stated valley polarization? Benchmark: unverified judgement. | ad hoc (magneto-optics) | Fig. 3 |

Dropped: the blinding part of C-CONTROLS and the duplication test of C-CONSISTENCY beyond Figs. 2 and 3 (no repeated panels are presented as independent).

## Part B: Reference triage

Record checks were run with verify_citations.py on 2026-12-26 (identifiers supplied by the reviewer where the paper prints none). No correction or retraction notice was reported for any record found.

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| [19] Cha et al. preprint | own group; basis of hole-probability and hybridization model; source of 69 meV | pp. 4, 6 | first author differs in the registry record (Lui first; as cited Cha first) | high |
| [10] Liu, Nature 2021 | source of ~4.9 meV | p. 1 | matches | high |
| [11] Liu, PRL 2021 | source of ~6 meV | p. 1 | matches | high |
| [14] Calman, Nano Lett. 2020 | background on interlayer trions | pp. 1-2 | matches | high (bears on the "only ~6 meV" contrast) |
| [31] Duan preprint; [32] Gim preprint | related work named in the Note added | p. 8 | match | high (same system, added by this review) |
| [6] Lorchat | support for valley selection rule and Stark splitting | pp. 4-5 | matches | medium |
| [20] Ouyang, PRL 2026 | hole transfer in bilayer WSe₂ | pp. 4, 6 | DOI not found as first guessed; article located by search, arXiv:2506.22660 | medium |
| [12] Zhao, PRB 2022 | background on interlayer complexes in bilayer MoS₂ | pp. 1, 4 | matches | medium |
| [28] Suris | spin configurations | p. 4 | not checked (DOI could not be passed to the script) | low |

Background, low priority, records matching: [1], [2], [3], [4], [5], [7], [8], [9], [13], [15]-[18], [21]-[27], [29], [30].

Placeholder citations: none found. Uncited relevant work: none asserted.
