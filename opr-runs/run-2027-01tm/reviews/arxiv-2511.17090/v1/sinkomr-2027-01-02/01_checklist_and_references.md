# Phase 1: Checklist and reference triage

## Part A: Checklist
Techniques that matter: low-temperature dc transport in dual-gated Hall bars (edge-channel identification); current-voltage hysteresis (memristor characterization). Ad hoc items were written for both. No user concerns. No core card dropped.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do quantities carry uncertainties, carried through? | C-UNCERTAINTY | Figs. 2, 4, 5 |
| P-3 | Are calibration and the measurement circuit described? | C-UNCERTAINTY | memristor mode |
| P-4 | Is there a control in which the effect should be absent? | C-CONTROLS | edge identification, memory |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | h/2e2, hysteresis |
| P-6 | Are processing steps (dV/dI, extraction) described? | C-PROCESSING | Figs. 2c-d, 4, 5b |
| P-7 | Is evidence in proportion, with independent lines? | C-EVIDENCE | coherent-state claims |
| P-8 | Do conclusions match results? | C-EVIDENCE | abstract, conclusion |
| P-9 | Do text, figures and captions agree? | C-CONSISTENCY | all |
| P-10 | Are numbers of devices and sweeps stated? | C-STATISTICS | all |
| P-11 | Is quantization shown as a gate plateau independent of length? | ad hoc; benchmark König et al. (C-015), Meyer et al. (C-001) | Fig. 5 |
| P-12 | Is edge transport confirmed in nonlocal configurations? | ad hoc; benchmark Roth et al. (C-014), Meyer et al. (C-001) | Figs. 2, 3, 5 |
| P-13 | Is residual bulk conduction separated from edge conduction? | ad hoc; benchmark Mueller et al. (C-005), Benlemqwanssa et al. (C-002) | Figs. 2-5 |
| P-14 | Are retention, endurance and cycle-to-cycle spread reported? | ad hoc; the review's judgement (recollection). Lanza et al. (C-013), abstract only, does not name these tests | memory claims |
| P-15 | Is the dependence of the loop on sweep rate or amplitude reported? | ad hoc; benchmark Chua (C-012) for the pinched loop; the rate test is the review's judgement (recollection) | memristor claims |

## Part B: Reference triage
Records were looked up with `verify_citations.py` on DOIs found by the reviewer (the paper gives none). Refs. 1 and 31 needed a second lookup by title; with DOIs 10.1109/TC.1984.1676483 and 10.1021/acsaelm.5c01472 they match. The "mismatch" on ref. 14 is a transliteration (König). Ref. 29: the paper prints "Benlenqwanssa", the Crossref record "Benlemqwanssa".

| Ref | Role | Cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 30 | main support: coherence length, 60 K, edge transport, gap | pp. 3, 4, 6, 13 | matches | none found | high |
| 20 | prior edge-state neuromorphic device | p. 3 | matches | none found | high |
| 19 | prior topological memristive device | p. 3 | matches | none found | high |
| 33 | coherence-length reduction | pp. 6, 9, 13 | matches | none found | medium |
| 38 | coherence length shorter than device | p. 9 | matches | none found | medium |
| 39 | coherence-length reduction | p. 13 | matches | none found | medium |
| 28, 32 | charge trapping at semiconductor/oxide interface | p. 4 | matches | none found | medium |
| 31 | intrinsic floating gate | p. 4 | matches (after title lookup) | none found | medium |
| 34, 35 | memristive floating-gate transistor scheme | p. 8 | matches | none found | medium |
| 26 | large inverted gap | p. 3 | matches | none found | low |

Background, low priority: refs 1-18, 21-25, 27, 29, 36, 37. Record 36 carries a publisher correction (doi:10.1038/s41586-021-03349-x); no claim leans on it. Refs 14, 17 and 29 were opened for checklist benchmarks and verdicts.

- Incomplete citations: ref. 1 lacks a volume; ref. 31 lacks volume and pages.
- Relevant uncited work: Lanza et al. 2019 on how to characterize resistive switching (C-013); Chua 2014 on the pinched-loop definition (C-012).
