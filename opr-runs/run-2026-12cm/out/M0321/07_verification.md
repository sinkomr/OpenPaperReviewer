# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Xiao et al., Mater. Lett. 58, 1620 (2004) | metadata | could not open (as logged in Phase 4; not retried) | — | stays unverified; E-06 (now Minor) does not rest on it alone |
| C-004 | Hau et al., Nat. Nanotechnol. 19, 1831 (2024) | full_text | error | unsupported (its use in F-01; the use in C-07 is valid) | F-01 literature line rewritten on C-005; corrected |
| C-010 | Balasubramanian et al. | abstract | error | misattributed (year given as 2010; it is 2002, J. Electrochem. Soc. 149, A176) | reference and DOI fixed; corrected |
| C-011 | Allars et al., J. Microsc. 300, 191 (2025) | abstract | error | other (authors omitted) | authors, volume and page added; corrected |

Valid: C-001, C-003, C-005, C-006, C-007, C-008, C-009, C-012 (8 sources).

Re-opened in this phase: C-001, C-004, C-008, C-010, C-011. Quotations matched against the files downloaded during the review: C-003, C-005, C-006, C-007. C-009 was read in the downloaded page. C-012 was judged from its recorded quotation. The record lookup was run on the corrected table: 12 matches. For C-001 and C-007 the title differs only by formula markup.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-07, I-1 | 3.59 V, 3.29 V, 0.30 V fall | 3.589, 3.293, 0.296 | 682/190; 843/256 | yes (3.29 V is also stated on p. 4) |
| B-06, B-07 | 756 Wh/kg at cycle 100; 89% | 755; 89.1% | 228×3.31; 228/256 | yes |
| D-10, I-4 | first charge about 345 mAh/g; 0.28 e− and about 90 mAh/g above 256 | 345–347; 0.28; 89–91 | Fig. 2c re-read at higher resolution; (345−256)/320.2 | yes |
| D-04, I-2 | 297/256 at cycle 1; about 236/228 at cycle 100; 86%, 97% | 297/256; about 237/228; 86%, 96% | Fig. 2f re-read at 600 dpi | corrected to 237 and 96% |
| D-04 | about 85% of Cr, 2.5 e− per Cr | 0.85; 2.55 | (0.87−0.11)/(1−0.11); ×3 | yes |
| C-04, I-3 | depth resolution about 2 nm; three slices 105 Å, several times 3.1 nm | 2.19 nm; 3.4 times | 1.97 pm/(0.030)²; 3×35 Å/31 Å | yes |
| D-08 (random) | 251–261 mAh/g | 252–261 | ΔMn×0.6 + ΔCr×0.6, times 320.2 | yes |
| D-07 (random) | 256.2 mAh/g | 256.2 | 0.8×96485/(3.6×83.69) | yes |
| A-03 (random) | Mn 3.70+ | 3.703 | (4−1.209−3×0.191)/0.599 | yes |
| A-05 (random) | about 245 of 4900 pixels | 245 | 70×70×0.05 | yes |
| E-01 (random) | 78, 89, 120% | 78.5, 89.1, 119.8% | 215/274; 228/256; 200/167 | yes |

Fig. 3h was re-read: the two boxed 16c positions in slice 4 are empty, the slice-4 trace is noisier, and slice 6 has a small peak near 31 Å, as C-04 states.

## 3. Quotations

All 53 claim texts were matched against the paper's text: 52 exact, D-10 as words only (a page number falls inside the sentence; checked by hand, verbatim), none missing. Double-quoted strings in the scrutiny blocks and synthesis were matched too. The synthesis had shortened the p. 7 sentence to "we did not yet attempt any optimization", dropping "of the pulsing protocol to minimize its total time", which changed its meaning; restored.

## 4. Consistency

The claim check found no difference between blocks and `claims.json` before the changes; `claims.json` was rebuilt afterwards from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-07 | The paper gives 3.29 V (p. 4) and 682 Wh/kg at 190 mAh/g (p. 8), and claims no fade for "transformed C20" (p. 8) | partly; the review said the drop was not reported | wording narrowed, reply added; kept Major, because the abstract and p. 4 present removal of the fade that transformation causes without stating what it costs | — |
| B-10 | p. 22 says only "consistent with" a saturated structure; 100 cycles show no profile change; C30/C35 are not fully transformed | no | evidence from C30/C35 removed from the argument; kept Major (p. 4 states saturation as fact; headline claim) | — |
| C-04 | Text also reports lateral trends and a full reconstruction (Supplementary Video 1) | yes | "main text" and "field shown" added; kept Major | — |
| D-04 | 89% retention at unchanged voltage with Cr supplying most capacity (Fig. 2f; Supplementary Fig. 8a) | no | reply added; kept Major (headline claim holding in a narrower form is Major by rule; capacity does not show how much of the Cr swing survives) | — |
| D-10 | The sentence concerns loss during the activation protocol, not the first charge | partly | reply added; kept Major | — |
| E-02 | dQ/dV features matched to C20's structure are a fair indicator; soft X-ray data for C35 | partly | kept Major; synthesis now names the soft X-ray data | — |
| E-06 | It is put forward as a hypothesis from analogy | no | severity lowered Major → Minor | p. 21 "We hypothesize that…" and p. 22 "The proposed interpretation is supported by analogy"; no abstract or other conclusion depends on all three ions being necessary |
| F-01 | N20, the same design without the mobile ions, fades, and fades faster when pulsed (p. 7) | yes | kept Major | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "Contradicted" rested on a p. 7 sentence about total protocol time only, quoted in part in the synthesis | verdict Unsupported; quotation restored | group_B, synthesis | B-09 | yes: Contradicted → Unsupported |
| 2 | E-06 rated Major although offered as a hypothesis | Minor; moved from I-5 to the minor list | group_E, synthesis | E-06 | severity Major → Minor |
| 3 | Ref. 67 (C-004) cited for in-situ transformation with little fade | replaced by ref. 66 (C-005) | group_F, ref_67, citations, synthesis | F-01 | no |
| 4 | "Text does not report" the voltage drop, though both numbers are given | "not stated as a loss" | group_B, 05_methods, synthesis | B-07 | no |
| 5 | Capacity growth of C30/C35 used against saturation of C20 | caveat added; removed from the synthesis argument | group_B, synthesis | B-10 | no |
| 6 | Cycle-100 charge 236, efficiency 97%; "would hide"/"hides" hysteresis | 237, 96%; "can hide" | group_D, synthesis | D-04 | no |
| 7 | Ref. 39's abstract summarized without its statement that mixing stabilizes the structure; "hysteresis" for "large polarization" | fixed | group_E, ref_39, synthesis | E-06 | no |
| 8 | C-009 values: 820 Wh/kg and the coated-cell 660 Wh/kg run together | conditions separated | group_B | B-11 | no |
| 9 | C-010 year; C-011 authors | fixed | citations, synthesis | D-02, D-04 | no |
| 10 | Statements about absent structural data and "one field" broader than what was seen | limited to the main text and the field shown | synthesis | B-10, C-04, E-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statement in error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-002 (ref. 41), that LiMn0.85Cr0.15O2 transforms to spinel, part of the analogy discussed under E-06. Supplementary material and refs. 1–38 were not available.
