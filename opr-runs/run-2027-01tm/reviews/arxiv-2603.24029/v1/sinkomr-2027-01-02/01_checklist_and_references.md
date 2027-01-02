# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards used: all seven. Dropped item: C-CONTROLS 2 (blinding and randomization). Techniques: ST-FMR with angular dependence (ad hoc items written), STEM/EDX (no ad hoc items; not headline).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | whole paper |
| P-2 | Does each quantity carry an uncertainty with its origin? | C-UNCERTAINTY | Sec. III, Fig. 4 |
| P-3 | Are model assumptions carried into the uncertainties? | C-UNCERTAINTY | Fig. 4 |
| P-4 | Are calibrations (Meff, Irf, AMR, thickness) described? | C-UNCERTAINTY | Sec. II |
| P-5 | Is there a control where the claimed effect should be absent? | C-CONTROLS | Sec. III |
| P-6 | Is each alternative to a headline interpretation tested by measurement? | C-CONTROLS | Sec. III |
| P-7 | Is every processing and fitting step described? | C-PROCESSING | Fig. 3 |
| P-8 | Are raw data shown for headline results? | C-PROCESSING | Figs. 2, 3 |
| P-9 | Do results survive reasonable changes of fit model? | C-PROCESSING | Fig. 3 |
| P-10 | Do conclusions match results? | C-EVIDENCE | abstract, Sec. IV |
| P-11 | Is there a second independent kind of measurement per headline claim? | C-EVIDENCE | whole paper |
| P-12 | Do values exceed established limits without comment? | C-EVIDENCE | Fig. 4 |
| P-13 | Are sample lists and values consistent? | C-CONSISTENCY | whole paper |
| P-14 | Can derived numbers be recomputed? | C-CONSISTENCY | Sec. III |
| P-15 | Do figures show what the text says, and distinct data? | C-CONSISTENCY | Figs. 2-5 |
| P-16 | Number of independent devices stated? | C-STATISTICS | Sec. III |
| P-17 | Does scatter fit the stated noise; are residuals structureless? | C-STATISTICS | Fig. 3 |
| P-18 | Is V_S/V_A converted to torque ratio with the sqrt(1+Meff/Hr) factor? | ad hoc; benchmark Liu et al., PRL 106, 036601 (2011) | Eqs. (2),(3), Fig. 4 |
| P-19 | Is a perpendicular (out-of-plane) rf Oersted field excluded as the source of a field-even symmetric term? | ad hoc; same benchmark | Eqs. (6),(8) |
| P-20 | Are spin-pumping and resonant-heating (Nernst) voltages, which share the ST-FMR angular dependence, quantified? | ad hoc; benchmark Karimeddiny et al., Phys. Rev. Applied 14, 024024 (2020) | Fig. 3 |
| P-21 | Is an MSHE assignment tested by reversing the octupole and seeing the torque change sign? | ad hoc; benchmark Kondou et al., Nat. Commun. 12, 6491 (2021) | Sec. III |
| P-22 | Are SHE/SSW taken as equal between crystal orientations justified given anisotropy? | ad hoc; benchmark Zhang et al., PRB 95, 075128 (2017) | Sec. III |

## Part B: Reference triage

All records with DOIs were checked with `verify_citations.py` (Phase 1 run). DOIs were assigned by this review, not printed in the paper; four of my first guesses ([35], [36], [42], [43]) were wrong and were replaced by the correct records, which match.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [30] Hazra | basis of Eqs. (2),(3); SSW picture; "solely SSW" | pp. 1-4 | matches | none | high |
| [28] Kondou | MSHE FL; 2% estimate; comparison | pp. 1-4 | matches | none | high |
| [37] Liu | ST-FMR method and Eq. (1) | p. 2 | matches | none | high |
| [44] Zhang | "weak spin-orbit coupling" of Mn3Ge | p. 4 | matches | none | high |
| [32], [33] Saidaoui | when SSW is pronounced | p. 4 | matches | none | medium |
| [40]-[43] | SSW observed in NM/FM heterostructures | p. 4 | match | none | medium |
| [26] Zhou | Mn3Ge low-current switching; Mn3Ge measurements | pp. 1, 4 | matches | none | medium |
| [24] Hu, [25] Cao | switching current density | p. 1 | match | none | medium |
| [38] Wang | Eqs. and prior z-polarization measurements | pp. 2, 4 | matches | none | medium |
| [39] Narita | voltage steps as octupole reversal | p. 2 | matches | none | medium |
| [18] Kimata | MSHE background | pp. 1, 3 | matches | correction (doi:10.1038/s41586-019-0907-y) | low |

Background, low priority: [1]-[17], [19]-[23], [27], [29], [31], [34]-[36], [46]-[51]. Their records match, except [45], whose year is printed as 2040 (record: 2020), and [51], an arXiv item not looked up. Apart from the [18] correction no notice was reported.

Incomplete or placeholder citations: none.

Relevant work not cited: Karimeddiny et al., Phys. Rev. Applied 14, 024024 (2020), on spin-pumping and heating artifacts that share the ST-FMR angular dependence; it bears directly on a decomposition by angular dependence.
