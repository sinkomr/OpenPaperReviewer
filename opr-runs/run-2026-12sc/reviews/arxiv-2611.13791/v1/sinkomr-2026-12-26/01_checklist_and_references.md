# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: laser scanning microscopy, NV pulsed-ODMR microwave imaging, tight-binding/input-output modelling, disorder inference by comparison with simulation. Ad hoc items are written for the first, second and fourth.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline numbers carry uncertainties or confidence levels? | C-UNCERTAINTY | σ, η, P, 0.3%, T1 |
| P-3 | Are instrument calibrations described? | C-UNCERTAINTY | LSM signal, NV contrast, gradient |
| P-4 | Are there controls or nulls (off-mode, laser off-site, MW off)? | C-CONTROLS | Figs. 2, 4 |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | LSM non-locality, disorder |
| P-6 | Is every processing step described, raw data shown, result robust to window and baseline? | C-PROCESSING | LSM integration, normalization |
| P-7 | Do two independent methods support each headline claim? | C-EVIDENCE | lattice matches design, edge state |
| P-8 | Are abstract and conclusion statements no stronger than the results? | C-EVIDENCE | Abstract, Sec. V |
| P-9 | Are values the same everywhere, and can derived numbers be recomputed? | C-CONSISTENCY | A, PR, P, frequencies, Table I |
| P-10 | Do the figures show what the text says? | C-CONSISTENCY | Figs. 2, 3, 4, 6, 7 |
| P-11 | Do separate measurements show separate data? | C-CONSISTENCY | Figs. 1f/2a, 2/6/7 |
| P-12 | Is the number of independent units stated (devices, scans, modes)? | C-STATISTICS | one device |
| P-13 | Are analysis choices and the choice of shown modes disclosed? | C-STATISTICS | 14 peaks, 6 shown |
| P-14 | Is the scatter of the data in keeping with the noise? | C-STATISTICS | maps, Figs. 9, 10 |
| P-15 | Does the LSM reconstruction remove noise/baseline pedestal (for example by signed lock-in detection)? | ad hoc; benchmark Morvan et al., Phys. Rev. Res. 4, 013085 (C-003) | Sec. III |
| P-16 | Is disorder extracted as a distribution or likelihood with an interval? | ad hoc; benchmark Jouanny et al., Nat. Commun. 16, 3396 (C-001) | Fig. 3 |
| P-17 | Is the microwave amplitude obtained from a calibrated quantity (Rabi frequency per site) rather than a single-duration contrast? | ad hoc; benchmark Horsley et al., Phys. Rev. Appl. 10, 044039 (C-009) | Sec. IV |

Core-card items dropped: randomization and blinding (no allocation of subjects or samples); values beyond established limits (no quoted value approaches one).

## Part B: Reference triage

All 43 records with identifiers were looked up with `verify_citations.py`: 43 match (ref. 37 title compared by hand because the record holds MathML).

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 15 | disorder comparison; ghost resonators; prior platform | Secs. I–III | matches | high |
| 18, 19 | basis of LSM method on honeycomb lattices | Secs. I, III | matches | high |
| 33 | ≈100 ns quasiparticle recombination | Sec. IV | matches | medium |
| 43 | T1 comparison | App. K | matches | medium |
| 30 | edge states, cavity-QED proposal | Sec. II | matches | medium |
| 13, 16 | LSM method | Secs. I, III | matches | medium |
| 25 | wide-field NV microwave imaging (benchmark P-17) | Sec. I | matches | medium |

Background, low priority, records match, no notice reported by the lookup: 1–12, 14, 17, 20–24, 26–29, 31, 32, 34–42.

- Incomplete or placeholder citations: none seen.
- Relevant uncited work: none named; no search for omissions was made beyond the sources above.
