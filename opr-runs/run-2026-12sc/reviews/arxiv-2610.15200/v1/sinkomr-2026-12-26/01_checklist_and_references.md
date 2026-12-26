# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques with ad hoc items: focused-ion-beam implantation and trench metrology; four-terminal transport (R(T), I-V, J_C); I_C R scaling analysis; TDGL simulation. Ad hoc items are marked "unverified judgement": no benchmark source was opened for them.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the results available? | C-AVAILABILITY | all |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | Eq. 1, Fig. 7, TDGL |
| P-3 | Are uncertainties stated and carried through? | C-UNCERTAINTY | Figs. 2, 4, 5, 7 |
| P-4 | Is instrument calibration (beam current, size, thermometry) described? | C-UNCERTAINTY | Table 1 |
| P-5 | Is there an unimplanted control for each main result? | C-CONTROLS | J_C, Tc |
| P-6 | Are ordinary alternatives tested by measurement? | C-CONTROLS | interpretations |
| P-7 | Are all processing steps given? | C-PROCESSING | Tc, R, offsets |
| P-8 | Do results survive other processing choices? | C-PROCESSING | R window, Tc definition |
| P-9 | Do conclusions match results in scope? | C-EVIDENCE | abstract, Sec. 4 |
| P-10 | Is there a second independent line of evidence? | C-EVIDENCE | moats, pinning |
| P-11 | Are values within established limits? | C-EVIDENCE | J_C, rho |
| P-12 | Same samples and values everywhere? | C-CONSISTENCY | all |
| P-13 | Can derived numbers be recomputed? | C-CONSISTENCY | fluences, rho, J_C |
| P-14 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2, 4, 5 |
| P-15 | Are separate panels separate data? | C-CONSISTENCY | Figs. 4, 5 |
| P-16 | Number of independent lines stated? | C-STATISTICS | all |
| P-17 | Exclusions and selections disclosed? | C-STATISTICS | 250 nm, omitted points |
| P-18 | Is scatter consistent with the noise? | C-STATISTICS | Figs. 5, 7 |
| P-19 | Is trench depth measured on the film it is quoted for? | ad hoc (FIB), unverified judgement | Sec. 3.6 |
| P-20 | Is implanted composition or damage depth measured? | ad hoc (FIB), unverified judgement | Secs. 3.2, 3.3 |
| P-21 | Is J_C referenced to a measured unimplanted device? | ad hoc (transport), unverified judgement | Sec. 3.4 |
| P-22 | Is Tc in a scaling law determined independently of I_C? | ad hoc (scaling), unverified judgement | Sec. 3.6 |
| P-23 | Are TDGL parameters given and tied to measurement? | ad hoc (TDGL), unverified judgement | Sec. 3.5 |

Dropped: blinding and randomisation parts of C-CONTROLS and significance-threshold part of C-STATISTICS (no hypothesis tests or subjective scoring).

## Part B: Reference triage

| Ref | Role | Where | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [8] Kapur et al. (moats) | background: moats | Sec. 1 | matches as arXiv:2602.18345; journal citation not checked | none seen | low |
| [9] Kapur et al. (imaging) | background | Sec. 1 | arXiv:2506.01906 found (preprint year 2025; cited journal year 2026) | none seen | low |
| [18] Tolpygo et al. 2015 | source of 30 MA/cm² | Sec. 3.4 | matches | none reported by the lookup | high |
| [27] Tolpygo et al. 2014 | source of 30 MA/cm² | Sec. 3.4 | matches | none reported | high |
| [29] Johnson and Moulton 1990 | comparison for broad-beam estimate | Sec. 3.6 | matches (doi:10.1080/10420159008213073) | none reported | high |
| [25] Kohopää et al. 2024 | resistivity comparison | Sec. 3.3 | matches | none reported | medium |
| [26] Bishop et al. 1985 | Nb-Si alloy Tc | Sec. 3.3 | matches | none reported | medium |
| [28] Tinkham | depairing scaling | Sec. 3.6 | not checked (book); scaling rederived in claim D-06 | not checked | medium |

Background, low priority: [1]–[7], [10]–[17], [19]–[24]. Records matching by DOI: [2]–[5], [11], [12], [16]–[22], [24]. Not checked (no identifier in the paper, or my first identifier guess did not resolve to the cited work): [1], [6], [7], [10], [13]–[15], [23]. No record looked up is reported as retracted.

- Incomplete or placeholder citations: none found.
- Uncited relevant work: none named.
