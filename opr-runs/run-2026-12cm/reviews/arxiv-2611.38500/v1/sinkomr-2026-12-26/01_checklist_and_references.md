# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: solid-state electrochemistry (OCV, GITT, galvanostatic), acid-base titration, permeation cell, impedance, XRD, Raman, SEM/TEM. Ad hoc items are written for GITT/capacity, titration, thermodynamic exponent analysis, diffusion coefficients and structural characterisation. Card C-CONTROLS 2 (blinding) is dropped as not applicable.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | whole paper |
| P-2 | Do samples, values and units agree across text, figures and tables? | C-CONSISTENCY 1 | Figs. 2, 4; Tables S2-1, S4-1 |
| P-3 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | Table S2-1, γ, Deff |
| P-4 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 2a, 2g, S4-1, S4-6 |
| P-5 | Is there a control in which the effect is absent (identically processed graphite alone)? | C-CONTROLS 1 | Fig. 2a, Table S4-1 |
| P-6 | Are ordinary alternatives tested (Na metal, intercalation, co-intercalation, side reactions)? | C-CONTROLS 3 | Figs. 2, S4-3, S4-5 |
| P-7 | Is every processing step described (fit windows, blank, length in Deff)? | C-PROCESSING | Figs. 2, 4 |
| P-8 | Does evidence match the size of the claim, by more than one method? | C-EVIDENCE 1-3 | abstract, summary |
| P-9 | Are values beyond established limits (areal charge density, transport rate)? | C-EVIDENCE 4 | Table S2-1, Fig. 4 |
| P-10 | Number of independent samples, error bars, exclusions? | C-STATISTICS | Fig. 2a |
| P-11 | Uncertainties stated and propagated? | C-UNCERTAINTY | γ, 1/n, Deff, capacity |
| P-12 | Is reversible capacity shown (extraction as well as insertion), per electrode mass, with a stated voltage window? | ad hoc (benchmark: Kamiyama et al., doi:10.1002/anie.202013951) | Fig. 2b, S4-7 |
| P-13 | Is charge at 0 V vs Na separated from storage (Na metal deposition)? | ad hoc (same benchmark for plateau and window; otherwise judgement) | Fig. 2b |
| P-14 | Is residual Na metal excluded before titration? | ad hoc (benchmark: Gan et al., arXiv:2508.08806, methods) | titration |
| P-15 | Is an exponent fitted over a wide enough range, independent of rate? | ad hoc (unverified judgement) | Figs. 2c,e,g, S4-4 |
| P-16 | Are compared diffusion coefficients of the same kind (chemical vs self, same temperature)? | ad hoc (benchmark: Ohishi et al., doi:10.1021/acsphyschemau.1c00036) | p. 6 |

## Part B: Reference triage

Record checks were made with `verify_citations.py` in this run.

| Ref | Role; where | Record | Notices | Priority |
|---|---|---|---|---|
| 9 Maier 2013 | theory of exponents; p. 5 | matches | none found | high (not open) |
| 10 Fu 2014 | γ formula, theoretical basis; p. 5, SI 2 | matches | none found | high (not open) |
| 12 Chen & Maier 2017 | composite space-charge thermodynamics; p. 5 | matches (10.1039/C6CP08134G) | none found | high (download refused) |
| 16 Gan 2026 | NaC130 bound, graphite behaviour; pp. 2, 3 | matches (10.1002/anie.8139859) | none found | high (arXiv:2508.08806) |
| 17 Chen 2016 | precedent, Ag+ Deff; pp. 2, 6-7 | matches | correction doi:10.1038/nature20143 | high (not open) |
| 20 Ohishi 2022 | hard-carbon D; p. 6 | matches | none found | high |
| 21 Ledwoch 2022 | hard-carbon D; p. 6 | matches | none found | high (host unreachable) |
| 13 Xiao 2024 | job-sharing background; p. 2 | matches | none found | medium (arXiv:2303.10284) |
| 22 Koganei 2014 | anisotropy of β″; p. 7 | title found by search; doi:10.1016/j.ssi.2014.09.003 (Phase 7) | not checked | medium (not open) |
| 4 Li 2024 | progress background; p. 1 | matches | correction doi:10.1038/s41560-024-01459-0 | low |
| 11 Chen & Maier 2018 | background; p. 2 | matches | corrections doi:10.1038/s41560-018-0154-8, doi:10.1038/s41560-018-0111-6 | low |

Background, low priority: 1, 2, 3, 5, 6, 7, 8, 14, 15 (records match); 18 (identifier not established, not checked); 19 (book, not checked).

- **Incomplete citations:** SI part 3 note ②, "M. Barsoum, … 25 4393–4400 (1990)", lacks the journal name.
- **Relevant work not cited:** Kamiyama et al., Angew. Chem. Int. Ed. 2021 (doi:10.1002/anie.202013951), a hard carbon with 478 mAh/g, bears directly on "comparable with the best values of hard carbon".
