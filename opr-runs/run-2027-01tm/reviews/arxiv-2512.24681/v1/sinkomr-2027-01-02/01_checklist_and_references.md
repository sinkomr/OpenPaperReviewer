# 01 Checklist and reference triage

## Part A: Checklist

Techniques: AC piezo strain on a membrane; multi-frequency lock-in Hall measurement (ad hoc items); dual-gated graphene transport; Boltzmann and band-structure calculations.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | p.16 |
| P-2 | Do quantities carry uncertainties, and is strain calibrated? | C-UNCERTAINTY | Figs. 2-5 |
| P-3 | Is there a control where the effect should be absent? | C-CONTROLS | Figs. 3-5 |
| P-4 | Is each ordinary alternative tested by a measurement? | C-CONTROLS | p.8-15 |
| P-5 | Are processing steps (phase, quadrature, offsets) described? | C-PROCESSING | p.5, 8 |
| P-6 | Is the evidence proportional to tier-3 claims? | C-EVIDENCE | abstract |
| P-7 | Do values and conditions agree across sections; can numbers be recomputed? | C-CONSISTENCY | all |
| P-8 | Do figures show what the text says? | C-CONSISTENCY | Figs. 3-5 |
| P-9 | How many independent devices and sweeps? | C-STATISTICS | Figs. 2-5 |
| P-10 | Is capacitive coupling excluded by frequency dependence or a dummy test? Benchmark: Duan et al., arXiv:2201.09274 | ad hoc (lock-in Hall) | Figs. 3, 5 |
| P-11 | Is the response from strain-modulated ordinary resistance (elastoresistance) separated from the ω_m±ω_c signal? Benchmark: Hristov et al., arXiv:1803.01909 | ad hoc (AC strain) | Figs. 4, 5 |
| P-12 | Are extrinsic (disorder) contributions to the nonlinear Hall voltage separated from BCD? Benchmark: Du et al., arXiv:1812.08377 | ad hoc (nonlinear Hall) | Fig. 3 |
| P-13 | Is the size of the pseudo-electric field estimated and compared with the signal? Benchmark: Vozmediano et al., arXiv:1003.5179 | ad hoc (strain gauge fields) | p.10-13 |

No core card dropped. The image-duplication item of C-CONSISTENCY was applied to the maps (Fig. 3b against Ext. Fig. 2b).

## Part B: Reference triage

Record checks used scripts/verify_citations.py: 47 identifiers matched and one ([32], Ilan et al.) differed only in year (record 2019, cited 2020). Notice: [3] (Arp et al.) carries a correction (doi:10.1038/s41567-024-02689-5); background only.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [15], [16] | BLG Berry curvature hotspots | p.14 | matches | medium |
| [24], [25] | support for strain-enhanced BCD | p.3 | matches | medium |
| [26] | basis: strain BCD in TDBG | p.3, 7 | matches | high |
| [28], [29] | basis for dynamic-strain proposal | p.3 | matches | high |
| [30] | theoretical basis of pseudo-field | p.4, 11 | not checked by identifier; record confirmed through arXiv:1003.5179 | high |
| [33] | comparison: pseudo-E and pseudo-B | p.10 | matches | high |
| [43] | strain tilts bands | p.5 | matches | medium |
| [48] | BCD sign with D in ABAB TDBG | p.10 | matches | high |
| [50] | BLG nonlinear Hall from BCD | p.14 | matches | high |

Background, low priority (matching or not checked): [1]-[14], [17]-[23], [27], [31], [32], [34]-[42], [44]-[47], [49], [51]-[53]; [5], [18], [31], [41] had no identifier extracted from the text and were not checked.

Incomplete or placeholder citations: none found.

Relevant work not cited: Vaezi et al., Phys. Rev. B 88, 125406 (2013), arXiv:1105.5232, predicts a current from time-dependent strain in gapped graphene through the valley Hall response, which is the mechanism proposed here for the zero-current signal.
