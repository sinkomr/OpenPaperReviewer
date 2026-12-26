# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the paper, not the reasoning behind them)
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Knebel et al. 2020 [33] | full text | error | unsupported | patched: the 0.5 T hysteresis at 1.32 GPa is of the superconducting transition, not of Hm (D-03, D-06, ref_33) |
| C-006 | Knebel et al. 2024 [40] | full text | error | unsupported | patched: hysteresis and critical point are at 0.35 GPa; at 1.32 GPa no clear jump at Hm (D-06, synthesis, ref_40; verdict on the source now Supports in part) |
| C-016 | Goto et al. 2000 [46] | metadata | could not open | | stays unverified; E-06 stays Cannot Evaluate |
| C-017 | Amitsuka et al. 2007 [39] | metadata | could not open | | stays unverified; no finding rests on it |

Valid: C-001, C-002, C-003, C-005, C-007 to C-015, C-018, C-019 (15 sources). C-008: quotation made to match the source's symbol. C-005: quotation replaced, because the earlier one did not bear on the point cited (the field range of the source). C-001: the record lookup on the arXiv identifier reports a year difference (preprint 2024, journal 2025); this is the preprint of the cited article, and the journal DOI 10.1103/PhysRevLett.134.096501 matches.

Records were looked up with `verify_citations.py`. Quotations from full texts were matched against the downloaded copies; C-007 and C-008 (two-column layout or symbols) were checked by eye; abstract quotations of C-010, C-013, C-014, C-015, C-018 and C-019 were compared with the OpenAlex abstracts.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-04, I-3 angle shift | 8.9 deg; rms 2 % against 20 % | 8.9 deg; 0.021 against 0.201 | digitised traces, rerun | yes; noise spikes also match by eye in Figs. 9a and 12f |
| I-3 effect on 1/cos | "about 25 percent" near 50 deg | +25 % or -15 to -17 % | cos50/cos59 = 1.25; cos50/cos41 = 0.85 | partly; now "17 to 25 percent" |
| C-07 exponents | 1.7, 1.3; 1.0, 1.2 | 1.66, 1.33; 1.01, 1.18 | fit of H = A/cos^n | yes |
| B-01, synthesis 2 | 7.5 +/- 0.25, 4.5 +/- 0.26 T | 7.53 +/- 0.25, 4.53 +/- 0.26 | H cos(theta) of Fig. 2 points | yes |
| I-4 range below 15 T | 55 to 70 deg | 39 to 72 deg | Fig. 6 points (39, 54); Fig. 2 fits (60, 72) | no; now "40 to 70" |
| C-04, I-1 | 8.4 T at 54 deg | 8.37 | 4.922/cos54 | yes |
| D-02 | "broadening not shown" | width grows about 8 to 25 deg | half height above the 0-degree value, Fig. 5b digitised | no (see section 6) |
| D-09 | 9.5-fold | 9.6 | 153/16 | yes |
| C-10 | 26.8, 15.0 T | 26.8, 15.0 T | 0.693 x Tc x slope | yes |

## 3. Quotations

All 46 claim texts were matched against the paper's text: 43 exact. C-05, C-08 and E-07 are split by hyphenation or a figure; checked by eye and verbatim. The paper quotations in the synthesis ("twice the value of Hm", "transport hysteresis") are verbatim.

## 4. Consistency

No claim differed between its block, the synthesis table and `claims.json` after the changes below (`claims.json` rebuilt from the registry and blocks). Note: the Phase 0 list of headline claims includes the "entire bc-plane" statement (C-05), which the registry marks as not headline; it is left so, as it restates C-04 outside the abstract and conclusion.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 | Hm depends on crystal and temperature; the zero-resistance edge at 0.4 K is Hm of this crystal | partly | verdict lowered from Contradicted to Unsupported; Critical kept | Fig. 3 caption and Sec. IV p.5 ("is pushed to higher field at low temperature"): the lower reference values are at another temperature or in another crystal, so they do not refute the claim; it is still not shown, because Hm is defined by the edge (App. B) |
| D-05 | the abstract says only "pointing to"; Sec. IV offers it as a possible explanation | yes | none | — |
| D-07 | hysteresis is established in the literature and Fig. 5b broadens | partly | answered with evidence; summary corrected | — |
| A-04 | Fig. 9 only illustrates the criteria; Figs. 3, 4, 6, 8, 12 share one zero | partly | answered; reply added to I-3; Major kept, since two panels at two pressures share the offset and no figure states which zero was applied | — |
| C-03 | Sec. III says the boundary lies mainly near b, and Fig. 6 shows it above 15 T toward c | no | none: a headline claim judged Partially Supported is Major by the rubric, and the abstract omits the range | — |
| C-05 | superconductivity is never suppressed beyond 54 deg within 15 T | yes | none | — |
| C-07 | Sec. IV p.6 states that the superconducting sample departs from 1/cos | yes | none: abstract and conclusion ignore the limitation | — |
| C-09 | "metamagnetic boundary" may mean the 2.7 K grey points, which follow 1/cos | yes (block) | confidence High to Medium | — |
| C-11 | by the paper's definition the two boundaries coincide | yes | none | — |
| D-03 | the sentence offers the usual reading of a first-order transition | yes | none | — |
| D-04 | zero resistance plainly persists above the reference Hm | yes | none | — |
| D-06 | the three cited works report hysteresis | partly | answered with evidence; sources corrected; Major kept, as the conclusion rests on it | — |
| D-08 | [22] does report broadening | yes | none | — |
| D-10 | the argument is worded cautiously ("seems inconsistent") | yes | none | — |
| E-10 | Fig. 11 shows large pressure-driven changes | yes | none | — |
| E-11 | open points are context only; conclusions use the black squares | partly | none: the drawn boundary toward c, used for the "entire bc-plane" statement, rests on the 32.4 T point | — |
| C-06 | Fig. 1 is captioned as a schematic; the data are in Figs. 2 and 6 | partly | severity lowered Major to Minor | Fig. 1 caption ("Schematic phase diagram"), p.2; Fig. 6, p.7, and Fig. 2, p.3, give the boundaries, so no conclusion rests on the drawing |
| D-02 | the peak does widen on warming | no | verdict Contradicted to Partially Supported; severity Major to Minor | Fig. 5b, p.6: the width grows, so the sentence needs only a measure and the removal of "loses its definition"; the coexistence inference is judged separately (D-03, D-05, D-07) |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Said Fig. 5b does not show broadening; it does (about 8 to 25 deg) | D-02 rejudged; D-03, D-07, summary and I-2 reworded | group_D, synthesis, methods | D-02, D-03, D-07 | D-02: Contradicted/Major/High to Partially Supported/Minor/Medium |
| 2 | Contradicted rested on Hm values from another crystal or temperature, which the review itself treats as not transferable (D-04, D-05) | C-04 rejudged; I-1, summary and headline table reworded | group_C, synthesis | C-04 | Contradicted to Unsupported (Critical, Medium unchanged) |
| 3 | [33] hysteresis was of the superconducting transition | restated | group_D, ref_33, citations | D-03, D-06 | no |
| 4 | [40] hysteresis is at 0.35 GPa, not near pc | restated; moved to "support in part" | group_D, ref_40, synthesis, citations | D-06 | no |
| 5 | Severity of a schematic-figure discrepancy | lowered; moved to minor points; I-5 now E-11 only | group_C, synthesis, methods | C-06 | severity Major to Minor |
| 6 | C-09 confidence | lowered | group_C, synthesis | C-09 | confidence High to Medium |
| 7 | Range below 15 T; 25 percent; figure caption; group counts; two quotations | corrected | group_C, group_D, synthesis, ref_34, ref_42, citations | C-03, A-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statement that was wrong.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-016 ([46], UCoAl: E-06, Cannot Evaluate); C-017 ([39], URu2Si2: background analogy only). No Critical finding or Contradicted verdict rests on either. Not checked in this phase: supplements of cited works; the Ran and Lin literature points of Fig. 6 against the sources' figures; which angle zero is correct.
