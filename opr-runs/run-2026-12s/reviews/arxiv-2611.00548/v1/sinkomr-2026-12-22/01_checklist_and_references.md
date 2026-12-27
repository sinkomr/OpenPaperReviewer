# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: ARPES (including photon-energy and temperature dependence), core-level photoemission, XRD composition, Hall transport. Ad hoc items written for ARPES, XPS and Hall/magnetism.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data, processing code and supplement available? | C-AVAILABILITY | whole paper |
| P-2 | Do x, p, energy shifts and TC carry uncertainties and calibration? | C-UNCERTAINTY | Figs. 6, 9 |
| P-3 | Are there controls (undoped or non-magnetic reference, repeat on warming/cooling, EF reference vs T)? | C-CONTROLS | Secs. 3, 4 |
| P-4 | Is the processing of EDCs, kz maps and drawn guides described? | C-PROCESSING | Figs. 4, 7, 9 |
| P-5 | Is the evidence proportionate to a topological identification? | C-EVIDENCE | abstract, conclusions |
| P-6 | Do text, captions, figures and supplement agree? | C-CONSISTENCY | whole paper |
| P-7 | Sample count and replication for composition trends? | C-STATISTICS | Figs. 6, 7 |
| P-8 | Is surface versus bulk assignment made with a kz analysis covering a Brillouin zone and peak positions? | ad hoc (ARPES; Wimmer et al. 2021, doi:10.1002/adma.202102935) | Figs. 3, 4, S1 |
| P-9 | Is a Dirac point above EF located by fitting, or by a method that reaches unoccupied states? | ad hoc (ARPES; same benchmark) | Fig. 7 |
| P-10 | Does the photon-energy range have the depth sensitivity claimed? | ad hoc (photoemission; Seah and Dench 1979, doi:10.1002/sia.740010103) | Sec. 3.1 |
| P-11 | Are core levels assigned consistently with tabulated binding energies? | ad hoc (XPS; XrayDB tabulation) | Fig. 2a |
| P-12 | Can a Weyl Fermi arc be seen on the measured surface at the measured filling? | ad hoc (ARPES; Zhou et al. 2020, doi:10.1103/PhysRevB.102.085114) | Fig. 2b |
| P-13 | Are TC values assigned by a stated criterion from magnetization or Hall data? | ad hoc (magnetotransport; Levy et al. 2023, doi:10.1038/s41598-023-34585-y) | Figs. 8, 9h |

No core card was dropped.

## Part B: Reference triage

Records of all 43 references were looked up (Crossref, then `verify_citations.py`): 42 matched, 1 lookup failed on the first pass (not one of the deep-dive set); no correction or retraction notice was reported. Ref. 41 is cited without a journal.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 13 | source of 120 meV number; support for TI and for arrow notation | pp.4, 7, 8, 12 | matches | high |
| 16 | benchmark for MTI comparison and hole pocket | pp.3, 7, 8 | matches | high |
| 18, 19, 27 | "observed" Fermi arcs; 18 and 24 predictions | p.7 | matches | high |
| 28, 29 | TC > 100 K; TC1 and TC2 expected values | pp.4, 6, 14 | matches | high |
| 33, 34 | disorder dissolves Fermi arcs | p.8 | matches | medium |
| 21, 23 | literature on triviality | pp.3, 4 | matches | medium |
| 38 | temperature evolution of MnBi2Te4 | p.13 | matches | medium |
| 40 | short-range order above TC | p.15 | matches | medium |
| 31 | blue points of Fig. 6 (caption); "trivial" (p.4) | pp.4, 11 | matches | medium |

Background (low): 1–12, 14, 15, 17, 20, 22, 24–26, 30, 32, 35–37, 39, 41–43. None reported as retracted.

Incomplete or odd citations: Fig. 6 caption cites "ref. 31" for the authors' own films (ref. 31 is work on Mn(SbxBi1-x)2Te4 bulk crystals); the text on the same page cites "refs. 30 and 31".

Relevant uncited work: none named.
