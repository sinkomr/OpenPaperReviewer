# Checklist and reference triage

## Part A: Checklist

Techniques with ad hoc items: XRD and composition (P-13, P-14), doping series (P-10), diamond-anvil transport (P-11, P-15, P-16), magnetism under pressure (P-12). Core-card items on blinding, code and unprocessed data were dropped or folded into P-1: the results are direct transport traces with no analysis code.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are raw or processed data and their location stated? | C-AVAILABILITY | whole paper |
| P-2 | Does each Tc, TN and Hc2 carry a stated criterion and uncertainty? | C-UNCERTAINTY | Figs. 1-4 |
| P-3 | Is each claimed transition tested where it should vanish (field, absent doping)? | C-CONTROLS | Figs. 2, 3 |
| P-4 | Do independent measurements support each headline claim? | C-EVIDENCE | headline claims |
| P-5 | Is the number of samples or loadings stated and shown? | C-STATISTICS | Figs. 2, 3 |
| P-6 | Is the pressure calibration and its uncertainty described? | C-UNCERTAINTY | Sec. II |
| P-7 | Do values agree between text, figures, table and sources? | C-CONSISTENCY | whole paper |
| P-8 | Does each summary figure show the same data as the primary figures? | C-CONSISTENCY | Fig. 4 |
| P-9 | Are model fits (Hc2) given with model spread and parameters? | C-PROCESSING | Fig. 2d |
| P-10 | Do the doped and parent crystals differ only in the dopant (growth, vacancies, disorder, carriers)? | ad hoc: doping series; benchmark Qian et al. [C-001] | Sec. II, III |
| P-11 | Is the structure at the superconducting pressures established? | ad hoc: high-pressure transport; benchmark Zhou et al. [C-008] | Figs. 2-4 |
| P-12 | Is magnetism probed at the pressures where it is said to compete? | ad hoc: magnetic superconductors under pressure; benchmark Pei et al. [C-002] | Figs. 3, 4 |
| P-13 | Are crystal-chemical arguments given with radii and source? | ad hoc: XRD; unverified judgement | Sec. III |
| P-14 | Is composition quantified with standards and uncertainty? | ad hoc: composition; benchmark Qian et al. [C-001], which used WDS | Sec. III |
| P-15 | Is the pressure-transmitting medium stated? | ad hoc: diamond anvil transport; benchmark Pei et al. [C-002] | Sec. II |
| P-16 | Is bulk superconductivity tested if claimed? | ad hoc: diamond anvil transport; unverified judgement | Figs. 2, 3 |
| P-17 | Is a priority claim backed by a search of isostructural compounds? | C-EVIDENCE | Sec. III |

## Part B: Reference triage

Record checks were run with verify_citations.py on DOIs or arXiv identifiers. The reference list prints no DOIs except as noted, so DOIs were supplied from journal and page and confirmed by the lookup. No correction or retraction notice was reported on any record found.

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| 45 | theory for TI status | Sec. I | matches | medium |
| 59 | sole experimental support for TI status | Sec. I | matches | medium |
| 60 | synthesis, TN, defects | Sec. I-III | matches | high |
| 58 | magnetic benchmark for headline interpretation | Sec. III, IV, Table I | matches | high |
| 55 | non-magnetic partner of ref. 58 | Sec. IV, Table I | matches | high |
| 70 | Table I value and range | Table I | matches | medium |
| 67 | MnBi2Te4 nulls | Table I | matches | medium |
| 68 | MnBi4Te7, MnBi6Te10 nulls | Table I | matches | medium |
| 53 | GeBi4Te7 value (printed as "[? ]" in Table I) | Sec. I, Table I | not checked by DOI (none printed); arXiv:2503.03281 read | medium |
| 48, 49 | Bi2Se3, Bi2Te3 values | Sec. I, Table I | matches | low |
| 69 | MnSb2Te4 null | Table I | matches | low |
| 66 | Hc2 fit formula | Sec. III | matches | low |
| 61 | ruby scale | Sec. II | not checked | low |

Background, low priority (record not checked except ref. 1, which matches): 1-44 other than 45, 46, 47, 50-52, 54, 56, 57, 62-65, 71. Refs. 44, 50, 51, 54, 57, 71 matched their records. Refs. 47 and 52 were looked up with DOIs that the review supplied and the registry did not know; they count as not checked.

- Placeholder citation: Table I, GeBi4Te7 row, "[? ]" (should presumably be ref. 53). Ref. 13 and ref. 43 are the same work listed twice.
- Uncited relevant work: Huang et al., Phys. Rev. B 103, 174515 (2021), pressure-induced superconductivity in Ge2Sb2Te5 (bears on the priority claim E-02).
