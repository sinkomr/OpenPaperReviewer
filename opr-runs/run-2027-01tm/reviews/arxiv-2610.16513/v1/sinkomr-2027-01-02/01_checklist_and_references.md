# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply). No item was dropped except C-CONSISTENCY 4 duplicate-data checks beyond visual comparison, which is kept as P-4, and randomization/blinding (C-CONTROLS 2), which does not apply to a single-sample spectroscopy run and is folded into P-6.

| Id | Question | Source | Applies |
|---|---|---|---|
| P-1 | Same samples and values everywhere? | C-CONSISTENCY 1 | abstract, text, figures, SI |
| P-2 | Quoted derived numbers recomputable? | C-CONSISTENCY 2 | p. 9, SI pp. 22-23, Eq. 1 |
| P-3 | Figures show what the text says? | C-CONSISTENCY 3 | Figs. 2-5, S1-S8 |
| P-4 | Separate measurements show separate data? | C-CONSISTENCY 4 | Figs. 2a/3b/4c/S2a/S4b |
| P-5 | A control where the effect should be absent? | C-CONTROLS 1 | pump-induced shift |
| P-6 | Ordinary alternatives tested by measurement, analysis choices fixed or disclosed? | C-CONTROLS 2, 3 | Fig. 4, SI pp. 24-26 |
| P-7 | Exceptional claims backed by stronger evidence? | C-EVIDENCE 1 | contraction, mechanism |
| P-8 | Independent lines of evidence per headline claim? | C-EVIDENCE 2 | all headline claims |
| P-9 | Conclusions no stronger than results? | C-EVIDENCE 3 | abstract, p. 11 |
| P-10 | Any value beyond established limits? | C-EVIDENCE 4 | strain within 1 ps |
| P-11 | Processing steps described and robust, raw data visible? | C-PROCESSING 1-3 | MDC fits, Te fits, XRD |
| P-12 | Number of independent samples and runs stated? | C-STATISTICS 1, 3 | XRD, tr-ARPES |
| P-13 | Effect sizes with uncertainties; scatter consistent? | C-STATISTICS 2, 4 | δk, δX̄, ∆a, Te |
| P-14 | Uncertainties stated and carried through? | C-UNCERTAINTY 1, 2 | a, ac, ∆k, ∆a |
| P-15 | Calibrations described (XRD angle, momentum, time zero, temperature)? | C-UNCERTAINTY 3 | Methods |
| P-16 | Data and code available? | C-AVAILABILITY 1, 2 | whole paper |

Techniques with ad hoc items: tr-ARPES as a strain gauge; ultrafast lattice response; excited-state DFT. XRD is covered by the core cards.

| Id | Question | Source (benchmark) | Applies |
|---|---|---|---|
| P-17 | Is the assumed strain geometry compatible with a pump footprint much larger than the absorption depth? | ad hoc: Mattern et al., arXiv:2302.14116 | p. 7, p. 9 |
| P-18 | Are pump-induced surface fields (photovoltage, space charge) tested, including at negative delays? | ad hoc: Boschini et al., arXiv:2309.03935; Yang et al., arXiv:1312.1392 | SI pp. 24-26 |
| P-19 | Is the equilibrium relation used to convert a spectral shift into a structural quantity valid out of equilibrium? | ad hoc: Wojek et al., arXiv:1401.6643 | Fig. 4b, p. 9 |
| P-20 | Is the absorbed energy density, and from it the lattice temperature rise, estimated? | ad hoc: Mogi et al., arXiv:2410.22621 (unverified as a general standard; used as a comparison) | p. 5-9 |
| P-21 | Are the excited-state DFT settings (spin-orbit coupling, convergence, excitation density matched to experiment) stated, and the band inversion shown? | ad hoc: unverified judgement | Methods, Fig. 5 |

## Part B: Reference triage

Record check by `verify_citations.py` on 2027-01-02. No retraction or correction notice was reported for any record. DOIs were supplied by the reviewer for the lookup; the paper prints none.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [22] Dziawa 2012 | orbital character, TCI basis | p. 2, 10 | matches | medium |
| [24] Preier 1979 | source of PbSe a(T) in Eq. 1 | p. 3, 12 | matches | medium |
| [26] Wojek 2014 | source of ∆k data and Tc; theory basis | p. 3, 4, 7 | matches | high |
| [27] Wojek 2015 | phase diagram Fig. 1b | p. 3 | matches | high |
| [28] Mogi 2024 | earlier tr-ARPES null result; Bi-doped transition | p. 3, 5 | matches | high |
| [29] Mandal 2017 | Bi-doping converts to Z2 TI | p. 3 | matches | low |
| [30]-[34] | earlier optically induced contraction | p. 9 | [30]-[33] match; [34] not checked (no DOI in paper; the DOI tried was not found) | medium (30, 31) / low |
| [35] Raty 2019 | metavalent bonding | p. 10 | matches | low |
| [38] Lent 1986 | tight-binding parameters | p. 12 | not checked | low |

Background, low priority: [1]-[21], [23], [25], [36], [37], [39]-[43]; [16] (Thomsen 1986), [23], [25], [37] and the SI's Boschini review match their records; the rest were not checked.

Incomplete or placeholder citations: none found. SI citation numbers [1]-[4] are a separate list and are consistent.

Uncited relevant work: Yang et al., "Electron propagation from a photo-excited surface" (arXiv:1312.1392), bears on the SI's photovoltage argument.
