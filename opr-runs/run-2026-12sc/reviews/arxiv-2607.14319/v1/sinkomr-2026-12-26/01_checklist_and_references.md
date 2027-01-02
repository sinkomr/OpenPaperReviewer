# Phase 1: checklist and reference triage

## Part A: checklist

Techniques behind the headline: (1) microwave hanger resonator Qi measurements; (2) SAW delay-line loss extraction with time gating; ad hoc items were written for both.

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are the data and analysis code available? | C-AVAILABILITY | whole paper |
| P-2 | Does each headline quantity carry an uncertainty with its origin? | C-UNCERTAINTY | Qi, T1, loss, lifetime |
| P-3 | Are uncertainties propagated into derived values? | C-UNCERTAINTY | Q, tau, 50x/30x |
| P-4 | Are power and photon-number calibrations described? | C-UNCERTAINTY | Figs. 2, 4 |
| P-5 | Is there a control in which each claimed effect should be absent? | C-CONTROLS | surface treatments; delay lines |
| P-6 | Are ordinary alternatives to each loss interpretation tested by measurement? | C-CONTROLS | Sec. II, III |
| P-7 | Is every processing step (gating, normalisation, plane fit) described? | C-PROCESSING | Figs. 3, 4 |
| P-8 | Do the fitted features survive other processing choices? | C-PROCESSING | Fig. 4 |
| P-9 | Is the evidence proportionate, and are conclusions no stronger than results? | C-EVIDENCE | abstract, Sec. V |
| P-10 | Are samples and values the same everywhere? | C-CONSISTENCY | abstract, Secs. II, III, V |
| P-11 | Can derived numbers be recomputed? | C-CONSISTENCY | T1, tau, ratios, R |
| P-12 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2-4 |
| P-13 | Is the number of independent chips and devices stated and adequate? | C-STATISTICS | Sec. II, III |
| P-14 | Is the scatter between nominally identical devices compatible with the trends drawn? | C-STATISTICS | Figs. 2, 4d |
| P-15 | Are Qi power sweeps reported down to single-photon occupation with TLS analysis? Benchmark: McRae et al. [C-012] | ad hoc | Fig. 2 |
| P-16 | Are geometry trends interpreted with computed participation ratios? Benchmark: Wang et al. [C-001] | ad hoc | Sec. II |
| P-17 | Are fits and measured Qc shown for hanger resonators? Benchmark: McRae et al. [C-012] | ad hoc | Fig. 2 |
| P-18 | Is delay-line loss separated from device-to-device insertion-loss variation, with data and residuals shown? Benchmark: Mayor et al. [C-008] | ad hoc | Fig. 4 |
| P-19 | Is phonon loss reported with its drive level or power dependence? Benchmark: McRae et al. [C-012] (TLS power dependence) | ad hoc | Sec. III |

Card items dropped: image-duplication (no repeated images apply beyond P-12), blinding and randomisation (device physics measurement).

## Part B: reference triage

Record checks were run with `verify_citations.py` on DOIs that the review supplied (the reference list prints few). Several first guesses at DOIs were wrong on the review's side and were replaced after a title search; every DOI finally tested matches.

| Ref | Role in the paper | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| 28 (Mayor) | TFLN cryogenic loss number | p. 2 | matches | publisher correction, 2021 (content not read) | medium |
| 29 (Lin) | suspended TFLN loss number; Akhiezer suppression | pp. 2, 8 | matches | none found | medium |
| 30 (Behera) | Kerr nonlinearity at cryogenic temperature | p. 2 | no DOI; arXiv:2601.12418 opened | none found | medium |
| 31 (Du) | film recipe, K^2 | pp. 2, 3, 6 | matches | none found | medium |
| 32 (Deng) | room-temperature loss baseline (50x, 30x) | pp. 2, 6 | matches | none found | high |
| 37 (Yu, Bhave) | SiC piezoelectricity | p. 4 | matches | none found | medium |
| 38 (Zhou) | "absent in ... silicon" | p. 4 | matches | none found | high |
| 39 (Earnest) | geometry trend on silicon; treatments | pp. 4, 5 | matches | none found | high |
| 40 (Megrant) | improvement routes | p. 5 | matches | none found | low |
| 47 (Chiappina) | K^2 comparison with "suspended LiNbO3" | p. 8 | matches | none found | high |
| 36 (Probst) | Qi fit method | p. 3 | matches | none found | low (standard method) |

Background, low priority, records match where a DOI was tested: 1-9, 11-14, 16-27, 33-35, 41-46, 48. Not checked (no DOI tried): 10, 15.

Incomplete or placeholder citations: none. Ref. 30 lacks a venue or identifier.

Relevant work not cited: none that the review can name beyond what the paper already lists; ref. 30's own 4 K propagation-loss values are not mentioned in the delay-line section (see C-006).
