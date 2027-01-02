# Verification log

Done in a fresh context: yes
Web access: yes (the session's network policy refused some hosts)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | VanZanten et al. 2026 (arXiv:2511.09520v1) | full_text | error | other | the 69% E′ rise is for a gel first cured at 254 nm and irradiated at 0.1 W/cm2; conditions added to C-06, comparison with the bound removed from the synthesis; status corrected |
| C-005 | LearnChemE attenuation demo | none | could not open | — | host refused by the network policy; stays unverified; no finding rests on it |

Valid: C-001, C-003, C-004 (3 sources). Records of C-001 to C-004 match on lookup (`verify_citations.py`). C-002 was reopened as full text; its other uses (C-02, C-08, D-03, D-05, D-06, E-04, F-03, G-01) hold. The C-001 and C-003 quotations were matched to their OpenAlex abstracts. C-004 was not reopened: no Critical or Major finding rests on it and Phase 4 recorded a quotation and URL. All sources cited in phases 1 to 6 as evidence are in the citations table; other references of the paper appear only in the Phase 1 record lookup.

## 2. Numbers

Figure values are read from Fig. 5 (about 15%) and Fig. 7 (about 20%).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-06 bounds | 1.5, 5.5 | 1.5, 5.5 | 1 + 0.5/(2×0.5); 1 + 4.5/(2×0.5) | yes |
| C-06 bound, every group a junction | not stated | 2 | (0.5+0.5)/0.5 | added |
| C-06 E′ ratios | 7, 6 | 6.8, 6 to 6.5 | 0.36/0.053; 1.2–1.3/0.20 | yes |
| C-06 bound with a quarter of junctions | 3 | 3 | (0.125+0.25)/0.125 | yes |
| C-06 Young's ratios | 13, 80 | 13, 76 | 4.4/0.33; 130/1.7 | yes |
| C-07 thickness ratios | 5×, 2.6×, 3.3× | 4.8, 2.6, 3.3; 2.3 at 36 h | 115/24; 150/58; 230/70; 200/87 | yes |
| C-08 E′/E | 160, 120 | 161, 118 | 53/0.33; 200/1.7 | yes |
| C-08 rise, 2 mm, 7 min to 10 h | not stated | E 8×, 6×; E′ 7×, 6× | about 2.7/0.33 and 10/1.7 against 6.8 and 6 | added |
| C-08 force at 5% strain | 75 µN | 75 µN | 0.3 kPa × 0.05 × 10 mm × 0.5 mm | yes |
| E-04 transmission | 0.037 W/cm2 | 0.0368 | 0.35 × exp(−510 × 0.0221 × 0.2) | yes |
| E-04 coumarin concentration | 0.2 to 0.26 M | 0.21 to 0.26 M | 1130 g/L, mean unit 390 to 480 g/mol, 9 mol% | yes |
| E-04 preprint transmission | 20% | 20% | 0.02/0.1 | yes |
| I-3 modulus rise at 8 h | 6% | 5.5% | (8.7−1.6)/(130−1.6) | yes |
| B-02, I-3 conversion at 8 h | 71% | 70.8% | 1 − 6.15/21.06 | yes |
| A-01 yields | 100%, 54% | 100%, 54% | 15.0/15.0; 10/18.7 | yes |
| A-03 | 24%, 26% | 24.2%, 26.4% | (3.27−2.48)/3.27; 0.89/(0.89+2.48) | yes |
| D-02 | about 40% | 39% | 0.5/0.36 | yes |

Fig. 9 and Fig. 10 were looked at again for F-02 and E-05; the readings hold.

## 3. Quotations

All 37 claim texts were matched exactly against the paper text by `build_claims.py`. The quotations from Sec. 3.1.2 and Table S2 used in the blocks, including those added here, were matched. No mislocation was found.

## 4. Consistency

Before this phase the blocks, synthesis table and `claims.json` agreed. After the corrections `claims.json` was rebuilt from the blocks and the synthesis table was compared with it row by row. Group G's G-02 block had a "Would settle it" line copied from another claim (stress-strain curves); replaced.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-10 (Critical) | At 16–20 h, 1 and 2 mm specimens of the higher-PEGDA gel are further from plateau; no pair isolates PEGDA, so nothing contradicts the claim | no | verdict lowered from Contradicted to Unsupported; severity stays Critical | Fig. 5c, 5d: the order depends on thickness and time, so the data neither show the slowing nor clearly contradict it |
| C-03 | Modulus tracks cross-link density, so a later plateau is slower cross-linking | yes, C-03 | none | — |
| C-06 | The text counts 1 mol% cross-links in 0.5:0.5:99 | partly | answered with evidence: that count gives a bound of 2 | — |
| C-07 | The claim concerns completed dimerization ("when dimerization is complete") | no | answered with evidence (plateau ratios 2.3 to 3.3); severity lowered from Major to Minor | Abstract and Sec. 4 report gradients at high CoumAc loading, which a thickness dependence agrees with; no conclusion there relies on thickness independence |
| C-08 | A constant scale does not affect any conclusion, and E′ shows the same rise | partly (ratios within Young's data) | severity lowered from Major to Minor | Sec. 3.1.2, Figs. 5 and 7: 7 min to 10 h rises agree between E and E′, so the stiffening and ratio-based conclusions survive; the conclusions quote no absolute modulus |
| B-02 | The paper does not claim all coumarin dimerizes, only a maximum | no | severity lowered from Major to Minor | Sec. 3.1.2, paragraph after Fig. 5: the plateau "does not necessarily equate to dimerization of all CoumAc moieties"; Sec. 4 speaks of maximum dimerization |
| C-11 | Plateau modulus per cross-linker is below the ideal ratio of 2 | yes, C-11 | none; noted in the synthesis | — |
| D-06 | "Limited" is a cautious word and NMR shows no recovery | yes, D-04, D-06 | none | — |
| E-03 | Symmetric faces at 7 min, asymmetric at 20 h, thickness dependence, measured attenuation in the preprint | yes; thickness point added to the synthesis | none | — |
| E-04 | It is labelled an estimate, and the preprint also measured strong attenuation | yes | none; the measurement supports attenuation, not the number | — |
| E-05 | Beer-Lambert makes thicker samples worse in any case | no | severity lowered from Major to Minor | Sec. 4 rests the gradient on face morphology and CoumAc loading, not on thickness, so every conclusion there stands without this inference |
| E-07 | One-sided irradiation gave two different faces | yes | none | — |
| F-02 | Creases are present in the 7 min gels and absent after 24 h | yes | none | — |
| F-03 | The preprint shows coumarin content changes creasing against a 1:99 gel | yes, F-03 (that comparison is not of post-cure extent) | none | — |
| G-04 | Timescales are useful design guidance | yes | wording updated for C-10 | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-10 called Contradicted although the fraction of plateau reached depends on thickness | Unsupported; authors' reply stated and answered | group_C, synthesis, claims.json | C-10, G-04 | yes |
| 2 | C-07 argued mainly from pre-plateau times and rated Major | plateau ratios given; Minor | group_C, synthesis, claims.json | C-07 | no |
| 3 | C-08 rated Major although ratios and conclusions are unaffected | agreement of E and E′ rises added; Minor | group_C, synthesis, claims.json | C-08 | no |
| 4 | B-02 rated Major despite the paper's own caveat | Minor | group_B, synthesis, claims.json | B-02 | no |
| 5 | E-05 rated Major although no conclusion rests on it | Minor | group_E, synthesis, claims.json | E-05 | no |
| 6 | Preprint 69% rise compared with the bound without its conditions | qualified in C-06, removed from synthesis; C-002 corrected | group_C, ref_35, citations.json, synthesis | C-06 | no |
| 7 | Copied "Would settle it" line in G-02 | replaced | group_G | G-02 | no |
| 8 | C-06 did not answer the paper's 1 mol% count | bound of 2 added | group_C, synthesis | C-06 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error other than in its corrected form.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (LearnChemE demo); no finding rests on it. The synthesis procedure cited to C-001 (A-01) is beyond its abstract; A-01 rests on the paper's yields and spectra.

Final verdict counts (37 claims): 14 Supported, 12 Partially Supported, 8 Unsupported, 2 Contradicted, 1 Cannot Evaluate. Severity: 1 Critical, 10 Major (C-03, C-06, C-11, D-06, E-03, E-04, E-07, F-02, F-03, G-04), 12 Minor, 14 none.
