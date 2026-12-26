# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: pulsed-field magnetotransport (items written), Hc2 extraction from resistive transitions (items written), normal-state resistivity fitting (items written), MBE superlattice growth (no new growth data in the paper; no items).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis code available or described well enough to redo? | C-AVAILABILITY | whole paper |
| P-2 | Are uncertainties stated, defined and carried into derived quantities? | C-UNCERTAINTY | Tc, Hc2, ξ0, TK |
| P-3 | Are alternatives to each headline interpretation tested by measurement? | C-CONTROLS | mechanism claims |
| P-4 | Is each processing step described and robust to choices? | C-PROCESSING | Figs. 4-8 |
| P-5 | Does the evidence match the size of the claim, with independent lines? | C-EVIDENCE | abstract, conclusions |
| P-6 | Do sample lists, values and figures agree throughout? | C-CONSISTENCY | whole paper |
| P-7 | Do plotted data scatter and spacing fit the measurement? | C-STATISTICS | Fig. 4a |
| P-8 | Is the number of independent samples per composition given? | C-STATISTICS | domes |
| P-9 | Is the resistive Hc2 shown to be the upper critical field and not a vortex-melting field? Benchmark: Grissonnanche et al., Nat. Commun. 5, 3280 (2014). | ad hoc | Figs. 5-8 |
| P-10 | Does the data reach the normal state within the measured field range at each temperature used for Hc2? Benchmark: Ando et al., Phys. Rev. B 60, 12475 (1999). | ad hoc | Figs. 2, 6 |
| P-11 | Is positive curvature separated from single-band causes before a multiband reading? Benchmark: Ando et al. (1999). | ad hoc | multiband claim |
| P-12 | Is Planckian dissipation shown by a scattering rate (slope with carrier density and mass)? Benchmark: Legros et al., Nat. Phys. 15, 142 (2019). | ad hoc | regime claims |
| P-13 | Are the Kondo fit form, exponent s and fit range stated and constrained? Benchmark: Goldhaber-Gordon et al., Phys. Rev. Lett. 81, 5225 (1998). | ad hoc | Eq. 1, Fig. 4 |

Dropped from the core cards: protection against expectation (blinding), which does not apply in a meaningful way to this transport study.

## Part B: Reference triage

Records were checked with `verify_citations.py` on DOIs found by Crossref lookup.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 37 Ando 1999 | natural-cuprate comparison, CDW statement | Intro | matches | high |
| 38 Balakirev 2006 | source of IMT doping 0.18 | p. 6 | matches | high |
| 39 Legros 2019 | IMT doping, Planckian | p. 6 | matches | high |
| 44 Campi 2024 | basis of Eq. 1 | p. 6 | matches | high |
| 46 Campi 2025 | multiband, reused Hc2 data | p. 8 | matches | high |
| 47 Campi 2026 | earlier Hc2 across the dome | p. 8 | DOI 10.1103/b858-n91p matches by title | high |
| 55 Valletta 2024 | BPV theory curves | Fig. 8, 9 | matches | high |
| 43 Logvenov 2023 | sample system | p. 2 | matches | medium |

Not cited but expected: Grissonnanche et al., Nat. Commun. 5, 3280 (2014), on resistive transitions and Hc2 in cuprates.

Background, low priority: refs 1-36, 40-42, 45, 48-54, 56-69. Records match except: 8 (year field differs), 53 (first-author name form). Ref 45's identifier was not confirmed in this phase. Ref 2 has no separate DOI found (not checked).

Citation-form problems in the text: the Chung theory is cited as [68] but is entry 69; "Ayres experimental results" is cited as [66,67] while the Ayres entries are 67 and 68; the Fig. 6 caption cites "Campi et al. [5]", and entry 5 is a 1996 EXAFS paper.
