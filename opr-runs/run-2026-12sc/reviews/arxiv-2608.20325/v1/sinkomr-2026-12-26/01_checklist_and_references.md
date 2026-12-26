# Phase 1: Checklist and reference triage

## Part A: Checklist

All seven core cards apply.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis (fits, field ranges, models) described well enough to repeat, and is the S.I. supplied? | C-AVAILABILITY | Figs. 2–4 |
| P-3 | Same samples and values everywhere? | C-CONSISTENCY | all |
| P-4 | Can quoted and plotted numbers be recomputed from each other? | C-CONSISTENCY | Fig. 2a vs 2b; Fig. 4 |
| P-5 | Do figures show what text and captions say? | C-CONSISTENCY | Figs. 1–3 |
| P-6 | Is there a comparison where the effect should be absent? | C-CONTROLS | Fig. 3 |
| P-7 | Are ordinary alternatives tested by measurement? | C-CONTROLS | mechanism |
| P-8 | Is the evidence as strong as the tier-3 claims need? | C-EVIDENCE | universality, cut-off, scale invariance |
| P-9 | Do conclusions match results? | C-EVIDENCE | abstract, pp. 4–5 |
| P-10 | Is every processing step described (antisymmetrization, subtraction, fit, interpolation)? | C-PROCESSING | Figs. 2, 3e |
| P-11 | Do features survive other processing choices (reference field, fit form, fit window)? | C-PROCESSING | Figs. 2b, 3 |
| P-12 | How many samples per composition; are choices disclosed? | C-STATISTICS | all |
| P-13 | Does the scatter fit the measurement? | C-STATISTICS | Figs. 3, 4b |
| P-14 | Do values carry uncertainties, carried into derived quantities? | C-UNCERTAINTY | R_H, R_AFM, T_N, x |
| P-15 | Are geometry and composition calibrated (thickness, x)? | C-UNCERTAINTY | universality |
| P-16 | Is the sign of R_H stated and consistent with published BaFe2(As1−xPx)2 data, and is the compensated-metal constraint respected? Benchmark: Kasahara et al. 2010 (ref. [20]). | ad hoc | p. 2, Figs. 1, 4 |
| P-17 | Is a multicarrier description of nonlinear ρxy in the ordered state considered? Benchmark: Ishida et al. 2011 (ref. [25]). | ad hoc | Figs. 1c, 2 |
| P-18 | Is a conventional Boltzmann (anisotropic velocity and scattering) origin of field-suppressed R_H excluded? Benchmark: Putzke et al. 2021 (ref. [34]). | ad hoc | SM regime |
| P-19 | Are thickness error, contact misalignment and FIB-device effects bounded at the 10⁻¹⁰ Ω m/T level where the collapse is claimed? Unverified judgement (no benchmark opened). | ad hoc | Fig. 3 |

Techniques listed: FIB microfabrication, low-field and pulsed-field Hall transport, phenomenological fitting, Boltzmann (Shockley–Chambers) modelling. Ad hoc items written for Hall transport in multiband metals and FIB devices.

## Part B: Reference triage

Record checks by `verify_citations.py`: all 33 references with identifiers match their records; no notices reported. Ref. [23] (book) has no identifier: not checked.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [19] Hayes et al. | source of x>0.3 data; prior identification of the SMHE and fan | pp. 1–4 | matches | high |
| [20] Kasahara et al. | T-linear fan; onset at x = 0.16 | p. 3 | matches | high |
| [21] Maksimovic et al. | basis of turning-point and hotspot models | p. 3 | matches | high |
| [25] Ishida et al. | disorder emphasizes turning points | p. 3 | matches | high |
| [31] Shishido et al. | electron/hole mobility ratio and disorder | p. 4 | matches | high |
| [24] Koshelev 2013 | turning-point theory | p. 3 | matches | medium |
| [26] Abanov, Chubukov | hotspot model origin | p. 3 | matches | medium |
| [30] Rosch | hotspots near AFM | p. 3 | matches | medium |
| [18] Chien et al. | similar effects in other strange metals | p. 1 | matches | medium |
| [32], [33], [34] | field suppression of R_H elsewhere | p. 5 | matches | medium |
| [22] Nakajima et al. | crystal growth | p. 1 | matches | medium |
| [27]–[29] | hotspot model applications | p. 3 | matches | medium |

Background, low priority (all match): [1]–[17].

Incomplete or placeholder citations: none. References point to "S.I." which is not supplied. Ref. [17] lists one author where the record has two (P. A. Casey and a second author).

Relevant uncited work: none named.
