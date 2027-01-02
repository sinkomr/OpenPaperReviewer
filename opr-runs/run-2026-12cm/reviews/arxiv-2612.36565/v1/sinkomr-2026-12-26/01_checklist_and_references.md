# Checklist and reference triage

## Part A: Checklist

Techniques: thin-film nanocalorimetry, double-paddle-oscillator internal friction, standard-tunneling-model (STM) combined analysis, atomistic TLS search. Ad hoc items are written for the last three.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry propagated uncertainties? | C-UNCERTAINTY | Figs. 2, 4, Table SM2 |
| P-3 | Are calibrations described? | C-UNCERTAINTY | Methods |
| P-4 | Is there a control where the effect should be absent? | C-CONTROLS | high-density films |
| P-5 | Are ordinary alternatives to the headline interpretation tested? | C-CONTROLS | pp. 11-17 |
| P-6 | Is every processing step (fit range, pairing, iteration) described? | C-PROCESSING | Eqs. 5, 6 |
| P-7 | Are results robust to fit choices and exclusions? | C-PROCESSING / C-STATISTICS | Figs. 2, 6 |
| P-8 | Is evidence in proportion for tier-3 claims? | C-EVIDENCE | abstract, conclusions |
| P-9 | Do conclusions match results? | C-EVIDENCE | conclusions |
| P-10 | Same samples and values everywhere? | C-CONSISTENCY | text, tables, figures |
| P-11 | Can derived numbers be recomputed? | C-CONSISTENCY | Table SM2, Fig. 4 |
| P-12 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1-6 |
| P-13 | Sample numbers and unit of replication | C-STATISTICS | all |
| P-14 | Are n0 and Q0^-1 measured on the same or matched films? (benchmark: ref. [49], C-001, which states that they were separate films) | ad hoc, STM analysis | Eq. 6 |
| P-15 | Is the inferred gamma consistent with STM averaging over a distribution (log weighting in calorimetry, gamma^2 weighting in loss)? (benchmark: Eqs. 2-4 of the paper; unverified judgement beyond that) | ad hoc, STM analysis | pp. 12-17 |
| P-16 | Is a Q0^-1 plateau present where Q0^-1 is read off? (benchmark: C-006) | ad hoc, internal friction | Fig. 3a |
| P-17 | Does the simulated structure match the measured films (density, TLS selection, size, potential)? (benchmark: C-001, C-002) | ad hoc, simulation | Fig. 5 |
| P-18 | Is prior work on the same question compared? (benchmark: C-001, C-005) | ad hoc | introduction, discussion |

No core-card item was dropped as inapplicable; blinding (part of C-CONTROLS) does not apply to these measurements.

## Part B: Reference triage

Record checks by DOI lookup (DOIs supplied by the reviewer, since the list prints none).

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 10 | source of data and n0-c_ex relation | pp. 2, 8, 9, 13 | matches | high |
| 49 | source of data points; prior n0-P analysis (not discussed) | Fig. 2 | matches | high |
| 46 | basis of nanovoid origin and densities | pp. 4-6, 9, 13, 16 | matches | high |
| 35 | source of acoustic data | Fig. 3, 4 | matches | high |
| 58 | comparison value gamma ~ 1 eV | p. 12 | not found under the DOI first tried; found by title (10.1007/s10909-016-1686-6) | high |
| 39 | theory for P^-1/3 interpretation and distribution | pp. 4, 14, 16 | matches | high |
| 38 | theory for interpretation | pp. 4, 16 | not checked | medium |
| 25 | method of determining gamma; prior discussion | p. 3 | matches | high |
| 16 | gamma_max and anomalous TLSs | pp. 4, 13 | matches | medium |
| 20 | basis of P ~ Q0^-1 and gamma_l^2 = 2.5 gamma_t^2 | p. 11, supplement | matches | high |
| 26 | beta versus Q0^-1 literature range | pp. 3, 10 | matches (10.1007/s002570050139; a first guessed DOI was wrong) | medium |
| 40, 41 | previous distributions of couplings | pp. 4, 14 | matches | medium |
| 34, 45 | films below the glassy range | p. 4 | matches | low |
| 57 | TLS search method | p. 6 | not found under the DOI tried | medium |

Background, low priority (1-9, 11-15, 17-19, 21-24, 27-33, 36, 37, 42-44, 47, 48, 50-56, 59-63): records checked for 1-6, 9, 15, 17, 28 with no mismatch; the others not checked. No notices were reported by the lookups.

Placeholders: ref. [11] reads "URL_will_be_inserted_by_publisher" (normal for a preprint of an APS submission).

Relevant uncited work: none named beyond what is already in the list; the issue is that refs. [49] and [25] are cited but their directly relevant results are not discussed.
