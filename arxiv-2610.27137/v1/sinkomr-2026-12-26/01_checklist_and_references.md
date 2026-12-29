# Checklist and reference triage

## Part A: Checklist

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis retrievable? | C-AVAILABILITY | Data statement, p. 5 |
| P-2 | Are analysis steps (fits, Γφ extraction, photon conversion, averaging) stated well enough to repeat? | C-AVAILABILITY, C-PROCESSING | pp. 3-4, 8-9 |
| P-3 | Do reported quantities carry uncertainties with a stated origin, carried through to derived numbers? | C-UNCERTAINTY | p. 3; Fig. 3 |
| P-4 | Are instruments calibrated in the sense the claims need (flux pulse, injected power at the device, gate fidelity)? | C-UNCERTAINTY | Figs. 1, 8; App. C |
| P-5 | Is there a comparison in which the effect should be absent (no noise, switch absent, pulsed against static)? | C-CONTROLS | p. 3 |
| P-6 | Are ordinary alternatives for each headline result tested? | C-CONTROLS | pp. 3-4 |
| P-7 | Do processing choices (delay times, echo or Ramsey, averaging window) leave the results unchanged? | C-PROCESSING | pp. 4, 9 |
| P-8 | Is the evidence in proportion to each claim, and does each concluding statement trace to a result? | C-EVIDENCE | Abstract; conclusion |
| P-9 | Does any value lie beyond an established limit (formula validity, device compression point)? | C-EVIDENCE | Eq. (1); Fig. 3b |
| P-10 | Do numbers agree between abstract, text, captions and figures, and can derived numbers be recomputed? | C-CONSISTENCY | whole paper |
| P-11 | Are separate measurements shown by separate data? | C-CONSISTENCY | Figs. 2, 7, 9 |
| P-12 | How many devices, qubits and repetitions stand behind each result? | C-STATISTICS | pp. 3-9 |
| P-13 | Does the scatter of the data fit the stated errors? | C-STATISTICS | Figs. 3, 7 |
| P-14 | Is the photon-number-from-dephasing relation applied with angular rates and inside its stated limit n ≪ 1, or with the full expression? Benchmark: Wang et al. 2019, Eq. (1) [C-002]; Clerk and Utami 2007, Eqs. (44) and (47) [C-003]. | ad hoc (dephasing thermometry) | Eq. (1), Fig. 3 |
| P-15 | Is the injected noise calibrated at the device and checked to act as thermal noise over the power range used? Benchmark: Yan et al. 2016, engineered thermal noise [C-007]. | ad hoc (noise injection) | Fig. 3, App. D |
| P-16 | Is the switch characterized at a drive level below its compression point, with the level at the device stated? Benchmark: Rosenthal et al. 2021, Supplement, 1 dB point near -98 dBm [C-001]. | ad hoc (switch characterization) | Fig. 1c |
| P-17 | Are insertion loss and switching time of the switch measured? Benchmark: Chapman et al. 2016 report both [C-004]. | ad hoc (switch characterization) | Fig. 1d |

No core card was dropped. Ad hoc items were written for dephasing-based photon thermometry, noise injection and cryogenic-switch characterization. Single-shot readout and e-f Rabi thermometry are covered by the core cards.

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 22 Rosenthal 2021 | source of bandwidth, contrast and compression numbers; prior use of the switch with a qubit | p. 2, p. 5 | matches | none seen | high |
| 20 Chapman 2016 | basis of the device | p. 2 | matches | none seen | medium |
| 27 Wang 2019 | procedure for noise injection and photon number; residual population | p. 3, p. 4 | matches | none seen | high |
| 29 Yan 2018 | basis of noise method | p. 4 | matches | none seen | medium |
| 30 Yan 2016 | procedure for noise injection | p. 4 | matches | none seen | medium |
| 25 Jin 2015 | comparison of residual population; basis of e-f method | p. 3, p. 7 | matches | none seen | medium |
| 31 Anferov 2024 | support for the higher-frequency outlook | p. 4 | matches | none seen | medium |

Background, low priority: 1-19, 21, 23, 24, 26, 28, 32-34. Refs. 2-4, 11-14, 17-19, 21 and 32 were looked up by identifier and match. The record for ref. 16 (Naaman et al. 2016) was checked under DOI 10.1063/1.4943602 and matches. Refs. 1, 5-10, 15, 23, 24, 26, 28, 33 and 34 were not checked. No DOIs are printed in the list.

Record notes from the printed list: ref. 1 gives the author as "G. Quantum"; ref. 34 lists an author as "D. S. I".

Incomplete or placeholder citations: none found. Ref. 10 is cited as "arXiv cond-mat/0507290".

Relevant work not cited: Clerk and Utami, Phys. Rev. A 75, 042302 (2007) [C-003] gives the thermal dephasing rate at arbitrary occupation, which the paper's range of photon numbers needs.
