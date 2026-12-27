# Verification log

Done in a fresh context: yes (a separate agent with the phase files, the paper and the figures, without the reasoning behind them)
Web access: yes (OpenAlex, Crossref, arXiv)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Fonnesu et al., SRF2021 | abstract | error | other (review said it was not found) | patched: B-02, ref_37, triage, synthesis |
| C-006 | Wang et al. 2019 | abstract | could not open (full text) | — | stays unverified; no Major finding rests on it |
| C-007 to C-009 | [28], [27], [29] | abstract | could not settle the point | — | stay unverified (A-03 Cannot Evaluate) |
| C-010, C-011, C-014 | [26], [11], [30] | metadata | could not open | — | stay unverified |
| C-016, C-017 | [18], [7] | metadata | record only | — | unverified; cited for record years |

Valid: C-001 to C-005, C-013, C-015, C-018 (8 sources). C-001 to C-004 were re-read at source (abstracts of [12] and [24]; full text of arXiv:0810.4264 and 1104.2498). The record lookup on C-001 to C-012 gave 10 matches, one HTTP 429 (C-005, confirmed instead through OpenAlex) and one without a registry record (C-012, see above). C-013 to C-018 were added in this phase because the phase files used these sources without an entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-03, I-1 | r(p,Tc) -0.985; r(τav,Tc) -0.93 | -0.985; -0.929 | Pearson, six values read from Fig. 5 | yes |
| F-02 | r(S,Tc) -0.95 | -0.948 | same | yes |
| F-03 (added) | r(τ1,Tc) | -0.990 | same | new; stronger than pressure, now disclosed |
| F-03, I-1 | ΔTc 1.0 K, Δτav 0.002, ΔS 0.002 (15 to 18e-3) | 1.00, 0.002, 0.002 | 12.78-11.78; 0.322-0.320; 0.5414-0.5394 | yes |
| E-08 | 42 / 29 / 29 %; 38 % | 42.4 / 29.0 / 28.6; 38.0 | symmetric split of Στ·I | yes |
| B-03 | I1+I2 99.5-100 % | 99.5-100 | sums | yes |
| E-04 | slopes -0.24, -0.44 | end points -0.24, -0.44; fits -0.28, -0.46 | ΔW/ΔS | yes, method now stated |
| D-03 | a 4.40-4.41 and 4.34 Å; reference 4.36 | 4.394, 4.408; 4.334; 4.360 | Bragg, Cu Kα 1.5406 Å | yes |

Fig. 5, the Fig. 2 axes (0 to 2 µm, basis of B-04, Contradicted) and Fig. 3 were looked at again; the values agree with those used.

## 3. Quotations

All 35 claim texts were matched against the paper text by `build_claims.py --paper`: 35 exact, none missing. Locations of the claims behind Major findings were checked (Sec. 3, p. 8; Conclusion; abstract).

## 4. Consistency

No differences between blocks, synthesis table and `claims.json` before corrections. The extraction listed reduced stress and higher defect concentration as headline claims, but the registry marked D-05 and E-10 "Headline: no"; both are now headline claims. In the A-03 block the citation ids of [27] and [28] were swapped.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-05 | Hedged wording; peaks move as relaxation predicts | partly | answered in block; stays Major | — |
| E-09 | A discussion-level mechanism; no conclusion rests on it | no | severity lowered Major to Minor; verdict unchanged | Sec. 4 Conclusion (p. 11): grain boundaries only "likely", no connectivity or boundary volume; abstract "may include". Trends and co-variation stand without it |
| E-10 | I2 and S rise; Sec. 3 calls it effective concentration | partly | answered in block; stays Major | — |
| F-03 | Claims a correlation; τ1 follows Tc closely, including the last step | no | answered in block and synthesis; stays Major, confidence High to Medium | — (verdict and severity not lowered) |
| F-04 | Same direction in two processes is reproduction | partly | answered in block; stays Major | — |
| F-05 | [12] also calls minimising open volumes key | no | answered in block; stays Major | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-02 faulted the paper for omitting [12]'s exception, but the paper writes "generally associated" (Sec. 1, p. 2) and the source writes "typically" | Verdict Partially Supported to Supported; severity Minor to none; ref_12 and synthesis updated | group_A, ref_12, 06 | A-02 | yes |
| 2 | E-09 rated Major | Minor (Sec. 4, p. 11, see defence pass); I-5 moved to minor points | group_E, 06 | E-09 | severity only |
| 3 | r(τ1,Tc) not disclosed; it bears on F-03 | Added with the reply; confidence Medium | group_F, 05, 06 | F-03 | confidence only |
| 4 | [37] reported as not found | Abstract read; statements rewritten | group_B, ref_37, 01, 06, citations | B-02 | no |
| 5 | Headline flags of D-05, E-10 | Set to yes; added to headline table | 02, group_D, group_E, 06 | D-05, E-10 | no |
| 6 | Citation ids of [27], [28] swapped | Swapped back | group_A | A-03 | no |
| 7 | Sources used without a citations entry; second author of [26] truncated | Added C-013 to C-018; name completed | citations, 06 | A-01, D-04 | no |
| 8 | S-W slope method not stated | Stated, with fitted values | group_E | E-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [41] (C-006; no S-W relation in its abstract, E-04), [26]-[29] (C-007 to C-010; A-03), [11] (C-011; title-only remark in A-01), [30] (C-014; D-04), [18] and [7] (C-016, C-017; record years). Full text of [12] was not reached: the defect-size scale (E-05) and the cross-process comparison (F-04) rest on its abstract or on the paper. No Critical finding or Contradicted verdict rests on an outside source. The remark on the AFM maker is recollection and is labelled so.
