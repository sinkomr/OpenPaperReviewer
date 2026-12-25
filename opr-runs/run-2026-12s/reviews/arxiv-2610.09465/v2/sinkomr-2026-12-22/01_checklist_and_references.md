# Checklist and reference triage

## Part A: Checklist

Techniques that matter: multislice electron ptychography (MEP) with Bayesian optimization; EELS log-ratio thickness; depth-profile interface fitting; comparison with FIB damage literature. Ad hoc items were written for all four.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code deposited? | C-AVAILABILITY | Data availability |
| P-2 | Does each headline quantity carry an uncertainty with its components? | C-UNCERTAINTY | t*, t_a |
| P-3 | Are systematic model errors carried into derived quantities? | C-UNCERTAINTY | t_a from t* |
| P-4 | Is each calibration (scan step, rotation, tilt, lambda) described? | C-UNCERTAINTY | Sec. 2 |
| P-5 | Is there a control of known amorphous thickness, including zero? | C-CONTROLS | Sec. 3.2 |
| P-6 | Are ordinary alternatives to "amorphous layer" tested (depth blur, oxide, carbon)? | C-CONTROLS | Sec. 3.2 |
| P-7 | Are processing steps (regularization, fit, exclusion) described and robust? | C-PROCESSING | Sec. 2.6, S4, S7, Table S4 |
| P-8 | Is the strength of evidence proportionate to each headline claim? | C-EVIDENCE | Abstract |
| P-9 | Do values and descriptions agree across text, figures and tables? | C-CONSISTENCY | all |
| P-10 | How many independent specimens or regions back each value? | C-STATISTICS | all |
| P-11 | Are exclusions disclosed with their number? | C-STATISTICS | Sec. 3.2 |
| P-12 | Is the depth resolution of the reconstruction stated and compared with the layer thickness? | ad hoc (MEP): Chen et al. 2021 give an error-function depth-resolution measurement | Sec. 3.2 |
| P-13 | Is the thickness or interface method validated on simulated data with known truth? | ad hoc (MEP): Cao et al. 2022 and Karapetyan et al. use simulated data for this purpose | Sec. 3 |
| P-14 | Is the reference thickness measured on the same location, with its own uncertainty? | ad hoc (metrology): Malis et al. 1988 quote +/-20% for lambda | Figs. 3, 4 |
| P-15 | Are EELS collection angle and lambda stated so the value can be recomputed? | ad hoc (EELS): Iakoubovskii et al. 2008, angle dependence | Sec. 2.4 |
| P-16 | Do literature comparisons use the same damage definition, material and geometry? | ad hoc (FIB damage): Rubanov and Munroe 2004 distinguish side-wall and bottom damage | Fig. 6 |

C-EVIDENCE item 4 (values beyond limits) and C-CONTROLS item 2 (blinding) were kept inside P-8; no value lies beyond an established limit and blinding is not usual for this work. C-CONSISTENCY item 4 (repeated data) showed nothing on inspection.

## Part B: Reference triage

Record checks were run with verify_citations.py: 52 match, 4 have no identifier ([1], [20], [28], [32]), 1 is not found in the registry queried ([30], a Zenodo dataset whose DOI does resolve at doi.org). No correction or retraction was reported.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [12] Chen 2021 | basis of method, depth information | Sec. 1, 3.2 | matches | medium |
| [13] Karapetyan 2026 | depth-sectioning stability; tilt propagator | Sec. 3.1 | matches | medium |
| [15] Cao 2022 | BO workflow | Sec. 1, 2.3 | matches | medium |
| [16] Yoon & Muller 2024 | prior BO of thickness | Sec. 1 | matches | medium |
| [17] Mayer 2007 | comparison value | Fig. 6 | matches | high |
| [18] Kato 1999 | comparison value | Fig. 6 | matches | high |
| [19] Giannuzzi 2005 | comparison value | Fig. 6 | matches | high |
| [22] Burnett 2016 | comparison value | Fig. 6 | matches | high |
| [24] Uzuhashi 2024 | comparison value, damage definition | Fig. 6, Sec. 2.4 | matches | high |
| [36] Malis 1988 | lambda and its accuracy | Sec. 2.4, 3.1 | matches | high |
| [38] Iakoubovskii 2008 | lambda versus density | Sec. 2.4 | matches | medium |
| [39] Potapov 2014 | lambda in a-Si | Sec. 2.4 | matches | medium |
| [40] Rubanov 2004 | voltage sets damage depth | Sec. 3.2 | matches | medium |
| [56] Xin 2012 | surface-plasmon bias of EELS | Sec. 4 | matches | medium |

Background or minor support, low priority, records match unless noted above: [1]-[11], [14], [20], [21], [23], [25]-[35], [37], [41]-[55], [57].

Incomplete or placeholder citations: none seen.

Relevant work not cited: none that a specific opened source shows a reader would expect.
