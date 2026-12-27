# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had an error that changes what it is cited for, and none could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | — | — | — | — | — |

Valid: C-001 to C-009 (9 sources). C-001 to C-008: records match by DOI lookup; quotations compared with the arXiv text files (C-002 to C-006 and C-008 verbatim; C-001 and C-007 after repair, section 6). C-009: the lookup flagged a mismatch only because the reference had no authors; title, journal, volume, article number and year agree, and the quotation is verbatim in the OpenAlex abstract.

## 2. Numbers

Fig. S4(a) was digitized again from the embedded image (p. 21) and compared with Fig. S4(b) and Fig. 4(a) (p. 8).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-06, I-1: dR at 10, 20, 25 K | 0.58, 8, 0.11 ohm | 0.59, 7.98, 0.106 | mean of R(±0.83 deg) minus R(0) | yes (10 K rounded to 0.59 in D-06 and methods) |
| Methods: dR at 15, 17, 19 K | 10.8, 15.7, 12 | 10.9, 15.6, 12.0 | same | yes, within reading error |
| D-06, methods: R(0) at 17 K | 26-26.5 ohm | 27.2 | pixel reading | no; corrected |
| D-06, I-1: R(0) at 19, 20, 25 K | 71, 98, 183.3 | 71.1, 98.3, 183.27 | pixel reading | yes |
| D-06: R(phi) swing 10-20 K | 0.24, 13, 15, 14 ohm | 0.24, 13, 15, 14 | Fig. 4(a)/S4(b) | yes |
| Methods: 25 K R(phi) span in S4(b) | 161.36-161.86 | 161.33-161.81 | pixel reading; the stated range is that of Fig. 4(a) | no; corrected, offset noted |
| D-06, I-1: non-twofold swing at 25 K | about 0.31 | about 0.3 | Fig. 4(d) minus Fig. 4(b) at 0 and 180 deg | yes |
| New in D-06: largest angle needed | — | 0.43, 0.69, 1.06, 1.54, 1.5 deg | smallest angle where the mean of R(±theta) − R(0) on S4(a) reaches 0.24, 13, 15, 14, 0.31 ohm | added |
| New in D-06: multiplicative combination at 20 K | — | about 4.5 ohm | 56 × (106.2/98.3 − 1); 17 K 5.7, 19 K 5.9, 25 K 0.09 | added |
| D-08: largest and secondary angle | 0.86, 0.18 deg | 0.86, 0.18 | 0.52 + 0.34; 0.52 − 0.34 | yes |
| D-08: ratio th_f/th_s | about 0.65 | 0.654 | 0.34/0.52 | yes |
| A-05: change after remounting | 170-172 vs 56-70 ohm at 20 K; 265.6 vs 199 at 30 K | same | Fig. S4(b),(c) | yes |

## 3. Quotations

All 30 claim texts were matched against the paper's text: 27 exact, E-06 as words only, A-04 and E-03 not found by the program. The three were checked by hand: they differ only by line-break hyphenation ("in-plane", "angle-dependent") and page numbers, and are verbatim. The source quotations are covered in section 1. Figure readings used by C-03 (Figs. 2(c), S4(b)) were looked at again.

## 4. Consistency

No claim differs between its block, the synthesis table and claims.json. claims.json was built by build_claims.py. The synthesis header said citation verification "partial" while every entry in the citations table is confirmed; it now says "all". Read depth is stated in Appendix C.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-03 (Major) | The text says "mainly", states that the asymmetry is not explained by misalignment alone (p. 8) and that the twofold mechanism is not understood (p. 9); in its own 25 K simulation the misalignment part is the larger. | In part | Answered with evidence; I-3 now says the one-per-turn part is larger at 25 K. Major kept: the paper does not say that sample 4 at 30 K is almost purely twofold or sample 2 near 25 K mostly so, and the conclusion includes the near-onset features. | — |
| D-06 (Major, Contradicted) | Rc absorbs level offsets; the inputs may be combined differently, or the angles differ by temperature. | Offsets yes | Answered with evidence: swings cannot be matched with the one quoted angle pair; a multiplicative combination makes them smaller at 17-25 K. Verdict, severity and Medium confidence kept. | — |
| D-07 (Major) | The lines visibly overlay the data at all four temperatures. | Yes, D-07 and I-1 | None: overlap with inputs that are not those shown does not test the model. | — |
| E-01 (Major) | "Well captured" claims shape, not prediction from first principles. | Yes, "holds only qualitatively" | None: headline claim survives only in the narrower form. | — |
| E-02 (Major) | Fig. 3(d)-(f) produces the single-dip shape. | Yes, I-2 | None: Fig. 3 is schematic with an assumed quadratic R(theta) and no data, so "quantitatively reproduces" is not shown for single dips. | — |
| E-03 (Major) | p. 10 also words it as a procedure for evaluating whether features may come from misalignment. | Yes, E-03 strongest reading | None: the conclusion and abstract claim quantitative assessment and disentangling, which are not validated. | — |

No severity or verdict changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | R(theta = 0) and R(0.83 deg) at 17 K read about 0.7 ohm low; small rounding at 10 and 15 K | Values updated | group_D.md, 05_methods.md | D-06 | no |
| 2 | 25 K span attributed to Fig. S4(b) was that of Fig. 4(a); the 0.05 ohm offset between the two had been missed | Span corrected, offset recorded | 05_methods.md, group_D.md | D-06, D-07 | no |
| 3 | The reply "angles or combination rule differ" was not addressed | Required angles and multiplicative case added | group_D.md, 05_methods.md, 06_synthesis.md | D-06 | no |
| 4 | I-3 did not say the one-per-turn part is still larger at 25 K; the CsV3Sb5 axis was not identified as a critical-field axis | Wording added | 06_synthesis.md | C-03 | no |
| 5 | C-001 quotation not character-exact; C-007 quotation did not support the estimate attributed to the source | Both replaced by verbatim text from the source | citations.json, ref_13.md | E-05 | no |
| 6 | C-009 listed without authors | Authors added | citations.json, 01, 06 | — | no |
| 7 | Citation verification said "partial" | Set to "all" | 06_synthesis.md, run.json | — | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-009 was read by abstract only. Items P-20 and P-21 of the checklist rest on the reviewer's judgement, not on a source.
