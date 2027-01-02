# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (none dropped; the life-science items on randomization and blinding do not apply and were left out).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | Figs. 3, 4, S9 |
| P-3 | Does each derived quantity carry an uncertainty and a method? | C-UNCERTAINTY | s, n, m*, θ, BF |
| P-4 | Is there a control in which the claimed effect should be absent? | C-CONTROLS | Fig. 4 |
| P-5 | Is each alternative to the headline interpretation tested by a measurement? | C-CONTROLS | QHE, NLHE |
| P-6 | Is each processing step described, and are results robust to it? | C-PROCESSING | symmetrization, FFT, smoothing in S. Fig. 9 |
| P-7 | Is the evidence in proportion to each claim, with independent lines? | C-EVIDENCE | headline claims |
| P-8 | Are conclusions stated no more strongly than the results? | C-EVIDENCE | Abstract, Sec. IV |
| P-9 | Are samples and values the same everywhere? | C-CONSISTENCY | A–E, BF, V⊥ |
| P-10 | Can derived numbers be recomputed? | C-CONSISTENCY | s, n, θ |
| P-11 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1–4, S1–S10 |
| P-12 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 1, 2, S1 |
| P-13 | Is the number of samples stated and replication shown? | C-STATISTICS | A–E |
| P-14 | Does the scatter fit the measurement noise, and are analysis choices disclosed? | C-STATISTICS | Figs. 4, S9 |
| P-15 | In the quantum Hall regime is ρxx much smaller than ρxy (or is the conductivity tensor used) before a step height is turned into a degeneracy? | ad hoc (QHE); benchmark Ref. [18], Ref. [21] | Fig. 3a |
| P-16 | Are conductance quantization, minima of σxx or σzz, and agreement between samples shown? | ad hoc (QHE); benchmark Ref. [20] | Figs. 1, 2, S1 |
| P-17 | Are all Fermi-surface pockets counted in Luttinger and Hall comparisons? | ad hoc (SdH); benchmark Ref. [21] | Sec. III A |
| P-18 | Are the Lifshitz–Kosevich field window and Zeeman angle dependence treated correctly? | ad hoc (SdH); benchmark Ref. [20] | Fig. 3b, S4 |
| P-19 | Is the second-harmonic signal tested against crystal direction, contacts, heating and thermoelectric voltages? | ad hoc (NLHE); benchmark Ref. [40], Ref. [26] | Fig. 4 |
| P-20 | Is the scaling of E⊥/E∥² with conductivity fitted and read correctly? | ad hoc (NLHE); benchmark Ref. [40] and Du et al. 2019 | S. Fig. 9 |

Ad hoc items were written for quantum Hall magnetotransport, quantum-oscillation analysis and nonlinear Hall measurements.

## Part B: Reference triage

Record check: the 47 references with a DOI or arXiv identifier, out of 50, were looked up with `verify_citations.py`. Records match for all but [48] and [49], whose identifiers were supplied by the reviewer and were wrong; [48] (Nat. Mater. 23, 1671) and [49] (Sci. Rep. 8, 15322) were then found by a Crossref title search as cited. No notice was reported by the lookup. [27], [28] are a book and a journal without identifier (not checked); [29] is the supplementary-material entry.

| Ref. | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [21] Kondo 2021 | sole source of band structure, BF, valley count, double structure | Intro, III A, III B, IV | matches | high |
| [18] Liu 2021 | basis of the degeneracy method; comparison s = 2 | Intro, III A | matches | high |
| [20] Sakai 2020 | BaMnSb2 QHE; double minimum and q-quadratic term | III A | matches | high |
| [25] Li 2016 | tetragonal report; quasi-2D; prior SdH | III A | matches | medium |
| [26] Min 2023 | NLHE in BaMnSb2; time-reversal approximation | III B | matches | medium |
| [37] Sodemann & Fu | symmetry basis of the domain argument | III B | matches | medium |
| [40] Kang 2019 | NLHE characteristics and scaling | III B, supplement | matches | medium |
| Du 2019 (supplement ref. 2) | disorder scaling law | supplement | matches (checked in Phase 7) | medium |
| [31] Masuda 2016 | basis of the step-height equation | III A | matches | medium |
| [30] Mao 2001 | metallic c-axis junction example | III A | matches | low |

Background, low priority: [1]–[17], [19], [22]–[24], [27]–[29], [32]–[36], [38], [39], [41]–[50].

Incomplete citations: [29] carries "[URL will be inserted by publisher]"; the text cites "Kondo et al. [20]" where Kondo et al. is [21] (p. 13); the supplementary notes are cited as "Note 1" and "Note 3", but the file has no number 3.

Relevant work not cited: Du et al., Nat. Commun. 10, 3047 (2019) is cited in the supplement only. No other specific omission is asserted.
