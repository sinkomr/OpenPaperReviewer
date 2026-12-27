# Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: two-terminal Corbino magnetotransport; hydrodynamic (Stokes-Ohm) model fitting. Ad hoc items written for both.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available and identified? | C-AVAILABILITY | ref. [43] |
| P-2 | Is the analysis described well enough to redo? | C-AVAILABILITY / C-PROCESSING | Sec. IV, SM IV |
| P-3 | Are controls on contacts and linearity shown? | C-CONTROLS | Sec. II |
| P-4 | Are ordinary alternatives to the headline reading tested? | C-CONTROLS | Secs. IV-V |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2-4 |
| P-6 | Are plotted curves and points distinguishable as data or model? | C-CONSISTENCY / C-STATISTICS | Fig. 4 |
| P-7 | Do values carry uncertainties, propagated to derived quantities? | C-UNCERTAINTY | Figs. 3-4, Table I |
| P-8 | Are samples and values the same everywhere? | C-CONSISTENCY | all |
| P-9 | Is the number of independent devices stated and adequate? | C-STATISTICS | Sec. II |
| P-10 | Are exclusions and fit ranges disclosed; residuals shown? | C-PROCESSING / C-STATISTICS | Fig. 2, fits |
| P-11 | Is the field dependence of the viscosity negligible where fitted (lee below cyclotron radius, 2 omega_c tau2 << 1)? | ad hoc: Alekseev 2016 [C-001]; Levchenko, Li, Andreev 2022 [C-002] | Eq. (1), Fig. 2 |
| P-12 | Are the Ohmic Corbino baseline and the contact/boundary terms separated from the viscous term? | ad hoc: Levchenko and Schmalian [C-003]; Hui and Skinner [C-007]; Raichev abstract [C-004] | Secs. III-IV |
| P-13 | Are fit parameters identifiable, with priors stated and relaxed? | ad hoc: group Hall-bar fits [C-005, C-006] | SM IV, Table I |
| P-14 | Do numbered citations point to the intended works? | C-CONSISTENCY | reference lists |

No core card was dropped. The image-duplication part of C-CONSISTENCY was checked on Fig. 3 pairs only.

## Part B: Reference triage

Record check by `verify_citations.py` with DOIs supplied by the reviewer (the paper prints few identifiers).

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [42] Raichev 2023 | basis of boundary conditions, Gcorb, boundary term | only via [41] / SM [2]; main text writes "[2]" | matches | none seen | high |
| [40] Levchenko, Schmalian 2020 | no-slip crossover | SM [1]; main writes "[1]" | matches | none seen | high |
| [35] Levchenko, Li, Andreev 2022 | Corbino theory background | Sec. I | matches | none seen | high (conditions of validity) |
| [32] Levin et al. 2023 | Hall-bar parameters and stars | Sec. I; SM [3] | matches | none seen | high |
| [18] Levin et al. 2025 | slip length | Sec. IV | matches | none seen | medium |
| [24] Alekseev 2016 | negative MR in Hall bars | Sec. III | matches | none seen | medium |
| [2] Hui, Skinner 2025 | cited as source of boundary theory by number | Secs. I, III | arXiv record 2504.01249 found with the journal reference as cited | none seen | medium |
| [43] data set | data | Data availability | not checked (host blocked) | not checked | medium |

Background, low priority: [1], [6], [7], [33], [34] match; [3]-[5], [8]-[17], [19]-[23], [25]-[31], [36]-[39] not checked (no identifier printed).

Incomplete or misnumbered citations: [41] gives "http://link.aps.org/" with no article path; main-text "Ref. [1]", "Ref. [2]", "Ref. [3]" and "[3, 6, 18]" follow the supplement's numbering (see C-03).

Uncited work a reader would expect: none beyond what is cited; Alekseev [24] is cited but its field-dependent viscosity is not applied.
