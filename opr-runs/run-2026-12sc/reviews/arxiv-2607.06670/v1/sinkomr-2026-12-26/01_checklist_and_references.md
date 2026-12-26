# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques used: Dayem-bridge switching-current thermometry; transmon excited-state-population thermometry; transmon T1 and T2 Ramsey. Ad hoc items were written for all three (the third as one item).

Core-card items dropped: C-CONTROLS 2 (randomization and blinding, not a meaningful expectation for a temperature sweep; selection of qubits and of the displayed thermometer is covered under P-12) and C-CONSISTENCY 4 (no two panels are presented as separate measurements of the same trace).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the results available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | p. 3 |
| P-3 | Does each temperature, Ic, Tc and coherence value carry an uncertainty? | C-UNCERTAINTY | Figs. 2–4 |
| P-4 | Are calibration uncertainties (Tc, Ic(0), model form) carried into T_inferred? | C-UNCERTAINTY | Figs. 3, 4 |
| P-5 | Is the calibration of each thermometer and reference described? | C-UNCERTAINTY | p. 3 |
| P-6 | Is there a comparison where each claimed effect should be absent? | C-CONTROLS | Fig. 5 |
| P-7 | Are the ordinary alternatives to each headline interpretation tested? | C-CONTROLS | Figs. 2–4 |
| P-8 | Is every processing step (Ic extraction, T inversion, Pe extraction) described? | C-PROCESSING | p. 3–4 |
| P-9 | Are unprocessed data shown for headline results? | C-PROCESSING | Fig. 2 |
| P-10 | Do the features survive reasonable processing choices? | C-PROCESSING | Ic extraction |
| P-11 | Is the number of independent devices, qubits and repeats stated? | C-STATISTICS | Figs. 2–5 |
| P-12 | Are selections (10 of 16 qubits, 2 of 10, one thermometer shown) disclosed and justified? | C-STATISTICS | p. 3–4 |
| P-13 | Are effect sizes and intervals given, not only thresholds? | C-STATISTICS | Fig. 5 |
| P-14 | Is the scatter what the measurement should give? | C-STATISTICS | Fig. 2b, 2c, Fig. 4 |
| P-15 | Do values agree across abstract, text, captions and figures? | C-CONSISTENCY | all |
| P-16 | Can quoted numbers be recomputed? | C-CONSISTENCY | p. 3–6 |
| P-17 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2–5 |
| P-18 | Is the evidence in proportion to each claim, with independent lines of support? | C-EVIDENCE | abstract, conclusion |
| P-19 | Are conclusions stated no more strongly than the results? | C-EVIDENCE | abstract, conclusion |
| P-20 | Does any value lie beyond an established limit? | C-EVIDENCE | Fig. 4 |
| P-21 | Is Ic defined statistically (switching probability, ramp rate, number of events)? | ad hoc (switching thermometry; benchmark Zgirski et al. 2018, arXiv:1704.04762) | p. 3 |
| P-22 | Is each thermometer calibrated against a reference thermometer on the device itself? | ad hoc (same benchmark) | p. 3 |
| P-23 | Is self-heating of the bridge tested (duty cycle, repetition rate)? | ad hoc (same benchmark) | Figs. 2, 5 |
| P-24 | Is the current–temperature law matched to the bridge length relative to the coherence length? | ad hoc (switching thermometry; benchmarks Greco et al. 2023, arXiv:2306.12765; Battisti et al. 2023, arXiv:2312.04331) | Eq. 1 |
| P-25 | Is the excited-state population measured with a protocol that separates it from readout error, with a stated resolution floor? | ad hoc (qubit thermometry; benchmark Jin et al. 2015, arXiv:1412.2772) | Fig. 4 |
| P-26 | Are qubit frequencies given so T_eff can be checked? | ad hoc (qubit thermometry; same benchmark) | p. 4 |
| P-27 | Are coherence times repeated enough to separate temperature from drift and qubit-to-qubit spread? | ad hoc (coherence; unverified judgement) | Figs. 3, 5 |

## Part B: Reference triage

Record check: `verify_citations.py`, with Crossref for the items it did not resolve. The paper prints no DOIs; identifiers were assigned from the journal coordinates.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [21] Bardeen 1962 | theoretical basis of the calibration law | p. 2 | matches | none found | high |
| [18] Zgirski et al. 2018 | method basis; pulsed scheme; prior thermometry | p. 1, 2, 3, 6 | matches | none found | high |
| [6] Jin et al. 2015 | basis of qubit thermometry; thermal effects on qubits | p. 1 | matches | none found | high |
| [10] Lvov et al. 2025 | limits of qubit thermometry | p. 1 | matches | none found | medium |
| [25] Lachman et al. 2015 | precedent for the readout circuit | p. 3 | matches | none found | medium |
| [13] Karkare et al. 2013 | one of three supports for Coulomb blockade thermometry | p. 1 | matches (J. Appl. Phys. 113, 104904 is a GaAs photocathode paper) | correction (doi:10.1063/1.4914297) | medium |
| [8] Courts and Krause 2008 | RuOx thermometer | p. 1 | matches (doi:10.1063/1.2908694) | none found | low |
| [20] Norowski et al. 2026 | prior DB thermometry | p. 2 | matches (doi:10.1103/wsqx-9bgf) | none found | low |

Background, low priority: [1]–[5], [7], [9], [11], [12], [14]–[17], [19], [22], [23], [26] (records match; [5] prints the first author as "J. J. Koch"; [24] is a vendor web page, not checked).

Incomplete or placeholder citations: none found.

Relevant work not cited: work on the current–phase relation of short weak links (Kulik–Omelyanchuk theory, as used for Dayem bridges in Greco et al. 2023, arXiv:2306.12765), which a reader would expect beside Eq. 1.
