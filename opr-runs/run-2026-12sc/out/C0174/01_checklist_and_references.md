# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: (i) cryogenic four-port S-parameter measurement with fixture compensation, (ii) multisection coupled-line hybrid design, (iii) 2SB receiver image-rejection measurement. Ad hoc items are written for all three.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data behind Figs. 6–8 available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Are model and analysis described well enough to redo? | C-AVAILABILITY 2 | §II-B, §IV |
| P-3 | Do headline quantities carry uncertainties with a stated origin? | C-UNCERTAINTY 1 | Figs. 6–8 |
| P-4 | Are calibration uncertainties carried into imbalance and IRR? | C-UNCERTAINTY 2 | §IV |
| P-5 | Is each calibration described and validated? | C-UNCERTAINTY 3 | §IV-A |
| P-6 | Is there a control in which the claimed effect is absent (e.g. thru, or receiver with a reference hybrid)? | C-CONTROLS 1 | §IV |
| P-7 | Are ordinary alternatives to the headline interpretations tested? | C-CONTROLS 3 | §IV-B, §V |
| P-8 | Is each processing step described? | C-PROCESSING 1 | Figs. 6–8 |
| P-9 | Do features survive reasonable processing choices; are raw data shown? | C-PROCESSING 2, 3 | Fig. 6 |
| P-10 | Do independent lines of evidence support the headline claims? | C-EVIDENCE 2 | §IV |
| P-11 | Is each abstract and conclusion statement matched by a result, no more strongly? | C-EVIDENCE 3 | Abstract, §V |
| P-12 | Does any value lie beyond an established limit? | C-EVIDENCE 4 | Tables, figures |
| P-13 | Same values and units everywhere? | C-CONSISTENCY 1 | whole paper |
| P-14 | Can quoted numbers and equations be recomputed? | C-CONSISTENCY 2 | Eqs. 1–17, Tables |
| P-15 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 4, 6–8 |
| P-16 | How many devices and cooldowns stand behind the results? | C-STATISTICS 1 | §III–IV |
| P-17 | Are the averaging and "nearly the entire band" choices stated? | C-STATISTICS 3 | §IV-B |
| P-18 | Is the fixture compensation checked on a known device at the cold plane, not only on the standard used to derive it? (unverified judgement: standard VNA practice) | ad hoc | §IV-A |
| P-19 | Is the measured loss closed against reflection, isolation and expected conductor and dielectric loss? (unverified judgement) | ad hoc | Figs. 6, 7 |
| P-20 | Is the measured hybrid compared with the ideal synthesis it approximates? Benchmark: Cristal and Young tables [30] (C-009) | ad hoc | §II, Fig. 6 |
| P-21 | Are reflections in the IF chain separated from hybrid imbalance as a limit on IRR? Benchmark: Hesper et al. 2017 [19] (C-004) | ad hoc | §IV-B |
| P-22 | Are the image-rejection formulas and their inputs given correctly? Benchmark: definitions of M_U, M_L, M_DSB in the paper itself; algebra | ad hoc | Eqs. 16–17 |

Card items dropped: C-CONTROLS 2 (blinding and randomisation), C-CONSISTENCY 4 (no panels presented as separate samples), C-STATISTICS 2 and 4 (no significance tests; scatter item covered by P-3).

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [10] Carpenter et al. | source of the 4–20 GHz requirement | §I | matches (arXiv record year 2022, cited 2023) | none found | medium |
| [11] ALMA technical requirements | source of IRR requirement numbers | §I | not checked (no identifier) | — | medium |
| [12] Rashid et al. 2014 | prior hybrid, calibration method, comparison | §I, II, IV, Table III | matches | none found | high |
| [13] Billade et al. 2012 | prior hybrid | §I, II | matches | none found | medium |
| [18] Khudchenko et al. 2017 | reflections limit IRR; comparison | §II, IV, Table III | matches | none found | high |
| [19] Hesper et al. 2017 | reflections limit IRR; comparison | §II, IV, Table III | matches | none found | high |
| [20] Khudchenko et al. 2023 | reflection-induced structure | §II, IV | matches | none found | high |
| [30] Cristal and Young 1965 | basis of synthesis | §II-A | matches | none found | high |
| [41] Kerr et al., ALMA Memo 357 | basis of IRR method | §IV-B | not checked (no identifier) | — | high |
| [42] Hesper et al. 2022 | comparison, 4–20 GHz | Table III, §IV-B | not checked (no identifier) | — | medium |
| [29] Khaira et al. 2022 | tandem couplers; prior superconducting hybrid | §II-A | matches | none found | medium |
| [15] Malo-Gomez et al. 2009 | cryogenic hybrid performance | §I, II-A | matches | none found | low |

Background, low priority: [1]–[9], [14], [16], [17], [21]–[28], [31]–[40]; [14] and [37] match their records; the others were not checked (no DOI or arXiv identifier in the list; [21]–[28] carry publisher URLs only). Notices were looked for only through the record lookup on DOIs.

- Placeholder citations: none. "[41]" is given as "Kerr, Pan, Effland, Alma memo 357".
- Uncited relevant work: none named.
