# Checklist and reference triage

## Part A: Checklist

Techniques: thermal conductivity and thermal Hall (ad hoc items), magnetotransport two-band fit (ad hoc), BRT fitting (ad hoc).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | data statement |
| P-2 | Do values and samples agree across text, figures, SM? | C-CONSISTENCY | all |
| P-3 | Can derived numbers be recomputed? | C-CONSISTENCY | Figs. 2–4 |
| P-4 | Are there controls where the effect should be absent? | C-CONTROLS | Fig. S4 |
| P-5 | Are ordinary alternatives tested? | C-CONTROLS | κxy sign, gap fit |
| P-6 | Is every processing step described? | C-PROCESSING | antisymmetrization, subtraction |
| P-7 | Is evidence proportional to the claim; second independent line? | C-EVIDENCE | abstract |
| P-8 | Are sample numbers and repeats stated; scatter plausible? | C-STATISTICS | Figs. 2–4 |
| P-9 | Are uncertainties given and propagated? | C-UNCERTAINTY | all |
| P-10 | Is the low-T phonon law justified for a cold-worked sheet (dislocations)? | ad hoc; benchmark C-008 | Fig. 4b |
| P-11 | Is the sign of κxy separated from vortex-state and phonon Hall effects? | ad hoc; benchmarks C-010, C-013 | Figs. 2, 3, S4 |
| P-12 | Are the two-band "electron" parameters matched to the known Fermi surface? | ad hoc; benchmarks C-005, C-006 | Table I |
| P-13 | Is flux entry in a thin plate treated correctly? | ad hoc; benchmark C-009 | p.10 |

No core card dropped.

## Part B: Reference triage

Record check of all 67 references by `verify_citations.py`: 64 match, 2 flagged for year only ([15], [25]; background), 1 without identifier ([46], not checked). No notices reported.

| Ref | Role | Cited | Record | Priority |
|---|---|---|---|---|
| [33] Carlson | sole support for thermal two-gap evidence; number 0.07 | p.1, Table II, p.10 | matches | high |
| [34] Hafstrom | tunneling two-gap; number 0.19 | p.1, Table II | matches | high |
| [30] Mattheiss | Nb electronic structure; carrier number | p.1, p.2 | matches | high |
| [44] Fawcett | holes dominant | p.2 | matches | high |
| [37] Anderson | opposing result; refitted | p.1, p.10 | matches | high |
| [31] Shen | two-gap specific heat; Cp input | p.1, p.5 | matches | medium |
| [29] Checkelsky | κxy as multiband probe | p.1 | matches | medium |
| [43] BRT | theoretical basis | p.4 | matches | medium |
| [38] Almond; [59] Connolly; [61] Wasim | main-gap comparison, opposing views | p.1, p.4 | matches | medium |

Background (low): all others.

No placeholder citations. Relevant work not cited: Zarea, Ueki and Sauls, DFT–Eliashberg gap distribution on Nb's Fermi surface (C-007); Wasserbäch 1985, dislocation scattering of phonons in deformed Nb (C-008).
