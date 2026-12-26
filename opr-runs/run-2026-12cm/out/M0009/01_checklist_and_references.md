# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: microARPES (ad hoc items written), EDC and band fitting (ad hoc), core-level photoemission (ad hoc), exfoliation and dry transfer (none).

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Data behind results available? | C-AVAILABILITY | p. 8 |
| P-2 | Analysis described well enough to repeat? | C-AVAILABILITY | p. 3 |
| P-3 | Uncertainties stated and defined? | C-UNCERTAINTY | Figs. 3, 6 |
| P-4 | Calibration of energy, angle, momentum described? | C-UNCERTAINTY | p. 3 |
| P-5 | Controls for contamination and for twist/composition effects? | C-CONTROLS | p. 3, 6 |
| P-6 | Alternatives tested for headline interpretations? | C-CONTROLS | p. 6-8 |
| P-7 | Every processing step described; raw data available? | C-PROCESSING | p. 3 |
| P-8 | Results robust to fitting choices and photon energy? | C-PROCESSING | Figs. 3, 6 |
| P-9 | Evidence in proportion to each conclusion? | C-EVIDENCE | abstract, conclusion |
| P-10 | Same samples and values everywhere? | C-CONSISTENCY | Figs. 4-6, conclusion |
| P-11 | Do figures show what the text says? | C-CONSISTENCY | all |
| P-12 | Sample size and replication stated? | C-STATISTICS | Fig. 6 |
| P-13 | Scatter consistent with error bars? | C-STATISTICS | Fig. 6 |
| P-14 | Is Γ splitting decomposed into hybridization and single-layer offset? | ad hoc (two-level model; unverified judgement) | p. 6-8 |
| P-15 | Are linewidths separated into intrinsic, resolution and inhomogeneous parts? | ad hoc, Damascelli et al. RMP 2003 [C-012] | p. 6 |
| P-16 | Is final-state diffraction excluded for replicas? | ad hoc, Graham et al. 2024 [C-006] | p. 6 |
| P-17 | Is surface sensitivity supported by a mean-free-path source? | ad hoc, Seah and Dench 1979 [C-010] (not opened; unverified judgement) | p. 6 |
| P-18 | Are Si sources other than the exfoliation gel excluded? | ad hoc (unverified judgement) | p. 3-4 |

Dropped: blinding/randomization part of C-CONTROLS (not meaningful for spectroscopy of a few samples).

## Part B: Reference triage

Records were checked with verify_citations.py (DOIs supplied by the review where the paper gives none). No notices were returned.

| Ref | Role | Cited | Record | Priority |
|---|---|---|---|---|
| [30] Wilson 2017 | comparison for masses | p. 4 | matches | high |
| [56] Nguyen 2019 | comparison for masses | p. 4 | matches | high |
| [38] Graham 2024 | comparison; replica origin | p. 4, 6 | matches | medium |
| [31] Stansbury 2021 | linewidth and moiré argument | p. 1, 6 | matches | high |
| [34] Pei 2022 | minigap literature claim | p. 1, 8 | matches | high |
| [37] Gatti 2023 | minigap literature claim | p. 1, 8 | matches | high |
| [42] Gatti 2026 | minigap size | p. 1, 6, 8 | matches | medium |
| [29] Yeh 2016 | interlayer distance vs twist | p. 4-5 | matches | high (not reachable) |
| [60] Yankowitz 2012 | moiré wavevector | p. 6 | matches | medium |
| [57] Lee 2010 | cited with IMFP sentence | p. 6 | matches | medium |
| [78] dataset | data availability | p. 8 | DOI not registered | high |

Background, low priority (not looked up unless above): [1-28], [32], [33], [35], [36], [39]-[41], [43]-[55], [58], [59], [61]-[77]. [50], [54], [60] are from graphene or oxide systems.

Incomplete citations: [68] (Advanced Materials "n/a") is cited once for orbital character at K (p. 4) and once for strain (p. 6); its title is about atomic reconstruction, so the first use looks misplaced (title only; not opened). [78] is dated 2027.

Uncited work a reader would expect: none named.
