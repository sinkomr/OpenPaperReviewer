# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: microwave resonator Qi spectroscopy, TLS loss fitting, cryogenic gas deposition, AFM. Ad hoc items were written for the last three and for separating film effects. No core card was dropped.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Do compared Qi values differ by more than their scatter, including cooldown-to-cooldown? | C-STATISTICS | Figs. 2, 5 |
| P-2 | Are effect sizes given with typical values and spread? | C-STATISTICS | p.4, p.5 |
| P-3 | Are exclusions and analysis choices disclosed? | C-STATISTICS | Supp. E |
| P-4 | Is each ordinary alternative tested by measurement? | C-CONTROLS | Sec. IV-V |
| P-5 | Is there a control in which the effect should be absent? | C-CONTROLS | Table I |
| P-6 | Do abstract and conclusions match the results in scope and state? | C-EVIDENCE | Abstract, Sec. VI |
| P-7 | Can quoted numbers be recomputed from the paper? | C-CONSISTENCY | p.4, Tables |
| P-8 | Do figures show what the text says? | C-CONSISTENCY | Figs. 4, S5 |
| P-9 | Do headline quantities carry uncertainties, carried through? | C-UNCERTAINTY | p.4, p.5 |
| P-10 | Are compared TLS extractions made with the same free and fixed parameters? | ad hoc; benchmark McRae et al. [C-004] | Tables II-IV |
| P-11 | Is fit quality shown over the range fitted? | ad hoc; benchmark Crowley et al. [C-001] | Figs. 4, S5 |
| P-12 | Are dose, thermal history and frequency shift reported per deposition? | ad hoc; benchmark Matkovic et al. [C-002] | Supp. D |
| P-13 | Are film effects (bath temperature, participation, radiation) tested where they act? | ad hoc; benchmarks [C-003], [C-006] | Sec. IV-V |
| P-14 | Are before/after AFM images of the same area, with a control? | ad hoc; unverified judgement | Fig. 6 |
| P-15 | Is residue redistribution quantified? | ad hoc; unverified judgement | Fig. 6 |
| P-16 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-17 | Is processing from raw data to numbers described, and is raw data shown? | C-PROCESSING | Supp. E |
| P-18 | Are photon number and Qi calibration described? | C-UNCERTAINTY | Sec. II |
| P-19 | Are the same samples and values named everywhere? | C-CONSISTENCY | p.2, p.19 |

## Part B: Reference triage

Record checks were run with `verify_citations.py` on 2026-12-26; no notice was reported for any record found.

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| [8] Crowley et al. | loss model and parametrization (basis of method) | Sec. II, Supp. E | matches | high |
| [21] Tian et al. | prior noble-gas result | Sec. I | matches | high |
| [22] Matkovic et al. | deposition method; prior noble-gas result | Sec. I, II, Supp. D | matches | high |
| [23] Valenti et al. | prior result; radiation shielding | Sec. I, IV | matches (year differs only because the arXiv record was looked up) | high |
| [6] McRae et al. | TLS model | Sec. I, II | matches | medium |
| [24] Lucas et al. | noble-gas thermalisation | Sec. I | matches | medium |
| [25] Zhou et al. | deposition method | Sec. II, Supp. D | matches | medium |
| [31] Rempel and Worster | front-particle forces | Sec. V | matches | medium |
| [33] Rabani et al. | front-particle forces | Sec. V | matches | medium |
| [34] Meijer et al. | analogy with freezing fronts | Sec. V | matches | medium |

Background, low priority: [1]-[5], [7], [9]-[20], [26], [28]-[30] (records match; [10] differs in year only because the arXiv record was looked up); [27] not checked (book, no identifier); [32] not checked (the DOI tried returned no record and the reference list gives none).

- Incomplete or placeholder citations: none found. [27] lists the author name twice ("D. M. Pozar and D. M. Pozar").
- Relevant uncited work: none named.
