# Phase 1: Checklist and reference triage

## A. Checklist
| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | p. 16 |
| P-2 | Do headline numbers carry uncertainties with a stated origin? | C-UNCERTAINTY | LOD, T2, Rq, C |
| P-3 | Are instruments calibrated and described? | C-UNCERTAINTY | RF, gas delivery |
| P-4 | Is there a control where each effect should be absent? | C-CONTROLS | Fig. S4, sensing |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | transport, sensing |
| P-6 | Is every processing step described and raw data shown? | C-PROCESSING | maps, Δf |
| P-7 | Does the evidence match the size of tier-3 claims? | C-EVIDENCE | abstract |
| P-8 | Do values stay within established limits? | C-EVIDENCE | Fig. 4, 5c, C |
| P-9 | Do values agree between text, figures and tables? | C-CONSISTENCY | all |
| P-10 | Do figures show what the text says? | C-CONSISTENCY | all |
| P-11 | Are sample numbers and replication stated? | C-STATISTICS | all |
| P-12 | Does the scatter fit the stated noise? | C-STATISTICS | Fig. 5f, S4 |
| P-13 | Is charging energy e²/C well above kT for Coulomb blockade, with R > h/e²? | ad hoc: transport (Kouwenhoven et al., see note) | Figs. 3, 5 |
| P-14 | Is Rq measured independently of C, with kT below the level spacing? | ad hoc: mesoscopic capacitor (Gabelli et al. 2006, C-009; Nigg et al. 2006, C-008) | Rq claim |
| P-15 | Are Rabi oscillations tested against drive power and detuning, with a pulse protocol? | ad hoc: charge qubits (Hayashi 2003, C-006; Petersson 2010, C-007) | Fig. 4 |
| P-16 | Is the Raman D band attributed to a process that can activate it? | ad hoc: Raman (Ferrari and Basko 2013, C-010) | Fig. 2b |
| P-17 | Is the gas response tested against carrier-gas-only and interferent controls, with repeats and noise data? | ad hoc: gas sensing (unverified judgement) | Fig. 5 |

P-13 rests on elementary electrostatics (charging energy e²/C against kT); the textbook review usually cited was not opened and is not relied on. Techniques with ad hoc items: Coulomb-blockade transport, RF charge relaxation, pulsed charge-qubit measurement, Raman, gas sensing. No core card dropped.

## B. References
| Ref | Role | Record check | Priority |
|---|---|---|---|
| 6 | source of divacancy sensing statement | matches (Widmann 2015, silicon-vacancy spins) | medium |
| 14, 15 | theoretical basis of Rq | matches | high |
| 18 | benchmark, 40 ppb record | not found: SNB 352, 130975 is not this work | high |
| 21 | benchmark, 20 ppb at 60 °C | not found: the SNB 321, 128484 record is an unrelated article | high |
| 22 | sole support for prior catalyst-free graphene H2 limit | matches, but title is an NO2 sensor | high |
| 37, 38 | basis for Rabi/charge qubit | matches | high |
| 41 | H2 binding energy and barrier | matches | medium |
| S6, S7 | SI benchmarks | S6 matches; S7 is Ngo et al., not "Luong" | medium |
| 29 | Raman interpretation | matches | medium |
| 13 | residue removal | mismatch: the title belongs to Choi et al., RSC Adv. 2017, 7, 6943 | low |
| 20 | Pd phase transitions | mismatch: PRB 91, 035419 is an unrelated article | low |
| 23 | not cited in the body | mismatch: a Boateng review is in Electrochim. Acta 452, 142340 | low |
| 17 | cited for noble-metal H2 sensors | not found by search; title concerns hydrogen-evolution catalysts | low |

Background, low priority (record matches unless named): 1-5, 7-12, 16, 19, 24 (found: ACS Appl. Nano Mater. 2026, 9, 4863), 25-28, 30 (correct article number is 13.70 in the DOI; pages as cited), 31-36, 39, 40, 42-47; 48 (book, not checked). SI: 1-3, 8, 9, 11-13 match; 4, 5, 10, 14 as main 30, 13, 42, 47. No notices were checked beyond the record lookup, which reported none.

Incomplete citations: "Fig S5" text reference and several section pointers are fine; main-text reference numbers in Table S2 refer to the SI list, not "main text" as its caption says.

Uncited work a reader would expect: Gabelli et al., Science 313, 499 (2006), the measurement of the h/2e² charge-relaxation resistance, at millikelvin temperature (C-009).
