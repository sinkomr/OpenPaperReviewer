# Phase 1: Checklist and reference triage

## Part A: Checklist

Core items (cards C-…). Dropped: C-CONTROLS 2 (no randomization or blinding applies to single-device transport) and C-CONSISTENCY 4 was kept as P-12.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis (fit, slopes, B*) described enough to repeat? | C-AVAILABILITY 2 | p.8–9, Fig. 4 |
| P-3 | Do B*, slopes, n and μ carry uncertainties? | C-UNCERTAINTY 1 | Fig. 4 |
| P-4 | Are uncertainties carried into fitted quantities? | C-UNCERTAINTY 2 | Fig. 4b,c |
| P-5 | Is instrument and geometry calibration described? | C-UNCERTAINTY 3 | p.5 |
| P-6 | Is there a control where the gate effect should be absent? | C-CONTROLS 1 | gating |
| P-7 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | interpretation |
| P-8 | Is every processing step described? | C-PROCESSING 1 | σxy, fits |
| P-9 | Is raw Rxx, Rxy shown? | C-PROCESSING 2 | Figs. 2, 3 |
| P-10 | Do fitted results survive other fit choices? | C-PROCESSING 3 | Fig. 4 |
| P-11 | Same samples, values and units everywhere; numbers recomputable; figures match text | C-CONSISTENCY 1–3 | whole paper |
| P-12 | Do separately labelled panels show different data? | C-CONSISTENCY 4 | Figs. 2, 3 |
| P-13 | Is evidence in proportion to tier-3 claims, with independent lines? | C-EVIDENCE 1, 2 | abstract |
| P-14 | Does each conclusion match a result? | C-EVIDENCE 3 | abstract, conclusions |
| P-15 | Are values beyond established limits? | C-EVIDENCE 4 | Fig. 4c |
| P-16 | Number of independent devices stated? | C-STATISTICS 1 | whole paper |
| P-17 | Effect sizes, analysis choices and scatter adequate? | C-STATISTICS 2–4 | Fig. 4 |

Ad hoc items. Techniques: ionic (electric double layer) gating; multicarrier Hall analysis. Tight-binding modelling is covered by core items.

| Item | Question | Source and benchmark |
|---|---|---|
| P-18 | Is electrostatic doping separated from electrochemical change of the surface? | ad hoc; Petach et al., arXiv:1603.08286 |
| P-19 | Is reversibility shown (return to 0 V), with leakage current? | ad hoc; Petach et al., arXiv:1603.08286 |
| P-20 | Is the induced charge measured or bounded and compared with fitted density changes? | ad hoc; Petach et al., arXiv:1603.08286 |
| P-21 | Is the multicarrier fit done on σxx and σxy together with constraints stated? | ad hoc; Kim, Seiler & Tseng, J. Appl. Phys. 73, 8324 (1993) |
| P-22 | Do fitted parameters reproduce the measured curves, shown as an overlay? | ad hoc; Dill et al., J. Appl. Phys. 137, 025702 (2025) |

## Part B: Reference triage

Record check by `verify_citations.py` (26 of the 28 entries have identifiers parsed; [14], [27] checked separately). All match, except [4] (first author transliterated "Edelman" against "Édel'man"; not a real discrepancy). [22] is a textbook without identifier (not checked). Notice: [24] carries a correction (doi:10.1063/5.0329983).

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [17] Jena et al. 2026 | same group's film growth and ungated transport; basis for M-point assignment and thickness trend | p.4, 6, 7, 9 | matches | high |
| [7] Yue et al. 2025 | prior back-gated Bi/hBN | p.3 | matches | medium |
| [8] Chen et al. 2024 | prior gating of thin Bi | p.3 | matches | medium |
| [13] Ast & Höchst 2001 | Bi(111) surface Fermi surface | p.2 | matches | medium |
| [14] Hirahara 2006 | surface states | p.2 | matches | low |
| [18] Hyun et al. 2021 | ionogel properties | p.5 | matches | medium |
| [20], [21] Bian, Miao | M-pocket shrinkage on thinning | p.7 | matches | medium |
| [23] Kim et al. 1993; [24] Dill et al. 2025 | fit method | p.8 | matches; [24] corrected | medium |
| [25] Ast & Gierz; [26] Tokatly et al. | sign of Rashba effect | p.9 | matches | medium |
| [27] Liu et al. 2015; [28] Katsnelson et al. 2006 | "conventional" gate response in Cd3As2 and graphene | p.11 | match | medium |

Background, low: [1]–[6], [9]–[12], [15], [16], [19], [22].

Incomplete or placeholder citations: none.

Relevant uncited work: Petach, Lee & Goldhaber-Gordon (arXiv:1603.08286), on electrochemical rather than electrostatic origin of ionic-liquid gating effects in metal films; a reader would expect the distinction to be addressed.
