# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: angle-dependent torque magnetometry, high-field torque, mean-field spin-Hamiltonian modelling. Ad hoc items are written for torque magnetometry and for mean-field modelling.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry uncertainties, carried into derived values? | C-UNCERTAINTY | Table II, Fig. 11 |
| P-3 | Are instruments and thermometer calibrated and described? | C-UNCERTAINTY | Sec. II, App. C |
| P-4 | Is there a control in which the effect is absent (above T_N, other plane, bare cantilever)? | C-CONTROLS | Figs. 2, 4, 5, 11 |
| P-5 | Is each ordinary alternative tested by a measurement? | C-CONTROLS | Secs. IV–VII |
| P-6 | Are processing steps (offset subtraction, derivatives, peak choice) described and robust? | C-PROCESSING | Figs. 3, 11 |
| P-7 | Is the evidence proportionate and from independent methods? | C-EVIDENCE | headline claims |
| P-8 | Do abstract, text, captions and figures agree? | C-CONSISTENCY | whole paper |
| P-9 | Can derived numbers be recomputed? | C-CONSISTENCY | Table II, Figs. 8–10 |
| P-10 | How many crystals were measured, and do anomalies reproduce? | C-STATISTICS | Sec. II, Fig. 11 |
| P-11 | Are analysis choices disclosed (which peak is "the" anomaly, extrapolation form)? | C-STATISTICS | Sec. VII |
| P-12 | Is the torque from the cantilever linear and free of sample motion or gravity effects at high field? | ad hoc (torque) [Zhang et al. 2015, Ref. 19, as a worked example of spin-flop torque analysis; otherwise unverified judgement] | Sec. II, VII |
| P-13 | Is a spin-flop identification checked against the angle dependence of the anomaly field? | ad hoc (torque) [Bogdanov et al. 2007, Ref. 22] | Sec. VII |
| P-14 | Is the model evaluated at the temperature of the data it is fitted to? | ad hoc (mean field) [unverified judgement: standard mean-field thermodynamics] | Sec. VI |
| P-15 | Are alternative symmetry-allowed terms that give the same observable examined (degeneracy of parameters)? | ad hoc (mean field) [unverified judgement] | Secs. VI, VIII |

No user concerns. No core card dropped.

## Part B: Reference triage

Record check by `scripts/verify_citations.py` (DOIs, run in this phase): 25 records match; Ref. [3] flagged for first author only, because the printed "S. H. Chun" is indexed as "Hwan Chun" (same work). Ref. [20] (ISODISTORT) has no DOI: not checked. No notice on any record was reported.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [16] Onuorah et al. 2024 | g tensor, µSR ordered moment, Néel-I notation, weak FM and prior order | Intro, Secs. V, VI | matches | high |
| [17] Daum et al. 2021 | J and anisotropy used in the model, g≈0.98, T_N, calorimetry | Intro, III, V, VI | matches | high |
| [22] Bogdanov et al. 2007 | behaviour of pure XXZ spin-flop | Sec. VI D | matches | high |
| [14] Okuma et al. 2024 | crystals and structure | II, App. A | matches | medium |
| [10] Okuma et al. 2024 | β polymorph JΓ comparison | VIII | matches | medium |
| [19] Zhang et al. 2015 | paramagnetic torque form; spin-flop torque | III | matches | medium |

Background, low priority: [1]–[9], [11]–[13], [15], [18], [20], [21], [23]–[27].

Placeholders or missing entries: none seen. Uncited work a reader would expect: none that this review would name as necessary.
