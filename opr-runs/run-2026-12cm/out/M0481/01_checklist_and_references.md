# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: PL quenching as a probe of energy transfer; distance series with hBN spacers; gate-dependent PL and reflectance as a probe of interfacial doping. Ad hoc items were written for all three.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code behind the main results available? | C-AVAILABILITY | whole paper |
| P-2 | Do samples, values and figure references agree throughout? | C-CONSISTENCY | whole paper |
| P-3 | Can quoted numbers be recomputed from what is shown? | C-CONSISTENCY | pp. 6-10, Figs 3, 4, 6 |
| P-4 | Do figures show what the text says? | C-CONSISTENCY | Figs 2-6 |
| P-5 | Is there a control where the effect should be absent, and is it absent? | C-CONTROLS | Figs 2, 5, 6 |
| P-6 | Are alternatives for each headline interpretation tested by measurement? | C-CONTROLS | pp. 4-10 |
| P-7 | Is each conclusion stated no more strongly than its result? | C-EVIDENCE | abstract, p. 11 |
| P-8 | Does a second independent method support each headline claim? | C-EVIDENCE | pp. 4-10 |
| P-9 | Are processing and fitting steps described and robust? | C-PROCESSING | Figs 3b, 4, 6 |
| P-10 | How many independent devices and spots stand behind each result? | C-STATISTICS | all figures |
| P-11 | Does each quantity carry an uncertainty with a stated origin? | C-UNCERTAINTY | pp. 5-10 |
| P-12 | Are excitation wavelength, power and optical-interference effects controlled when PL ratios are read as rates? Benchmark: unverified judgement. | ad hoc (PL quenching) | Figs 2-4 |
| P-13 | Is energy transfer confirmed by a rate or lifetime measurement rather than intensity alone? Benchmark: unverified judgement. | ad hoc (PL quenching) | pp. 4-7 |
| P-14 | Is the distance law compared with theory for delocalised 2D excitons, not only for point emitters? Benchmark: Tebbe et al. (C-005), Selig et al. (C-006), Gaudreau et al. (C-004). | ad hoc (distance series) | Fig. 3b |
| P-15 | Are flake and spacer thicknesses measured and stated for every device? Benchmark: unverified judgement. | ad hoc (distance series) | Figs 2-6 |
| P-16 | Are gate capacitance and the neutrality criterion stated, and do reference regions agree with each other? Benchmark: unverified judgement. | ad hoc (gating) | Figs 5, 6 |
| P-17 | Are the proposed level alignment and occupations consistent with the direction of ground-state charge transfer? Benchmark: unverified judgement. | ad hoc (gating) | Fig. 6e |

No core card was dropped.

## Part B: Reference triage

Record check by `verify_citations.py` on 46 entries with a parsed DOI: no retraction or correction notice reported for any.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 31 | sole support: exfoliation size and SCO persistence | p. 3 | matches | high |
| 34 | SCO temperatures; acceptor dipoles; dry-transfer method | pp. 2, 4 | matches | high |
| 35 | exfoliation and SCO in thin flakes | pp. 2, 4, 7 | matches | high |
| 36, 37, 38 | theoretical basis of z^-4 | pp. 3, 6 | match | high |
| 42 | exciton size | p. 6 | matches | medium |
| 45 | MoS2 lifetime <10 ps | p. 6 | matches | high |
| 46 | B-exciton lifetime <2 ps | p. 6 | matches | medium |
| 47 | method: lifetime from linewidth | p. 6 | matches | medium |
| 48 | assignment of low-energy WSe2 lines | p. 7 | matches | medium |
| 49 | LS gap, Fe d character, band alignment | pp. 8, 10 | no DOI in paper (found 10.1088/1361-648X/ac0beb) | high |
| 50 | work functions | pp. 9, 10 | matches | high |

Background, low priority: refs 1-30, 32, 33, 39-41, 43, 44. Records: ref 15 lacks the year in the paper's list; the DOI of ref 24 is split across a line in the PDF and did not parse; refs 9 and 27 fall at page breaks and were not checked; ref 44 is a book, not checked.

Incomplete citations: ref 15 (no year). Citation numbers 22-24 are listed under "molecular magnetism" although ref 23 is, by title, about 2D magnetic crystals.

Relevant uncited work: none named.
