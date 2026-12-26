# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Behnami, PhD thesis, TU Dresden (2025) | none | could not open (web search logged in Phase 4) | — | stays unverified; C-06 remains Cannot Evaluate |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). The record lookup matched all seven identifiers; where it did not find a title in the reference text (C-001, C-002, C-005, C-007), the returned titles agree by eye, and no correction or retraction notice was reported. C-001 was re-opened (accepted manuscript at OSTI, text, XRD section and Fig. 3); the recorded quotations of C-002, C-003 and C-005 were found in the preprints; C-003 Fig. 6 was viewed; the abstracts of C-004, C-006 and C-007 were re-read from OpenAlex. No source is in error. One inference drawn from C-003 was too strong (correction 3).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-03, d(002) of TaIrTe4 rises | about 23 to 37 GPa | about 25 to 37 GPa | read from C-001 Fig. 3: minimum near 25 GPa | no, corrected |
| D-02, DOS rise to 20 GPa | about fivefold | 5.4 | 8.7 / 1.6 | yes |
| D-02, volume change | 18 percent | 17.8 percent | (612 - 503) / 612 | yes |
| B-06, GL-form values over parabolic | about 1.7 times | 1.64-1.71 | 3.6/2.1; 4.6/2.8; 4.8/2.8 | yes |
| B-06, WHH estimate | about 3.5 T | 3.52 T | 0.693 × 2.31 × 2.2 | yes |
| B-07, coherence lengths | 12.5, 10.8 nm; 9.5, 8.3-8.5 nm | 12.52, 10.84; 9.56, 8.46-8.28 nm | [Φ0/(2πHc2)]^1/2 | yes |
| C-09, MR and RH at 19.0 GPa | 21 and 63 percent | 21 and 63 percent | 0.96/4.6; 0.035/0.056 | yes |
| C-06, 1/(ne) | 0.037 cm3/C | 0.0367 cm3/C | 1/(1.7e26 × 1.602e-19) m3/C | yes |
| C-02, S#1 R(5 K)/R(300 K) | 0.71 to 0.64 | 0.71 to 0.635 | 0.345/0.485; 0.20/0.315 (Fig. 3d) | yes |
| C-08, RH at 4.1 GPa | 0.056 | 0.056 | Fig. 4b against its axis | yes |

For B-03 the legend colours of Fig. 1b were compared pixel by pixel with the curves: the 19.7 GPa colour stays level, the 22.3 GPa colour turns down.

## 3. Quotations

All 34 claim texts were matched mechanically against the paper's text: 33 exact, 1 (C-04) as words only because of a subscript; it was compared by hand and agrees. None is missing. The paper quotations inside the Major findings agree with the text.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. After the corrections, verdicts, severities and confidences agree between blocks, synthesis table and `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-03 (was Critical) | TaIrTe4's sharp anomaly is at 23-27 GPa; it starts later than TaRhTe4 and, even counting later changes (27-40 GPa in [19]), spans a shorter range | partly | verdict lowered (Contradicted to Partially Supported), severity lowered (Critical to Major) | p. 6 and Fig. 3c: TaRhTe4's departures begin near 20 GPa, below the 23.3 GPa to which [18] indexes TaIrTe4 with the low-pressure cell, and end near 40 GPa. The abstract's "narrower" states no numbers, so it survives in the weak form "starts later, somewhat shorter". The 23-27 against 20-40 GPa contrast does not. It rests on the onset in TaRhTe4 that A-03 finds only partly shown |
| A-03 | Fig. 3c shows departures from 20 GPa; the paper calls d-OR a crossover, not a phase | yes | none (Major) | — |
| D-01 | the band structures are in SI Figs. S4, S5, and p. 8 describes them | yes: they were not supplied | none (Major) | — |
| D-02 | the values are plotted in the inset of Fig. 4c | yes: no inputs are stated, so they cannot be checked | none (Major) | — |
| E-04 | two compounds with different RH(P) that both superconduct are enough to show no single route is needed; p. 4 speaks of redistribution, not carrier counting | yes, mostly; it also leaned on a sign difference in [6] that does not bear on it | answered with evidence: [6] argument removed, RH-is-not-a-Fermi-surface point added (Major kept) | — |
| E-05 | the abstract hedges with "indicates" and "can emerge" | yes: the condition "sufficiently reconstructs" still has no measure and the calculation behind it cannot be checked | none (Major) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-03 rated Contradicted and Critical, although the evidence cited against it (27-40 GPa in [19], the end near 37-40 GPa in [18]) still leaves TaIrTe4's interval somewhat shorter than 20-40 GPa | Partially Supported, Major; summary, plain-language text, main problems, headline table, appendix, references, figure caption | 03_scrutiny/group_E.md, 04_references/ref_18.md, ref_19.md, 06_synthesis.md, claims.json | E-03, E-04 (no longer blocked by E-03) | yes |
| 2 | B-03 rated Contradicted, but the figure cannot exclude a downturn of about 1 percent, which the claim calls weak | Unsupported (Minor unchanged) | 03_scrutiny/group_B.md, 06_synthesis.md, claims.json | B-03 | yes |
| 3 | The negative Hall sign in [6] was used to suggest crystal dependence in TaRhTe4; the same figure of [6] is negative for TaIrTe4 too, opposite to [18], so convention may explain it | caveat added; argument removed from E-04 and from I-4 | 03_scrutiny/group_C.md, group_E.md, 04_references/ref_6.md, 05_methods.md, 06_synthesis.md, citations.json | C-06, E-04 | no |
| 4 | d(002) turn placed at about 23 GPa | about 25 GPa | 03_scrutiny/group_E.md, 06_synthesis.md | E-03 | no |

Final sweep: no source is marked as an error; a search of the phase files found no remaining statement that E-03 or B-03 is Contradicted or that any finding is Critical.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (thesis [23]), on which only the statement in C-06 that the cited ambient-pressure data could not be checked rests. C-004, C-006 and C-007 were read as abstracts only.
