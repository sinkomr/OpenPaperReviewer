# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Young & Kane 2015 | full_text | error | unsupported | kept for single-particle symmetry protection; removed from D-05, I-2, B-08; E-04 interaction statement restated as the reviewer's inference |

Valid: C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-014, C-015 (14 sources).

Record lookup: 13 matched; C-012 and C-013 were reported as mismatches only because the reference text lacked a year, now added. Quotations: those of the 13 full-text sources were found mechanically in the downloaded copies; those of C-007 and C-008 were found in the abstracts re-fetched from OpenAlex, which lists no open copy.

The correction notice on the paper's reference [17] (Phase 1) was rechecked: Crossref lists a correction dated 2024-03-06 under the article's own DOI. No claim or finding rests on it, so it has no citation entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03, I-1 mixing window | ±0.02 Å⁻¹ | ±0.024 Å⁻¹ | 3 × 30 meV / 3800 meV·Å; conduction weight at 3V = ½(1 − 3/√13) = 0.08 | yes |
| D-03, I-1 ratio of patch width to window | about ten times | 3 to 10 times | 0.15/0.047 = 3.2; 0.45/0.047 = 9.6. The full patch width had been set against the half-window | no, corrected |
| D-05 mirror partners | 0.52/0.88, 0.63/0.76 | sums 1.40, 1.39 | 2 × 0.70; positions re-read from Fig. 4b at 600 dpi | yes |
| E-04, I-5 | more than ten times V | 13 to 27 | 400/30, 400/15 | yes |
| B-05 | −1.07 eV | −1.07 eV | −3.95 × (0.97 − 0.70) | yes (a straight-line value only) |
| B-06 | 0.72 Å⁻¹ | 0.72 | 0.82 − 0.37/3.65 | yes |
| B-09 | 1.7 zone periods | 1.7 | 1.0 / 0.60 | yes |
| C-05 | arrows at −0.09, +0.15 Å⁻¹ | −0.10, +0.14 | re-read from Fig. 3c | yes |

## 3. Quotations

All 36 claim texts were matched against the paper text by `build_claims.py`: 30 exact. B-09, C-02, C-03, C-06, D-05 and D-06 were not matched (line-break hyphenation, superscripts); each was compared by eye with the rendered pages 3 to 5 and is verbatim apart from those layout features, and correctly located. Short quotations in the synthesis ("Direct spectroscopic evidence", "establish") are in the paper.

## 4. Consistency

No verdict, severity or confidence differed between the scrutiny blocks, the synthesis table and `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-03 (Critical) | S1 shows steep streaks and S2 strong enhancement where the branches cross E_F (located off resonance, Fig. 2c), with little weight at Γ̄ | partly | answered with evidence: streaks now acknowledged; no bending, gap, temperature or matrix-element test, so verdict and severity stand | — |
| D-04 (Critical) | S2 also has weight at the D1 arrows, so the cleaves are complementary | no | answered with evidence; wording on non-repetition narrowed | — |
| E-05 (Critical) | DFT gives the orbital basis and resonance shows 4f weight | yes, E-05 | none | — |
| C-03 (Major) | Flat 4f5/2 peak plus transport evidence of Kondo behaviour | yes | none | — |
| C-04 (Major) | Figs. 3c,d and the model show bending | yes | none | — |
| C-05 (Major) | Intensity visibly varies and the model links it to intersections | yes | none | — |
| C-06 (Major) | Coupling is evident from resonance and Kondo behaviour | yes, Alternatives | none | — |
| C-07 (Major) | Parameters are stated to be phenomenological (p. 4) | yes: no observed reconstruction remains to be compared | none | — |
| D-02 (Major) | Enhancement is visible at the arrows of the named branch | yes | none | — |
| D-05 (Major) | Each intersection is described locally (p. 4), so partners may be treated separately | no | answered with evidence | — |
| D-06 (Major) | Follows from the agreement with the model | yes | none | — |
| E-04 (Major) | Symmetry protects the crossing whatever the renormalization (p. 5) | partly | none: the passage supports expectation of preservation, not that these results test it | — |
| E-06 (Major) | It is offered only as a counterpart, not a test | yes: no participation or renormalized velocity is shown | none | — |

No verdict, severity or confidence was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Young & Kane cited for mirror-partner equivalence, for the B-08 assignment and for protection "regardless of interaction strength" | attributions removed or restated as reasoning | group_B, group_D, group_E, checklist, synthesis, citations.json | B-08, D-05, E-04 | no |
| 2 | Observed patches said to be "about ten times" the mixing window | 3 to 10 times, labelled indicative | group_D, methods, synthesis | D-03 | no |
| 3 | Review said no conduction branch is visible in Fig. 4a, although S1 has faint steep streaks | streaks described; statement narrowed to no branch traceable into the f level | group_D, methods, synthesis | D-01, D-03 | no |
| 4 | "The second cleave does not repeat the first", although S2 also has weight at D1 | narrowed | group_D, methods, synthesis | D-04 | no |
| 5 | CeAgSb2 study: resonance (3d–4f) and the quantity showing momentum dependence (intensity ratio) not stated | stated, including that it supports using such dependence as a sign of weak hybridization | group_C, group_D, checklist, benchmarks, synthesis | C-03, D-03 | no |
| 6 | C-06 block said all three cited works use dispersion and temperature; one uses intensity ratios | restated per source | group_C | C-06 | no |
| 7 | −1.07 eV could read as the correct crossing energy | labelled a straight-line value | group_B, synthesis | B-05 | no |
| 8 | C-012 and C-013 references lacked years | added | citations.json | none | no |
| 9 | C-03 had an empty "Blocked by" line, which `claims.json` filled with the next line | line removed | group_C, claims.json | C-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in the role that was in error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-007 and C-008 were checked at abstract level only.
