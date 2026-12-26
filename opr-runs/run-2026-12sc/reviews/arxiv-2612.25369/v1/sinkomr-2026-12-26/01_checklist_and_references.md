# Phase 1: Checklist and references

## Part A: Checklist

No user concerns. Techniques with ad hoc items: XPS peak fitting and depth profiling, electrical transport, XRD. No core card was dropped.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | whole paper |
| P-2 | Do reported quantities carry uncertainties that are carried through? | C-UNCERTAINTY | XPS, Tc, ρ, a |
| P-3 | Is there a control in which the NbCl₅ effect should be absent (NbCl₅-free, at each temperature)? | C-CONTROLS | Secs. 3.1–3.4 |
| P-4 | Are ordinary alternatives (thermal reduction, TMA reduction, oxide dissolution, reactor memory) tested? | C-CONTROLS | Secs. 3.2–3.4, S3 |
| P-5 | Is every processing step described (fits, background, peak positions)? | C-PROCESSING | XPS, XRD |
| P-6 | Does each conclusion match a result shown? | C-EVIDENCE | abstract, conclusion |
| P-7 | Is more than one method behind each headline claim? | C-EVIDENCE | headline |
| P-8 | Do text, figures, tables and SI agree? | C-CONSISTENCY | whole paper |
| P-9 | Are independent samples counted and results replicated? | C-STATISTICS | all series |
| P-10 | Are XPS fit constraints physically justified and stable (Cl-bonded Nb, suboxides)? Benchmark: C-011 | ad hoc (XPS) | Figs. 1–3 |
| P-11 | Are depth-profile concentrations quantitative and checked against another observable? Benchmark: unverified judgement | ad hoc (XPS) | Fig. 7 |
| P-12 | Are Tc and resistivity changes consistent with the claimed impurity level? Benchmark: C-002 | ad hoc (transport) | Secs. 3.3, 3.4 |
| P-13 | Is absolute resistivity consistent with Matthiessen's rule (ρ300 − ρ10 roughly constant)? Benchmark: unverified judgement | ad hoc (transport) | Table S2 |
| P-14 | Are lattice spacings obtained with stated peak fitting, and strain separated from composition? Benchmark: C-012 | ad hoc (XRD) | Figs. 5, 6 |

## Part B: Reference triage

Records were checked with verify_citations.py. All DOI records match except: [21] first-author name order (registry gives the given name as family name; not an error of substance); one SI DOI for Place et al. was broken by text extraction only (the main-list DOI [10] resolves). [22] has a corrigendum (doi:10.1088/1361-6668/adbce1), which states that the conclusions are unaffected.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [20] Knapas 2009 | basis of method; Eqs. 1–2 | Intro, 3.1, 3.2 | matches | none found | high |
| [6] Delheusy 2008 | thermal reduction | 1, 3.1, 3.2 | matches | none found | high |
| [22] Prudnikava 2024 | thermal reduction | 3.1, 3.2 | matches | corrigendum | high |
| [13] Zheng 2022 | TLS loss despite lower Tc | 1, 3.3 | matches | none found | high |
| [26] Koch 1974 | O lowers Tc | 3.3 | matches | none found | high |
| [27] Liu 2025 | O lowers Tc, RRR, expands lattice | 3.3, 3.4 | matches | none found | high |
| [23] Ham 2022 | cap thickness independent of T | 3.2 | matches | none found | medium |
| [24] Ojala 2025, [8], [9], [11], [14], [17], [18] | supports and comparisons | 1, 3.2, S4 | matches | none found | medium |

Background, records matching, low priority: [1]–[5], [7], [10], [12], [15], [16], [19], [21], [25], [28], [29], SI [1]–[13].

- Incomplete or placeholder citations: none.
- Uncited relevant work: the oxygen-diffusion description of native-oxide dissolution on Nb heating (Ciovati 2006, C-013; Lechner et al., C-001) bears directly on the 250 °C transport results.
