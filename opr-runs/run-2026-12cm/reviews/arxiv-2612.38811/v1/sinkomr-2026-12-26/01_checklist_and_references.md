# Phase 1: Checklist and reference triage

## A. Checklist

Techniques: two-dimensional single-cell tracking (ad hoc items), Brownian circle-swimmer simulation (ad hoc), analytical geometry. 3D Lagrangian tracking is supporting only and has no ad hoc items.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available in a form a reader can check? | C-AVAILABILITY | pp.18, 20 |
| P-2 | Do the reported probabilities and fit parameters carry uncertainties? | C-UNCERTAINTY | Figs. 2, 4 |
| P-3 | Is there a condition where the effect should be absent (e.g. the two opposite walls, a residual-flow check)? | C-CONTROLS | p.14 |
| P-4 | Are alternatives to geometric filtering tested by measurement? | C-CONTROLS | pp.7-11 |
| P-5 | Are event selection and the angle definition fully described and robust? | C-PROCESSING | pp.3, 15 |
| P-6 | Do conclusions match results in scope and strength? | C-EVIDENCE | abstract, p.13 |
| P-7 | Do text values agree with figures and each other? | C-CONSISTENCY | pp.5, 9, 11 |
| P-8 | Are sample size and the unit of replication stated? | C-STATISTICS | Fig. 2 |
| P-9 | Is frame-to-frame linking validated for the frame rate and density used? | ad hoc; benchmark C-005 | pp.14-15 |
| P-10 | Is the simulation reproducible from the stated equations and parameters? | ad hoc; unverified judgement | p.16 |
| P-11 | Is the surface swimming handedness consistent with established work? | ad hoc; benchmark C-003 | p.3 |

No core card was dropped.

## B. References

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [22]/[38] DiLuzio 2005 | motivation; final interpretation | pp.2, 3, 13 | matches | none seen | high |
| [39] Yue et al. | prior geometric analysis | pp.6-7 | matches | none seen | high |
| [14] Lauga 2006 | clockwise circles, radius range | p.2 | matches | none seen | medium |
| [26] Caprini 2019 | contrary model prediction | p.2 | matches | none seen | medium |
| [25] van Teeffelen 2008 | model basis | pp.2, 4 | matches | none seen | medium |
| [44] Darnige 2017 | 3D tracking method | p.14 | not checked | - | medium |

Background (low priority): [4], [12], [15], [19], [21], [23] matched their records. The others have no identifier in the paper and were not checked. No record mismatch and no notice was seen.

Incomplete or placeholder citations: none. Duplicates: [11]=[23], [22]=[38].

Uncited work: none that this review can name from a source opened in this run.
