# Checklist and reference triage

## Part A: Checklist

Techniques behind the headline claims: transport and paraconductivity (with EMT modelling), magnetization and torque, low-temperature specific heat, STM gap mapping, QPI. Ad hoc items were written for EMT/transport, specific heat, STM gap mapping and QPI/pairing. No core card was dropped.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis detail available? | C-AVAILABILITY | Data statement |
| P-2 | Do headline numbers carry propagated uncertainties? | C-UNCERTAINTY | Gap statistics, Tc values, gamma0, EMT parameters |
| P-3 | Are there controls where the effect should be absent? | C-CONTROLS | x = 0, 0.06, 0.12, 0.30 |
| P-4 | Are processing steps stated and harmless? | C-PROCESSING | Ce subtraction, gap extraction, QPI symmetrization |
| P-5 | Is the evidence proportional to the claim, with alternatives excluded? | C-EVIDENCE | Mechanism, pairing |
| P-6 | Do samples, values and figures agree throughout, and can numbers be recomputed? | C-CONSISTENCY | Whole paper |
| P-7 | Are sample numbers, selection and scatter adequate? | C-STATISTICS | One crystal per x; region comparisons |
| P-8 | Can the percolation fit be reproduced from stated model and parameters, and are they constrained? (benchmark: Pelc et al., arXiv:1710.10219) | ad hoc, EMT | Fig. 2, Note 5 |
| P-9 | Is composition variation small against dTc/dx? | ad hoc, transport (unverified judgement) | Figs. 1, S1, Table S1 |
| P-10 | Are Schottky and phonon subtractions independent of the residual term they reveal? | ad hoc, specific heat (unverified judgement) | Figs. 4a, S17 |
| P-11 | Are gap maps independent of acquisition drift, set point and extraction choices? | ad hoc, STM (unverified judgement) | Figs. 3, S7, S8 |
| P-12 | Are residual-DOS and QPI statements compared with a reference composition under matched conditions? | ad hoc, QPI (unverified judgement) | Fig. 4, S21 |
| P-13 | Is a pairing-phase statement backed by a phase-sensitive probe or a disorder-response argument with its premises shown? | ad hoc, pairing (benchmark: Holbaek et al., arXiv:2307.12861) | Discussion |

## Part B: Reference triage

Record check by `verify_citations.py` unless said otherwise.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [20] Roppongi 2023 | context for pristine pairing; bears on family-wide claim | Introduction | matches | none found | high |
| [28] Oey 2022 | phase diagram basis | Intro, Results | matches | none found | medium |
| [29] Kautzsch 2023 | stripe correlation length | Intro, Results, Note 15 | matches | none found | high |
| [30] Huai 2025 | stripe order and QPI basis | throughout | matches (doi:10.1103/hfkr-k2pw); arXiv:2509.17467 read | none seen | high |
| [31] Kongruengkit 2026 | fluctuating CDW | Results | matches (doi:10.1103/fzx6-hd1b); arXiv:2508.13290 read | none seen | medium |
| [32] Li, Kivelson, Lee 2021 | theory of pair breaking | Discussion | matches | none found | high |
| [34] Wang 2007 | pair-breaking normal fluid as sign-reversal hallmark | p. 6, 8 | checked through arXiv cond-mat/0703463 | none seen | high |
| [36] Tromp 2023 | cuprate analogy; also cited for V d-orbital dispersion | p. 6, 8, Methods | matches | none found | medium |
| [37] Ye 2024 | cuprate normal fluid | p. 6 | matches | none found | medium |
| [43] Pelc 2018 | EMT method | Methods | matches | none found | high |
| [52] Sacepe 2008 | comparison of gap spread | p. 5 | matches | none found | medium |
| [55] Chen 2021 | source of pristine sigma/mean = 0.018 | p. 6 | matches | none found | high |
| [75] Holbaek 2023 | disorder response on kagome | Note 15, 17 | matches (spelled Holbæk); a correction record is attached to the DOI | correction listed | medium |
| S[29] Deng 2026 | basis of thermal-cycling strain test | Note 9 | matches | none found | high |
| [33] Anderson 1959 | theorem | Discussion | matches | none found | low (textbook) |
| [15] Ortiz 2020 | compound | Intro | matches | none found | low |

All other references (1-14, 16-19, 21-27, 35, 38-42, 44-51, 53, 54, 56-74, 76-85 and the supplementary list): background or secondary support, low priority; records not checked (the reference list prints no DOIs).

Citation form problems seen in the text:

- Fig. 4 caption cites [58] (an impurity-states review) for the x = 0 spectrum; the body cites [60] (Song et al.).
- Methods cite [36] (a cuprate STM study) for the V dxz/yz dispersion.
- No placeholder citations found.

Relevant work not cited: Rog et al., "Direct Observation of Channelised Supercurrents in a Kagome Superconductor", arXiv:2606.20157, reports spatially inhomogeneous supercurrent in CsV3Sb5-xSnx flakes (x = 0.03), directly relevant to the statement that such a state has been overlooked and to filamentary alternatives.
