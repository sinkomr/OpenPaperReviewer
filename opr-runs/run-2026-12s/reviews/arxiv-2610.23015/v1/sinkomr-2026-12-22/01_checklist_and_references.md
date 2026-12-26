# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: (i) triple-axis inelastic neutron scattering with peak fitting (headline); (ii) identification of CF, phonon and hybrid modes (headline); (iii) DFT lattice dynamics (supporting). Ad hoc items were written for all three.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data, or a way to get them, available? | C-AVAILABILITY 1 | Figs. 1-4 |
| P-2 | Is the fitting and simulation detail enough to repeat? | C-AVAILABILITY 2 | §II |
| P-3 | Do positions, widths and intensities carry stated uncertainties? | C-UNCERTAINTY 1-2 | Figs. 2, 4 |
| P-4 | Are resolution and calibration described? | C-UNCERTAINTY 3 | §II |
| P-5 | Is there a control where coupling should be absent? | C-CONTROLS 1 | Figs. 1-4 |
| P-6 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | §III |
| P-7 | Are background, line shape and fit constraints described? | C-PROCESSING 1-2 | Figs. 1, 3 |
| P-8 | Do the features survive other fit models? | C-PROCESSING 3 | Figs. 2, 4 |
| P-9 | Do independent lines of evidence support the headline? | C-EVIDENCE 2 | abstract |
| P-10 | Are conclusions stated no more strongly than the results? | C-EVIDENCE 3 | abstract, §IV |
| P-11 | Do text, figures, legends and labels agree? | C-CONSISTENCY 1-3 | all |
| P-12 | Do panels presented as separate show separate data? | C-CONSISTENCY 4 | Figs. 1, 3 |
| P-13 | Are differences larger than their uncertainties and scatter? | C-STATISTICS 2, 4 | Figs. 2, 4 |
| P-14 | Is magnetic (CF) scattering separated from phonons by its dependence on \|Q\| or temperature? Benchmark: CEF intensity falls with \|Q\| and phonons dominate at high Q [C-003] | ad hoc (INS) | Figs. 1, 3 |
| P-15 | Are CF intensities compared with the Boltzmann population of the initial level, including excited-state transitions? Benchmark: an excited-state CF transition near 7.5 meV that appears on heating in ErFeO3 [C-002] | ad hoc (INS) | §III |
| P-16 | Is hybridization shown by a mode-repulsion or anticrossing, or by departure from a model of the uncoupled excitations? Benchmark: [C-005], [C-010] | ad hoc (mode identification) | §III |
| P-17 | Do calculated phonons reproduce the measured ones before being used to assign peaks? Unverified judgement, no benchmark source. | ad hoc (DFT) | Figs. 2a, 4a, 5 |

Core-card items dropped: C-CONTROLS 2 (blinding; not meaningful for spectroscopy of one crystal), C-STATISTICS 1 and 3 as sample-size questions (one crystal is normal for INS; exclusion of data is covered by P-11), C-EVIDENCE 1 and 4 (no tier-3 claim, no value beyond a known bound).

## Part B: Reference triage

Records checked by DOI lookup. No correction or retraction notice was reported for any record looked up.

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| [14] Deng, Physica B 726, 418310 (2026) | source of the CF scheme and the 5.5/12.5 meV values | Intro | matches | high |
| [1], [2] CeAl2 | background, founding example | Intro | matches | low (abstracts read) |
| [8]-[10] spin ice | background list of observed vibronic states | Intro | [9], [10] match; [8] matches | medium ([9], [10] checked against abstracts) |
| [16] TasVisAn/InsPy | method of fitting | §II | matches | medium |

Background, low priority, records match: [3]-[7], [11]-[13], [15], [22], [25]. [17]-[21], [23], [24] are method references for the DFT codes and functionals; Crossref's title search returned records consistent with them.

Incomplete citations: the "2" after "linewidth" on p. 5 ("changes in the excitation linewidth. 2") looks like a citation or footnote marker without brackets.

Relevant work not cited:

- Wu et al., arXiv:2511.18862 [C-004]: magneto-Raman report of strong coupling between an optical phonon and Er3+ CF excitations in ErFeO3.
- O'Brien et al., arXiv:2109.07667 [C-002]: INS on ErFeO3 reporting the CF levels and an excited-state transition near 7.5 meV.
- Bhosale et al., arXiv:2604.27857 [C-003]: INS CF level scheme of ErFeO3.
