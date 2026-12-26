# 01 Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: ex-situ HP-HTS treatment, XRD with Rietveld, SEM/EDX, resistivity, ZFC/FC magnetization, Bean-model Jc. Ad hoc items written for HP processing, EDX fluorine, magnetization Tc, and Jc. XRD and resistivity are covered by core cards.

| Item | Question | Source | Applies at |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY | p. 18 |
| P-2 | Are analysis steps (Rietveld, EDX quantification, Tc criteria) described well enough to repeat? | C-AVAILABILITY, C-PROCESSING | Methods |
| P-3 | Do samples, compositions and values agree across text, figures and captions? | C-CONSISTENCY | whole paper |
| P-4 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1-6 |
| P-5 | Are separate measurements shown as separate data, and replots stated? | C-CONSISTENCY | Figs. 1, 5 |
| P-6 | Is there a control separating pressure from the extra heat treatment? | C-CONTROLS | p. 5 |
| P-7 | Are ordinary alternatives to each headline interpretation tested? | C-CONTROLS | Secs. III, IV |
| P-8 | Is the evidence in proportion to each claim, with independent support? | C-EVIDENCE | headline claims |
| P-9 | Do conclusions match results? | C-EVIDENCE | Abstract, Sec. V |
| P-10 | Does any value exceed established limits (Tc above known Pr1111 maxima)? | C-EVIDENCE | Figs. 5, 6 |
| P-11 | Is the number of specimens stated, and are effects larger than sample-to-sample scatter? | C-STATISTICS | all pairs |
| P-12 | Are the choices of which data or criteria to report disclosed? | C-STATISTICS | Fig. 5 arrows |
| P-13 | Do quantities carry uncertainties, propagated and with origin stated? | C-UNCERTAINTY | Figs. 2, 6 |
| P-14 | Are instruments and quantifications calibrated against standards? | C-UNCERTAINTY | EDX, XRD |
| P-15 | EDX fluorine: standards, peak deconvolution, flat surfaces? (benchmark: Newbury and Ritchie 2012, C-010) | ad hoc | Fig. 6(a) |
| P-16 | HP-HTS: is there an ambient-pressure anneal in the same capsule, temperature and time? (benchmark: the G0/D0 0 GPa samples of ref. [15], C-004) | ad hoc | p. 5 |
| P-17 | Magnetization: one stated onset criterion applied to all curves, same field for compared pairs? (logic) | ad hoc | Fig. 5 |
| P-18 | Magnetization: absolute susceptibility or shielding fraction before comparing signal strength? (logic) | ad hoc | pp. 11-12 |
| P-19 | Jc: specimen dimensions and replicate pieces reported? (benchmark: ref. [4] Fig. S7(c), two pieces, C-001) | ad hoc | Fig. 5(d) |

No core card was dropped. No user concerns (standard review).

## Part B: Reference triage

Records checked with verify_citations.py on 2026-12-26: 30 of 31 match; [21] differs in year only (cited 2020, record 2021). No correction or retraction notices were reported for any of them.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [4] | source of all ambient-pressure comparison data; HP procedure | pp. 3, 5, 6, 9, 11, 15 | matches | high |
| [15] | comparison: SmFeAsO0.8F0.2 under HP-HTS | pp. 4, 5, 13, 16, 17 | matches | high |
| [18] | comparison: Fe(Se,Te) | pp. 4, 5, 13, 16 | matches | high |
| [22] | prior HP crystal growth | p. 4 | matches | medium |
| [23] | prior HP synthesis Tc of 52 K | p. 4 | matches | medium |
| [28] | pressure suppression and broadening | pp. 10, 12 | matches | medium |
| [24] | AP refinements and synthesis | pp. 5, 7 | matches | medium |
| [12] | comparison: CaKFe4As4 | pp. 4, 5, 13 | matches | medium |
| [7] | basis for 0.5 GPa, 1 h | pp. 3-5 | matches | medium |
| [21] | fluorine solubility limit, porosity | pp. 4, 6, 7 | mismatch: year | medium |

Background, low priority: [1]-[3], [5], [6], [8]-[11], [13], [14], [16], [17], [19], [20], [25]-[27], [29]-[31]. All records match.

Incomplete or placeholder citations: none found. Uncited relevant work: none that is needed beyond what [4] already compares with.
