# 01 Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply). C-PROCESSING item 2 and C-CONTROLS item 2 are kept. No core item was dropped as a card; within C-STATISTICS, "effect sizes and thresholds" is dropped (no significance tests).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data behind the main results available? | C-AVAILABILITY | whole paper |
| P-2 | Is code or analysis detail enough to repeat? | C-AVAILABILITY | Methods, ED |
| P-3 | Do reported values carry uncertainties? | C-UNCERTAINTY | Rxy, Rxx, Δ, De |
| P-4 | Are uncertainties carried into derived values? | C-UNCERTAINTY | θ, Δ, Chern slopes |
| P-5 | Is calibration described? | C-UNCERTAINTY | n, E |
| P-6 | Is there a control where the effect should be absent? | C-CONTROLS | A-A region |
| P-7 | Were expectation biases guarded against (choice of E cuts)? | C-CONTROLS | Fig. 3 |
| P-8 | Is each ordinary alternative tested by measurement? | C-CONTROLS | TEC, geometry |
| P-9 | Is every processing step described? | C-PROCESSING | symmetrization |
| P-10 | Is unprocessed data available? | C-PROCESSING | Fig. 3 |
| P-11 | Do features survive processing choices? | C-PROCESSING | symmetrized Rxx |
| P-12 | Is evidence strong enough for the tier-3 claims? | C-EVIDENCE | headline |
| P-13 | More than one independent line of evidence? | C-EVIDENCE | headline |
| P-14 | Are conclusions matched to results? | C-EVIDENCE | abstract, discussion |
| P-15 | Any value beyond established limits? | C-EVIDENCE | slope at 0.53 |
| P-16 | Same samples and values everywhere? | C-CONSISTENCY | abstract vs discussion |
| P-17 | Can quoted numbers be recomputed? | C-CONSISTENCY | De, µ, θ, slopes |
| P-18 | Do figures show what the text says? | C-CONSISTENCY | Figs. 3, 4 |
| P-19 | Are separate panels separate data? | C-CONSISTENCY | Fig. 3, ED6 |
| P-20 | Is the number of samples/units stated? | C-STATISTICS | one device |
| P-21 | Are selection rules for shown cuts disclosed? | C-STATISTICS | representative E |
| P-22 | Is scatter consistent with the measurement? | C-STATISTICS | Fig. 3g |
| P-23 | Is Rxx → 0 with a flat Rxy plateau shown for each claimed gapped state, as expected of a quantized state [C-002, ν = −1]? | ad hoc (QAH transport) | Fig. 3 |
| P-24 | Is a gap shown by temperature dependence [C-002]? | ad hoc (QAH transport) | ED7 |
| P-25 | Does the Streda slope match C within uncertainty [C-002, C-004]? | ad hoc (QAH transport) | Fig. 4, ED9 |
| P-26 | Are crystal states identified in ED by density structure factor or pair correlation, beyond degeneracy and C [C-003]? | ad hoc (ED) | Fig. 3h |
| P-27 | Is robustness to cluster size and model parameters shown [C-003]? | ad hoc (ED) | Fig. 3h, ED8 |

Techniques that matter to the headline: magneto-transport (P-23 to P-25) and exact diagonalization (P-26, P-27). No ad hoc items were written for MCD or reflectance spectroscopy.

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 3 (Park 2023) | main support for A-A CFL/FQAH comparison | p.1-6 | matches | none | high |
| 4 (Xu PRX 2023) | same; method basis | p.1-8 | matches | none | high |
| 18 (Sheng 2024) | theoretical basis of TEC/QAHC | p.3, 7 | matches | none | high |
| 36 (Qi 2025) | support for band alignment | p.3, 8 | matches (arXiv) | none | high |
| 50 (Xu 2025) | analogue for ν≈0.53 (RIQAH) | p.7 | matches (arXiv) | none | high |
| 1, 2 (Cai; Zeng 2023) | A-A FCI evidence | p.1, 3 | matches | none | medium |
| 17 (Song 2024) | theory of competition | p.2, 7 | matches | none | medium |
| 23 (Anderson 2024) | CFL at 1/2, one of several | p.5 | matches | none | medium |
| 35 (Anderson 2023) | MCD and Stark method | p.8 | matches | none | medium |
| 62 (Laturia 2018) | dielectric constants | p.11 | matches | correction (doi:10.1038/s41699-020-00163-3) | medium |
| 31 (Su 2025) | TEC definition | p.2, 7 | matches | none | medium |

Background, record matches, low priority: 11, 19, 20, 22, 29, 33. All other references (5-10, 12-16, 21, 24-28, 30, 32, 34, 37-49, 51-61): background, low priority, not checked (no identifier given in the paper).

Incomplete citations: none found. The paper's text contains no placeholder.

Relevant work not cited: Huang et al., arXiv:2506.10965, on the mismatch between Streda slope and Hall value for reentrant states in tMoTe2, which bears directly on the anomalous ν≈0.53 dispersion [C-006].
