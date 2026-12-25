# Phase 1: Checklist and reference triage

## A. Checklist
Core cards (all seven apply). Techniques given ad hoc items: polarized temperature-dependent Raman spectroscopy; DFT phonon calculations.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis code available or reproducible from the description? | C-AVAILABILITY | all |
| P-2 | Do quantities carry uncertainties, propagated into ratios, with calibration described? | C-UNCERTAINTY | Raman, Cp, R |
| P-3 | Is there a comparison where the claimed effect should be absent, and are alternatives tested by measurement? | C-CONTROLS | mechanism |
| P-4 | Are fitting, background and normalization steps described and robust? | C-PROCESSING | Raman fits |
| P-5 | Does the strength of evidence match the claim, with conclusions no stronger than results? | C-EVIDENCE | abstract, conclusion |
| P-6 | Do text, tables, figures and SI agree, and can derived numbers be recomputed? | C-CONSISTENCY | all |
| P-7 | Are sample numbers, selection and scatter stated and consistent? | C-STATISTICS | all |
| P-8 | Do frequencies and widths of the same phonon agree between polarization geometries, since polarization selects intensity, not the phonon self-energy? | ad hoc (reviewer reasoning and the paper's SI Sec. IV) | Figs. 7, S4 |
| P-9 | Do observed intensities obey the Raman tensor selection rules for the stated axes? | ad hoc (Loudon, C-001) | Figs. 4, S2 |
| P-10 | Is the anharmonic decay law used consistent with the standard form, with the same definition for all modes? | ad hoc (Balkanski et al., C-002; formula unverified) | Figs. 6, 7 |
| P-11 | Is a Fano asymmetry distinguished from overlapping peaks? | ad hoc (Fano, C-003) | Fig. S5 |
| P-12 | Are imaginary phonon modes checked for convergence and against the observed structure, and is any e–ph claim backed by an e–ph calculation? | ad hoc (no benchmark opened; reviewer judgement, unverified) | Fig. 3 |

C-AVAILABILITY has no other card dropped.

## B. Reference triage
Record check: identifiers looked up with verify_citations.py, Crossref and OpenAlex (see `07_verification.md`).

| Ref | Role | Cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 27 Yao 2024 | sole support for "FSN insufficient" and strong-coupling limit | p2 | matches | none found | high |
| 23 Dai 1992 | source of Δ = 41 meV | p2 | matches | none found | high |
| 13 Liu 2023 | θD; anisotropic transport | p2, p10 | matches | none found | medium |
| 20 Watson 2023 | no nesting at q | p2 | matches (journal name missing) | none found | medium |
| 19 Fleming 1990 | q_CDW; reflections to 200 K | p2, p8 | matches | none found | medium |
| 28/62 Zhao 2022 | prior polarized Raman; listed twice | p3, p6 | matches | none found | medium |
| 39 Rawat 2024, 49 Tediosi 2009 | comparison for λ | p9 | 39 lookup failed in script, found by OpenAlex; 49 same | none found | high (49) |
| 24 Spijkerman 1995 | two modulations | p2 | matches (OpenAlex) | none found | medium |
| 14 Chen 2021 | topological states in Ta2MXy | p2 | mismatch: record title is TaNiTe5, cited as Ta2NiSe5 | none found | low |

Other references (1–12, 15–18, 21, 22, 25, 26, 29–38, 40–48, 50–61): background or method, low priority. Mismatches: ref 2 (cited 2019, record 2020). Ref 36 is dated 2002 in the paper; the record is 1986 with a later online date. Refs 50 and 53 not checked (no identifier found or book chapter).

Incomplete citations: ref 20 lacks the journal name; ref 46 author list is garbled; refs 28 and 62 are duplicates.

Relevant work not cited: none named.
