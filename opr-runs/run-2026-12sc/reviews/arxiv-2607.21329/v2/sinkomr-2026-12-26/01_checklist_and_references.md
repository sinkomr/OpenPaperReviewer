# Phase 1: Checklist and reference triage

## A. Checklist

Techniques: (T1) quasi-instantaneous rate extraction under QP injection; (T2) QP-tunneling rate modelling with gap asymmetry; (T3) multi-level dispersive readout of fluxonium. Ad hoc items were written for all three.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis code available? | C-AVAILABILITY | whole paper |
| P-2 | Do reported quantities carry uncertainties, and how were they obtained? | C-UNCERTAINTY | x_qp, ratio, δΔ, Tqp, Tq |
| P-3 | Is the calibration of Vinj and of the readout described? | C-UNCERTAINTY | Sec. III, App. D |
| P-4 | Is there a control in which the injection effect is absent? | C-CONTROLS | Figs. 3, 7 |
| P-5 | Is each alternative to a headline interpretation tested by data or analysis? | C-CONTROLS | Sec. IV |
| P-6 | Is every processing step (joint fit, subtraction, model fit) described? | C-PROCESSING | Sec. III B, IV C |
| P-7 | Do features survive other fit choices (window, levels, model)? | C-PROCESSING | App. J |
| P-8 | Does each conclusion match a specific result, no more strongly? | C-EVIDENCE | abstract, Sec. V |
| P-9 | Is each headline claim supported by independent lines of evidence? | C-EVIDENCE | δΔ, Tqp, x_qp |
| P-10 | Are values consistent between text, tables and figures, and recomputable? | C-CONSISTENCY | Tables I, III; Tq |
| P-11 | Do figures show what the text says? | C-CONSISTENCY | Figs. 3, 4, 10 |
| P-12 | Is the number of repetitions and devices stated; is scatter consistent with error bars? | C-STATISTICS | Figs. 4, 9, 10 |
| P-13 | Are analysis choices (data shown, excluded) disclosed? | C-STATISTICS | main text shows Q1 |
| P-14 | Are δΔ and the QP energy distribution fixed independently of the fitted data, and is sensitivity to them shown? | ad hoc (T2), benchmark Marchegiani et al. [15] (C-002) | Sec. IV |
| P-15 | Are both sine and cosine coherence terms and the array terms included? | ad hoc (T2), benchmark Glazman and Catelani [32] (C-001) | Eq. (2), App. B |
| P-16 | Are the rates free of injected-QP recovery within the fit window? | ad hoc (T1), no external benchmark opened: unverified judgement | Sec. III B, App. G |
| P-17 | Is leakage to unresolved levels quantified against the measured rates? | ad hoc (T3), benchmark: the paper's own Figs. 13, 14; unverified judgement | App. J, K |

No core card was dropped.

## B. Reference triage

Record check by `verify_citations.py` on all 66 entries: 65 match; [1] differs only in the collaboration author form. Notices: corrections are registered on [1], [18] and [54] (background uses; no claim here depends on the corrected content as far as the record shows).

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [32] Glazman and Catelani | theoretical basis (Eqs. 2, 3) | Sec. II, App. B, H | matches | high |
| [15] Marchegiani et al. | theory of gap asymmetry; thickness relation | Sec. IV B, App. E | matches | high |
| [23] Pop et al. | source of Table I values; comparison | App. A, Sec. V | matches | high |
| [34] Azar, Hays, Serniak | concurrent theory | Sec. II, note added | matches | high |
| [33] Connolly et al. | thermal distribution; gap suppression condition | Sec. IV A, C | matches | high |
| [43] Diamond et al. | resonance at ħω = δΔ | Sec. IV B | matches | medium |
| [28] Ateshian et al. | literature bounds | Table I | matches | medium |
| [29] Azar et al. | literature bounds | Table I | matches | medium |
| [24] Vool et al. | literature bounds and narrative | App. A | matches | medium |
| [12] Catelani et al. | array formula | App. B | matches | medium |
| [6], [44], [50], [62] | gap condition; athermal model; comparison; cutoff | Sec. IV, App. J, K | matches | medium |

Background, low priority (records match): [1]–[5], [7]–[11], [13], [14], [16]–[22], [25]–[27], [30], [31], [35]–[42], [45]–[49], [51]–[61], [63]–[66].

Incomplete or placeholder citations: none seen.

Relevant work not cited: none named.
