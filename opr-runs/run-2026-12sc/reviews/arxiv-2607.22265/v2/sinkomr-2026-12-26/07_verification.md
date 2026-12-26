# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error. `citations.json` holds all nine.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Larsen et al., J. Electrochem. Soc. 153, G1051 (2006) | metadata | could not open | — | stays unverified; only B-08 (Cannot Evaluate, Minor) touches it |
| C-009 | Karuppannan et al., Adv. Mater. Interfaces 12, 2500020 (2025) | metadata | could not open | — | stays unverified; no finding rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-007, C-008 (7 sources). All nine records match on first author, year and title (Crossref, by script). The quotations of the seven valid sources were found in the local preprint copies. Those of C-001 and C-005 match only in a non-layout text extraction. Versions read are preprints, as noted in `citations.json`. The Phase 4 search logs for C-006 and C-009 were not repeated, since no Critical or Major finding rests on them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-06, D-01: Fig. 9(c) non-TLS segments (600 dpi, pixel boundaries) | RT 26, ~1; 300 °C 1.5–0.65 | RT 26.2, 1.2, 0.7, 1.1; 100 °C 10.4, 3.4, 3.4, 4.4; 200 °C 2.7, 0.8, 1.7, 4.4; 300 °C 1.45, 1.0, 1.35, 0.65 (e-6) | segment = difference of boundaries, about 20.3 px per 1e-6 | yes |
| D-06: segment reading against Fig. 8, 300 °C | 2.6, 1.7, 1.85, 1.05 | 2.55, 1.73, 1.83, 1.05 against 1/median 2.5, 1.6, 1.5, 1.0 (e-6) | non-TLS + TLS; 1/(4.0e5, 6.2e5, 6.8e5, 1.0e6) | yes |
| Same, unetched RT, 100, 200 °C | not stated | 27.1, 11.4, 3.6 against 26, 11, 3.6 (e-6) | 1/(3.8e4, 9.3e4, 2.75e5) | yes, supports the reading |
| D-06: cumulative reading, 300 °C Stropic | 7.3e-6 | about 7.2e-6 | 4.45 + 2.7 | yes |
| D-06: trimmed RT totals (added in this phase) | 1.8, 1.35, 1.6e-6 | same | 1.2+0.6, 0.7+0.65, 1.1+0.5 | yes |
| D-04: inset means over bar segments | 3 to 6 times | 3.7, 3.9, 6.4, 4.5 | 4.1/1.10, 2.8/0.72, 3.05/0.48, 1.8/0.40 | no, corrected to about 4 to 6 |
| D-04: largest unetched 300 °C loss; best resonator TLS | 3.8e-6; 0.33e-6 | 3.77e-6; 0.33e-6 | 1/2.65e5; 1/2.1e6 − 1/6.7e6 | yes |
| C-03, C-04 | 26; 38 | 26.3; 38.3 | 1.0e6/3.8e4; 2.3e6/6e4 | yes |
| C-05 | 5.5; 57 | 5.5; 57.5 | 2.3e6/4.2e5; 2.3e6/4e4 | yes |
| C-06 | 1.47 | 1.47 | 1.0e6/6.8e5 | yes |
| C-02: fit inset | Qi/Qc ≈ 0.4, Qi ≤ 2e5 | 0.38, 1.9e5 | 10^(−2.8/20) = 0.724; 1/0.724 − 1; × 5e5 | yes |
| D-12 | 17; 2.7 | 16.8; 2.7 | hf/2kT and ħf/2kT at 7 GHz, 10 mK | yes |

The bars are stacked. In the alternative reading (overlaid bars drawn from zero) the unetched chip would have the lowest loss at 300 °C, against Fig. 8.

## 3. Quotations

All 44 claim texts were matched against the paper's text: 37 exact, 6 as words only (B-02, C-01, C-02, C-03, D-06, E-01; symbols and superscripts), 1 not found (E-04). E-04 was checked by hand: the sentence is split across pages 3 and 4 by Fig. 2 and is verbatim.

## 4. Consistency

No claim differed between its scrutiny block, the synthesis table and `claims.json` before this phase. `claims.json` was rebuilt from the registry and the blocks after the changes below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-06 (was Critical) | Each assignment holds where the lever was tested alone: heating on unetched chips, trimming on the 300 °C film | partly | verdict changed from Contradicted to Partially Supported; severity lowered to Major | §2.4 and Fig. 9(c) with Fig. 8: non-TLS falls 26 to 1.5e-6 on unetched chips with TLS near 1e-6, and TLS falls 1.1 to 0.4e-6 on trimmed 300 °C chips. A narrower form stands (each assignment in the setting where the lever was tested alone), so the verdict is Partially Supported and the rubric's headline rule gives Major. Independence itself does not stand, and the block and I-1 say so |
| D-04 | The inset may show a fitted zero-power TLS parameter | yes, in the block | none | — |
| D-01, D-02, D-08, D-09, D-10 | Unetched trend and bar ordering are monotonic; SA attribution follows [43] | yes | none | — |
| D-07, A-04 | The same EDS scan resolves the MA oxide, so it could resolve a buried one | no | answered with evidence: the MA oxide is only a small bump above noise in Fig. 4(c) | — |
| C-02 | §2.4 and the Fig. 9 caption say it is the best resonator | partly | none: the abstract and §1 quote the value without saying so, and the fit inset does not match | — |
| C-03 | 6e4 and 2.3e6 are both best resonators, so the comparison is like for like (38 times) | yes: best to best and median to median are both given | none: the abstract does not say they are extremes, and the typical factor is 26 | — |
| C-06 | Best resonators give 2.1 times | yes | none | — |
| B-04, B-05 | Supplementary Note S1, not available, may hold measurements | no | confidence lowered from High to Medium; verdicts and severity unchanged | — |
| C-07, C-09 | Note S3 gives a depth control | yes, under C-08 | none: one chip per recipe and depth rising with Qi remain | — |
| C-08 (was Major) | §2.3 reports the control and points to Note S3; only the note is missing from the record | partly | severity lowered to Minor | §2.3: the control is stated as done with consistent performance. Supplying the note would leave the conclusion as written; the depth confound in the main text is carried by C-09 |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-06 rated Critical although narrower forms of both assignments stand | Partially Supported, Major; block and issue I-1 state what stands; trimmed RT totals added; "no temperature trend" made specific | group_D, synthesis, claims.json | D-06 | yes: Contradicted to Partially Supported |
| 2 | C-08 rated Major for a missing supplement | Minor | group_C, synthesis, claims.json | C-08 | no |
| 3 | B-04, B-05 High confidence although the supplement was not seen | Medium | group_B, synthesis, claims.json | B-04, B-05 | no |
| 4 | Inset-to-bar factor "3 to 6" | about 4 to 6 | group_D, synthesis, 05_methods | D-04 | no |
| 5 | Evidence on two points was not used | Added the weak MA oxygen bump (A-04) and the statement in [41] that boundaries inside the film are unlikely to add loss (D-07) | group_A, group_D | A-04, D-07 | no |
| 6 | Appendix B read "et al. or co-authors" | "et al." | synthesis | none | no |
| 7 | "Roughness not measured" stated without sight of the supplement | "no measurement reported (in the main text)" | group_B, synthesis, claims.json | B-05 | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (B-08, on the attribution of SF6 roughness to redeposition); C-009 (reference list notes only; no finding).
