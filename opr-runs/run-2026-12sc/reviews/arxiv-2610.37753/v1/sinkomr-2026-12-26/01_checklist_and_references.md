# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: (1) phase-sensitive SQUID-on-tip imaging of vortex displacement; (2) stochastic-resonance analysis; (3) erasure thermodynamics (simulated). Ad hoc items were written for all three. No core card was dropped.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data for the main results deposited? | C-AVAILABILITY | Data statement |
| P-2 | Is the analysis and simulation code available? | C-AVAILABILITY | Code statement |
| P-3 | Does each headline quantity carry an uncertainty? | C-UNCERTAINTY | W, l_Ω, erasure work |
| P-4 | Are uncertainties propagated (force, θ, fit)? | C-UNCERTAINTY | W |
| P-5 | Are the force and field calibrations described? | C-UNCERTAINTY | F_Ω, SOT |
| P-6 | Is there a control where dissipation should be absent? | C-CONTROLS | Supp. Figs. 1, 4 |
| P-7 | Were selection effects controlled (which wells)? | C-CONTROLS | Wells #1–#10 |
| P-8 | Are ordinary alternatives tested? | C-CONTROLS | Out-of-phase signal |
| P-9 | Is each processing step described? | C-PROCESSING | Image fits |
| P-10 | Are unprocessed data available? | C-PROCESSING | Deposit |
| P-11 | Do results survive reasonable processing choices? | C-PROCESSING | Fits, DC tilt |
| P-12 | Is evidence proportionate to each large claim? | C-EVIDENCE | Erasure, projection |
| P-13 | Is there more than one independent line of evidence? | C-EVIDENCE | Stochastic dynamics |
| P-14 | Do conclusions match results in scope and strength? | C-EVIDENCE | Abstract, Discussion |
| P-15 | Does any value pass an established limit? | C-EVIDENCE | Values below k_BT ln2 |
| P-16 | Same samples and values everywhere? | C-CONSISTENCY | Wells, l_Ω |
| P-17 | Can quoted numbers be recomputed? | C-CONSISTENCY | Eqs., notes |
| P-18 | Do figures show what the text says? | C-CONSISTENCY | Figs. 3–6 |
| P-19 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 4, 5, Supp. 5 |
| P-20 | Is the number of independent units stated? | C-STATISTICS | Wells, cycles |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS | Agreement statements |
| P-22 | Are analysis choices disclosed? | C-STATISTICS | Omitted points, wells |
| P-23 | Does the scatter fit the measurement? | C-STATISTICS | Data and curves |
| P-24 | Is the displacement-from-gradient relation and lock-in phase convention stated, sign included? (benchmark: Embon et al. 2015, C-001) | ad hoc, technique 1 | p. 3–4 |
| P-25 | Is noise-assisted two-state response separated from single-well relaxation? (benchmark: Gammaitoni et al. 1998, C-009; abstract only, so partly unverified judgement) | ad hoc, technique 2 | Fig. 5 |
| P-26 | Do the fit formulae include the geometry of the measured work (projection angle)? (same benchmark, C-009; unverified judgement) | ad hoc, technique 2 | Eqs. (1), (2) |
| P-27 | Do simulation inputs reproduce the measured well separation? (benchmark: the paper's own Methods; unverified judgement) | ad hoc, technique 3 | Supp. Table 1 |
| P-28 | Is erasure cost given with success probability and finite-time bound? (benchmark: Proesmans et al. 2020, C-010) | ad hoc, technique 3 | Fig. 6b |
| P-29 | Is retention time reported together with switching energy? (benchmark: Gaudenzi et al. 2018, C-011) | ad hoc, technique 3 | Discussion |

## Part B: Reference triage

Record checks: `verify_citations.py` on all references with identifiers (DOIs looked up by this review), 26 December 2026.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [27] Gammaitoni 1998 | theoretical basis, Eqs. (1), (2) | pp. 7 | matches | none found | high |
| [17] Embon 2015 | basis of method | pp. 1–4, 10 | matches | none found | high |
| [26] Zeldov 1994 | force calibration | p. 3 | matches | none found | medium |
| Supp. [8] Proesmans 2020 | finite-time cost | Supp. Note 6 | matches | none found | medium |
| [20] Foltyn 2024 | comparison value | p. 1 | matches | none found | high |
| [21] Kalashnikov 2024 | comparison value | p. 1 | matches | none found | medium |
| [25] Halbertal 2016 | sensitivity value | p. 2 | matches | none found | medium |
| [13], [14], [19] | support for "no quantitative estimate" | p. 1 | match | none found | medium |
| [29] Saira 2020, [30] Gaudenzi 2018 | comparison | p. 8 | match | [30] has a correction (doi:10.1038/s41567-018-0140-x) | low |

Background, low priority: [1], [3], [4], [6]–[11], [15], [18], [22]–[24], [28], [31], [32], Supp. [3], [4] match their records. [2]: the identifier first tried by this review was wrong; the record found by title matches (doi:10.1038/s41467-023-40654-7). [5]: matches doi:10.1063/5.0282159 found by title (first identifier tried by this review was wrong). [12], [16] (book chapters), Supp. [1], [2], [5]–[7], [9] (textbook or repeats): not checked.

Incomplete or placeholder citations: none. The text cites "Refs. 21, 22" for the SOT microscope (p. 3), where [21] is the Josephson memory paper; [22], [23] are evidently meant.

Relevant work not cited: none named.
