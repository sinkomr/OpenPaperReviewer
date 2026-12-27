# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: PLD with N plasma; XRD/XRR/DSM; XPS; ToF-SIMS; XANES; STEM with EDS/EELS/GPA; DFT; van der Pauw transport; OER electrochemistry. Ad hoc items written for XPS quantification, thin-film transport on SrTiO3, OER electrochemistry and DFT. No core card was dropped; C-EVIDENCE item 4 and C-CONSISTENCY item 4 are kept.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry uncertainties and calibration? | C-UNCERTAINTY | N/O, c, currents, slopes, EELS |
| P-3 | Is there a comparison where the N effect should be absent (N-free film grown at the same low O activity)? | C-CONTROLS 1 | S1 against S2–S4 |
| P-4 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | expansion, activity, decay |
| P-5 | Are processing steps described (fits, backgrounds, iR, normalization)? | C-PROCESSING | XPS, EELS, Tafel, fits |
| P-6 | Is each conclusion tied to a result, no stronger? | C-EVIDENCE | abstract, conclusions |
| P-7 | Does more than one technique support each headline claim? | C-EVIDENCE 2 | headline claims |
| P-8 | Do values agree between text, figures and supplement? | C-CONSISTENCY 1, 2 | activity, Tafel, DFT, ECSA |
| P-9 | Do figures show what the text says? | C-CONSISTENCY 3, 4 | all figures |
| P-10 | Is the number of independent films and runs stated? | C-STATISTICS | all |
| P-11 | Are XPS ratios corrected for analyser transmission and settings, and overlapping O species? | ad hoc (C-009) | N/O |
| P-12 | Is substrate conduction (O vacancies in SrTiO3) excluded in transport? | ad hoc (C-007, C-008) | Fig. S6 |
| P-13 | Are ECSA, reference electrode and O2 product handled by recommended protocol? | ad hoc (C-010, C-011) | Figs. 5, 6, S7 |
| P-14 | Is the baseline film's activity compared like for like (method, thickness)? | ad hoc (C-001) | Fig. 5c, p. 8 |
| P-15 | Are DFT spin, magnetic order, correlation treatment and relaxation criteria stated? | ad hoc, unverified judgement | Methods, Fig. 4 |

## Part B: Reference triage

Record lookup run on 62 references with a DOI found by bibliographic search (verify_citations.py): 61 matched, 1 lookup failed (ref 31, HTTP 429; background). Ref 41 (a 2025 thesis) has no DOI: not checked.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 53 | source of the number "~6 µA" for undoped LFO | p. 8, p. 10 | matches | none | high |
| 15 | LaNiO3 benchmark 330 µA | p. 8 | matches | none | high |
| 43 | sole support for "low N solubility in perovskite lattices" | p. 4 | matches | none | medium |
| 38 | support for depth/pressure dependence and activity decay | pp. 4, 9 | matches | none | medium |
| 55 | comparison: 2 nm lattice-O exchange depth | p. 10 | matches | none | medium |
| 52 | support for EDS/EELS light-element limits | p. 6 | mismatch: authors (J. C. Williams and N. E. Paton, not D. B. Williams and C. B. Carter), pages 407–475 not 407–432 | none | medium |
| 42 | XPS sensitivity factors | p. 13 | matches | none | medium |
| 56 | pH dependence and lattice oxygen | p. 10 | matches | addendum and erratum on the record; background to a general statement | low |
| 51 | EELS preferred over EDS for O | p. 5 | matches | none | low |

Other references, background, low priority: 1–14, 16–37, 39, 40, 44–50, 54, 57–63. None has a mismatch or notice; 31 not checked (lookup failed), 41 not checked.

Incomplete citations: ref 39 has no volume or pages; refs S1 and S2 are in the supplement only. No "[ref]" placeholders.

Relevant work not cited: SrTiO3 substrates are known to become conducting through O vacancies during low-pressure PLD (Siemons et al., C-007; Kalabukhov et al., C-008), which bears directly on Fig. S6. The paper mentions the possibility and cites nothing.
