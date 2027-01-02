# Checklist and reference triage

## Part A: Checklist

Techniques: HOM interferometry with weak coherent pulses; threshold-based PNR read-out of a pixelated SNSPD; detector-response reconstruction; decoy-state bounding; finite-key MDI-QKD modelling. Ad hoc items were written for the first, second, fourth and fifth.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data for the main results available? | C-AVAILABILITY | data statement |
| P-2 | Is code or analysis detail enough to repeat? | C-AVAILABILITY | S1, S3–S5 |
| P-3 | Are values the same wherever they appear? | C-CONSISTENCY | Figs. 2, 3, 5 |
| P-4 | Do quoted numbers recompute? | C-CONSISTENCY | percentages, V bounds |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2–5 |
| P-6 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 1, 2, 3 |
| P-7 | Is there a control where the effect should be absent? | C-CONTROLS | PNR dip |
| P-8 | Are ordinary alternatives tested by measurement? | C-CONTROLS | attribution |
| P-9 | Is evidence in proportion (value beyond a limit)? | C-EVIDENCE | V above 50 % |
| P-10 | Are conclusions no stronger than results? | C-EVIDENCE | abstract, conclusion |
| P-11 | Is every processing step described? | C-PROCESSING | normalization, width, f_HIGH |
| P-12 | Do features survive other processing choices? | C-PROCESSING | baseline for width and visibility |
| P-13 | Are number of repeats and unit of replication stated? | C-STATISTICS | three runs |
| P-14 | Is the scatter consistent with quoted uncertainties? | C-STATISTICS | Fig. 2 vs Fig. 3 |
| P-15 | Are uncertainties given and propagated? | C-UNCERTAINTY | Figs. 3–5 |
| P-16 | Is the detector calibration described? | C-UNCERTAINTY | Fig. 1 |
| P-17 | Is the HOM baseline one in which the post-selection acts as at zero delay (for example distinguishable inputs at the same delay)? Benchmark: coherent states give at most 50 % visibility [C-001, C-002] | ad hoc | Figs. 2, 3 |
| P-18 | Are source independence, phase randomization, polarization and intensity balance shown? Benchmark: phase-randomized WCPs [C-001, C-003] | ad hoc | set-up |
| P-19 | Are coincidence window and pulse pile-up in the SNSPD read-out characterized? Benchmark: pulse-shape dependence of SNSPD number resolution [C-011] | ad hoc | Fig. 2d |
| P-20 | Are decoy intensities, gains and statistical fluctuations reported? Benchmark: finite-key analysis [C-009], decoy bounding [C-007] | ad hoc | Fig. 4 |
| P-21 | Are the MDI-QKD model inputs complete (error correction, security parameters, misalignment)? Benchmark: [C-009], [C-008] | ad hoc | Fig. 5 |

C-CONTROLS item 2 (blinding, randomization of allocation) is dropped as not applicable to this optics measurement, apart from the random interleaving of intensities, which the paper states.

## Part B: Reference triage

Record check: `verify_citations.py` was run on the 35 entries that are journal articles, with DOIs taken from the paper ([25]) or supplied by the reviewer and resolved through Crossref; all 35 match the reference as cited and carry no notice in the registry records returned. [21] is a web page and was not checked.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 11 | finite-key formula | §4 | matches | high |
| 12 | MDI model and singlet pattern | §4 | matches | high |
| 17 | basis of the decoy bound | §1, §3 | matches | high |
| 30 | justifies visibility above 50 % | §3 | matches | high |
| 31 | justifies visibility above 50 % | §3 | matches | high |
| 34 | gain expression, Eq. 4 | §3 | matches | high |
| 28 | prior proposal, novelty | §1 | matches | high |
| 13 | HOM used to bound phase error | §1 | matches | medium |
| 14 | 50 % limit | §1 | matches | medium |
| 15 | 50 % limit, threshold detectors | §1 | matches | medium |
| 16 | SNSPD number resolution | §1 | matches | medium |
| 19, 18 | prior PNR observation of bunching | §1 | matches | medium |
| 26 | typical signal intensities | §3 | matches | medium |
| 29 | detector tomography | §2 | matches | medium |

Background, low priority, all matching: 1–10, 20, 22–25, 27, 32, 33, 35, 36. Reference 21 (vendor web page): not checked.

Incomplete or placeholder citations: none in the text. Entries with no citation in the text: 21, 25, 27, 32, 33, 35, 36.

Relevant work not cited in the text: references 25 and 27 (two-photon temporal distinguishability in MDI-QKD) stand in the list and bear directly on Section 4 but are not cited.
