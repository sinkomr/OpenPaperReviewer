# Phase 1: Checklist and reference triage

## A. Checklist

Techniques behind the headlines: STM topography with FFT (ad hoc items), STS (ad hoc items), MBE growth and annealing (core cards only).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data, code and supplementary items available? | C-AVAILABILITY | whole paper |
| P-2 | Do quoted values carry uncertainties? | C-UNCERTAINTY | dI/dV peaks, temperatures, heights |
| P-3 | Are length scales and energies calibrated? | C-UNCERTAINTY | STM, STS |
| P-4 | Is there a positive and a negative control for the CDW detection? | C-CONTROLS | Figs. 2–4 |
| P-5 | Are processing steps (FFT, filtering) described? | C-PROCESSING | Figs. 2g, 3d, 3e |
| P-6 | Is the evidence in proportion to the claim? | C-EVIDENCE | mechanism |
| P-7 | Do text, captions and figures agree? Do separate panels show separate data? | C-CONSISTENCY | whole paper |
| P-8 | How many samples, regions and spectra support each statement? | C-STATISTICS | whole paper |
| P-9 | Is CDW absence tested at several biases, with FFT, on defect-poor areas large enough to see 2×2? (benchmark: Peng 2015, C-005) | ad hoc STM | Figs. 3d, 4e–h |
| P-10 | Is defect density or off-stoichiometry excluded as the cause of CDW loss? (benchmarks: Peng 2015, C-005; Di Salvo 1976, C-004) | ad hoc STM | mechanism |
| P-11 | Are defect species assigned by bias-dependent imaging or modelling? (benchmark: Hildebrand 2018, C-011) | ad hoc STM | Fig. 4 text |
| P-12 | Is a rigid chemical-potential shift shown by more than one spectral feature? (no benchmark source verified; unverified judgement) | ad hoc STS | Fig. 4i |

## B. Reference triage

Record check by `verify_citations.py`: all 28 references with a DOI supplied here match. Refs. 1, 22, 23, 24 and 33 were not sent (book; no DOI supplied; duplicates of 19 and 30). No correction or retraction notice was reported.

| Ref | Role | Where cited | Priority |
|---|---|---|---|
| 14, 15 | source of Tc = 232 K | p. 2 | medium |
| 16 | bulk Tc; defect sensitivity | p. 2 | medium |
| 19 (= 24) | BLG comparison, "consistent with bulk" | pp. 2, 5 | high |
| 20 | HOPG enhancement | p. 2 | medium |
| 21 | MoS2 suppression; STO suppression by doping | pp. 2, 9 | high |
| 22 | graphite/hBN "nearly the same" | p. 2 | medium |
| 23 | TiO2 suppression | p. 2 | medium |
| 25 | defect assignment | p. 6 | medium |
| 29 | Φ(TiSe2) | p. 8 | high |
| 30 (= 33) | Φ(STO); FeSe/STO precedent | pp. 8, 9 | high |
| 31 | Φ(BLG) | p. 8 | high |

Background, low priority, records match: 2–13, 17, 18, 26–28, 32. Ref. 1 (book) not checked.

Incomplete citations: none. Duplicate entries: 19 and 24; 30 and 33.

Relevant uncited work: none named.
