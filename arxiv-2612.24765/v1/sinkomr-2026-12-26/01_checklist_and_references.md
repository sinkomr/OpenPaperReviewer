# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: phonon-mediated KID calorimetry with matched filtering (ad hoc items); direct-detection limit setting (ad hoc); NREFT rate calculation (ad hoc); Geant4 background simulation (covered by P-13).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data for the main results available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis code or enough detail available? | C-AVAILABILITY | pp. 4-5 |
| P-3 | Are samples and values the same everywhere? | C-CONSISTENCY | pp. 3-4 |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY | pp. 4-6 |
| P-5 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 2-3 |
| P-6 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2-3 |
| P-7 | Are conclusions and priority claims scoped to the results? | C-EVIDENCE | abstract, p. 6 |
| P-8 | Do citations and comparisons carry what is said? | C-EVIDENCE | pp. 4-6 |
| P-9 | Are uncertainties stated and carried through? | C-UNCERTAINTY | p. 4, Results |
| P-10 | Is every processing step described? | C-PROCESSING | pp. 4-5 |
| P-11 | Is the noise contribution near threshold measured and its treatment stated? | ad hoc: Delicato et al. 2024 [C-005] | p. 4 |
| P-12 | Is trigger and selection efficiency shown versus energy down to threshold? | ad hoc: reviewer's judgement; practice in Delicato et al. 2024 [C-005] | p. 4 |
| P-13 | Is the background description compared with data without tuning claims? | C-CONTROLS | pp. 4-5 |
| P-14 | Is the limit procedure the standard one, with halo parameters stated? | ad hoc: Yellin 2002 [C-007]; Baxter et al. [C-008] | pp. 2, 5 |
| P-15 | Do the EM operator coefficients follow the literature? | ad hoc: Del Nobile et al. 2014 [C-002] | pp. 2-3 |
| P-16 | Are kinematics and isotope treatment correct? | C-EVIDENCE | pp. 3, 5 |
| P-17 | Are cross-checks shown? | C-EVIDENCE | p. 3 |
| P-18 | Can overburden or Earth shielding hide the signal from a surface detector at the excluded couplings? | ad hoc: Emken and Kouvaris 2018 [C-009] | p. 5 |

Dropped: C-CONTROLS items on randomisation and blinding, and C-STATISTICS items on biological replication and significance tests, do not apply to a one-detector upper-limit analysis; analysis choices are covered by P-10 to P-12.

## Part B: Reference triage

Record checks by scripts/verify_citations.py on the references with identifiers. "Mismatch" below is a year or collaboration-name difference between preprint record and journal citation unless said otherwise.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [21] | source of the data, calibration, efficiencies, background | pp. 2-5 | matches | none found | high |
| [33] | basis of the new filter | p. 4 | matches | none found | medium |
| [34] | basis of the noise subtraction | p. 4 | mismatch (year 2023 preprint, 2024 cited) | none found | medium |
| [19] | coupling convention; DarkSide-50 recast | pp. 2, 3, 6 | mismatch (year) | none found | high |
| [14] | background for EM interactions; bears on priority | p. 2 | matches | none found | high |
| [18] | operator basis | pp. 2-3 | matches | none found | medium |
| [22] | halo parameters | p. 2 | matches | none found | medium |
| [42], [43] | limit method | p. 5 | matches | none found | medium |
| [44], [45] | SuperCDMS data and anapole recast | Fig. 3 | [44] matches; [45] mismatch (year) | none found | medium |
| [25]-[27] | heavy-target limits | Fig. 3 | match | none found | medium |

Background, low priority: all others. Checked among them: [1] matches and carries a publisher correction (doi:10.1103/4dyc-z8zf), which no claim leans on; [6], [11], [16], [30] differ only in year or collaboration name; [15], [20], [29], [32], [41] match. References without DOI or arXiv identifier in the list, and the remaining ones, were not checked.

Incomplete citations: [40] lacks a volume number; the CRESST-III data in Fig. 3 have no primary reference.

Relevant work not cited: McDermott, Yu and Zurek 2011 (arXiv:1011.2907), on expulsion of millicharged dark matter from the disk [C-006]; Emken and Kouvaris 2018 (arXiv:1802.04764), on the upper reach of surface detectors [C-009].
