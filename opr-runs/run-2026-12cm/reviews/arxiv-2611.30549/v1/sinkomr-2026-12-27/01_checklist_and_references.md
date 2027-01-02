# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: fs-laser powder processing, XRD phase identification, Raman, EDX composition, four-point-probe transport, Li half-cell electrochemistry and impedance. Ad hoc items are written for XRD, Raman, EDX, four-point probe and electrochemistry. None for SEM or optical microscopy.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Is the data behind XRD, Raman, transport and cycling available? | C-AVAILABILITY | whole paper |
| P-2 | Does each quantity carry an uncertainty that includes thickness, area-to-area spread and geometry? | C-UNCERTAINTY | Table 6, SM1, thicknesses, Ti:Nb |
| P-3 | Are EDX, XRD, Raman and four-point-probe calibrations or corrections described? | C-UNCERTAINTY | pp. 5-6 |
| P-4 | Is there a comparison with the unprocessed powder mixture or a furnace-made TNO? | C-CONTROLS | Figs 6, 9, 11, 12 |
| P-5 | Are ordinary alternatives to each phase and performance interpretation tested? | C-CONTROLS | Secs 3.2-3.5 |
| P-6 | Are XRD and Raman processing steps (background, smoothing) stated? | C-PROCESSING | Figs 6, 9, 11 |
| P-7 | Is each headline supported by independent measurements? | C-EVIDENCE | headlines |
| P-8 | Are conclusions stated no more strongly than the results? | C-EVIDENCE | Abstract, Sec. 4 |
| P-9 | Is any value far beyond or below what others report, and is that said? | C-EVIDENCE | ρ, capacity |
| P-10 | Are conditions, compositions and values the same everywhere (Table 5 vs text, circuits vs Table SM2)? | C-CONSISTENCY | Tables 5, SM2; Fig. 12D |
| P-11 | Can derived numbers be recomputed (F, Neff, ρ, σ, ratios, time per cm2)? | C-CONSISTENCY | Tables 1-4, 6 |
| P-12 | Do figures show what the text says? | C-CONSISTENCY | Figs 6, 9, 11, 12 |
| P-13 | How many independent films, areas and cells stand behind each result? | C-STATISTICS | all |
| P-14 | XRD: is each identification checked against the other candidate Wadsley-Roth and Nb2O5 phases, with all peaks indexed or phase fractions refined? | ad hoc (unverified judgement) | Figs 6, 9, 11 |
| P-15 | Raman: does each polymorph assignment rest on its strong diagnostic bands? | ad hoc (unverified judgement) | Figs 6, 9, 10, 11 |
| P-16 | EDX: are quantification method, standards, sampled area and uncertainty given, and do the ratios close the mass balance with the phases claimed? | ad hoc (unverified judgement) | pp. 8, 11 |
| P-17 | Four-point probe: is the finite-sample geometric correction stated? | ad hoc (Smits 1958, doi:10.1002/j.1538-7305.1958.tb03883.x) | Table 6 |
| P-18 | Electrochemistry: mass loading, cell count, C-rate basis, baseline of the precursor mixture and of the carbon additive? | ad hoc (unverified judgement) | Sec. 3.5.2 |

No core card was dropped. No user concerns.

## Part B: Reference triage

Record check: `verify_citations.py` was run on all 40 references. All 40 match their registry records; [16] and [27] first failed only because the text extraction cut their DOIs at a line break, and both match with the full DOI. No notice was reported for any record.

| Ref | Role | Where | Priority |
|---|---|---|---|
| [3] Liu 2023, phase diagram | theoretical basis: melting and congruent reactions; 1900 °C | pp. 1-2, 14-15 | high |
| [15] Voskanyan 2020 | thermodynamics supporting the mechanism | pp. 2, 15 | high |
| [36] Inada 2019 | comparison for the conductivity headline | p. 16 | high |
| [35] Sieffert 2025 | comparison for the conductivity headline | p. 16 | high |
| [31] Choi 2017 | support for Ti2Nb10O29 as an intermediate | p. 14 | medium |
| [18] Sotillo 2022 | precursor method; prior electrical result | pp. 2, 3, 16 | medium |
| [27] Escobar-Alarcón 1999 | rutile Raman band | p. 10 | medium |
| [30] Ojeda 2003 | fused silica Raman bands | p. 13 | medium |
| [29] Jehng 1991 | TT-Nb2O5 Raman assignment | p. 12 | medium |
| [38] Lin 2015 | CV assignment | p. 17 | medium |
| [39] Griffith 2021 | capacity comparison | p. 18 | medium |
| [33] Griffith 2019 | conductivity of TNOs | p. 16 | medium |
| [32] Ding 2020 | definition of LIBT | p. 15 | medium |
| [7], [24] | TNO Raman and grain-size statements | pp. 9-10, 13 | medium |

Background, low priority: [1], [2], [4]-[6], [8]-[14], [16], [17], [19]-[23], [25], [26], [28], [34], [37], [40].

**Incomplete or placeholder citations:** none found. **Uncited work a reader would expect:** none named; no source for this was opened.
