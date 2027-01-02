# Phase 1: Checklist and reference triage

## Part A: Checklist
Techniques: torque magnetometry, ESR (Smit-Beljers fit), macrospin free-energy modelling, transport re-analysis, SQUID susceptibility. Ad hoc items are written for the first four.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are raw data and analysis code available? | C-AVAILABILITY | whole |
| P-2 | Do fitted quantities carry uncertainties, propagated into derived ones? | C-UNCERTAINTY | Fig. 3, 4 |
| P-3 | Is there a control or a discriminating test against collinear easy-plane behaviour? | C-CONTROLS | Fig. 1-3 |
| P-4 | Are derivative, background, hysteresis correction and other processing described? | C-PROCESSING | Fig. 1, 2, 4c |
| P-5 | Is the evidence in proportion to each conclusion? | C-EVIDENCE | abstract, conclusion |
| P-6 | Do text, figures, captions and equations agree, and can derived numbers be recomputed? | C-CONSISTENCY | whole |
| P-7 | How many crystals carry each result? Which data were omitted? | C-STATISTICS | Fig. 2-4 |
| P-8 | Does the model, evaluated with the quoted parameters, reproduce the observable it was fitted to, computed the same way as the data? | ad hoc (torque); unverified judgement | Fig. 3d |
| P-9 | Is the resonance formula consistent with the symmetry of F (zero modes, saturation field)? | ad hoc (ESR); unverified judgement | Fig. 3a-c |
| P-10 | Are g factors and anisotropy fields compared with published resonance and magnetization values? | ad hoc (ESR); C-002, C-005, C-006 | p.5 |
| P-11 | Is the computed theta_M(theta_H) a minimum of the stated F? | ad hoc (modelling); logic | Fig. 4b |
| P-12 | Is the transport replot tested against alternative variables at matched temperature? | ad hoc (transport); unverified judgement | Fig. 4 |

No core card was dropped.

## Part B: Reference triage
| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [9] Seo 2021 | source of all transport data; theoretical basis | intro, Fig. 4 | matches | none found | high |
| [21] Ye 2022 | support for the canted ground state | p.2, p.3 | matches | none found | high |
| [25] Tanaka 2025 | comparison for g_c | p.5 | as cited not resolvable from a constructed DOI; found by search under 10.1103/pxq5-42q6 | none found | high |
| [22] Cho 2023 | basis of ESR setup and fit procedure | p.5, p.8 | matches | none found | medium |
| [23] Kittel textbook; [24] Smit & Beljers 1955 | standard formulae | p.4 | not checked | not checked | low |

Background, low priority: [1]-[8], [10]-[20]. Records of 1-5, 10-13, 17, 18, 20 match by DOI; 16 differs only in year (record 2022, cited 2023); 6-8, 14, 15, 19 not checked (no DOI in the paper).

Incomplete or placeholder citations: none.

Relevant work not cited: May et al., Phys. Rev. B 95, 174440 (2017) [C-006], and Ni et al., Phys. Rev. B 103, L161105 (2021) [C-005]. Both report c-axis anisotropy or saturation fields (about 9 T and above 13 T) that a reader would expect the extracted K values to be compared with.
