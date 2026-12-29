# Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply):

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available and identified? | C-AVAILABILITY | Data availability |
| P-2 | Do derived values carry uncertainties and are they propagated? | C-UNCERTAINTY | σ̂, σΔt, Amax, runs |
| P-3 | Are sensor calibration and level assignment described? | C-UNCERTAINTY | SM App. 5-6 |
| P-4 | Is there a control where the effect should be absent (equilibrium, zero bias)? | C-CONTROLS | all results |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | negative bias, regime |
| P-6 | Is every processing step described? | C-PROCESSING | SM App. 6 |
| P-7 | Do results survive reasonable processing changes? | C-PROCESSING | p. 5 |
| P-8 | Do conclusions match results in scope? | C-EVIDENCE | conclusions |
| P-9 | Are any quoted values beyond established limits? | C-EVIDENCE | bias voltage |
| P-10 | Are values consistent and recomputable? | C-CONSISTENCY | all |
| P-11 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2, S3, S5 |
| P-12 | Is the unit of replication and independence justified? | C-STATISTICS | excursions, bootstrap |
| P-13 | Are analysis choices (run selection, thresholds) disclosed? | C-STATISTICS | runs, edges |

The other items of the core cards (blinding and randomization) do not apply to a time-trace analysis and are dropped.

Ad hoc items. Techniques: (a) thermodynamic inference from coarse-grained Markov trajectories; (b) real-time charge sensing with finite bandwidth. Items are written for both.

| Item | Question | Benchmark | Where |
|---|---|---|---|
| P-14 | Is the Markov property of the observed events (renewal at the cutting state) established for the data as detected? | C-001 (criterion for Markovian events), C-006 | p. 5; SM App. 6 |
| P-15 | Are missed events from finite bandwidth quantified or corrected? | C-006 | SM App. 6 |
| P-16 | Are new estimators positioned against existing snippet and waiting-time estimators? | C-001, C-002, C-003, C-004 | p. 1-3 |
| P-17 | Are bounds proven for the object they are applied to (sampled versus continuous trajectory)? | C-006 | p. 5 |
| P-18 | Can the observer assumed in the theory obtain the observable from the measurement assumed? | unverified judgement (logic) | p. 4-5 |

## Part B: Reference triage

Records were checked by identifier lookup (`verify_citations.py`). Reference numbers are the paper's.

| Ref | Role | Cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [44], [45] | theoretical basis (excursion framework, fluctuation theorem) | p. 1, 2, 9 | matches | none returned | high |
| [46] | the paper's own SM | throughout | n/a | n/a | n/a |
| [19], [38] | prior snippet framework; cited, but its relation to the results is not stated | p. 1 | matches | none returned | high |
| [17], [18] | comparison (transition-based estimator, affinity) | p. 1, 3 | matches | none returned | high |
| [71] | basis of the affinity proof (harmonic tree formula) | SM p. 3 | matches (arXiv year 2016, journal year 2018) | none returned | high |
| [58] | device heterostructure | p. 3 | matches | none returned | medium |
| [51] | prior DQD excursion study | p. 2 | matches | none returned | medium |
| [54] | Schnakenberg decomposition (textbook result) | p. 3, SM p. 7 | matches | none returned | low |

Background, low priority: [1]-[16], [20]-[37], [39]-[43], [47]-[50], [52], [53], [55]-[57], [59]-[70], [72]-[88]. Of those looked up ([10], [11], [13], [15], [24], [37], [43], [48], [61], [68], [69], [73]) all match; the rest were not checked. [66] (data and code) was not opened.

Incomplete or placeholder citations: none seen.

Relevant work not cited: O. Naaman and J. Aumentado, Phys. Rev. Lett. 96, 100201 (2006), on finite-bandwidth detection of Poisson transitions, which states that the detected process is no longer Poissonian (C-006). A reader would expect it where the paper argues that finite sampling introduces no memory.
