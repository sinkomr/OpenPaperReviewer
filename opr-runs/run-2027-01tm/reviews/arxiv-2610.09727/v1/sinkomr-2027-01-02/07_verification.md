# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had the result error or could not open.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010 (10 sources).

All ten records matched by identifier lookup (`verify_citations.py`; C-007's title is abbreviated differently in the record only). The recorded quotations of C-001, C-002, C-003, C-004, C-006, C-007, C-009 and C-010 were matched mechanically against the downloaded preprint texts. C-005 and C-008 are abstracts recorded with their URLs in Phase 4; they were not refetched, and no Major finding rests on them. The refused pages (APS, Nagoya repository) were not retried. C-001 was reread in full, with its Figs. 1-3.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-08 | 50 K value about 5.65 µΩ cm | 5.65 | lines joining the 50-100 K markers of Fig. 5(c), extrapolated, axis ticks at 70 px per unit (same method gives 3.34 at 300 K against 3.35 in the text) | yes |
| I-1, Topic 2 | 8.7, 9.9, 18, 30, 21 % Cr | same | Mn 6/125.9 Å⁻³, Cr 2/23.99 Å⁻³, x = t2 n_Cr/(t1 n_Mn + t2 n_Cr) | yes |
| I-1, E-12 | XPS 26, 42 %; about 15 % at 0.15 nm | 25.9, 42.4; 14.9 and 15.5 % | 0.21/0.81; 0.36/0.85; Cr/Mn ratio halved or quartered | yes |
| Summary | "about 10 % to 40 %" | not one estimate | mixed the nominal low value (9-10 %) with the high XPS value (42 %) | no: rewritten |
| I-4, E-13 | 1.99, 2.00 e/Å³; 1.96, 1.99 with f′ | same | 250/125.9; 48/23.99; 247/125.9; 47.6/23.99 | yes (f′ values recalled, labelled) |
| E-13 | order 10⁻³ | 1.6 × 10⁻³ | (0.02/0.5)² | yes |
| F-03 | 0.02 µB per Mn | 0.018 | 8×10³ A/m ÷ 4.77×10²⁸ m⁻³ ÷ 9.274×10⁻²⁴ | yes |
| B-03 | about 280 % | 284 % | 603/157 − 1 | yes |
| C-02 | 22-fold | 22.1 | 1012.5/45.9 | yes |
| E-09 | ρxx 175, 130, 149 (50 K); 241, 167, 269 (300 K) µΩ cm | 175, 130, 149; 241, 168, 269 | √(Δρxy/σxy) | yes |
| E-10, D-01 | 46 %; +97 %, +20 % | same | 57.8/39.5; 310/157; 189/157 | yes |
| 00_extraction, Fig. 4(b) | 1st-neighbour SD 13.4° | 11.7° | bar end on the top axis | no: corrected |

Figure values looked at again: Fig. 2(c, d), Fig. 3 (panels and channel values), Fig. 4(a, b), Fig. 5(b-d). Other readings agree within the stated precision.

## 3. Quotations

`build_claims.py --paper`: of 41 claim texts, 21 matched exactly and 17 as words only (symbols and numbers). A-05, C-03 and D-04 were not matched and were checked by hand: line-break hyphenation and sub/superscripts only; all three are verbatim apart from that. Numbers in the Major-finding claim texts were checked by eye. The registry listed ref. 29 as cited at the passages of E-02 and E-13; the paper cites nothing there (corrected). The preprint quotations added in this phase were taken from its text.

## 4. Consistency

No claim differed between scrutiny block, synthesis table and `claims.json` on arrival. `claims.json` was rebuilt after the changes.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-12 (I-1) | The best film, about 10-15 % Cr, lies where Fig. 2(d) still gives 207-233 S/cm, above pristine 157; "low doping" and the trend agree. | no | answered in part; wording narrowed (the films are not wholly outside the enhancement range); verdict and severity kept, because the optima differ by about two or more and the 0.3 and 0.6 nm films do not follow the calculated fall | — |
| E-11 | Gains are seen at 300 K and in the co-sputtered film, and p. 19 says values cannot be compared. | yes | added that ref. 29 puts the control's transition at 300-250 K; none on rating | — |
| E-01 (I-2) | The introduction (p. 5) cites ref. 29 with the 184.8 value. | yes, in the block | "not a blind test" replaced by a factual statement; 41.66/41.6 added; none on rating | — |
| C-02 (I-3) | vproxy only screens; the AHC is computed separately with the full Berry curvature. | yes (C-04 narrower form; B-01 Supported) | none | — |
| C-04 (I-3) | p. 8 says the enhancement is mainly a realignment toward E_F. | yes | none: the abstract adds gap and orbital weight | — |
| E-13 (I-4) | The claim is hedged ("suggesting"), and the thickest film's XRR peak shows XRR can see layers. | partly | answered with evidence: ref. 29's XRR range and its own presumption of alternating layers; "would miss the layers even if intact" softened; dispersion values labelled recalled; rating kept | — |
| E-05 (I-5) | p. 16 limits the statement to low Cr; p. 18 reports 10 K Hall data. | no (10 K) | answered in part in the block and synthesis; kept, as the abstract drops the low-Cr condition and the 10 K data are not shown | — |
| F-02 (I-5) | p. 16-17 describe the higher-Cr weakening. | yes | none | — |
| F-03 (former I-6) | "Fully compensated" appears only in the title; the text claims a weak moment and preserved AFM order. | no | severity lowered, Major to Minor; headline flag removed | p. 17, "preserving the weak moment magnetic character of Mn3Sn without producing a large FM response"; the abstract claims only that the AFM order is not broken. With "nearly compensated" every conclusion stands as written. The flag was changed because the word qualifies the title and is not a result the abstract or Sec. III claims |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-03 rated Major for a title qualifier; said no computed moment is given, although SI2 (not obtained) has cell moments | Minor, not headline; wording | group_F, registry, synthesis, extraction, claims.json | F-03 | no (severity Major → Minor) |
| 2 | Summary's "10 % to 40 %" and "far more Cr" overstated the mismatch | estimates stated per film; VCA values at 10-17 % given | synthesis, group_E | E-12 | no |
| 3 | "0.6 nm film beats the control" without saying in which quantity: its Δρxy at 300 K is lower than the control's | quantity and temperature stated | group_E, synthesis | E-11, E-12 | no |
| 4 | XRR finding stated too strongly; ref. 29's statement on modulated layers missing | softened and added | group_E, synthesis, methods, ref_29 | E-13 | no |
| 5 | Only one numerical difference from ref. 29 reported; there are two | 41.66/41.6 added | group_E, synthesis, ref_29 | E-01 | no |
| 6 | "not a new or blind test" went beyond the facts | rewritten | group_E | E-01 | no |
| 7 | 10 K Hall statement on p. 18 not mentioned in synthesis | added | group_E, synthesis | E-05 | no |
| 8 | Fig. 4(b): 13.4° misread; ratio of about √3 across layers not noted | 11.7°; note added (inference) | extraction, group_D, synthesis | D-03 | no |
| 9 | Ref. 29 listed as cited at E-02 and E-13 passages | "none at this passage" | registry | E-02, E-13 | no |
| 10 | "et al. et al." and stray "et al." in Appendix B; "ρ" for "ρxy" in ref_29 | fixed | synthesis, ref_29 | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-005 and C-008 were read as abstracts only. The supplement and the published version were not obtained.
