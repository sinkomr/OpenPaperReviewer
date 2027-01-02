# Checklist and reference triage

## Part A: Checklist

Techniques: dark-field TEM (static and operando), KPFM, graphene-sensor FeFET transport. Ad hoc items are written for each.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind the main results available and located? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis (segmentation, fits) reproducible from the text or code? | C-AVAILABILITY | Figs. 1-3 |
| P-3 | Do headline quantities carry uncertainties? | C-UNCERTAINTY | mV values, V_c, ΔU |
| P-4 | Are uncertainties and assumed constants propagated into derived values? | C-UNCERTAINTY | ΔU, barrier ratio |
| P-5 | Are instrument calibrations described? | C-UNCERTAINTY | KPFM, TEM |
| P-6 | Is there a control where the effect should be absent or different (MM)? | C-CONTROLS | all |
| P-7 | Are ordinary alternatives tested by measurement? | C-CONTROLS | headline claims |
| P-8 | Every processing step described? | C-PROCESSING | ΔA, δ fits |
| P-9 | Are results robust to processing choices? | C-PROCESSING | ΔA, δ |
| P-10 | Is evidence in proportion for tier-3 claims? | C-EVIDENCE | rotation, mechanism |
| P-11 | More than one independent line of evidence per headline? | C-EVIDENCE | all headlines |
| P-12 | Do abstract and conclusions match results? | C-EVIDENCE | abstract, discussion |
| P-13 | Same samples and values everywhere? | C-CONSISTENCY | devices, numbers |
| P-14 | Can derived numbers be recomputed? | C-CONSISTENCY | 27%, barrier, ΔU |
| P-15 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2-4 |
| P-16 | Is the number of independent devices per result stated? | C-STATISTICS | all |
| P-17 | Are analysis choices and exclusions disclosed? | C-STATISTICS | excluded regions |
| P-18 | Is DF contrast sign tied to stacking with a tilt-dependence check? | ad hoc (DF-TEM; benchmark Sung et al. 2019, unverified judgement) | Supp. Notes 1, 5 |
| P-19 | Is a coercive voltage taken from a saturated loop? | ad hoc (ferroelectric loops; unverified judgement) | Figs. 2e, 3b |
| P-20 | Is FeFET retention measured on the control under the same conditions? | ad hoc (memory devices; benchmark Yasuda et al. 2021 retention test) | Fig. 4 |
| P-21 | Is the KPFM potential step checked by a second charge-sensing method? | ad hoc (KPFM; benchmark Wang et al. 2022) | Figs. 1g,h, 4a,b |

Dropped: core-card items on blinding and randomization (not applicable to device physics), and image-duplication comparison beyond visual inspection (no panels presented as separate measurements look repeated).

## Part B: Reference triage

Record check by `verify_citations.py` on all 53 references: 52 match (ref. 53 after re-parsing), and 2 of them differ only in year (online against issue year: refs. 15, 42). No retraction or expression of concern. Ref. 52 carries an Author Correction (doi:10.1038/s41699-020-00163-3); its content could not be read.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 17 | theoretical basis of mechanism and sign reversal | pp. 2, 3, 10 | matches | none | high |
| 16 | concept, definition, barrier prediction | pp. 2, 3, 5 | matches | none | high |
| 37 | exponential decay law used in the active-role argument | p. 8 | matches | none | high |
| 11 | MM benchmark | pp. 2, 6 | matches | none | medium |
| 38, 39 | MM benchmark | p. 6 | matches | none | medium |
| 8 | retention benchmark | pp. 8, 9 | matches | none | medium |
| 29, 42 | retention benchmark | p. 9 | matches (42: year) | none | medium |
| 51 | ε_hBN | p. 24 | matches | none | medium |
| 52 | ε_MoS2 | p. 24 | matches | correction | medium |
| 6 | MoS2/hBN superlubricity | pp. 2, 3 | matches | none | medium |
| 36 | spacer weakens reconstruction | p. 5 | matches | none | low |
| 50 | graphite screening explanation | p. 23 | matches | none | low |

Background, low priority, records matching with no notices: 1-5, 7, 9, 10, 12-15, 18-28, 30-35, 40, 41, 43-49, 53.

Incomplete or placeholder citations: none found. Relevant uncited work: none identified by the searches run here.
