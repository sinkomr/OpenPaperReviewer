# Checklist and reference triage

## Part A: checklist

Techniques: MBE shadow-junction growth, dispersive two-tone spectroscopy, anharmonicity extraction, pulsed time-domain measurement, T1 loss estimate. Ad hoc items are written for the last three.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data, code and analysis detail available? | C-AVAILABILITY | whole paper |
| P-2 | Do reported quantities carry uncertainties, propagated and calibrated? | C-UNCERTAINTY | Figs. 2–5 |
| P-3 | Are there controls for each main result (reference qubit, varied coupling)? | C-CONTROLS | Figs. 2–4 |
| P-4 | Is each processing step described and the raw behaviour visible? | C-PROCESSING | Figs. 2–5 |
| P-5 | Is the evidence proportionate to each claim? | C-EVIDENCE | abstract, conclusion |
| P-6 | Do values agree across abstract, text, figures and conclusion, and can derived numbers be recomputed? | C-CONSISTENCY | α, T1, EC |
| P-7 | Are sample sizes, device selection and trends handled adequately? | C-STATISTICS | Figs. 4, 5 |
| P-8 | Is α from f01 and f02/2 consistent with the spectrum, and compared with the few-channel relation α ≈ −EC(1 − 3ΣT²/4ΣT)? | ad hoc; Kringhøj et al. 2018 [C-001] | Fig. 2c |
| P-9 | Is the control-line radiative estimate T1 = C/Re Y used with a stated environment and consistent with the data as a ceiling? | ad hoc; Houck et al. 2008 [C-002] | Fig. 4 |
| P-10 | Is T1 compared with a loss budget (Purcell, control line, dielectric, junction)? | ad hoc; Sun et al. 2026 [C-003] | Fig. 4 |
| P-11 | Is the composition and structure of the ternary wires established for the devices? | ad hoc; unverified judgement, normal materials practice | p. 2 |

No core card was dropped.

## Part B: reference triage

Record check by `verify_citations.py` with identifiers the review supplied (the paper prints none). "Matches" refers to first author, year and title.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [22] | basis of the anharmonicity interpretation | p. 3 | matches | high |
| [27] | sole or main support for shadow-junction transparency | pp. 1–3 | matches | high |
| [33] | basis of the spontaneous-emission estimate | p. 3 | matches | high |
| [34] | support for suppression of spontaneous emission | pp. 3–4 | DOI first tried (10.1103/rxvj-pzfd) not found; found as arXiv:2412.11611; published DOI 10.1103/d68y-sqzm found in Phase 7 | high |
| [35] | support for suppression of spontaneous emission; directly relevant loss study | p. 4 | matches | high |
| [24] | spin-orbit claim for InAsSb | p. 2 | matches | medium |
| [25] | support for the shadow technique | p. 2 | matches | medium |
| [31] | support for reduced damage in shadowed junctions | p. 3 | matches | medium |
| [8]–[18] | platforms with coherent gatemons | p. 1 | match | low |

Background, low priority: [1]–[7], [19]–[21], [23], [26], [28], [30] match. [29] record gives the first author as "Kahn" (arXiv:2511.04719; a spelling difference in the registry record). [32] not checked: the DOI the review guessed resolved to another article, which says nothing about the paper's entry. No notices were reported on any record checked.

Incomplete or placeholder citations: none seen.

Uncited work a reader would expect: none named.
