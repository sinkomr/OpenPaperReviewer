# Phase 1: Checklist and reference triage

## A. Checklist

Techniques with ad hoc items: resistive/magnetic demonstration of superconductivity, specific heat, XRD/composition, calculated band topology. Benchmarks are works the paper itself cites, verified in Phase 7.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | p. 11 |
| P-2 | Do reported values carry uncertainties? | C-UNCERTAINTY | Table I, Tc, x |
| P-3 | Is there a control without Se (same growth)? | C-CONTROLS | Sec. IV.A |
| P-4 | Are ordinary alternatives (Te vacancies, filaments) tested? | C-CONTROLS | Sec. IV.A |
| P-5 | Are fits and thresholds described and applied as stated? | C-PROCESSING | Fig. 2b, Fig. 4 |
| P-6 | Is the evidence proportional to "unconventional" and "topological"? | C-EVIDENCE | p. 4, Summary |
| P-7 | Do values agree between figures, table and text? | C-CONSISTENCY | throughout |
| P-8 | Can derived numbers be recomputed? | C-CONSISTENCY | Table I |
| P-9 | How many crystals per composition? | C-STATISTICS | Fig. 2, 3 |
| P-10 | Is a superconducting volume fraction given from shielding with known field? | ad hoc; benchmark: Correa et al. 2022 [7] of the paper, which gives one | Fig. 2c inset |
| P-11 | Is the specific heat near Tc shown with enough resolution to test a jump? | ad hoc; benchmark: Zhu, Lei, Petrovic 2011 [62], which shows ΔC/γTc | Fig. 4 |
| P-12 | Are lattice parameters against x reported to show Se incorporation? | ad hoc; unverified judgement | Fig. 2a |
| P-13 | Are topological statements limited to what a virtual-crystal calculation shows? | ad hoc; unverified judgement | Figs. 9, 10, 12 |

No core card was dropped.

## B. Reference triage

Record check by DOI or arXiv lookup (scripts/verify_citations.py) in this run.

| Ref | Role | Cited for | Record | Notices | Priority |
|---|---|---|---|---|---|
| [15] Correa 2023 | source of Table I numbers; alternative origin of SC | ZrTe1.8 SC at 3.2 K | matches | none reported | high |
| [21] Zhu 2023 | comparison for Z2 and dome | pressure SC, invariants | matches | none reported | high |
| [18] Muhammad 2020 | semiconductor boundary | SM to semiconductor | matches | none reported | high |
| [7] Correa 2022 | λ comparison | same-class λ | matches | none reported | medium |
| [62] Zhu 2011 | λ comparison, µ* | same-class λ | matches | none reported | medium |
| [17] Zhu 2016 | analogy | ZrTe3−xSex SC | matches | none reported | medium |
| [8] de Faria 2024 | sole support for "ZrTe2 exclusive" behaviour | specific heat | matches | none reported | medium |
| [56] Sun 2021 | FeSe1−xSx; also cited for Td-MoTe2 | chemical pressure | matches | none reported | medium |
| [63] Tian 2020 | nodal line in ZrTe2 | band structure | matches | none reported | medium |
| [53] Hinlopen 2024 | cited for the CDW state (opened in Phase 7) | pressure study of TiSe2 | matches | none reported | medium |
| [14] Kar 2020 | DOS comparison | GGA-PBE | matches | none reported | low |

Background, low priority: all other references [1]–[94]. Lookups matched the records; [92] is cited with year 2026 against a 2025 arXiv record; [47] is a web link, not checked.

Placeholders: none found; [47] is presented as supplementary material but links to a general software tutorial. Uncited work: none named.
