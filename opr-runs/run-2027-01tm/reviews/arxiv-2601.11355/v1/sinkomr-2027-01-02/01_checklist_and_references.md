# Phase 1: Checklist and reference triage

## A. Checklist
Techniques: temperature-dependent sheet resistance; back-gate field effect; lock-in differential conductance spectroscopy; geometric-resonance length analysis. Ad hoc items were written for the last two and for superconductivity identification.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available or described enough to redo? | C-AVAILABILITY | whole paper |
| P-2 | Do extracted values carry uncertainties, propagated into LN and LS? | C-UNCERTAINTY | p. 4 |
| P-3 | Is there a comparison where the effect should be absent (bare BSTS dI/dV, bare BSTS R below 2 K, non-topological substrate)? | C-CONTROLS | Figs. 2–5 |
| P-4 | Are ordinary alternatives (heating, critical current, contacts, InO shunt) tested? | C-CONTROLS | Figs. 2b, 4, 5 |
| P-5 | Is the processing from raw signal to dI/dV and spacing described? | C-PROCESSING | Figs. 4, 5 |
| P-6 | Is each headline claim supported by more than one independent measurement? | C-EVIDENCE | abstract |
| P-7 | Does each conclusion match a result, no more strongly stated? | C-EVIDENCE | p. 4–5 |
| P-8 | Do any values exceed established limits without comment? | C-EVIDENCE | Figs. 4, 5 |
| P-9 | Are samples and values the same everywhere, and numbers recomputable? | C-CONSISTENCY | whole paper |
| P-10 | Do the figures show what the text says? | C-CONSISTENCY | Figs. 1–5 |
| P-11 | Do separately labelled traces show separate data? | C-CONSISTENCY | Figs. 4, 5 |
| P-12 | Is the number of devices stated? | C-STATISTICS | whole paper |
| P-13 | Are the dI/dV features compatible with thermal broadening (about 3.5 kBT) if read as energy-resolved resonances? | ad hoc; Daghero & Gonnelli 2010 | Fig. 4 |
| P-14 | Is critical-current or non-ballistic-contact behaviour excluded for sharp features above the gap? | ad hoc; Sheet et al. 2004 | Figs. 4, 5 |
| P-15 | Is the bias scale consistent with the gap of disordered InO (about 0.5 meV)? | ad hoc; Sacépé et al. 2011 | Figs. 4, 5 |

No core card was dropped.

## B. Reference triage
Record check by `verify_citations.py` on DOIs found for the 42 references (the paper prints none). All 42 records exist; none differs in first author or year. Notices: ref [18] has a publisher erratum (10.1038/nmat3541); no claim of this paper depends on the corrected content as far as its use here goes (background list). Ref [15] is printed without an article number.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| 41, 42 | source of vF (key number) | p. 4 | matches | high |
| 30 | main support for the STM comparison | p. 4 | matches | high |
| 37, 40 | theoretical basis of Tomasch and MR analysis | p. 4 | matches | high |
| 14 | support for surface transport, ambipolar behaviour | pp. 2–3 | matches | medium |
| 15 | same, with 14 | p. 2 | matches | medium |
| 29 | island picture; disorder-enhanced gap | pp. 2, 4 | matches | medium |
| 28 | island picture in InO | p. 2 | matches | medium |
| 36 | carrier density of InO | p. 2 | matches | medium |
| 5 | prior TI/superconductor proximity work | p. 1 | matches | low (read as context) |

Background, low priority (records match): 1–4, 6–13, 16–27, 31–35, 38, 39.

Incomplete or placeholder citations: none. Uncited work: none named. Ref [5] itself reports dI/dV ripples above the gap in BSTS/NbSe2 and is cited only in a general list.
