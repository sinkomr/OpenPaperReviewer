# Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: temperature- and polarisation-dependent Raman spectroscopy with line-shape and temperature fits (ad hoc items P-13 to P-17); DFT/DFPT phonons and band structure (P-18 to P-20); heat capacity and transport (core cards only).

| Item | Question | Source | Applies at |
|---|---|---|---|
| P-1 | Are data and analysis described well enough to check? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry uncertainties, with their origin? | C-UNCERTAINTY | Tables S2-S3, Figs. 5-7 |
| P-3 | Is Raman frequency calibration and resolution given? | C-UNCERTAINTY | Methods |
| P-4 | Is there a comparison where the claimed effect should be absent? | C-CONTROLS | N3, N6, ZF modes |
| P-5 | Are ordinary alternatives tested for each headline interpretation? | C-CONTROLS | Secs. 2.5-2.6 |
| P-6 | Are fitting choices (peak number, background, window) stated and robust? | C-PROCESSING | Figs. 4-7, S3, S5 |
| P-7 | Is the evidence in proportion to each tier-3 claim? | C-EVIDENCE | abstract, conclusion |
| P-8 | Do conclusions match specific results? | C-EVIDENCE | abstract, conclusion |
| P-9 | Do text, tables, figures and SI give the same values? | C-CONSISTENCY | whole paper |
| P-10 | Can ratios and fit curves be recomputed from the quoted inputs? | C-CONSISTENCY | Tables S2-S3 |
| P-11 | Are the numbers of crystals and repeat measurements stated? | C-STATISTICS | Methods |
| P-12 | Is the scatter consistent with error bars? | C-STATISTICS | Figs. 6, 7, S4 |
| P-13 | Is a mode's frequency and width treated as independent of the light polarisation, the Raman tensor setting intensity only? | ad hoc (C-016) | Sec. 2.6 |
| P-14 | Is laser heating excluded (power, spot, temperature check)? | ad hoc (unverified judgement) | Methods |
| P-15 | Is the anharmonic model stated in the form actually fitted? | ad hoc (C-012) | p. 9, Tables S2-S3 |
| P-16 | Is an electron-phonon coupling strength a defined, comparable quantity? | ad hoc (C-008) | Sec. 2.6 |
| P-17 | Is a Fano analysis separated from overlapping peaks and background? | ad hoc (unverified judgement) | Fig. S5 |
| P-18 | Are the q points exactly represented by the supercell, and convergence shown? | ad hoc (C-011) | Fig. 3a |
| P-19 | Does the calculated instability sit at the measured CDW wave vector? | ad hoc (C-002, C-013) | Sec. 2.3 |
| P-20 | Is electron-phonon coupling calculated where it is claimed from first principles? | ad hoc (C-013) | abstract, conclusion |

No core card was dropped. There are no user concerns.

## Part B: Reference triage

Record checks used Crossref and OpenAlex (2026-12-22).

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 13 Liu 2023 | comparison (transport), background | pp. 2, 4, 10 | matches | none found | medium |
| 19 Fleming 1990 | source of q_CDW; 200 K claim | pp. 2, 8 | matches | none found | high |
| 20 Watson 2023 | ARPES nesting statement | p. 2 | matches (journal name missing in list) | none found | high |
| 23 Dai 1992 | gap value for coupling ratio | p. 2 | matches | none found | high |
| 24 Spijkerman 1995 | q and 2q modulations | p. 2 | matches | none found | medium |
| 27 Yao 2024 | basis of "FSN insufficient" and strong coupling | p. 2 | matches | none found | high |
| 28 Zhao 2022 | prior Raman work; mode indicator | pp. 3, 6, 7 | matches | none found | high |
| 36 Sunshine and Ibers | lattice parameters | p. 4 | mismatch: year cited 2002, print year 1986 (2002 is also in the record, apparently the online date) | none found | low |
| 48 Kuiri 2020 | e-ph fit form | p. 10 | matches | none found | medium |
| 49 Tediosi 2009 | comparison for coupling strength | p. 10 | matches | none found | medium |
| 50 Song 2026 | anharmonicity comparison | p. 10 | matches | none found | medium |

Background, low priority: 1, 3-9, 12, 14-18, 21, 25, 26, 29, 30, 32, 34, 35, 37, 38, 40-43, 46, 47, 51, 52 (records found and matching where returned). Record mismatch: 2 (cited 2019, vol. 3; record 2020, vol. 2). Ref 10: the identifier for vol. 107, 165123 matches the cited title. Not checked (lookup rate-limited or no record returned): 11, 22 (record found for the title, 2017, matches), 31, 33, 39, 44, 45.

Incomplete citations: ref 20 lacks the journal name; ref 46 author list is truncated; no "[ref]" placeholders.

Uncited work a reader would expect: C-002 reports that the 2q-order fluctuations persisting to about 200 K come from a study of independent q and 2q distortions (Lüdecke, Schneider and van Smaalen 2000); the paper attributes the persistence to ref 19 only. The Lüdecke paper itself was not opened.
