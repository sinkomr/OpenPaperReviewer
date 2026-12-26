# Phase 1: Checklist and reference triage

## A. Checklist

Techniques behind the headline: single-shot FEL-pump / ultrafast electron diffraction (UED) probe; Bragg-peak and diffuse-scattering fitting; TTM-MD simulation. Ad hoc items are written for the first two and the third.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis code available or described well enough to repeat? | C-AVAILABILITY | Methods |
| P-2 | Do reported quantities carry uncertainties, carried into derived values? | C-UNCERTAINTY | fits, fractions, period |
| P-3 | Are pump fluence, time resolution and detector response calibrated and stated? | C-UNCERTAINTY | Setup |
| P-4 | Is there a control where recrystallization should be absent? | C-CONTROLS | c-Au / p-Au |
| P-5 | Is each ordinary alternative for the oscillation tested by measurement? | C-CONTROLS | Fig. 2f, 3 |
| P-6 | Is every processing step described and robust? | C-PROCESSING | fits, S(q) |
| P-7 | Is the evidence strong enough for the tier-3 claims; more than one independent line? | C-EVIDENCE | abstract, conclusions |
| P-8 | Do conclusions match results without overstatement? | C-EVIDENCE | abstract, conclusions |
| P-9 | Are values and conditions consistent between text, methods, SI and figures? | C-CONSISTENCY | throughout |
| P-10 | Are shots per delay, replication and scatter adequate? | C-STATISTICS | Figs. 2, 3 |
| P-11 | Does the diffracted-intensity budget (fraction of probe on each region) allow the observed signal size? | ad hoc (UED; kinematic sum over probed area; no outside benchmark, a matter of arithmetic) | Figs. 2, 3; SI 1.3 |
| P-12 | Can coherent lattice motion change single-crystal Bragg intensity with no phase change (excitation error)? | ad hoc (UED; benchmark: Wei et al., Struct. Dyn. 2017, C-002) | Fig. 2f |
| P-13 | Is the delay sampling dense enough to fix the oscillation period and shape? | ad hoc (time-resolved sampling; Nyquist criterion, judgement) | Figs. 2, 3 |
| P-14 | Do simulated observables correspond to the measured ones (geometry, size, period)? | ad hoc (simulation-experiment comparison, judgement) | Fig. 4 |

No core card was dropped. Items on randomisation and blinding (C-CONTROLS 2) do not apply to this design.

## B. Reference triage

| Ref | Role | Cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [11] Mo et al. 2018 | source of the coexistence regime, thresholds; theoretical basis | pp. 4, 7, SI | matches | none found | high |
| Chen et al. 2011 (PNAS 108, 18887; cited in SI 2.4) | earlier observation on the same phenomenon | SI p. 15 | matches | none found | high |
| [20] Seah & Dench 1979 | source of the 17 nm mean free path | p. 3 | matches | none found | medium |
| [35] Wu et al. 2022 | support for T = 2d/v | p. 4 | matches | none found | low |
| [31] Nicoul et al. 2011 | sound velocity 3390 m/s | p. 4, SI | matches | none found | medium |
| [36] Musumeci et al. 2010 | Debye-Waller interpretation | p. 5 | matches | none found | low |
| [37] Ivanov & Zhigilei 2003 | simulation method; pressure and phase stability | pp. 8, 17 | matches | none found | medium |

Other references ([1]-[10], [12]-[19], [21]-[30], [32]-[34], [38]-[59] and the SI list) are background or method citations; they are listed without DOI or arXiv identifier in the paper and were not record-checked.

(Phase 7 read the abstract of [36], C-008.)

**Incomplete citations:** the SI list of five references (SI p. 14) is partly without article numbers; SI 1.2 cites "Mo et al., Science 1451, 360" with volume and page transposed (cosmetic).

**Relevant work not cited:** none beyond the point that Chen et al. 2011, cited only in the SI for a thickness-period comparison, reports picosecond melting and recrystallization of single-crystal gold (C-001).
